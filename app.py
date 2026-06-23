import pandas as pd
import streamlit as st
import plotly.express as px

# Título / Cabeçalho
st.header("Dashboard Anúncios de Carros - Sprint 5")

# Leitura do Dataset
car_data = pd.read_csv("vehicles.csv")  # ou vehicles_us.csv

# Caixas de Seleção
build_histogram = st.checkbox("Criar Histograma")
build_scatter = st.checkbox("Criar Gráfico de Dispersão")

# Histograma
if build_histogram:
    st.write("Histograma da Coluna Odometer")
    fig = px.histogram(car_data, x="odometer")
    st.plotly_chart(fig, width='stretch')

# Scatter Plot
if build_scatter:
    st.write("Gráfico de Dispersão: Odometer vs Price")
    fig2 = px.scatter(car_data, x="odometer", y="price")
    st.plotly_chart(fig2, width='stretch')
