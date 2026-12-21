# -*- coding: utf-8 -*-
"""Genera el LEEME.html de cada carpeta de Loyalty (detalle de entradas, salidas y que cambiar de cada notebook).
El portal general (PORTAL_LOYALTY.html) lo genera generar_portal.py desde catalogo.py.
Uso: python orquestador/generar_leeme_carpetas.py      (el texto de cada pagina esta escrito aqui abajo)
"""
import sys
from pathlib import Path
from urllib.parse import quote

ROOT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent   # carpeta Loyalty
HOY = "21/12/2026"

CSS = """
:root{--tx:#1f2328;--mu:#59636e;--bd:#d8dee4;--bg:#f6f8fa;--ac:#0b5cad;
--ok:#1a7f37;--okb:#dafbe1;--in:#0b5cad;--inb:#ddf4ff;--wa:#9a6700;--wab:#fff8c5;--er:#cf222e;--erb:#ffebe9;--gr:#59636e;--grb:#eaeef2}
*{box-sizing:border-box}
body{margin:0;font:15px/1.55 "Segoe UI",system-ui,-apple-system,Arial,sans-serif;color:var(--tx);background:#fff}
main{max-width:1120px;margin:0 auto;padding:28px 24px 60px}
a{color:var(--ac)}
h1{font-size:28px;margin:6px 0 4px}
h2{font-size:21px;margin:34px 0 10px;padding-bottom:6px;border-bottom:1px solid var(--bd)}
h3{font-size:17px;margin:0 0 6px}
.sub{color:var(--mu);margin:0 0 18px}
.nav{font-size:13px;color:var(--mu)}
.lead{font-size:16px;background:var(--bg);border:1px solid var(--bd);border-radius:10px;padding:14px 18px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(320px,1fr));gap:14px}
.card{border:1px solid var(--bd);border-radius:10px;padding:14px 16px;background:#fff}
.nb{border:1px solid var(--bd);border-radius:10px;padding:14px 16px;margin:12px 0;background:#fff}
.nb .path{font-family:Consolas,monospace;font-size:13px;color:var(--mu);word-break:break-all}
.nb dl{display:grid;grid-template-columns:150px 1fr;gap:6px 14px;margin:10px 0 0}
.nb dt{font-weight:600;color:var(--mu);font-size:13px;padding-top:1px}
.nb dd{margin:0}
.badge{display:inline-block;font-size:12px;font-weight:600;border-radius:999px;padding:2px 10px;margin-left:6px;vertical-align:2px;white-space:nowrap}
.b-auto{background:var(--okb);color:var(--ok)} .b-param{background:var(--inb);color:var(--in)}
.b-man{background:var(--wab);color:var(--wa)} .b-hist{background:var(--grb);color:var(--gr)} .b-err{background:var(--erb);color:var(--er)}
code{font-family:Consolas,monospace;font-size:13px;background:var(--bg);border:1px solid var(--bd);border-radius:5px;padding:0 4px}
pre{background:var(--bg);border:1px solid var(--bd);border-radius:8px;padding:12px 14px;overflow:auto;font-size:13px;line-height:1.45}
table{border-collapse:collapse;width:100%;margin:8px 0;font-size:14px}
th,td{border:1px solid var(--bd);padding:7px 10px;text-align:left;vertical-align:top}
th{background:var(--bg);font-weight:600}
.box{border-radius:10px;padding:12px 16px;margin:12px 0;border:1px solid}
.warn{background:var(--wab);border-color:#eac54f} .info{background:var(--inb);border-color:#80ccff} .bad{background:var(--erb);border-color:#ff8182} .good{background:var(--okb);border-color:#4ac26b}
.box h3{margin-bottom:4px}
ol li,ul li{margin:3px 0}
.legend span{margin-right:10px}
.muted{color:var(--mu);font-size:13px}
details{margin:8px 0} summary{cursor:pointer;font-weight:600}
footer{margin-top:40px;color:var(--mu);font-size:12px;border-top:1px solid var(--bd);padding-top:10px}
"""

BADGES = {
    "auto": ("b-auto", "Automático"),
    "param": ("b-param", "Cambiar 1–2 parámetros"),
    "man": ("b-man", "Manual / revisar"),
    "hist": ("b-hist", "Histórico: no se corre"),
    "punt": ("b-hist", "Análisis puntual"),
}


def badge(k):
    c, t = BADGES[k]
    return f'<span class="badge {c}">{t}</span>'


LEYENDA = ('<p class="legend muted">Nivel de automatización: ' + badge("auto") + " corre solo, no se toca · " + badge("param") +
           " se cambia el mes u otro parámetro y se corre · " + badge("man") + " hay valores fijos o pasos a mano · " +
           badge("punt") + " análisis de una vez · " + badge("hist") + "</p>")


def nb(nombre, ruta, nivel, que, entradas, salidas, auto, cambiar, extra=""):
    return f"""<div class="nb"><h3>{nombre}{badge(nivel)}</h3><div class="path">{ruta}</div>
<dl><dt>Qué hace</dt><dd>{que}</dd><dt>Entradas</dt><dd>{entradas}</dd><dt>Salidas</dt><dd>{salidas}</dd>
<dt>Qué está automatizado</dt><dd>{auto}</dd><dt>Qué cambiar</dt><dd>{cambiar}</dd>{extra}</dl></div>"""


def pagina(titulo, subtitulo, cuerpo, profundidad):
    volver = "../" * profundidad + "PORTAL_LOYALTY.html"
    nav = f'<div class="nav"><a href="{volver}">← Portal de Loyalty</a></div>' if profundidad else ""
    return f"""<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{titulo}</title><style>{CSS}</style></head><body><main>{nav}<h1>{titulo}</h1><p class="sub">{subtitulo}</p>
{cuerpo}<footer>Generado el {HOY} a partir del código de los notebooks (no de sus resultados). Si cambias un notebook, actualiza esta página.</footer></main></body></html>"""


# =====================================================================================================
# CREACION RETOS
# =====================================================================================================
creacion = LEYENDA + """
<div class="lead">Aquí se arman <b>cada mes las bases de los retos</b>: qué cliente entra a qué reto y con qué meta. Hay dos programas:
<b>Insuma Puntos</b> (<code>insuma/</code>: Fuerzadex 0304 y MBA 0284, negocios ASG/ASP/ASL) y <b>Día a Día</b> (<code>diadia/</code>:
Rodríguez 0082 Cajamarca y MBA 0284 Huancayo, negocios CP1/CP2). Para la explicación de negocio de cada reto ver
<a href="Guia_Retos_Loyalty.html">Guia_Retos_Loyalty.html</a>.</div>

<h2>Qué cambiar cada mes (resumen)</h2>
<table><tr><th>Programa</th><th>Dónde</th><th>Qué se cambia</th><th>Valor hoy</th></tr>
<tr><td>Insuma (los 5 notebooks)</td><td><code>insuma/config_retos.py</code></td><td><code>MES_RETO</code>; y <code>ARCHIVO_INSCRITOS</code> / <code>HOJA_INSCRITOS</code> si llega una lista nueva (dejarla en <code>00_inputs/inscritos/</code>)</td><td><code>"2027-01"</code> · <code>Inscritos - Insuma Puntos NOV.xlsx</code> · <code>Hoja1</code></td></tr>
<tr><td>Día a Día · Reto Ticket e Impulso</td><td><code>diadia/Reto Ticket/RETO_TICKET_IMPULSO/</code></td><td>Nada: toma solo el mes anterior al de hoy (corrido en diciembre → reto de enero). Cambiar <code>entrada/clientes_reto.xlsx</code> si llega otra lista. Para fijar un mes: <code>ULTIMO_CERRADO</code> en los pasos 1 y 4</td><td>automático</td></tr>
<tr><td>Día a Día · Reto Surtido</td><td><code>diadia/Reto Surtido/metas_surtido_ideal_v14.ipynb</code></td><td><code>MES_RETO</code> (y <code>Giro_y_DEX_clientes.xlsx</code> en <code>inputs/</code> si llega uno nuevo)</td><td><code>"2027-01"</code></td></tr>
<tr><td>Día a Día · Reto Marcas</td><td><code>diadia/Reto Marcas/Crear_Retos_DiaDia.ipynb</code></td><td><code>MES_RETO</code></td><td><code>"2027-01"</code></td></tr>
<tr><td>Día a Día (los 2)</td><td><code>diadia/AVANCE INDICADORES DIADIA + ADECCO.xlsx</code></td><td>Reemplazar el Excel de clientes si llega uno nuevo (hoja <code>USUARIOS</code>)</td><td>—</td></tr></table>

<h2>Insuma Puntos (<code>insuma/</code>)</h2>
<p>Todos los notebooks importan <code>config_retos.py</code>: de <code>MES_RETO</code> salen solas las ventanas
(mes en curso = <code>MES_RETO − 1</code>, último mes cerrado = <code>MES_RETO − 2</code>), la ruta del Excel de inscritos y la carpeta de salida
<code>outputs/&lt;reto&gt;/&lt;MES_RETO&gt;/</code>. Cada Excel lleva una hoja <code>Parametros</code>. Detalle en <code>insuma/README.md</code>.</p>
""" + nb("Paso 1 · Tendencia de clientes", "insuma/01_reto_ticket/01_tendencia_clientes.ipynb", "auto",
         "Calcula la tendencia de compra de cada inscrito y proyecta su compra del mes en curso (elige el método que menos se equivoca en un backtest de 3 meses).",
         "Excel de inscritos (<code>config_retos.py</code>) · <code>cr_venta_sell_out_actual</code> (ASG/ASP/ASL, todos los canales, con IGV).",
         "<code>outputs/01_reto_ticket/&lt;MES&gt;/tendencia_clientes_&lt;MES&gt;.xlsx</code> (hojas Tendencia, Parametros).",
         "Mes, ventanas y fecha de corte (<code>FECHA_CORTE = \"auto\"</code>, <code>METODO_PROY = \"auto\"</code>).",
         "Nada: solo <code>config_retos.py</code>. Correr <b>antes</b> del paso 2.") + \
    nb("Paso 2 · Objetivo del Reto Ticket", "insuma/01_reto_ticket/02_reto_ticket_objetivo.ipynb", "auto",
       "Objetivo en soles por cliente: base de sus 6 meses cerrados sin atípicos + crecimiento según su tendencia, y lo agrupa en 14 grupos (k-means).",
       "Salida del paso 1 (<code>RUTA_TENDENCIA</code>) · <code>cr_venta_sell_out_actual</code> (18 meses).",
       "<code>outputs/01_reto_ticket/&lt;MES&gt;/reto_ticket_&lt;MES&gt;.xlsx</code> (Ticket_Reto, Excluidos, Parametros).",
       "Mes y último mes cerrado (<code>ULTIMO_MES_CERRADO = None</code>).",
       "Nada mensual. Opcional: <code>N_GRUPOS</code> (14), <code>UMBRAL_OUTLIER</code>, <code>REGLAS_FLAG</code>.") + \
    nb("Reto Mix por categoría", "insuma/02_reto_mix/reto_mix_mba_fuerzadex.ipynb", "auto",
       "Por categoría: clientes para <b>captación</b> (0 unidades en BASE y ACTUAL), <b>reactivación</b> (compró en BASE, no en ACTUAL) y <b>upsell</b> (bajo su grilla). También un ticket por categoría en unidades. Solo MBA y Fuerzadex.",
       "Inscritos · <code>cr_venta_cliente_dex_diario</code>, <code>cr_cliente_dex</code>, <code>cr_cliente_alicorp</code>, <code>s4_material_fert_hawa</code>.",
       "<code>outputs/02_reto_mix/&lt;MES&gt;/</code>: <code>reto_mix_bases_</code>, <code>reto_mix_metricas_</code>, <code>reto_ticket_categoria_&lt;MES&gt;.xlsx</code>.",
       "Ventanas trimestrales ACTUAL / BASE / LY desde el mes cerrado.",
       "Nada mensual. Si cambian categorías o grupos de SKU: <code>CATEGORIAS_FUSION</code>, <code>GRUPOS_SKU</code>.") + \
    nb("Reto Mix por árboles de decisión", "insuma/02_reto_mix/reto_mix_arboles_bases.ipynb", "auto",
       "Una base de clientes por cada rama de cada árbol (pedido de Rodrigo Alfaro): captación, reactivación y compra según el SKU. Misma regla de captación/reactivación que el Reto Mix. Sin Bronce, Por Definir ni Sin Asignar; GA = Restaurantes, PA = Panaderías.",
       "Inscritos (MBA + Fuerzadex) · <code>cr_venta_cliente_dex_diario</code>.",
       "<code>outputs/02_reto_mix/&lt;MES&gt;/reto_mix_arboles_bases_&lt;MES&gt;.xlsx</code> (una hoja por árbol × rama, Parametros).",
       "Mes y ventanas BASE / ACTUAL (6 meses cerrados).",
       "Nada mensual. Si Comercial cambia los árboles o los SKU de cada rama, se editan en el notebook. Movido aquí el 17/12 desde <code>posibles retos/</code>.") + \
    nb("Reto Canasta (cross selling)", "insuma/03_reto_canasta/reto_canasta_cross_selling.ipynb", "auto",
       "Busca productos “gancho” que se compran junto con la categoría a impulsar (lift) y arma segmentos accionables.",
       "Inscritos · <code>cr_venta_sell_out_actual</code> · <code>cr_segmentacion</code> (periodo <code>\"auto\"</code>).",
       "<code>outputs/03_reto_canasta/&lt;MES&gt;/reto_canasta_&lt;MES&gt;.xlsx</code>.",
       "Ventana móvil de 6 meses y periodo de segmentación (busca el último publicado).",
       "Nada mensual. Reglas de negocio: <code>CATEGORIAS_IMPULSAR</code>, <code>UMBRAL_CLIENTES</code> (100), <code>UMBRAL_LIFT</code> (1).") + """

<h2>Día a Día (<code>diadia/</code>)</h2>
<p>Cada reto tiene su carpeta con su notebook, <code>inputs/</code> y <code>outputs/&lt;MES_RETO&gt;/</code>. Los Excel de entrada se buscan primero en
<code>inputs/</code> de la carpeta del reto, luego en la carpeta del reto y luego en <code>diadia/</code>. Reto Marcas usa <code>AVANCE INDICADORES DIADIA + ADECCO.xlsx</code>
(hoja <code>USUARIOS</code>, Activo o Preregistro), que está en <code>diadia/</code>.</p>
""" + nb("Reto Ticket e Impulso (RETO_TICKET_IMPULSO)", "diadia/Reto Ticket/RETO_TICKET_IMPULSO/ (6 notebooks en orden)", "auto",
         "Reto de ticket (escala 1 y 2) y reto de impulso (Cereales, Galletas, Inka Chips) por cliente. Paso 1: línea base de producción con LightGBM para todas las DEX. Pasos 2–3: línea base de cada cliente del Excel y reglas de exigencia v6 (escalera por segmento, banda, límite P35–P90 por grilla, mínimo S/20 / 22). Pasos 4–5: venta de impulso y TimesFM (<code>AI.FORECAST</code>; P60 escala 1, P70 escala 2), solo Huancayo, Minali y Rodríguez. Paso 6: junta ticket e impulso. <code>5_version_3_DEX/</code> es la versión anterior (reto de dic-26).",
         "<code>entrada/clientes_reto.xlsx</code> (hoja <code>Carga</code>) · BigQuery (lee y escribe tablas <code>lb_glb_*</code>, <code>reto_lbc_*</code>, <code>reto_tcat_*</code>).",
         "<code>4_reto_final/salidas/RETO_FINAL_&lt;mes&gt;.xlsx</code> (una fila por cliente: ticket e impulso, escala 1 y 2) + salidas intermedias en cada paso.",
         "El mes: toma solo el mes anterior al de hoy; el paso 1 se detiene si ese mes no está cargado; el paso 6 se detiene si ticket e impulso no son del mismo mes.",
         "Nada mensual. <code>ULTIMO_CERRADO</code> (pasos 1 y 4) solo para repetir un mes. Detalle en su <code>README.md</code> y <code>Guia_uso_comercial.html</code>. Subido el 17/12; reemplaza a <code>Reto_escalas_v6.ipynb</code>, que ya no está en la carpeta.") + \
    nb("Reto Marcas (ticket por marca)", "diadia/Reto Marcas/Crear_Retos_DiaDia.ipynb", "param",
       "Meta en soles por cliente sobre cualquier SKU de la marca, según su estado con la marca: captación, reactivación o activo. <b>Desde el 17/12 solo Aceites Primor</b> (Pastas Don Vittorio y Detergentes Bolívar quedan comentados en <code>RETOS_TICKET</code>). Meta personalizada × <code>FACTOR_META</code> (3) llevada al monto más cercano de 60 / 140 / 250 / 350 / 600 / 800. Solo bodegas (BO).",
       "Excel de clientes · venta Día a Día de las 4 categorías y canasta completa (BigQuery).",
       "<code>Reto Marcas/outputs/&lt;MES&gt;/reto_ticket_diadia_&lt;MES&gt;.xlsx</code> + uno por ciudad (Cajamarca, Huancayo). <b>Solo la hoja Base_Ticket</b> (las demás quedaron comentadas).",
       "Ventanas (3 meses actuales y 3 previos hasta el mes anterior al reto), piso/techo por marca, grupos de meta.",
       "<code>MES_RETO</code>. <b>Correr desde el día 1 del mes del reto</b>: usa el mes anterior completo (el notebook avisa si está incompleto). Para volver a 3 marcas: descomentar en <code>RETOS_TICKET</code>; para volver a montos por datos: <code>AGRUPACION_META='kmeans'</code>, <code>FACTOR_META=1</code>.") + \
    nb("Reto Surtido (metas de surtido ideal v14)", "diadia/Reto Surtido/metas_surtido_ideal_v14.ipynb", "param",
       "Meta de surtido ideal por cliente (imperdonables y estratégicos): <code>max(base + CIERRE × (p90 − base), piso p55)</code>, tope 100 %, con p90 y piso de su celda DEX × tipo × segmentación; presupuesto del reto y SKUs a pedir. Fuentes: <code>cr_surtido_ideal</code> (Fuerzadex, Minali, MBA) y <code>surtido_ideal_cia</code> (Rodríguez).",
       "<code>Giro_y_DEX_clientes.xlsx</code> (hoja <code>Clientes</code>), en <code>inputs/</code> de la carpeta del reto (solo ahí) · BigQuery: <code>cr_surtido_ideal</code>, <code>surtido_ideal_cia</code> (actual: lista de SKUs y cumplimiento de Rodríguez), <code>cr_venta_sell_out</code>, <code>cr_cliente_dex</code>, <code>cr_material</code>.",
       "<code>Reto Surtido/outputs/&lt;MES&gt;/metas_surtido_ideal_&lt;MES&gt;.xlsx</code> y <code>recomendaciones_sku_surtido_ideal_&lt;MES&gt;.xlsx</code> (con hoja Parametros).",
       "Ventana de 3 meses que termina en el mes anterior al reto, snapshot de cia y nombres de salida.",
       "<code>MES_RETO</code>. Correr desde el día 1 del mes del reto (avisa si el mes anterior no cerró). Pasado el 17/12 desde <code>Analisis extra/surtido/</code> (v14) al formato de los otros retos. Desde el 17/12 ya no usa <code>surtido_ideal_cia_RECUPERADA</code> (solo tenía noviembre): el cumplimiento de Rodríguez sale de la cia actual. Ojo: si la cia ya se refrescó con las recomendaciones del mes nuevo, el V/NV viene reiniciado y Rodríguez sale con cumplimiento bajo; revisar la línea «Foto cia» al correr.") + """

<h2>Avisos</h2>
<div class="box warn"><h3>El README.md de esta carpeta está desactualizado</h3>Todavía menciona <code>posibles retos/</code> (el notebook de árboles se movió a <code>insuma/02_reto_mix/</code> el 17/12) las 3 marcas del Reto Marcas (hoy solo Aceites), <code>Reto_escalas_v6</code> (reemplazado por <code>RETO_TICKET_IMPULSO</code>) y no tiene el Reto Surtido. Esta página es la versión al día.</div>
<div class="box info"><h3>Salida antigua</h3><code>diadia/outputs/01_reto_ticket/2026-12/reto_ticket_diadia_2026-12.xlsx</code> (23/11) es anterior a la de <code>Reto Marcas/outputs/2026-12/</code>. Usar la de <code>Reto Marcas/</code>.</div>
<div class="box info"><h3>BigQuery</h3>Billing en <code>acpe-dev-uc-sandbox-aa</code>; los datos se leen de <code>acpe-prod-dlk-shrd-gld</code>.</div>

<h2>Estructura</h2>
<pre>Creacion Retos/
├── Guia_Retos_Loyalty.html        guía de negocio de los retos
├── insuma/
│   ├── config_retos.py            MES_RETO + Excel de inscritos (lo único que se cambia)
│   ├── 00_inputs/inscritos/
│   ├── 01_reto_ticket/            01_tendencia_clientes → 02_reto_ticket_objetivo
│   ├── 02_reto_mix/               reto_mix_mba_fuerzadex · reto_mix_arboles_bases
│   ├── 03_reto_canasta/           reto_canasta_cross_selling
│   └── outputs/&lt;reto&gt;/&lt;AAAA-MM&gt;/
└── diadia/
    ├── AVANCE INDICADORES DIADIA + ADECCO.xlsx   clientes (hoja USUARIOS)
    ├── Reto Ticket/RETO_TICKET_IMPULSO/   1_linea_base → 2_reto_ticket → 3_reto_impulso → 4_reto_final (+ 5_version_3_DEX)
    ├── Reto Marcas/   Crear_Retos_DiaDia.ipynb · inputs/ · outputs/&lt;AAAA-MM&gt;/
    └── Reto Surtido/  metas_surtido_ideal_v14.ipynb · inputs/ · outputs/&lt;AAAA-MM&gt;/</pre>
"""

# =====================================================================================================
# SEGUIMIENTO DIARIO RETOS
# =====================================================================================================
seguimiento = LEYENDA + """
<div class="lead">Cada mañana se mide con el sell out <b>qué clientes ya cumplieron su reto</b> y se dejan los Excel para Comercial.
Se corre <b>un solo notebook</b>, <code>EJECUTAR_SEGUIMIENTOS_DIARIOS.ipynb</code>, que ejecuta los 6 seguimientos en orden y al final muestra
una tabla OK / ERROR / SIN ARCHIVOS / NO APLICA. El mes que se sigue cambia solo: <b>del día 1 al 5 el mes anterior; desde el día 6 el mes nuevo</b>
(<code>mes_reto.py</code>). El detalle operativo está en <code>README.md</code> e <code>inputs/LEEME.md</code>.</div>

<div class="box good"><h3>Esta es la carpeta oficial desde el 21/12/2026</h3>
<ul><li>Hasta el 21/12 el seguimiento se corría desde <code>OneDrive - Grupo Alicorp\\Documentos\\trabajos\\amenidades\\loyalty\\seguimiento diario retos</code>.
El código de las dos carpetas era idéntico (comparado celda por celda el 21/12).</li>
<li>El 21/12 se copiaron aquí <code>Salidas\\categorias</code> (para el comparativo “vs. la corrida anterior”) y <code>Salidas\\2026-12</code>. Octubre y noviembre,
<code>backups\\</code> y <code>Ejecuciones\\</code> anteriores siguen en la carpeta de Documentos.</li>
<li><b>Ya no correr la de Documentos</b>: las dos guardan en la misma carpeta de Iris y se pisarían.</li>
<li>También se puede correr desde el orquestador general: <code>orquestador/EJECUTAR_LOYALTY.ipynb</code> con <code>CORRER = ["seguimiento_diario"]</code>.</li></ul></div>

<h2>Lo que NO está automatizado (fechas fijas en el código)</h2>
<table><tr><th>Dónde</th><th>Valor fijo hoy</th><th>Qué pasa si no se cambia</th><th>Qué hacer</th></tr>
<tr><td><code>SEGUIMIENTO_RETO_TICKET_DEX</code>, celda de configuración</td><td><code>PERIODO_SEGMENTACION = "2026-09-01"</code></td><td>El segmento de cada cliente sale de septiembre.</td><td>Actualizar al último periodo publicado de <code>cr_segmentacion</code> (o volverlo automático).</td></tr>
<tr><td><code>Seguimiento_Categorias_actualizado (2)</code>, celda 5 (query de segmentación)</td><td><code>WHERE periodo = '2026-09-01'</code></td><td>Igual: segmentos de septiembre.</td><td>Igual que arriba. Este notebook no tiene celda de configuración: es un script de 32 celdas.</td></tr>
<tr><td><code>armar_plantilla_insuma.py</code></td><td><code>MES = "2026-12"</code>, <code>BASE_MES = "2026-11"</code>, <code>MES_TEXTO = "diciembre"</code></td><td>Arma otra vez la plantilla de diciembre.</td><td>Cada mes: <code>"2027-01"</code>, <code>"2026-12"</code>, <code>"enero"</code>. Revisar también las listas de SKU de cada reto (<code>RETOS</code>).</td></tr>
<tr><td><code>MedicionRetoSurtido</code></td><td><code>TABLAS_SURTIDO_CIA_CONGELADAS = {"2026-11": …_RECUPERADA}</code></td><td>Si reescriben <code>surtido_ideal_cia</code> con la foto del mes nuevo mientras se cierra el anterior, salen alertas falsas (pasó en diciembre).</td><td>Antes de fin de mes, guardar una copia de la tabla de diciembre y agregarla: <code>"2026-12": "&lt;tabla copia&gt;"</code>.</td></tr>
<tr><td>Surtido, Aceites, Ticket escalas</td><td>Reglas por fecha (<code>MES_HOY &gt;= "2026-12"</code>, etc.) para reconocer el formato del Excel de Comercial</td><td>Si en enero Comercial manda otro formato, el notebook se detiene o no encuentra columnas.</td><td>Revisar el Excel nuevo antes del día 6 y adaptar.</td></tr>
<tr><td><code>EJECUTAR_SEGUIMIENTOS_DIARIOS</code></td><td><code>MESES_VALIDOS</code>, <code>OMITIR</code></td><td>—</td><td>Solo cuando un reto empieza o termina.</td></tr></table>

<div class="box info"><h3>Detalles de orden en el código y el README</h3>
<ul><li>El README dice “Actualizado el 10/12/2026”, pero ya incluye cambios del 14 y del 16/12.</li>
<li><code>mes_reto.py</code> tiene <code>archivar_anteriores()</code> y <code>carpeta_detalle()</code> (dejar solo el último Excel en <code>Salidas\\&lt;mes&gt;\\</code> y mover el resto a <code>detalle\\&lt;fecha&gt;\\</code>), pero <b>ningún notebook las llama</b>. Lo que hacen los notebooks es lo que describe el README: <code>Salidas\\&lt;mes&gt;\\&lt;CIUDAD&gt;\\</code>.</li>
<li>Las tres DEX del Ticket escalas se leen de <code>Copia de Objetivos_3DEX_Dic2026.xlsx</code>; el notebook lo encuentra por la parte <code>Objetivos_3DEX</code> del nombre.</li></ul></div>

<h2>Rutina</h2>
<table><tr><th>Cuándo</th><th>Qué hacer</th></tr>
<tr><td><b>Cada día</b></td><td>Abrir <code>EJECUTAR_SEGUIMIENTOS_DIARIOS.ipynb</code> → correr todo (15–30 min) → revisar la tabla final y los avisos <code>[!]</code> → enviar los Excel a Comercial (el de vendedores de Huancayo va aparte, a Ventas).</td></tr>
<tr><td><b>Antes del día 6 de cada mes</b></td><td>
<ol><li>Crear <code>inputs\\diadia\\AAAA-MM\\</code> e <code>inputs\\insuma\\AAAA-MM\\</code> y dejar los Excel de Comercial (nombres en <code>inputs\\LEEME.md</code>).</li>
<li>Cambiar <code>MES</code>, <code>BASE_MES</code> y <code>MES_TEXTO</code> en <code>armar_plantilla_insuma.py</code> y correrlo (deja <code>PlatntillaRetos_&lt;mes&gt;.xlsx</code> y <code>_mapeo_skus_retos.csv</code>).</li>
<li>Guardar copia de <code>surtido_ideal_cia</code> del mes que termina y agregarla a <code>TABLAS_SURTIDO_CIA_CONGELADAS</code>.</li>
<li>Revisar <code>PERIODO_SEGMENTACION</code> (Ticket Insuma) y el periodo de la celda 5 de Categorías.</li>
<li>Ajustar <code>MESES_VALIDOS</code> / <code>OMITIR</code> si algún reto empieza o termina.</li>
<li>Subir la plantilla a BigQuery con <code>looker_categorias\\00_subir_plantilla_a_bigquery.ipynb</code> (si se usa el Looker).</li></ol></td></tr>
<tr><td><b>Para repetir un mes</b></td><td><code>MES_FORZADO = "AAAA-MM"</code> en <code>mes_reto.py</code>, correr y volver a <code>None</code>.</td></tr></table>

<h2>Notebooks y scripts</h2>
""" + nb("Orquestador", "EJECUTAR_SEGUIMIENTOS_DIARIOS.ipynb", "auto",
         "Corre los 6 seguimientos, cada uno en su propio kernel, guarda una copia ejecutada en <code>Ejecuciones\\&lt;fecha_hora&gt;\\</code> y cuenta cuántos Excel nuevos dejó cada uno. Si uno falla, sigue con el siguiente. Orden: surtido → conservas_aceites → ticket_escalas → ticket_dex → categorias → vendedor_huancayo (los dos primeros no se cambian de orden: Aceites agrega su hoja al combinado que crea Surtido).",
         "Los 6 notebooks · <code>mes_reto.py</code>.", "Tabla resumen · <code>Ejecuciones\\&lt;fecha_hora&gt;\\</code>.",
         "Todo: mes, orden, reintentos de kernel (<code>ESPERA_KERNEL</code> 300 s, <code>INTENTOS_KERNEL</code> 2).",
         "Nada a diario. <code>OMITIR = [\"clave\", …]</code> para saltar uno; <code>MESES_VALIDOS</code> si un reto empieza o termina; <code>NOTEBOOKS</code> para agregar uno.") + \
    nb("Regla del mes e inputs", "mes_reto.py", "auto",
       "Define qué mes se sigue hoy (<code>DIA_CAMBIO_MES = 6</code>), busca cada Excel en <code>inputs\\&lt;canal&gt;\\&lt;mes&gt;\\</code> por una parte del nombre (si falta o hay dos, se detiene) y arma la ruta de la carpeta de Iris.",
       "—", "—", "Mes del reto y búsqueda de inputs para todos los notebooks.",
       "<code>MES_FORZADO</code> para repetir un mes. <code>CARPETA_IRIS</code> (o la variable de entorno <code>LOYALTY_IRIS</code>) si la carpeta de Iris está en otra ruta.") + \
    nb("Surtido (Imperdonables y Estratégicos)", "MedicionRetoSurtido.ipynb", "man",
       "Cada cliente tiene su lista de productos (imperdonables y estratégicos) y una meta de productos distintos. Cumple si compra por Día a Día al menos su meta de productos distintos de su lista. Crea el Excel combinado <code>RETOS_DIADIA_&lt;ciudad&gt;</code>.",
       "Dic: <code>Objetivos_3DEX</code> (metas) + <code>skus_a_pedir</code> (listas). Hasta nov: plantilla Cliente-Perfecto / Plantilla DD PUNTOS + <code>recomendaciones_sku_surtido_ideal</code> + adicionales. BigQuery: <code>cr_venta_sell_out_actual</code>, <code>surtido_ideal_cia</code>, <code>s4_material_fert_hawa</code>.",
       "<code>Salidas\\&lt;mes&gt;\\RETO_SURTIDO_FINAL-&lt;dd-mm-aa&gt;.xlsx</code> y por ciudad en <code>Salidas\\&lt;mes&gt;\\&lt;CIUDAD&gt;\\</code> (+ combinado <code>RETOS_DIADIA_&lt;CIUDAD&gt;</code>).",
       "Mes, fechas, elección del formato de entrada según el mes, devoluciones, ciudad por DEX.",
       "<code>TABLAS_SURTIDO_CIA_CONGELADAS</code> cada mes (ver arriba). <code>CIUDAD_POR_DEX</code> si aparece una DEX nueva. Si cambia el formato del Excel de Comercial, adaptar las reglas por fecha.") + \
    nb("Conservas y Aceites (Aceites core)", "MedicionRetoConservasAceites.ipynb", "param",
       "Soles comprados (con IGV) de las marcas del reto (Aceites: Capri, Cil, Cocinero, Primor) contra la meta de cada cliente. Agrega su hoja al combinado <code>RETOS_DIADIA_&lt;ciudad&gt;</code>.",
       "Dic: <code>Objetivos_3DEX</code> (columna <code>Aceites core: meta de compra (S/)</code>, hojas Huancayo y Cajamarca). Nov: <code>Reto_Aceites</code>. BigQuery: <code>cr_venta_sell_out_actual</code>.",
       "<code>Salidas\\&lt;mes&gt;\\SEGUIMIENTO_RETO_CONSERVAS_ACEITES-&lt;fecha&gt;.xlsx</code> y <code>RETO_CONSERVAS_ACEITES_FINAL_&lt;CIUDAD&gt;</code>. Los puntos se calculan para controles pero <b>no se exportan</b>.",
       "Mes, fechas, archivo de entrada (según el nombre), verificación de que categoría y marcas existan en sell out.",
       "Si cambian las marcas o la columna de meta: <code>RETOS</code>, <code>COLUMNAS_META</code>. Pendiente confirmar con Comercial qué es “Aceites core”.") + \
    nb("Ticket Día a Día · dos escalas", "SEGUIMIENTO_RETO_TICKET_ESCALAS.ipynb", "auto",
       "Venta del mes (Día a Día, CP1/CP2, con IGV) de cada cliente contra su escala 1 y su escala 2; cuánto le falta. Un Excel por DEX (MBA Huancayo, Rodríguez, Minali).",
       "Base del mes: el Excel con <code>cod_cliente_dex, dex, escala 1, escala 2</code> (nov) o el de una hoja por ciudad con <code>Ticket escala 1/2 (S/)</code> (dic). Opcional: plantilla Cliente-Perfecto. BigQuery: sell out y <code>cr_cliente_dex</code>.",
       "Carpeta de Iris: <code>Retos 2026 DiaDia puntos\\Reto ticket\\Reto Ticket\\Outputs Seguimiento\\&lt;DEX&gt;\\&lt;mes&gt;\\</code>.",
       "<code>MES_RETO = \"auto\"</code>, reconoce el formato de la base por sus columnas.",
       "<code>DEX_POR_HOJA</code> si hay hojas nuevas; <code>DEX_A_PROCESAR</code> para correr solo algunas DEX.") + \
    nb("Ticket Insuma (por DEX)", "SEGUIMIENTO_RETO_TICKET_DEX.ipynb", "man",
       "Avance de cada cliente Insuma contra su objetivo en soles del mes (con IGV). Una hoja de resultados por DEX (FUERZADEX y MBADEX).",
       "<code>inputs\\insuma\\&lt;mes&gt;\\</code>: <code>Retos Insuma Puntos</code> (hoja <code>Retos Ticket</code>) o <code>IDS inscritos</code>. BigQuery: sell out y <code>cr_segmentacion</code>.",
       "Carpeta de Iris: <code>Reto 2026 Insuma Puntos\\1- Automatizacion Insuma\\Reto_ticket\\Outputs Seguimiento\\&lt;DEX&gt;\\&lt;mes&gt;\\</code>.",
       "<code>MES_RETO = \"auto\"</code>; separa las DEX solo.",
       "<b><code>PERIODO_SEGMENTACION = \"2026-09-01\"</code> está fijo</b>: actualizarlo. <code>HOJAS_A_PROCESAR</code> para limitar.") + \
    nb("Categorías Insuma", "Seguimiento_Categorias_actualizado (2).ipynb", "man",
       "Cumplimiento de los retos por categoría o SKU de Insuma (tipologías E1 a E4) y su efectividad, con comparativo contra la corrida anterior.",
       "<code>inputs\\insuma\\&lt;mes&gt;\\PlatntillaRetos_&lt;mes&gt;.xlsx</code> (hoja <code>CategoriaMES_ACTUAL</code>) · BigQuery: <code>s4_material_fert_hawa</code>, <code>cr_segmentacion</code>, sell out.",
       "Carpeta de Iris <code>…\\Reto _categoria\\Outputs Seguimiento\\&lt;mes&gt;\\</code>: <code>Actualizacion_retos_insumaa&lt;fecha&gt;.xlsx</code> y <code>Efectividad_retos_insuma&lt;fecha&gt;.xlsx</code>; copia del detalle en <code>Salidas\\categorias\\</code>.",
       "La plantilla del mes se encuentra sola; el mes de resultados sale de su <code>Fecha_inicio</code>.",
       "<b>Periodo de segmentación fijo (<code>'2026-09-01'</code>, celda 5)</b>. No tiene celda de configuración: cualquier cambio es dentro del código.") + \
    nb("Retos por vendedor · Huancayo", "SEGUIMIENTO_RETOS_VENDEDOR_HUANCAYO.ipynb", "auto",
       "Avance por vendedor (30 vendedores de Huancayo) en Cuota (ticket), Impulso (Cereales, Galletas, Inka Chips), Imperdonables, Estratégicos y Aceites core. Se envía aparte a Ventas.",
       "<code>inputs\\diadia\\&lt;mes&gt;\\</code>: <code>…por_vendedor.xlsx</code> (hoja <code>Detalle clientes</code>) y <code>skus_a_pedir…xlsx</code>. BigQuery: sell out y materiales.",
       "<code>Salidas\\&lt;mes&gt;\\HUANCAYO\\SEGUIMIENTO_VENDEDORES_HUANCAYO-&lt;fecha&gt;.xlsx</code> (RESUMEN, DETALLE, PARAMETROS).",
       "<code>MES_RETO = \"auto\"</code>; archivos por patrón del nombre.",
       "Si cambian los retos de Huancayo: <code>IMPULSO_CATEGORIAS</code>, <code>IMPULSO_MARCAS</code>, <code>ACEITES_MARCAS</code>, <code>MAPA_COLUMNAS</code>.") + \
    nb("Armar plantilla de Categorías Insuma", "armar_plantilla_insuma.py", "man",
       "Arma la plantilla de retos por categoría del mes a partir de la hoja <code>Retos Mix</code> del libro <code>Retos Insuma Puntos</code> de Comercial, heredando los SKU de la plantilla del mes anterior.",
       "<code>inputs\\insuma\\&lt;MES&gt;\\…Retos Insuma Puntos…xlsx</code> · plantilla de <code>BASE_MES</code> · <code>s4_material_fert_hawa</code>.",
       "<code>inputs\\insuma\\&lt;MES&gt;\\PlatntillaRetos_&lt;mes&gt;.xlsx</code> y <code>_mapeo_skus_retos.csv</code> (para revisar los SKU).",
       "—", "<b><code>MES</code>, <code>BASE_MES</code>, <code>MES_TEXTO</code> fijos</b>: cambiarlos cada mes. Revisar las listas de SKU (<code>RETOS</code>, <code>LIMPIA_TODO_4_2L</code>, <code>LAVAVAJILLAS</code>…).") + \
    nb("Looker de Categorías", "looker_categorias/00_subir_plantilla_a_bigquery.ipynb + consulta_diaria.sql", "param",
       "Sube la plantilla del mes a <code>acpe-dev-uc-sandbox-aa.loyalty_retos_categorias.stg_plantilla_retos</code> (histórico: reemplaza solo ese mes). El resto lo hace <code>consulta_diaria.sql</code> como consulta programada.",
       "La misma plantilla de Categorías.", "Tabla en BigQuery para el tablero de Looker.",
       "<code>MES</code> = último mes con plantilla.",
       "Subirla una vez al mes. Pendiente (según README): subir la plantilla de octubre y programar <code>consulta_diaria.sql</code>.") + """

<h2>Ya no corren</h2>
<p>En <code>archivo\\notebooks_fuera_de_uso\\</code>: <code>MedicionRetoMixTicket</code> (Aceites Primor, hasta octubre),
<code>SEGUIMIENTO_RETO_TICKET_TODAS_CIUDADES</code> (hasta octubre) y <code>MedicionRetoMixAlacena</code> (hasta noviembre). Para repetir esos meses
hay que copiarlos a la raíz y volver a agregarlos en <code>NOTEBOOKS</code> y <code>MESES_VALIDOS</code> del orquestador.</p>

<h2>Necesario para correrlo (otro usuario u otro equipo)</h2>
<ul><li>La carpeta de Iris sincronizada en su OneDrive (o <code>LOYALTY_IRIS</code>).</li>
<li>Acceso a BigQuery (<code>gcloud auth application-default login</code>) y al proyecto <code>acpe-dev-uc-sandbox-aa</code>.</li>
<li>Python con pandas, numpy, openpyxl, google-cloud-bigquery, pandas-gbq y jupyter_client.</li></ul>
"""

# =====================================================================================================
# SEGUIMIENTO OCTUBRE
# =====================================================================================================
octubre = LEYENDA + """
<div class="lead">Versión <b>de octubre 2026</b> del seguimiento diario (última actualización 20/10/2026). <b>Ya no se usa</b>: la reemplazó
<a href="../seguimiento%20diario%20retos/LEEME.html">seguimiento diario retos</a>. Se conserva como referencia de cómo se midió octubre.</div>
<div class="box warn"><h3>No correr desde aquí</h3>Varios notebooks apuntan con rutas fijas a <code>Documentos\\trabajos\\amenidades\\loyalty\\…</code> o a la carpeta compartida de Loyalty 2026, no a esta carpeta.
Las fechas y archivos de entrada están fijos en la celda <code>1. CONFIGURACION</code> de cada notebook (no hay <code>mes_reto.py</code>). Para repetir octubre, mejor usar el seguimiento nuevo con <code>MES_FORZADO = "2026-10"</code>.
Muchos Excel de <code>Salidas\\2026-10\\</code> están solo en la nube (no descargados).</div>
<h2>Notebooks</h2>
""" + "".join([
    nb("Reto Ticket Día a Día (por ciudad)", "SEGUIMIENTO_RETO_TICKET_TODAS_CIUDADES.ipynb", "hist", "Avance en soles contra el objetivo (Cajamarca, Huánuco).", "<code>IDS inscritos Reto.xlsx</code>", "<code>Outputs Seguimiento/&lt;CIUDAD&gt;/&lt;MES&gt;/</code> (carpeta compartida)", "<code>MES_RETO = \"auto\"</code>", "—"),
    nb("Reto Ticket Insuma (DEX)", "SEGUIMIENTO_RETO_TICKET_DEX.ipynb", "hist", "Avance de Fuerzadex y MBA contra su objetivo.", "<code>IDS inscritos Reto-Insuma.xlsx</code>", "Carpeta compartida", "<code>MES_RETO = \"auto\"</code>", "—"),
    nb("Reto Mix Ticket (Aceites Primor)", "MedicionRetoMixTicket.ipynb", "hist", "Soles de la marca del reto; metas S/50, 100 y 200.", "<code>ACEITES RETO OCT.xlsx</code>", "<code>Salidas/2026-10/SEGUIMIENTO_RETO_MIX_TICKET-&lt;fecha&gt;.xlsx</code>", "—", "—"),
    nb("Reto Mix Alacena", "MedicionRetoMixAlacena.ipynb", "hist", "Retos por producto: cantidad pedida en un solo pedido Día a Día.", "<code>BASE RETOS OCT - CAJAMARCA Y LIMA.xlsx</code>", "<code>Salidas/2026-10/RETO_MIX_ALACENA_FINAL-…</code> y por ciudad", "—", "—"),
    nb("Surtido", "MedicionRetoSurtido.ipynb", "hist", "Imperdonables y estratégicos contra la lista de cada cliente.", "<code>Plantilla DD PUNTOS FINAL - con0.xlsx</code>, <code>recomendaciones_sku_surtido_ideal.xlsx</code>", "<code>Salidas/2026-10/RETO_SURTIDO_FINAL-…</code>", "—", "—"),
    nb("Categorías Insuma", "Seguimiento_Categorias_actualizado (2).ipynb", "hist", "Efectividad de los retos por categoría de Insuma.", "Plantilla de retos, <code>Retos Ins_MTD_Oct.xlsx</code>", "<code>Efectividad_retos_insuma&lt;fecha&gt;.xlsx</code> / <code>Actualizacion_retos_insuma&lt;fecha&gt;.xlsx</code>", "—", "—"),
]) + "<p class='muted'>Detalle de reglas: <code>README.md</code> y <code>README_SEGUIMIENTO_RETO_TICKET.md</code> de esta carpeta.</p>"

# =====================================================================================================
# MEDICION INSUMA
# =====================================================================================================
medicion = LEYENDA + """
<div class="lead">Mide qué pasó con las compras de los clientes a los que <b>se les desconectó el descuento digital de Insuma en mayo 2026</b>
(grupo acción, 443 clientes) frente a clientes parecidos que siguieron con el descuento (control). Brecha (pp) = venta mes/baseline de la acción −
la del control; baseline = promedio dic-25 a may-26. Se corre <b>una vez al mes</b>, cuando cierra el mes anterior (acordado: el viernes).</div>
""" + nb("Exclusión descuento digital Insuma", "exclusion_insuma_baseline_nov26_sandbox (1).ipynb", "param",
         "Todo el cálculo: cohortes por grupo (Global, Salsas, Aceites), emparejamiento 3 controles por acción, brechas por vista A (misma DEX) y B (con Medina 0302 y Minali 0286), IC 95%, DiD, embudo y balance. Reescribe la hoja Resumen con <code>crear_resumen_pivots.py</code>.",
         "<code>inputs/EXCLUSIÓN DTO DIGITAL INSUMA PUNTOS 1.xlsx</code> · BigQuery: <code>cr_venta_cliente_dex_diario</code>, <code>cr_cliente_dex</code>, <code>cr_cliente_alicorp</code>, <code>s4_material_fert_hawa</code> (con caché en <code>cache/</code>).",
         "<code>outputs/resultado_brechas_baseline_hasta_AAAAMM.xlsx</code> y <code>outputs/base_calculo_brechas_baseline_hasta_AAAAMM.xlsx</code> (la que se comparte).",
         "Pares acción–control <b>congelados</b> de <code>referencia/corrida_202609</code> (no cambian mes a mes), caché de BigQuery, validación de que los meses ya reportados no cambian.",
         "Cada mes subir un mes en <b><code>MES_CIERRE</code></b> (hoy <code>\"2026-11\"</code>) y <b><code>MES_CIERRE_ANTERIOR</code></b> (hoy <code>\"2026-10\"</code>). Próxima corrida (cierre de diciembre): <code>\"2026-12\"</code> y <code>\"2026-11\"</code>.") + \
    nb("Hoja Resumen (tablas dinámicas)", "crear_resumen_pivots.py", "auto", "Arma la hoja <code>Resumen</code> del Excel base.", "El Excel base.", "La hoja Resumen.", "Lo llama el notebook.", "Nada.") + """
<h2>Revisar en cada corrida</h2>
<ol><li><b>Guardar y cerrar todos los Excel antes</b>: la última celda ejecuta <code>taskkill /F /IM EXCEL.EXE</code> y los cierra sin preguntar.</li>
<li>Sección 1: que no salga el AVISO de mes incompleto.</li>
<li>Sección 4.1: “Se usan los PARES ANTERIORES (congelados)”.</li>
<li>Sección 6.1: “OK: los meses ya reportados no cambian”.</li></ol>
<div class="box info"><h3>No lo genera el notebook</h3>El PPT <code>resumen_exclusion_insuma_hasta_AAAAMM.pptx</code> se actualiza a mano a partir del del mes anterior.</div>
<div class="box warn"><h3>Cuidados</h3><code>referencia/corrida_202609</code> no se borra (son los pares congelados). No usar Aceites PA (1 solo cliente acción).</div>
<p class="muted">Detalle completo en <code>README.md</code> de esta carpeta.</p>
"""

# =====================================================================================================
# GRUPOS ACCION Y CONTROL
# =====================================================================================================
G = "diadia/GA_GC _huancayo/"
grupos = LEYENDA + """
<div class="lead">Grupos <b>acción vs control</b> para medir el impacto de tener Día a Día en <b>MBA Huancayo (0284)</b>: acción = bodegas (BO) de MBA en la plantilla
Cliente-Perfecto de noviembre; control = BO de DEX del sur sin Día a Día en 3 escenarios (<b>DEXSUR</b> Cusco 0261 + Sicuani 0305, <b>MADEX</b> Tacna 0297 + Ilo 0298, <b>AMBAS</b>).
Emparejamiento con may–oct 2026; medición <b>noviembre 2026</b>. Es un análisis por etapas, no una corrida mensual. <code>insuma/</code> está vacía.</div>

<div class="box warn"><h3>Hay dos versiones del diseño y falta decidir la oficial</h3>
<ul><li><b>Original</b> (notebooks sin sufijo, salidas en <code>outputs/</code>): elegibles con compra ≥ 4 de 6 meses (categorías).</li>
<li><b><code>_frec2a6</code></b> (11/12, salidas en <code>outputs/frec_2a6/</code>): elegibles con 2 a 6 meses de compra y emparejados por la misma frecuencia. Con esta versión se armó la PPT <code>presentacion_equipo_comercial_diadia_huancayo_frec2a6*.pptx</code>.</li></ul>
El <code>README.md</code> de la carpeta todavía no menciona la versión <code>_frec2a6</code> ni <code>build_ppt_diadia_huancayo_frec2a6.py</code>.</div>

<h2>Orden de los notebooks</h2>
<p>Cada uno lee lo que deja el anterior en <code>outputs/</code> (o <code>outputs/frec_2a6/</code>). Los de la versión <code>_frec2a6</code> tienen el mismo papel.</p>
<table><tr><th>#</th><th>Notebook (y su variante _frec2a6)</th><th>Qué hace</th><th>Salida</th></tr>
<tr><td>1</td><td><code>matching_accion_control_diadia_huancayo</code></td><td>Primera versión: total con un solo control. <b>Obsoleto</b> frente al de escenarios.</td><td><code>grupos_accion_control_diadia_huancayo_*.xlsx</code></td></tr>
<tr><td>2</td><td><code>…_escenarios</code> · <code>…_escenarios_frec2a6</code></td><td>3 controles × total + 5 categorías (Aceites, Detergentes, Pastas, Galletas, Cereales): embudo, n mínimo, pares.</td><td><code>escenarios_n_minimo_paralelismo_diadia_huancayo.xlsx</code></td></tr>
<tr><td>3</td><td><code>…_escenarios_comparabilidad</code></td><td>4 pruebas de equivalencia: ¿acción y control son comparables en may–oct?</td><td><code>comparabilidad_ventana_diadia_huancayo.xlsx</code></td></tr>
<tr><td>4</td><td><code>…_iteracion_comparabilidad</code> · <code>…_frec2a6</code></td><td>Itera el emparejamiento (precio/kg, meses, volatilidad, SKU) hasta lograr grupos comparables y elige uno por control.</td><td><code>comparables_diadia_huancayo.xlsx</code> (hoja <code>pares</code>)</td></tr>
<tr><td>5</td><td><code>…_medibilidad</code> · <code>…_frec2a6</code></td><td>Mínimo de clientes por alcance y segmento (margen 5–10 %) y dónde sí se puede medir. Sin BigQuery.</td><td><code>medibilidad_minimo_clientes_diadia_huancayo.xlsx</code></td></tr>
<tr><td>6</td><td><code>…_escenarios_medicion_nov</code> · <code>…_frec2a6</code></td><td>Mide noviembre sobre los pares ya armados (no re-empareja): brecha, IC 95 % bootstrap, ANCOVA, banda de ruido.</td><td><code>medicion_escenarios_nov_diadia_huancayo_nov26_cierre.xlsx</code></td></tr>
<tr><td>—</td><td><code>build_ppt_diadia_huancayo_frec2a6.py</code></td><td>Arma la PPT del equipo comercial leyendo <code>outputs/frec_2a6/</code>. Uso: <code>python build_ppt_diadia_huancayo_frec2a6.py &lt;carpeta&gt; &lt;salida.pptx&gt;</code> (el Python 3.14 tiene python-pptx).</td><td><code>presentacion_equipo_comercial_*_frec2a6*.pptx</code></td></tr>
<tr><td>—</td><td><code>matching_accion_control_cunza (1)</code></td><td>Ejercicio aparte (clientes “cunza”); su input <code>clientes_cunza.xlsx</code> no está en la carpeta.</td><td>—</td></tr></table>

<h2>Qué está automatizado y qué cambiar</h2>
<table><tr><th>Tema</th><th>Cómo está</th></tr>
<tr><td>Último mes cerrado</td><td><span class="badge b-auto">Automático</span> <code>ULTIMO_CERRADO = hoy − 1 mes</code>.</td></tr>
<tr><td>Ventana de emparejamiento y mes medido</td><td><span class="badge b-man">Fijo</span> <code>BASELINE = may–oct 2026</code>, <code>MES_MEDICION = "2026-11"</code>, <code>SEG_PERIODO</code> y <code>PERIODO_INDEP = "2026-10-01"</code>. Para medir otro mes hay que cambiarlos (y decidir si se re-empareja).</td></tr>
<tr><td>Medición parcial</td><td><code>MEDIR_PARCIAL</code>: <code>True</code> mide el mes a la fecha (días 1..D); en el de medición _frec2a6 está en <code>True</code>, se apaga solo cuando el mes ya cerró.</td></tr>
<tr><td>BigQuery</td><td>Caché en <code>cache/</code> (parquet con hash de la query); <code>FORCE_REFRESH = True</code> para volver a bajar.</td></tr>
<tr><td>Inputs</td><td><code>base hyco alexis.xlsx</code> (~60 MB, tarda en abrir/sincronizar), <code>base_grupos_huancayo.xlsx</code> (estratos B1/B2/B3, solo para zoom), plantilla Cliente-Perfecto nov (universo acción).</td></tr></table>
<p class="muted">Otras carpetas: <code>sql/</code> (queries por cierre), <code>legacy/</code> (material que ya no se usa; ver <code>legacy/LEEME.txt</code>). Presentaciones: <code>presentacion_comparabilidad_diadia_huancayo.html</code> y las <code>presentacion_equipo_comercial_*.pptx</code>.</p>
<p class="muted">La medición de la exclusión del descuento Insuma está en <a href="../medicion%20insuma/LEEME.html">medicion insuma</a>.</p>
"""

# =====================================================================================================
# ANALISIS EXTRA
# =====================================================================================================
analisis = LEYENDA + """
<div class="lead">Análisis <b>puntuales</b> que apoyan a los retos. No son corridas mensuales fijas: cada subcarpeta responde una pregunta concreta.</div>
""" + nb("Comparativa Reto Ticket (estable / no estable)", "diadia/comparativa reto ticket/analisis_reto_ticket_estable_noestable.ipynb", "punt",
         "Cumplimiento del Reto Ticket Día a Día de noviembre 2026 por DEX × tipo de cliente (estable / no estable) y segmento; si más exigencia da menos cumplimiento; venta actual vs noviembre 2025; escenario de cierre. Corte al 26/11/2026.",
         "<code>BASE_3DEX_2026_11.xlsx</code> · los 3 Excel de seguimiento del 26/11 (Cajamarca, Huancayo, Huánuco) · <code>venta_nov2025_bq.csv</code> (se baja de BigQuery) · plantilla Cliente-Perfecto (<b>no está en la carpeta</b>).",
         "<code>analisis_reto_ticket_estable_noestable_2026-11-26.xlsx</code>, <code>foco_cierre_reto_ticket_2026-11-26.xlsx</code>, <code>reporte_reto_ticket_nov2026.html</code>.",
         "—", "Para repetirlo con otro mes habría que cambiar los archivos y la fecha de corte en el notebook.") + \
    nb("Metas de surtido ideal (v15, registrados)", "surtido/metas_surtido_ideal_v15_registrados.ipynb", "param",
       "Meta de surtido por cliente: <code>max(base + CIERRE × (p90 − base), piso p55)</code>, tope 100 %; y los SKU a pedir. Fuentes: <code>cr_surtido_ideal</code> (Fuerzadex, Minali, MBA) y <code>surtido_ideal_cia</code> (Rodríguez). v15 acepta también el registro de clientes sin reto.",
       "<code>Giro_y_DEX_clientes.xlsx</code> · <code>Registrados_sin_reto_Dic2026 (1).xlsx</code> (hoja <code>Sin reto</code>) · BigQuery.",
       "<code>metas_surtido_ideal_&lt;MES&gt;_….xlsx</code>, <code>recomendaciones_sku_surtido_ideal_&lt;MES&gt;_….xlsx</code>, <code>skus_a_pedir_surtido_ideal_&lt;MES&gt;_….xlsx</code>.",
       "Ventana de 3 meses, snapshot de cia y nombres de salida desde <code>MES_CIERRE</code>.",
       "<code>MES_CIERRE</code> (hoy <code>\"2026-11\"</code>) y <code>ARCHIVO_UNIVERSO</code>. El seguimiento de Surtido de diciembre lee un <code>skus_a_pedir_surtido_ideal_2026-11_final.xlsx</code>: por el nombre parece salir de aquí (por confirmar).") + \
    nb("Metas de surtido ideal (v14)", "surtido/metas_surtido_ideal_v14.ipynb", "hist",
       "Versión anterior de la v15 (universo = solo inscritos).", "—", "—", "—", "Usar la v15.") + """
<p class="muted">BigQuery: billing en <code>acpe-dev-uc-sandbox-aa</code>. Detalle en <code>README.md</code> de esta carpeta.</p>
"""

# =====================================================================================================
# PROYECTO RETO TICKET
# =====================================================================================================
proyecto = """
<div class="lead">Documentación del <b>proyecto de modelo de pronóstico del Reto Ticket</b>. <b>No hay notebooks ni nada automatizado</b> en esta carpeta.</div>
<table><tr><th>Carpeta</th><th>Contenido</th></tr>
<tr><td><code>1. Información</code></td><td><code>Gannt_Modelo_Pronostico_Ticket.xlsx</code> (cronograma)</td></tr>
<tr><td><code>2.Análisis</code></td><td>Vacía</td></tr>
<tr><td><code>3.Resultados</code></td><td><code>PPT_tecnica_modelo_LightGBM_20261202.pptx</code> (PPT técnica del modelo, 02/12/2026)</td></tr>
<tr><td><code>4. Implementacion</code></td><td>Vacía</td></tr></table>
<p class="muted">El modelo LightGBM en producción y el reto de ticket e impulso que lo usa están en <a href="../Creacion%20Retos/LEEME.html">Creacion Retos</a> → <code>diadia/Reto Ticket/RETO_TICKET_IMPULSO/</code>.</p>
"""

PAGINAS = {
    "Creacion Retos": ("Creación de retos Loyalty", "Qué hace cada notebook, qué está automatizado y qué cambiar cada mes.", creacion),
    "seguimiento diario retos": ("Seguimiento diario de retos", "Notebooks que miden cada día el avance de los retos · incluye el análisis de esta carpeta nueva.", seguimiento),
    "seguimiento diario retos(octubre)": ("Seguimiento diario de retos · octubre 2026 (histórico)", "Versión anterior, reemplazada.", octubre),
    "medicion insuma": ("Medición: exclusión del descuento digital Insuma", "Corrida mensual acción vs control.", medicion),
    "Grupos Accion y Control": ("Grupos acción y control", "Impacto de Día a Día en MBA Huancayo.", grupos),
    "Analisis extra": ("Análisis extra", "Análisis puntuales que apoyan a los retos.", analisis),
    "1. Proyecto_RetoTicket": ("Proyecto Reto Ticket (modelo de pronóstico)", "Documentación del proyecto.", proyecto),
}

for carpeta, (tit, sub, cuerpo) in PAGINAS.items():
    (ROOT / carpeta / "LEEME.html").write_text(pagina(tit, sub, cuerpo, 1), encoding="utf-8")

print("OK:", len(PAGINAS), "LEEME.html")
