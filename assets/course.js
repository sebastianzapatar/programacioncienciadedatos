/**
 * Fuente única del curso: semestre, clases, rutas e iconos.
 * Para agregar o renombrar una clase, o cambiar el semestre, edita SOLO este archivo.
 */
(function () {
    'use strict';

    const SEMESTRE = '2027-1';
    const BRAND = 'PPCD';

    const CLASES = [
        {
                "key": "0",
                "num": "00",
                "block": "base",
                "file": "clase-00-inicio.html",
                "short": "Inicio",
                "title": "Inicio: la asignatura y por qué programar",
                "ref": "Presentación del curso",
                "desc": "Objetivo, metodología, contenidos, evaluación, paradigmas de programación y por qué usamos Python."
        },
        {
                "key": "1",
                "num": "01",
                "block": "base",
                "file": "clase-01-entorno.html",
                "short": "Python y PyCharm",
                "title": "Entorno de trabajo: Python 3.15 y PyCharm",
                "ref": "Instalación paso a paso",
                "desc": "Instalar Python, PyCharm y uv; por qué usar uv frente a <code>requirements.txt</code> y Poetry; primer proyecto, depurador y notebooks."
        },
        {
                "key": "2",
                "num": "02",
                "block": "base",
                "file": "clase-02-algoritmos.html",
                "short": "Algoritmos",
                "title": "Fundamentos de algoritmia",
                "ref": "Del problema al programa",
                "desc": "Propiedades de un algoritmo, pseudocódigo, diagramas y nueve ejemplos llevados a Python."
        },
        {
                "key": "3",
                "num": "03",
                "block": "base",
                "file": "clase-03-fundamentos.html",
                "short": "Fundamentos",
                "title": "Fundamentos de Python",
                "ref": "Variables, decisiones y ciclos",
                "desc": "Variables, tipos, operadores, <code>input</code>, condicionales, <code>for</code> y <code>while</code>."
        },
        {
                "key": "4",
                "num": "04",
                "block": "base",
                "file": "clase-04-arreglos.html",
                "short": "Arreglos",
                "title": "Arreglos en Python",
                "ref": "Listas, tuplas, conjuntos, diccionarios",
                "desc": "Cómo crear, recorrer y modificar cada estructura, y cuándo conviene usar cada una."
        },
        {
                "key": "5",
                "num": "05",
                "block": "base",
                "file": "clase-05-funciones.html",
                "short": "Funciones",
                "title": "Funciones",
                "ref": "Código reutilizable",
                "desc": "Parámetros, <code>return</code>, valores por defecto, argumentos con nombre y módulos."
        },
        {
                "key": "6",
                "num": "06",
                "block": "base",
                "file": "clase-06-poo.html",
                "short": "POO",
                "title": "Programación orientada a objetos",
                "ref": "Clases, objetos y herencia",
                "desc": "Abstracción, constructor, métodos, herencia con <code>super()</code> y el caso de la cuenta bancaria."
        },
        {
                "key": "7",
                "num": "07",
                "block": "datos",
                "file": "clase-07-numpy-pandas.html",
                "short": "NumPy y pandas",
                "title": "Manejo de datos con NumPy y pandas",
                "ref": "Librerías I",
                "desc": "Operaciones vectorizadas, DataFrames, filtros, agrupaciones, datos nulos y lectura de archivos."
        },
        {
                "key": "8",
                "num": "08",
                "block": "datos",
                "file": "clase-08-visualizacion.html",
                "short": "Visualización",
                "title": "Visualización de datos",
                "ref": "Librerías II",
                "desc": "Matplotlib, Seaborn y Plotly con datos de satisfacción de pasajeros de una aerolínea."
        },
        {
                "key": "9",
                "num": "09",
                "block": "datos",
                "file": "clase-09-proyectos.html",
                "short": "Proyectos",
                "title": "Proyectos de ciencia de datos",
                "ref": "De los datos al modelo",
                "desc": "Metodología ASUM, estructura de un proyecto, árbol de decisión, evaluación y tablero en Streamlit."
        }
];

    /* Iconos Lucide (ISC; algunos vienen de Feather, MIT). Ver LICENCIAS-TERCEROS.md */
    const ICONS = {
        'book': '<path d="M2 3h6a4 4 0 0 1 4 4v14a3 3 0 0 0-3-3H2z"/><path d="M22 3h-6a4 4 0 0 0-4 4v14a3 3 0 0 1 3-3h7z"/>',
        'presentation': '<path d="M2 3h20"/><path d="M21 3v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V3"/><path d="m7 21 5-5 5 5"/>',
        'arrow-left': '<path d="m12 19-7-7 7-7"/><path d="M19 12H5"/>',
        'arrow-right': '<path d="M5 12h14"/><path d="m12 5 7 7-7 7"/>',
        'file-down': '<path d="M15 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7Z"/><path d="M14 2v4a2 2 0 0 0 2 2h4"/><path d="M12 18v-6"/><path d="m9 15 3 3 3-3"/>',
        'lightbulb': '<path d="M15 14c.2-1 .7-1.7 1.5-2.5 1-.9 1.5-2.2 1.5-3.5A6 6 0 0 0 6 8c0 1 .2 2.2 1.5 3.5.7.7 1.3 1.5 1.5 2.5"/><path d="M9 18h6"/><path d="M10 22h4"/>',
        'alert': '<path d="m21.73 18-8-14a2 2 0 0 0-3.48 0l-8 14A2 2 0 0 0 4 21h16a2 2 0 0 0 1.73-3"/><path d="M12 9v4"/><path d="M12 17h.01"/>',
        'info': '<circle cx="12" cy="12" r="10"/><path d="M12 16v-4"/><path d="M12 8h.01"/>',
        'check': '<circle cx="12" cy="12" r="10"/><path d="m9 12 2 2 4-4"/>',
        'menu': '<line x1="4" x2="20" y1="12" y2="12"/><line x1="4" x2="20" y1="6" y2="6"/><line x1="4" x2="20" y1="18" y2="18"/>',
        'x': '<path d="M18 6 6 18"/><path d="m6 6 12 12"/>',
        'maximize': '<path d="M8 3H5a2 2 0 0 0-2 2v3"/><path d="M21 8V5a2 2 0 0 0-2-2h-3"/><path d="M3 16v3a2 2 0 0 0 2 2h3"/><path d="M16 21h3a2 2 0 0 0 2-2v-3"/>',
        'home': '<path d="m3 9 9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><polyline points="9 22 9 12 15 12 15 22"/>',
        'code': '<polyline points="16 18 22 12 16 6"/><polyline points="8 6 2 12 8 18"/>',
        'flask': '<path d="M10 2v7.527a2 2 0 0 1-.211.896L4.72 20.55a1 1 0 0 0 .9 1.45h12.76a1 1 0 0 0 .9-1.45l-5.069-10.127A2 2 0 0 1 14 9.527V2"/><path d="M8.5 2h7"/><path d="M7 16h10"/>',
        'folder': '<path d="M20 20a2 2 0 0 0 2-2V8a2 2 0 0 0-2-2h-7.9a2 2 0 0 1-1.69-.9L9.6 3.9A2 2 0 0 0 7.93 3H4a2 2 0 0 0-2 2v13a2 2 0 0 0 2 2Z"/>',
        'clock': '<circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/>',
        'target': '<circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="6"/><circle cx="12" cy="12" r="2"/>',
        'wrench': '<path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.77-3.77a6 6 0 0 1-7.94 7.94l-6.91 6.91a2.12 2.12 0 0 1-3-3l6.91-6.91a6 6 0 0 1 7.94-7.94l-3.76 3.76z"/>',
        'tree': '<rect x="16" y="16" width="6" height="6" rx="1"/><rect x="2" y="16" width="6" height="6" rx="1"/><rect x="9" y="2" width="6" height="6" rx="1"/><path d="M5 16v-3a1 1 0 0 1 1-1h12a1 1 0 0 1 1 1v3"/><path d="M12 12V8"/>',
        'play': '<polygon points="6 3 20 12 6 21 6 3"/>',
        'terminal': '<polyline points="4 17 10 11 4 5"/><line x1="12" x2="20" y1="19" y2="19"/>',
        'layers': '<path d="m12.83 2.18a2 2 0 0 0-1.66 0L2.6 6.08a1 1 0 0 0 0 1.83l8.58 3.91a2 2 0 0 0 1.66 0l8.58-3.9a1 1 0 0 0 0-1.83Z"/><path d="m22 17.65-9.17 4.16a2 2 0 0 1-1.66 0L2 17.65"/><path d="m22 12.65-9.17 4.16a2 2 0 0 1-1.66 0L2 12.65"/>',
        'zap': '<path d="M4 14a1 1 0 0 1-.78-1.63l9.9-10.2a.5.5 0 0 1 .86.46l-1.92 6.02A1 1 0 0 0 13 10h7a1 1 0 0 1 .78 1.63l-9.9 10.2a.5.5 0 0 1-.86-.46l1.92-6.02A1 1 0 0 0 11 14z"/>',
        'calendar': '<rect width="18" height="18" x="3" y="4" rx="2"/><path d="M16 2v4"/><path d="M8 2v4"/><path d="M3 10h18"/>',
        'link': '<path d="M10 13a5 5 0 0 0 7.54.54l3-3a5 5 0 0 0-7.07-7.07l-1.72 1.71"/><path d="M14 11a5 5 0 0 0-7.54-.54l-3 3a5 5 0 0 0 7.07 7.07l1.71-1.71"/>'
    };

    /* Logo: gráfico de barras en pixel art. G = eje, A/B/C/D = barras, P = punto */
    const LOGO_ROWS = [
        '................', '.G...........P..', '.G..........PPP.', '.G...........P..',
        '.G..............', '.G..........DD..', '.G..........DD..', '.G......CC..DD..',
        '.G......CC..DD..', '.G..BB..CC..DD..', '.G..BB..CC..DD..', '.GA.BB..CC..DD..',
        '.GA.BB..CC..DD..', '.GA.BB..CC..DD..', '.GGGGGGGGGGGGGG.', '................'
    ];
    const LOGO_COLORS = { G: '#94a3b8', A: '#0c4a6e', B: '#0284c7', C: '#38bdf8', D: '#7dd3fc', P: '#f472b6' };

    function logoSvg(size) {
        let rects = '';
        LOGO_ROWS.forEach((row, y) => [...row].forEach((c, x) => {
            if (LOGO_COLORS[c]) rects += `<rect x="${x}" y="${y}" width="1" height="1" fill="${LOGO_COLORS[c]}"/>`;
        }));
        return `<svg class="brand-svg" viewBox="0 0 16 16" width="${size || 56}" height="${size || 56}" shape-rendering="crispEdges" role="img" aria-label="Logo del curso: gráfico de barras">${rects}</svg>`;
    }

    function svg(name) {
        const body = ICONS[name];
        return body ? `<svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">${body}</svg>` : '';
    }

    const enClases = /\/clases\//.test(window.location.pathname);
    const raiz = enClases ? '../' : '';
    const ruta = (c) => (enClases ? '' : 'clases/') + c.file;
    const actual = () => CLASES.find((c) => c.key === document.body.dataset.week) || null;

    function renderNav() {
        const mount = document.querySelector('[data-course-nav]');
        if (!mount) return;
        const cur = actual();
        mount.innerHTML = '<hr class="nav-separator"><div class="nav-group-title">Clases del Curso</div><ul class="week-list">' +
            CLASES.map((c) => `<li><a href="${ruta(c)}" class="week-link${c === cur ? ' current' : ''}"${c === cur ? ' aria-current="page"' : ''}><span class="week-num ${c.block}">${c.num}</span><span>${c.short}</span></a></li>`).join('') + '</ul>' +
            `<hr class="nav-separator"><ul><li><a href="${raiz}ejemplos.html">Ejemplos para descargar</a></li></ul>`;
    }

    function renderFooter() {
        const mount = document.querySelector('[data-course-footer]');
        const cur = actual();
        if (!mount || !cur) return;
        const i = CLASES.indexOf(cur);
        const prev = CLASES[i - 1];
        const next = CLASES[i + 1];
        mount.innerHTML = (prev
            ? `<a href="${ruta(prev)}" rel="prev">${svg('arrow-left')}<span><small>Clase ${prev.key}</small>${prev.short}</span></a>`
            : `<a href="${raiz}index.html">${svg('home')}<span><small>Inicio</small>Portal del Curso</span></a>`) + (next
            ? `<a href="${ruta(next)}" rel="next" class="next"><span><small>Clase ${next.key}</small>${next.short}</span>${svg('arrow-right')}</a>`
            : `<a href="${raiz}index.html" class="next"><span><small>Fin del curso</small>Portal del Curso</span>${svg('home')}</a>`);
    }

    function renderRoadmap() {
        const mount = document.querySelector('[data-course-roadmap]');
        if (!mount) return;
        mount.innerHTML = CLASES.map((c) => `
            <article class="module-card ready">
                <div class="module-card-top"><span class="week-tag${c.block === 'base' ? ' base-block' : ''}">CLASE ${c.num}</span><span class="module-ref">${c.ref}</span></div>
                <h3><a class="stretched" href="${ruta(c)}">${c.title}</a></h3>
                <p>${c.desc}</p>
                <div class="module-card-footer"><span class="module-cta">${svg('book')} Abrir clase</span><a class="module-pdf" href="${ruta(c)}?mode=slides" aria-label="Presentar: ${c.title}">${svg('presentation')} Presentar</a></div>
            </article>`).join('');
    }

    window.COURSE = { CLASES, svg, BRAND, logoSvg };

    document.addEventListener('DOMContentLoaded', () => {
        renderNav();
        renderFooter();
        renderRoadmap();
        document.querySelectorAll('[data-icon]').forEach((el) => el.insertAdjacentHTML('afterbegin', svg(el.dataset.icon)));
        document.querySelectorAll('[data-logo]').forEach((el) => { el.innerHTML = logoSvg(Number(el.dataset.logo)); });
        document.querySelectorAll('[data-semestre]').forEach((el) => { el.textContent = SEMESTRE; });
    });
})();
