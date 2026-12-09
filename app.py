import pandas as pd
import streamlit as st

st.set_page_config(page_title="Hola mundo de Diego", page_icon="👋")
st.title("Hola mundo de Diego")

# 1. Saludo personalizado
nombre = st.text_input("¿Cómo te llamas?")
if nombre:
    st.success(f"¡Hola, {nombre}! Bienvenido a mi app.")

# 2. Gráfica de barras controlada por un deslizador
st.header("Gráfica de barras")
n = st.slider("Número de barras", min_value=1, max_value=20, value=5)
datos = pd.DataFrame(
    {"valor": [i * i for i in range(1, n + 1)]},
    index=[f"Barra {i}" for i in range(1, n + 1)],
)
st.bar_chart(datos)

# 3. Mapa con mi lugar favorito
st.header("Mi lugar favorito: Stamford Bridge, Londres")
lugar = pd.DataFrame({"lat": [51.4817], "lon": [-0.1910]})
st.map(lugar, zoom=13)

# 4. Botón de globos
if st.button("¡Lanzar globos! 🎈"):
    st.balloons()
