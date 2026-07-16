import streamlit as st

st.set_page_config(

    page_title="TrendTech Analytics",

    page_icon="📈",

    layout="wide",

    initial_sidebar_state="expanded"

)

st.title("TrendTech Analytics")

st.caption(
    "Sistema de predicción de tendencias para productos tecnológicos"
)

st.info(
    """
    Utilice el menú lateral para acceder a los distintos módulos
    del sistema.

    Cada módulo ofrece una funcionalidad específica para apoyar
    la toma de decisiones comerciales.
    """
)