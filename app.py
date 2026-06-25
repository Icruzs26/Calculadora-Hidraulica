import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

# Configuración inicial
st.set_page_config(page_title="Diseño Hidráulico: Caída Escalonada", layout="wide")
st.title("🚰 Calculador de Caídas Escalonadas")

# Sidebar para ingreso de datos
st.sidebar.header("1. Datos de Ingreso")
Q = st.sidebar.number_input("Caudal de Diseño (m³/s)", value=5.12)
b = st.sidebar.number_input("Ancho de la Estructura (m)", value=3.00)
delta_z = st.sidebar.number_input("Desnivel Total (m)", value=5.34)
h = st.sidebar.number_input("Altura del Escalón (m)", value=0.80)
l = st.sidebar.number_input("Longitud del Escalón (m)", value=1.80)

g = 9.81

# 2. Cálculos Hidráulicos
q = Q / b
yc = (q**2 / g)**(1/3)
theta = np.arctan(h / l)
regimen_ratio = yc / h
# Aproximación para tipo de régimen
tipo_regimen = "Saltante (Nappe)" if regimen_ratio <= (1.05 - 0.46*(h/l)) else "Deslizante"

# Velocidad y Tirante
V1 = (8 * g * q * np.sin(theta))**(1/3) # Simplificación física
y1 = q / V1
Fr1 = V1 / np.sqrt(g * y1)
tipo_flujo = "Supercrítico" if Fr1 > 1 else ("Crítico" if Fr1 == 1 else "Subcrítico")

# Poza de disipación
y2 = (y1 / 2) * (np.sqrt(1 + 8 * Fr1**2) - 1)
L_poza = 5 * (y2 - y1)
p = 1.15 * y2 - y1

# 3. Presentación de Resultados
col1, col2 = st.columns(2)

with col1:
    st.subheader("Resultados de Cálculo")
    st.table({
        "Parámetro": ["Caudal Unitario (q)", "Tirante Crítico (yc)", "Regimen", "V1 (m/s)", "y1 (m)", "Fr1", "Tipo Flujo"],
        "Valor": [f"{q:.2f} m²/s", f"{yc:.2f} m", tipo_regimen, f"{V1:.2f} m/s", f"{y1:.2f} m", f"{Fr1:.2f}", tipo_flujo]
    })

with col2:
    st.subheader("Dimensionamiento Final")
    st.success(f"Longitud de Poza (L): {L_poza:.2f} m")
    st.info(f"Profundidad de Colchón (p): {p:.2f} m")

# 4. Cuadro Visual (Gráfico)
st.subheader("4. Cuadro Visual: Perfil Escalonado")
fig, ax = plt.subplots(figsize=(10, 4))
num_escalones = int(delta_z // h)

# Dibujar escalones
for i in range(num_escalones):
    ax.plot([i*l, (i+1)*l, (i+1)*l], [-i*h, -i*h, -(i+1)*h], 'b-', lw=2)

# Dibujar Poza
ax.plot([(num_escalones)*l, (num_escalones)*l + L_poza], [-delta_z, -delta_z], 'r-', lw=3, label="Poza")
ax.plot([(num_escalones)*l + L_poza, (num_escalones)*l + L_poza], [-delta_z, -delta_z + p], 'r-', lw=3)

ax.set_title("Perfil Esquematico")
ax.grid(True, linestyle='--', alpha=0.6)
st.pyplot(fig)