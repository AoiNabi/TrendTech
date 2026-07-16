import streamlit as st
import matplotlib.pyplot as plt

from utils.loader import (
    cargar_dataset,
    cargar_resultados,
    obtener_resumen
)


# CONFIGURACIÓN

st.set_page_config(
    page_title="Panel",
    layout="wide"
)


# CARGA DE DATOS

df = cargar_dataset()

resultados = cargar_resultados()

resumen = obtener_resumen()


# ENCABEZADO

st.title("Panel Ejecutivo")

st.write(
"""
Vista general del comportamiento del marketplace tecnológico.
Esta sección permite identificar patrones generales del mercado,
categorías relevantes y comportamiento de los productos analizados.
"""
)


st.divider()


# INDICADORES

st.subheader("Indicadores generales")


c1, c2, c3, c4 = st.columns(4)


with c1:

    st.metric(
        "Productos",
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
        "Tendencia promedio",
        round(
            resumen["tendencia_promedio"],
            2
        )
    )


st.divider()


# DISTRIBUCIÓN DE CATEGORÍAS

col1, col2 = st.columns(2)


with col1:

    st.subheader(
        "Productos por categoría"
    )


    categorias = (
        df["categoria"]
        .value_counts()
    )


    fig, ax = plt.subplots(
        figsize=(7,4)
    )


    ax.bar(
        categorias.index,
        categorias.values
    )


    plt.xticks(
        rotation=45,
        ha="right"
    )


    ax.set_ylabel(
        "Cantidad de productos"
    )


    st.pyplot(fig)


    st.caption(
    """
    Permite identificar las categorías con mayor presencia dentro
    del mercado analizado.
    """
    )



# DISTRIBUCIÓN DE PRECIO


with col2:

    st.subheader(
        "Distribución de precios"
    )


    fig, ax = plt.subplots(
        figsize=(7,4)
    )


    ax.hist(
        df["precio"],
        bins=25
    )


    ax.set_xlabel(
        "Precio"
    )


    ax.set_ylabel(
        "Cantidad"
    )


    st.pyplot(fig)


    st.caption(
    """
    Permite observar los rangos de precio donde se concentra
    la oferta de productos.
    """
    )


st.divider()


# ANÁLISIS DE VALORACIÓN

col3, col4 = st.columns(2)


with col3:

    st.subheader(
        "Rating promedio por categoría"
    )


    rating_categoria = (
        df.groupby("categoria")
        ["rating"]
        .mean()
        .sort_values(
            ascending=False
        )
    )


    fig, ax = plt.subplots(
        figsize=(7,4)
    )


    ax.bar(
        rating_categoria.index,
        rating_categoria.values
    )


    plt.xticks(
        rotation=45,
        ha="right"
    )


    ax.set_ylabel(
        "Rating promedio"
    )


    st.pyplot(fig)



with col4:

    st.subheader(
        "Tendencia promedio por categoría"
    )


    tendencia_categoria = (
        resultados
        .groupby("categoria")
        ["prediccion"]
        .mean()
        .sort_values(
            ascending=False
        )
    )


    fig, ax = plt.subplots(
        figsize=(7,4)
    )


    ax.bar(
        tendencia_categoria.index,
        tendencia_categoria.values
    )


    plt.xticks(
        rotation=45,
        ha="right"
    )


    ax.set_ylabel(
        "Índice estimado"
    )


    st.pyplot(fig)


st.divider()


# INTERPRETACIÓN

st.subheader(
    "Interpretación general"
)


categoria_destacada = (
    tendencia_categoria
    .idxmax()
)


valor = round(
    tendencia_categoria.max(),
    2
)


st.info(
f"""
La categoría con mayor tendencia promedio estimada es:

**{categoria_destacada}**

con un índice promedio de **{valor}**.

Este resultado indica que, dentro del conjunto analizado,
esta categoría presenta mejores condiciones según las variables
consideradas por el modelo.
"""
)