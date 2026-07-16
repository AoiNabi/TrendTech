import streamlit as st
import matplotlib.pyplot as plt

from utils.loader import cargar_dataset


# CONFIGURACIÓN

st.set_page_config(
    page_title="Exploración",
    layout="wide"
)


# CARGA DE DATOS

df = cargar_dataset()


# ENCABEZADO

st.title("Exploración de datos")

st.write(
"""
Esta sección permite analizar el comportamiento de los productos
tecnológicos registrados en el marketplace mediante filtros y
visualizaciones interactivas.
"""
)


st.divider()


# FILTROS

st.subheader("Filtros de análisis")


col1, col2, col3 = st.columns(3)


with col1:

    categorias = [
        "Todas"
    ] + sorted(
        df["categoria"]
        .unique()
        .tolist()
    )


    categoria_seleccionada = st.selectbox(
        "Categoría",
        categorias
    )


with col2:

    marcas = [
        "Todas"
    ] + sorted(
        df["marca"]
        .unique()
        .tolist()
    )


    marca_seleccionada = st.selectbox(
        "Marca",
        marcas
    )


with col3:

    rango_precio = st.slider(
        "Rango de precio",
        int(df["precio"].min()),
        int(df["precio"].max()),
        (
            int(df["precio"].min()),
            int(df["precio"].max())
        )
    )



# APLICACIÓN DE FILTROS

df_filtrado = df.copy()


if categoria_seleccionada != "Todas":

    df_filtrado = df_filtrado[
        df_filtrado["categoria"]
        == categoria_seleccionada
    ]


if marca_seleccionada != "Todas":

    df_filtrado = df_filtrado[
        df_filtrado["marca"]
        == marca_seleccionada
    ]


df_filtrado = df_filtrado[
    (df_filtrado["precio"] >= rango_precio[0])
    &
    (df_filtrado["precio"] <= rango_precio[1])
]


st.divider()


# INDICADORES FILTRADOS

st.subheader(
    "Resumen del filtro seleccionado"
)


a, b, c, d = st.columns(4)


with a:

    st.metric(
        "Productos encontrados",
        len(df_filtrado)
    )


with b:

    st.metric(
        "Precio promedio",
        f"S/ {round(df_filtrado['precio'].mean(),2)}"
    )


with c:

    st.metric(
        "Rating promedio",
        round(
            df_filtrado["rating"].mean(),
            2
        )
    )


with d:

    st.metric(
        "Tendencia promedio",
        round(
            df_filtrado["indice_tendencia"].mean(),
            2
        )
    )


st.divider()


# TABLA DE DATOS

st.subheader(
    "Productos encontrados"
)


st.dataframe(

    df_filtrado[
        [
            "categoria",
            "marca",
            "precio",
            "rating",
            "sentimiento",
            "stock",
            "indice_tendencia"
        ]
    ],

    use_container_width=True

)


st.divider()


# VISUALIZACIONES

col1, col2 = st.columns(2)



# -----------------------------------------------------

with col1:

    st.subheader(
        "Distribución de precios"
    )


    fig, ax = plt.subplots(
        figsize=(7,4)
    )


    ax.hist(
        df_filtrado["precio"],
        bins=20
    )


    ax.set_xlabel(
        "Precio"
    )


    ax.set_ylabel(
        "Cantidad"
    )


    st.pyplot(fig)



# -----------------------------------------------------

with col2:

    st.subheader(
        "Tendencia por categoría"
    )


    tendencia = (

        df_filtrado
        .groupby("categoria")
        ["indice_tendencia"]
        .mean()
        .sort_values(
            ascending=False
        )

    )


    fig, ax = plt.subplots(
        figsize=(7,4)
    )


    ax.bar(
        tendencia.index,
        tendencia.values
    )


    plt.xticks(
        rotation=45,
        ha="right"
    )


    ax.set_ylabel(
        "Índice promedio"
    )


    st.pyplot(fig)



st.divider()


# RELACIÓN ENTRE VARIABLES

st.subheader(
    "Relación entre precio y tendencia"
)


fig, ax = plt.subplots(
    figsize=(9,4)
)


ax.scatter(
    df_filtrado["precio"],
    df_filtrado["indice_tendencia"],
    alpha=0.4
)


ax.set_xlabel(
    "Precio"
)


ax.set_ylabel(
    "Índice de tendencia"
)


st.pyplot(fig)


st.caption(
"""
La visualización permite observar si existen patrones entre
el precio de los productos y su nivel de tendencia estimado.
"""
)