# --------------------------------------------------------------------
# Clase 9 · Entrenar y evaluar un árbol
# Diapositiva: clases/clase-09-proyectos.html#modelo
#
# QUÉ VAS A APRENDER
#   Separar datos de entrenamiento y prueba, entrenar árboles y
#   reconocer el sobreajuste.
#
# CÓMO EJECUTARLO
#   En PyCharm: clic derecho en el editor → Run.
#   En la terminal, desde la carpeta ejemplos-ppcd:
#   uv run clase-09/arbol.py
# --------------------------------------------------------------------

from sklearn.datasets import make_moons
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

# Creamos 600 puntos de dos clases. X tiene los datos y y tiene la clase.
# noise los mezcla un poco y random_state permite repetir el resultado.
X, y = make_moons(n_samples=600, noise=0.3, random_state=42)

# Guardamos el 25 % para la prueba: el modelo no lo usa para aprender.
# stratify=y conserva la proporción de cada clase en las dos partes.
X_tr, X_te, y_tr, y_te = train_test_split(
    X, y, test_size=0.25, stratify=y, random_state=42)

print("profundidad | entrenamiento | prueba")

# max_depth limita cuántas preguntas seguidas puede hacer el árbol.
# Con None, puede crecer sin ese límite.
for p in (1, 4, None):
    arbol = DecisionTreeClassifier(max_depth=p, random_state=42)

    # fit() entrena el modelo.
    arbol.fit(X_tr, y_tr)

    # score() calcula la exactitud: 1.00 significa que acertó en todo.
    ent = arbol.score(X_tr, y_tr)
    pru = arbol.score(X_te, y_te)

    # > alinea a la derecha. 11 y 13 son los anchos de las columnas.
    print(f"{str(p):>11} | {ent:>13.2f} | {pru:.2f}")

# Sin límite, el árbol acierta en todo el entrenamiento, pero no en
# la prueba. Esa diferencia es una señal de sobreajuste.


# --------------------------------------------------------------------
# SALIDA ESPERADA (Python 3.15.2)
#   profundidad | entrenamiento | prueba
#             1 |          0.82 | 0.85
#             4 |          0.90 | 0.91
#          None |          1.00 | 0.89
#
# RETO
#   Cambia noise=0.3 por 0.1. ¿Qué pasa con la diferencia entre
#   entrenamiento y prueba?
# --------------------------------------------------------------------
