import streamlit as st

st.set_page_config(page_title="Calculadora Streamlit", page_icon="🧮", layout="centered")

st.title("🧮 Calculadora Interactiva")

# 1. Guardar la expresión en la memoria de la sesión
if "expresion" not in st.session_state:
    st.session_state.expresion = ""

# 2. Funciones para la lógica
def agregar(caracter):
    if st.session_state.expresion == "Error":
        st.session_state.expresion = ""
    st.session_state.expresion += str(caracter)

def borrar():
    st.session_state.expresion = ""

def calcular():
    try:
        # Evalúa el texto como operación matemática
        st.session_state.expresion = str(eval(st.session_state.expresion))
    except Exception:
        st.session_state.expresion = "Error"

# 3. Pantalla de la calculadora
st.text_input(
    label="Pantalla", 
    value=st.session_state.expresion, 
    disabled=True, 
    label_visibility="collapsed"
)

# 4. Distribución de botones
# Usamos on_click para ejecutar la lógica de inmediato al presionar
col1, col2, col3, col4 = st.columns(4)
col1.button("7", use_container_width=True, on_click=agregar, args=("7",))
col2.button("8", use_container_width=True, on_click=agregar, args=("8",))
col3.button("9", use_container_width=True, on_click=agregar, args=("9",))
col4.button("÷", use_container_width=True, on_click=agregar, args=("/",))

col1, col2, col3, col4 = st.columns(4)
col1.button("4", use_container_width=True, on_click=agregar, args=("4",))
col2.button("5", use_container_width=True, on_click=agregar, args=("5",))
col3.button("6", use_container_width=True, on_click=agregar, args=("6",))
col4.button("×", use_container_width=True, on_click=agregar, args=("*",))

col1, col2, col3, col4 = st.columns(4)
col1.button("1", use_container_width=True, on_click=agregar, args=("1",))
col2.button("2", use_container_width=True, on_click=agregar, args=("2",))
col3.button("3", use_container_width=True, on_click=agregar, args=("3",))
col4.button("-", use_container_width=True, on_click=agregar, args=("-",))

col1, col2, col3, col4 = st.columns(4)
col1.button("C", use_container_width=True, type="primary", on_click=borrar)
col2.button("0", use_container_width=True, on_click=agregar, args=("0",))
col3.button("=", use_container_width=True, type="primary", on_click=calcular)
col4.button("+", use_container_width=True, on_click=agregar, args=("+",))