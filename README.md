# Programación para la Ciencia de Datos (PPCD)

Sitio web del curso **Programación para la Ciencia de Datos**, semestre 2027-1. Reúne **10 clases**, que se pueden leer como guía o proyectar como diapositivas, y **56 ejemplos en Python** con comentarios y retos.

Es un sitio estático, hecho con HTML, CSS y JavaScript. No hay que compilarlo ni instalar nada para verlo.

Todos pueden usar, modificar y compartir el material propio del curso. Consulta las condiciones y excepciones en [Licencia](#licencia).

## Contenido

| Clase | Tema |
|---|---|
| [0](clases/clase-00-inicio.html) | Inicio: la asignatura y por qué programar |
| [1](clases/clase-01-entorno.html) | Entorno de trabajo: Python 3.15 y PyCharm |
| [2](clases/clase-02-algoritmos.html) | Fundamentos de algoritmia |
| [3](clases/clase-03-fundamentos.html) | Fundamentos de Python |
| [4](clases/clase-04-arreglos.html) | Arreglos en Python |
| [5](clases/clase-05-funciones.html) | Funciones |
| [6](clases/clase-06-poo.html) | Programación orientada a objetos |
| [7](clases/clase-07-numpy-pandas.html) | Manejo de datos con NumPy y pandas |
| [8](clases/clase-08-visualizacion.html) | Visualización de datos |
| [9](clases/clase-09-proyectos.html) | Proyectos de ciencia de datos |

Las clases 0 a 6 tratan los fundamentos de programación; las clases 7 a 9, la ciencia de datos. En GitHub, estos enlaces muestran el código HTML. Para ver las clases, abre el sitio como se explica a continuación.

## Ver el sitio

Clona o descarga el repositorio y abre `index.html` en el navegador. También puedes usar un servidor local. Desde la raíz del repositorio, ejecuta:

```bash
python3 -m http.server 8000 --bind 127.0.0.1
```

En Windows, usa `py` en lugar de `python3`. Luego abre <http://localhost:8000>. Para detener el servidor, pulsa `Ctrl + C`.

Las fuentes (Google Fonts) y los colores del código (highlight.js) se cargan de internet. Sin conexión puedes leer las clases, pero se verán distintas.

### Modo presentación

Pulsa `P` en cualquier página o usa el botón **Modo Presentación**.

| Tecla | Acción |
|---|---|
| `P` | Entrar o salir |
| `→`, `Espacio` o `Av Pág` | Avanzar |
| `←` o `Re Pág` | Retroceder |
| `↓` / `↑` | Desplazar una diapositiva que no cabe en la pantalla |
| `Inicio` / `Fin` | Ir a la primera / última diapositiva |
| `Esc` | Salir |

Para abrir una clase directamente en este modo, agrega `?mode=slides` a su dirección. Para abrir una diapositiva específica, agrega su número; por ejemplo, `#slide-3`.

## Ejecutar los ejemplos

Necesitas [uv](https://docs.astral.sh/uv/) y Python 3.15. La Clase 1 explica cómo instalarlos. Desde la raíz del repositorio, ejecuta:

```bash
cd ejemplos
uv sync --locked
uv run clase-01/verificar.py
```

Al final debe aparecer `¡Todo listo!`. Desde la misma carpeta puedes ejecutar cualquier ejemplo:

```bash
uv run clase-02/factorial.py
uv run streamlit run clase-09/tablero.py
```

El segundo comando abre un tablero. En Windows ARM no está disponible porque los archivos del curso no instalan Streamlit en ese sistema.

La [guía de los ejemplos](ejemplos/README.md) incluye la instalación con pip, la lista completa, la descripción de los datos y soluciones a errores comunes. También indica qué ejemplos **fallan a propósito**. Los estudiantes pueden descargar todo en [`ejemplos-ppcd.zip`](ejemplos/ejemplos-ppcd.zip), sin clonar el repositorio.

## Estructura

```text
.
├── index.html               # portal del curso
├── ejemplos.html            # lista de ejemplos para descargar
├── assets/
│   ├── course.js            # semestre, lista de clases, menús e iconos
│   ├── presentation.js      # modo presentación y botones para copiar código
│   ├── styles.css           # estilos del sitio
│   └── img/                 # gráficas de las clases
├── clases/                  # una página HTML por clase
├── ejemplos/
│   ├── README.md            # guía para estudiantes
│   ├── LICENCIA.md          # licencia de los ejemplos, incluida en el ZIP
│   ├── clase-00/ … clase-09/
│   ├── datos/               # archivos CSV de los ejemplos
│   ├── ejemplos-ppcd.zip    # descarga completa
│   ├── pyproject.toml       # librerías del curso
│   ├── requirements.txt     # alternativa para instalar con pip
│   └── uv.lock              # versiones exactas
├── recursos/                # archivos de librerías que se descargan en la Clase 1
├── .nojekyll                # evita que GitHub Pages convierta los archivos .md
├── LICENSE                  # CC BY 4.0: contenido del curso
├── LICENSE-CODE             # MIT: código
└── LICENCIAS-TERCEROS.md    # material con otras condiciones
```

## Mantenimiento

- **Cambiar de semestre:** en el sitio, edita `SEMESTRE` en `assets/course.js`. Actualízalo también al comienzo de este README.
- **Agregar una clase:** crea su página en `clases/`, con su número en `data-week`, y agrégala a `CLASES` en `assets/course.js`. El valor de `data-week` debe ser igual al de `key`. Así aparecerá en los menús y en el portal. Actualiza también la cantidad de clases en `index.html` y la información de este README.
- **Cambiar un ejemplo:** si el código también aparece en una clase, cámbialo en ambos lugares. Si agregas o quitas ejemplos, actualiza `ejemplos.html`, la guía de los ejemplos y la cantidad total en `index.html` y en este README. Después, actualiza el ZIP.
- **Cambiar librerías:** edita `ejemplos/pyproject.toml` y `ejemplos/requirements.txt`. Ejecuta `uv lock` dentro de `ejemplos/` y copia esos dos archivos y `uv.lock` a `recursos/`, porque ambas carpetas deben tener las mismas versiones. Prueba los ejemplos y actualiza el ZIP. Si cambia la versión de Python, revisa también las páginas, los ejemplos y las guías que la mencionan.

### Actualizar el ZIP

El ZIP **no se actualiza solo**. Si cambias algo dentro de `ejemplos/`, primero guarda los cambios en un commit. Luego ejecuta este comando desde la raíz del repositorio:

```bash
git archive --format=zip --prefix=ejemplos-ppcd/ -o ejemplos/ejemplos-ppcd.zip HEAD:ejemplos ':(exclude)ejemplos-ppcd.zip'
```

En Windows, ejecútalo en PowerShell o Git Bash. El comando usa los archivos del último commit, así que no incluye `.venv` ni los cambios sin guardar en Git. Después, haz otro commit con el ZIP actualizado.

## Datos

- **`airline_loyalty.csv`:** encuesta de satisfacción de pasajeros. No fue creada para este curso. Su estructura corresponde a [Airline Passenger Satisfaction](https://www.kaggle.com/datasets/teejmahal20/airline-passenger-satisfaction), de Kaggle. **No está incluida en la licencia del curso**: no encontramos una licencia que permita redistribuirla. Consulta los [detalles](LICENCIAS-TERCEROS.md#datos-de-la-aerolínea).
- **`diabetes_multiclase_4200.csv`:** datos sintéticos y educativos. **No sirven para hacer diagnósticos.**

La [guía de los ejemplos](ejemplos/README.md#datos) describe las columnas de cada archivo.

## Licencia

© 2026 Sebastian Zapata. Puedes usar, modificar y compartir el material propio del curso, **incluso con fines comerciales**, si cumples estas condiciones:

| Material | Licencia | Qué debes hacer |
|---|---|---|
| Textos, diapositivas, guías, gráficas propias y `diabetes_multiclase_4200.csv` | [CC BY 4.0](LICENSE) ([resumen en español](https://creativecommons.org/licenses/by/4.0/deed.es)) | Mencionar al autor, enlazar la licencia e indicar si hiciste cambios |
| Código del sitio (HTML, CSS y JavaScript), ejemplos en Python, fragmentos de código de las clases y archivos de configuración | [MIT](LICENSE-CODE) | Conservar el aviso de derechos de autor y el texto de la licencia |

Para mencionar al autor, puedes usar este texto y agregar un enlace al material original:

> «Programación para la Ciencia de Datos», de Sebastian Zapata, con licencia [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es).

**Excepciones:** estas licencias no se aplican al [material de terceros](LICENCIAS-TERCEROS.md), como los datos de la aerolínea y los iconos. El ZIP tiene material con distintas condiciones, que se explican en su archivo `LICENCIA.md`.
