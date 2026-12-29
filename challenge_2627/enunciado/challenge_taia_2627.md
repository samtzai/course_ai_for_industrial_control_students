# Challenge TAIA 2026/27 — Reto Tennessee Eastman: Detección y Diagnóstico de Fallos en una Planta Química

**Asignatura:** Técnicas Avanzadas de Inteligencia Artificial (TAIA) — 3 ECTS  
**Titulación:** Máster en Ingeniería de Control, Automatización y Robótica (MINCAR) — EHU  
**Profesorado:** Artzai Picon y Patrick Vermander  
**Curso:** 2026/27  
**Modalidad:** Trabajo en grupo · **Peso en la nota final:** 30 %

---

## 1. Contexto y objetivo

En el control y supervisión de procesos industriales complejos, detectar una anomalía a tiempo —sin saturar al operador con falsas alarmas— e identificar qué fallo concreto está ocurriendo es crítico para la seguridad, la calidad del producto y la continuidad de la planta.

En este reto trabajaréis con el benchmark industrial clásico **Tennessee Eastman Process (TEP)**, una simulación realista de una planta química en lazo cerrado con cinco unidades principales (reactor, condensador, compresor de recirculación, separador y columna de *stripping*) monitorizada mediante **52 variables de proceso**.

Vuestro objetivo como grupo es diseñar, entrenar y validar un sistema de **detección y diagnóstico de fallos en PyTorch** capaz de operar de forma **causal** (usando solo información pasada y presente) sobre simulaciones de test no etiquetadas y, opcionalmente, añadir un asistente basado en **MCP + LLM local (Ollama)** para explicar las alarmas al operador de planta.

---

## 2. Descripción de los datos

Los datos proceden del conjunto extendido de simulaciones del proceso Tennessee Eastman publicado por:

> Rieth, C. A., Amsel, B. D., Tran, R., & Cook, M. B. (2017). *Additional Tennessee Eastman Process Simulation Data for Anomaly Detection Evaluation*. Harvard Dataverse, V1. https://doi.org/10.7910/DVN/6C3JR1  
> *(Simulador original: Downs, J. J., & Vogel, E. F., 1993, Computers & Chemical Engineering, 17(3), 245–255.)*

Los datos y el material del reto están en el repositorio público de la asignatura, en la carpeta [`challenge_2627/`](https://github.com/samtzai/course_ai_for_industrial_control_students/tree/main/challenge_2627):

```bash
git clone https://github.com/samtzai/course_ai_for_industrial_control_students.git
cd course_ai_for_industrial_control_students/challenge_2627
```

Dentro de `challenge_2627/` encontraréis `data_publica/` (los datos), `baseline/` (el código del baseline oficial en PyTorch), `evaluador/` (el script de comprobación de formato), `ejemplo_submission/` (una entrega de ejemplo con el formato correcto) y `colab_quickstart.ipynb` (cuaderno de inicio rápido para Google Colab).

La carpeta `data_publica/` contiene un subconjunto equilibrado, dividido estrictamente por simulación (`run_id`) para evitar fuga de datos:

| Archivo | Simulaciones (`run_id`) | Muestras / simulación | Filas totales | Descripción |
|---|---:|---:|---:|---|
| `train_normal.csv.gz` | 60 | 500 (25 h) | 30.000 | Operación normal (`is_fault = 0`, `fault_type = 0`) |
| `train_faulty.csv.gz` | 300 (15 × 20 fallos) | 500 (25 h) | 150.000 | Fallos 1–20; el fallo se introduce en `sample = 21` (1 h) |
| `val_normal.csv.gz` | 15 | 500 (25 h) | 7.500 | Operación normal para validación |
| `val_faulty.csv.gz` | 100 (5 × 20 fallos) | 500 (25 h) | 50.000 | Fallos 1–20 para validación; inicio en `sample = 21` |
| `test_inputs.csv.gz` | 120 (`T001`–`T120`) | 960 (48 h) | 115.200 | **Sin etiquetas** (mezcla barajada de simulaciones normales y con fallo) |

### Variables y muestreo
- **Periodo de muestreo:** 3 minutos por muestra (20 muestras/hora).
- **52 variables de proceso:**
  - `xmeas_1` … `xmeas_41`: 41 variables medidas (22 medidas continuas de proceso y 19 medidas de composición).
  - `xmv_1` … `xmv_11`: 11 variables manipuladas (señales de control/actuadores).
- **Etiquetas en `train_*` y `val_*`:**
  - `is_fault`: `0` en operación normal (incluidas las muestras previas a la aparición del fallo), `1` a partir del inicio del fallo.
  - `fault_type`: `0` en operación normal, `1..20` según el tipo de fallo activo.
- **Conjunto de test (`test_inputs.csv.gz`):** contiene 120 simulaciones de 48 horas (`sample = 1..960`) anonimizadas y barajadas (`T001`–`T120`). Las simulaciones con fallo comienzan en operación normal durante un periodo inicial antes de introducirse el fallo; **no asumáis** que el instante de inicio en test coincide con la muestra 21 de entrenamiento.
- **Carga en Python:** los archivos están comprimidos con gzip y `pandas` los lee directamente:

```python
import pandas as pd

DATA = "data_publica"  # desde challenge_2627/
train_normal = pd.read_csv(f"{DATA}/train_normal.csv.gz")
train_faulty = pd.read_csv(f"{DATA}/train_faulty.csv.gz")
val_normal   = pd.read_csv(f"{DATA}/val_normal.csv.gz")
val_faulty   = pd.read_csv(f"{DATA}/val_faulty.csv.gz")
test_inputs  = pd.read_csv(f"{DATA}/test_inputs.csv.gz")
feature_cols = [c for c in train_normal.columns if c.startswith(("xmeas_", "xmv_"))]
```

- **Nota técnica:** En la literatura de TEP, los fallos **3, 9 y 15** son conocidos por producir perturbaciones muy sutiles en las variables medidas. Se mantienen en el reto: se valorará especialmente vuestro análisis honesto de qué fallos detecta o confunde cada arquitectura y por qué.

---

## 3. Tareas del reto

### Tarea 1 — Detección de fallos (anomalías)
Predecir en cada instante `(run_id, sample)` si el proceso opera de forma normal (`0`) o presenta un fallo (`1`).
- **Enfoque recomendado:** entrenar el detector principalmente (o exclusivamente) con datos de **operación normal** (`train_normal.csv.gz`), por ejemplo mediante autoencoders (densos, convolucionales o recurrentes), VAEs, modelos de reconstrucción temporal o estadísticas multivariantes combinadas con suavizado causal (media móvil, EWMA, CUSUM).
- **Métricas de evaluación:**
  - **FAR (*False Alarm Rate*):** proporción de falsas alarmas en las simulaciones normales de test.
  - **DR (*Detection Rate*):** proporción de muestras post-fallo correctamente detectadas en las simulaciones con fallo.
  - **MDD (*Mean Detection Delay*):** retardo medio (en muestras y minutos) desde el inicio real del fallo hasta la primera alarma en cada simulación con fallo. Si una simulación con fallo no se detecta nunca, recibe la penalización máxima de **800 muestras** (40 horas).

### Tarea 2 — Diagnóstico de fallos
Clasificar en cada instante `(run_id, sample)` el estado del proceso entre **21 clases**: `0` (normal) o `1..20` (tipo de fallo).
- **Enfoque recomendado:** arquitecturas secuenciales o temporales en **PyTorch** (CNN 1D, LSTM/GRU, TCN, Transformer) operando de forma causal sobre ventanas temporales de la serie multivariante.
- **Métrica de evaluación:** **Macro F1** sobre las 21 clases (`0..20`) en todo el conjunto de test (se reportará también el Macro F1 sobre los fallos `1..20` en muestras post-fallo como métrica de análisis).

### Tarea 3 (Bonus, hasta +10 %) — Asistente de alarmas con MCP + Ollama
Construir un prototipo funcional que conecte vuestro sistema de detección/diagnóstico con un modelo de lenguaje local:
1. Un pequeño **servidor MCP en Python** (usando `FastMCP`) que exponga al menos una *tool* capaz de leer una ventana temporal de datos de una simulación (`run_id`, rango de muestras) y devolver las variables más desviadas respecto a la operación normal junto con la predicción del modelo.
2. Un cliente o flujo conectado a un **LLM local servido con Ollama** que invoque la *tool* MCP y genere para el operador de planta una explicación concisa de la alarma (qué variables se desvían, diagnóstico probable, nivel de confianza y recomendación de verificación).

> Este bonus reutiliza y extiende la demo vista en el Tema 05. Aporta hasta **+1,0 punto adicional (+10 %)** sobre la nota del reto, sin superar la calificación máxima de 10,0.

**Entrega del bonus:** no se demuestra en directo. Entregad el **código** del servidor MCP y del cliente, junto con un **vídeo corto (2–3 minutos)** que muestre el prototipo funcionando: la pregunta del operador, la llamada a la *tool* MCP y la explicación generada por el LLM local.

**Dónde ejecutarlo:** podéis elegir cualquiera de estas dos vías:
- **Ollama en vuestro portátil**, con un modelo pequeño (por ejemplo, de menos de 2 000 millones de parámetros) que funcione en CPU.
- **Ollama dentro de Google Colab**, instalándolo en la sesión. Tened en cuenta que las sesiones gratuitas de Colab son efímeras (se pierden al desconectarse) y tienen recursos limitados, así que guardad el código y grabad el vídeo durante la misma sesión.

El reto principal también puede realizarse íntegramente en **Google Colab**; el cuaderno `challenge_2627/colab_quickstart.ipynb` os guía paso a paso.

---

## 4. Formato de entrada, salida y entregables

### 4.1 Archivo de predicciones (`predictions.csv`)
Cada grupo entregará un único archivo CSV llamado `predictions.csv` (puede comprimirse como `predictions.csv.gz`) con exactamente **115.200 filas** (correspondientes a cada par `(run_id, sample)` de `test_inputs.csv.gz`) y las siguientes **4 columnas obligatorias**:

```csv
run_id,sample,pred_fault_detected,pred_fault_type
T001,1,0,0
T001,2,0,0
...
```

- `run_id`: cadena (`T001` … `T120`).
- `sample`: entero (`1` … `960`).
- `pred_fault_detected`: entero en `{0, 1}` (Tarea 1).
- `pred_fault_type`: entero en `{0, 1, ..., 20}` (Tarea 2).
- No se admiten valores `NaN`, filas duplicadas ni pares `(run_id, sample)` faltantes.

Antes de entregar, comprobad el formato sin necesidad de etiquetas (que solo tiene el profesorado):

```bash
python3 evaluador/evaluator_tep.py --check-format predictions.csv --test-inputs data_publica/test_inputs.csv.gz
```

### 4.2 Paquete completo de entrega (por grupo)
1. **`predictions.csv`** con las predicciones sobre `test_inputs.csv.gz`.
2. **Código fuente reproducible** (repositorio o archivo comprimido) en **PyTorch**, con `README.md` de instrucciones de ejecución, `requirements.txt` y semillas fijadas. Si realizáis el bonus, incluir el servidor MCP, el script/ejemplo de interacción con Ollama y el **vídeo corto (2–3 minutos)** del prototipo (o un enlace a él).
3. **Memoria técnica en Markdown (`memoria.md`)**: máximo recomendado 2.500–3.500 palabras (más figuras/tablas), redactada **con vuestras propias palabras**, explicando:
   - Comprensión del problema y preprocesado (cómo evitasteis fugas de datos y cómo tratasteis la causalidad).
   - Decisiones de diseño para Detección y Diagnóstico (arquitecturas probadas, selección de umbral, ablaciones en validación).
   - Análisis de errores (qué fallos cuestan más y por qué desde el punto de vista de control de procesos).
   - *(Opcional)* Diseño y ejemplo de salida del servidor MCP + Ollama.
4. **Presentación oral** en clase (10–12 minutos + preguntas).

---

## 5. Evaluación, puntuación objetiva y leaderboard

### 5.1 Puntuación objetiva del evaluador (0–100)
Todas las entregas se evalúan automáticamente sobre el test oculto con el script oficial `evaluator_tep.py`:

- **Sub-puntuación de Detección (`Score_Det`, peso 50 %):**
  $$\text{Score\_Det} = 100 \cdot (1 - \text{FAR})^2 \cdot \left(0.65 \cdot \text{DR} + 0.35 \cdot \max\left(0, 1 - \frac{\text{MDD}}{800}\right)\right)$$
- **Sub-puntuación de Diagnóstico (`Score_Diag`, peso 50 %):**
  $$\text{Score\_Diag} = 100 \cdot \text{Macro\_F1}_{21}$$
- **Puntuación objetiva combinada:**
  $$\text{Score\_Total} = 0.50 \cdot \text{Score\_Det} + 0.50 \cdot \text{Score\_Diag}$$

El factor $(1 - \text{FAR})^2$ penaliza fuertemente las falsas alarmas (predecir todo `1` o todo `0` obtiene `Score_Det = 0`).

### 5.2 Referencia a batir (Baseline oficial) y Leaderboard
Se publicará un **leaderboard entre grupos** ordenado por `Score_Total`.

El **código del baseline oficial** está disponible en `challenge_2627/baseline/` (`baseline_tep.py` y su `README.md`), como punto de partida que podéis estudiar y mejorar:

```bash
python3 baseline/baseline_tep.py --data-dir data_publica --out-csv predictions.csv
```

Este baseline (Autoencoder denso entrenado solo en normal + CNN-1D causal de ventana 20) obtiene en el test oculto:
- **`Score_Total = 79,44 / 100`** (`Score_Det = 73,9` con FAR = 0,95 %, DR = 65,77 %, MDD = 166,6 min; `Score_Diag = 85,0` con Macro-F1(21) = 0,8498).

Superar este baseline de forma sólida y bien justificada es un objetivo realista y excelente punto de partida.

### 5.3 Rúbrica de evaluación

| Criterio | Peso | Qué se evalúa |
|---|---:|---|
| 1. Resultados en test oculto y análisis de errores | **40 %** | Puntuación objetiva (`Score_Total`) respecto al baseline/leaderboard y diagnóstico crítico de fallos difíciles |
| 2. Metodología, rigor experimental y código | **20 %** | Ausencia de fuga de datos, causalidad, ablaciones en validación, reproducibilidad en PyTorch |
| 3. Memoria técnica en Markdown (palabras propias) | **20 %** | Claridad, comprensión conceptual real y explicación propia (sin texto genérico o de aspecto generado por IA) |
| 4. Presentación oral y defensa | **20 %** | Síntesis visual, claridad expositiva y respuestas a preguntas técnicas del profesorado |
| **Bonus (opcional):** MCP + Ollama | **hasta +10 %** | Servidor `FastMCP` funcional + integración con Ollama explicando alarmas al operador, entregados con código y vídeo corto de 2–3 minutos (tope nota final 10,0) |

---

## 6. Calendario y entregas

- **Apertura del reto:** viernes **26/02/2027**
- **Fecha límite ordinaria de entrega:** jueves **18/03/2027 a las 23:59**
- **Cierre definitivo (*hard cut-off*):** viernes **19/03/2027 a las 14:00** *(las entregas entre el 18/03 23:59 y el 19/03 14:00 estarán sujetas a penalización por retraso; tras las 14:00 no se aceptarán entregas)*
- **Presentaciones en clase:** viernes **19/03/2027, de 15:00 a 18:00**

---

## 7. Normas obligatorias

1. **Prohibido usar etiquetas de test:** queda terminantemente prohibido buscar, descargar o cruzar `test_inputs.csv.gz` con el dataset original de Harvard Dataverse o cualquier copia externa para inferir etiquetas. Cualquier intento supondrá un 0 en el reto.
2. **Solo PyTorch:** todo el código de redes neuronales debe implementarse en **PyTorch** (no se permite TensorFlow ni Keras). Se permiten librerías estándar de apoyo científico (`numpy`, `pandas`, `scipy`, `scikit-learn`).
3. **Causalidad y no fuga de datos:** las predicciones en la muestra $t$ de una simulación de test solo pueden depender de las muestras $\le t$ de esa simulación (sin mirar el futuro ni mezclar simulaciones).
4. **Reproducibilidad:** el código entregado debe poder ejecutarse de principio a fin y regenerar las predicciones entregadas.
5. **Autoría y palabras propias:** la memoria debe reflejar vuestra propia comprensión conceptual. Las explicaciones genéricas o con redacción típica de IA generativa serán penalizadas aunque sean técnicamente correctas.
