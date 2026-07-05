import streamlit as st
import pandas as pd

# Configuración de la web
st.set_page_config(page_title="Dashboard Sound Project", layout="centered")
st.title("📊 Control de Aforos y Métricas - Sound Project")

# Archivo de datos
FILE_NAME = "datos.csv"

try:
    # Leer el archivo CSV
    df = pd.read_csv(FILE_NAME, sep=None, engine='python', encoding='utf-8')
    
    # --- 1. CÁLCULO DE GÉNEROS ---
    df_sexo = df[df['Sexo'].isin(['Chico', 'Chica'])]
    total_sexo = len(df_sexo)
    
    if total_sexo > 0:
        p_chicos = int((df_sexo['Sexo'] == 'Chico').sum() / total_sexo * 100)
        p_chicas = int((df_sexo['Sexo'] == 'Chica').sum() / total_sexo * 100)
    else:
        p_chicos, p_chicas = 0, 0

    # --- 2. CÁLCULO DE EDAD MEDIA ---
    df['Edad'] = pd.to_numeric(df['Edad'], errors='coerce')
    edad_media = df['Edad'].mean()
    EDAD_MAX_REFERENCIA = 40.0
    p_edad = int((edad_media / EDAD_MAX_REFERENCIA) * 100) if not pd.isna(edad_media) else 0

    # --- INTERFAZ GRÁFICA: METRICAS DE ASISTENTES ---
    st.header("👥 Estadísticas de Asistentes")
    
    st.subheader("👦 Porcentaje de Chicos")
    st.progress(p_chicos / 100)
    st.caption(f"**{p_chicos}%** de los asistentes registrados son chicos.")

    st.subheader("👧 Porcentaje de Chicas")
    st.progress(p_chicas / 100)
    st.caption(f"**{p_chicas}%** de los asistentes registrados son chicas.")

    st.subheader("🎂 Media de Edad")
    st.progress(min(1.0, p_edad / 100))
    st.caption(f"La edad media actual es de **{edad_media:.2f} años**.")

    st.markdown("---")

    # --- 3. SECCIÓN DE ENTRADAS Y TANDAS ---
    st.header("🎟️ Ritmo de Ventas por Tanda")

    # --- TANDA PROMOCIONAL (SOLD OUT - 100% Llena) ---
    st.subheader("🔴 Entrada Promocional")
    st.progress(1.0)  # Barra totalmente llena
    st.error("💥 SOLD OUT - 200 / 200 vendidas (0 disponibles)")

    # --- ABONO GENERAL TANDA 1 ---
    CUPO_MAX_TANDA_1 = 500
    disponibles_tanda_1 = 337
    vendidas_tanda_1 = CUPO_MAX_TANDA_1 - disponibles_tanda_1  # 163 vendidas
    p_vendidas_tanda_1 = int((vendidas_tanda_1 / CUPO_MAX_TANDA_1) * 100)
    
    st.subheader("🔵 Abono General Tanda 1")
    st.progress(p_vendidas_tanda_1 / 100)  # Muestra el % vendido
    st.caption(f"Lleno al **{p_vendidas_tanda_1}%** ({vendidas_tanda_1} vendidas de {CUPO_MAX_TANDA_1} totales | Quedan {disponibles_tanda_1} disponibles).")

    # --- ENTRADA ACCESO EARLY ---
    CUPO_MAX_EARLY = 1000
    disponibles_early = 900
    vendidas_early = CUPO_MAX_EARLY - disponibles_early  # 100 vendidas
    p_vendidas_early = int((vendidas_early / CUPO_MAX_EARLY) * 100)
    
    st.subheader("🟢 Entrada Acceso Early")
    st.progress(p_vendidas_early / 100)  # Muestra el % vendido
    st.caption(f"Lleno al **{p_vendidas_early}%** ({vendidas_early} vendidas de {CUPO_MAX_EARLY} totales | Quedan {disponibles_early} disponibles).")

    # Tarjetas informativas en la parte inferior
    st.markdown("---")
    col1, col2 = st.columns(2)
    col1.metric("Total Registros en Lista", len(df))
    col2.metric("Edad Promedio", f"{edad_media:.1f} años" if not pd.isna(edad_media) else "0")

except Exception as e:
    st.error(f"Error al procesar el archivo 'datos.csv'. Detalles: {e}")