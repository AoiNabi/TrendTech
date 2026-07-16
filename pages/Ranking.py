import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt


from utils.loader import (
    cargar_resultados
)


# CONFIGURACIÓN

st.set_page_config(
    page_title="Ranking",
    layout="wide"
)


# CARGA DE DATOS

df = cargar_resultados()


# ENCABEZADO

st.title("Ranking de productos")

st.write(
"""
Esta sección permite identificar los productos con mayor potencial
según la estimación realizada por el modelo predictivo.

Los productos se ordenan utilizando el índice de tendencia calculado
durante la fase de evaluación del modelo.
"""
)


st.divider()


# FILTROS

st.subheader(
    "Filtros de ranking"
)


col1, col2 = st.columns(2)


with col1:

    categorias = [
        "Todas"
    ] + sorted(
        df["categoria"]
        .unique()
        .tolist()
    )


    categoria = st.selectbox(
        "Categoría",
        categorias
    )


with col2:

    cantidad = st.slider(
        "Cantidad de productos a mostrar",
        min_value=5,
        max_value=50,
        value=10
    )



# FILTRADO

df_rank = df.copy()


if categoria != "Todas":

    df_rank = df_rank[
        df_rank["categoria"]
        == categoria
    ]



df_rank = (
    df_rank
    .sort_values(
        "prediccion",
        ascending=False
    )
    .head(cantidad)
)



st.divider()


# TABLA PRINCIPAL

st.subheader(
    "Productos con mayor potencial"
)


st.dataframe(

    df_rank[
        [
            "categoria",
            "marca",
            "precio",
            "rating",
            "sentimiento",
            "stock",
            "prediccion",
            "categoria_tendencia"
        ]
    ],

    use_container_width=True

)



st.divider()


# VISUALIZACIÓN

st.subheader(
    "Comparación de productos"
)


fig, ax = plt.subplots(
    figsize=(10,5)
)


productos = (
    df_rank
    .reset_index()
    .index
    .astype(str)
)


ax.bar(
    productos,
    df_rank["prediccion"]
)


ax.set_xlabel(
    "Producto"
)


ax.set_ylabel(
    "Índice de tendencia"
)


st.pyplot(fig)



st.caption(
"""
Los valores representan la estimación realizada por el modelo.
Un índice mayor indica mejores condiciones según las variables
consideradas durante el entrenamiento.
"""
)



st.divider()


# RESUMEN

st.subheader(
    "Resumen del ranking"
)


mejor_producto = df_rank.iloc[0]


r1, r2, r3 = st.columns(3)



with r1:

    st.metric(
        "Producto destacado",
        mejor_producto["categoria"]
    )


with r2:

    st.metric(
        "Índice obtenido",
        round(
            mejor_producto["prediccion"],
            2
        )
    )


with r3:

    st.metric(
        "Nivel",
        mejor_producto["categoria_tendencia"]
    )



st.info(
f"""
Dentro de los productos evaluados, la alternativa con mayor índice
estimado pertenece a la categoría **{mejor_producto['categoria']}**.

Este resultado permite identificar productos que podrían ser
priorizados para análisis comercial, promoción o abastecimiento.
"""
)