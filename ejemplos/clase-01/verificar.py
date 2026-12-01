# --------------------------------------------------------------------
# Clase 1 · Verificar el entorno
# Diapositiva: clases/clase-01-entorno.html#actividad
#
# QUÉ VAS A APRENDER
#   Comprobar que Python y las librerías principales están instalados.
#
# CÓMO EJECUTARLO
#   En PyCharm: clic derecho en el editor → Run.
#   En la terminal, desde la carpeta ejemplos-ppcd:
#   uv run clase-01/verificar.py
# --------------------------------------------------------------------

# Si falta una librería, una de estas líneas mostrará ModuleNotFoundError.
# En ese caso, ejecuta primero: uv sync --locked
import sys
import numpy as np
import pandas as pd
import sklearn

# __version__ guarda la versión instalada de cada librería.
print("Python      ", sys.version.split()[0])
print("NumPy       ", np.__version__)
print("pandas      ", pd.__version__)
print("scikit-learn", sklearn.__version__)

# version_info[:2] toma los dos primeros números de la versión: 3 y 15.
if sys.version_info[:2] == (3, 15):
    print("¡Todo listo!")
else:
    print("Revisa el intérprete")


# --------------------------------------------------------------------
# SALIDA ESPERADA (Python 3.15.2)
#   Python       3.15.2
#   NumPy        2.5.5
#   pandas       3.1.2
#   scikit-learn 1.9.1
#   ¡Todo listo!
#
# RETO
#   Importa matplotlib y muestra también su versión.
# --------------------------------------------------------------------
