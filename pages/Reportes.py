import streamlit as st
import pandas as pd
from datetime import datetime
from io import BytesIO

from utils.loader import (
    cargar_resultados,
    obtener_resumen
)


# CONFIGURACIÓN

st.set_page_config(
    page_title="Reportes",
    layout="wide"
)


# CARGA DE INFORMACIÓN

df = cargar_resultados()

resumen = obtener_resumen()


# ENCABEZADO

st.title("Reportes")

st.write(
"""
Este módulo permite consultar y exportar los resultados generados
por el sistema predictivo.

Los reportes contienen información procesada del marketplace junto
con las estimaciones realizadas por el modelo.
"""
)


st.divider()


# RESUMEN DEL REPORTE

st.subheader(
    "Resumen del reporte"
)


c1, c2, c3, c4 = st.columns(4)


with c1:

    st.metric(
        "Registros disponibles",
        len(df)
    )


with c2:

    st.metric(
        "Productos analizados",
        resumen["productos"]
    )


with c3:

    st.metric(
        "Tendencia promedio",
        round(
            df["prediccion"].mean(),
            2
        )
    )


with c4:

    st.metric(
        "Fecha del reporte",
        datetime.now().strftime(
            "%d/%m/%Y"
        )
    )


st.divider()


# VISTA PREVIA

st.subheader(
    "Vista previa de resultados"
)


st.dataframe(

    df[
        [
            "categoria",
            "marca",
            "precio",
            "rating",
            "prediccion",
            "categoria_tendencia"
        ]
    ]
    .head(20),

    use_container_width=True

)


st.divider()


# SELECCIÓN DE REPORTE

st.subheader(
    "Generación de reporte"
)


tipo_reporte = st.selectbox(

    "Seleccione la información a exportar",

    [
        "Resultados completos",
        "Productos con tendencia alta",
        "Resumen por categoría"
    ]

)



# PREPARACIÓN DE DATOS

if tipo_reporte == "Resultados completos":

    reporte = df.copy()


elif tipo_reporte == "Productos con tendencia alta":

    reporte = df[
        df["categoria_tendencia"]
        == "alta"
    ]


else:

    reporte = (

        df.groupby(
            "categoria"
        )
        .agg(

            productos=(
                "categoria",
                "count"
            ),

            tendencia_promedio=(
                "prediccion",
                "mean"
            ),

            precio_promedio=(
                "precio",
                "mean"
            )

        )

        .reset_index()

    )



# CONVERSIÓN A EXCEL

def convertir_excel(dataframe):

    buffer = BytesIO()

    with pd.ExcelWriter(
        buffer,
        engine="openpyxl"
    ) as writer:

        dataframe.to_excel(
            writer,
            index=False,
            sheet_name="Reporte"
        )


    return buffer.getvalue()



st.download_button(

    label="Descargar reporte Excel",

    data=convertir_excel(
        reporte
    ),

    file_name="reporte_trendtech.xlsx",

    mime=
    "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",

    use_container_width=True

)



st.divider()


# INTERPRETACIÓN

st.subheader(
    "Información del reporte"
)


st.info(
"""
Los reportes permiten trasladar los resultados obtenidos por el modelo
predictivo hacia formatos utilizables para análisis comercial.

La información exportada puede utilizarse para revisión de productos,
comparación de categorías y soporte en procesos de decisión.
"""
)