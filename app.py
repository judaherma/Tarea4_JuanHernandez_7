import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
import streamlit as st
from pathlib import Path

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

RUTA_CSV = Path(__file__).resolve().parent / "power_plants_sa.csv"
df = cargar_datos(RUTA_CSV)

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
    **Prueba aplicada en la Tarea 3:** Prueba t de Welch para muestras independientes (`scipy.stats.ttest_ind(..., equal_var=False)`) comparando la capacidad instalada (`capacity_mw`) entre centrales hidroeléctricas (`Hydro`) y de gas (`Gas`) en Sudamérica, con un resultado de **estadístico t = -0.8523** y **p-value = 0.3943** (frente a un nivel de significancia $\\alpha = 0.05$).

    **¿Qué significa este resultado en palabras sencillas?**
    Como el valor *p* (0.3943) es mayor que 0.05, **no se rechaza la hipótesis nula**: entre las plantas hidroeléctricas y las de gas en Sudamérica no encontramos una diferencia estadísticamente significativa en su capacidad instalada promedio. Esto quiere decir que, aunque a simple vista o por el diseño de cada tecnología parezcan distintas, en los registros de la región ambas muestran un comportamiento estadístico comparable en su escala de potencia (y, como se señaló en la revisión metodológica del trabajo, comparar solo dos tecnologías no permite generalizar este resultado a todo el resto de fuentes, como solar, eólica o carbón).
    """
)

# 7. Sección: Narrativa para audiencia no técnica (Componente 2 - mínimo 150 palabras)
st.header("Hallazgos y narrativa ejecutiva")

st.markdown(
    """
    ### ¿Qué analicé?
    Revisamos los registros de plantas de generación eléctrica en Sudamérica a partir de la *Global Power Plant Database* (dentro de un dataset global de 28,664 centrales), analizando la capacidad instalada (`capacity_mw`), la generación estimada (`estimated_generation_gwh`), los tipos de combustible/tecnología (`fuel1`), los años de puesta en marcha y el posicionamiento de Colombia frente a sus vecinos sudamericanos.

    ### ¿Qué encontré?
    En Sudamérica existe una marcada desigualdad en la escala de las plantas: conviven muchas unidades de pequeña y mediana capacidad con centrales de gran escala y megaproyectos (especialmente hidroeléctricos) que concentran altos volúmenes de potencia y generación estimada, con una correlación fuerte entre `capacity_mw` y `estimated_generation_gwh` (0.91). En la composición por cantidad de plantas, el agua (`Hydro`) lidera en la región y en Colombia (donde destacan 12 centrales hidroeléctricas frente a 5 de gas, 3 de carbón y 1 de petróleo), con un peso relevante de tecnologías térmicas como petróleo o gas según el país, mientras que las fuentes renovables no convencionales como solar y eólica tienen una presencia aún limitada en el registro.

    ### ¿Qué significa?
    Contar con una matriz apoyada fuertemente en centrales hidroeléctricas aporta generación limpia a gran escala, pero hace que la disponibilidad hídrica y las condiciones climáticas influyan de forma importante en la oferta energética, mientras que los rezagos en fuentes solares y eólicas reflejan oportunidades pendientes para equilibrar el sistema. Asimismo, distinguir entre el número de plantas y su capacidad en MW es clave: un grupo reducido de grandes centrales puede pesar más en la potencia total que muchas instalaciones pequeñas, y las limitaciones o vacíos en los datos históricos obligan a leer las tendencias con cautela.

    ### ¿Qué se recomendaría?
    Para orientar la toma de decisiones energéticas y técnicas, se recomienda avanzar en la diversificación tecnológica incorporando y ampliando capacidad solar y eólica de forma complementaria, dar seguimiento prioritario a las centrales y tecnologías de mayor peso en la capacidad instalada y validar las proyecciones con datos operativos actualizados y completos antes de tomar decisiones de inversión o planeación de largo plazo.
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
