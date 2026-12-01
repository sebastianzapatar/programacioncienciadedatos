# Ejemplos de Programación para la Ciencia de Datos

Aquí están los **56 ejemplos en Python** de las clases. Cada archivo indica qué vas a aprender y cómo ejecutarlo. También tiene comentarios, la salida esperada y un reto.

## Cómo empezar

1. Descarga `ejemplos-ppcd.zip` y **descomprímelo**. No ejecutes los programas dentro del .zip.
2. Si no tienes Python 3.15, PyCharm y uv, sigue primero la Clase 1.
3. En PyCharm, elige **File → Open** y abre la carpeta `ejemplos-ppcd`.
4. Abre la terminal de PyCharm y ejecuta:

   ```bash
   uv sync --locked
   ```

   Este comando crea la carpeta `.venv` e instala las librerías. Necesitas internet.
5. Comprueba que todo funcione:

   ```bash
   uv run clase-01/verificar.py
   ```

   Al final debe aparecer `¡Todo listo!`.
6. Para usar el botón **Run**, elige como intérprete del proyecto el Python que está en `.venv`.

**¿No puedes usar uv?** Crea un entorno virtual con Python 3.15, actívalo y ejecuta `python -m pip install -r requirements.txt`. Luego ejecuta los programas con `python` en lugar de `uv run`.

## Cómo estudiar cada ejemplo

1. Lee el comienzo del archivo y abre la diapositiva que indica.
2. Antes de ejecutarlo, piensa qué va a mostrar.
3. Ejecútalo y compara el resultado con la salida esperada.
4. Usa el depurador para ver cómo cambian las variables.
5. Cambia un valor, ejecútalo otra vez y haz el reto.

Tres ejemplos **terminan con un error a propósito** para que aprendas a leer el mensaje: `errores_claros.py`, `diccionario_fijo.py` y `tuplas.py`. Además, `clase-01/promedio.py` tiene un error de cálculo que debes encontrar con el depurador.

## Lista de ejemplos

### Clase 0: Inicio

| Archivo | Tema |
|---|---|
| [`promedio.py`](clase-00/promedio.py) | Promedio de un grupo |

### Clase 1: Python y PyCharm

| Archivo | Tema |
|---|---|
| [`errores_claros.py`](clase-01/errores_claros.py) | Errores más claros en Python 3.15 |
| [`diccionario_fijo.py`](clase-01/diccionario_fijo.py) | frozendict: un diccionario que no cambia |
| [`unir_listas.py`](clase-01/unir_listas.py) | Unir listas con * |
| [`carga_diferida.py`](clase-01/carga_diferida.py) | Carga diferida con lazy import |
| [`main.py`](clase-01/main.py) | Tu primer programa |
| [`promedio.py`](clase-01/promedio.py) | Encuentra el error con el depurador |
| [`verificar.py`](clase-01/verificar.py) | Verificar el entorno |

### Clase 2: Algoritmos

| Archivo | Tema |
|---|---|
| [`area_rectangulo.py`](clase-02/area_rectangulo.py) | Área de un rectángulo |
| [`par_impar.py`](clase-02/par_impar.py) | Par o impar |
| [`mayor_de_tres.py`](clase-02/mayor_de_tres.py) | El mayor de tres números |
| [`suma_hasta_n.py`](clase-02/suma_hasta_n.py) | Suma de 1 a n |
| [`factorial.py`](clase-02/factorial.py) | Factorial |
| [`promedio_notas.py`](clase-02/promedio_notas.py) | Promedio y aprobados |
| [`suma_digitos.py`](clase-02/suma_digitos.py) | Suma de los dígitos |
| [`validar_nota.py`](clase-02/validar_nota.py) | Validar una entrada |
| [`fibonacci.py`](clase-02/fibonacci.py) | Secuencia de Fibonacci |

### Clase 3: Fundamentos

| Archivo | Tema |
|---|---|
| [`variables.py`](clase-03/variables.py) | Variables y tipos de datos |
| [`operadores.py`](clase-03/operadores.py) | Operadores |
| [`entrada.py`](clase-03/entrada.py) | Entrada y salida de datos |
| [`mayor.py`](clase-03/mayor.py) | Decisiones con if, elif y else |
| [`impares.py`](clase-03/impares.py) | Números impares con for |
| [`triangulo.py`](clase-03/triangulo.py) | Triángulo con ciclos anidados |
| [`multiplos.py`](clase-03/multiplos.py) | Múltiplos de 5 con while |
| [`tabla.py`](clase-03/tabla.py) | Tabla de multiplicar |

### Clase 4: Arreglos

| Archivo | Tema |
|---|---|
| [`listas.py`](clase-04/listas.py) | Listas: acceder a los datos |
| [`metodos.py`](clase-04/metodos.py) | Listas: modificar los datos |
| [`tuplas.py`](clase-04/tuplas.py) | Tuplas |
| [`conjuntos.py`](clase-04/conjuntos.py) | Conjuntos |
| [`diccionarios.py`](clase-04/diccionarios.py) | Diccionarios |

### Clase 5: Funciones

| Archivo | Tema |
|---|---|
| [`potencia.py`](clase-05/potencia.py) | Crear una función |
| [`return_print.py`](clase-05/return_print.py) | La diferencia entre return y print |
| [`factura.py`](clase-05/factura.py) | Valores por defecto y argumentos con nombre |
| [`listas.py`](clase-05/listas.py) | Funciones que reciben listas |
| [`dados.py`](clase-05/dados.py) | Usar funciones de un módulo |
| [`factorial.py`](clase-05/factorial.py) | Función factorial |
| [`palabras.py`](clase-05/palabras.py) | Invertir una palabra |

### Clase 6: POO

| Archivo | Tema |
|---|---|
| [`carro.py`](clase-06/carro.py) | Nuestra primera clase |
| [`herencia.py`](clase-06/herencia.py) | Herencia |
| [`cuenta_bancaria.py`](clase-06/cuenta_bancaria.py) | Caso: cuenta bancaria |

### Clase 7: NumPy y pandas

| Archivo | Tema |
|---|---|
| [`arreglos.py`](clase-07/arreglos.py) | NumPy: crear arreglos |
| [`vectorizar.py`](clase-07/vectorizar.py) | NumPy: operar con todos los datos |
| [`estudiantes.py`](clase-07/estudiantes.py) | pandas: crear una tabla |
| [`filtros.py`](clase-07/filtros.py) | pandas: seleccionar y filtrar |
| [`columnas.py`](clase-07/columnas.py) | pandas: crear columnas y ordenar |
| [`resumen.py`](clase-07/resumen.py) | pandas: agrupar y resumir |
| [`nulos.py`](clase-07/nulos.py) | pandas: datos nulos |
| [`aerolinea.py`](clase-07/aerolinea.py) | pandas: leer y explorar un archivo |

### Clase 8: Visualización

| Archivo | Tema |
|---|---|
| [`histograma.py`](clase-08/histograma.py) | Matplotlib: distribución de la edad |
| [`satisfaccion.py`](clase-08/satisfaccion.py) | Seaborn: satisfacción por clase |
| [`porcentajes.py`](clase-08/porcentajes.py) | Comparar cantidades y porcentajes |
| [`interactiva.py`](clase-08/interactiva.py) | Plotly: gráfica interactiva |

### Clase 9: Proyectos

| Archivo | Tema |
|---|---|
| [`gini.py`](clase-09/gini.py) | ¿Cómo decide un árbol? |
| [`arbol.py`](clase-09/arbol.py) | Entrenar y evaluar un árbol |
| [`diabetes.py`](clase-09/diabetes.py) | Reunir los pasos en un Pipeline |
| [`tablero.py`](clase-09/tablero.py) | Tablero con Streamlit |

## Datos

### `datos/airline_loyalty.csv`

Encuesta de satisfacción de pasajeros, con 103.904 filas. Se usa en las clases 7, 8 y 9.

| Columnas | Qué contienen |
|---|---|
| `id` | Identificador numérico |
| `Gender`, `Age` | Género y edad |
| `Customer Type`, `Type of Travel`, `Class` | Tipo de cliente, motivo del viaje y clase |
| `Flight Distance` | Distancia del vuelo |
| Desde `Inflight wifi service` hasta `Cleanliness` | Calificaciones de servicios. Van de 0 a 5, aunque `Baggage handling` empieza en 1. La fuente aclara que, en el wifi, 0 significa "no aplica" |
| `Departure Delay in Minutes`, `Arrival Delay in Minutes` | Minutos de retraso al salir y al llegar; la segunda tiene 310 datos nulos |
| `satisfaction` | Satisfecho, o neutral o insatisfecho |

La estructura de la tabla corresponde a [Airline Passenger Satisfaction](https://www.kaggle.com/datasets/teejmahal20/airline-passenger-satisfaction), publicada en Kaggle por TJ Klein a partir de datos de John D. Los datos no fueron creados para este curso. **No están incluidos en la licencia del curso**: no encontramos una licencia que permita redistribuirlos. Antes de compartirlos, consulta a sus autores.

### `datos/diabetes_multiclase_4200.csv`

Datos **sintéticos y educativos**, con 4.200 filas. Se usan en la Clase 9. **No sirven para hacer diagnósticos.** Algunas columnas tienen datos nulos para practicar cómo tratarlos.

| Columnas | Qué contienen |
|---|---|
| `id_paciente` | Identificador numérico; no se usa para predecir |
| `edad`, `sexo`, `imc` | Edad, sexo e índice de masa corporal |
| `glucosa_ayunas_mg_dl`, `hba1c_pct` | Glucosa en ayunas y hemoglobina glicosilada |
| `presion_sistolica_mmhg`, `trigliceridos_mg_dl`, `hdl_mg_dl` | Presión sistólica, triglicéridos y colesterol HDL |
| `actividad_fisica_min_sem` | Minutos de actividad física por semana |
| `antecedente_familiar` | Antecedente familiar: 0 = no, 1 = sí |
| `estado_diabetes` | Lo que se quiere predecir: `No_diabetes`, `Sospechoso` o `Diabetes` |

## Licencia

Puedes usar, modificar y compartir los programas (MIT), así como esta guía y los datos de diabetes (CC BY 4.0). Los datos de la aerolínea no están incluidos. Lee las condiciones en [`LICENCIA.md`](LICENCIA.md).

## Si algo falla

| Qué aparece | Qué hacer |
|---|---|
| `ModuleNotFoundError` | Ejecuta `uv sync --locked`. En PyCharm, revisa que el intérprete sea el de `.venv` |
| `FileNotFoundError` | Conserva la carpeta `datos` junto a las carpetas de las clases. Si descargaste un solo `.py`, crea a su lado una carpeta `datos` y guarda allí el CSV |
| El programa parece detenido | Puede estar esperando un dato: escríbelo y pulsa Enter. Si hay una gráfica en otra ventana, ciérrala |
| El tablero no se abre | Ejecuta `uv run streamlit run clase-09/tablero.py` en la terminal |
| Streamlit no está en Windows ARM | Los archivos del curso no lo instalan en ese sistema; usa un computador x64 |
