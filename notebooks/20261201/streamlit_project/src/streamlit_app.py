from pathlib import Path
import plotly.express as px
import pandas as pd
import streamlit as st
from charts import *

st.set_page_config('California Housing Data', page_icon=':house:', layout='wide')

SRC_DIR = Path(__file__).parent
PROJECT_DIR = SRC_DIR.parent
DATA_DIR = PROJECT_DIR / 'data'
CSV_FILE_PATH = DATA_DIR / 'housing.csv'

@st.cache_data
def get_dataframe():
    return pd.read_csv(CSV_FILE_PATH)

df = get_dataframe()

tab1, tab2 = st.tabs(['Data Exploration', 'Data Science'])

with tab1:
    st.header('Data')

    if st.checkbox("show all rows", value=False):
        st.dataframe(df)
    else:
        st.dataframe(df.head(3))

    st.header('Map')
    fig = get_map(df)
    st.plotly_chart(fig, width='stretch')

    st.header('Plots')

    selected_plot = st.radio(
        label = 'Select Plot Type', 
        options= ['Scatter', 'Histogram'], 
        horizontal = True
        )

    numeric_columns = list(df.select_dtypes(include = ['number']).columns)
    categorical_columns = list(df.select_dtypes(exclude = ['number']).columns)

    if selected_plot == 'Scatter':

        col1, col2, col3 = st.columns(3)
        with col1:
            x_val = st.selectbox("X-Axis", options=numeric_columns)
        with col2:
            y_val = st.selectbox("Y-Axis", options=numeric_columns)
        with col3:
            size_val = st.selectbox("Size", options=[None] + numeric_columns, index=0)
        fig = get_scatter(
            df, 
            x_col=x_val, 
            y_col=y_val,
            size=size_val
            )
        st.plotly_chart(fig)
    elif selected_plot == 'Histogram':
        x_val = st.selectbox("X-Axis", options=numeric_columns)
        fig = get_histogram(df, x_val)
        st.plotly_chart(fig)

    st.header('Correlations')
    fig = get_correlations(df)
    st.plotly_chart(fig)
    
with tab2:
    pass
