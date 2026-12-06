# Capacidad Instalada y Diversificación Energética en Sudamérica

https://tarea4juanhernandez7.streamlit.app/

## Descripción del proyecto

Este proyecto constituye la extensión comunicativa e interactiva del Análisis Exploratorio de Datos (EDA) desarrollado sobre la infraestructura de generación eléctrica en Sudamérica. Su objetivo principal es traducir hallazgos estadísticos y patrones técnicos de capacidad instalada en una herramienta visual intuitiva para tomadores de decisiones, analistas y público no técnico, permitiendo explorar de forma dinámica cómo se distribuye la potencia eléctrica por país y por fuente primaria de generación.

Para el análisis se utilizó el subconjunto regional de Sudamérica (`power_plants_sa.csv`, con **3,052 centrales eléctricas** registradas across **11 países**), extraído del *Global Power Plant Database* compilado por el World Resources Institute (WRI). Este conjunto de datos reúne información georreferenciada, tecnología de generación (`fuel1`), capacidad instalada en megavatios (`capacity_mw`) y registros históricos de producción energética, lo que permite evaluar el grado de concentración tecnológica y comparar el perfil energético de Colombia frente a sus pares regionales.
ámicos por país, tecnología y rango de capacidad instalada, acompañados de métricas resumen, 
El dashboard desarrollado en Streamlit ofrece filtros dintablas exploratorias, visualizaciones adaptativas y una sección de narrativa ejecutiva diseñada para apoyar decisiones de planeación y diversificación energética.

---

## Enlace al dashboard publicado

Accede a la aplicación interactiva desplegada en Streamlit Community Cloud aquí:  
https://tarea4juanhernandez7.streamlit.app/

---

Hallazgos principales del EDA

Fuerte predominio hidroeléctrico y térmico en número de plantas:** De las 3,052 centrales analizadas en Sudamérica, la generación hidroeléctrica (`Hydro`, 916 plantas) y térmica derivada del petróleo (`Oil`, 817 plantas) concentran más del 56 % de las instalaciones, seguidas por energía eólica (`Wind`, 482) y biomasa (`Biomass`, 477).
Alta asimetría en la escala de las centrales:** La capacidad instalada regional presenta una media de 86.66 MW frente a una mediana de apenas 13.12 MW** (con una desviación estándar de **379.83 MW** y un máximo de **8,851 MW**), lo que evidencia la coexistencia de un gran número de pequeñas centrales distribuidas junto a unas pocas megacentrales que aportan el grueso de la potencia.
Concentración geográfica de la infraestructura:** Brasil lidera ampliamente el registro regional con 2,340 plantas** (76.7 % del total sudamericano), seguido por Chile (253), Argentina (241) y Uruguay (73), mientras que Colombia cuenta con **21 centrales** de gran escala registradas en esta base global.
Diferencias estadísticamente significativas por tecnología:** La validación estadística confirma que la capacidad instalada varía de forma significativa según el tipo de combustible o fuente primaria, reflejando diferencias estructurales de diseño y escala entre proyectos hidroeléctricos/térmicos tradicionales y plantas solares o de biomasa.
Oportunidad de diversificación frente a la vulnerabilidad climática:** La elevada dependencia de fuentes hídricas en varios países de la región subraya la necesidad estratégica de acelerar la incorporación de energías renovables no convencionales (eólica y solar) como respaldo complementario ante fenómenos climáticos extremos.

---

Repositorio en Github
https://github.com/judaherma/Tarea4_JuanHernandez_7
