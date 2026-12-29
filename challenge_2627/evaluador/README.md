# Evaluador oficial — `evaluator_tep.py`

Script en Python para validar y puntuar las entregas de predicciones del **Challenge TAIA 2026/27 (Tennessee Eastman Process)**.

## Formato esperado de `predictions.csv`

Archivo CSV (o `.csv.gz`) con exactamente **115.200 filas** (120 simulaciones `T001`–`T120` × 960 muestras) y 4 columnas obligatorias:

- `run_id`: identificador de la simulación (`T001` … `T120`).
- `sample`: índice temporal entero (`1` … `960`).
- `pred_fault_detected`: entero en `{0, 1}` (Tarea 1 — Detección).
- `pred_fault_type`: entero en `{0, 1, ..., 20}` (Tarea 2 — Diagnóstico; `0` = normal).

## Métricas y fórmula de puntuación objetiva (0–100)

- **Tarea 1 — Detección (`Score_Det`, 50 % del score objetivo):**
  - `FAR` (*False Alarm Rate*): proporción de falsas alarmas (`pred_fault_detected = 1`) en las 20 simulaciones normales (19.200 muestras). Se reporta también `FAR_pre_onset` (en las 160 muestras previas al fallo de las simulaciones con fallo) como diagnóstico adicional.
  - `DR` (*Detection Rate*): proporción de muestras post-fallo (`sample >= 161` en las 100 simulaciones con fallo, 80.000 muestras) detectadas como `1`.
  - `MDD` (*Mean Detection Delay*): media entre las 100 simulaciones con fallo del número de muestras transcurridas desde `sample = 161` hasta la primera alarma `pred_fault_detected = 1`. Si un fallo no se detecta en toda la simulación, se asigna la penalización máxima de **800 muestras** (40 horas).
  - Fórmula:
    $$\text{Score\_Det} = 100 \cdot (1 - \text{FAR})^2 \cdot \left(0.65 \cdot \text{DR} + 0.35 \cdot \max\left(0, 1 - \frac{\text{MDD}}{800}\right)\right)$$
  - El factor cuadrático $(1 - \text{FAR})^2$ penaliza con dureza los detectores ruidosos e impide obtener puntuación prediciendo siempre fallo (todo 1s → 0 puntos; todo 0s → 0 puntos).

- **Tarea 2 — Diagnóstico (`Score_Diag`, 50 % del score objetivo):**
  - `Macro_F1_21`: F1 macro sobre las 21 clases (`0..20`) evaluado en todas las muestras de test. Se reporta además `Macro_F1_20_post` (clases `1..20` en muestras post-fallo).
  - Fórmula:
    $$\text{Score\_Diag} = 100 \cdot \text{Macro\_F1\_21}$$

- **Puntuación objetiva combinada:**
  $$\text{Score\_Total} = 0.50 \cdot \text{Score\_Det} + 0.50 \cdot \text{Score\_Diag}$$

## Ejemplos de uso

```bash
# Evaluar una entrega con desglose por fallo
python3 evaluador/evaluator_tep.py \
  --predictions ejemplo_submission/predictions.csv \
  --labels privado/test_labels.csv.gz \
  --per-fault

# Generar ranking (leaderboard) de una carpeta con varios grupos
python3 evaluador/evaluator_tep.py \
  --leaderboard-dir ./entregas_grupos/ \
  --labels privado/test_labels.csv.gz
```

## Comprobación de formato para estudiantes (sin etiquetas)

Las etiquetas de test solo las tiene el profesorado. Para comprobar que vuestro `predictions.csv` tiene el formato correcto (columnas, número de filas, tipos enteros, rangos, sin NaN, sin duplicados y con todos los pares `(run_id, sample)` de `test_inputs.csv.gz`), usad el modo `--check-format`:

```bash
python3 evaluador/evaluator_tep.py \
  --check-format predictions.csv \
  --test-inputs data_publica/test_inputs.csv.gz
```

Devuelve `[FORMATO CORRECTO]` y código de salida 0, o `[FORMATO INCORRECTO]` con el detalle de los errores y código 1. Este modo no calcula ninguna puntuación.
