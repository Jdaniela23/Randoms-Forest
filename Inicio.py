# Sistema de Diagnóstico Médico con IA - Random Forest
import streamlit as st
import subprocess
import sys
from pathlib import Path

# Configuración de la página
st.set_page_config(
    page_title="Sistema Random Forest",
    page_icon="🌳",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CSS personalizado
st.markdown("""
<style>
    .main-header {
        text-align: center;
        color: #2E8B57;
        font-size: 3rem;
        margin-bottom: 1rem;
    }
    .nav-button {
        width: 100%;
        margin: 0.5rem 0;
        padding: 0.75rem;
        border-radius: 10px;
        border: none;
        font-size: 1.1rem;
        font-weight: bold;
        cursor: pointer;
        transition: all 0.3s ease;
    }
    .nav-button:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 8px rgba(0,0,0,0.2);
    }
    .info-box {
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
        padding: 1.5rem;
        border-radius: 15px;
        margin: 1rem 0;
        border-left: 5px solid #2E8B57;
    }
</style>
""", unsafe_allow_html=True)


# Contenido principal
st.markdown('<h1 class="main-header">🌳 Random Forest</h1>', unsafe_allow_html=True)

# Información sobre Random Forest
st.markdown("""
<div class="info-box">
<h3>🤖 ¿Qué es Random Forest?</h3>
Random Forest es un algoritmo de aprendizaje automático que agrupa múltiples árboles de decisión para realizar predicciones más precisas y robustas. Funciona creando muchos árboles independientes, cada uno entrenado en subconjuntos aleatorios de los datos y características, para luego combinar sus predicciones (por votación o promedio) y obtener un resultado final confiable.
</div>
""", unsafe_allow_html=True)

# Imagen
col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    st.image("https://cdn.dida.do/bird-(9)-1733138076.png", width=400)

# Características del sistema
st.markdown("## 🚀 Características del Sistema")

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    ### 🏥 Sistema de Diagnóstico
    - ✅ Evaluación de 10 síntomas médicos
    - ✅ Detección de emergencias críticas
    - ✅ Análisis de probabilidades detallado
    - ✅ Interfaz web moderna e intuitiva
    """)

with col2:
    st.markdown("""
    ### 🎯 Entrenamiento Personalizado
    - ✅ Configuración de número de árboles
    - ✅ Ajuste de parámetros del modelo
    - ✅ Visualizaciones de resultados
    - ✅ Métricas de evaluación completas
    """)

# Preguntas de estudio
st.markdown("## 📚 Preguntas de Estudio")
st.markdown("*Responde de forma clara y completa. Puedes utilizar ejemplos para enriquecer tus respuestas.*")

with st.expander("🤔 Ver preguntas sobre Random Forest"):
    st.markdown("""
    1. **¿Qué es el algoritmo Random Forest y para qué se utiliza?:
                Es un alogoritmo de aprendizaje automático que combina múltiples árboles  🌳 
                para mejorar la precisión y robustez de las predicciones en tareas de clasificación
                y regresión.  **
    2. **Explica cómo funciona Random Forest durante la fase de entrenamiento:
                - Para cada árbol en el bosque, el algoritmo toma una muestra aleatoria
                 con reemplazo del conjunto de datos de entrenamiento original. 
                Esto significa que algunas filas (ejemplos) pueden aparecer varias
                 veces en la muestra, mientras que otras no se seleccionan en absoluto.
                 Esta aleatoriedad asegura que cada árbol se entrene con un conjunto de datos 
                ligeramente diferente, lo que ayuda a reducir la varianza y a evitar el sobreajuste 
                (overfitting).
                - En cada nodo de un árbol de decisión individual, el algoritmo no considera todas 
                las características disponibles para encontrar la mejor división. En su lugar, 
                selecciona un subconjunto aleatorio de características para evaluar. La mejor división
                 se encuentra dentro de este pequeño grupo de características. Esto descorrelaciona 
                los árboles, impidiendo que una característica muy predictiva domine y haga que todos
                 los árboles se vean iguales.
                - Cada árbol de decisión individual se entrena con su subconjunto de datos y 
                características. El proceso de construcción del árbol se detiene cuando se alcanza 
                una profundidad máxima, se llega a un número mínimo de muestras por hoja o cuando no se
                 puede mejorar más la división.
                -Una vez que todos los árboles han sido construidos y entrenados, el modelo Random Forest 
                está listo para hacer predicciones. Para un nuevo dato, cada árbol del bosque hace su propia
                 predicción.

                     Para problemas de clasificación: El resultado final es la moda (el voto mayoritario)
                     de las predicciones de todos los árboles. Por ejemplo, si 7 de 10 árboles predicen
                     "clase A" y 3 predicen "clase B", el resultado final es "clase A".

                     Para problemas de regresión: El resultado final es el promedio de las predicciones de 
                    todos los árboles.
                
                **
    3. **¿Por qué Random Forest se considera un algoritmo de ensamble?
                R: Dado que el bosque aleatorio combina varios modelos de árboles de decisión en uno,
                se le conoce como algoritmo de conjutno. Por ejemplo, en lugar de constuir un
                árbol de decosión para predecir EUR/1000 ft,usar un solo árbool podría resultar en un 
                valor erróneo debido a la varianza en las predicciones. 

    4. **¿Cuál es la diferencia principal entre un árbol de decisión y un Random Forest?
             La diferencia principal es que un árbol de decisión es un modelo único que toma decisiones secuenciales, mientras que un Random Forest es un conjunto de muchos árboles de decisión que trabajan juntos. 🌳🌲

Un árbol de decisión funciona como un diagrama de flujo, dividiendo los datos en ramas basadas en preguntas sobre las características, hasta llegar a una conclusión (la "hoja"). Un solo árbol puede ser propenso a sobreajustarse a los datos de entrenamiento (overfitting), lo que lo hace menos preciso con datos nuevos.

Un Random Forest ("Bosque Aleatorio") mejora esto construyendo múltiples árboles de decisión de forma aleatoria, cada uno con un subconjunto de los datos originales. La predicción final se basa en la "democracia" o el promedio de las predicciones de todos los árboles del bosque. Esto reduce el sobreajuste y aumenta significativamente la precisión y la robustez del modelo.   **
    
    5. **¿Qué ventajas ofrece Random Forest frente a otros modelos de aprendizaje supervisado?**
                Random Forest es superior a otros modelos de aprendizaje supervisado, especialmente a los árboles de decisión individuales, gracias a su capacidad para reducir el sobreajuste (overfitting) y mejorar la precisión. 🎯

Estas son sus principales ventajas:

1. Robustez y mayor precisión
Random Forest construye múltiples árboles de decisión, cada uno con una muestra aleatoria de los datos y de las características. La predicción final es un promedio o un voto de la mayoría de las predicciones de todos los árboles. Este enfoque de "ensamble" reduce la varianza y la sensibilidad del modelo a los datos de entrenamiento, lo que lo hace más preciso y robusto con datos nuevos o no vistos.

2. Manejo de datos y características
Gestión de datos de alta dimensionalidad: Funciona eficazmente con conjuntos de datos que tienen un gran número de características. Al seleccionar aleatoriamente subconjuntos de características para cada árbol, evita la "maldición de la dimensionalidad".

Importancia de las características: El algoritmo puede calcular y clasificar qué características son las más relevantes para la predicción, lo que ayuda a los analistas a entender el problema y simplificar el modelo.

Tolerancia a datos faltantes: No requiere una limpieza de datos exhaustiva, ya que puede manejar de forma inherente los valores faltantes.

3. Versatilidad
Puede aplicarse tanto a problemas de clasificación (categorías) como de regresión (valores continuos). Esto lo convierte en una herramienta versátil para una amplia gama de tareas de Machine Learning, desde la predicción de precios hasta el diagnóstico médico.
                
    6. **Menciona dos aplicaciones reales en las que se podría usar Random Forest.**
                Diagnóstico médico: Se utiliza para predecir enfermedades basándose en síntomas, datos del paciente y resultados de laboratorio. Por ejemplo, puede clasificar si un tumor es maligno o benigno, o identificar el riesgo de padecer una enfermedad cardíaca.

Detección de fraude bancario: El modelo analiza el comportamiento de las transacciones (monto, hora, ubicación, etc.) y las clasifica como legítimas o fraudulentas en tiempo real. Esto permite a los bancos bloquear transacciones sospechosas y proteger a sus clientes.
                
    7. **¿Qué significa el término "bootstrap" en el contexto de Random Forest?
                **
                En el contexto de Random Forest, "bootstrap" significa la técnica de muestreo con reemplazo. Este es el primer paso en la creación del "bosque" de árboles de decisión. 🌲
                ¿Por qué es importante el "bootstrap"?
El objetivo principal del muestreo con reemplazo es crear diversidad entre los árboles del bosque. Al entrenar cada árbol con un conjunto de datos ligeramente diferente, se asegura que los árboles no sean idénticos, lo que evita que el modelo completo se sobreajuste (overfitting) a los datos de entrenamiento.

Esto permite que el Random Forest tenga una mayor capacidad para generalizar y hacer predicciones precisas sobre datos nuevos, no vistos previamente.
    """)
    

# Footer
st.markdown("---")
st.markdown("🔬 **Desarrollado con Streamlit y scikit-learn** | 🌳 **Random Forest ML System**")
