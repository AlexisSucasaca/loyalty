"""PPT para el equipo comercial: cómo se armaron los grupos acción/control, la comparabilidad, el mínimo de clientes y noviembre. Lenguaje de negocio.
Cifras leídas de outputs/. Uso: python build_ppt_comercial.py <carpeta_proyecto> <salida.pptx>"""
import sys, pathlib
import db_dtypes
import pandas as pd, numpy as np
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR

PROJ, OUT = pathlib.Path(sys.argv[1]), sys.argv[2]
OUTD, OLD = PROJ / "outputs" / "frec_2a6", PROJ / "outputs"
def norm(s): return s.astype(str).str.replace(r"\.0$", "", regex=True).str.replace(r"\D", "", regex=True).str.zfill(10)

# ---------------- datos ----------------
esc_x = pd.ExcelFile(OUTD / "escenarios_n_minimo_paralelismo_diadia_huancayo.xlsx")
cx = pd.ExcelFile(OUTD / "comparables_diadia_huancayo.xlsx"); sel = cx.parse("seleccion"); it = cx.parse("iteracion")
mx = pd.ExcelFile(OUTD / "medibilidad_minimo_clientes_diadia_huancayo.xlsx"); mdb = mx.parse("medibilidad"); nmd = mx.parse("nmin_detalle"); embs = mx.parse("embudo_por_alcance").set_index("paso")
med = pd.ExcelFile(OUTD / "medicion_escenarios_nov_diadia_huancayo_nov26_cierre.xlsx").parse("resumen_global")
ESC = ["DEXSUR", "MADEX", "AMBAS"]; NOMBRE = {"DEXSUR": "Dexsur", "MADEX": "Madex", "AMBAS": "Ambas"}
SC = ["TOTAL", "Aceites", "Galletas", "Detergentes", "Cereales", "Pastas"]
paso_ini = [i for i in embs.index if i.startswith("En la plantilla")][0]; paso_comp = [i for i in embs.index if i.startswith("Compraron")][0]; paso_el = [i for i in embs.index if i.startswith("ELEGIBLES")][0]
N_ACC, N_ELEG = int(embs.loc[paso_ini, "TOTAL"]), int(embs.loc[paso_el, "TOTAL"])
S_ = lambda alc, e: sel[(sel.alcance == alc) & (sel.escenario == e)].iloc[0]
M_ = lambda alc, e: mdb[(mdb.alcance == alc) & (mdb.control == e)].iloc[0]
parT = {e: int(S_("TOTAL", e).pares) for e in ESC}
NMIN = int(M_("TOTAL", "DEXSUR")["n_min_5%"])
def R(alc, e): return med[(med.alcance == alc) & (med.escenario == e)].iloc[0]
def sig(alc, e): r = R(alc, e); return (r.ic95_lo > 0) or (r.ic95_hi < 0)
n0 = lambda v: f"{int(v):,}"

# frecuencia, comparación con el diseño anterior y efecto por frecuencia
cache = sorted([f for f in (PROJ / "cache").glob("panel_cliente_mes_*.parquet") if "categoria" not in f.name and "dias" not in f.name], key=lambda f: f.stat().st_mtime)[-1]
pan = pd.read_parquet(cache); pan["cod_cliente_dex"] = norm(pan.cod_cliente_dex); pan["periodo"] = pd.to_datetime(pan.periodo).dt.to_period("M"); pan["soles"] = pan.soles.astype(float)
M = pan.pivot_table(index="cod_cliente_dex", columns="periodo", values="soles", aggfunc="sum").fillna(0.0)
Mb, Mn = M[pd.period_range("2026-05", "2026-10", freq="M")].mean(axis=1), M[pd.Period("2026-11", freq="M")]
pares = cx.parse("pares", dtype={"cod_accion": str, "cod_control": str})
def brecha(g):
    a, c = norm(g.cod_accion), norm(g.cod_control)
    return 100 * (Mn.reindex(a).sum() / Mb.reindex(a).sum() - Mn.reindex(c).sum() / Mb.reindex(c).sum())
PT = {e: pares[(pares.alcance == "TOTAL") & (pares.escenario == e)] for e in ESC}
for e in ESC:                                  # control: el cálculo propio debe cuadrar con la medición
    assert abs(brecha(PT[e]) - float(med[(med.alcance == "TOTAL") & (med.escenario == e)].brecha_pp.iloc[0])) < 0.05, (e, brecha(PT[e]))
B6 = {e: brecha(PT[e][PT[e].frecuencia == "6 meses"]) for e in ESC}
pocos = PT["AMBAS"][PT["AMBAS"].frecuencia != "6 meses"]
PCT_POCOS = 100 * len(pocos) / len(PT["AMBAS"]); PCT_VENTA = 100 * Mb.reindex(norm(pocos.cod_accion)).sum() / Mb.reindex(norm(PT["AMBAS"].cod_accion)).sum()
ox = pd.ExcelFile(OLD / "comparables_diadia_huancayo.xlsx").parse("seleccion")
om = pd.ExcelFile(OLD / "medibilidad_minimo_clientes_diadia_huancayo.xlsx"); omd = om.parse("medibilidad"); oemb = om.parse("embudo_por_alcance").set_index("paso")
omed = pd.ExcelFile(OLD / "medicion_escenarios_nov_diadia_huancayo_nov26_cierre.xlsx").parse("resumen_global")
O_par = {e: int(ox[(ox.alcance == "TOTAL") & (ox.escenario == e)].pares.iloc[0]) for e in ESC}
O_br = {e: float(omed[(omed.alcance == "TOTAL") & (omed.escenario == e)].brecha_pp.iloc[0]) for e in ESC}
O_eleg = int(oemb.loc[[i for i in oemb.index if i.startswith("ELEGIBLES")][0], "TOTAL"]); O_nmed = int((omd.VEREDICTO == "MEDIBLE").sum())
N_MED = int((mdb.VEREDICTO == "MEDIBLE").sum())

# ---------------- estilo ----------------
def rgb(h): return RGBColor.from_string(h)
NAVY, AZ, NA, VE, RO, AM, MO = "1B2A4A", "2A78D6", "EB6834", "2E7D32", "C8372D", "A15C00", "7B61C4"
TX, TX2, TINT, LINE = "1F2933", "5B6773", "F3F6FA", "DDE3EA"
AZT, NAT, VET, ROT, AMT = "E6F0FB", "FDEEE6", "E8F3EA", "FDECEA", "FFF4E0"
COL = {"DEXSUR": AZ, "MADEX": NA, "AMBAS": VE}
FONT = "Calibri"
prs = Presentation(); prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5); BLANK = prs.slide_layouts[6]

def box(s, x, y, w, h, fill=None, line=None, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.08, name=None, lw=1.0):
    sh = s.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h)); sh.shadow.inherit = False
    if fill: sh.fill.solid(); sh.fill.fore_color.rgb = rgb(fill)
    else: sh.fill.background()
    if line: sh.line.color.rgb = rgb(line); sh.line.width = Pt(lw)
    else: sh.line.fill.background()
    if shape == MSO_SHAPE.ROUNDED_RECTANGLE: sh.adjustments[0] = radius
    if name: sh.name = name
    return sh

def text(s, x, y, w, h, runs, size=18, color=TX, bold=False, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, name=None, space_after=0):
    tb = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    if name: tb.name = name
    tf = tb.text_frame; tf.word_wrap = True; tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    paras = runs if isinstance(runs, list) else [runs]
    for i, para in enumerate(paras):
        pg = tf.paragraphs[0] if i == 0 else tf.add_paragraph(); pg.alignment = align; pg.space_after = Pt(space_after)
        for t, o in ([(para, {})] if isinstance(para, str) else para):
            r = pg.add_run(); r.text = t; f = r.font; f.name = FONT; f.size = Pt(o.get("size", size)); f.bold = o.get("bold", bold); f.color.rgb = rgb(o.get("color", color))
    return tb

nslide = [0]
def nueva(t=None, sub=None):
    s = prs.slides.add_slide(BLANK); nslide[0] += 1
    if t:
        text(s, 0.6, 0.38, 12.1, 0.8, t, size=31, bold=True, color=NAVY, name="Título")
        if sub: text(s, 0.6, 1.1, 12.1, 0.45, sub, size=17, color=TX2, name="Subtítulo")
        text(s, 0.6, 7.05, 9, 0.3, "Reto Día a Día · MBA Huancayo · noviembre 2026 (mes cerrado)", size=10, color=TX2, name="Pie")
        text(s, 12.0, 7.05, 0.8, 0.3, str(nslide[0]), size=10, color=TX2, align=PP_ALIGN.RIGHT, name="Número")
    return s

def notas(s, t): s.notes_slide.notes_text_frame.text = t

def tabla(s, x0, y0, cols, rows, W, h=0.42, size=14, fills=None, name="Tabla", bold_first=True, aligns=None):
    gt = s.shapes.add_table(len(rows) + 1, len(cols), Inches(x0), Inches(y0), Inches(sum(W)), Inches(h * (len(rows) + 1))); gt.name = name; tb = gt.table; tb.first_row = True; tb.horz_banding = False
    for j, w in enumerate(W): tb.columns[j].width = Inches(w)
    for i in range(len(rows) + 1):
        tb.rows[i].height = Inches(h)
        for j in range(len(cols)):
            cell = tb.cell(i, j); cell.vertical_anchor = MSO_ANCHOR.MIDDLE; cell.margin_left = cell.margin_right = Inches(0.08)
            cell.text = cols[j] if i == 0 else str(rows[i - 1][j]); pg = cell.text_frame.paragraphs[0]
            pg.alignment = PP_ALIGN.LEFT if j == 0 else (aligns[j] if aligns else PP_ALIGN.CENTER)
            rr = pg.runs[0]; rr.font.name = FONT; rr.font.size = Pt(size if i else size - 1)
            rr.font.bold = (i == 0) or (j == 0 and bold_first); rr.font.color.rgb = rgb("FFFFFF" if i == 0 else TX)
            f = NAVY if i == 0 else (fills[i - 1][j] if fills and fills[i - 1][j] else ("FFFFFF" if i % 2 else TINT)); cell.fill.solid(); cell.fill.fore_color.rgb = rgb(f)
    return gt

def tarjeta(s, x, y, w, h, head, body, fill=TINT, hc=NAVY, size=16, hsize=19):
    box(s, x, y, w, h, fill=fill); text(s, x + 0.22, y + 0.15, w - 0.44, 0.5, head, size=hsize, bold=True, color=hc)
    text(s, x + 0.22, y + 0.72, w - 0.44, h - 0.85, body, size=size, color=TX, space_after=6)

def numero(s, x, y, n, color=NAVY, d=0.55, size=20):
    box(s, x, y, d, d, fill=color, shape=MSO_SHAPE.OVAL); text(s, x, y, d, d, str(n), size=size, bold=True, color="FFFFFF", align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)

def forest(s, filas, x0, y0, w, fila_h, vmin, vmax, lab_w=2.6):
    "filas: [(etiqueta, brecha, lo, hi, color, seguro)]. Línea = rango probable; punto relleno = el rango no incluye 0."
    xa, xb = x0 + lab_w, x0 + w; px = lambda v: xa + (v - vmin) / (vmax - vmin) * (xb - xa)
    for v in range(int(np.ceil(vmin / 10) * 10), int(vmax) + 1, 10):
        box(s, px(v) - 0.005, y0 - 0.05, 0.01, fila_h * len(filas) + 0.1, fill="E6EAF0", shape=MSO_SHAPE.RECTANGLE)
        text(s, px(v) - 0.4, y0 + fila_h * len(filas) + 0.08, 0.8, 0.3, f"{v:+d}" if v else "0", size=12, color=TX2, align=PP_ALIGN.CENTER)
    box(s, px(0) - 0.015, y0 - 0.1, 0.03, fila_h * len(filas) + 0.2, fill=NAVY, shape=MSO_SHAPE.RECTANGLE)
    for i, (lab, b, lo, hi, col, sg) in enumerate(filas):
        yc = y0 + i * fila_h + fila_h / 2
        text(s, x0, yc - 0.2, lab_w - 0.2, 0.4, lab, size=15, bold=True, color=NAVY, align=PP_ALIGN.RIGHT, anchor=MSO_ANCHOR.MIDDLE)
        box(s, px(lo), yc - 0.025, max(px(hi) - px(lo), 0.02), 0.05, fill=col, shape=MSO_SHAPE.RECTANGLE)
        d = 0.2; box(s, px(b) - d / 2, yc - d / 2, d, d, fill=col if sg else "FFFFFF", line=col, shape=MSO_SHAPE.OVAL, lw=2)
        text(s, x0 + w + 0.15, yc - 0.2, 2.1, 0.4, [[(f"{b:+.1f}", {"bold": True, "color": col, "size": 15}), (f"  ({lo:+.1f} a {hi:+.1f})", {"size": 12, "color": TX2})]], anchor=MSO_ANCHOR.MIDDLE)

# ================= 1. Portada =================
s = prs.slides.add_slide(BLANK); nslide[0] += 1
box(s, 0, 0, 13.333, 7.5, fill=NAVY, shape=MSO_SHAPE.RECTANGLE)
text(s, 0.9, 1.7, 11.5, 0.5, "LOYALTY · DÍA A DÍA · MBA HUANCAYO", size=18, bold=True, color="9FB8E8")
text(s, 0.9, 2.3, 11.5, 1.5, "¿Funcionó el reto?", size=60, bold=True, color="FFFFFF")
text(s, 0.9, 3.9, 11.5, 1.0, "Cómo armamos los grupos de comparación, qué tan confiables son y qué pasó en noviembre", size=26, color="DBE6FF")
text(s, 0.9, 6.4, 11.5, 0.4, "Material para el equipo comercial · noviembre 2026 (mes cerrado)", size=16, color="9FB8E8")
notas(s, "Presentación para el equipo comercial (10 láminas). Explica el método sin jerga estadística; los detalles técnicos están en las notas de cada lámina.")

# ================= 2. Resumen =================
s = nueva("Lo esencial en cuatro mensajes", "Si solo tienes un minuto")
tarjeta(s, 0.6, 1.75, 5.95, 2.4, "1 · Pudimos armar grupos comparables", f"En el total, el grupo con reto y el grupo sin reto se parecen lo suficiente con los 3 controles (Dexsur, Madex y Ambas). Hay entre {min(parT.values()):,} y {max(parT.values()):,} parejas de clientes para comparar.", fill=VET, hc=VE)
tarjeta(s, 6.75, 1.75, 5.95, 2.4, "2 · En categorías, solo en parte", "Se pueden comparar Galletas (con Dexsur) y Detergentes (con Dexsur y con Ambas). En Aceites, Cereales y Pastas no logramos grupos parecidos, y ahí no se puede concluir nada.", fill=AMT, hc=AM)
tarjeta(s, 0.6, 4.3, 5.95, 2.5, "3 · Noviembre: sin ventaja en el total", f"Respecto de lo que ya compraban, los clientes con reto crecieron entre {min(abs(R('TOTAL',e).brecha_pp) for e in ESC):.1f} y {max(abs(R('TOTAL',e).brecha_pp) for e in ESC):.1f} puntos menos que los clientes sin reto (con Madex la diferencia no es segura). No vemos que el reto haya hecho comprar más.", fill=ROT, hc=RO)
tarjeta(s, 6.75, 4.3, 5.95, 2.5, "4 · Por categoría el resultado cambia", f"Galletas con Dexsur: {R('Galletas','DEXSUR').brecha_pp:+.0f} (dentro de la variación normal). Detergentes: {R('Detergentes','DEXSUR').brecha_pp:+.0f} (Dexsur) y {R('Detergentes','AMBAS').brecha_pp:+.0f} (Ambas), lo más marcado y en contra.", fill=TINT)
notas(s, "Brecha = diferencia de crecimiento (en puntos) entre clientes con reto y sin reto en noviembre, respecto del promedio mayo–octubre de cada grupo. Negativo = los clientes con reto crecieron menos.")

# ================= 3. La idea y los grupos =================
s = nueva("Dos grupos para comparar", "Para saber si el reto funcionó hay que mirar también a quienes no lo tuvieron")
tarjeta(s, 0.6, 1.75, 5.6, 2.45, "Grupo con reto (“acción”)", [f"{N_ACC:,} clientes BO de MBA Huancayo.", "Salen de la plantilla Cliente Perfecto con surtido de nov-26 (6,986 clientes de varias distribuidoras): usamos solo los de MBA."], fill=AZT, hc=AZ, size=15, hsize=20)
text(s, 6.2, 2.5, 0.9, 0.8, "vs", size=34, bold=True, color=NAVY, align=PP_ALIGN.CENTER)
tarjeta(s, 7.1, 1.75, 5.6, 2.45, "Grupo sin reto (“control”)", ["Clientes BO de otras distribuidoras que no tuvieron el reto:", "Dexsur (Cusco y Sicuani), Madex (Tacna e Ilo) o Ambas (las cuatro juntas)."], fill=NAT, hc=NA, size=15, hsize=20)
box(s, 0.6, 4.4, 12.1, 0.95, fill=TINT); text(s, 0.9, 4.4, 11.5, 0.95, [[("Diferencia en noviembre = ", {"bold": True}), ("cuánto más (o menos) creció el grupo con reto frente al grupo sin reto.", {})]], size=20, anchor=MSO_ANCHOR.MIDDLE)
tarjeta(s, 0.6, 5.5, 5.95, 1.4, "Si eran parecidos antes", "la diferencia se puede atribuir, en buena parte, al reto.", fill=VET, hc=VE, size=15, hsize=18)
tarjeta(s, 6.75, 5.5, 5.95, 1.4, "Si no eran parecidos", "la diferencia puede deberse a otra cosa. Por eso hay que demostrar el parecido, y por eso usamos 3 controles distintos.", fill=ROT, hc=RO, size=15, hsize=18)
notas(s, "Acción = BO de MBA (0284) en la plantilla de Cliente Perfecto. Control = BO de Dexsur (0261 Cusco, 0305 Sicuani), Madex (0297 Tacna, 0298 Ilo) o las cuatro juntas (Ambas), excluyendo clientes con reto. Medidas: venta en soles con IGV y kg, venta total sin filtro de tipo de venta. Los grupos se construyen con may–oct 2026 y se mide noviembre.")

# ================= 4. De 5,202 a las parejas =================
s = nueva("De 5,202 clientes a las parejas que se comparan", "Usamos clientes con al menos 2 meses de compra y les buscamos un “gemelo” sin reto")
W_ = 3.6; filas = [(N_ACC, AZ, f"{N_ACC:,}", "con reto (BO de MBA)"), (N_ELEG, AZ, f"{N_ELEG:,}", "elegibles"), (max(parT.values()), VE, f"{min(parT.values()):,}–{max(parT.values()):,}", "parejas")]
for i, (v, c, big, small) in enumerate(filas):
    y = 1.75 + i * 1.0; ancho = max(2.6, W_ * v / N_ACC)
    box(s, 0.6, y, ancho, 0.82, fill=c); text(s, 0.8, y, ancho - 0.2, 0.82, big, size=26, bold=True, color="FFFFFF", anchor=MSO_ANCHOR.MIDDLE)
    text(s, 0.6 + ancho + 0.15, y, 7.2 - (0.6 + ancho + 0.15), 0.82, small, size=15, color=TX, anchor=MSO_ANCHOR.MIDDLE)
text(s, 0.6, 4.9, 6.8, 2.05, [[("Elegible", {"bold": True, "color": NAVY}), (" = compra al menos 2 de los 6 meses de mayo a octubre (en el total y en cada categoría), tiene segmento transaccional válido y no es un valor atípico.", {})],
     [("Pareja", {"bold": True, "color": NAVY}), (" = un cliente con reto y un “gemelo” sin reto: mismo tipo de cliente, mismos meses con compra y compras parecidas (venta, kilos y productos). Un cliente de control se usa máximo 2 veces.", {})],
     [("Las parejas se arman por segmento, pero la comparación es siempre del grupo total.", {"bold": True, "color": AZ})]], size=14, space_after=7)
rows = [[("Total" if a == "TOTAL" else a), n0(embs.loc[paso_comp, a]), n0(embs.loc[paso_el, a])] for a in SC]
tabla(s, 7.7, 1.8, ["Alcance", "Compraron", "Elegibles"], rows, [2.0, 1.55, 1.45], h=0.5, size=15, name="Universo por alcance")
text(s, 7.7, 5.5, 5.0, 1.3, "Cada categoría parte de los mismos 5,202 clientes; cuántos la compran al menos 2 meses define su universo (elegibles).", size=14, color=TX2)
notas(s, "Embudo: plantilla ∩ MBA y GP=BO (5,202) → compraron → última sucursal MBA → segmento oct-26 válido → al menos 2 de 6 meses con compra (total y categorías) → venta y kg > 0 → sin outliers = elegibles. Matching 1:1 en bloques (segmento oct x independiente x perfecto x meses con compra), distancia ponderada, caliper, algoritmo húngaro, control máx. 2 usos, poda por balance.")

# ================= 5. Frecuencia =================
s = nueva("Cada cliente se compara con otro que compra igual de seguido", "Entran los que compran de 2 a 6 meses (may–oct) y la pareja debe tener el mismo número de meses con compra")
for i, m in enumerate(range(2, 7)):
    x = 0.6 + i * 2.45; box(s, x, 1.7, 2.3, 0.78, fill=AZT); text(s, x, 1.7, 2.3, 0.78, [[(f"{m} meses", {"bold": True, "color": AZ, "size": 18})], [(f"con reto ↔ sin reto: {m}", {"size": 11, "color": TX2})]], align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
text(s, 0.6, 2.75, 7.2, 0.35, "Parejas según meses con compra (control Ambas)", size=15, bold=True, color=NAVY)
PA = pares[pares.escenario == "AMBAS"]
rows = [[f"{m} meses"] + [n0(((PA.alcance == a) & (PA.frecuencia == f"{m} meses")).sum()) for a in SC] for m in range(2, 7)]
rows.append(["Suma"] + [n0((PA.alcance == a).sum()) for a in SC])
tabla(s, 0.6, 3.15, ["Frecuencia", "Total", "Aceites", "Galletas", "Deterg.", "Cereales", "Pastas"], rows, [1.35, 1.0, 1.0, 1.0, 1.0, 1.0, 0.85], h=0.4, size=13, name="Parejas por frecuencia")
text(s, 8.25, 2.75, 4.5, 0.35, "Qué cambia en el total", size=15, bold=True, color=NAVY)
rows = [["Elegibles", n0(O_eleg), n0(N_ELEG)]] + [[f"Parejas {NOMBRE[e]}", n0(O_par[e]), n0(parT[e])] for e in ESC] + [[f"Dif. nov. {NOMBRE[e]}", f"{O_br[e]:+.1f}", f"{float(R('TOTAL', e).brecha_pp):+.1f}"] for e in ESC] + [["Se pueden medir", f"{O_nmed} de 18", f"{N_MED} de 18"]]
tabla(s, 8.25, 3.15, ["Dato", "Antes", "Ahora"], rows, [2.1, 1.2, 1.2], h=0.31, size=12, name="Antes y ahora")
text(s, 8.25, 6.02, 4.5, 0.22, "Antes: total 6 de 6 meses; categorías 4 o más de 6.", size=11, color=TX2)
box(s, 0.6, 6.33, 12.1, 0.66, fill=AMT)
text(s, 0.8, 6.33, 11.7, 0.66, [[("Ojo: ", {"bold": True, "color": AM}), (f"en el total los de 2 a 5 meses son pocos ({PCT_POCOS:.0f}% de las parejas y {PCT_VENTA:.0f}% de la venta, con Ambas). Mirando solo los de 6 meses, Ambas también da {B6['AMBAS']:+.1f}: el cambio frente a {O_br['AMBAS']:+.1f} viene de rehacer las parejas, no de los clientes menos frecuentes.", {})]], size=13, anchor=MSO_ANCHOR.MIDDLE)
notas(s, "Antes: el total exigía 6 de 6 meses y las categorías al menos 4 de 6. Ahora: 2 a 6 en ambos, y el número de meses con compra (may–oct 2026) es un bloque exacto del matching, junto a segmento, independencia y cliente perfecto. Verificado en los 42,228 pares: ninguno mezcla frecuencias. 'Nov.' = brecha en puntos acción − control contra el baseline may–oct. Brecha solo con parejas de 6 meses: " + ", ".join(f"{NOMBRE[e]} {B6[e]:+.1f}" for e in ESC) + ". El grupo de 'antes' sigue disponible en la versión anterior de la presentación.")

# ================= 6. Las 4 pruebas y el resultado =================
s = nueva("Las 4 pruebas de parecido y su resultado", "Dentro de mayo–octubre 2026, con los totales de cada grupo. Se exige aprobar las 4")
pr_ = [("1 · Promedios", "¿Compran lo mismo en promedio (venta, kilos, productos y cada mes)?", "La diferencia es pequeña"), ("2 · Mes a mes", "¿Se separan los grupos en algún mes de may a oct?", "Ningún mes difiere más de ±6.5%"), ("3 · Forma", "¿Hay la misma proporción de clientes chicos, medianos y grandes?", "Las distribuciones casi coinciden"), ("4 · Prueba del modelo", "¿Un modelo puede adivinar a qué grupo pertenece un cliente?", "No puede: acierta casi como al azar")]
for i, (a, b, c) in enumerate(pr_):
    y = 1.8 + i * 1.12; box(s, 0.6, y, 6.0, 1.0, fill=TINT); numero(s, 0.75, y + 0.22, i + 1, d=0.55, size=18)
    text(s, 1.45, y + 0.05, 5.0, 0.35, a.split(" · ")[1], size=15, bold=True, color=NAVY); text(s, 1.45, y + 0.38, 5.05, 0.6, [[(b, {"size": 12}), (" → " + c, {"size": 12, "color": VE, "bold": True})]], color=TX)
x0, cw, ch, y0 = 8.0, 1.55, 0.55, 2.0
text(s, 6.9, 1.6, 5.8, 0.4, "¿Aprobaron las 4?", size=17, bold=True, color=NAVY)
for j, e in enumerate(ESC): text(s, x0 + j * cw, y0, cw - 0.1, 0.4, NOMBRE[e], size=14, bold=True, color=NAVY, align=PP_ALIGN.CENTER)
for i, a in enumerate(SC):
    y = y0 + 0.45 + i * (ch + 0.07); text(s, 6.9, y, 1.1, ch, "Total" if a == "TOTAL" else a, size=13, bold=True, color=NAVY, anchor=MSO_ANCHOR.MIDDLE)
    for j, e in enumerate(ESC):
        ok = bool(S_(a, e).COMPARABLES); pocas = ("tamaño" in M_(a, e).VEREDICTO); box(s, x0 + j * cw, y, cw - 0.1, ch, fill=VE if ok else (AM if pocas else RO)); text(s, x0 + j * cw, y, cw - 0.1, ch, "SÍ" if ok else ("NO *" if pocas else "NO"), size=16, bold=True, color="FFFFFF", align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
nmed = int((mdb.VEREDICTO == "MEDIBLE").sum()); n_samp = len(mx.parse("muestra_minima"))
text(s, 0.6, 6.4, 12.1, 0.6, [[(f"SÍ = comparables y con clientes suficientes: {nmed} de 18 se pueden medir. ", {"bold": True, "color": NAVY}), (f"En NO no se puede interpretar el resultado. Se mide con todas las parejas; no hace falta muestra (hay una de {n_samp:,} parejas si se prefiere).", {})]], size=12, color=TX2)
notas(s, "Equivalencia (TOST): IC90% de la diferencia estandarizada dentro de ±0.10 (15 variables); IC90% de la brecha mensual de venta dentro de ±6.5%; KS ≤ 0.05 y cuantiles p10–p90 dentro de 6.5%; AUC de clasificador logístico con validación cruzada agrupada ≤ 0.60 (flexible; 0.55 estricto). AUC total: " + ", ".join(f"{NOMBRE[e]} {S_('TOTAL', e).AUC:.2f}" for e in ESC) + " (umbral flexible 0.60; con el estricto 0.55 solo pasa Madex). Cobertura total: " + ", ".join(f"{NOMBRE[e]} {S_('TOTAL', e)['cobertura_%']:.0f}%" for e in ESC) + ".")

# ================= 7. Cuántos clientes se necesitan =================
s = nueva("¿Cuántos clientes se necesitan como mínimo?", "Como en una encuesta: no hace falta medir a todos, pero sí a suficientes")
rows = []
for a in SC:
    r0 = M_(a, "DEXSUR"); rows.append(["Total" if a == "TOTAL" else a, n0(r0.elegibles), n0(r0["n_min_5%"]), n0(r0["n_min_10%"]), "/".join(n0(M_(a, e).pares) for e in ESC)])
text(s, 0.6, 1.7, 6.0, 0.35, "Por alcance", size=15, bold=True, color=NAVY)
tabla(s, 0.6, 2.1, ["Alcance", "Elegibles", "Mín. 5%", "Mín. 10%", "Parejas D / M / A"], rows, [1.35, 0.95, 0.85, 0.95, 1.9], h=0.48, size=12, name="Mínimos por alcance")
text(s, 0.6, 5.6, 6.0, 1.3, [[("Mínimo ", {"bold": True, "color": NAVY}), ("= clientes por grupo para tener un margen de error de 5% (o 10%) con 95% de confianza, exigido en el grupo con reto y en el control. Tenemos muchas más parejas que el mínimo; Pastas es la más justa.", {})]], size=13)
rows, fills = [], []
for seg in ["TOTAL", "1 Oro+", "2 Oro", "3 Plata", "4 Bronce"]:
    r0 = nmd[(nmd.alcance == "TOTAL") & (nmd.control == "DEXSUR") & (nmd.segmento == seg)].iloc[0]; fila = [("Total" if seg == "TOTAL" else seg.split(" ", 1)[1]), n0(r0.elegibles), n0(r0["n_min_5%"])]; fl = [None] * 3
    for e in ESC:
        r_ = nmd[(nmd.alcance == "TOTAL") & (nmd.control == e) & (nmd.segmento == seg)].iloc[0]; ok = r_["¿alcanza (≤10%)?"] == "Sí"
        fila.append(f"sí, {r_['alcanza_con_margen_%']:.0f}%" if ok else "no"); fl.append(VET if ok else ROT)
    rows.append(fila); fills.append(fl)
text(s, 6.9, 1.7, 5.8, 0.35, "Total por segmento transaccional (¿alcanza con qué margen?)", size=15, bold=True, color=NAVY)
tabla(s, 6.9, 2.1, ["Segmento", "Elegibles", "Mín. 5%", "Dexsur", "Madex", "Ambas"], rows, [1.2, 1.0, 0.95, 0.9, 0.9, 0.9], h=0.48, size=12, fills=fills, name="Segmentos")
oro = nmd[(nmd.segmento == "1 Oro+") & (nmd["¿alcanza (≤10%)?"] == "Sí")]
oro_t = "; ".join(f"{('Total' if r_.alcance == 'TOTAL' else r_.alcance)} con {NOMBRE[r_.control]} ({r_['alcanza_con_margen_%']:.0f}%)" for _, r_ in oro.iterrows()) or "ninguno"
tarjeta(s, 6.9, 5.2, 5.8, 1.65, "Oro+", f"Son pocos ({n0(nmd[(nmd.alcance == 'TOTAL') & (nmd.control == 'DEXSUR') & (nmd.segmento == '1 Oro+')].elegibles.iloc[0])} elegibles). Solo se puede reportar por separado en: {oro_t}. Si no, se mide dentro del total.", fill=AMT, hc=AM, size=13, hsize=16)
notas(s, "n = N·Z²·p·q / (e²(N−1) + Z²·p·q), Z=1.96, p=q=0.5, N = elegibles. Se itera e = 5, 6, 7, 8, 9, 10%; 'sí, X%' = menor margen de la rejilla con el que acción y control (controles distintos) alcanzan el mínimo. Pares/controles por segmento (Dexsur, total): " + "; ".join(f"{r_.segmento} {int(r_.acción_pares)}/{int(r_.control_distintos)}" for r_ in nmd[(nmd.alcance == 'TOTAL') & (nmd.control == 'DEXSUR')].itertuples()) + ". La comparación de los grupos es siempre a nivel total; el detalle por segmento solo indica si hay clientes suficientes para reportarlo.")

# ================= 8. Mínimo por segmento en cada categoría =================
s = nueva("Mínimo de clientes por segmento, en cada categoría", "¿Hay clientes suficientes para reportar cada segmento dentro de cada categoría?")
CATS = ["Aceites", "Galletas", "Detergentes", "Cereales", "Pastas"]; SEGS = ["1 Oro+", "2 Oro", "3 Plata", "4 Bronce"]
def nd(a, e, sg): return nmd[(nmd.alcance == a) & (nmd.control == e) & (nmd.segmento == sg)].iloc[0]
text(s, 0.6, 1.65, 12.1, 0.35, "Elegibles del segmento / mínimo por grupo con margen de 5%", size=14, bold=True, color=NAVY)
rows = [[sg.split(" ", 1)[1]] + [f"{n0(nd(a, 'DEXSUR', sg).elegibles)} / {n0(nd(a, 'DEXSUR', sg)['n_min_5%'])}" for a in CATS] for sg in SEGS]
tabla(s, 0.6, 2.0, ["Segmento"] + CATS, rows, [1.6] + [2.1] * 5, h=0.4, size=13, name="Elegibles y mínimo por categoría")
text(s, 0.6, 4.05, 12.1, 0.35, "¿Alcanza? Margen con el que sí se alcanza: Dexsur / Madex / Ambas  (— = no alcanza ni con 10%)", size=14, bold=True, color=NAVY)
rows, fills = [], []
for sg in SEGS:
    fila, fl = [sg.split(" ", 1)[1]], [None]
    for a in CATS:
        vals = [nd(a, e, sg) for e in ESC]; oks = [v["¿alcanza (≤10%)?"] == "Sí" for v in vals]
        fila.append(" / ".join((f"{v['alcanza_con_margen_%']:.0f}%" if ok else "—") for v, ok in zip(vals, oks))); fl.append(VET if all(oks) else (AMT if any(oks) else ROT))
    rows.append(fila); fills.append(fl)
tabla(s, 0.6, 4.4, ["Segmento"] + CATS, rows, [1.6] + [2.1] * 5, h=0.4, size=13, fills=fills, name="Alcanza por categoría")
text(s, 0.6, 6.5, 12.1, 0.5, "Verde: alcanza con los 3 controles · Amarillo: solo con alguno · Rojo: con ninguno. Oro+ y Pastas son los casos débiles; Plata y Bronce alcanzan casi siempre y Oro con 5% a 9%.", size=12, color=TX2)
notas(s, "Cada celda del primer cuadro: clientes elegibles del segmento en esa categoría / mínimo por grupo al 5% de margen (fórmula de tamaño de muestra con universo finito, 95%, p=0.5). Segundo cuadro: menor margen de la rejilla 5–10% con el que acción (parejas) y control (controles distintos) alcanzan el mínimo, para Dexsur / Madex / Ambas. La comparación de los grupos es siempre a nivel total; el detalle por segmento solo indica si hay clientes suficientes para reportarlo. Detalle completo en la hoja nmin_detalle del Excel de medibilidad.")

# ================= 9. Noviembre =================
s = nueva("Noviembre: ¿creció más el grupo con reto?", "Puntos de diferencia frente al grupo sin reto, con su rango probable. Categorías: solo donde los grupos son comparables")
filas = [(f"Total · {NOMBRE[e]}", float(R("TOTAL", e).brecha_pp), float(R("TOTAL", e).ic95_lo), float(R("TOTAL", e).ic95_hi), COL[e], sig("TOTAL", e)) for e in ESC]
CAT_OK = [(a, e) for a in ["Aceites", "Galletas", "Detergentes", "Cereales", "Pastas"] for e in ESC if M_(a, e).VEREDICTO == "MEDIBLE"]
filas += [(f"{a} · {NOMBRE[e]}", float(R(a, e).brecha_pp), float(R(a, e).ic95_lo), float(R(a, e).ic95_hi), COL[e], sig(a, e)) for a, e in CAT_OK]
forest(s, filas, 0.6, 1.9, 7.2, 0.72, -30, 10, lab_w=2.3)
text(s, 2.9, 6.75, 3.2, 0.3, "◀ creció menos el grupo con reto", size=12, color=TX2); text(s, 5.0, 6.75, 2.8, 0.3, "creció más ▶", size=12, color=TX2, align=PP_ALIGN.RIGHT)
tarjeta(s, 10.0, 1.8, 2.75, 2.35, "Cómo leerlo", ["Línea = rango probable (95%).", "Punto relleno: el rango no incluye 0 (diferencia segura).", "Punto vacío: no se descarta que sea 0."], size=12, hsize=16)
tarjeta(s, 10.0, 4.3, 2.75, 2.5, "Conclusión", ["Total: no vemos que el reto haya hecho crecer más a los clientes.", "Con Dexsur y Ambas crecieron menos; con Madex no hay diferencia segura.", "Detergentes es lo más marcado y en contra."], fill=ROT, hc=RO, size=12, hsize=16)
notas(s, "Brecha de venta (pp) acción − control en noviembre cerrado contra el baseline may–oct, IC95% bootstrap agrupado por control. " + "; ".join(f"{a} {NOMBRE[e]} {R(a, e).brecha_pp:+.1f} ({R(a, e).ic95_lo:+.1f} a {R(a, e).ic95_hi:+.1f}; banda de ruido ±{R(a, e).banda_ruido_2de:.1f})" for a, e in [("TOTAL", e) for e in ESC] + CAT_OK) + ". Banda de ruido = variación normal entre distribuidoras en meses sin reto; en el total Dexsur y Ambas la superan por poco. Solo se muestran las categorías comparables.")

# ================= 9b. Brechas con Dexsur y con Madex =================
s = nueva("Brecha de noviembre con Dexsur y con Madex", "Cada distribuidora de control por separado: índice de venta de noviembre (may–oct = 100) y diferencia en puntos")
def fm(v): return f"{v:+.1f}".replace("-", "\u2212")
GRIS = "E9ECEF"
rows, fills = [], []
for a in SC:
    nom = "Total" if a == "TOTAL" else a
    fila, fl = [], [None]
    comp = {e: (M_(a, e).VEREDICTO == "MEDIBLE") for e in ("DEXSUR", "MADEX")}
    fila.append(nom + ("" if all(comp.values()) else " *"))
    for e in ("DEXSUR", "MADEX"):
        r = R(a, e)
        fila += [f"{r['indice_accion_%']:.0f}", f"{r['indice_control_%']:.0f}", f"{fm(r.brecha_pp)}  ({fm(r.ic95_lo)} a {fm(r.ic95_hi)})"]
        if not comp[e]: fc = GRIS
        elif r.ic95_hi < 0: fc = ROT
        elif r.ic95_lo > 0: fc = VET
        else: fc = None
        fl += [GRIS if not comp[e] else None, GRIS if not comp[e] else None, fc]
    rows.append(fila); fills.append(fl)
tabla(s, 0.6, 1.75, ["Segmento", "Dexsur: reto", "Dexsur: sin reto", "Dexsur: brecha (rango 95%)", "Madex: reto", "Madex: sin reto", "Madex: brecha (rango 95%)"], rows,
      [1.7, 1.25, 1.35, 2.7, 1.25, 1.35, 2.7], h=0.44, size=13, fills=fills, name="Brechas por control")
text(s, 0.6, 4.95, 12.1, 0.55, "Reto / sin reto = índice de venta de noviembre contra may–oct (100 = igual que antes). Brecha = reto − sin reto, en puntos. Rojo: el grupo con reto creció menos, con diferencia segura. Verde: creció más. Sin color: no se descarta que sea 0. Gris y *: los grupos no son comparables con ese control, solo referencia.", size=12, color=TX2)
tarjeta(s, 0.6, 5.6, 5.95, 1.3, "Con Dexsur", "Comparable en Total, Galletas y Detergentes. Total \u22125.9: el grupo con reto creció menos. Detergentes \u221215.0 es lo más marcado; Galletas queda dentro del ruido normal.", fill=TINT, hc=AZ, size=11, hsize=14)
tarjeta(s, 6.75, 5.6, 5.95, 1.3, "Con Madex", "Comparable solo en Total: \u22121.7, sin diferencia segura. Las categorías no son comparables con Madex; solo referencia.", fill=TINT, hc=NA, size=11, hsize=14)
notas(s, "Índice = venta de noviembre / promedio mensual del baseline may–oct × 100, por grupo; brecha = índice acción − índice control (pp). IC95% bootstrap agrupado por control. Pares: " + "; ".join(f"{('Total' if a == 'TOTAL' else a)} Dexsur {int(R(a, 'DEXSUR').pares)} / Madex {int(R(a, 'MADEX').pares)}" for a in SC) + ". Banda de ruido (variación normal entre distribuidoras, 2 desviaciones): " + "; ".join(f"{('Total' if a == 'TOTAL' else a)} Dexsur ±{R(a, 'DEXSUR').banda_ruido_2de:.1f} / Madex ±{R(a, 'MADEX').banda_ruido_2de:.1f}" for a in SC) + ". Comparable = veredicto MEDIBLE en el Excel de medibilidad (4 pruebas + mínimo de clientes). Solo el Total es comparable con ambos controles; con Dexsur también Galletas y Detergentes.")

# ================= 9a. Facturación, volumen y mix SKU: total, categorías y segmentos =================
MEDA = pd.ExcelFile(OUTD / "medicion_escenarios_nov_diadia_huancayo_nov26_cierre.xlsx").parse("medicion")
MEDA = MEDA[MEDA.referencia == "vs baseline 6m"]
MET = {"fact": "soles", "vol": "kg", "mix": "mix (N° SKU)"}
def GM(e, a, met, seg="GLOBAL"):
    d = MEDA[(MEDA.escenario == e) & (MEDA.alcance == a) & (MEDA.metrica == MET[met]) & (MEDA.segmento == seg)]
    return d.iloc[0] if len(d) else None
def _m(v, dec=1): return "0" if round(v, dec) == 0 else (f"{v:+,.{dec}f}").replace("-", "\u2212")
def fm_(r, met):
    if r is None: return "n/d"
    return _m(r.brecha_pp) + (" SKU" if met == "mix" else " pp")
def rel_(r):
    if r is None: return None
    return ROT if r.ic95_hi < 0 else (VET if r.ic95_lo > 0 else None)
def lect_(r): return "pérdida segura" if r.ic95_hi < 0 else ("ganancia segura" if r.ic95_lo > 0 else "sin diferencia segura")
NCAT = ["Aceites", "Galletas", "Detergentes", "Cereales", "Pastas"]; NSEG = ["1 Oro+", "2 Oro", "3 Plata", "4 Bronce"]
COLS3 = ["Segmento", "Dexsur: facturación", "Dexsur: volumen", "Dexsur: mix SKU", "Madex: facturación", "Madex: volumen", "Madex: mix SKU"]
def fila3(rotulo, a, seg, compl=None):
    fila, fl = [rotulo], [None]
    for e in ("DEXSUR", "MADEX"):
        ok = True if compl is None else (M_(a, e).VEREDICTO == "MEDIBLE")
        for met in ("fact", "vol", "mix"):
            r = GM(e, a, met, seg); fila.append(fm_(r, met))
            fl.append(GRIS if (r is None or not ok) else rel_(r))
    return fila, fl
LEY3 = "Facturación y volumen: puntos de diferencia (reto \u2212 sin reto) del índice de noviembre contra may\u2013oct. Mix SKU: diferencia en el cambio de SKU distintos por cliente (reto \u2212 sin reto). Rojo: el grupo con reto quedó por debajo, con rango seguro. Verde: por encima. Sin color: no se descarta 0. Gris y *: no comparable, solo referencia."

s = nueva("Facturación, volumen y mix SKU: total y categorías", "Brecha de noviembre contra may–oct, con Dexsur y Madex por separado")
rows, fills = [], []
for a in SC:
    comp_all = all(M_(a, e).VEREDICTO == "MEDIBLE" for e in ("DEXSUR", "MADEX"))
    f_, l_ = fila3(("Total" if a == "TOTAL" else a) + ("" if comp_all else " *"), a, "GLOBAL", compl=True)
    rows.append(f_); fills.append(l_)
tabla(s, 0.6, 1.75, ["Segmento"] + COLS3[1:], rows, [1.7] + [1.73] * 6, h=0.46, size=13, fills=fills, name="Tres métricas total y categorías")
text(s, 0.6, 5.0, 12.1, 0.6, LEY3, size=12, color=TX2)
def _tot(e):
    f, v, x = (GM(e, "TOTAL", k) for k in ("fact", "vol", "mix"))
    return f"Total: facturación {_m(f.brecha_pp)} pp ({lect_(f)}), volumen {_m(v.brecha_pp)} pp ({lect_(v)}), mix {_m(x.brecha_pp)} SKU ({lect_(x)})."
tarjeta(s, 0.6, 5.7, 5.95, 1.25, "Con Dexsur", _tot("DEXSUR"), fill=TINT, hc=AZ, size=11, hsize=14)
tarjeta(s, 6.75, 5.7, 5.95, 1.25, "Con Madex", _tot("MADEX"), fill=TINT, hc=NA, size=11, hsize=14)
notas(s, "Brecha = índice acción \u2212 índice control (pp) para facturación (soles con IGV) y volumen (kg); para mix SKU = \u0394 N° de SKU distintos con kg>0 por cliente de la acción \u2212 \u0394 del control (noviembre vs promedio mensual may\u2013oct). IC95% bootstrap agrupado por control. Rangos: " + "; ".join(f"{('Total' if a == 'TOTAL' else a)} {NOMBRE[e]} " + ", ".join(f"{k} {_m(GM(e, a, k).brecha_pp)} ({_m(GM(e, a, k).ic95_lo)} a {_m(GM(e, a, k).ic95_hi)})" for k in ("fact", "vol", "mix")) for a in SC for e in ("DEXSUR", "MADEX")) + ". Comparable = veredicto MEDIBLE.")

s = nueva("Por segmento transaccional: facturación, volumen y mix SKU", "Total del grupo abierto por segmento. Detalle exploratorio: la comparabilidad se probó a nivel total")
rows, fills = [], []
for sg in NSEG:
    f_, l_ = fila3(sg.split(" ", 1)[1], "TOTAL", sg); rows.append(f_); fills.append(l_)
tabla(s, 0.6, 1.75, ["Segmento"] + COLS3[1:], rows, [1.7] + [1.73] * 6, h=0.5, size=13, fills=fills, name="Tres métricas por segmento")
text(s, 0.6, 4.4, 12.1, 0.6, LEY3 + " n/d: menos de 50 pares.", size=12, color=TX2)
def _seg(e):
    b = [(sg, GM(e, "TOTAL", k, sg)) for sg in NSEG for k in ("fact",)]
    br = GM(e, "TOTAL", "fact", "4 Bronce"); bv = GM(e, "TOTAL", "vol", "4 Bronce"); bm = GM(e, "TOTAL", "mix", "4 Bronce")
    return f"Bronce (el segmento más grande): facturación {_m(br.brecha_pp)} pp ({lect_(br)}), volumen {_m(bv.brecha_pp)} pp ({lect_(bv)}), mix {_m(bm.brecha_pp)} SKU ({lect_(bm)})."
tarjeta(s, 0.6, 5.2, 5.95, 1.5, "Con Dexsur", _seg("DEXSUR"), fill=TINT, hc=AZ, size=11, hsize=14)
tarjeta(s, 6.75, 5.2, 5.95, 1.5, "Con Madex", _seg("MADEX") + " Madex no tiene Oro+ (menos de 50 pares).", fill=TINT, hc=NA, size=11, hsize=14)
notas(s, "Mismas métricas que la lámina anterior, cortadas por segmento transaccional (mínimo 50 pares por corte). Detalle \u2014 " + " | ".join(f"{NOMBRE[e]} {sg.split(' ', 1)[1]}: " + ", ".join(f"{k} {_m(GM(e, 'TOTAL', k, sg).brecha_pp)} ({_m(GM(e, 'TOTAL', k, sg).ic95_lo)} a {_m(GM(e, 'TOTAL', k, sg).ic95_hi)})" for k in ("fact", "vol", "mix")) for e in ("DEXSUR", "MADEX") for sg in NSEG if GM(e, "TOTAL", "fact", sg) is not None) + ".")

# ================= 9c. Brecha en soles con IGV (total y categorías) =================
MEDX = pd.ExcelFile(OUTD / "medicion_escenarios_nov_diadia_huancayo_nov26_cierre.xlsx").parse("medicion")
MEDX = MEDX[(MEDX.metrica == "soles") & (MEDX.referencia == "vs baseline 6m")]
def SOL(e, a, seg="GLOBAL"):
    d = MEDX[(MEDX.escenario == e) & (MEDX.alcance == a) & (MEDX.segmento == seg)]
    return d.iloc[0] if len(d) else None
def fs(v): return "0" if abs(v) < 0.5 else f"{v:+,.0f}".replace("-", "\u2212")
def fk(v): return f"{v / 1000:+,.1f}k".replace("-", "\u2212")
def relleno(r):
    if r is None: return None
    return ROT if r.inc_hi < 0 else (VET if r.inc_lo > 0 else None)
s = nueva("Brecha de noviembre en soles con IGV", "Venta del grupo con reto menos la que habría tenido creciendo como su control, con Dexsur y Madex por separado")
rows, fills = [], []
for a in SC:
    nom = "Total" if a == "TOTAL" else a
    comp = {e: (M_(a, e).VEREDICTO == "MEDIBLE") for e in ("DEXSUR", "MADEX")}
    fila, fl = [nom + ("" if all(comp.values()) else " *")], [None]
    for e in ("DEXSUR", "MADEX"):
        r = SOL(e, a)
        fila += [fs(r.incremental), f"{fk(r.inc_lo)} a {fk(r.inc_hi)}", fs(r.incremental / r.pares)]
        g = GRIS if not comp[e] else None
        fl += [g if g else relleno(r), g, g]
    rows.append(fila); fills.append(fl)
tabla(s, 0.6, 1.75, ["Segmento", "Dexsur: soles", "Dexsur: rango 95%", "Dexsur: por cliente", "Madex: soles", "Madex: rango 95%", "Madex: por cliente"], rows,
      [1.7, 1.45, 2.3, 1.3, 1.45, 2.3, 1.3], h=0.44, size=13, fills=fills, name="Soles por control")
text(s, 0.6, 4.95, 12.1, 0.55, "Soles con IGV de noviembre de los clientes pareados: venta del grupo con reto menos la que habría tenido creciendo como el control. Por cliente = soles entre pares. Rojo: pérdida segura (el rango no incluye 0). Verde: ganancia segura. Gris y *: los grupos no son comparables con ese control, solo referencia.", size=12, color=TX2)
t_ = {e: SOL(e, "TOTAL") for e in ESC}
tarjeta(s, 0.6, 5.6, 5.95, 1.3, "Con Dexsur", f"Total {fs(t_['DEXSUR'].incremental)} soles ({fs(t_['DEXSUR'].incremental / t_['DEXSUR'].pares)} por cliente), pérdida segura. Detergentes {fs(SOL('DEXSUR', 'Detergentes').incremental)}, cerca del 40% del total.", fill=TINT, hc=AZ, size=11, hsize=14)
tarjeta(s, 6.75, 5.6, 5.95, 1.3, "Con Madex", f"Total {fs(t_['MADEX'].incremental)} soles: el rango incluye 0, sin diferencia segura. Con Ambas el total es {fs(t_['AMBAS'].incremental)} (pérdida segura).", fill=TINT, hc=NA, size=11, hsize=14)
notas(s, "Incremental (soles con IGV, noviembre 2026) = venta real del grupo acción \u2212 venta que habría tenido si hubiera evolucionado como el control contra el baseline may\u2013oct; IC95% bootstrap agrupado por control. Fuente: hoja medicion del Excel de noviembre (métrica soles, referencia baseline 6m, segmento GLOBAL). Por cliente = incremental / pares. Pares: " + "; ".join(f"{('Total' if a == 'TOTAL' else a)} Dexsur {int(SOL('DEXSUR', a).pares)} / Madex {int(SOL('MADEX', a).pares)}" for a in SC) + ". Ambas (total): " + f"{fs(t_['AMBAS'].incremental)} ({fs(t_['AMBAS'].inc_lo)} a {fs(t_['AMBAS'].inc_hi)}). Comparable = veredicto MEDIBLE.")

# ================= 9d. Brecha en soles por segmento =================
s = nueva("Brecha en soles con IGV por segmento", "Dónde se concentra la diferencia de noviembre. Detalle exploratorio: la comparabilidad se probó solo a nivel total")
SEGS_ = ["1 Oro+", "2 Oro", "3 Plata", "4 Bronce"]
def celda(e, a, sg):
    r = SOL(e, a, sg)
    if r is None: return "n/d", GRIS
    return fs(r.incremental), relleno(r)
text(s, 0.6, 1.62, 5.9, 0.35, "Total, por segmento (soles)", size=15, bold=True, color=NAVY)
rows, fills = [], []
for sg in SEGS_:
    fila, fl = [sg.split(" ", 1)[1]], [None]
    for e in ESC:
        v, f_ = celda(e, "TOTAL", sg); fila.append(v); fl.append(f_)
    rows.append(fila); fills.append(fl)
tabla(s, 0.6, 2.0, ["Segmento", "Dexsur", "Madex", "Ambas"], rows, [1.4, 1.5, 1.5, 1.5], h=0.5, size=13, fills=fills, name="Total por segmento")
text(s, 6.9, 1.62, 5.8, 0.35, "Detergentes, por segmento (soles)", size=15, bold=True, color=NAVY)
rows, fills = [], []
for sg in SEGS_:
    fila, fl = [sg.split(" ", 1)[1]], [None]
    for e in ("DEXSUR", "AMBAS"):
        v, f_ = celda(e, "Detergentes", sg); fila.append(v); fl.append(f_)
    rows.append(fila); fills.append(fl)
tabla(s, 6.9, 2.0, ["Segmento", "Dexsur", "Ambas"], rows, [1.6, 2.1, 2.1], h=0.5, size=13, fills=fills, name="Detergentes por segmento")
text(s, 0.6, 4.65, 12.1, 0.55, "Rojo: pérdida segura (el rango de 95% no incluye 0). Verde: ganancia segura. Sin color: no se descarta que sea 0. Gris n/d: menos de 50 pares, no se reporta. Detergentes solo con Dexsur y Ambas, que son los controles comparables. Las demás categorías están en la lámina siguiente.", size=12, color=TX2)
bz = {e: SOL(e, "TOTAL", "4 Bronce") for e in ESC}
tarjeta(s, 0.6, 5.35, 5.95, 1.55, "Total", f"La caída se concentra en Bronce, el segmento más grande: {fs(bz['DEXSUR'].incremental)} con Dexsur y {fs(bz['AMBAS'].incremental)} con Ambas, ambas seguras (unos {fs(bz['DEXSUR'].incremental / bz['DEXSUR'].pares)} soles por cliente). Con Madex ningún segmento es seguro.", fill=TINT, hc=NAVY, size=11, hsize=14)
tarjeta(s, 6.75, 5.35, 5.95, 1.55, "Detergentes", f"La caída está en Oro ({fs(SOL('DEXSUR', 'Detergentes', '2 Oro').incremental)}) y Plata ({fs(SOL('DEXSUR', 'Detergentes', '3 Plata').incremental)}) con Dexsur, segura también con Ambas. Oro+ tiene pocos pares y no permite concluir.", fill=ROT, hc=RO, size=11, hsize=14)
def _lin(e, a):
    return "; ".join(f"{sg.split(' ', 1)[1]} {int(SOL(e, a, sg).pares)} pares, {fs(SOL(e, a, sg).incremental)} ({fs(SOL(e, a, sg).inc_lo)} a {fs(SOL(e, a, sg).inc_hi)}), {fs(SOL(e, a, sg).incremental / SOL(e, a, sg).pares)} por cliente" for sg in SEGS_ if SOL(e, a, sg) is not None)
notas(s, "Misma métrica que la lámina anterior (soles con IGV, baseline may\u2013oct) cortada por segmento transaccional, con al menos 50 pares por corte. Los segmentos no suman exactamente el total porque los cortes se estiman por separado. Detalle \u2014 " + " | ".join(f"Total {NOMBRE[e]}: {_lin(e, 'TOTAL')}" for e in ESC) + " | " + " | ".join(f"Detergentes {NOMBRE[e]}: {_lin(e, 'Detergentes')}" for e in ("DEXSUR", "AMBAS")) + ". La comparabilidad de los grupos se probó a nivel total; por segmento solo se verifica que haya clientes suficientes, por eso la lectura es exploratoria.")

# ================= 9e. Categorías por segmento transaccional =================
s = nueva("Categorías por segmento transaccional, en soles con IGV", "Brecha de noviembre de cada categoría por segmento. Detalle exploratorio: la comparabilidad se probó por categoría")
CATS_ = ["Aceites", "Galletas", "Detergentes", "Cereales", "Pastas"]
def tabla_cat(e, x0, titulo):
    text(s, x0, 1.62, 5.9, 0.35, titulo, size=15, bold=True, color=NAVY)
    rows, fills = [], []
    for a in CATS_:
        comp = M_(a, e).VEREDICTO == "MEDIBLE"
        fila, fl = [a + ("" if comp else " *")], [None]
        for sg in SEGS_:
            r = SOL(e, a, sg)
            if r is None: fila.append("n/d"); fl.append(GRIS)
            else: fila.append(fs(r.incremental)); fl.append(GRIS if not comp else relleno(r))
        rows.append(fila); fills.append(fl)
    tabla(s, x0, 2.0, ["Categoría", "Oro+", "Oro", "Plata", "Bronce"], rows, [1.7, 1.05, 1.05, 1.05, 1.05], h=0.5, size=13, fills=fills, name=f"Categorías por segmento {NOMBRE[e]}")
tabla_cat("DEXSUR", 0.6, "Dexsur (soles)"); tabla_cat("MADEX", 6.9, "Madex (soles)")
text(s, 0.6, 5.1, 12.1, 0.55, "Rojo: pérdida segura (el rango de 95% no incluye 0). Verde: ganancia segura. Sin color: no se descarta que sea 0. Gris n/d: menos de 50 pares. Gris y *: la categoría no es comparable con ese control, solo referencia. Con Dexsur son comparables Galletas y Detergentes; con Madex, ninguna categoría.", size=12, color=TX2)
d_ = lambda e, a, sg: fs(SOL(e, a, sg).incremental)
tarjeta(s, 0.6, 5.75, 5.95, 1.2, "Con Dexsur", f"Detergentes pierde de forma segura en Oro ({d_('DEXSUR', 'Detergentes', '2 Oro')}) y Plata ({d_('DEXSUR', 'Detergentes', '3 Plata')}). Galletas en Oro ({d_('DEXSUR', 'Galletas', '2 Oro')}) y Bronce ({d_('DEXSUR', 'Galletas', '4 Bronce')}), pérdidas seguras pero pequeñas.", fill=TINT, hc=AZ, size=11, hsize=14)
tarjeta(s, 6.75, 5.75, 5.95, 1.2, "Con Madex", f"Ninguna celda tiene rango seguro. Detergentes es negativo en los tres segmentos ({d_('MADEX', 'Detergentes', '2 Oro')}, {d_('MADEX', 'Detergentes', '3 Plata')}, {d_('MADEX', 'Detergentes', '4 Bronce')}), pero sin diferencia segura.", fill=TINT, hc=NA, size=11, hsize=14)
def _lc(e):
    return " | ".join(f"{a} {NOMBRE[e]}: " + "; ".join(f"{sg.split(' ', 1)[1]} {int(SOL(e, a, sg).pares)} pares, {fs(SOL(e, a, sg).incremental)} ({fs(SOL(e, a, sg).inc_lo)} a {fs(SOL(e, a, sg).inc_hi)})" for sg in SEGS_ if SOL(e, a, sg) is not None) for a in CATS_)
notas(s, "Misma métrica que las láminas anteriores (soles con IGV de noviembre 2026, baseline may\u2013oct, IC95% bootstrap agrupado por control), por categoría y segmento transaccional con al menos 50 pares. Aceites con Dexsur sube en Plata y Bronce, pero la categoría no es comparable con ese control. Detalle \u2014 " + _lc("DEXSUR") + " || " + _lc("MADEX") + ". Con Ambas, la categoría comparable es Detergentes (lámina anterior).")

# ================= 9f. Categorías por segmento: volumen (kg) y mix SKU =================
def tabla_catm(e, x0, met, titulo, fmt):
    text(s, x0, 1.62, 5.9, 0.35, titulo, size=15, bold=True, color=NAVY)
    rows, fills = [], []
    for a in NCAT:
        comp = M_(a, e).VEREDICTO == "MEDIBLE"
        fila, fl = [a + ("" if comp else " *")], [None]
        for sg in NSEG:
            r = GM(e, a, met, sg)
            if r is None: fila.append("n/d"); fl.append(GRIS)
            else:
                lo, hi = (r.inc_lo, r.inc_hi) if met == "vol" else (r.ic95_lo, r.ic95_hi)
                fila.append(fmt(r)); fl.append(GRIS if not comp else (ROT if hi < 0 else (VET if lo > 0 else None)))
        rows.append(fila); fills.append(fl)
    tabla(s, x0, 2.0, ["Categoría", "Oro+", "Oro", "Plata", "Bronce"], rows, [1.7, 1.05, 1.05, 1.05, 1.05], h=0.5, size=13, fills=fills, name=f"{titulo}")
def seguras(e, met):
    out = []
    for a in NCAT:
        if M_(a, e).VEREDICTO != "MEDIBLE": continue
        for sg in NSEG:
            r = GM(e, a, met, sg)
            if r is None: continue
            lo, hi = (r.inc_lo, r.inc_hi) if met == "vol" else (r.ic95_lo, r.ic95_hi)
            if hi < 0 or lo > 0: out.append(f"{a} {sg.split(' ', 1)[1]} ({fmtv(r, met)})")
    return out
def fmtv(r, met): return (_m(r.incremental, 0) + " kg") if met == "vol" else (_m(r.brecha_pp) + " SKU")
def _vol(r): return _m(r.incremental, 0)
def _mixf(r): return _m(r.brecha_pp)
for met, tit, fmt, unidad in (("vol", "Categorías por segmento: volumen (kg)", _vol, "kg"), ("mix", "Categorías por segmento: mix SKU", _mixf, "SKU")):
    sub = ("Brecha de noviembre en kg de cada categoría por segmento. Detalle exploratorio" if met == "vol" else "Brecha de mix: diferencia en el cambio de SKU distintos por cliente. Detalle exploratorio")
    s = nueva(tit, sub)
    tabla_catm("DEXSUR", 0.6, met, f"Dexsur ({unidad})", fmt); tabla_catm("MADEX", 6.9, met, f"Madex ({unidad})", fmt)
    text(s, 0.6, 5.1, 12.1, 0.55, "Rojo: el grupo con reto quedó por debajo, con rango seguro (95% sin incluir 0). Verde: por encima. Sin color: no se descarta 0. Gris n/d: menos de 50 pares. Gris y *: categoría no comparable con ese control, solo referencia. Con Dexsur son comparables Galletas y Detergentes; con Madex, ninguna.", size=12, color=TX2)
    sd = seguras("DEXSUR", met)
    tarjeta(s, 0.6, 5.75, 5.95, 1.2, "Con Dexsur", ("Celdas comparables con rango seguro: " + ", ".join(sd) + ".") if sd else "Ninguna celda comparable tiene rango seguro.", fill=TINT, hc=AZ, size=11, hsize=14)
    tarjeta(s, 6.75, 5.75, 5.95, 1.2, "Con Madex", "Ninguna categoría es comparable con Madex: las cifras son solo referencia.", fill=TINT, hc=NA, size=11, hsize=14)
    def _ln(e):
        return " | ".join(f"{a} {NOMBRE[e]}: " + "; ".join(f"{sg.split(' ', 1)[1]} {int(GM(e, a, met, sg).pares)} pares, {fmt(GM(e, a, met, sg))} ({_m(GM(e, a, met, sg).inc_lo if met == 'vol' else GM(e, a, met, sg).ic95_lo, 0 if met == 'vol' else 1)} a {_m(GM(e, a, met, sg).inc_hi if met == 'vol' else GM(e, a, met, sg).ic95_hi, 0 if met == 'vol' else 1)})" for sg in NSEG if GM(e, a, met, sg) is not None) for a in NCAT)
    notas(s, ("Volumen (kg) de noviembre 2026: kg de más o de menos del grupo con reto frente a lo que habría tenido creciendo como el control (baseline may\u2013oct). " if met == "vol" else "Mix SKU: \u0394 de SKU distintos con kg>0 por cliente (noviembre vs promedio may\u2013oct) del grupo con reto menos el del control. ") + "IC95% bootstrap agrupado por control, mínimo 50 pares por corte. Detalle \u2014 " + _ln("DEXSUR") + " || " + _ln("MADEX") + ".")

# ================= 9g. Nivel cliente: soles, kg y ticket =================
RC = pd.read_parquet(PROJ / "cache" / "medicion_nivel_cliente_nov26.parquet")
def GC(e, a, met, seg="GLOBAL"):
    d = RC[(RC.control == e) & (RC.alcance == a) & (RC.metrica == met) & (RC.segmento == seg)]
    return d.iloc[0] if len(d) else None
def relc(r):
    if r is None: return None
    return ROT if r.brecha_por_cliente_ic95_hi < 0 else (VET if r.brecha_por_cliente_ic95_lo > 0 else None)
def lectc(r): return "pérdida segura" if r.brecha_por_cliente_ic95_hi < 0 else ("ganancia segura" if r.brecha_por_cliente_ic95_lo > 0 else "sin diferencia segura")
def fc_(r): return "n/d" if r is None else _m(r.brecha_por_cliente)
UNI = {"soles": "S/ por cliente", "kg": "kg por cliente", "ticket": "S/ por pedido", "ped": "pedidos por cliente"}
LEYC = "Brecha por cliente = valor de noviembre del grupo con reto menos el que habría tenido creciendo como su control (contra el promedio mensual may\u2013oct). Ticket = soles netos entre pedidos con venta. Rojo: el grupo con reto quedó por debajo, con rango seguro. Verde: por encima. Sin color: no se descarta 0. Gris y *: no comparable, solo referencia."

# ---- A. Niveles por cliente, total del grupo
s = nueva("Resultados por cliente: soles, kg y ticket", "Total del grupo, promedio mensual por cliente. Noviembre contra el promedio mensual de may–oct")
def tabla_niv(e, y0, x0=0.6, titulo=None):
    text(s, x0, y0, 12.1, 0.32, titulo, size=15, bold=True, color=NAVY)
    rows, fills = [], []
    for met, nom, dec in (("soles", "Soles por cliente (S/)", 0), ("kg", "Kg por cliente", 1), ("ped", "Pedidos por cliente", 2), ("ticket", "Ticket (S/ por pedido)", 0)):
        r = GC(e, "TOTAL", met)
        rows.append([nom] + [f"{v:,.{dec}f}" for v in (r.reto_may_oct, r.reto_nov, r.control_may_oct, r.control_nov)] + [_m(r.brecha_por_cliente, 2 if met == "ped" else 1), f"{_m(r.brecha_por_cliente_ic95_lo, 2 if met == 'ped' else 1)} a {_m(r.brecha_por_cliente_ic95_hi, 2 if met == 'ped' else 1)}"])
        fills.append([None, None, None, None, None, relc(r), None])
    tabla(s, x0, y0 + 0.36, ["Métrica", "Reto may–oct", "Reto nov", "Sin reto may–oct", "Sin reto nov", "Brecha por cliente", "Rango 95%"], rows, [2.8, 1.5, 1.3, 1.7, 1.4, 1.8, 1.6], h=0.38, size=12, fills=fills, name=f"Niveles por cliente {NOMBRE[e]}")
tabla_niv("DEXSUR", 1.6, titulo=f"Con Dexsur ({int(GC('DEXSUR', 'TOTAL', 'soles').pares):,} pares)")
tabla_niv("MADEX", 4.0, titulo=f"Con Madex ({int(GC('MADEX', 'TOTAL', 'soles').pares):,} pares)")
text(s, 0.6, 6.64, 12.1, 0.4, "Brecha = noviembre del grupo con reto menos lo que habría tenido creciendo como el control. Rojo: pérdida segura (el rango no incluye 0); verde: ganancia segura. Ticket = soles netos entre pedidos con venta.", size=10, color=TX2)
notas(s, "Promedios mensuales por cliente de los pares (clientes sin compra cuentan 0). Reto/sin reto may\u2013oct = promedio mensual de may\u2013oct de cada grupo; nov = noviembre 2026 cerrado. Brecha por cliente = (nov reto) \u2212 (promedio may\u2013oct reto \u00d7 índice del control); para soles y kg es el incremental de la medición total dividido entre los pares. Ticket = soles netos (mismo criterio que facturación) / pedidos distintos con tip_venta='Venta' (id_pedido_venta), calculado sobre el total del grupo. IC95% bootstrap agrupado por control (1,000 remuestreos). Ambas: " + "; ".join(f"{met} {_m(GC('AMBAS', 'TOTAL', met).brecha_por_cliente, 2 if met == 'ped' else 1)} ({_m(GC('AMBAS', 'TOTAL', met).brecha_por_cliente_ic95_lo, 1)} a {_m(GC('AMBAS', 'TOTAL', met).brecha_por_cliente_ic95_hi, 1)})" for met in ("soles", "kg", "ped", "ticket")) + ".")

# ---- B. Total y categorías; C. Segmentos
COLSC = ["Segmento", "Dexsur: soles por cliente", "Dexsur: kg por cliente", "Dexsur: ticket", "Madex: soles por cliente", "Madex: kg por cliente", "Madex: ticket"]
def filac(rotulo, a, seg, compl=None):
    fila, fl = [rotulo], [None]
    for e in ("DEXSUR", "MADEX"):
        ok = True if compl is None else (M_(a, e).VEREDICTO == "MEDIBLE")
        for met in ("soles", "kg", "ticket"):
            r = GC(e, a, met, seg); fila.append(fc_(r)); fl.append(GRIS if (r is None or not ok) else relc(r))
    return fila, fl
s = nueva("Por cliente: soles, kg y ticket, total y categorías", "Brecha de noviembre por cliente (S/ por cliente, kg por cliente y S/ por pedido), con Dexsur y Madex por separado")
rows, fills = [], []
for a in SC:
    comp_all = all(M_(a, e).VEREDICTO == "MEDIBLE" for e in ("DEXSUR", "MADEX"))
    f_, l_ = filac(("Total" if a == "TOTAL" else a) + ("" if comp_all else " *"), a, "GLOBAL", compl=True); rows.append(f_); fills.append(l_)
tabla(s, 0.6, 1.75, COLSC, rows, [1.7] + [1.73] * 6, h=0.46, size=13, fills=fills, name="Por cliente total y categorías")
text(s, 0.6, 5.0, 12.1, 0.6, LEYC, size=12, color=TX2)
def _tc(e):
    f, k, tk = (GC(e, "TOTAL", m) for m in ("soles", "kg", "ticket"))
    return f"Total: {_m(f.brecha_por_cliente)} S/ por cliente ({lectc(f)}), {_m(k.brecha_por_cliente)} kg por cliente ({lectc(k)}), ticket {_m(tk.brecha_por_cliente)} S/ por pedido ({lectc(tk)})."
tarjeta(s, 0.6, 5.7, 5.95, 1.25, "Con Dexsur", _tc("DEXSUR"), fill=TINT, hc=AZ, size=11, hsize=14)
tarjeta(s, 6.75, 5.7, 5.95, 1.25, "Con Madex", _tc("MADEX"), fill=TINT, hc=NA, size=11, hsize=14)
notas(s, "Misma medición y pares que las láminas anteriores, expresada por cliente. Detalle \u2014 " + "; ".join(f"{('Total' if a == 'TOTAL' else a)} {NOMBRE[e]} " + ", ".join(f"{m} {_m(GC(e, a, m).brecha_por_cliente)} ({_m(GC(e, a, m).brecha_por_cliente_ic95_lo)} a {_m(GC(e, a, m).brecha_por_cliente_ic95_hi)})" for m in ("soles", "kg", "ticket")) for a in SC for e in ("DEXSUR", "MADEX")) + ". Comparable = veredicto MEDIBLE.")

s = nueva("Por cliente y por segmento: soles, kg y ticket", "Total del grupo abierto por segmento. Detalle exploratorio: la comparabilidad se probó a nivel total")
rows, fills = [], []
for sg in NSEG:
    f_, l_ = filac(sg.split(" ", 1)[1], "TOTAL", sg); rows.append(f_); fills.append(l_)
tabla(s, 0.6, 1.75, COLSC, rows, [1.7] + [1.73] * 6, h=0.5, size=13, fills=fills, name="Por cliente por segmento")
text(s, 0.6, 4.4, 12.1, 0.6, LEYC + " n/d: menos de 50 pares.", size=12, color=TX2)
def _sc(e):
    f, k, tk = (GC(e, "TOTAL", m, "4 Bronce") for m in ("soles", "kg", "ticket"))
    return f"Bronce (el segmento más grande): {_m(f.brecha_por_cliente)} S/ por cliente ({lectc(f)}), {_m(k.brecha_por_cliente)} kg ({lectc(k)}), ticket {_m(tk.brecha_por_cliente)} S/ por pedido ({lectc(tk)})."
tarjeta(s, 0.6, 5.2, 5.95, 1.5, "Con Dexsur", _sc("DEXSUR"), fill=TINT, hc=AZ, size=11, hsize=14)
tarjeta(s, 6.75, 5.2, 5.95, 1.5, "Con Madex", _sc("MADEX") + " Madex no tiene Oro+ (menos de 50 pares).", fill=TINT, hc=NA, size=11, hsize=14)
notas(s, "Detalle \u2014 " + " | ".join(f"{NOMBRE[e]} {sg.split(' ', 1)[1]} ({int(GC(e, 'TOTAL', 'soles', sg).pares)} pares): " + ", ".join(f"{m} {_m(GC(e, 'TOTAL', m, sg).brecha_por_cliente)} ({_m(GC(e, 'TOTAL', m, sg).brecha_por_cliente_ic95_lo)} a {_m(GC(e, 'TOTAL', m, sg).brecha_por_cliente_ic95_hi)})" for m in ("soles", "kg", "ticket")) for e in ("DEXSUR", "MADEX") for sg in NSEG if GC(e, "TOTAL", "soles", sg) is not None) + ".")

# ---- D. Categorías por segmento: soles por cliente, kg por cliente y ticket
for met, tit, unidad in (("soles", "Categorías por segmento: soles por cliente", "S/ por cliente"), ("kg", "Categorías por segmento: kg por cliente", "kg por cliente"), ("ticket", "Categorías por segmento: ticket", "S/ por pedido")):
    s = nueva(tit, f"Brecha de noviembre en {unidad} de cada categoría por segmento. Detalle exploratorio")
    for e, x0 in (("DEXSUR", 0.6), ("MADEX", 6.9)):
        text(s, x0, 1.62, 5.9, 0.35, f"{NOMBRE[e]} ({unidad})", size=15, bold=True, color=NAVY)
        rows, fills = [], []
        for a in NCAT:
            comp = M_(a, e).VEREDICTO == "MEDIBLE"
            fila, fl = [a + ("" if comp else " *")], [None]
            for sg in NSEG:
                r = GC(e, a, met, sg)
                fila.append(fc_(r)); fl.append(GRIS if (r is None or not comp) else relc(r))
            rows.append(fila); fills.append(fl)
        tabla(s, x0, 2.0, ["Categoría", "Oro+", "Oro", "Plata", "Bronce"], rows, [1.7, 1.05, 1.05, 1.05, 1.05], h=0.5, size=13, fills=fills, name=f"{tit} {NOMBRE[e]}")
    text(s, 0.6, 5.1, 12.1, 0.55, "Rojo: el grupo con reto quedó por debajo, con rango seguro (95% sin incluir 0). Verde: por encima. Sin color: no se descarta 0. Gris n/d: menos de 50 pares. Gris y *: categoría no comparable con ese control, solo referencia. Con Dexsur son comparables Galletas y Detergentes; con Madex, ninguna.", size=12, color=TX2)
    sd = [f"{a} {sg.split(' ', 1)[1]} ({_m(GC('DEXSUR', a, met, sg).brecha_por_cliente)})" for a in NCAT if M_(a, "DEXSUR").VEREDICTO == "MEDIBLE" for sg in NSEG if GC("DEXSUR", a, met, sg) is not None and (GC("DEXSUR", a, met, sg).seguro)]
    tarjeta(s, 0.6, 5.75, 5.95, 1.2, "Con Dexsur", ("Celdas comparables con rango seguro: " + ", ".join(sd) + ".") if sd else "Ninguna celda comparable tiene rango seguro.", fill=TINT, hc=AZ, size=11, hsize=14)
    tarjeta(s, 6.75, 5.75, 5.95, 1.2, "Con Madex", "Ninguna categoría es comparable con Madex: las cifras son solo referencia.", fill=TINT, hc=NA, size=11, hsize=14)
    notas(s, f"{unidad}: noviembre del grupo con reto menos lo que habría tenido creciendo como el control, por cliente pareado; IC95% bootstrap agrupado por control, mínimo 50 pares por corte. Detalle \u2014 " + " || ".join(" | ".join(f"{a} {NOMBRE[e]}: " + "; ".join(f"{sg.split(' ', 1)[1]} {int(GC(e, a, met, sg).pares)} pares, {_m(GC(e, a, met, sg).brecha_por_cliente)} ({_m(GC(e, a, met, sg).brecha_por_cliente_ic95_lo)} a {_m(GC(e, a, met, sg).brecha_por_cliente_ic95_hi)})" for sg in NSEG if GC(e, a, met, sg) is not None) for a in NCAT) for e in ("DEXSUR", "MADEX")) + ".")

# ================= 10. Cómo leerlo y qué sigue =================
s = nueva("Cómo leer estos resultados y qué sigue", "Lo que sí dicen, lo que no dicen y los próximos pasos")
tarjeta(s, 0.6, 1.75, 6.0, 1.65, "Sí dicen", "En may–oct los grupos se parecían en el total; en noviembre no se ve ventaja del reto en el total. En Detergentes el grupo con reto creció claramente menos.", fill=VET, hc=VE, size=13, hsize=17)
tarjeta(s, 0.6, 3.5, 6.0, 1.7, "Tener cuidado", f"El número cambia según cómo se arman las parejas: con Ambas pasó de " + f"{O_br['AMBAS']:+.1f} a {R('TOTAL','AMBAS').brecha_pp:+.1f}".replace("-", "−") + f" al rehacerlas. Leerlo como un rango, no como una cifra exacta. Se probaron 10 versiones de parejas con los mismos datos.", fill=AMT, hc=AM, size=13, hsize=17)
tarjeta(s, 0.6, 5.3, 6.0, 1.6, "No dicen", "Que los grupos habrían seguido igual sin el reto (es un supuesto razonable, no una prueba), ni nada sobre Aceites, Cereales y Pastas. Tampoco que “el reto fue malo”: solo que no vemos que haya ayudado.", fill=ROT, hc=RO, size=13, hsize=17)
text(s, 6.9, 1.7, 5.8, 0.4, "Próximos pasos", size=18, bold=True, color=NAVY)
pasos = [("Revisar Detergentes", "¿Hubo quiebres, promociones o cambios de surtido en noviembre?"), ("Entender qué cambió en MBA en 2025", "MBA venía creciendo más rápido que otras distribuidoras antes del reto."), ("Repetir con más meses", "Medir diciembre y validar con meses que no se usaron para armar los grupos.")]
for i, (a, b) in enumerate(pasos):
    y = 2.2 + i * 1.5; box(s, 6.9, y, 5.8, 1.35, fill=TINT); numero(s, 7.05, y + 0.38, i + 1, d=0.6, size=20)
    text(s, 7.85, y + 0.12, 4.7, 0.4, a, size=16, bold=True, color=NAVY); text(s, 7.85, y + 0.55, 4.7, 0.75, b, size=13, color=TX)
notas(s, "Glosario: Acción/grupo con reto = clientes de MBA que recibieron el reto. Control/grupo sin reto = clientes parecidos de otras distribuidoras. Elegibles = clientes que pasan los filtros de estabilidad. Pareja = un cliente con reto y un gemelo sin reto. Comparable = aprueban las 4 pruebas en may–oct. Brecha = cuánto más o menos creció el grupo con reto. Rango probable (95%) = intervalo con alta confianza de la diferencia real. Margen de error = imprecisión aceptada al medir (5–10%). La comparabilidad se demostró dentro de may–oct 2026; el test de tendencia previa a mayo no fue paralelo, por lo que el supuesto de evolución similar en noviembre no está probado. El umbral de AUC es flexible (0.60).")

prs.save(OUT); print("ok", len(prs.slides), "láminas")
