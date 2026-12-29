# Datos públicos — Challenge TAIA 2026/27 (Tennessee Eastman Process)

## Fuente original
Los datos proceden del dataset extendido del proceso químico **Tennessee Eastman (TEP)** publicado por:

> Rieth, C. A., Amsel, B. D., Tran, R., & Cook, M. B. (2017). *Additional Tennessee Eastman Process Simulation Data for Anomaly Detection Evaluation*. Harvard Dataverse, V1. https://doi.org/10.7910/DVN/6C3JR1

El simulador original corresponde a Downs & Vogel (1993). Para este reto se ha construido un subconjunto equilibrado con semilla fija, separado estrictamente por simulación (`run_id`) para evitar cualquier fuga de datos entre entrenamiento, validación y test.

## Archivos incluidos

| Archivo | Simulaciones (`run_id`) | Muestras / simulación | Filas totales | Contenido |
|---|---:|---:|---:|---|
| `train_normal.csv.gz` | 60 | 500 (25 h) | 30.000 | Operación normal (`is_fault = 0`, `fault_type = 0`) |
| `train_faulty.csv.gz` | 300 (15 × 20 fallos) | 500 (25 h) | 150.000 | Fallos 1–20; inicio del fallo en `sample = 21` (1 h) |
| `val_normal.csv.gz` | 15 | 500 (25 h) | 7.500 | Operación normal para validación |
| `val_faulty.csv.gz` | 100 (5 × 20 fallos) | 500 (25 h) | 50.000 | Fallos 1–20 para validación; inicio en `sample = 21` |
| `test_inputs.csv.gz` | 120 (`T001`–`T120`) | 960 (48 h) | 115.200 | **Sin etiquetas** (mezcla barajada de simulaciones normales y con fallo) |

## Esquema de columnas

- **Archivos etiquetados (`train_*`, `val_*`)**: 56 columnas:
  - `run_id`: identificador único de la simulación (p. ej. `TRN_N_001`, `TRN_F_001`).
  - `sample`: índice temporal discreto (`1..500` en train/val; `1..960` en test). Periodo de muestreo: **3 minutos** (20 muestras/hora).
  - `is_fault`: `0` si el proceso está en operación normal (incluyendo las 20 muestras iniciales previas al fallo), `1` si el fallo ya está activo.
  - `fault_type`: `0` en operación normal, `1..20` para el tipo de fallo activo.
  - `xmeas_1` … `xmeas_41`: 41 variables medidas del proceso (22 continuas y 19 de composición).
  - `xmv_1` … `xmv_11`: 11 variables manipuladas (actuadores/válvulas).
- **Archivo de test (`test_inputs.csv.gz`)**: 54 columnas (`run_id`, `sample`, `xmeas_1..xmeas_41`, `xmv_1..xmv_11`). Sin etiquetas.

## Carga rápida en Python

```python
import pandas as pd

train_normal = pd.read_csv("data_publica/train_normal.csv.gz")
test_inputs = pd.read_csv("data_publica/test_inputs.csv.gz")
feature_cols = [c for c in train_normal.columns if c.startswith(("xmeas_", "xmv_"))]
print(train_normal.shape, len(feature_cols))
```

> **Nota sobre los fallos 3, 9 y 15:** En la literatura de TEP es conocido que estos tres fallos producen variaciones muy sutiles en las variables medidas y resultan especialmente difíciles de detectar y clasificar. Se mantienen en el reto para fomentar un análisis de errores honesto y bien justificado.
