import streamlit as st
import pandas as pd
import plotly.express as px

car_data = pd.read_csv('vehicles_us.csv')

st.header("Análisis de Vehículos en Venta - Proyecto Sprint 7")

st.write('Vista previa de los datos:')
st.write(car_data.head())

# Botón para construir histograma
hist_button = st.button('Construir histograma de precios')

if hist_button:
    st.write('Histograma de precios de los vehículos en venta:')
    fig = px.histogram(car_data, x='price', nbins=50, title='Distribución de precios de los vehículos')
    st.plotly_chart(fig)

# Menú desplegable
option = st.selectbox(
    'Selecciona la variable que quieres visualizar:',
    ('price', 'odometer', 'model_year')
)

# Botón para graficar
plot_button = st.button('Mostrar histograma')

if plot_button:
    st.write(f'Histograma de la variable: {option}')
    fig = px.histogram(car_data, x=option, nbins=50, title=f'Distribución de {option}')
    st.plotly_chart(fig)

scatter_button = st.button('Mostrar relación entre precio y kilometraje')

if scatter_button:
    st.write('Relación entre precio y odómetro:')
    fig = px.scatter(car_data, x='odometer', y='price', color='condition',
                     title='Precio vs. Kilometraje por condición del vehículo')
    st.plotly_chart(fig)

fuel_type = st.selectbox('Selecciona el tipo de combustible:', car_data['fuel'].unique())
filtered_df = car_data[car_data['fuel'] == fuel_type]

st.write(f'Vehículos con combustible tipo: {fuel_type}')
fig = px.histogram(filtered_df, x='price', nbins=50, title=f'Precios para {fuel_type}')
st.plotly_chart(fig)


