# TrendTech Analytics

Sistema de predicción de tendencias para productos tecnológicos mediante modelos de aprendizaje automático.

---

# Guía de instalación y uso

El proyecto se desarrolla en tres etapas:

1. Generación del conjunto de datos.
2. Entrenamiento del modelo de aprendizaje automático.
3. Ejecución de la aplicación web.

---

# Requisitos

Se recomienda contar con:

- Python 3.12 o superior
- Git
- Visual Studio Code (opcional)
- Google Colab (para ejecutar los notebooks)

---

# Clonar el repositorio

```bash
git clone https://github.com/USUARIO/REPOSITORIO.git
```

Ingresar al proyecto.

```bash
cd pseuML
```

---

# Crear un entorno virtual

## Windows

```bash
python -m venv .venv
```

Activar el entorno virtual.

```bash
.venv\Scripts\activate
```

---

# Instalar dependencias

```bash
pip install -r requirements.txt
```

---

# Etapa 1: Generación del dataset

Abrir el Notebook 1 en Google Colab.

Este notebook genera un conjunto de datos simulado de productos tecnológicos pertenecientes a un marketplace digital.

Durante su ejecución se crean variables como:

- Categoría
- Marca
- Precio
- Rating
- Sentimiento
- Stock
- Ventas
- Índice de tendencia
- Segmento de precio

Al finalizar se obtiene el archivo:

```
marketplace_mvp_dataset.csv
```

Copiar este archivo dentro de:

```
data/
```

La estructura debe quedar:

```
data/
└── marketplace_mvp_dataset.csv
```

---

# Etapa 2: Entrenamiento del modelo

Abrir el Notebook 2 en Google Colab.

Este notebook realiza las siguientes tareas:

- Carga del dataset.
- Limpieza de datos.
- Codificación de variables categóricas.
- División entrenamiento/prueba.
- Entrenamiento de:
  - Random Forest
  - SVM
  - XGBoost
- Evaluación mediante RMSE y R².
- Selección del mejor modelo.
- Exportación del modelo y sus artefactos.

Al finalizar se generan los siguientes archivos:

```
modelo_xgboost.json

features.pkl

label_categoria.pkl

label_marca.pkl

label_segmento.pkl

info_modelo.json

resultados_modelo_xgboost.csv
```

Copiar todos los archivos dentro de:

```
models/
```

La carpeta debe quedar de la siguiente manera:

```
models/

modelo_xgboost.json

features.pkl

label_categoria.pkl

label_marca.pkl

label_segmento.pkl

info_modelo.json

resultados_modelo_xgboost.csv
```

---

# Verificar la estructura del proyecto

Antes de ejecutar la aplicación, verificar que el proyecto tenga la siguiente estructura:

```
pseuML/

│

├── app.py

├── requirements.txt

│

├── data/

│ └── marketplace_mvp_dataset.csv

│

├── models/

│ ├── modelo_xgboost.json

│ ├── features.pkl

│ ├── info_modelo.json

│ ├── label_categoria.pkl

│ ├── label_marca.pkl

│ ├── label_segmento.pkl

│ └── resultados_modelo_xgboost.csv

│

├── pages/

├── utils/
```

---

# Ejecutar la aplicación

Desde la carpeta principal ejecutar:

```bash
streamlit run app.py
```

Streamlit iniciará un servidor local y mostrará una dirección similar a:

```
http://localhost:8501
```

Abrir esa dirección en el navegador.

---

# Funcionalidades del sistema

La aplicación permite:

- Consultar información general del conjunto de datos.
- Visualizar indicadores del marketplace.
- Explorar el dataset.
- Realizar predicciones de tendencia.
- Visualizar el ranking de productos.
- Exportar reportes.
- Consultar información técnica del modelo.

---

# Modelo utilizado

El algoritmo finalmente seleccionado fue:

**XGBoost**

Variables utilizadas:

- Precio
- Rating
- Sentimiento
- Stock
- Categoría
- Marca
- Segmento de precio

---

# Métricas obtenidas

| Modelo | RMSE | R² |
|---------|------|------|
| Random Forest | 6.68 | 0.9480 |
| XGBoost | **6.66** | **0.9484** |
| SVM | 29.01 | 0.0209 |

---

# Observaciones

El MVP utiliza un conjunto de datos simulado debido a las limitaciones encontradas durante la integración con la API de Mercado Libre.

La arquitectura fue diseñada para facilitar una futura incorporación de datos reales sin modificar el funcionamiento general de la aplicación.

---

# Autor

Proyecto desarrollado como parte de un trabajo de Ingeniería de Software.