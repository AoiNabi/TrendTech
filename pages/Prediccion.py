import streamlit as st
import pandas as pd


from utils.loader import (
    cargar_modelo,
    cargar_encoders,
    cargar_features,
    obtener_opciones
)


# CONFIGURACIÓN

st.set_page_config(
    page_title="Predicción",
    layout="wide"
)


# CARGA DE RECURSOS

modelo = cargar_modelo()

encoders = cargar_encoders()

features = cargar_features()

opciones = obtener_opciones()


# ENCABEZADO

st.title("Predicción de tendencia")

st.write(
"""
Este módulo permite estimar el potencial comercial de un producto
tecnológico utilizando el modelo predictivo entrenado.

Ingrese las características del producto para obtener una evaluación
basada en patrones identificados en el mercado analizado.
"""
)


st.divider()


# DATOS DEL PRODUCTO

st.subheader(
    "Información del producto"
)


col1, col2 = st.columns(2)



with col1:

    categoria = st.selectbox(
        "Categoría",
        opciones["categorias"]
    )


    marca = st.selectbox(
        "Marca",
        opciones["marcas"]
    )


    precio = st.number_input(
        "Precio del producto",
        min_value=0,
        value=500
    )


    stock = st.number_input(
        "Stock disponible",
        min_value=0,
        value=50
    )



with col2:

    rating = st.slider(
        "Valoración promedio",
        min_value=1.0,
        max_value=5.0,
        value=4.5,
        step=0.1
    )


    sentimiento_texto = st.selectbox(
        "Percepción de comentarios",
        [
            "Muy negativo",
            "Negativo",
            "Neutral",
            "Positivo",
            "Muy positivo"
        ]
    )


    segmento = st.selectbox(
        "Segmento de precio",
        opciones["segmentos"]
    )


# TRANSFORMACIÓN DEL SENTIMIENTO

map_sentimiento = {

    "Muy negativo": -1.0,

    "Negativo": -0.5,

    "Neutral": 0.0,

    "Positivo": 0.5,

    "Muy positivo": 1.0

}


sentimiento = map_sentimiento[
    sentimiento_texto
]


st.divider()


# PREDICCIÓN

if st.button(
    "Realizar evaluación",
    use_container_width=True
):


    categoria_enc = (
        encoders["categoria"]
        .transform(
            [categoria]
        )[0]
    )


    marca_enc = (
        encoders["marca"]
        .transform(
            [marca]
        )[0]
    )


    segmento_enc = (
        encoders["segmento"]
        .transform(
            [segmento]
        )[0]
    )


    entrada = pd.DataFrame(
        [
            {

                "precio": precio,

                "rating": rating,

                "sentimiento": sentimiento,

                "stock": stock,

                "categoria_enc": categoria_enc,

                "marca_enc": marca_enc,

                "segmento_enc": segmento_enc

            }
        ]
    )


    entrada = entrada[
        features
    ]


    resultado = modelo.predict(
        entrada
    )[0]


    # CLASIFICACIÓN

    if resultado < 180:

        nivel = "Baja"

        mensaje = (
            "El producto presenta condiciones comerciales "
            "inferiores al promedio observado."
        )


    elif resultado < 240:

        nivel = "Media"

        mensaje = (
            "El producto presenta características favorables, "
            "aunque existen oportunidades de mejora."
        )


    else:

        nivel = "Alta"

        mensaje = (
            "El producto presenta características asociadas "
            "con una mayor oportunidad comercial."
        )


    # RESULTADO

    st.subheader(
        "Resultado de la evaluación"
    )


    r1, r2 = st.columns(2)


    with r1:

        st.metric(
            "Índice de tendencia estimado",
            round(resultado,2)
        )


    with r2:

        st.metric(
            "Nivel de tendencia",
            nivel
        )


    st.divider()


    st.subheader(
        "Interpretación"
    )


    st.info(
        mensaje
    )


    st.subheader(
        "Recomendación comercial"
    )


    if nivel == "Alta":

        st.success(
        """
        Se recomienda considerar este producto como una alternativa
        prioritaria para análisis de compra, promoción o reposición.
        """
        )


    elif nivel == "Media":

        st.warning(
        """
        Se recomienda evaluar este producto junto con otros factores
        comerciales antes de tomar una decisión.
        """
        )


    else:

        st.error(
        """
        Se recomienda revisar las características del producto antes
        de asignarlo como una prioridad comercial.
        """
        )


    st.subheader(
        "Características evaluadas"
    )


    st.dataframe(
        entrada,
        use_container_width=True
    )