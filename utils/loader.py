"""
loader.py

Módulo centralizado para cargar todos los recursos
utilizados por la aplicación Streamlit.
"""


from pathlib import Path
import json

import joblib
import pandas as pd
import streamlit as st

from xgboost import XGBRegressor



# RUTAS

BASE_DIR = Path(__file__).resolve().parent.parent


DATA_DIR = BASE_DIR / "data"

MODEL_DIR = BASE_DIR / "models"



DATASET_PATH = (
    DATA_DIR /
    "marketplace_mvp_dataset.csv"
)


RESULTADOS_PATH = (
    DATA_DIR /
    "resultados_modelo_xgboost.csv"
)


MODEL_PATH = (
    MODEL_DIR /
    "modelo_xgboost.json"
)


INFO_MODEL_PATH = (
    MODEL_DIR /
    "info_modelo.json"
)


FEATURES_PATH = (
    MODEL_DIR /
    "features.pkl"
)


ENCODER_CATEGORIA = (
    MODEL_DIR /
    "label_categoria.pkl"
)


ENCODER_MARCA = (
    MODEL_DIR /
    "label_marca.pkl"
)


ENCODER_SEGMENTO = (
    MODEL_DIR /
    "label_segmento.pkl"
)



# DATASET PRINCIPAL


@st.cache_data
def cargar_dataset():

    return pd.read_csv(
        DATASET_PATH
    )



# RESULTADOS DEL MODELO


@st.cache_data
def cargar_resultados():

    return pd.read_csv(
        RESULTADOS_PATH
    )



# MODELO XGBOOST


@st.cache_resource
def cargar_modelo():

    modelo = XGBRegressor()

    modelo.load_model(
        MODEL_PATH
    )

    return modelo



# INFORMACIÓN DEL MODELO


@st.cache_data
def cargar_info_modelo():

    with open(
        INFO_MODEL_PATH,
        "r",
        encoding="utf-8"
    ) as archivo:

        return json.load(
            archivo
        )



# VARIABLES DEL MODELO


@st.cache_data
def cargar_features():

    return joblib.load(
        FEATURES_PATH
    )



# ENCODERS


@st.cache_resource
def cargar_encoders():

    categoria = joblib.load(
        ENCODER_CATEGORIA
    )


    marca = joblib.load(
        ENCODER_MARCA
    )


    segmento = joblib.load(
        ENCODER_SEGMENTO
    )


    return {

        "categoria": categoria,

        "marca": marca,

        "segmento": segmento

    }



# OPCIONES PARA INTERFAZ


@st.cache_data
def obtener_opciones():

    df = cargar_dataset()


    return {

        "categorias":
            sorted(
                df["categoria"]
                .unique()
                .tolist()
            ),


        "marcas":
            sorted(
                df["marca"]
                .unique()
                .tolist()
            ),


        "segmentos":
            sorted(
                df["segmento_precio"]
                .astype(str)
                .unique()
                .tolist()
            )

    }



# RESUMEN GENERAL


@st.cache_data
def obtener_resumen():

    df = cargar_dataset()


    return {


        "productos":
            len(df),


        "categorias":
            df["categoria"]
            .nunique(),


        "precio_promedio":
            round(
                df["precio"]
                .mean(),
                2
            ),


        "rating_promedio":
            round(
                df["rating"]
                .mean(),
                2
            ),


        "tendencia_promedio":
            round(
                df["indice_tendencia"]
                .mean(),
                2
            )

    }