# Ejemplo de entrega válida (`ejemplo_submission/`)

`predictions.csv` ha sido generado ejecutando `baseline/baseline_tep.py` y supera todas las comprobaciones del evaluador oficial (`evaluador/evaluator_tep.py`).

## Esquema

- **Filas:** 115.200 (120 simulaciones `T001`–`T120` × 960 muestras, más 1 fila de cabecera = 115.201 líneas).
- **Columnas obligatorias:** `run_id,sample,pred_fault_detected,pred_fault_type`
  - `run_id`: `T001` … `T120`
  - `sample`: entero `1` … `960`
  - `pred_fault_detected`: `0` (normal) o `1` (alarma/fallo)
  - `pred_fault_type`: entero `0` (normal) o `1..20` (tipo de fallo)

## Comprobación rápida de formato (lado estudiante)

```python
import pandas as pd

pred = pd.read_csv("ejemplo_submission/predictions.csv")
test = pd.read_csv("data_publica/test_inputs.csv.gz", usecols=["run_id", "sample"])

assert list(pred.columns) == ["run_id", "sample", "pred_fault_detected", "pred_fault_type"]
assert len(pred) == len(test) == 115200
assert not pred.isna().any().any()
assert set(pred["pred_fault_detected"].unique()).issubset({0, 1})
assert set(pred["pred_fault_type"].unique()).issubset(set(range(21)))
print("Formato correcto.")
```
