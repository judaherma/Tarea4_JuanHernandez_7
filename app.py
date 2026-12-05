import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
import streamlit as st

# 1. Configuración general de la página
st.set_page_config(
    page_title="Matriz Energética en Sudamérica | EDA Dashboard",
    page_icon="⚡",
    layout="wide",
)

# 2. Carga de datos con caché para mayor eficiencia
@st.cache_data
def cargar_datos(ruta: str) -> pd.DataFrame:
    df = pd.read_csv(ruta)
    # Limpieza mínima segura si aplica a tu dataset
    df["capacity_mw"] = pd.to_numeric(df["capacity_mw"], errors="coerce")
    df = df.dropna(subset=["country_long", "fuel1", "capacity_mw"])
    return df

df = cargar_datos("/home/juan-hernandez/mi_entorno/ProgramaciónAD/power_plants_sa.csv")

# Encabezado principal
st.title("Capacidad Instalada y Diversificación Energética en Sudamérica")
st.caption(
    "Extensión comunicativa del Análisis Exploratorio de Datos (Tarea 3) | "
    "Fuente: Global Power Plant Database (Enfoque Sudamérica y Colombia)"
)

# 3. Sidebar con filtros interactivos (mínimo 1 categórica y 1 numérica)
with st.sidebar:
    st.header("Filtros interactivos")

    paises_disponibles = sorted(df["country_long"].unique())
    default_paises = ["Colombia"] if "Colombia" in paises_disponibles else paises_disponibles[:3]
    paises_sel = st.multiselect(
        "Selecciona país(es):",
        options=paises_disponibles,
        default=default_paises,
    )

    tecnologias_disponibles = sorted(df["fuel1"].unique())
    tec_sel = st.selectbox(
        "Selecciona tecnología de generación (o 'Todas'):",
        options=["Todas"] + tecnologias_disponibles,
    )

    min_cap = float(df["capacity_mw"].min())
    max_cap = float(df["capacity_mw"].max())
    rango_cap = st.slider(
        "Rango de capacidad instalada (MW):",
        min_value=min_cap,
        max_value=max_cap,
        value=(min_cap, max_cap),
    )

# Aplicación dinámica de filtros
df_filtrado = df[
    (df["capacity_mw"] >= rango_cap[0]) & (df["capacity_mw"] <= rango_cap[1])
]
if paises_sel:
    df_filtrado = df_filtrado[df_filtrado["country_long"].isin(paises_sel)]
if tec_sel != "Todas":
    df_filtrado = df_filtrado[df_filtrado["fuel1"] == tec_sel]

if df_filtrado.empty:
    st.warning("No hay plantas que cumplan con los filtros seleccionados. Ajusta los criterios en el panel lateral.")
    st.stop()

# 4. Sección: Exploración de datos (st.metric + st.dataframe)
st.header("Exploración de datos")
col1, col2, col3, col4 = st.columns(4)
col1.metric("Conteo de registros", f"{len(df_filtrado):,}")
col2.metric("Media capacidad (MW)", f"{df_filtrado['capacity_mw'].mean():,.2f}")
col3.metric("Desviación estándar (MW)", f"{df_filtrado['capacity_mw'].std():,.2f}")
col4.metric("Capacidad total (MW)", f"{df_filtrado['capacity_mw'].sum():,.2f}")

st.dataframe(df_filtrado, use_container_width=True, height=300)

# 5. Sección: Visualizaciones (mínimo 3 gráficos de Tarea 3 Parte 3, dinámicos)
st.header("Visualizaciones interactivas")
sns.set_theme(style="whitegrid")

# Gráfico 1: Distribución de capacidad instalada según filtros activos
fig1, ax1 = plt.subplots(figsize=(8, 4))
sns.histplot(data=df_filtrado, x="capacity_mw", bins=25, kde=True, ax=ax1)
ax1.set_title("Distribución de la capacidad de las plantas filtradas")
ax1.set_xlabel("Capacidad instalada (MW)")
ax1.set_ylabel("Cantidad de plantas")
st.pyplot(fig1)
plt.close(fig1)

# Gráfico 2: Capacidad por tecnología en la selección actual
fig2, ax2 = plt.subplots(figsize=(8, 4))
resumen_tec = (
    df_filtrado.groupby("fuel1", as_index=False)["capacity_mw"]
    .sum()
    .sort_values("capacity_mw", ascending=False)
)
sns.barplot(data=resumen_tec, x="capacity_mw", y="fuel1", ax=ax2)
ax2.set_title("Capacidad total acumulada por tecnología")
ax2.set_xlabel("Capacidad total (MW)")
ax2.set_ylabel("Tecnología de generación")
st.pyplot(fig2)
plt.close(fig2)

# Gráfico 3: Comparación de capacidad por país y tecnología
fig3, ax3 = plt.subplots(figsize=(8, 4))
sns.boxplot(data=df_filtrado, x="country_long", y="capacity_mw", ax=ax3)
ax3.set_title("Dispersión de la capacidad por país seleccionado")
ax3.set_xlabel("País")
ax3.set_ylabel("Capacidad instalada (MW)")
plt.xticks(rotation=30)
st.pyplot(fig3)
plt.close(fig3)

# 6. Sección: Validación estadística (resultado Tarea 3 Parte 1 sin jerga sin explicar)
st.header("Validación estadística")
st.markdown(
    """
    **Prueba aplicada en la Tarea 3:** [Coloca aquí el nombre de tu prueba, p. ej., prueba de hipótesis / chi-cuadrado / t-test]
    sobre la capacidad instalada según tecnología de generación en Sudamérica.

    **¿Qué significa este resultado en palabras sencillas?**
    [Reemplaza este bloque con tu resultado real y su interpretación directa: explica si las diferencias observadas
    entre tipos de generación responden a un patrón real de cómo se construyen las plantas en la región y no a simple
    casualidad de los registros, evitando tecnicismos sin explicar.]
    """
)

# 7. Sección: Narrativa para audiencia no técnica (Componente 2 - mínimo 150 palabras)
st.header("Hallazgos y narrativa ejecutiva")

st.markdown(
    """
    ### ¿Qué analicé?
    Revisamos los registros de plantas de generación eléctrica en Sudamérica provenientes de la *Global Power Plant
    Database*, observando qué tipos de fuentes producen energía, cuánta potencia aporta cada planta y cómo se
    distribuye esa oferta entre países vecinos, con especial atención en Colombia.

    ### ¿Qué encontré?
    [Completa con tus hallazgos de la Tarea 3 en lenguaje claro: por ejemplo, el peso histórico de la hidroelectricidad,
    la presencia de generación térmica o renovable no convencional y las diferencias de tamaño entre plantas.]

    ### ¿Qué significa?
    [Completa con la implicación práctica: por ejemplo, qué implica depender fuertemente de una sola fuente ante
    variaciones climáticas o qué oportunidades y retos existen en la diversificación frente a la región.]

    ### ¿Qué se recomendaría?
    [Completa con sugerencias concretas basadas en tus datos: por ejemplo, priorizar diversificación tecnológica,
    monitorear activos de mayor capacidad y evaluar complementariedad regional en planeación energética.]
    """
)

# Al menos 2 visualizaciones con títulos y etiquetas en lenguaje no técnico para la narrativa
st.subheader("Gráficos clave para la toma de decisiones")
g_col1, g_col2 = st.columns(2)

with g_col1:
    fig_n1, ax_n1 = plt.subplots(figsize=(6, 4))
    participacion = (
        df.groupby("fuel1")["capacity_mw"]
        .sum()
        .sort_values(ascending=False)
        .head(6)
    )
    ax_n1.barh(participacion.index[::-1], participacion.values[::-1])
    ax_n1.set_title("Principales fuentes de energía en la selección")
    ax_n1.set_xlabel("Potencia instalada (MW)")
    ax_n1.set_ylabel("Tipo de fuente")
    st.pyplot(fig_n1)
    plt.close(fig_n1)

with g_col2:
    fig_n2, ax_n2 = plt.subplots(figsize=(6, 4))
    top_paises = (
        df.groupby("country_long")["capacity_mw"]
        .sum()
        .sort_values(ascending=False)
        .head(6)
    )
    ax_n2.bar(top_paises.index, top_paises.values)
    ax_n2.set_title("Potencia instalada por país")
    ax_n2.set_xlabel("País")
    ax_n2.set_ylabel("Potencia total (MW)")
    plt.xticks(rotation=25)
    st.pyplot(fig_n2)
    plt.close(fig_n2)
