# -*- coding: utf-8 -*-
"""Genera el portal de Loyalty (PORTAL_LOYALTY.html) y el README.md de la raiz a partir de catalogo.py.

Uso (desde cualquier carpeta):
    python orquestador/generar_portal.py

Volver a correrlo cada vez que se cambie catalogo.py, el calendario o los pendientes de abajo.
"""
import datetime
import html
import sys
from pathlib import Path
from urllib.parse import quote

sys.path.insert(0, str(Path(__file__).resolve().parent))
import catalogo  # noqa: E402

RAIZ = catalogo.RAIZ
HOY = datetime.date.today().strftime("%d/%m/%Y")

LINEA_TXT = {"Insuma": "Insuma Puntos", "Dia a Dia": "Día a Día", "Insuma y Dia a Dia": "Insuma y Día a Día"}
ETAPA_TXT = {"Seguimiento": "Seguimiento diario", "Creacion de retos": "Creación de retos", "Medicion": "Medición",
             "Grupos accion y control": "Grupos acción y control", "Analisis": "Análisis"}

# ------------------------------------------------------------------ contenido que no esta en el catalogo
CALENDARIO = [  # (cuando, que, clave del orquestador o "")
    ("Cada día", "Seguimiento diario de retos y envío de los Excel", "seguimiento_diario"),
    ("Antes del día 6 de cada mes", "Inputs del mes nuevo, plantilla de Categorías (armar_plantilla_insuma.py), copia de surtido_ideal_cia, periodo de segmentación, Looker", ""),
    ("En el mes anterior al reto", "Reto Ticket e Impulso Día a Día (corrido en diciembre → reto de enero)", "reto_ticket_impulso"),
    ("Antes de que empiece el reto", "Retos Insuma (MES_RETO en config_retos.py)", "retos_insuma"),
    ("Desde el día 1 del mes del reto", "Reto Marcas y Reto Surtido Día a Día (necesitan el mes anterior cerrado)", "reto_marcas, reto_surtido"),
    ("Viernes después del cierre de mes", "Medición de la exclusión Insuma", "medicion_exclusion_insuma"),
]

PENDIENTES = [  # (tarea, donde, estado)
    ("Correr el seguimiento diario desde esta carpeta (Loyalty); la de Documentos\\…\\loyalty ya no se usa", "seguimiento diario retos", "Desde el 21/12"),
    ("Crear inputs\\diadia\\2027-01 e inputs\\insuma\\2027-01 con los Excel de Comercial (antes del 6/1)", "seguimiento diario retos", "Pendiente"),
    ("armar_plantilla_insuma.py: MES=\"2027-01\", BASE_MES=\"2026-12\", MES_TEXTO=\"enero\"", "seguimiento diario retos", "Pendiente"),
    ("Copia de surtido_ideal_cia de diciembre en TABLAS_SURTIDO_CIA_CONGELADAS", "seguimiento diario retos", "Pendiente"),
    ("Actualizar PERIODO_SEGMENTACION (Ticket Insuma) y el periodo de la celda 5 de Categorías (hoy 2026-09-01)", "seguimiento diario retos", "Pendiente"),
    ("Reto Ticket e Impulso: reemplazar entrada/clientes_reto.xlsx (hoy es la lista de noviembre) y correrlo antes del 31/12 (primera corrida real)", "Creacion Retos", "Pendiente"),
    ("Reto Marcas (solo Aceites): versión final con diciembre cerrado", "Creacion Retos", "Desde el 1/1"),
    ("Reto Surtido: correr con MES_RETO=\"2027-01\"", "Creacion Retos", "Desde el 1/1"),
    ("Retos Insuma: MES_RETO=\"2027-01\"", "Creacion Retos", "Ya configurado"),
    ("Medición Insuma: MES_CIERRE=\"2026-12\", MES_CIERRE_ANTERIOR=\"2026-11\"", "medicion insuma", "En enero"),
    ("Publicar el repositorio en GitHub (VS Code → Control de código fuente → Publish Branch)", "raíz", "Pendiente"),
]

e = html.escape


def ruta_url(rel):
    return quote(rel.replace("\\", "/"))


# ------------------------------------------------------------------ HTML
CSS = """
:root{--tx:#1f2328;--mu:#59636e;--bd:#d8dee4;--bg:#f6f8fa;--ac:#0b5cad;--ok:#1a7f37;--okb:#dafbe1;--inb:#ddf4ff;--wa:#9a6700;--wab:#fff8c5;--grb:#eaeef2;
--ins:#6f42c1;--insb:#f3edff;--dd:#bc4c00;--ddb:#fff1e5;--amb:#0b5cad;--ambb:#ddf4ff}
*{box-sizing:border-box}
body{margin:0;font:15px/1.55 "Segoe UI",system-ui,-apple-system,Arial,sans-serif;color:var(--tx);background:#fff}
header{background:var(--bg);border-bottom:1px solid var(--bd)}
.wrap{max-width:1180px;margin:0 auto;padding:0 24px}
header .wrap{padding-top:26px;padding-bottom:18px}
h1{font-size:28px;margin:0 0 4px}
.sub{color:var(--mu);margin:0}
nav{position:sticky;top:0;z-index:5;background:#fff;border-bottom:1px solid var(--bd)}
nav .wrap{display:flex;flex-wrap:wrap;gap:8px;align-items:center;padding-top:10px;padding-bottom:10px}
nav a{font-size:14px;text-decoration:none;color:var(--tx);padding:4px 10px;border-radius:999px;border:1px solid var(--bd)}
nav a:hover{background:var(--bg)}
nav input{margin-left:auto;font:inherit;font-size:14px;padding:5px 10px;border:1px solid var(--bd);border-radius:8px;min-width:240px}
main{padding-bottom:60px}
a{color:var(--ac)}
h2{font-size:22px;margin:38px 0 6px;padding-bottom:6px;border-bottom:1px solid var(--bd)}
h3.etapa{font-size:16px;color:var(--mu);text-transform:uppercase;letter-spacing:.04em;margin:22px 0 8px}
.card{border:1px solid var(--bd);border-left:5px solid var(--bd);border-radius:10px;padding:14px 18px;margin:12px 0;background:#fff}
.card.l-Insuma{border-left-color:var(--ins)} .card.l-Dia{border-left-color:var(--dd)} .card.l-Ambas{border-left-color:var(--amb)}
.card h4{font-size:18px;margin:0 0 4px}
.badge{display:inline-block;font-size:12px;font-weight:600;border-radius:999px;padding:2px 10px;margin:0 6px 0 0;white-space:nowrap}
.b-ins{background:var(--insb);color:var(--ins)} .b-dd{background:var(--ddb);color:var(--dd)} .b-amb{background:var(--ambb);color:var(--amb)}
.b-frec{background:var(--grb);color:var(--mu)} .b-orq{background:var(--okb);color:var(--ok)} .b-man{background:var(--wab);color:var(--wa)}
.meta{margin:6px 0 10px}
.cuando{color:var(--mu);font-size:14px;margin:4px 0 8px}
ol.nbs{margin:6px 0 10px;padding-left:22px}
ol.nbs li{margin:6px 0}
ol.nbs a{font-weight:600}
.ruta{font-family:Consolas,monospace;font-size:12px;color:var(--mu);word-break:break-all}
.desc{font-size:14px}
table{border-collapse:collapse;width:100%;margin:8px 0;font-size:14px}
th,td{border:1px solid var(--bd);padding:6px 10px;text-align:left;vertical-align:top}
th{background:var(--bg);font-weight:600}
code{font-family:Consolas,monospace;font-size:13px;background:var(--bg);border:1px solid var(--bd);border-radius:5px;padding:0 4px}
pre{background:var(--bg);border:1px solid var(--bd);border-radius:8px;padding:12px 14px;overflow:auto;font-size:13px}
.aviso{background:var(--wab);border:1px solid #eac54f;border-radius:8px;padding:8px 12px;margin:8px 0;font-size:14px}
.info{background:var(--inb);border:1px solid #80ccff;border-radius:10px;padding:12px 16px;margin:12px 0}
.leeme{font-size:13px}
details>summary{cursor:pointer;color:var(--ac);font-size:14px;margin:6px 0}
.oculto{display:none}
footer{margin-top:40px;color:var(--mu);font-size:12px;border-top:1px solid var(--bd);padding-top:10px}
"""

JS = r"""
// Enlaces a notebooks: en el equipo (file://) abren el notebook en VS Code; en GitHub, el archivo.
(function () {
  var base = location.protocol === 'file:' ? location.pathname.replace(/[^\/]*$/, '') : null;
  document.querySelectorAll('a[data-rel]').forEach(function (a) {
    var rel = a.getAttribute('data-rel');
    a.href = base ? 'vscode://file' + base + encodeURI(rel).replace(/#/g, '%23') : encodeURI(rel);
  });
  var q = document.getElementById('buscar');
  q.addEventListener('input', function () {
    var t = q.value.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '');
    document.querySelectorAll('.card').forEach(function (c) {
      var txt = c.textContent.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '');
      c.classList.toggle('oculto', t && txt.indexOf(t) < 0);
    });
  });
})();
"""


def badge_linea(linea):
    c = {"Insuma": "b-ins", "Dia a Dia": "b-dd"}.get(linea, "b-amb")
    return f'<span class="badge {c}">{e(LINEA_TXT[linea])}</span>'


def tarjeta(a):
    clase = {"Insuma": "l-Insuma", "Dia a Dia": "l-Dia"}.get(a["linea"], "l-Ambas")
    orq = (f'<span class="badge b-orq">Orquestador: {e(a["clave"])}</span>' if a["ejecutar"]
           else '<span class="badge b-man">Se corre a mano</span>')
    nbs = "".join(
        f'<li><a data-rel="{e(r)}" title="Abrir en VS Code">{e(t)}</a> <span class="desc">— {e(d)}</span><div class="ruta">{e(r)}</div></li>'
        for r, t, d in a["notebooks"])
    filas = "".join(
        f"<tr><td><code>{e(var)}</code></td><td class='ruta'>{e(arch)}</td><td>{e(nota)}</td></tr>" if var else
        f"<tr><td>—</td><td class='ruta'>{e(arch)}</td><td>{e(nota)}</td></tr>"
        for arch, var, nota in a["parametros"])
    params = (f"<details open><summary>Qué cambiar antes de correr</summary><table><tr><th>Parámetro</th><th>Archivo</th>"
              f"<th>Qué poner / cuándo</th></tr>{filas}</table></details>") if filas else ""
    avisos = "".join(f'<div class="aviso">⚠ {e(av)}</div>' for av in a["avisos"])
    if a["ejecutar"]:
        como = (f"<details><summary>Cómo ejecutarlo</summary><ol><li>Cambiar los parámetros de arriba en su archivo.</li>"
                f"<li>Abrir <a data-rel='orquestador/EJECUTAR_LOYALTY.ipynb'>orquestador/EJECUTAR_LOYALTY.ipynb</a>, poner "
                f"<code>CORRER = [\"{e(a['clave'])}\"]</code> y <i>Run All</i>.</li>"
                f"<li>O abrir cada notebook en el orden de arriba y <i>Run All</i> en cada uno.</li></ol></details>")
    else:
        como = "<details><summary>Cómo ejecutarlo</summary><p>Abrir cada notebook en el orden de arriba y correrlo completo, revisando sus fechas fijas.</p></details>"
    leeme = f'<div class="leeme">Detalle de la carpeta: <a href="{ruta_url(a["carpeta"].split("/")[0])}/LEEME.html">{e(a["carpeta"].split("/")[0])}/LEEME.html</a></div>'
    return (f'<div class="card {clase}" id="{e(a["clave"])}"><h4>{e(a["nombre"])}</h4>'
            f'<div class="meta">{badge_linea(a["linea"])}<span class="badge b-frec">{e(a["frecuencia"])}</span>{orq}</div>'
            f'<div>{e(a["que_hace"])}</div><div class="cuando"><b>Cuándo:</b> {e(a["cuando"])}</div>'
            f'<ol class="nbs">{nbs}</ol>{params}{avisos}{como}{leeme}</div>')


def seccion(titulo, ancla, lineas):
    acts = [a for a in catalogo.ACTIVIDADES if a["linea"] in lineas]
    cuerpo = ""
    for etapa in catalogo.ETAPAS:
        grupo = [a for a in acts if a["etapa"] == etapa]
        if grupo:
            cuerpo += f'<h3 class="etapa">{e(ETAPA_TXT[etapa])}</h3>' + "".join(tarjeta(a) for a in grupo)
    return f'<h2 id="{ancla}">{e(titulo)}</h2>{cuerpo}'


def portal():
    claves = "".join(
        f"<tr><td><code>{e(a['clave'])}</code></td><td>{e(a['nombre'])}</td><td>{badge_linea(a['linea'])}</td>"
        f"<td>{e(a['frecuencia'])}</td><td>{len(a['ejecutar'])}</td></tr>"
        for a in catalogo.ACTIVIDADES if a["ejecutar"])
    atajos = " · ".join(f"<code>{e(k)}</code> = {', '.join(v)}" for k, v in catalogo.ALIAS.items())
    cal = "".join(f"<tr><td><b>{e(c)}</b></td><td>{e(q)}</td><td>{f'<code>{e(k)}</code>' if k else '—'}</td></tr>" for c, q, k in CALENDARIO)
    pend = "".join(f"<tr><td>{e(t)}</td><td>{e(d)}</td><td>{e(s)}</td></tr>" for t, d, s in PENDIENTES)
    hist = "".join(f'<div class="card"><h4><a href="{ruta_url(c)}/LEEME.html">{e(n)}</a></h4><div>{e(t)}</div></div>'
                   for c, n, t in catalogo.HISTORICO)
    cuerpo = f"""
<div class="info"><b>Cómo se usa esta página.</b> Cada tarjeta es una actividad de Loyalty: qué hace, cuándo se corre, sus notebooks en orden
(clic = se abre en VS Code), qué parámetros cambiar y cómo ejecutarla. Las que dicen <span class="badge b-orq">Orquestador</span> se pueden correr
juntas desde <a data-rel="orquestador/EJECUTAR_LOYALTY.ipynb">orquestador/EJECUTAR_LOYALTY.ipynb</a>. Cada carpeta tiene además su
<code>LEEME.html</code> con el detalle de entradas y salidas.</div>

<h2 id="ejecutar">Cómo ejecutar: un solo orquestador</h2>
<ol>
<li>Cambiar los parámetros de la actividad en su notebook (casi siempre <code>MES_RETO</code>; ver cada tarjeta).</li>
<li>Abrir <a data-rel="orquestador/EJECUTAR_LOYALTY.ipynb"><b>orquestador/EJECUTAR_LOYALTY.ipynb</b></a> y en la celda 1 poner lo que se quiere correr, por ejemplo
<code>CORRER = ["seguimiento_diario"]</code> o <code>CORRER = ["retos_diadia"]</code>.</li>
<li><i>Run All</i>. Antes de correr muestra el valor actual de los parámetros y los avisos (con <code>SOLO_REVISAR = True</code> se queda ahí).
Al final, una tabla con OK / ERROR / CON ERRORES / NO EJECUTADO y la copia ejecutada de cada notebook en <code>orquestador/Ejecuciones/</code>.</li>
</ol>
<p>Cada notebook corre en su propio kernel, desde su carpeta, de arriba hacia abajo. Si un paso falla, los siguientes de esa actividad no se corren
(dependen de él) y se sigue con la siguiente actividad. Los notebooks originales no se modifican.</p>
<table><tr><th>Clave</th><th>Actividad</th><th>Línea</th><th>Frecuencia</th><th>Notebooks</th></tr>{claves}</table>
<p class="ruta">Atajos: {atajos}</p>

{seccion("Insuma Puntos", "insuma", ["Insuma"])}
{seccion("Día a Día", "diadia", ["Dia a Dia"])}
{seccion("Comunes a Insuma y Día a Día", "comunes", ["Insuma y Dia a Dia"])}

<h2 id="calendario">Calendario</h2>
<table><tr><th>Cuándo</th><th>Qué</th><th>Clave en el orquestador</th></tr>{cal}</table>

<h2 id="pendientes">Pendientes para enero 2027</h2>
<table><tr><th>Tarea</th><th>Dónde</th><th>Estado</th></tr>{pend}</table>

<h2 id="historico">Histórico y referencia (no se corren)</h2>
{hist}

<h2 id="repo">Repositorio y requisitos</h2>
<ul>
<li>El código está versionado con git (repositorio <code>Loyalty</code>). <b>Solo sube código y documentación</b>: los notebooks van sin resultados
(los limpia <code>nbstripout</code>) y los Excel, CSV, parquet, presentaciones y las carpetas de entradas y salidas se quedan en OneDrive (<code>.gitignore</code>).</li>
<li>Python 3.11 o 3.12 con <code>requirements.txt</code> de la raíz. BigQuery: <code>gcloud auth application-default login</code>; billing en
<code>acpe-dev-uc-sandbox-aa</code>, datos en <code>acpe-prod-dlk-shrd-gld</code>.</li>
<li>El seguimiento diario necesita la carpeta de Iris sincronizada en el OneDrive de quien lo corre (o la variable <code>LOYALTY_IRIS</code>).</li>
<li>Esta página y el <code>README.md</code> se generan con <code>python orquestador/generar_portal.py</code> desde <code>orquestador/catalogo.py</code>;
los <code>LEEME.html</code> de cada carpeta, con <code>python orquestador/generar_leeme_carpetas.py</code>.</li>
</ul>
"""
    nav = "".join(f'<a href="#{a}">{t}</a>' for a, t in [("ejecutar", "Cómo ejecutar"), ("insuma", "Insuma"), ("diadia", "Día a Día"),
                                                          ("comunes", "Comunes"), ("calendario", "Calendario"),
                                                          ("pendientes", "Pendientes"), ("historico", "Histórico")])
    return f"""<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Loyalty 2026 · Portal de actividades</title><style>{CSS}</style></head><body>
<header><div class="wrap"><h1>Loyalty 2026 · Portal de actividades</h1>
<p class="sub">Todas las actividades de Insuma Puntos y Día a Día: qué hace cada notebook, qué cambiar y cómo ejecutarlo.</p></div></header>
<nav><div class="wrap">{nav}<input id="buscar" type="search" placeholder="Buscar actividad, notebook o parámetro…"></div></nav>
<main><div class="wrap">{cuerpo}
<footer>Generado el {HOY} desde <code>orquestador/catalogo.py</code>. Si cambia un notebook, actualizar el catálogo y volver a generar.</footer>
</div></main><script>{JS}</script></body></html>"""


# ------------------------------------------------------------------ README.md (GitHub)
def md_link(rel, texto=None):
    return f"[{texto or rel.split('/')[-1]}]({ruta_url(rel)})"


def readme():
    out = ["# Loyalty 2026 · Insuma Puntos y Día a Día", "",
           "Código y documentación de las actividades de Loyalty: creación de retos, seguimiento diario, medición y grupos acción/control.",
           "El portal con todo el detalle (y enlaces que abren cada notebook en VS Code) es "
           "[`PORTAL_LOYALTY.html`](PORTAL_LOYALTY.html): abrirlo desde la carpeta de OneDrive.", "",
           "> **Este repositorio solo tiene código y documentación.** Los notebooks suben sin resultados (`nbstripout`) y los datos "
           "(Excel, CSV, parquet, presentaciones, carpetas de entradas y salidas) se quedan en OneDrive (ver `.gitignore`).", "",
           "## Cómo ejecutar", "",
           f"1. Cambiar los parámetros de la actividad en su notebook (casi siempre `MES_RETO`; ver las tablas de abajo).",
           f"2. Abrir {md_link('orquestador/EJECUTAR_LOYALTY.ipynb', '`orquestador/EJECUTAR_LOYALTY.ipynb`')} y en la celda 1 poner "
           "las claves en `CORRER` (p. ej. `CORRER = [\"seguimiento_diario\"]`).",
           "3. *Run All*: muestra los parámetros actuales, corre cada notebook en su propio kernel y al final resume OK / ERROR. "
           "Las copias ejecutadas quedan en `orquestador/Ejecuciones/`.", "",
           "Atajos: " + " · ".join(f"`{k}` = {', '.join(v)}" for k, v in catalogo.ALIAS.items()), ""]
    for titulo, lineas in [("Insuma Puntos", ["Insuma"]), ("Día a Día", ["Dia a Dia"]), ("Comunes a Insuma y Día a Día", ["Insuma y Dia a Dia"])]:
        out += [f"## {titulo}", ""]
        for a in [x for x in catalogo.ACTIVIDADES if x["linea"] in lineas]:
            out += [f"### {a['nombre']}", "",
                    f"**{ETAPA_TXT[a['etapa']]} · {a['frecuencia']}** · "
                    + (f"orquestador: `{a['clave']}`" if a["ejecutar"] else "se corre a mano"), "",
                    a["que_hace"], "", f"**Cuándo:** {a['cuando']}", "", "| # | Notebook | Qué hace |", "|---|---|---|"]
            out += [f"| {i} | {md_link(r, t)} | {d.replace('|', '/')} |" for i, (r, t, d) in enumerate(a["notebooks"], 1)]
            if a["parametros"]:
                out += ["", "| Parámetro | Archivo | Qué poner / cuándo |", "|---|---|---|"]
                out += [f"| {'`' + v + '`' if v else '—'} | `{arch}` | {n.replace('|', '/')} |" for arch, v, n in a["parametros"]]
            if a["avisos"]:
                out += [""] + [f"> ⚠ {av}  " for av in a["avisos"]]
            out += ["", f"Detalle: {md_link(a['carpeta'].split('/')[0] + '/LEEME.html', a['carpeta'].split('/')[0] + '/LEEME.html')}", ""]
    out += ["## Calendario", "", "| Cuándo | Qué | Clave |", "|---|---|---|"]
    out += [f"| {c} | {q} | {('`' + k + '`') if k else '—'} |" for c, q, k in CALENDARIO]
    out += ["", "## Estructura", "", "```",
            "Loyalty/",
            "├── PORTAL_LOYALTY.html         portal de actividades (abrir en el navegador)",
            "├── orquestador/                EJECUTAR_LOYALTY.ipynb · catalogo.py · motor.py · generadores de documentación",
            "├── Creacion Retos/             insuma/ (Ticket, Mix, Canasta) · diadia/ (Ticket e Impulso, Marcas, Surtido)",
            "├── seguimiento diario retos/   seguimiento diario (orquestador propio)",
            "├── medicion insuma/            exclusión del descuento digital",
            "├── Grupos Accion y Control/    MBA Huancayo",
            "├── Analisis extra/             análisis puntuales",
            "├── seguimiento diario retos(octubre)/ · 1. Proyecto_RetoTicket/   histórico",
            "```", "",
            "## Requisitos", "",
            "- Python 3.11 o 3.12: `pip install -r requirements.txt`.",
            "- BigQuery: `gcloud auth application-default login` (billing `acpe-dev-uc-sandbox-aa`, datos en `acpe-prod-dlk-shrd-gld`).",
            "- Para trabajar con el repositorio: `pip install nbstripout` y, dentro de la carpeta, `nbstripout --install --attributes .gitattributes` "
            "(así los notebooks nunca suben con resultados).",
            "- El seguimiento diario necesita la carpeta de Iris en el OneDrive de quien lo corre (o `LOYALTY_IRIS`).", "",
            f"_Generado el {HOY} con `python orquestador/generar_portal.py` desde `orquestador/catalogo.py`._", ""]
    return "\n".join(out)


if __name__ == "__main__":
    (RAIZ / "PORTAL_LOYALTY.html").write_text(portal(), encoding="utf-8")
    (RAIZ / "README.md").write_text(readme(), encoding="utf-8")
    print("OK:", RAIZ / "PORTAL_LOYALTY.html", "y README.md")
