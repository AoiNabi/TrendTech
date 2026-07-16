import streamlit as st

from utils.loader import (
    obtener_resumen,
    cargar_info_modelo
)


# CONFIGURACIÓN

st.set_page_config(
    page_title="Inicio",
    page_icon="",
    layout="wide"
)


# CARGA DE INFORMACIÓN

resumen = obtener_resumen()

info_modelo = cargar_info_modelo()


# ENCABEZADO

st.title("TrendTech Analytics")

st.subheader(
    "Sistema de predicción de tendencias para productos tecnológicos"
)

st.markdown("---")


# PRESENTACIÓN

st.markdown(
"""
## Descripción

TrendTech Analytics es un sistema de apoyo a la toma de decisiones
comerciales orientado a vendedores de productos tecnológicos que
participan en marketplaces digitales.

La plataforma utiliza modelos de aprendizaje automático para analizar
características comerciales de productos y estimar su nivel de tendencia,
permitiendo identificar oportunidades potenciales de mercado.
"""
)


st.markdown(
"""
## Objetivo del sistema

Facilitar la identificación de productos tecnológicos con mayor potencial
comercial mediante el análisis de variables como precio, valoración de
usuarios, percepción del mercado, disponibilidad de stock y características
del producto.
"""
)


st.markdown("---")


# RESUMEN DEL DATASET

st.subheader("Resumen del mercado analizado")


c1, c2, c3, c4 = st.columns(4)


with c1:

    st.metric(
        "Productos analizados",
        f"{resumen['productos']:,}"
    )


with c2:

    st.metric(
        "Categorías",
        resumen["categorias"]
    )


with c3:

    st.metric(
        "Precio promedio",
        f"S/ {resumen['precio_promedio']}"
    )


with c4:

    st.metric(
        "Valoración promedio",
        resumen["rating_promedio"]
    )


st.markdown("---")


# MODELO UTILIZADO

st.subheader("Modelo predictivo")


m1, m2, m3, m4 = st.columns(4)


with m1:

    st.metric(
        "Modelo",
        info_modelo["modelo"]
    )


with m2:

    st.metric(
        "R²",
        round(info_modelo["r2"], 4)
    )


with m3:

    st.metric(
        "RMSE",
        round(info_modelo["rmse"], 2)
    )


with m4:

    st.metric(
        "Variables",
        len(info_modelo["variables"])
    )


st.caption(
"""
El modelo fue entrenado utilizando información histórica de productos
y variables relacionadas con características comerciales del mercado.
"""
)


st.markdown("---")


# FLUJO DEL SISTEMA

st.subheader("Flujo general del sistema")


st.markdown(
"""
**1. Preparación de información**

Se recopilan y organizan los datos de productos tecnológicos.

↓

**2. Procesamiento de datos**

Las variables son limpiadas y transformadas para ser utilizadas
por el modelo predictivo.

↓

**3. Predicción mediante aprendizaje automático**

El modelo analiza las características del producto y estima un
índice de tendencia comercial.

↓

**4. Interpretación de resultados**

El sistema transforma la predicción en información comprensible
para apoyar decisiones comerciales.

↓

**5. Priorización de oportunidades**

El vendedor puede comparar productos y seleccionar aquellos con
mayor potencial.
"""
)


st.markdown("---")


# BENEFICIOS

col1, col2 = st.columns(2)


with col1:

    st.markdown(
"""
## Beneficios para el usuario

- Identificación de productos con mayor potencial.

- Análisis comparativo entre categorías.

- Evaluación de oportunidades comerciales.

- Apoyo en decisiones de inventario.

- Reducción de decisiones basadas únicamente en intuición.
"""
)


with col2:

    st.markdown(
"""
## Variables consideradas

El modelo utiliza las siguientes características:

- Precio del producto.

- Valoración promedio.

- Análisis de sentimiento.

- Stock disponible.

- Categoría.

- Marca.

- Segmento de precio.
"""
)


st.markdown("---")


# ESTADO DEL SISTEMA

st.subheader("Estado del sistema")


e1, e2, e3 = st.columns(3)


with e1:

    st.success(
        "Modelo cargado correctamente."
    )


with e2:

    st.success(
        "Datos disponibles."
    )


with e3:

    st.success(
        "Sistema preparado para predicción."
    )


st.markdown("---")


# PIE

st.caption(
"""
TrendTech Analytics

MVP desarrollado para la predicción de tendencias de productos tecnológicos
mediante modelos de aprendizaje automático.
"""
)