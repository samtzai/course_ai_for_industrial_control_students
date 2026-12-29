# Baseline oficial en PyTorch — Challenge TAIA 2026/27

Implementación de referencia (`baseline_tep.py`) en **PyTorch** para el reto de detección y diagnóstico de fallos en el proceso Tennessee Eastman (TEP).

## Arquitectura del baseline

1. **Tarea 1 — Detección de fallos (Autoencoder no supervisado):**
   - MLP Autoencoder (`52 -> 64 -> 32 -> 16 -> 32 -> 64 -> 52`, ReLU) entrenado **únicamente** con `train_normal.csv.gz` (estandarización `StandardScaler` ajustada solo en `train_normal`).
   - Error de reconstrucción MSE por muestra suavizado con media móvil causal de 5 muestras (15 min).
   - Umbral de alarma fijado en el percentil 99 de `val_normal.csv.gz` (FAR objetivo ≈ 1 %).
2. **Tarea 2 — Diagnóstico de fallos (CNN-1D causal):**
   - Red convolucional 1D (dos bloques `Conv1d + BatchNorm1d + ReLU` de 64 y 128 canales, `AdaptiveAvgPool1d`, `Dropout(0.2)`, capa lineal a 21 clases) sobre ventanas temporales causales de `W = 20` muestras (1 hora de historia).
   - Entrenada sobre `train_normal + train_faulty` (con `stride = 2` para agilizar el entrenamiento en CPU) y selección del mejor *checkpoint* por `Macro-F1(21)` en validación.

## Ejecución

```bash
python3 baseline/baseline_tep.py \
  --data-dir data_publica \
  --out-csv ejemplo_submission/predictions.csv
```

Tiempo aproximado en CPU (8 hilos): **~90 segundos** (88,8 s medidos en la máquina de pruebas).

## Métricas de referencia en el test oculto (a batir)

| Métrica | Valor del baseline |
|---|---:|
| **Score_Total (0–100)** | **79,44** |
| Score_Det (0–100) | 73,9 |
| Score_Diag (0–100) | 85,0 |
| FAR (simulaciones normales) | 0,95 % |
| DR (muestras post-fallo) | 65,77 % |
| MDD (retardo medio) | 55,5 muestras (166,6 min) |
| Simulaciones con fallo detectadas | 100,0 % (100/100) |
| Macro F1 (21 clases: 0..20) | 0,8498 |
| Macro F1 (fallos 1..20 post-fallo) | 0,9025 |

> **Observación:** El autoencoder denso detecta casi al instante los fallos abruptos (4, 6, 7, 14), pero pierde sensibilidad en fallos compensados por los lazos de control (5, 10, 16, 19) y en los fallos sutiles clásicos de TEP (3, 9, 15). Hay amplio margen de mejora con modelos temporales (autoencoder convolucional/LSTM, VAE, estadísticas residuales multivariantes, EWMA/CUSUM, Transformers, etc.).
