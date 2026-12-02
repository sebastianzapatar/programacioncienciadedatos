/**
 * Controlador Híbrido: Modo Guía (Sidebar + Scroll) <-> Modo Presentación (Slides)
 * Programación para la Ciencia de Datos
 */
(function () {
    'use strict';

    document.addEventListener('DOMContentLoaded', () => {
        initSyntaxHighlighting();
        initCopyButtons();
        initChartBars();
        initScrollSpy();
        initMobileMenu();
        initPresentationMode();
    });

    // initMobileMenu la reemplaza; el modo presentación la usa al empezar
    let closeMobileMenu = () => {};

    const icon = (name) => (window.COURSE ? window.COURSE.svg(name) : '');

    /* Menú lateral colapsable en pantallas pequeñas (< 960px) */
    function initMobileMenu() {
        const sidebar = document.querySelector('.sidebar');
        if (!sidebar) return;
        if (!sidebar.id) sidebar.id = 'sidebar';

        const bar = document.createElement('div');
        bar.className = 'mobile-bar';
        const C = window.COURSE;
        const brandName = C ? C.BRAND : 'PPCD';
        // El icono está junto al logo de la barra lateral; así la ruta sirve en index y en clases/
        const logoSrc = sidebar.querySelector('.brand-img')?.getAttribute('src');
        const brandIcon = logoSrc ? `<img class="brand-icon" src="${logoSrc.replace('logo-ppcd.svg', 'logo-ppcd-icono.svg')}" width="30" height="30" alt="">` : '';
        bar.innerHTML = `
            <a class="mobile-brand" href="${sidebar.querySelector('.logo a')?.getAttribute('href') || '#'}">${brandIcon}<span class="brand-name" style="font-size:1rem">${brandName}</span></a>
            <button type="button" class="mobile-menu-btn" aria-controls="${sidebar.id}" aria-expanded="false" aria-label="Abrir menú de navegación">${icon('menu')}<span>Menú</span></button>`;
        // El enlace "Saltar al contenido" debe seguir siendo el primero al usar Tab
        const skipLink = document.querySelector('.skip-link');
        if (skipLink) skipLink.after(bar);
        else document.body.prepend(bar);

        const btn = bar.querySelector('.mobile-menu-btn');
        // Con el menú abierto, lo que queda detrás no recibe foco ni clics
        const behindMenu = [skipLink, document.querySelector('main')].filter(Boolean);
        const setOpen = (open) => {
            document.body.classList.toggle('menu-open', open);
            behindMenu.forEach((el) => { el.inert = open; });
            btn.setAttribute('aria-expanded', String(open));
            btn.setAttribute('aria-label', open ? 'Cerrar menú de navegación' : 'Abrir menú de navegación');
            btn.innerHTML = `${icon(open ? 'x' : 'menu')}<span>${open ? 'Cerrar' : 'Menú'}</span>`;
        };
        btn.addEventListener('click', () => setOpen(!document.body.classList.contains('menu-open')));
        sidebar.querySelectorAll('a').forEach((a) => a.addEventListener('click', () => setOpen(false)));
        document.addEventListener('keydown', (e) => {
            if (e.key === 'Escape' && document.body.classList.contains('menu-open')) {
                setOpen(false);
                btn.focus();
            }
        });

        closeMobileMenu = () => {
            if (document.body.classList.contains('menu-open')) setOpen(false);
        };
        // Si la ventana crece, el menú deja de existir y el contenido debe volver a funcionar
        window.matchMedia('(max-width: 960px)').addEventListener('change', closeMobileMenu);
    }

    function initSyntaxHighlighting() {
        if (window.hljs && typeof window.hljs.highlightAll === 'function') {
            window.hljs.highlightAll();
        }
    }

    function initCopyButtons() {
        document.querySelectorAll('.code-block').forEach((block) => {
            const codeEl = block.querySelector('pre code');
            if (!codeEl) return;

            let header = block.querySelector('.code-header');
            if (!header) {
                header = document.createElement('div');
                header.className = 'code-header';
                const langClass = Array.from(codeEl.classList).find((c) => c.startsWith('language-'));
                const label = document.createElement('span');
                label.textContent = langClass ? langClass.replace('language-', '').toUpperCase() : 'CODE';
                header.appendChild(label);
                block.insertBefore(header, block.firstChild);
            }

            if (header.querySelector('.copy-btn')) return;

            const btn = document.createElement('button');
            btn.type = 'button';
            btn.className = 'copy-btn';
            btn.textContent = 'Copiar';
            btn.addEventListener('click', async () => {
                try {
                    await navigator.clipboard.writeText(codeEl.innerText);
                    btn.textContent = '¡Copiado!';
                    setTimeout(() => {
                        btn.textContent = 'Copiar';
                    }, 1600);
                } catch {
                    btn.textContent = 'Error';
                    setTimeout(() => {
                        btn.textContent = 'Copiar';
                    }, 1600);
                }
            });
            header.appendChild(btn);
        });
    }

    /* Versión angosta de las gráficas de barras. Los datos salen de los <title>
       del SVG ("1. Python: 20,86 %"), así que solo hay que actualizar el SVG. */
    function initChartBars() {
        document.querySelectorAll('.figura > svg').forEach((chart) => {
            const rows = Array.from(chart.querySelectorAll(':scope > g')).map((g) => {
                const title = g.querySelector('title')?.textContent || '';
                const cut = title.lastIndexOf(': ');
                const value = title.slice(cut + 2);
                return {
                    label: title.slice(0, cut),
                    value,
                    amount: cut > 0 ? parseFloat(value.replace(',', '.')) : NaN,
                    featured: g.querySelector('text')?.getAttribute('font-weight') === '700',
                };
            });
            const max = Math.max(...rows.map((row) => row.amount));
            if (!rows.length || !(max > 0)) return; // Los diagramas no tienen estos datos

            const make = (tag, className, text = '') => {
                const el = document.createElement(tag);
                el.className = className;
                el.textContent = text;
                return el;
            };
            const box = make('div', 'barras');
            chart.querySelectorAll(':scope > text').forEach((text, i) => {
                box.append(make('p', i ? 'barras-nota' : 'barras-titulo', text.textContent));
            });
            const list = make('ul', '');
            list.setAttribute('role', 'list');
            rows.forEach((row) => {
                const item = make('li', row.featured ? 'destacada' : '');
                const value = make('span', 'barras-valor', row.value);
                value.style.setProperty('--parte', row.amount / max);
                item.append(make('span', 'barras-etiqueta', row.label), ' ', value);
                list.append(item);
            });
            box.append(list);
            chart.classList.add('con-barras');
            chart.after(box);
        });
    }

    function initScrollSpy() {
        const navLinks = Array.from(document.querySelectorAll('.sidebar nav a[href^="#"]'));
        if (!navLinks.length) return;

        const targets = navLinks
            .map((a) => document.querySelector(a.getAttribute('href')))
            .filter(Boolean);

        const updateActive = () => {
            if (document.body.classList.contains('slides-mode')) return;
            const scrollPos = window.scrollY + 140;
            let currentId = targets[0]?.id || '';
            for (const sec of targets) {
                if (sec.offsetTop <= scrollPos) {
                    currentId = sec.id;
                }
            }
            navLinks.forEach((link) => {
                const active = link.getAttribute('href') === `#${currentId}`;
                link.classList.toggle('active', active);
            });
        };

        window.addEventListener('scroll', updateActive, { passive: true });
        updateActive();
    }

    function initPresentationMode() {
        const slides = Array.from(document.querySelectorAll('.slide'));
        const toggleBtn = document.getElementById('toggle-slides-btn');
        if (!slides.length || !toggleBtn) return;

        let currentIndex = 0;

        // Build Presentation HUD dynamically
        const hud = document.createElement('div');
        hud.className = 'slide-hud';
        hud.setAttribute('aria-label', 'Controles de presentación');
        hud.innerHTML = `
            <div class="slide-progress-track"><div class="slide-progress-bar" id="hud-progress"></div></div>
            <div class="hud-left">
                <button type="button" class="hud-btn exit" id="hud-exit">${icon('x')}<span>Salir <kbd>Esc</kbd></span></button>
                <select class="hud-select" id="hud-jump" aria-label="Ir a diapositiva"></select>
            </div>
            <div class="hud-center">
                <button type="button" class="hud-btn" id="hud-prev" aria-label="Diapositiva anterior">${icon('arrow-left')}<span>Anterior</span></button>
                <span class="hud-counter" id="hud-counter" aria-live="polite">1 / ${slides.length}</span>
                <button type="button" class="hud-btn" id="hud-next" aria-label="Diapositiva siguiente"><span>Siguiente</span>${icon('arrow-right')}</button>
            </div>
            <div class="hud-right">
                <button type="button" class="hud-btn" id="hud-fullscreen" aria-label="Pantalla completa">${icon('maximize')}<span>Pantalla completa</span></button>
            </div>
        `;
        document.body.appendChild(hud);

        const progressEl = document.getElementById('hud-progress');
        const counterEl = document.getElementById('hud-counter');
        const prevBtn = document.getElementById('hud-prev');
        const nextBtn = document.getElementById('hud-next');
        const exitBtn = document.getElementById('hud-exit');
        const jumpSelect = document.getElementById('hud-jump');
        const fsBtn = document.getElementById('hud-fullscreen');

        slides.forEach((slide, idx) => {
            const titleEl = slide.querySelector('h1, h2');
            const title = titleEl ? titleEl.textContent.trim().replace(/^\d+\.\s*/, '') : `Diapositiva ${idx + 1}`;
            const opt = document.createElement('option');
            opt.value = String(idx);
            opt.textContent = `${idx + 1}. ${title}`;
            jumpSelect.appendChild(opt);
        });

        function renderSlide(index) {
            currentIndex = Math.max(0, Math.min(slides.length - 1, index));
            slides.forEach((s, i) => {
                s.classList.toggle('is-active', i === currentIndex);
                if (i === currentIndex) s.scrollTop = 0;
            });
            counterEl.textContent = `${currentIndex + 1} / ${slides.length}`;
            progressEl.style.width = `${((currentIndex + 1) / slides.length) * 100}%`;
            prevBtn.disabled = currentIndex === 0;
            nextBtn.disabled = currentIndex === slides.length - 1;
            jumpSelect.value = String(currentIndex);
            if (document.body.classList.contains('slides-mode')) {
                history.replaceState(null, '', `#slide-${currentIndex + 1}`);
            }
        }

        // Quita ?mode=slides para que al recargar no se abra otra vez la presentación
        function setGuideUrl(hash) {
            const url = new URL(window.location.href);
            url.searchParams.delete('mode');
            url.hash = hash;
            try {
                history.replaceState(null, '', url.href);
            } catch {
                // Al abrir el archivo sin servidor (file://), el navegador puede impedir este cambio
                history.replaceState(null, '', hash || '#');
            }
        }

        function enterSlides(startIndex = 0) {
            closeMobileMenu();
            document.body.classList.add('slides-mode');
            toggleBtn.setAttribute('aria-pressed', 'true');
            renderSlide(startIndex);
            nextBtn.focus({ preventScroll: true });
        }

        function exitSlides() {
            document.body.classList.remove('slides-mode');
            toggleBtn.setAttribute('aria-pressed', 'false');
            slides.forEach((s) => s.classList.remove('is-active'));
            if (document.fullscreenElement) {
                document.exitFullscreen().catch(() => {});
            }
            const target = slides[currentIndex];
            if (target && target.id) {
                setGuideUrl(`#${target.id}`);
                target.scrollIntoView({ behavior: 'auto', block: 'start' });
            } else {
                setGuideUrl('');
            }
        }

        toggleBtn.addEventListener('click', () => {
            if (document.body.classList.contains('slides-mode')) {
                exitSlides();
            } else {
                enterSlides(0);
            }
        });

        document.querySelectorAll('[data-start-slides]').forEach((b) => b.addEventListener('click', () => enterSlides(0)));
        exitBtn.addEventListener('click', exitSlides);
        prevBtn.addEventListener('click', () => renderSlide(currentIndex - 1));
        nextBtn.addEventListener('click', () => renderSlide(currentIndex + 1));
        jumpSelect.addEventListener('change', (e) => renderSlide(Number(e.target.value)));

        fsBtn.addEventListener('click', () => {
            if (!document.fullscreenElement) {
                document.documentElement.requestFullscreen().catch(() => {});
            } else {
                document.exitFullscreen().catch(() => {});
            }
        });

        document.addEventListener('keydown', (e) => {
            const tag = (e.target && e.target.tagName) ? e.target.tagName.toLowerCase() : '';
            if (tag === 'input' || tag === 'textarea' || tag === 'select') return;

            const inSlides = document.body.classList.contains('slides-mode');

            if ((e.key === 'p' || e.key === 'P') && !e.metaKey && !e.ctrlKey && !e.altKey) {
                e.preventDefault();
                if (inSlides) exitSlides();
                else enterSlides(currentIndex);
                return;
            }

            if (!inSlides) return;

            // Si un botón tiene el foco, Espacio activa ese botón
            if (e.key === ' ' && e.target.closest?.('button')) return;

            if (e.key === 'ArrowRight' || e.key === 'PageDown' || e.key === ' ') {
                e.preventDefault();
                renderSlide(currentIndex + 1);
            } else if (e.key === 'ArrowLeft' || e.key === 'PageUp') {
                e.preventDefault();
                renderSlide(currentIndex - 1);
            } else if (e.key === 'ArrowDown' || e.key === 'ArrowUp') {
                // Si la diapositiva no cabe en la pantalla, la desplaza sin cambiar a otra
                e.preventDefault();
                const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
                slides[currentIndex].scrollBy({
                    top: e.key === 'ArrowDown' ? 160 : -160,
                    behavior: reduce ? 'auto' : 'smooth',
                });
            } else if (e.key === 'Home') {
                e.preventDefault();
                renderSlide(0);
            } else if (e.key === 'End') {
                e.preventDefault();
                renderSlide(slides.length - 1);
            } else if (e.key === 'Escape') {
                e.preventDefault();
                exitSlides();
            }
        });

        // Tras un clic con el mouse (detail > 0), el botón suelta el foco para que Espacio siga avanzando
        document.addEventListener('click', (e) => {
            if (e.detail > 0 && document.body.classList.contains('slides-mode')) {
                e.target.closest?.('button')?.blur();
            }
        });

        // En modo diapositivas, un enlace interno (#id) salta a la diapositiva que contiene ese id
        document.addEventListener('click', (e) => {
            if (!document.body.classList.contains('slides-mode')) return;
            const a = e.target.closest('a[href^="#"]');
            if (!a) return;
            const target = document.getElementById(a.getAttribute('href').slice(1));
            const slide = target && target.closest('.slide');
            if (!slide) return;
            e.preventDefault();
            renderSlide(slides.indexOf(slide));
        });

        // Support direct links like ?mode=slides or #slide-3
        const params = new URLSearchParams(window.location.search);
        const hashMatch = window.location.hash.match(/^#slide-(\d+)$/);
        if (params.get('mode') === 'slides' || hashMatch) {
            const initial = hashMatch ? Number(hashMatch[1]) - 1 : 0;
            enterSlides(initial);
        }
    }
})();
