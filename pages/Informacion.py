import streamlit as st

from utils.loader import (
    cargar_info_modelo,
    cargar_features
)


# CONFIGURACIÓN

st.set_page_config(
    page_title="Información",
    layout="wide"
)


# CARGA DE INFORMACIÓN

info = cargar_info_modelo()

features = cargar_features()


# ENCABEZADO

st.title("Información del sistema")

st.write(
"""
En esta sección se presenta información técnica relacionada con
el modelo predictivo utilizado por TrendTech Analytics.

El objetivo es proporcionar transparencia sobre el funcionamiento,
las variables utilizadas y el rendimiento obtenido durante la etapa
de entrenamiento.
"""
)


st.divider()


# MODELO

st.subheader(
    "Modelo predictivo"
)


c1, c2, c3 = st.columns(3)


with c1:

    st.metric(
        "Algoritmo",
        info["modelo"]
    )


with c2:

    st.metric(
        "Número de estimadores",
        info["n_estimators"]
    )


with c3:

    st.metric(
        "Profundidad máxima",
        info["max_depth"]
    )



st.divider()


# CONFIGURACIÓN DEL ENTRENAMIENTO

st.subheader(
    "Configuración del entrenamiento"
)


a, b, c = st.columns(3)


with a:

    st.metric(
        "Registros entrenamiento",
        info["train_size"]
    )


with b:

    st.metric(
        "Registros evaluación",
        info["test_size"]
    )


with c:

    st.metric(
        "Learning rate",
        info["learning_rate"]
    )


st.divider()


# RENDIMIENTO

st.subheader(
    "Evaluación del modelo"
)


m1, m2 = st.columns(2)


with m1:

    st.metric(
        "RMSE",
        round(
            info["rmse"],
            4
        )
    )


with m2:

    st.metric(
        "Coeficiente R²",
        round(
            info["r2"],
            4
        )
    )


st.info(
f"""
El modelo obtuvo un coeficiente R² de {round(info['r2'],4)},
lo que indica una alta capacidad para explicar la variabilidad
del índice de tendencia dentro del conjunto evaluado.
"""
)


st.divider()


# VARIABLES

st.subheader(
    "Variables utilizadas"
)


st.write(
"""
El modelo utiliza las siguientes características del producto
para realizar la estimación:
"""
)


for variable in features:

    st.write(
        f"- {variable}"
    )


st.divider()


# FLUJO DEL MODELO

st.subheader(
    "Funcionamiento general"
)


st.markdown(
"""
**Entrada**

El usuario proporciona las características comerciales de un producto.

↓

**Transformación**

Las variables categóricas son convertidas a valores numéricos utilizando
los mismos codificadores utilizados durante el entrenamiento.

↓

**Predicción**

El modelo XGBoost procesa la información y calcula un índice de tendencia.

↓

**Interpretación**

El resultado numérico es transformado en una recomendación comprensible
para apoyar la toma de decisiones.
"""
)


st.divider()


# ARQUITECTURA

st.subheader(
    "Arquitectura del sistema"
)


st.code(
"""
Usuario
  |
  |
Streamlit
  |
  |
Carga de datos y recursos
  |
  |
Preprocesamiento
(Label Encoding)
  |
  |
Modelo XGBoost
  |
  |
Predicción de tendencia
  |
  |
Interpretación del resultado
"""
)


st.caption(
"""
TrendTech Analytics integra técnicas de aprendizaje automático
dentro de una interfaz interactiva para transformar predicciones
en información útil para la toma de decisiones.
"""
)