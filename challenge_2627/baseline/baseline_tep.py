#!/usr/bin/env python3
"""
Baseline oficial en PyTorch — Challenge TAIA 2026/27 (Tennessee Eastman Process).

- Tarea 1 (Deteccion): Autoencoder denso entrenado EXCLUSIVAMENTE con operacion normal
  (train_normal.csv.gz). Umbral calibrado sobre val_normal.csv.gz (percentil 99 del error
  de reconstruccion suavizado con media movil causal de 5 muestras).
- Tarea 2 (Diagnostico): Red Convolucional 1D (CNN-1D) sobre ventanas temporales causales
  de longitud W = 20 muestras (1 hora de proceso), entrenada en train_normal + train_faulty
  con seleccion de mejor epoca por Macro F1 en validacion.

Totalmente reproducible en CPU en pocos minutos.
"""

import argparse
import os
import time
import numpy as np
import pandas as pd
import torch
import torch.nn as nn
from torch.utils.data import DataLoader, TensorDataset
from sklearn.metrics import f1_score


SEED = 42
WINDOW = 20
SMOOTH_K = 5


def set_seed(seed: int = SEED):
    np.random.seed(seed)
    torch.manual_seed(seed)


class NormalAutoencoder(nn.Module):
    def __init__(self, in_dim: int = 52, latent_dim: int = 16):
        super().__init__()
        self.encoder = nn.Sequential(
            nn.Linear(in_dim, 64),
            nn.ReLU(),
            nn.Linear(64, 32),
            nn.ReLU(),
            nn.Linear(32, latent_dim),
        )
        self.decoder = nn.Sequential(
            nn.Linear(latent_dim, 32),
            nn.ReLU(),
            nn.Linear(32, 64),
            nn.ReLU(),
            nn.Linear(64, in_dim),
        )

    def forward(self, x):
        return self.decoder(self.encoder(x))


class FaultCNN1D(nn.Module):
    def __init__(self, in_channels: int = 52, num_classes: int = 21):
        super().__init__()
        self.net = nn.Sequential(
            nn.Conv1d(in_channels, 64, kernel_size=5, padding=2),
            nn.BatchNorm1d(64),
            nn.ReLU(),
            nn.Conv1d(64, 128, kernel_size=5, padding=2),
            nn.BatchNorm1d(128),
            nn.ReLU(),
            nn.AdaptiveAvgPool1d(1),
            nn.Flatten(),
            nn.Dropout(0.2),
            nn.Linear(128, num_classes),
        )

    def forward(self, x):
        # x: (B, C, W)
        return self.net(x)


def causal_moving_avg(arr: np.ndarray, k: int) -> np.ndarray:
    """Media movil causal de longitud k sobre un vector 1D."""
    if k <= 1:
        return arr
    csum = np.cumsum(np.insert(arr, 0, 0.0))
    out = np.empty_like(arr, dtype=np.float64)
    for i in range(len(arr)):
        start = max(0, i - k + 1)
        out[i] = (csum[i + 1] - csum[start]) / (i - start + 1)
    return out


def build_causal_windows(df: pd.DataFrame, feature_cols, mean: np.ndarray, std: np.ndarray, window: int = WINDOW, stride: int = 1):
    """
    Construye ventanas causales (C, W) por cada run_id.
    Para cada muestra t, la ventana cubre [t - W + 1 .. t], rellenando al inicio con la muestra 1.
    Si stride > 1 (solo para acelerar entrenamiento), submuestrea dentro de cada run.
    """
    xs, ys = [], []
    has_label = "fault_type" in df.columns
    for _, grp in df.groupby("run_id", sort=True):
        vals = ((grp[feature_cols].values.astype(np.float32) - mean) / std)  # (T, C)
        T, C = vals.shape
        pad = np.repeat(vals[0:1], window - 1, axis=0)
        padded = np.concatenate([pad, vals], axis=0)  # (T + W - 1, C)
        # Sliding window view: shape (T, W, C) -> transpose to (T, C, W)
        win = np.lib.stride_tricks.sliding_window_view(padded, window_shape=window, axis=0)
        # Note: sliding_window_view with axis=0 gives shape (T, C, W) directly!
        win = win[::stride]
        xs.append(np.ascontiguousarray(win, dtype=np.float32))
        if has_label:
            ys.append(grp["fault_type"].values[::stride].astype(np.int64))
    X = np.concatenate(xs, axis=0)
    if has_label:
        return X, np.concatenate(ys, axis=0)
    return X


def train_autoencoder(train_norm_X: np.ndarray, device: torch.device, epochs: int = 15, batch_size: int = 512):
    model = NormalAutoencoder(in_dim=train_norm_X.shape[1], latent_dim=16).to(device)
    ds = TensorDataset(torch.from_numpy(train_norm_X))
    dl = DataLoader(ds, batch_size=batch_size, shuffle=True)
    opt = torch.optim.Adam(model.parameters(), lr=1e-3)
    loss_fn = nn.MSELoss()

    model.train()
    for ep in range(1, epochs + 1):
        tot = 0.0
        for (xb,) in dl:
            xb = xb.to(device)
            opt.zero_grad()
            recon = model(xb)
            loss = loss_fn(recon, xb)
            loss.backward()
            opt.step()
            tot += loss.item() * len(xb)
        if ep in (1, 5, 10, epochs):
            print(f"  [AE] Epoch {ep:02d}/{epochs} - train MSE: {tot / len(ds):.5f}")
    return model


@torch.no_grad()
def compute_ae_scores_by_run(model: nn.Module, df: pd.DataFrame, feature_cols, mean: np.ndarray, std: np.ndarray, device: torch.device, smooth_k: int = SMOOTH_K) -> np.ndarray:
    model.eval()
    scores = np.empty(len(df), dtype=np.float64)
    # Preservar el orden original de filas del DataFrame
    for _, grp in df.groupby("run_id", sort=False):
        idx = grp.index.values
        vals = ((grp[feature_cols].values.astype(np.float32) - mean) / std)
        xb = torch.from_numpy(vals).to(device)
        recon = model(xb).cpu().numpy()
        mse = np.mean((vals - recon) ** 2, axis=1)
        scores[idx] = causal_moving_avg(mse, smooth_k)
    return scores


def train_cnn(X_tr: np.ndarray, y_tr: np.ndarray, X_va: np.ndarray, y_va: np.ndarray, device: torch.device, epochs: int = 10, batch_size: int = 512):
    model = FaultCNN1D(in_channels=X_tr.shape[1], num_classes=21).to(device)
    ds_tr = TensorDataset(torch.from_numpy(X_tr), torch.from_numpy(y_tr))
    dl_tr = DataLoader(ds_tr, batch_size=batch_size, shuffle=True)
    ds_va = TensorDataset(torch.from_numpy(X_va))
    dl_va = DataLoader(ds_va, batch_size=1024, shuffle=False)

    # Pesos suaves por clase para equilibrar normal vs cada fallo
    counts = np.bincount(y_tr, minlength=21).astype(np.float32)
    weights = np.where(counts > 0, counts.sum() / (21.0 * np.maximum(counts, 1.0)), 1.0)
    weights = np.clip(weights, 0.25, 4.0)
    loss_fn = nn.CrossEntropyLoss(weight=torch.tensor(weights, dtype=torch.float32, device=device))
    opt = torch.optim.Adam(model.parameters(), lr=1e-3)

    best_f1 = -1.0
    best_state = None
    for ep in range(1, epochs + 1):
        model.train()
        tot_loss = 0.0
        for xb, yb in dl_tr:
            xb, yb = xb.to(device), yb.to(device)
            opt.zero_grad()
            logits = model(xb)
            loss = loss_fn(logits, yb)
            loss.backward()
            opt.step()
            tot_loss += loss.item() * len(xb)

        model.eval()
        preds = []
        with torch.no_grad():
            for (xb,) in dl_va:
                preds.append(model(xb.to(device)).argmax(dim=1).cpu().numpy())
        y_hat = np.concatenate(preds)
        f1 = f1_score(y_va, y_hat, labels=list(range(21)), average="macro", zero_division=0)
        print(f"  [CNN-1D] Epoch {ep:02d}/{epochs} - train loss: {tot_loss/len(ds_tr):.4f} | val Macro-F1(21): {f1:.4f}")
        if f1 > best_f1:
            best_f1 = f1
            best_state = {k: v.cpu().clone() for k, v in model.state_dict().items()}

    model.load_state_dict(best_state)
    return model, best_f1


@torch.no_grad()
def predict_cnn_by_run(model: nn.Module, df: pd.DataFrame, feature_cols, mean: np.ndarray, std: np.ndarray, device: torch.device, window: int = WINDOW) -> np.ndarray:
    model.eval()
    preds = np.empty(len(df), dtype=np.int64)
    for _, grp in df.groupby("run_id", sort=False):
        idx = grp.index.values
        vals = ((grp[feature_cols].values.astype(np.float32) - mean) / std)
        pad = np.repeat(vals[0:1], window - 1, axis=0)
        padded = np.concatenate([pad, vals], axis=0)
        win = np.lib.stride_tricks.sliding_window_view(padded, window_shape=window, axis=0)
        win = np.ascontiguousarray(win, dtype=np.float32)
        xb = torch.from_numpy(win).to(device)
        out = model(xb).argmax(dim=1).cpu().numpy()
        preds[idx] = out
    return preds


def main():
    parser = argparse.ArgumentParser(description="Baseline PyTorch Challenge TAIA 26/27 (TEP)")
    parser.add_argument("--data-dir", type=str, default="../data_publica")
    parser.add_argument("--out-csv", type=str, default="../ejemplo_submission/predictions.csv")
    parser.add_argument("--ae-epochs", type=int, default=15)
    parser.add_argument("--cnn-epochs", type=int, default=10)
    args = parser.parse_args()

    t0 = time.time()
    set_seed(SEED)
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    print(f"Dispositivo: {device}")

    print("1. Cargando datos publicos...")
    tr_n = pd.read_csv(os.path.join(args.data_dir, "train_normal.csv.gz"))
    tr_f = pd.read_csv(os.path.join(args.data_dir, "train_faulty.csv.gz"))
    va_n = pd.read_csv(os.path.join(args.data_dir, "val_normal.csv.gz"))
    va_f = pd.read_csv(os.path.join(args.data_dir, "val_faulty.csv.gz"))
    te = pd.read_csv(os.path.join(args.data_dir, "test_inputs.csv.gz"))

    feature_cols = [c for c in tr_n.columns if c.startswith(("xmeas_", "xmv_"))]
    # Estandarizacion ajustada SOLO sobre train_normal
    X_tr_n_raw = tr_n[feature_cols].values.astype(np.float32)
    mean = X_tr_n_raw.mean(axis=0)
    std = np.where(X_tr_n_raw.std(axis=0) > 1e-6, X_tr_n_raw.std(axis=0), 1.0).astype(np.float32)
    X_tr_n_std = (X_tr_n_raw - mean) / std

    print("2. Entrenando Autoencoder (Tarea 1 - Deteccion, solo operacion normal)...")
    ae = train_autoencoder(X_tr_n_std, device=device, epochs=args.ae_epochs)
    va_n_scores = compute_ae_scores_by_run(ae, va_n, feature_cols, mean, std, device=device)
    va_f_scores = compute_ae_scores_by_run(ae, va_f, feature_cols, mean, std, device=device)
    threshold = float(np.quantile(va_n_scores, 0.99))
    val_far = float((va_n_scores > threshold).mean())
    val_dr = float((va_f_scores[va_f["is_fault"].values == 1] > threshold).mean())
    print(f"  [AE] Umbral p99(val_normal) = {threshold:.5f} | Val FAR = {100*val_far:.2f}% | Val DR = {100*val_dr:.2f}%")

    print("3. Preparando ventanas causales (W=20) y entrenando CNN-1D (Tarea 2 - Diagnostico)...")
    df_tr_all = pd.concat([tr_n, tr_f], ignore_index=True)
    df_va_all = pd.concat([va_n, va_f], ignore_index=True)
    # Stride=2 en entrenamiento para rapidez en CPU (90,000 ventanas); stride=2 en validacion (28,750 ventanas)
    X_tr_win, y_tr_win = build_causal_windows(df_tr_all, feature_cols, mean, std, window=WINDOW, stride=2)
    X_va_win, y_va_win = build_causal_windows(df_va_all, feature_cols, mean, std, window=WINDOW, stride=2)
    print(f"  Ventanas train: {X_tr_win.shape} | val: {X_va_win.shape}")
    cnn, best_val_f1 = train_cnn(X_tr_win, y_tr_win, X_va_win, y_va_win, device=device, epochs=args.cnn_epochs)
    print(f"  [CNN-1D] Mejor Val Macro-F1(21) = {best_val_f1:.4f}")

    print("4. Generando predicciones sobre test_inputs.csv.gz...")
    te_ae_scores = compute_ae_scores_by_run(ae, te, feature_cols, mean, std, device=device)
    pred_det = (te_ae_scores > threshold).astype(int)
    pred_type = predict_cnn_by_run(cnn, te, feature_cols, mean, std, device=device, window=WINDOW)

    os.makedirs(os.path.dirname(os.path.abspath(args.out_csv)), exist_ok=True)
    sub = pd.DataFrame({
        "run_id": te["run_id"].values,
        "sample": te["sample"].values.astype(int),
        "pred_fault_detected": pred_det,
        "pred_fault_type": pred_type,
    })
    sub.to_csv(args.out_csv, index=False)
    print(f"5. Guardado {args.out_csv} ({len(sub)} filas) en {time.time() - t0:.1f} s.")


if __name__ == "__main__":
    main()
