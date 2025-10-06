import streamlit as st
import random
import time

st.set_page_config(
    page_title="Adivina la Capital SV",
    page_icon="🗺️🎮",
    layout="centered"
)

departamentos_capitales = {
    "Ahuachapán": "Ahuachapán",
    "Santa Ana": "Santa Ana", 
    "Sonsonate": "Sonsonate",
    "Chalatenango": "Chalatenango",
    "La Libertad": "Santa Tecla",
    "San Salvador": "San Salvador",
    "Cuscatlán": "Cojutepeque",
    "La Paz": "Zacatecoluca",
    "Cabañas": "Sensuntepeque",
    "San Vicente": "San Vicente",
    "Usulután": "Usulután",
    "San Miguel": "San Miguel",
    "Morazán": "San Francisco Gotera",
    "La Unión": "La Unión"
}

# --- Estado del juego ---
if 'puntuacion' not in st.session_state:
    st.session_state.puntuacion = 0
if 'ronda' not in st.session_state:
    st.session_state.ronda = 1
if 'preguntas' not in st.session_state:
    st.session_state.preguntas = []
if 'departamento_actual' not in st.session_state:
    st.session_state.departamento_actual = ""
if 'capital_correcta' not in st.session_state:
    st.session_state.capital_correcta = ""
if 'opciones' not in st.session_state:
    st.session_state.opciones = []
if 'juego_activo' not in st.session_state:
    st.session_state.juego_activo = False
if 'mostrar_resultado' not in st.session_state:
    st.session_state.mostrar_resultado = False
if 'mensaje_resultado' not in st.session_state:
    st.session_state.mensaje_resultado = ""
if 'respuesta_dada' not in st.session_state:
    st.session_state.respuesta_dada = False
if 'start_time' not in st.session_state:
    st.session_state.start_time = None
# NUEVO: contadores
if 'correctas' not in st.session_state:
    st.session_state.correctas = 0
if 'incorrectas' not in st.session_state:
    st.session_state.incorrectas = 0

# --- Funciones ---
def iniciar_juego():
    st.session_state.preguntas = list(departamentos_capitales.keys())
    random.shuffle(st.session_state.preguntas)
    st.session_state.puntuacion = 0
    st.session_state.correctas = 0
    st.session_state.incorrectas = 0
    st.session_state.ronda = 1
    st.session_state.juego_activo = True
    st.session_state.start_time = time.time()
    cargar_pregunta()

def cargar_pregunta():
    if st.session_state.ronda <= len(st.session_state.preguntas):
        departamento = st.session_state.preguntas[st.session_state.ronda-1]
        capital_correcta = departamentos_capitales[departamento]
        opciones = [capital_correcta]
        otras_capitales = list(departamentos_capitales.values())
        otras_capitales.remove(capital_correcta)
        opciones.extend(random.sample(otras_capitales, 3))
        random.shuffle(opciones)
        st.session_state.departamento_actual = departamento
        st.session_state.capital_correcta = capital_correcta
        st.session_state.opciones = opciones
        st.session_state.mostrar_resultado = False
        st.session_state.respuesta_dada = False
    else:
        st.session_state.juego_activo = False

def verificar_respuesta(opcion_seleccionada):
    if st.session_state.respuesta_dada:
        return
    if opcion_seleccionada == st.session_state.capital_correcta:
        st.session_state.puntuacion += 10
        st.session_state.correctas += 1  # ✅ suma correcta
        st.session_state.mensaje_resultado = "✅ ¡Correcto! +10 puntos"
    else:
        st.session_state.incorrectas += 1  # ❌ suma incorrecta
        st.session_state.mensaje_resultado = f"❌ Incorrecto. La respuesta era: {st.session_state.capital_correcta}"
    st.session_state.mostrar_resultado = True
    st.session_state.respuesta_dada = True

def siguiente_ronda():
    st.session_state.ronda += 1
    cargar_pregunta()

def reiniciar_juego():
    st.session_state.puntuacion = 0
    st.session_state.correctas = 0
    st.session_state.incorrectas = 0
    st.session_state.ronda = 1
    st.session_state.juego_activo = False
    st.session_state.mostrar_resultado = False
    st.session_state.respuesta_dada = False
    st.session_state.start_time = None

# --- Interfaz ---
st.title("🗺️ Adivina la Capital - El Salvador")
st.markdown("### ¿Podrás identificar las capitales de cada departamento?")

if st.session_state.start_time:
    elapsed = int(time.time() - st.session_state.start_time)
    st.info(f"⏱️ Tiempo transcurrido: {elapsed} segundos")

col1, col2, col3 = st.columns(3)
with col1:
    st.metric("🏆 Puntuación", st.session_state.puntuacion)
with col2:
    st.metric("🔢 Ronda", st.session_state.ronda)
with col3:
    st.metric("🎯 Máximo", "140 puntos")

# NUEVO: historial de aciertos
col4, col5 = st.columns(2)
with col4:
    st.success(f"✅ Correctas: {st.session_state.correctas}")
with col5:
    st.error(f"❌ Incorrectas: {st.session_state.incorrectas}")

if not st.session_state.juego_activo:
    st.info("👆 Presiona el botón para comenzar a jugar y poner a prueba tus conocimientos sobre El Salvador!")
    if st.button("🎯 Comenzar Juego", type="primary", use_container_width=True):
        iniciar_juego()
        st.rerun()

if st.session_state.juego_activo:
    st.divider()
    st.subheader(f"Ronda {st.session_state.ronda}")
    st.markdown(f"### ¿Cuál es la capital de **{st.session_state.departamento_actual}**?")

    for i, opcion in enumerate(st.session_state.opciones):
        disabled = st.session_state.respuesta_dada
        if st.button(opcion, key=f"opcion_{i}", use_container_width=True, disabled=disabled):
            verificar_respuesta(opcion)
            st.rerun()

    if st.session_state.mostrar_resultado:
        st.divider()
        if "✅" in st.session_state.mensaje_resultado:
            st.success(st.session_state.mensaje_resultado)
        else:
            st.error(st.session_state.mensaje_resultado)
        col1, col2 = st.columns(2)
        with col1:
            if st.session_state.ronda < 14:
                if st.button("➡️ Siguiente Ronda", type="primary", use_container_width=True):
                    siguiente_ronda()
                    st.rerun()
            else:
                st.success("🎉 ¡Completaste todas las rondas!")
        with col2:
            if st.button("🔄 Reiniciar Juego", use_container_width=True):
                reiniciar_juego()
                st.rerun()

st.divider()
st.markdown("### 📚 Datos interesantes:")
st.markdown("""
- El Salvador tiene **14 departamentos**
- La capital del país es **San Salvador**
- Algunas capitales tienen el mismo nombre que su departamento
- ¿Sabías que Santa Tecla es la capital de La Libertad?
""")

st.markdown("---")
st.caption("🎮 Juego educativo sobre la geografía de El Salvador")
