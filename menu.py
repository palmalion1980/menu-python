import streamlit as st
from fpdf import FPDF
import tempfile

# Configuración del menú
MENU = {
    "Panqueques Clásicos": 5.00, "Huevos con Tocino": 6.50,
    "Waffles con Sirope": 5.50, "Tostadas Francesas": 4.50,
    "Omelette de Queso": 6.00, "Café Negro": 2.00, "Jugo de Naranja": 2.50
}

# --- ESTADOS DE SESIÓN ---
if 'caja_total' not in st.session_state:
    st.session_state.caja_total = 0.0
if 'ventas' not in st.session_state:
    st.session_state.ventas = []
if 'id_operacion' not in st.session_state:
    st.session_state.id_operacion = 0  # Ayuda a limpiar la pantalla tras cobrar

# --- FUNCIÓN PARA GENERAR PDF ---
def generar_pdf(total, registro_ventas):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", "B", 16)
    pdf.cell(0, 10, "Reporte Diario de Ventas - Pearl's Pancake Pad", ln=True, align="C")
    pdf.cell(0, 10, "-"*50, ln=True, align="C")
    
    pdf.set_font("Arial", "", 12)
    pdf.cell(0, 10, f"Total en Caja Acumulado: ${total:.2f}", ln=True)
    pdf.cell(0, 10, "", ln=True)
    
    pdf.set_font("Arial", "B", 12)
    pdf.cell(0, 10, "Detalle de Mesas Atendidas:", ln=True)
    pdf.set_font("Arial", "", 12)
    
    for venta in registro_ventas:
        pdf.cell(0, 8, f"Mesa {venta['mesa']} | Comensales: {venta['comensales']} | Cobrado: ${venta['total']:.2f}", ln=True)
        
    # Crear un archivo temporal para extraer los bytes correctamente
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
        pdf.output(tmp.name)
        with open(tmp.name, "rb") as f:
            pdf_bytes = f.read()
            
    return pdf_bytes

# --- INTERFAZ ---
st.set_page_config(page_title="Pearl's Pancake Pad POS", page_icon="🥞")
st.title("🥞 Pearl's Pancake Pad - Sistema POS")

# Panel lateral (Sidebar)
st.sidebar.header("💰 Caja Registradora")
st.sidebar.metric("Total del Día", f"${st.session_state.caja_total:.2f}")

# Botón para descargar el PDF (Solo aparece si hay ventas)
if st.session_state.caja_total > 0:
    pdf_data = generar_pdf(st.session_state.caja_total, st.session_state.ventas)
    st.sidebar.download_button(
        label="📄 Descargar Cierre en PDF",
        data=pdf_data,
        file_name="cierre_caja.pdf",
        mime="application/pdf",
        type="primary"
    )

if st.sidebar.button("Cerrar Caja y Reiniciar"):
    st.session_state.caja_total = 0.0
    st.session_state.ventas = []
    st.session_state.id_operacion += 1
    st.rerun()

# --- PANEL PRINCIPAL DE TOMA DE PEDIDOS ---
st.header("Nueva Mesa")
col1, col2 = st.columns(2)

# Al concatenar id_operacion, los campos se reinician tras cada venta
mesa = col1.number_input("Número de Mesa", min_value=1, step=1, key=f"mesa_{st.session_state.id_operacion}")
comensales = col2.number_input("Cantidad de Comensales", min_value=1, max_value=4, step=1, key=f"comensales_{st.session_state.id_operacion}")

st.divider()

totales_comensales = []
for i in range(comensales):
    st.subheader(f"🍽️ Pedido Comensal {i+1}")
    platos_elegidos = st.multiselect(
        f"Seleccione los platos para el comensal {i+1}:", 
        options=list(MENU.keys()), 
        key=f"platos_{i}_{st.session_state.id_operacion}"
    )
    
    subtotal_comensal = sum([MENU[plato] for plato in platos_elegidos])
    totales_comensales.append(subtotal_comensal)
    st.write(f"*Subtotal Comensal {i+1}: ${subtotal_comensal:.2f}*")

st.divider()

# Cálculos Finales
total_antes_impuestos = sum(totales_comensales)
impuesto = total_antes_impuestos * 0.08
total_con_impuesto = total_antes_impuestos + impuesto

st.subheader("🧾 Resumen de la Mesa")
st.write(f"**Total antes de impuestos:** ${total_antes_impuestos:.2f}")
st.write(f"**Impuestos (8%):** ${impuesto:.2f}")
st.write(f"**Total a Pagar:** ${total_con_impuesto:.2f}")

# Acción de Pagar
if st.button("Finalizar Mesa y Pagar", use_container_width=True, type="primary"):
    if total_con_impuesto > 0:
        # 1. Sumar a la caja total
        st.session_state.caja_total += total_con_impuesto
        # 2. Guardar el registro para el PDF
        st.session_state.ventas.append({
            "mesa": mesa,
            "comensales": comensales,
            "total": total_con_impuesto
        })
        # 3. Incrementar el ID para reiniciar la interfaz
        st.session_state.id_operacion += 1
        st.success(f"¡Mesa {mesa} cobrada! Monto sumado a la caja.")
        st.rerun()
    else:
        st.warning("No hay platos en la mesa para cobrar.")