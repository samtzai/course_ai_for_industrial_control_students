#!/usr/bin/env python3
"""
Evaluador oficial del Challenge TAIA 2026/27 (Tennessee Eastman Process).

Valida el formato de las predicciones de uno o varios grupos, calcula las metricas
de Deteccion (Tarea 1) y Diagnostico (Tarea 2) y obtiene la puntuacion objetiva
combinada (0-100).

Uso individual:
    python3 evaluator_tep.py \
        --predictions ../ejemplo_submission/predictions.csv \
        --labels ../privado/test_labels.csv.gz \
        --per-fault

Uso en modo leaderboard (directorio con un CSV por grupo):
    python3 evaluator_tep.py \
        --leaderboard-dir ./entregas_grupos/ \
        --labels ../privado/test_labels.csv.gz

Modo solo formato (para estudiantes, sin etiquetas de test):
    python3 evaluator_tep.py \
        --check-format ../predictions.csv \
        --test-inputs ../data_publica/test_inputs.csv.gz
"""

import argparse
import glob
import json
import os
import sys
from typing import Dict, List, Tuple

import numpy as np
import pandas as pd
from sklearn.metrics import f1_score

REQUIRED_COLS = ["run_id", "sample", "pred_fault_detected", "pred_fault_type"]
MAX_DELAY_SAMPLES = 800  # 960 - 161 + 1 (40 horas @ 3 min/muestra)
SAMPLE_MINUTES = 3


def load_labels(labels_path: str) -> pd.DataFrame:
    df = pd.read_csv(labels_path)
    expected = {"run_id", "sample", "is_fault", "fault_type"}
    missing = expected - set(df.columns)
    if missing:
        raise ValueError(f"El archivo de etiquetas no tiene las columnas requeridas: {missing}")
    return df.sort_values(["run_id", "sample"]).reset_index(drop=True)


def validate_and_align(pred_df: pd.DataFrame, labels_df: pd.DataFrame) -> pd.DataFrame:
    """Valida estrictamente el formato de predicciones y lo alinea con las etiquetas."""
    missing_cols = [c for c in REQUIRED_COLS if c not in pred_df.columns]
    if missing_cols:
        raise ValueError(f"Faltan columnas obligatorias en predicciones: {missing_cols}")

    pred = pred_df[REQUIRED_COLS].copy()

    if pred.isna().any().any():
        bad_cols = pred.columns[pred.isna().any()].tolist()
        raise ValueError(f"Se encontraron valores NaN/vacios en columnas: {bad_cols}")

    if len(pred) != len(labels_df):
        raise ValueError(
            f"Numero de filas incorrecto: recibidas {len(pred)}, esperadas {len(labels_df)}."
        )

    # Comprobar tipos enteros
    for col in ["sample", "pred_fault_detected", "pred_fault_type"]:
        vals = pd.to_numeric(pred[col], errors="coerce")
        if vals.isna().any() or not np.all(np.equal(np.mod(vals, 1), 0)):
            raise ValueError(f"La columna '{col}' debe contener unicamente numeros enteros.")
        pred[col] = vals.astype(int)

    pred["run_id"] = pred["run_id"].astype(str)

    # Comprobar duplicados en (run_id, sample)
    if pred.duplicated(subset=["run_id", "sample"]).any():
        raise ValueError("Hay pares (run_id, sample) duplicados en las predicciones.")

    # Comprobar rangos
    det_vals = set(pred["pred_fault_detected"].unique().tolist())
    if not det_vals.issubset({0, 1}):
        raise ValueError(f"'pred_fault_detected' solo admite {{0, 1}}; encontrado: {sorted(det_vals)}")

    type_vals = set(pred["pred_fault_type"].unique().tolist())
    if not type_vals.issubset(set(range(0, 21))):
        raise ValueError(
            f"'pred_fault_type' solo admite enteros 0..20; encontrado: {sorted(type_vals)}"
        )

    # Alinear exactamente con labels_df
    merged = labels_df.merge(pred, on=["run_id", "sample"], how="left", validate="one_to_one")
    if merged["pred_fault_detected"].isna().any():
        missing_n = int(merged["pred_fault_detected"].isna().sum())
        raise ValueError(
            f"Faltan {missing_n} pares (run_id, sample) respecto a test_inputs."
        )

    return merged.sort_values(["run_id", "sample"]).reset_index(drop=True)


def evaluate_aligned(merged: pd.DataFrame) -> Tuple[Dict[str, float], pd.DataFrame]:
    """Calcula todas las metricas de Deteccion, Diagnostico y Score combinado."""
    # Identificar runs normales vs runs con fallo
    run_max_fault = merged.groupby("run_id")["fault_type"].max()
    normal_runs = set(run_max_fault[run_max_fault == 0].index)
    faulty_runs = set(run_max_fault[run_max_fault > 0].index)

    # 1. FAR en runs normales (20 runs x 960 = 19,200 muestras)
    df_norm = merged[merged["run_id"].isin(normal_runs)]
    far_normal = float((df_norm["pred_fault_detected"] == 1).mean())

    # 1b. FAR pre-onset en runs con fallo (muestras con is_fault == 0 en runs con fallo)
    df_faulty_all = merged[merged["run_id"].isin(faulty_runs)]
    df_pre_onset = df_faulty_all[df_faulty_all["is_fault"] == 0]
    far_pre_onset = float((df_pre_onset["pred_fault_detected"] == 1).mean())

    # 2. DR en muestras post-onset (is_fault == 1, 80,000 muestras)
    df_post = df_faulty_all[df_faulty_all["is_fault"] == 1]
    dr = float((df_post["pred_fault_detected"] == 1).mean())

    # 3. MDD (Mean Detection Delay) por run con fallo
    delays = []
    detected_flags = []
    per_fault_records = []

    for run_id, grp in df_post.groupby("run_id", sort=True):
        onset_sample = int(grp["sample"].min())
        fault_id = int(grp["fault_type"].iloc[0])
        hits = grp.loc[grp["pred_fault_detected"] == 1, "sample"]
        if len(hits) > 0:
            delay = int(hits.iloc[0]) - onset_sample
            detected = 1
        else:
            delay = MAX_DELAY_SAMPLES
            detected = 0
        delays.append(delay)
        detected_flags.append(detected)
        per_fault_records.append(
            {
                "fault_type": fault_id,
                "run_id": run_id,
                "dr": float((grp["pred_fault_detected"] == 1).mean()),
                "delay_samples": delay,
                "detected": detected,
                "diag_acc": float((grp["pred_fault_type"] == fault_id).mean()),
            }
        )

    mdd_samples = float(np.mean(delays))
    mdd_min = mdd_samples * SAMPLE_MINUTES
    runs_detected_pct = 100.0 * float(np.mean(detected_flags))

    # 4. Diagnostico: Macro F1 en las 21 clases (0..20) sobre todo el test
    y_true = merged["fault_type"].values
    y_pred = merged["pred_fault_type"].values
    macro_f1_21 = float(f1_score(y_true, y_pred, labels=list(range(21)), average="macro", zero_division=0))

    # 4b. Macro F1 solo en fallos 1..20 (sobre muestras post-onset) como diagnostico adicional
    macro_f1_20_post = float(
        f1_score(
            df_post["fault_type"].values,
            df_post["pred_fault_type"].values,
            labels=list(range(1, 21)),
            average="macro",
            zero_division=0,
        )
    )

    # F1 por clase (0..20)
    f1_per_class = f1_score(y_true, y_pred, labels=list(range(21)), average=None, zero_division=0)

    # 5. Puntuacion objetiva combinada (0-100)
    # Score_Det = 100 * (1 - FAR)^2 * (0.65 * DR + 0.35 * max(0, 1 - MDD / 800))
    delay_term = max(0.0, 1.0 - mdd_samples / float(MAX_DELAY_SAMPLES))
    score_det = 100.0 * ((1.0 - far_normal) ** 2) * (0.65 * dr + 0.35 * delay_term)
    score_diag = 100.0 * macro_f1_21
    score_total = 0.50 * score_det + 0.50 * score_diag

    metrics = {
        "FAR_normal": far_normal,
        "FAR_pre_onset": far_pre_onset,
        "DR": dr,
        "MDD_samples": mdd_samples,
        "MDD_min": mdd_min,
        "Runs_detected_pct": runs_detected_pct,
        "Macro_F1_21": macro_f1_21,
        "Macro_F1_20_post": macro_f1_20_post,
        "Score_Det": score_det,
        "Score_Diag": score_diag,
        "Score_Total": score_total,
    }

    pf_df = (
        pd.DataFrame(per_fault_records)
        .groupby("fault_type", as_index=False)
        .agg(
            runs=("run_id", "count"),
            runs_detected=("detected", "sum"),
            DR=("dr", "mean"),
            MDD_samples=("delay_samples", "mean"),
            Diag_Acc_post=("diag_acc", "mean"),
        )
    )
    pf_df["F1_global"] = [float(f1_per_class[f]) for f in pf_df["fault_type"]]
    return metrics, pf_df


def check_format(pred_path: str, test_inputs_path: str) -> int:
    """Comprueba solo el formato de un predictions.csv frente a test_inputs (sin etiquetas).

    Devuelve 0 si el formato es correcto y 1 si hay errores.
    """
    ref = pd.read_csv(test_inputs_path, usecols=["run_id", "sample"])
    ref["run_id"] = ref["run_id"].astype(str)
    ref["sample"] = ref["sample"].astype(int)
    try:
        pred_df = pd.read_csv(pred_path)
    except Exception as e:
        print(f"[FORMATO INCORRECTO] No se pudo leer {pred_path}: {e}")
        return 1

    errors = []
    extra = [c for c in pred_df.columns if c not in REQUIRED_COLS]
    missing_cols = [c for c in REQUIRED_COLS if c not in pred_df.columns]
    if missing_cols:
        errors.append(f"Faltan columnas obligatorias: {missing_cols}")
    if extra:
        print(f"[AVISO] Columnas adicionales ignoradas: {extra}")

    if not missing_cols:
        try:
            validate_and_align(pred_df, ref)
        except Exception as e:
            errors.append(str(e))
        # Cobertura de simulaciones y muestras
        runs_ref = set(ref["run_id"].unique())
        runs_pred = set(pred_df["run_id"].astype(str).unique())
        if runs_pred - runs_ref:
            errors.append(f"run_id desconocidos: {sorted(runs_pred - runs_ref)[:10]}")

    if errors:
        print(f"[FORMATO INCORRECTO] {pred_path}")
        for e in dict.fromkeys(errors):
            print(f"  - {e}")
        return 1

    n_runs = ref["run_id"].nunique()
    print(f"[FORMATO CORRECTO] {pred_path}")
    print(f"  {len(pred_df)} filas, {n_runs} simulaciones, columnas {REQUIRED_COLS}.")
    print("  Este modo no calcula puntuacion: las etiquetas de test solo las tiene el profesorado.")
    return 0


def format_summary_table(rows: List[Tuple[str, Dict[str, float]]]) -> str:
    header = (
        f"{'Grupo':<24} | {'Score':>6} | {'Det':>5} | {'Diag':>5} | "
        f"{'FAR%':>6} | {'DR%':>6} | {'MDD(m)':>7} | {'DetRun%':>7} | {'F1_21':>6} | {'F1_20':>6}"
    )
    sep = "-" * len(header)
    lines = [sep, header, sep]
    for name, m in rows:
        lines.append(
            f"{name:<24} | {m['Score_Total']:6.2f} | {m['Score_Det']:5.1f} | {m['Score_Diag']:5.1f} | "
            f"{100*m['FAR_normal']:6.2f} | {100*m['DR']:6.2f} | {m['MDD_min']:7.1f} | "
            f"{m['Runs_detected_pct']:7.1f} | {m['Macro_F1_21']:6.4f} | {m['Macro_F1_20_post']:6.4f}"
        )
    lines.append(sep)
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="Evaluador oficial Challenge TAIA 26/27 (TEP)")
    parser.add_argument("--predictions", type=str, help="CSV (o .csv.gz) de predicciones de un grupo")
    parser.add_argument("--leaderboard-dir", type=str, help="Directorio con CSVs de varios grupos")
    parser.add_argument("--labels", type=str, default=None, help="Ruta a privado/test_labels.csv.gz (modos de puntuacion)")
    parser.add_argument("--check-format", type=str, default=None, metavar="PREDICTIONS",
                        help="Solo validar el formato de un predictions.csv (sin etiquetas)")
    parser.add_argument("--test-inputs", type=str, default=None,
                        help="Ruta a data_publica/test_inputs.csv.gz (modo --check-format)")
    parser.add_argument("--name", type=str, default=None, help="Nombre del grupo (modo individual)")
    parser.add_argument("--per-fault", action="store_true", help="Mostrar desglose por tipo de fallo")
    parser.add_argument("--json-out", type=str, default=None, help="Guardar resultados en JSON")
    args = parser.parse_args()

    if args.check_format:
        if args.predictions or args.leaderboard_dir or args.labels:
            parser.error("--check-format no se combina con --predictions, --leaderboard-dir ni --labels.")
        if not args.test_inputs:
            parser.error("--check-format requiere --test-inputs.")
        sys.exit(check_format(args.check_format, args.test_inputs))

    if not args.predictions and not args.leaderboard_dir:
        parser.error("Debes indicar --predictions, --leaderboard-dir o --check-format.")
    if not args.labels:
        parser.error("Los modos de puntuacion requieren --labels (solo profesorado).")

    labels_df = load_labels(args.labels)
    results = []
    per_fault_tables = {}

    if args.predictions:
        group_name = args.name or os.path.splitext(os.path.basename(args.predictions))[0]
        pred_df = pd.read_csv(args.predictions)
        merged = validate_and_align(pred_df, labels_df)
        metrics, pf_df = evaluate_aligned(merged)
        results.append((group_name, metrics))
        per_fault_tables[group_name] = pf_df
    else:
        files = sorted(
            glob.glob(os.path.join(args.leaderboard_dir, "*.csv"))
            + glob.glob(os.path.join(args.leaderboard_dir, "*.csv.gz"))
        )
        if not files:
            print(f"No se encontraron archivos CSV en {args.leaderboard_dir}", file=sys.stderr)
            sys.exit(1)
        for fp in files:
            group_name = os.path.basename(fp).replace(".csv.gz", "").replace(".csv", "")
            try:
                pred_df = pd.read_csv(fp)
                merged = validate_and_align(pred_df, labels_df)
                metrics, pf_df = evaluate_aligned(merged)
                results.append((group_name, metrics))
                per_fault_tables[group_name] = pf_df
            except Exception as e:
                print(f"[ERROR] {group_name}: {e}", file=sys.stderr)

    results.sort(key=lambda x: x[1]["Score_Total"], reverse=True)
    print(format_summary_table(results))

    if args.per_fault and len(results) == 1:
        name = results[0][0]
        pf = per_fault_tables[name]
        print(f"\nDesglose por fallo ({name}):")
        print(pf.to_string(index=False, float_format=lambda v: f"{v:.3f}"))

    if args.json_out:
        payload = {name: m for name, m in results}
        with open(args.json_out, "w", encoding="utf-8") as f:
            json.dump(payload, f, indent=2)
        print(f"\nResultados guardados en {args.json_out}")


if __name__ == "__main__":
    main()
