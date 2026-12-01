# --------------------------------------------------------------------
# Clase 9 · Reunir los pasos en un Pipeline
# Diapositiva: clases/clase-09-proyectos.html#pipeline
#
# QUÉ VAS A APRENDER
#   Preparar datos, entrenar un modelo y revisar sus métricas con un
#   Pipeline.
#
# CÓMO EJECUTARLO
#   En PyCharm: clic derecho en el editor → Run.
#   En la terminal, desde la carpeta ejemplos-ppcd:
#   uv run clase-09/diabetes.py
#
# DATOS
#   Necesita datos/diabetes_multiclase_4200.csv (incluido en la descarga completa).
# --------------------------------------------------------------------

# Los datos son sintéticos y educativos.
# Este modelo no sirve para hacer diagnósticos.
from pathlib import Path
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.metrics import classification_report
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder

# ---------- 1. Cargar los datos ----------
# Buscamos el CSV en la carpeta "datos". Puede estar junto a este archivo
# o una carpeta más arriba, como en la descarga completa.
carpeta = Path(__file__).resolve().parent
ruta = carpeta / "datos" / "diabetes_multiclase_4200.csv"
if not ruta.exists():
    ruta = carpeta.parent / "datos" / "diabetes_multiclase_4200.csv"

# utf-8-sig quita una marca invisible que tiene este archivo al comienzo.
df = pd.read_csv(ruta, encoding="utf-8-sig")

# ---------- 2. Separar los datos ----------
# X: datos para predecir. Quitamos el identificador y la respuesta.
# y: la respuesta que el modelo debe aprender a predecir.
X = df.drop(columns=["id_paciente", "estado_diabetes"])
y = df["estado_diabetes"]

# Guardamos el 20 % para la prueba.
X_tr, X_te, y_tr, y_te = train_test_split(
    X, y, test_size=0.2, stratify=y, random_state=42)

# ---------- 3. Definir cómo se preparan los datos ----------
# Sexo: completa los nulos con el valor más frecuente y
# convierte las categorías en columnas con ceros y unos.
# Las demás columnas (remainder): completa los nulos con la mediana.
preparar = ColumnTransformer([
    ("sexo", make_pipeline(
        SimpleImputer(strategy="most_frequent"),
        OneHotEncoder(handle_unknown="ignore")), ["sexo"]),
], remainder=SimpleImputer(strategy="median"))

# ---------- 4. Unir la preparación y el modelo ----------
# Un bosque aleatorio combina las predicciones de muchos árboles.
# class_weight="balanced" da más peso a las clases con menos casos.
modelo = make_pipeline(preparar, RandomForestClassifier(
    class_weight="balanced", random_state=42))

# ---------- 5. Entrenar y evaluar ----------
# Los valores para completar los nulos salen solo del entrenamiento.
# Así evitamos la fuga de datos.
modelo.fit(X_tr, y_tr)

# Muestra las métricas de cada clase. support es la cantidad de casos.
print(classification_report(y_te, modelo.predict(X_te)))


# --------------------------------------------------------------------
# SALIDA ESPERADA (Python 3.15.2)
#                 precision    recall  f1-score   support
#
#       Diabetes       0.91      0.95      0.93        75
#    No_diabetes       0.98      0.97      0.98       562
#     Sospechoso       0.91      0.91      0.91       203
#
#       accuracy                           0.96       840
#      macro avg       0.93      0.94      0.94       840
#   weighted avg       0.96      0.96      0.96       840
#
# RETO
#   Entrena también un DummyClassifier (de sklearn.dummy) y compara
#   sus resultados.
# --------------------------------------------------------------------
