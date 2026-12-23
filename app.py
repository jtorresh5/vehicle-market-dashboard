import streamlit as st
import pandas as pd
import plotly.express as px
st.header("Vehicle Market Dashboard")
car_data = pd.read_csv('vehicles_us.csv')
hist_button = st.button('Construir histograma')
if hist_button: # al hacer clic en el botón
         # escribir un mensaje
         st.write('Creación de un histograma para el conjunto de datos de anuncios de venta de coches')
         
         # crear un histograma
         fig = px.histogram(car_data, x="odometer")
     
         # mostrar un gráfico Plotly interactivo
         st.plotly_chart(fig, width="stretch")
scat_button = st.button('Construir gráfico de dispersión')
if scat_button: # al hacer clic en el botón
         # escribir un mensaje
         st.write('Creación de un gráfico de dispersión para el conjunto de datos de anuncios de venta de coches')
         
         # crear un gráfico de dispersión
         fig = px.scatter(car_data, x="odometer", y="price")
     
         # mostrar un gráfico Plotly interactivo
         st.plotly_chart(fig, width="stretch")
