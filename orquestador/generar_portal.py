# -*- coding: utf-8 -*-
"""Genera el portal de Loyalty (PORTAL_LOYALTY.html) y el README.md de la raiz a partir de catalogo.py.

Uso (desde cualquier carpeta):
    python orquestador/generar_portal.py

Volver a correrlo cada vez que se cambie catalogo.py, el calendario o los pendientes de abajo.
"""
import datetime
import html
import re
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
PREPARACION = [  # tareas de preparacion que no estan en el plan del equipo: (cuando, que, clave o "")
    ("Antes del día 6 de cada mes", "Inputs del mes nuevo del seguimiento, plantilla de Categorías (armar_plantilla_insuma.py), "
     "copia de surtido_ideal_cia, periodo de segmentación, Looker", "seguimiento_diario"),
]

PENDIENTES = [  # (tarea, donde, estado)
    ("Correr el seguimiento diario desde esta carpeta (Loyalty); la de Documentos\\…\\loyalty ya no se usa", "seguimiento diario retos", "Desde el 21/12"),
    ("Crear inputs\\diadia\\2027-01 e inputs\\insuma\\2027-01 con los Excel de Comercial (antes del 6/1)", "seguimiento diario retos", "Pendiente"),
    ("armar_plantilla_insuma.py: MES=\"2027-01\", BASE_MES=\"2026-12\", MES_TEXTO=\"enero\"", "seguimiento diario retos", "Pendiente"),
    ("Copia de surtido_ideal_cia de diciembre en TABLAS_SURTIDO_CIA_CONGELADAS", "seguimiento diario retos", "Pendiente"),
    ("Actualizar PERIODO_SEGMENTACION (Ticket Insuma) y el periodo de la celda 5 de Categorías (hoy 2026-09-01)", "seguimiento diario retos", "Pendiente"),
    ("Retos de enero 2027: ya enviados. Lo que sigue es armar los de febrero", "Creacion Retos", "Hecho"),
    ("Retos Insuma de febrero: MES_RETO=\"2027-02\" en config_retos.py", "Creacion Retos", "Día hábil 11 de enero"),
    ("Reto Marcas de febrero: MES_RETO=\"2027-02\"", "Creacion Retos", "Día hábil 13 de enero"),
    ("Reto Ticket e Impulso de febrero: reemplazar entrada/clientes_reto.xlsx con la lista de febrero y correrlo", "Creacion Retos", "Día hábil 20 de enero"),
    ("Reto Surtido de febrero: MES_RETO=\"2027-02\"", "Creacion Retos", "Día hábil 1 de febrero"),
    ("Medición Insuma: MES_CIERRE=\"2026-12\", MES_CIERRE_ANTERIOR=\"2026-11\"", "medicion insuma", "Día hábil 4 de enero"),
    ("Repositorio privado en GitHub: github.com/darroyoj-alicorp/loyalty", "raíz", "Hecho (21/12)"),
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
.plan{font-size:14px;margin:2px 0 8px}
.dot{display:inline-block;width:10px;height:10px;border-radius:50%;margin-right:6px;vertical-align:middle}
.dot.alta{background:#a40e26} .dot.media{background:#8a5a00}
.np{display:inline-block;font-size:12px;color:#a40e26;background:#ffebe9;border-radius:6px;padding:0 6px;margin:0 4px;white-space:nowrap}
.gwrap{overflow-x:auto;border:1px solid var(--bd);border-radius:10px;padding:10px 12px;margin:10px 0}
.grow{display:grid;grid-template-columns:minmax(230px,300px) repeat(22,minmax(30px,1fr));min-width:1000px;align-items:stretch}
.grow>.lab{grid-row:1;grid-column:1;padding:6px 10px 6px 0;font-size:14px;line-height:1.35}
.grow>.lab a.nom{font-weight:600;color:var(--tx);text-decoration:none} .grow>.lab a.nom:hover{text-decoration:underline}
.grow>.lab .who{color:var(--mu)} .grow>.lab .lk{font-size:12px} .grow>.lab .lk a{margin-right:8px}
.grow>.c{grid-row:1;border-left:1px solid var(--bd)} .grow>.c.sem{border-left:1px solid #8c959f}
.grow>.c.hoy,.ghead .hoy{background:#fff8c5}
.grow>.blk{grid-row:1;z-index:1;align-self:center;margin:4px 3px;border-radius:7px;text-align:center;font-size:13px;font-weight:600;padding:5px 0}
.blk.E{background:#ddf4ff;color:#0b5cad} .blk.I{border:1.5px dashed #8c959f;color:#59636e;background:#fff}
.blk.C{background:var(--grb);color:var(--tx);font-weight:500}
.ghead{display:grid;grid-template-columns:minmax(230px,300px) repeat(22,minmax(30px,1fr));min-width:1000px;font-size:13px;color:var(--mu)}
.ghead .s{text-align:center;background:var(--bg);border-radius:8px;margin:0 2px;padding:3px 0;font-weight:600;color:var(--tx)}
.ghead .d{text-align:center;padding:4px 0;border-bottom:1px solid var(--bd)}
.grow+.grow{border-top:1px solid var(--grb)}
.leyenda{font-size:13px;color:var(--mu);display:flex;flex-wrap:wrap;gap:14px;align-items:center;margin:6px 0}
.leyenda .blk{display:inline-block;padding:1px 8px;margin:0 4px 0 0}
#hoytxt{font-size:15px}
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

  // Dia habil de hoy (lunes a viernes sin feriados nacionales de Peru) y que toca segun el plan.
  function pad(n) { return (n < 10 ? '0' : '') + n; }
  function feriados(y) {
    var f = ['01-01','05-01','06-07','06-29','07-23','07-28','07-29','08-06','08-30','10-08','11-01','12-08','12-09','12-25'];
    var a = y % 19, b = Math.floor(y / 100), c = y % 100, d = Math.floor(b / 4), e = b % 4, g = Math.floor((b - Math.floor((b + 8) / 25) + 1) / 3),
        h = (19 * a + b - d - g + 15) % 30, i = Math.floor(c / 4), k = c % 4, l = (32 + 2 * e + 2 * i - h - k) % 7, m = Math.floor((a + 11 * h + 22 * l) / 451),
        mes = Math.floor((h + l - 7 * m + 114) / 31), dia = ((h + l - 7 * m + 114) % 31) + 1;
    [-3, -2].forEach(function (o) { var x = new Date(y, mes - 1, dia + o); f.push(pad(x.getMonth() + 1) + '-' + pad(x.getDate())); });
    return f;
  }
  function habil(dt, fer) { var w = dt.getDay(); return w > 0 && w < 6 && fer.indexOf(pad(dt.getMonth() + 1) + '-' + pad(dt.getDate())) < 0; }
  var hoy = new Date(), fer = feriados(hoy.getFullYear()), n = 0;
  for (var k = 1; k <= hoy.getDate(); k++) { if (habil(new Date(hoy.getFullYear(), hoy.getMonth(), k), fer)) n++; }
  var esHabil = habil(hoy, fer), txt = document.getElementById('hoytxt');
  if (!txt) return;
  if (esHabil) {
    document.querySelectorAll('[data-d="' + n + '"]').forEach(function (x) { x.classList.add('hoy'); });
  }
  var toca = [], prox = null;
  document.querySelectorAll('.grow[data-dias]').forEach(function (r) {
    r.getAttribute('data-dias').split(',').forEach(function (s) {
      var p = s.split(':'), rg = p[0].split('-'), dd = +rg[0], hh = +rg[1];
      if (p[1] === 'C') return;
      if (esHabil && dd <= n && n <= hh) toca.push(r.getAttribute('data-nom') + (p[1] === 'I' ? ' (iteración)' : ''));
      if (dd > n && (!prox || dd < prox.d)) prox = { d: dd, nom: r.getAttribute('data-nom') };
    });
  });
  var s = esHabil ? '<b>Hoy es el día hábil ' + n + '.</b> ' : '<b>Hoy no es día hábil</b> (van ' + n + ' en el mes). ';
  s += toca.length ? 'Toca: ' + toca.join(' · ') + '.' : 'Según el plan no toca ningún reto (solo los seguimientos diarios).';
  if (prox) s += ' Lo siguiente: día hábil ' + prox.d + ' · ' + prox.nom + '.';
  txt.innerHTML = s;
})();
"""


def badge_linea(linea):
    c = {"Insuma": "b-ins", "Dia a Dia": "b-dd"}.get(linea, "b-amb")
    return f'<span class="badge {c}">{e(LINEA_TXT[linea])}</span>'


TIPO_TXT = {"E": "ejecución", "I": "iteración", "C": "todo el mes"}


def dias_txt(p):
    return ", ".join((f"{d}" if d == h else f"{d}–{h}") + f" ({TIPO_TXT[t]})" if t != "C" else "todo el mes"
                     for d, h, t in p["dias"])


def quien(p):
    return " · ".join(x for x in [p["responsable"], p["frente"], p["nota"]] if x)


def linea_plan(a):
    filas = catalogo.plan_de_actividad(a["clave"])
    if not filas:
        return ""
    partes = []
    for p in filas:
        np_ = '<span class="np">no parar</span>' if p["no_parar"] else ""
        partes.append(f'<span class="dot {p["criticidad"]}" title="Criticidad {p["criticidad"]}"></span>'
                      f'<b>{e(p["nombre"])}</b>{np_} — día hábil {e(dias_txt(p))} · {e(quien(p))}')
    return '<div class="plan"><b>Plan del equipo:</b> ' + " &nbsp;|&nbsp; ".join(partes) + ' · <a href="#plan">ver calendario</a></div>'


def gantt():
    N = catalogo.DIAS_HABILES_MES
    inicio_sem = {d for _, d, _ in catalogo.SEMANAS}
    head = '<div class="ghead"><div></div>' + "".join(
        f'<div class="s" style="grid-column:{d + 1}/{h + 2}">{e(s)}</div>' for s, d, h in catalogo.SEMANAS) + "</div>"
    head += '<div class="ghead"><div class="d" style="text-align:left">día hábil</div>' + "".join(
        f'<div class="d" data-d="{k}">{k}</div>' for k in range(1, N + 1)) + "</div>"
    filas = ""
    for p in catalogo.PLAN_MENSUAL:
        destino = catalogo.ALIAS.get(p["claves"][0], [p["claves"][0]])[0] if p["claves"] else ""
        nom = (f'<a class="nom" href="#{e(destino)}">{e(p["nombre"])}</a>' if destino else f'<span class="nom"><b>{e(p["nombre"])}</b></span>')
        np_ = '<span class="np">no parar</span>' if p["no_parar"] else ""
        lks = " ".join(f'<a data-rel="{e(r)}" title="{e(r)}">{e(t)}</a>' for r, t in p["abrir"])
        orq = " · ".join(f"<code>{e(c)}</code>" for c in p["claves"])
        extra = (f'<div class="lk">{lks}</div>' if lks else "") + (f'<div class="lk">orquestador: {orq}</div>' if orq else "")
        if p.get("fuera"):
            extra += f'<div class="lk who">{e(p["fuera"])}</div>'
        lab = (f'<div class="lab"><span class="dot {p["criticidad"]}" title="Criticidad {p["criticidad"]}"></span>{nom}{np_} '
               f'<span class="who">{e(quien(p))}</span>{extra}</div>')
        celdas = "".join(f'<div class="c{" sem" if k in inicio_sem else ""}" data-d="{k}" style="grid-column:{k + 1}"></div>'
                         for k in range(1, N + 1))
        blks = "".join(
            f'<div class="blk {t}" style="grid-column:{d + 1}/{h + 2}">{e(p.get("texto", "")) if t == "C" else t}</div>'
            for d, h, t in p["dias"])
        dias_attr = ",".join(f"{d}-{h}:{t}" for d, h, t in p["dias"])
        filas += f'<div class="grow" data-nom="{e(p["nombre"])}" data-dias="{dias_attr}">{lab}{celdas}{blks}</div>'
    leyenda = ('<div class="leyenda"><span><span class="blk E">E</span>Ejecución</span><span><span class="blk I">I</span>Iteración / levantamiento</span>'
               '<span><span class="blk C">&nbsp;&nbsp;&nbsp;</span>Continuo</span><span><span class="dot alta"></span>Criticidad alta</span>'
               '<span><span class="dot media"></span>Media</span><span><span class="np">no parar</span>Corre en producción o fecha fija</span></div>')
    def _nom_backlog(n, k):
        return f'<a href="#{e(k)}">{e(n)}</a>' if k else e(n)
    backlog = "".join(f"<tr><td>{_nom_backlog(n, k)}</td><td>{e(d)}</td><td>{e(s)}</td></tr>"
                      for n, d, s, k in catalogo.BACKLOG)
    prep = "".join(f"<tr><td><b>{e(c)}</b></td><td>{e(q)}</td><td>{f'<code>{e(k)}</code>' if k else '—'}</td></tr>"
                   for c, q, k in PREPARACION)
    return f"""
<h2 id="plan">Plan del mes por día hábil</h2>
<p id="hoytxt"></p>
<p class="cuando">Sección Loyalty del calendario del equipo. Clic en el nombre = va a la tarjeta de la actividad; los enlaces de abajo abren cada notebook en VS Code.
El día hábil de hoy se calcula de lunes a viernes sin feriados nacionales.</p>
{leyenda}
<div class="gwrap">{head}{filas}</div>
<h3 class="etapa">Preparación</h3>
<table><tr><th>Cuándo</th><th>Qué</th><th>Clave en el orquestador</th></tr>{prep}</table>
<h3 class="etapa">Backlog Loyalty (sin fecha)</h3>
<table><tr><th>Actividad</th><th>Detalle</th><th>Estado</th></tr>{backlog}</table>
"""


def tarjeta(a):
    clase ={"Insuma": "l-Insuma", "Dia a Dia": "l-Dia"}.get(a["linea"], "l-Ambas")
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
            f'<div>{e(a["que_hace"])}</div><div class="cuando"><b>Cuándo:</b> {e(a["cuando"])}</div>{linea_plan(a)}'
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
    pend = "".join(f"<tr><td>{e(t)}</td><td>{e(d)}</td><td>{e(s)}</td></tr>" for t, d, s in PENDIENTES)
    hist = "".join(f'<div class="card"><h4><a href="{ruta_url(c)}/LEEME.html">{e(n)}</a></h4><div>{e(t)}</div></div>'
                   for c, n, t in catalogo.HISTORICO)
    cuerpo = f"""
<div class="info"><b>Cómo se usa esta página.</b> Cada tarjeta es una actividad de Loyalty: qué hace, cuándo se corre, sus notebooks en orden
(clic = se abre en VS Code), qué parámetros cambiar y cómo ejecutarla. Las que dicen <span class="badge b-orq">Orquestador</span> se pueden correr
juntas desde <a data-rel="orquestador/EJECUTAR_LOYALTY.ipynb">orquestador/EJECUTAR_LOYALTY.ipynb</a>. Cada carpeta tiene además su
<code>LEEME.html</code> con el detalle de entradas y salidas.</div>
<div class="info" style="background:#fff8c5;border-color:#eac54f"><b>📄 ¿Qué Excel dejar y qué línea cambiar antes de correr?</b>
Ver la guía visual <a href="GUIA_INPUTS.html"><b>GUIA_INPUTS.html</b></a>: carpeta exacta, nombre del archivo, hoja, columnas y valor a poner,
con lo que ya está listo y lo que falta para el próximo mes.</div>
{gantt()}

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
    nav = '<a href="GUIA_INPUTS.html" style="background:#fff8c5;border-color:#eac54f">📄 Qué cambiar</a>' + "".join(
        f'<a href="#{a}">{t}</a>' for a, t in [("plan", "Plan del mes"),("ejecutar", "Cómo ejecutar"), ("insuma", "Insuma"),
                                                          ("diadia", "Día a Día"), ("comunes", "Comunes"),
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


def mermaid_gantt():
    """Diagrama de fechas del plan en Mermaid (GitHub lo dibuja). El dia habil k se dibuja como el dia k de un mes ficticio."""
    out = ["```mermaid", '%%{init: {"gantt": {"leftPadding": 240, "barHeight": 22, "fontSize": 13}}}%%', "gantt", "    title Plan del mes por día hábil (sección Loyalty)", "    dateFormat YYYY-MM-DD",
           "    axisFormat %d", "    tickInterval 1day"]
    # Filas numeradas: el numero es el mismo de la tabla de enlaces de INDEX.md (GitHub no deja hacer clic en el diagrama).
    # Iteracion sin etiqueta de color "active": en el tema oscuro de GitHub su texto no se ve.
    for n, p in enumerate(catalogo.PLAN_MENSUAL, 1):
        sec = f"{n} · {p['nombre']}" + (" · no parar" if p["no_parar"] else "")
        out.append(f"    section {sec}")
        for i, (d, h, t) in enumerate(p["dias"]):
            nombre = {"E": "Ejecución", "I": "Iteración", "C": p.get("texto", "continuo")}[t]
            if i == 0:
                nombre += f" · {p['responsable']}"
            tag = {"E": "crit, " if p["criticidad"] == "alta" else "", "I": "", "C": "done, "}[t]
            out.append(f"    {nombre.replace(':', ' ')} :{tag}2000-01-{d:02d}, {h - d + 1}d")
    out.append("```")
    return out


def index_md():
    """INDEX.md: plan del mes + enlace a cada notebook (GitHub muestra los .ipynb como pagina)."""
    filas = ["| # | Actividad | Día hábil | Responsable | Criticidad | Notebooks (clic para abrir) | Orquestador |",
             "|---|---|---|---|---|---|---|"]
    for n, p in enumerate(catalogo.PLAN_MENSUAL, 1):
        nbs = "<br>".join(f"📓 {md_link(r, t)}" for r, t in p["abrir"]) or f"_{p.get('fuera', '—')}_"
        crit = ("🔴 alta" if p["criticidad"] == "alta" else "🟤 media") + (" · ⛔ no parar" if p["no_parar"] else "")
        filas.append(f"| **{n}** | **{p['nombre']}** | {dias_txt(p)} | {quien(p)} | {crit} | {nbs} | "
                     + (", ".join(f"`{c}`" for c in p["claves"]) or "—") + " |")
    todas = []
    for titulo, lineas in [("Insuma Puntos", ["Insuma"]), ("Día a Día", ["Dia a Dia"]), ("Insuma y Día a Día", ["Insuma y Dia a Dia"])]:
        todas += [f"### {titulo}", "", "| Actividad | Etapa | Notebooks en orden | Detalle |", "|---|---|---|---|"]
        for a in [x for x in catalogo.ACTIVIDADES if x["linea"] in lineas]:
            nbs = "<br>".join(f"{i}. {md_link(r, t)}" for i, (r, t, _) in enumerate(a["notebooks"], 1))
            carpeta = a["carpeta"].split("/")[0]
            todas.append(f"| **{a['nombre']}**<br><sub>{a['frecuencia']} · {a['cuando'].replace('|', '/')}</sub> | {ETAPA_TXT[a['etapa']]} | {nbs} | "
                         f"{md_link(carpeta + '/LEEME.md', 'LEEME')} |")
        todas.append("")
    backlog = ["| Actividad | Detalle | Estado |", "|---|---|---|"] + [f"| {n} | {d} | {s} |" for n, d, s, _ in catalogo.BACKLOG]
    return "\n".join([
        "# Índice de Loyalty · plan del mes y notebooks", "",
        "| 🏠 [Inicio (README)](README.md) | 📄 [Qué cambiar antes de correr](GUIA_INPUTS.md) | ▶️ [Orquestador](orquestador/EJECUTAR_LOYALTY.ipynb) |",
        "|---|---|---|", "",
        "## 📅 Plan del mes por día hábil", "",
        "🔴 rojo = ejecución de criticidad alta · morado/gris = iteración o ejecución de criticidad media · gris claro = continuo. "
        "El eje es el día hábil del mes (1 a 22). **El número de cada fila es el de la tabla de abajo: ahí está el enlace a sus notebooks.**", "",
        *mermaid_gantt(), "",
        "## 📓 Notebooks de cada fila del plan", "", *filas, "",
        "> Para correrlos: abrir el notebook desde la carpeta de OneDrive (o todos juntos con el orquestador, poniendo su clave en `CORRER`). "
        "En GitHub se ve el código, sin resultados.", "",
        "## 🗂 Todas las actividades y sus notebooks", "", *todas,
        "## Backlog Loyalty (sin fecha)", "", *backlog, "",
        f"_Generado el {HOY} con `python orquestador/generar_portal.py` desde `orquestador/catalogo.py`._", ""])


def readme():
    def ancla(t):
        return re.sub(r"[^\w\- ]", "", t.lower()).strip().replace(" ", "-")
    indice = ["| Actividad | Línea | Frecuencia | Orquestador |", "|---|---|---|---|"] + [
        f"| [{a['nombre']}](#{ancla(a['nombre'])}) | {LINEA_TXT[a['linea']]} | {a['frecuencia']} | "
        + (f"`{a['clave']}`" if a["ejecutar"] else "a mano") + " |" for a in catalogo.ACTIVIDADES]
    out = ["# Loyalty 2026 · Insuma Puntos y Día a Día", "",
           "Código y documentación de las actividades de Loyalty: creación de retos, seguimiento diario, medición y grupos acción/control.", "",
           "| 🗂 **[ÍNDICE: plan del mes con enlace a cada notebook](INDEX.md)** | 📄 [Qué cambiar antes de correr](GUIA_INPUTS.md) "
           "| ▶️ [Cómo ejecutar](#cómo-ejecutar) | 📚 [Actividades](#actividades) |", "|---|---|---|---|", "",
           "> **Este repositorio solo tiene código y documentación.** Los notebooks suben sin resultados (`nbstripout`) y los datos "
           "(Excel, CSV, parquet, presentaciones, carpetas de entradas y salidas) se quedan en OneDrive (ver `.gitignore`).  ",
           "> En la carpeta de OneDrive están además las versiones con colores (`PORTAL_LOYALTY.html`, `GUIA_INPUTS.html`, `LEEME.html`), "
           "con botones que abren cada notebook en VS Code: abrirlas con doble clic desde el Explorador. No se suben a GitHub porque aquí "
           "se verían como código; esta página y los `.md` tienen la misma información.", "",
           "## 📅 Plan del mes por día hábil", "",
           "Rojo = ejecución de criticidad alta · morado/gris = iteración · gris claro = continuo. El eje es el día hábil del mes (1 a 22). "
           "Los enlaces a los notebooks de cada fila están en el **[ÍNDICE](INDEX.md)**.", "",
           *mermaid_gantt(), "",
           "## Qué cambiar antes de correr", "",
           "👉 **[GUIA_INPUTS.md](GUIA_INPUTS.md)**: por cada proceso, qué Excel dejar (carpeta exacta, nombre, hoja y columnas) y qué línea "
           "de código cambiar, con lo que ya está listo y lo que falta.", "",
           "## Actividades", "", *indice, "",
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
            out += ["", f"Detalle: {md_link(a['carpeta'].split('/')[0] + '/LEEME.md', a['carpeta'].split('/')[0] + '/LEEME.md')}", ""]
    out += ["## Plan del mes: detalle por actividad", "",
            "Sección Loyalty del calendario del equipo (E = ejecución, I = iteración). Diagrama arriba: [Plan del mes](#-plan-del-mes-por-día-hábil).", "",
            "| Día hábil | Actividad | Responsable | Criticidad | No parar | Notebooks | Orquestador |", "|---|---|---|---|---|---|---|"]
    for p in catalogo.PLAN_MENSUAL:
        nbs = ", ".join(md_link(r, t) for r, t in p["abrir"]) or p.get("fuera", "—")
        out.append(f"| {dias_txt(p)} | {p['nombre']} | {quien(p)} | {p['criticidad']} | {'sí' if p['no_parar'] else ''} | {nbs} | "
                   + (", ".join(f"`{c}`" for c in p["claves"]) or "—") + " |")
    out += ["", "| Preparación | Qué | Clave |", "|---|---|---|"]
    out += [f"| {c} | {q} | {('`' + k + '`') if k else '—'} |" for c, q, k in PREPARACION]
    out += ["", "**Backlog Loyalty (sin fecha):** " + " · ".join(f"{n} ({d}; {s})" for n, d, s, _ in catalogo.BACKLOG), ""]
    out += ["", "## Estructura", "", "```",
            "Loyalty/",
            "├── PORTAL_LOYALTY.html         portal de actividades (abrir en el navegador)",
            "├── orquestador/                EJECUTAR_LOYALTY.ipynb · catalogo.py · motor.py · generadores de documentación",
            "├── Creacion Retos/             insuma/ (Ticket, Mix, Canasta) · diadia/ (Ticket e Impulso, Marcas, Surtido)",
            "├── seguimiento diario retos/   seguimiento diario (orquestador propio)",
            "├── medicion insuma/            exclusión del descuento digital",
            "├── Grupos Accion y Control/    MBA Huancayo",
            "├── Analisis extra/             análisis puntuales",
            "├── seguimiento diario retos(octubre)/   histórico",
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
    (RAIZ / "INDEX.md").write_text(index_md(), encoding="utf-8")
    print("OK:", RAIZ / "PORTAL_LOYALTY.html", "y README.md")
    import html_a_md  # version .md (legible en GitHub) de cada LEEME.html y Guia*.html
    for d in html_a_md.convertir_todo():
        print("OK:", d.relative_to(RAIZ))
