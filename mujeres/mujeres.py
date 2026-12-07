"""Derechos de las mujeres en México: sitio informativo hecho con Reflex.

Estructura:
- contenido.py  -> textos, cifras, fuentes e IMÁGENES (edita ahí el contenido)
- assets/styles.css -> diseño, paleta morada y escala tipográfica
- assets/efectos.js -> animaciones al hacer scroll y contadores
"""

import reflex as rx

from .contenido import (
    AMBITOS, CATEGORIAS, DERECHOS, FECHA_REVISION, FUENTES, HITOS, IMAGENES,
    LINEAS, PASOS, PREGUNTAS, STATS, TIPOS_VIOLENCIA,
)

SALIDA = "https://www.google.com/search?q=clima+hoy"
NAV = [("derechos", "Tus derechos"), ("cifras", "Cifras"), ("historia", "Línea del tiempo"), ("ayuda", "Pedir ayuda"), ("preguntas", "Preguntas"), ("fuentes", "Fuentes")]


# --------------------------------------------------------------------------- estado
class State(rx.State):
    derecho: str = "violencia"
    violencia: str = "psicologica"
    cat: str = "Todos"
    faq: int = 0
    menu: bool = False

    @rx.event
    def set_derecho(self, v: str):
        self.derecho = v

    @rx.event
    def set_violencia(self, v: str):
        self.violencia = v

    @rx.event
    def set_cat(self, v: str):
        self.cat = v

    @rx.event
    def toggle_faq(self, i: int):
        self.faq = -1 if self.faq == i else i

    @rx.event
    def toggle_menu(self):
        self.menu = not self.menu

    @rx.event
    def close_menu(self):
        self.menu = False


# --------------------------------------------------------------------------- utilidades
def ext(href: str, *children, class_name: str = "") -> rx.Component:
    return rx.el.a(*children, href=href, target="_blank", rel="noopener noreferrer", class_name=class_name)


def fuente(fid: str, prefijo: str = "Fuente:") -> rx.Component:
    nombre, detalle, url = FUENTES[fid]
    return rx.el.p(prefijo, " ", ext(url, nombre), f", {detalle}.", class_name="small src", style={"margin": "16px 0 0"})


def contador(valor: str, dec: int = 0, suf: str = "") -> rx.Component:
    # El número final se muestra aunque JavaScript esté desactivado; efectos.js lo anima.
    texto = f"{float(valor):,.{dec}f}{suf}"
    return rx.el.span(texto, class_name="num", custom_attrs={"data-count": valor, "data-dec": str(dec), "data-suf": suf})


def barra(valor: float, color: str = "f1") -> rx.Component:
    return rx.el.div(rx.el.div(class_name=f"fill {color}", style={"width": f"{valor}%"}), class_name="track")


def encabezado(kicker: str, titulo: str, lead: str = "", oscuro: bool = False) -> rx.Component:
    return rx.el.div(
        rx.el.p(kicker, class_name="kicker"),
        rx.el.h2(titulo, class_name="h2"),
        rx.el.p(lead, class_name="lead") if lead else rx.fragment(),
        class_name="reveal",
    )


def img(slot: str, **kw) -> rx.Component:
    kw.setdefault("loading", "lazy")
    return rx.el.img(src=IMAGENES[slot]["src"], alt=IMAGENES[slot]["alt"], **kw)




def figuras() -> rx.Component:
    def una(i: int, llena: bool) -> str:
        f = "#ebe1f6" if llena else "none"
        o = "1" if llena else ".4"
        return (
            f'<svg viewBox="0 0 60 120" style="animation-delay:{.6 + i * .08:.2f}s" aria-hidden="true">'
            f'<circle cx="30" cy="18" r="13" fill="{f}" stroke="#ebe1f6" stroke-width="2.5" stroke-opacity="{o}"/>'
            f'<path d="M30 36c-12 0-19 7-21 18l-6 34h12l-3 30h36l-3-30h12l-6-34c-2-11-9-18-21-18z" fill="{f}" stroke="#ebe1f6" stroke-width="2.5" stroke-opacity="{o}" stroke-linejoin="round"/></svg>'
        )
    return rx.html("".join(una(i, i < 7) for i in range(10)), class_name="figs")


# --------------------------------------------------------------------------- secciones
def cabecera() -> rx.Component:
    return rx.el.header(
        rx.el.div(
            rx.el.div(
                rx.el.p(
                    "Emergencia: ", rx.el.b(rx.el.a("911", href="tel:911")),
                    rx.el.span(" | ", style={"opacity": ".4", "margin": "0 6px"}),
                    "Línea de las Mujeres: ", rx.el.b(rx.el.a("079, opción 1", href="tel:079"), class_name="num"),
                    style={"margin": "0"},
                ),
                rx.el.a("Salida rápida", href=SALIDA, class_name="exit", title="Sale de inmediato (también con Shift + Esc)"),
                class_name="wrap",
            ),
            class_name="sos",
        ),
        rx.el.div(
            rx.el.div(
                rx.el.a(rx.el.div(rx.el.b("Derechos de las Mujeres"), rx.el.span("Información pública · México")), href="#inicio", class_name="brand"),
                rx.el.nav(rx.el.ul(*[rx.el.li(rx.el.a(t, href=f"#{i}")) for i, t in NAV], class_name="links"), aria_label="Principal"),
                rx.el.button(rx.cond(State.menu, "Cerrar", "Menú"), on_click=State.toggle_menu, class_name="burger", aria_expanded=State.menu),
                class_name="wrap",
            ),
            rx.el.div(class_name="progress"),
            class_name="nav",
        ),
        rx.cond(
            State.menu,
            rx.el.nav(*[rx.el.a(t, href=f"#{i}", on_click=State.close_menu) for i, t in NAV], class_name="mobile"),
        ),
        class_name="top",
    )


def portada() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.el.span("Información verificada en fuentes oficiales", class_name="chip anim-rise"),
                    rx.el.h1("Derechos de las mujeres en México", class_name="display anim-rise", style={"animationDelay": ".1s"}),
                    rx.el.p(
                        "Conoce qué dicen la Constitución, las leyes y los tratados internacionales; qué muestran las cifras oficiales y a dónde acudir si necesitas ayuda.",
                        class_name="lead anim-rise", style={"animationDelay": ".2s"},
                    ),
                    rx.el.div(
                        rx.el.a("Conoce tus derechos", href="#derechos", class_name="btn btn-light"),
                        rx.el.a("Necesito ayuda", href="#ayuda", class_name="btn btn-ghost"),
                        class_name="btns anim-rise", style={"animationDelay": ".3s"},
                    ),
                    class_name="inner",
                ),
                class_name="hero-text",
            ),
            rx.el.div(
                img("portada", loading="eager"),
                rx.el.figure(
                    rx.el.div(
                        rx.el.span(contador("70.1", 1, "%"), class_name="mega", style={"fontSize": "clamp(3rem, 6vw, 4.4rem)"}),
                        rx.el.span("7 de cada 10", style={"fontSize": "1.05rem", "fontWeight": "500", "marginLeft": "12px", "color": "#ebe1f6"}),
                    ),
                    figuras(),
                    rx.el.figcaption(
                        "mujeres de 15 años y más ha vivido al menos una situación de violencia a lo largo de su vida.",
                        rx.el.span("INEGI, ENDIREH 2021, edición más reciente publicada.", class_name="small", style={"display": "block", "marginTop": "6px", "color": "#d4c0ec"}),
                        style={"fontSize": ".98rem", "lineHeight": "1.55", "color": "#ebe1f6"},
                    ),
                    class_name="stat-card",
                    style={"margin": "0"},
                ),
                class_name="hero-photo",
            ),
            class_name="hero-grid",
        ),
        id="inicio",
        class_name="hero",
    )


def datos() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            *[
                rx.el.div(
                    rx.el.div(contador(s["valor"], s["dec"], s["suf"]), class_name="big"),
                    rx.el.p(s["titulo"]),
                    ext(FUENTES[s["fuente"]][2], s["nota"], class_name="small src"),
                    class_name="stat reveal",
                    style={"transitionDelay": f"{i * .1}s"},
                )
                for i, s in enumerate(STATS)
            ],
            class_name="wrap",
        ),
        class_name="stats",
        aria_label="Datos clave",
    )


def panel_derecho(d: dict) -> rx.Component:
    return rx.el.div(
        rx.el.h3(d["titulo"], class_name="h3"),
        rx.el.p(d["resumen"], class_name="resumen"),
        rx.el.div(
            rx.el.div(
                rx.el.p("Qué significa", class_name="label"),
                rx.el.ul(*[rx.el.li(t) for t in d["significa"]], class_name="ticks"),
            ),
            rx.el.div(
                rx.el.p("Fundamento", class_name="label"),
                *[ext(FUENTES[f][2], texto, rx.el.span(f"{FUENTES[f][0]} ↗"), class_name="law") for texto, f in d["fundamento"]],
                rx.el.div(
                    rx.el.p("Qué puedes hacer", class_name="label", style={"marginBottom": "6px"}),
                    *[rx.el.p(a) for a in d["acciones"]],
                    class_name="todo",
                ),
            ),
            class_name="grid2",
            style={"marginTop": "28px"},
        ),
        class_name="panel",
    )


def derechos() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            encabezado("Tus derechos", "Lo que la ley te garantiza", "Seis derechos fundamentales, explicados en lenguaje claro, con su fundamento legal y qué puedes hacer para ejercerlos."),
            rx.el.div(
                rx.el.div(
                    rx.el.div(
                        *[
                            rx.el.button(
                                d["titulo"],
                                on_click=State.set_derecho(d["id"]),
                                class_name=rx.cond(State.derecho == d["id"], "tab on", "tab"),
                                role="tab",
                            )
                            for d in DERECHOS
                        ],
                        class_name="tabs", role="tablist",
                    ),
                    rx.el.div(img("derechos"), class_name="rights-img"),
                ),
                rx.match(State.derecho, *[(d["id"], panel_derecho(d)) for d in DERECHOS], panel_derecho(DERECHOS[0])),
                class_name="rights",
            ),
            class_name="wrap",
        ),
        id="derechos",
        class_name="band",
    )


def cita() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            rx.el.span("“", class_name="quote-mark", aria_hidden="true"),
            rx.el.div(
                rx.el.p("El Estado garantizará el goce y ejercicio del derecho a la igualdad sustantiva de las mujeres.", class_name="quote"),
                rx.el.p("Constitución Política de los Estados Unidos Mexicanos, artículo 4 (reforma publicada en el DOF el 15 de noviembre de 2024).", class_name="small", style={"marginTop": "18px"}),
            ),
            class_name="wrap reveal",
        ),
        class_name="band dark quote-band",
        style={"paddingBlock": "clamp(48px, 6vw, 88px)"},
    )


def definicion(t: dict) -> rx.Component:
    return rx.el.div(
        rx.el.p("Violencia", class_name="small", style={"color": "#d4c0ec", "margin": "0"}),
        rx.el.h3(t["nombre"]),
        rx.el.p(t["def"], style={"fontSize": "1.1rem", "fontWeight": "300", "lineHeight": "1.6", "color": "#ebe1f6"}),
        rx.el.p("Algunas formas en que se manifiesta", style={"fontSize": ".85rem", "fontWeight": "700", "color": "#c58ae8", "margin": "20px 0 0"}),
        rx.el.ul(*[rx.el.li(e) for e in t["ejemplos"]]),
        rx.el.p("Definición basada en la Ley General de Acceso de las Mujeres a una Vida Libre de Violencia, art. 6.", class_name="small", style={"color": "#d4c0ec", "marginTop": "20px"}),
        class_name="def",
    )


def cifras() -> rx.Component:
    filas = [
        rx.el.button(
            rx.el.div(rx.el.span(t["nombre"], style={"fontWeight": "500"}), rx.el.b(f"{t['vida']} %", class_name="num"), class_name="head"),
            barra(t["vida"], "f1"),
            rx.el.div(
                rx.el.div(barra(t["ultimo"], "f2"), style={"flex": "1"}),
                rx.el.span(f"{t['ultimo']} %", class_name="small num", style={"width": "56px", "textAlign": "right", "marginTop": "8px"}),
                style={"display": "flex", "gap": "12px", "alignItems": "center"},
            ),
            on_click=State.set_violencia(t["id"]),
            class_name=rx.cond(State.violencia == t["id"], "vrow on", "vrow"),
        )
        for t in TIPOS_VIOLENCIA
    ]
    return rx.el.section(
        rx.el.div(
            encabezado("Cifras oficiales", "La violencia psicológica y la sexual son las más extendidas", "Selecciona un tipo de violencia para ver qué es, cómo se manifiesta y cuántas mujeres la han vivido."),
            rx.el.div(
                rx.el.div(
                    rx.el.h3("Mujeres de 15 años y más, por tipo de violencia", style={"fontSize": "1.1rem", "margin": "0 0 8px"}),
                    rx.el.div(
                        rx.el.span(rx.el.i(class_name="dot", style={"background": "#6d2fa6"}), "A lo largo de la vida"),
                        rx.el.span(rx.el.i(class_name="dot", style={"background": "#c58ae8"}), "Últimos 12 meses"),
                        class_name="legend",
                    ),
                    rx.el.div(*filas, style={"marginTop": "14px", "display": "grid", "gap": "4px"}),
                    fuente("endireh"),
                    class_name="card reveal",
                ),
                rx.el.div(
                    rx.el.div(
                        rx.match(State.violencia, *[(t["id"], definicion(t)) for t in TIPOS_VIOLENCIA], definicion(TIPOS_VIOLENCIA[0])),
                        class_name="card-dark",
                    ),
                    rx.el.div(
                        rx.el.h3("¿Dónde ocurre más?", style={"fontSize": "1.1rem", "margin": "0"}),
                        *[
                            rx.el.div(
                                rx.el.div(rx.el.span(a["nombre"]), rx.el.b(f"{a['vida']} %", class_name="num", style={"color": "#3d1466"}), style={"display": "flex", "justifyContent": "space-between", "gap": "12px", "marginTop": "16px"}),
                                barra(a["vida"]),
                            )
                            for a in AMBITOS
                        ],
                        rx.el.p("Prevalencia a lo largo de la vida. Fuente: INEGI, ENDIREH 2021.", class_name="small", style={"marginTop": "14px"}),
                        class_name="card reveal",
                    ),
                    style={"display": "grid", "gap": "28px"},
                ),
                class_name="grid2",
                style={"marginTop": "40px"},
            ),
            rx.el.div(
                rx.el.div(
                    rx.el.h3("Participación en la economía, diciembre de 2025", style={"fontSize": "1.1rem", "margin": "0"}),
                    rx.el.p("Porcentaje de la población de 15 años y más que trabaja o busca trabajo.", class_name="small", style={"margin": "4px 0 0"}),
                    *[
                        rx.el.div(
                            rx.el.div(rx.el.span(n), rx.el.b(f"{v} %", class_name="num"), style={"display": "flex", "justifyContent": "space-between", "marginTop": "18px"}),
                            barra(v, c),
                        )
                        for n, v, c in [("Mujeres", 45.6, "f1"), ("Hombres", 74.3, "f3")]
                    ],
                    rx.el.div(
                        rx.el.span("28.7", class_name="mega", style={"fontSize": "clamp(2.8rem, 5vw, 3.8rem)", "color": "#3d1466"}),
                        rx.el.span(" puntos porcentuales de brecha", style={"fontSize": "1.05rem", "fontWeight": "500"}),
                        style={"marginTop": "22px"},
                    ),
                    fuente("enoe"),
                    class_name="card reveal",
                ),
                rx.el.div(
                    rx.el.h3("El trabajo que no se paga", style={"fontSize": "1.1rem", "margin": "0"}),
                    rx.el.p("Valor económico del trabajo doméstico y de cuidados no remunerado, 2024.", class_name="small", style={"margin": "4px 0 0"}),
                    rx.el.div(
                        rx.el.div(rx.el.div(contador("23.9", 1, " %"), class_name="mega", style={"fontSize": "clamp(2.8rem, 5vw, 3.8rem)", "color": "#3d1466"}), rx.el.p("del PIB nacional", class_name="small", style={"margin": "6px 0 0"})),
                        rx.el.div(rx.el.div("$", contador("82339"), class_name="mega", style={"fontSize": "clamp(2.8rem, 5vw, 3.8rem)", "color": "#8a3bb8"}), rx.el.p("aportó en promedio cada mujer a su hogar al año", class_name="small", style={"margin": "6px 0 0"})),
                        class_name="duo",
                    ),
                    rx.el.p("Equivale a casi una cuarta parte de la economía. Incluidos los cuidados emocionales, las mujeres aportan el 71.2 % de este valor.", style={"marginTop": "18px"}),
                    fuente("tnrh"),
                    class_name="card reveal",
                ),
                class_name="grid2",
                style={"marginTop": "28px"},
            ),
            rx.el.div(
                rx.el.div(
                    rx.el.div(rx.el.p("2024", class_name="small", style={"color": "#d4c0ec", "margin": "0"}), rx.el.span("853", class_name="mega num", style={"fontSize": "clamp(2.6rem, 5vw, 3.6rem)", "opacity": ".45"})),
                    rx.el.span("→", style={"fontSize": "2rem", "color": "#c58ae8", "padding": "0 18px"}),
                    rx.el.div(rx.el.p("2025", class_name="small", style={"color": "#d4c0ec", "margin": "0"}), rx.el.span(contador("721"), class_name="mega", style={"fontSize": "clamp(2.6rem, 5vw, 3.6rem)"})),
                    style={"display": "flex", "alignItems": "flex-end"},
                ),
                rx.el.div(
                    rx.el.h3("Víctimas de feminicidio registradas", class_name="h3"),
                    rx.el.p("El registro oficial bajó en 2025, pero cada cifra representa una vida. Los datos provienen de carpetas de investigación de las fiscalías estatales y se actualizan cada mes, por lo que pueden variar ligeramente según la fecha de consulta.", style={"color": "#ebe1f6", "margin": "8px 0 0"}),
                    rx.el.p("Fuente: ", ext(FUENTES["sesnsp"][2], "SESNSP, incidencia delictiva del fuero común"), ".", class_name="small src", style={"marginTop": "10px"}),
                ),
                class_name="card-dark femi reveal",
                style={"marginTop": "28px", "background": "#220a3d"},
            ),
            class_name="wrap",
        ),
        id="cifras",
        class_name="band alt",
    )


def historia() -> rx.Component:
    items = []
    for h in HITOS:
        src = FUENTES.get(h["fuente"]) if h["fuente"] else None
        items.append(
            rx.cond(
                (State.cat == "Todos") | (State.cat == h["cat"]),
                rx.el.li(
                    rx.el.span(h["anio"], class_name="yr"),
                    rx.el.span(class_name=f"pt c-{h['cat']}", aria_hidden="true"),
                    rx.el.p(f"{h['fecha']} · {h['cat']}", class_name="small", style={"margin": "0"}),
                    rx.el.h3(h["titulo"]),
                    rx.el.p(h["texto"]),
                    ext(src[2], f"{src[0]} ↗", class_name="small src") if src else rx.fragment(),
                ),
            )
        )
    return rx.el.section(
        rx.el.div(
            img("historia"),
            rx.el.div(
                rx.el.p("Línea del tiempo", class_name="kicker", style={"color": "#c58ae8"}),
                rx.el.h2("Siete décadas de conquistas", class_name="display", style={"marginTop": "6px"}),
                rx.el.p("Del voto en 1953 a la igualdad sustantiva en la Constitución: los cambios legales, judiciales e institucionales que marcaron el camino.", class_name="lead", style={"color": "#ebe1f6"}),
                class_name="wrap reveal",
            ),
            class_name="photo-band",
        ),
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    *[rx.el.button(c, on_click=State.set_cat(c), class_name=rx.cond(State.cat == c, "filter on", "filter")) for c in CATEGORIAS],
                    class_name="filters", role="group", aria_label="Filtrar por categoría",
                ),
                rx.el.ol(*items, class_name="tl"),
                class_name="wrap",
            ),
            class_name="band",
            style={"paddingTop": "24px"},
        ),
        id="historia",
    )


def ayuda() -> rx.Component:
    lineas = [
        rx.el.div(
            rx.el.a(l["numero"], rx.el.small(l["extra"]) if l["extra"] else rx.fragment(), href=f"tel:{l['numero']}", class_name="n"),
            rx.el.div(rx.el.span(l["nombre"], class_name="t"), rx.el.p(l["texto"])),
            rx.el.button(
                "Copiar",
                on_click=[rx.set_clipboard(l["numero"]), rx.toast(f"Número {l['numero']} copiado")],
                class_name="copy", aria_label=f"Copiar número {l['numero']}",
            ),
            class_name="line hot reveal" if l["destacado"] else "line reveal",
        )
        for l in LINEAS
    ]
    return rx.el.section(
        rx.el.div(
            encabezado("Pedir ayuda", "No estás sola", "Estos servicios son gratuitos y funcionan en todo el país."),
            rx.el.div(
                rx.el.div(img("ayuda"), class_name="help-img reveal"),
                rx.el.div(*lineas, class_name="lines"),
                class_name="help-grid",
            ),
            rx.el.div(
                rx.el.h3("Si vives violencia, estos pasos pueden ayudarte", class_name="h3"),
                rx.el.ol(*[rx.el.li(rx.el.h4(t), rx.el.p(d)) for t, d in PASOS], class_name="steps"),
                rx.el.p("Información de la Línea de las Mujeres: ", ext(FUENTES["semujeres"][2], "Secretaría de las Mujeres"), ".", class_name="small src", style={"marginTop": "20px"}),
                class_name="card reveal",
                style={"marginTop": "28px"},
            ),
            class_name="wrap",
        ),
        id="ayuda",
        class_name="band alt",
    )


def preguntas() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            encabezado("Preguntas frecuentes", "Conceptos que conviene conocer", "Respuestas breves a las dudas más comunes sobre los derechos de las mujeres y cómo ejercerlos."),
            rx.el.div(
                *[
                    rx.el.div(
                        rx.el.h3(
                            rx.el.button(p, rx.el.span(rx.cond(State.faq == i, "−", "+"), class_name="pm"), on_click=State.toggle_faq(i), class_name="faq-q", aria_expanded=State.faq == i),
                            style={"margin": "0"},
                        ),
                        rx.cond(State.faq == i, rx.el.p(r, class_name="faq-a")),
                        class_name=rx.cond(State.faq == i, "faq-item on", "faq-item"),
                    )
                    for i, (p, r) in enumerate(PREGUNTAS)
                ],
                class_name="faq",
            ),
            class_name="wrap grid2",
            style={"gap": "48px"},
        ),
        id="preguntas",
        class_name="band",
    )


def fuentes() -> rx.Component:
    return rx.el.section(
        rx.el.div(
            encabezado("Fuentes", "De dónde viene esta información", f"Todas las cifras y referencias legales provienen de instituciones públicas y organismos internacionales. Última revisión: {FECHA_REVISION}."),
            rx.el.ol(*[rx.el.li(ext(url, rx.el.div(rx.el.b(n), rx.el.span(d)))) for n, d, url in FUENTES.values()], class_name="sources"),
            class_name="wrap",
        ),
        id="fuentes",
        class_name="band alt",
    )


def pie() -> rx.Component:
    return rx.el.footer(
        rx.el.div(
            rx.el.div(
                rx.el.b("Derechos de las Mujeres · México", style={"fontSize": "1.3rem", "fontWeight": "900", "letterSpacing": "-.01em"}),
                rx.el.p("Sitio informativo con fines de difusión. No es un portal oficial del Gobierno de México ni sustituye la asesoría jurídica profesional.", style={"maxWidth": "440px", "marginTop": "16px"}),
            ),
            rx.el.div(
                rx.el.b("En caso de emergencia"),
                rx.el.p("911 · Línea de las Mujeres 079, opción 1 · Denuncia anónima 089"),
                rx.el.p(f"Última revisión del contenido: {FECHA_REVISION}."),
            ),
            class_name="wrap",
        ),
    )


def index() -> rx.Component:
    return rx.el.div(
        cabecera(),
        rx.el.main(portada(), datos(), derechos(), cita(), cifras(), historia(), ayuda(), preguntas(), fuentes()),
        pie(),
    )


app = rx.App(
    stylesheets=["/styles.css"],
    head_components=[rx.script(src="/efectos.js")],
)
app.add_page(
    index,
    title="Derechos de las mujeres en México",
    description="Información pública verificada sobre los derechos de las mujeres en México: leyes, cifras oficiales, línea del tiempo y dónde pedir ayuda.",
)
