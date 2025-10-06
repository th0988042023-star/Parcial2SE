import streamlit as st
import requests


API_KEY = "a41c6a730ec003373093a9a104769f88"
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"


departamentos_municipios = {
    "Ahuachapán": ["Ahuachapán", "Apaneca", "Atiquizaya", "Tacuba"],
    "Santa Ana": ["Santa Ana", "Metapán", "Chalchuapa", "Coatepeque"],
    "Sonsonate": ["Sonsonate", "Nahuizalco", "Izalco", "Juayúa"],
    "Chalatenango": ["Chalatenango", "Nueva Concepción", "La Palma", "Tejutla"],
    "La Libertad": ["Santa Tecla", "Antiguo Cuscatlán", "Nuevo Cuscatlán", "La Libertad"],
    "San Salvador": ["San Salvador", "Soyapango", "Mejicanos", "Ilopango"],
    "Cuscatlán": ["Cojutepeque", "Suchitoto", "San Rafael Cedros"],
    "La Paz": ["Zacatecoluca", "San Juan Nonualco", "Olocuilta"],
    "Cabañas": ["Sensuntepeque", "Ilobasco", "Tejutepeque"],
    "San Vicente": ["San Vicente", "Apastepeque", "Tecoluca"],
    "Usulután": ["Usulután", "Jiquilisco", "Santiago de María"],
    "San Miguel": ["San Miguel", "Ciudad Barrios", "Chinameca"],
    "Morazán": ["San Francisco Gotera", "Jocoro", "Corinto"],
    "La Unión": ["La Unión", "Santa Rosa de Lima", "Anamorós"]
}


st.set_page_config(
    page_title="ClimaSV Pro",
    page_icon="🌤️",
    layout="centered"
)

st.title("🌤️ Consulta del Clima en El Salvador")
st.markdown("Seleccione el **departamento** y luego el **municipio** para conocer el clima actual.")


departamento = st.selectbox("Seleccione un departamento:", list(departamentos_municipios.keys()))

if departamento:
    municipio = st.selectbox("Seleccione un municipio:", departamentos_municipios[departamento])


def obtener_clima(ciudad):
    params = {
        "q": f"{ciudad},SV",
        "appid": API_KEY,
        "lang": "es",
        "units": "metric"
    }
    response = requests.get(BASE_URL, params=params)
    return response

if st.button("🌍 Ver clima"):
    if municipio:
        response = obtener_clima(municipio)

        if response.status_code == 200:
            data = response.json()
            clima = data["weather"][0]["description"].capitalize()
            temp = data["main"]["temp"]
            sensacion = data["main"]["feels_like"]
            humedad = data["main"]["humidity"]
            viento = data["wind"]["speed"]

            if "clear" in clima.lower() or "despejado" in clima.lower():
                fondo = "cielo_despejado.jpg"
            elif "rain" in clima.lower() or "lluvia" in clima.lower():
                fondo = "lluvia.jpg"
            elif "cloud" in clima.lower() or "nublado" in clima.lower():
                fondo = "nublado.jpg"
            else:
                fondo = "neutro.jpg"

            st.markdown(f"""
                <style>
                    .stApp {{
                        background-image: url("{fondo}");
                        background-size: cover;
                        background-position: center;
                        background-attachment: fixed;
                        color: white;
                    }}
                    h1, h2, h3, p, div, span {{
                        color: #ffffff !important;
                        text-shadow: 1px 1px 2px #000000;
                    }}
                    .stMetric {{
                        background-color: rgba(0, 0, 0, 0.5);
                        border-radius: 12px;
                        padding: 10px;
                    }}
                </style>
            """, unsafe_allow_html=True)

            st.success(f"✅ Clima en **{municipio}, {departamento}, SV**")
            st.metric("🌡️ Temperatura", f"{temp} °C", f"Sensación: {sensacion} °C")
            st.metric("💧 Humedad", f"{humedad}%")
            st.metric("🌬️ Viento", f"{viento} m/s")
            st.info(f"Condición actual: **{clima}**")

        else:
            st.error("❌ No se pudo obtener el clima. Intente nuevamente.")
    else:
        st.warning("⚠️ Seleccione un municipio antes de continuar.")
