# Challenge TAIA 2026/27 · Reto Tennessee Eastman

Detección y diagnóstico de fallos en una planta química (Tennessee Eastman Process), trabajo en grupo. Peso: 30 % de la nota final.

**Empezad por el enunciado:** [`enunciado/challenge_taia_2627.md`](./enunciado/challenge_taia_2627.md) (también en [PDF](./enunciado/challenge_taia_2627.pdf)).

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/samtzai/course_ai_for_industrial_control_students/blob/main/challenge_2627/colab_quickstart.ipynb)

## Contenido

| Ruta | Qué es |
|---|---|
| [`enunciado/`](./enunciado/) | Enunciado del reto (Markdown y PDF): tareas, formato de entrega, evaluación, rúbrica y calendario |
| [`data_publica/`](./data_publica/) | Datos públicos: entrenamiento y validación etiquetados, y `test_inputs.csv.gz` sin etiquetas |
| [`baseline/`](./baseline/) | Código del baseline oficial en PyTorch (autoencoder denso + CNN 1D causal), 79,44/100 en el test oculto |
| [`evaluador/`](./evaluador/) | `evaluator_tep.py`. Los alumnos pueden usar el modo `--check-format` para validar `predictions.csv` sin etiquetas |
| [`ejemplo_submission/`](./ejemplo_submission/) | `predictions.csv` generado por el baseline, como ejemplo del formato de entrega |
| [`colab_quickstart.ipynb`](./colab_quickstart.ipynb) | Inicio rápido en Google Colab: descarga, carga de datos, baseline y comprobación de formato, más Ollama para el bonus |

## Uso rápido

```bash
git clone https://github.com/samtzai/course_ai_for_industrial_control_students.git
cd course_ai_for_industrial_control_students/challenge_2627

python3 baseline/baseline_tep.py --data-dir data_publica --out-csv predictions.csv
python3 evaluador/evaluator_tep.py --check-format predictions.csv --test-inputs data_publica/test_inputs.csv.gz
```

Dependencias: `torch`, `numpy`, `pandas`, `scikit-learn`. Todo el código de redes neuronales debe ser en **PyTorch**.

## Fechas

- Apertura: viernes 26/02/2027
- Entrega ordinaria: jueves 18/03/2027, 23:59
- Cierre definitivo: viernes 19/03/2027, 14:00
- Presentaciones: viernes 19/03/2027, 15:00–18:00
