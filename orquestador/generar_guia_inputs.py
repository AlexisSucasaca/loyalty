# -*- coding: utf-8 -*-
"""Genera GUIA_INPUTS.html: guia visual de que cambiar antes de correr cada proceso
(que Excel dejar, en que carpeta exacta, con que hoja y columnas, y que linea de codigo cambiar).

Al generarse lee el valor ACTUAL de cada parametro y que archivos hay HOY en cada carpeta,
y marca cada paso como "listo" o "por cambiar" para el proximo mes.

Uso (desde cualquier carpeta):
    python orquestador/generar_guia_inputs.py

Si cambia un input o un parametro de algun notebook, se actualiza PROCESOS (abajo) y se vuelve a generar.
"""
import datetime
import html
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import catalogo  # noqa: E402
import motor  # noqa: E402

RAIZ = catalogo.RAIZ
HOY = datetime.date.today()
MESES = ["", "enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre",
         "octubre", "noviembre", "diciembre"]


def _mes(delta):
    """Mes de hoy + delta como 'AAAA-MM'."""
    y, m = HOY.year, HOY.month + delta
    while m > 12:
        y, m = y + 1, m - 12
    while m < 1:
        y, m = y - 1, m + 12
    return f"{y}-{m:02d}"


# =====================================================================================
# MES DE LOS RETOS QUE SE ESTAN ARMANDO (lo unico que se cambia aqui)
#   None = el mes siguiente a hoy. Cuando los retos de ese mes ya se enviaron, poner el siguiente.
#   22/12/2026: los retos de enero ya se enviaron -> se arman los de febrero.
#   Si queda en el pasado (<= mes actual), se usa solo el mes siguiente.
# =====================================================================================
MES_RETO_OBJETIVO = "2027-02"

MES_ACTUAL, MES_SIG = _mes(0), _mes(1)        # MES_SIG = mes que se va a SEGUIR (seguimiento / medicion)
MES_SIG_TXT = MESES[int(MES_SIG[5:])]
MES_ACTUAL_TXT = MESES[int(MES_ACTUAL[5:])]
RETO = MES_RETO_OBJETIVO if (MES_RETO_OBJETIVO and MES_RETO_OBJETIVO > MES_ACTUAL) else MES_SIG
RETO_TXT = MESES[int(RETO[5:])]
_ry, _rm = int(RETO[:4]), int(RETO[5:]) - 1
RETO_PREVIO = f"{_ry - (_rm == 0)}-{(_rm or 12):02d}"   # mes anterior al reto: cuando se arman Insuma, Marcas y Ticket/Impulso
RETO_PREVIO_TXT = MESES[int(RETO_PREVIO[5:])]


def _mes_menos(aaaamm):
    y, m = int(aaaamm[:4]), int(aaaamm[5:]) - 1
    return f"{y - (m == 0)}-{(m or 12):02d}"

e = html.escape


# ------------------------------------------------------------------ tipos de paso
def archivo(carpeta, patron, hoja="", columnas=(), que_es="", origen="", cuando="", lo_usa="", opcional=False, exacto=False, cada_mes=False):
    """Un Excel que hay que dejar en una carpeta. patron = parte del nombre (o el nombre exacto si exacto=True)."""
    return dict(tipo="archivo", carpeta=carpeta, patron=patron, hoja=hoja, columnas=list(columnas), que_es=que_es,
                origen=origen, cuando=cuando, lo_usa=lo_usa, opcional=opcional, exacto=exacto, cada_mes=cada_mes)


def codigo(archivo_, var, poner=None, regla="", cuando="", leer=None):
    """Una linea `var = valor` que hay que cambiar. poner = valor esperado para el proximo mes (None = depende).
    leer = regex propia para lineas que no son `VAR = ...` (grupo 1 = valor)."""
    return dict(tipo="codigo", archivo=archivo_, var=var, poner=poner, regla=regla, cuando=cuando, leer=leer)


def script(archivo_, que_hace):
    return dict(tipo="script", archivo=archivo_, que_hace=que_hace)


SEG = "seguimiento diario retos"
RT = "Creacion Retos/diadia/Reto Ticket/RETO_TICKET_IMPULSO"

PROCESOS = [
    dict(clave="seguimiento_diario", titulo="Seguimiento diario de retos", linea="Insuma y Día a Día",
         cuando=f"Antes del día 6 de {MES_SIG_TXT} (desde el día 6 se sigue el mes nuevo)",
         notebook=f"{SEG}/EJECUTAR_SEGUIMIENTOS_DIARIOS.ipynb",
         intro=(f"Cada mes se crea una carpeta nueva <b>{MES_SIG}</b> dentro de <code>inputs/diadia</code> y <code>inputs/insuma</code>. "
                "Los notebooks encuentran cada Excel por una parte del nombre (sin importar mayúsculas), así que el resto del nombre "
                "puede cambiar. La carpeta del mes anterior no se toca."),
         pasos=[
             archivo(f"{SEG}/inputs/diadia/{MES_SIG}", "Objetivos_3DEX",
                     hoja="Una hoja por ciudad: Huancayo, Cajamarca, Huánuco",
                     columnas=["Código cliente", "Ticket escala 1 (S/)", "Ticket escala 2 (S/)", "Imperdonables: SKUs a pedir",
                               "Estratégicos: SKUs a pedir", "Aceites core: meta de compra (S/)"],
                     que_es="Metas del mes por cliente: ticket, surtido y aceites core",
                     lo_usa="Reto Ticket escalas · Surtido · Conservas y Aceites", origen="Comercial"),
             archivo(f"{SEG}/inputs/diadia/{MES_SIG}", "skus_a_pedir",
                     hoja="Detalle SKUs y SKUs a Pedir",
                     columnas=["Cliente", "Tipo", "Ranking", "SKU", "Descripción", "Categoría"],
                     que_es="Lista de productos de surtido de cada cliente",
                     lo_usa="Surtido Día a Día", origen="Sale del Reto Surtido (outputs) / Comercial"),
             archivo(f"{SEG}/inputs/diadia/{MES_SIG}", "por_vendedor", hoja="Detalle clientes",
                     que_es="Metas de cada cliente por vendedor de Huancayo",
                     lo_usa="Retos por vendedor Huancayo", origen="Comercial"),
             archivo(f"{SEG}/inputs/insuma/{MES_SIG}", "Retos Insuma Puntos", hoja="Retos Ticket y Retos Mix",
                     columnas=["Código Cliente", "DEX", "Objetivo (S/)"],
                     que_es="Retos Insuma del mes: ticket por cliente (hoja Retos Ticket) y retos por categoría (hoja Retos Mix)",
                     lo_usa="Reto Ticket Insuma · plantilla de Categorías", origen="Comercial"),
             codigo(f"{SEG}/armar_plantilla_insuma.py", "MES", f'"{MES_SIG}"', "El mes nuevo"),
             codigo(f"{SEG}/armar_plantilla_insuma.py", "BASE_MES", f'"{MES_ACTUAL}"', "El mes anterior (de ahí hereda los SKU)"),
             codigo(f"{SEG}/armar_plantilla_insuma.py", "MES_TEXTO", f'"{MES_SIG_TXT}"', "Nombre del mes nuevo, en minúsculas"),
             script(f"{SEG}/armar_plantilla_insuma.py",
                    f"Correrlo después de dejar el Excel de Retos Insuma Puntos: crea PlatntillaRetos_{MES_SIG_TXT}.xlsx y "
                    "_mapeo_skus_retos.csv en la carpeta insuma del mes (revisar el CSV)."),
             codigo(f"{SEG}/MedicionRetoSurtido.ipynb", "TABLAS_SURTIDO_CIA_CONGELADAS", None,
                    f'Antes de fin de mes: agregar "{MES_ACTUAL}": "<copia de surtido_ideal_cia de {MES_ACTUAL_TXT}>". '
                    "Así el mes que termina no se mide con la lista nueva."),
             codigo(f"{SEG}/SEGUIMIENTO_RETO_TICKET_DEX.ipynb", "PERIODO_SEGMENTACION", None,
                    "El último periodo publicado de cr_segmentacion (AAAA-MM-01)."),
             codigo(f"{SEG}/Seguimiento_Categorias_actualizado (2).ipynb", "celda 5: WHERE periodo", None,
                    "El mismo periodo de segmentación que arriba.", leer=r"WHERE periodo\s*=\s*'([^']+)'"),
             codigo(f"{SEG}/mes_reto.py", "MES_FORZADO", "None",
                    'None = el mes cambia solo el día 6. Solo para repetir un mes: "AAAA-MM", y volver a None.'),
         ]),
    dict(clave="reto_surtido", titulo="Reto Surtido", linea="Día a Día", cuando=f"Reto de {RETO_TXT} · día hábil 1 de {RETO_TXT} (iteración el 2) · Alexis",
         notebook="Creacion Retos/diadia/Reto Surtido/metas_surtido_ideal_v14.ipynb",
         intro="Lee el universo de clientes solo de su carpeta <code>inputs/</code>. Todo lo demás sale de BigQuery.",
         pasos=[
             codigo("Creacion Retos/diadia/Reto Surtido/metas_surtido_ideal_v14.ipynb", "MES_RETO", f'"{RETO}"',
                    f"Mes del reto que se está armando ({RETO_TXT})"),
             archivo("Creacion Retos/diadia/Reto Surtido/inputs", "Giro_y_DEX_clientes.xlsx", hoja="Clientes",
                     columnas=["Codigo Cliente", "Nombre", "DEX", "Ciudad", "Giro"], exacto=True, opcional=True,
                     que_es="Universo de clientes del reto", cuando="Solo si llega un universo nuevo: reemplazarlo con el MISMO nombre"),
         ]),
    dict(clave="medicion_exclusion_insuma", titulo="Brechas desconexión Insuma (medición exclusión)", linea="Insuma",
         cuando=f"Día hábil 4 de {MES_SIG_TXT} · Diego", notebook="medicion insuma/exclusion_insuma_baseline_nov26_sandbox (1).ipynb",
         intro="Se sube un mes cada corrida. El Excel de la exclusión no cambia. <b>Al final cierra todos los Excel abiertos</b>: guardar antes.",
         pasos=[
             codigo("medicion insuma/exclusion_insuma_baseline_nov26_sandbox (1).ipynb", "MES_CIERRE", f'"{MES_ACTUAL}"',
                    f"El mes que acaba de cerrar (en {MES_SIG_TXT} se mide {MES_ACTUAL_TXT})"),
             codigo("medicion insuma/exclusion_insuma_baseline_nov26_sandbox (1).ipynb", "MES_CIERRE_ANTERIOR", f'"{_mes(-1)}"',
                    "El último mes ya reportado"),
             archivo("medicion insuma/inputs", "EXCLUSIÓN DTO DIGITAL INSUMA PUNTOS 1.xlsx", exacto=True, opcional=True,
                     que_es="Lista de los 443 clientes excluidos (acción)", cuando="No se cambia"),
         ]),
    dict(clave="retos_insuma", titulo="Retos loyalty Insuma (Ticket, Mix y Canasta)", linea="Insuma",
         cuando=f"Reto de {RETO_TXT} · día hábil 11 de {RETO_PREVIO_TXT} (iteración el 12) · Diego", notebook="Creacion Retos/insuma/config_retos.py",
         intro="Un solo archivo de configuración vale para los 5 notebooks de Insuma.",
         pasos=[
             codigo("Creacion Retos/insuma/config_retos.py", "MES_RETO", f'"{RETO}"', f"Mes del reto que se está armando ({RETO_TXT}); vale para los 5 notebooks"),
             archivo("Creacion Retos/insuma/00_inputs/inscritos", "Inscritos", columnas=["Código Cliente"],
                     que_es="Lista de inscritos de Insuma Puntos", origen="Comercial",
                     cuando="Si llega una lista nueva: dejarla aquí y poner su nombre y hoja abajo", opcional=True),
             codigo("Creacion Retos/insuma/config_retos.py", "ARCHIVO_INSCRITOS", None, "Nombre exacto del Excel de inscritos que se usa"),
             codigo("Creacion Retos/insuma/config_retos.py", "HOJA_INSCRITOS", None, "Hoja de ese Excel"),
         ]),
    dict(clave="reto_marcas", titulo="Retos mix aceite Cajamarca (Reto Marcas)", linea="Día a Día",
         cuando=f"Reto de {RETO_TXT} · día hábil 13 de {RETO_PREVIO_TXT} (iteración el 14) · Diego", notebook="Creacion Retos/diadia/Reto Marcas/Crear_Retos_DiaDia.ipynb",
         intro="Hoy solo Aceites. La historia llega hasta el mes anterior al reto: si ese mes no cerró, el notebook avisa [!].",
         pasos=[
             codigo("Creacion Retos/diadia/Reto Marcas/Crear_Retos_DiaDia.ipynb", "MES_RETO", f'"{RETO}"', f"Mes del reto que se está armando ({RETO_TXT})"),
             archivo("Creacion Retos/diadia", "AVANCE INDICADORES DIADIA + ADECCO.xlsx", hoja="USUARIOS",
                     columnas=["Código de cliente", "DEX", "Nombre", "Estatus"], exacto=True, cada_mes=True,
                     que_es="Clientes del reto (Activo y Preregistro de Rodríguez y MBA)",
                     cuando="Reemplazar con la versión del mes, MISMO nombre. También vale dentro de Reto Marcas/inputs/"),
             codigo("Creacion Retos/diadia/Reto Marcas/Crear_Retos_DiaDia.ipynb", "FACTOR_META", None, "Multiplica la meta (hoy se usa 3)"),
         ]),
    dict(clave="reto_ticket_impulso", titulo="Reto ticket total e impulso", linea="Día a Día",
         cuando=f"Reto de {RETO_TXT} · día hábil 20 de {RETO_PREVIO_TXT} (~día 28, iteración el 21) · Diego",
         notebook=f"{RT}/1_linea_base/Modelo_global_LightGBM_produccion.ipynb",
         intro=f"Se corre en el mes anterior al reto: el reto de {RETO_TXT} se corre en {RETO_PREVIO_TXT} (con {MESES[int(_mes_menos(RETO_PREVIO)[5:])]} cerrado). "
               "La fecha sale sola; lo que siempre se cambia es la lista de clientes.",
         pasos=[
             archivo(f"{RT}/entrada", "clientes_reto.xlsx", hoja="Carga (títulos en la fila 2)", columnas=["Código de cliente", "Mes Objetivo"],
                     exacto=True, cada_mes=True, que_es="Clientes del reto del mes", origen="Comercial",
                     cuando="SIEMPRE: reemplazar con la lista del mes, MISMO nombre. Nadie revisa que 'Mes Objetivo' sea el correcto"),
             codigo(f"{RT}/1_linea_base/Modelo_global_LightGBM_produccion.ipynb", "ULTIMO_CERRADO", "None",
                    'None = mes anterior a hoy. Solo si se corre en el mismo mes del reto: el mes de dos meses atrás ("AAAA-MM").'),
             codigo(f"{RT}/3_reto_impulso/1_TimesFM_impulso.ipynb", "ULTIMO_CERRADO", "None", "El mismo valor que en la línea base"),
             codigo(f"{RT}/1_linea_base/Modelo_global_LightGBM_produccion.ipynb", "DEX_INCLUIR", "None",
                    "None = todas las DEX. Lista de DEX solo para una prueba rápida"),
         ]),
]


# ------------------------------------------------------------------ lectura del estado actual
def leer_valor(p):
    ruta = os.path.join(RAIZ, p["archivo"])
    if p["leer"]:
        if not os.path.exists(ruta):
            return "(no existe el archivo)"
        import json
        texto = "\n".join("".join(c["source"]) for c in json.load(open(ruta, encoding="utf-8"))["cells"] if c["cell_type"] == "code")
        m = re.search(p["leer"], texto)
        return f"'{m.group(1)}'" if m else "(no encontrado)"
    return motor.valor_parametro(ruta, p["var"])


def estado_codigo(p, actual):
    if p["poner"] is None:
        if p["var"] == "TABLAS_SURTIDO_CIA_CONGELADAS":
            return ("ok", "ya tiene " + MES_ACTUAL) if f'"{MES_ACTUAL}"' in actual else ("cambiar", f"falta {MES_ACTUAL}")
        return ("revisar", "revisar")
    norm = lambda s: s.replace("'", '"').strip()  # noqa: E731
    return ("ok", "listo") if norm(actual) == norm(p["poner"]) else ("cambiar", "cambiar")


def estado_archivo(p):
    carpeta = os.path.join(RAIZ, p["carpeta"])
    if not os.path.isdir(carpeta):
        return ("cambiar" if not p["opcional"] else "revisar"), "la carpeta aún no existe", []
    nombres = [n for n in os.listdir(carpeta) if not n.startswith("~$") and n.lower() != "desktop.ini" and os.path.isfile(os.path.join(carpeta, n))]
    hallados = [n for n in nombres if (n == p["patron"] if p["exacto"] else p["patron"].lower() in n.lower())]
    if hallados:
        fechas = [datetime.date.fromtimestamp(os.path.getmtime(os.path.join(carpeta, n))) for n in hallados]
        desde = datetime.date(int(RETO_PREVIO[:4]), int(RETO_PREVIO[5:]), 1)   # se arma en el mes anterior al reto
        if p["cada_mes"] and max(fechas) < desde:
            return "cambiar", f"es de un reto anterior: reemplazar con la del reto de {RETO_TXT}", list(zip(hallados, fechas))
        return ("ok" if (p["opcional"] or len(hallados) == 1) else "cambiar",
                ("está" if len(hallados) == 1 else f"hay {len(hallados)}: dejar solo uno"),
                list(zip(hallados, fechas)))
    return ("revisar" if p["opcional"] else "cambiar"), "falta el archivo", []


# ------------------------------------------------------------------ HTML
ICONO = {"archivo": "📄", "codigo": "✏️", "script": "▶️"}
ESTADO_TXT = {"ok": "✓", "cambiar": "⚠", "revisar": "●"}


def ruta_chips(rel):
    partes = rel.replace("\\", "/").split("/")
    return '<span class="sep">›</span>'.join(f'<span class="chip">{e(x)}</span>' for x in partes)


def paso_html(n, p):
    if p["tipo"] == "archivo":
        est, txt, hallados = estado_archivo(p)
        nombre = p["patron"] if p["exacto"] else f"…{p['patron']}….xlsx"
        cols = "".join(f'<span class="col">{e(c)}</span>' for c in p["columnas"])
        hoy = ("".join(f'<div class="hoyarch">Hoy hay: <b>{e(a)}</b> <span class="mu">(modificado {f:%d/%m/%Y})</span></div>' for a, f in hallados)
               if hallados else f'<div class="hoyarch falta">Hoy: {e(txt)}</div>')
        meta = "".join(f'<div class="kv"><span>{k}</span>{v}</div>' for k, v in [
            ("Hoja", e(p["hoja"])), ("Qué es", e(p["que_es"])), ("Lo usa", e(p["lo_usa"])), ("Viene de", e(p["origen"])),
            ("Cuándo", e(p["cuando"]))] if v)
        regla = "" if p["exacto"] else '<div class="mu small">El nombre solo tiene que <b>contener</b> ese texto; el resto puede cambiar.</div>'
        cuerpo = f"""
<div class="donde"><span class="lbl">Carpeta</span><div class="ruta">{ruta_chips(p['carpeta'])}</div>
<button class="copiar" data-copy="{e(p['carpeta'])}">Copiar ruta</button></div>
<div class="donde"><span class="lbl">Archivo</span><div class="fname">{e(nombre)}</div></div>
{regla}{('<div class="cols"><span class="lbl">Columnas</span>' + cols + '</div>') if cols else ''}
<div class="kvs">{meta}</div>{hoy}"""
        titulo = "Dejar este Excel" + (" (solo si cambia)" if p["opcional"] else "")
    elif p["tipo"] == "codigo":
        actual = leer_valor(p)
        est, txt = estado_codigo(p, actual)
        var = p["var"]
        if est == "ok":
            linea = f'<span class="v">{e(var)}</span> = <span class="nuevo">{e(actual)}</span>'
        elif p["poner"] is not None:
            linea = (f'<span class="v">{e(var)}</span> = <span class="viejo">{e(actual)}</span>'
                     f'<span class="flecha">→</span><span class="nuevo">{e(p["poner"])}</span>')
        else:
            linea = f'<span class="v">{e(var)}</span> = <span class="actual">{e(actual)}</span>'
        cuerpo = f"""
<div class="donde"><span class="lbl">Archivo</span><div class="ruta">{ruta_chips(p['archivo'])}</div>
<a class="abrir" data-rel="{e(p['archivo'])}">Abrir en VS Code</a></div>
<div class="editor"><div class="tab">{e(p['archivo'].split('/')[-1])}</div><code>{linea}</code></div>
<div class="regla">{e(p['regla'])}</div>"""
        titulo = "Cambiar esta línea" if est != "ok" else "Línea (ya está bien)"
    else:
        est, txt = "revisar", "correr"
        cuerpo = f"""
<div class="donde"><span class="lbl">Script</span><div class="ruta">{ruta_chips(p['archivo'])}</div>
<button class="copiar" data-copy="{e(p['archivo'])}" data-cmd="1">Copiar comando</button></div>
<div class="regla">{e(p['que_hace'])}</div>"""
        titulo = "Correr este script"
    return (f'<div class="paso {p["tipo"]} e-{est}"><div class="num">{n}</div><div class="cuerpo">'
            f'<div class="ptit"><span class="ico">{ICONO[p["tipo"]]}</span>{titulo}<span class="est e-{est}">{ESTADO_TXT[est]} {e(txt)}</span></div>'
            f'{cuerpo}</div></div>'), est


def proceso_html(pr):
    pasos, estados = [], []
    for n, p in enumerate(pr["pasos"], 1):
        h, est = paso_html(n, p)
        pasos.append(h)
        estados.append(est)
    cuenta = {k: estados.count(k) for k in ("cambiar", "revisar", "ok")}
    lin = {"Insuma": "ins", "Día a Día": "dd"}.get(pr["linea"], "amb")
    html_ = (f'<section class="proc l-{lin}" id="{pr["clave"]}"><div class="phead"><div><h2>{e(pr["titulo"])}</h2>'
             f'<div class="when">🗓 {e(pr["cuando"])} · <span class="lin {lin}">{e(pr["linea"])}</span></div></div>'
             f'<a class="btn" data-rel="{e(pr["notebook"])}">Abrir notebook</a></div>'
             f'<p class="intro">{pr["intro"]}</p>{"".join(pasos)}</section>')
    return html_, cuenta


CSS = """
:root{--tx:#1f2328;--mu:#59636e;--bd:#d8dee4;--bg:#f6f8fa;--ac:#0b5cad;--ok:#1a7f37;--okb:#dafbe1;--wa:#9a6700;--wab:#fff8c5;
--rv:#57606a;--rvb:#eaeef2;--ins:#6f42c1;--insb:#f3edff;--dd:#bc4c00;--ddb:#fff1e5;--amb:#0b5cad;--ambb:#ddf4ff;--card:#fff}
*{box-sizing:border-box}
body{margin:0;font:15px/1.5 "Segoe UI",system-ui,Arial,sans-serif;color:var(--tx);background:var(--bg)}
.wrap{max-width:1080px;margin:0 auto;padding:0 20px}
header{background:linear-gradient(135deg,#0b5cad,#6f42c1);color:#fff;padding:28px 0 24px}
header h1{margin:0 0 4px;font-size:28px} header p{margin:0;opacity:.9}
header a{color:#fff}
.leyenda{display:flex;flex-wrap:wrap;gap:10px;margin:16px 0 0}
.leyenda span{background:rgba(255,255,255,.16);border-radius:999px;padding:3px 12px;font-size:13px}
.tiles{display:grid;grid-template-columns:repeat(auto-fill,minmax(160px,1fr));gap:10px;margin:20px 0}
.tile{background:var(--card);border:1px solid var(--bd);border-radius:12px;padding:12px 14px;text-decoration:none;color:var(--tx);border-top:4px solid var(--bd)}
.tile:hover{box-shadow:0 2px 8px rgba(0,0,0,.08)}
.tile b{display:block;font-size:14px;line-height:1.3;margin-bottom:6px}
.tile .d{font-size:12px;color:var(--mu)}
.tile .c{margin-top:6px;font-size:13px}
.tile.l-ins{border-top-color:var(--ins)} .tile.l-dd{border-top-color:var(--dd)} .tile.l-amb{border-top-color:var(--amb)}
.pill{display:inline-block;border-radius:999px;padding:0 8px;font-weight:600;font-size:12px;margin-right:4px}
.pill.cambiar{background:var(--wab);color:var(--wa)} .pill.ok{background:var(--okb);color:var(--ok)} .pill.revisar{background:var(--rvb);color:var(--rv)}
.proc{background:var(--card);border:1px solid var(--bd);border-radius:14px;padding:18px 20px;margin:22px 0;border-left:6px solid var(--bd)}
.proc.l-ins{border-left-color:var(--ins)} .proc.l-dd{border-left-color:var(--dd)} .proc.l-amb{border-left-color:var(--amb)}
.phead{display:flex;justify-content:space-between;gap:12px;align-items:flex-start;flex-wrap:wrap}
.phead h2{margin:0;font-size:21px}
.when{color:var(--mu);font-size:14px;margin-top:2px}
.lin{font-weight:600;border-radius:999px;padding:0 8px;font-size:12px}
.lin.ins{background:var(--insb);color:var(--ins)} .lin.dd{background:var(--ddb);color:var(--dd)} .lin.amb{background:var(--ambb);color:var(--amb)}
.btn{background:var(--ac);color:#fff;text-decoration:none;border-radius:8px;padding:7px 14px;font-weight:600;font-size:14px;white-space:nowrap}
.intro{margin:10px 0 6px;color:var(--tx)}
.paso{display:flex;gap:14px;border:1px solid var(--bd);border-radius:12px;padding:12px 14px;margin:10px 0;background:#fff}
.paso.e-cambiar{border-color:#d4a72c;background:#fffdf3} .paso.e-ok{opacity:.8}
.num{flex:0 0 32px;height:32px;border-radius:50%;background:var(--tx);color:#fff;font-weight:700;display:flex;align-items:center;justify-content:center}
.paso.e-cambiar .num{background:#bf8700} .paso.e-ok .num{background:var(--ok)}
.cuerpo{flex:1;min-width:0}
.ptit{font-weight:700;font-size:16px;display:flex;align-items:center;gap:8px;flex-wrap:wrap;margin-bottom:6px}
.ico{font-size:18px}
.est{margin-left:auto;font-size:12px;font-weight:700;border-radius:999px;padding:2px 10px}
.est.e-cambiar{background:var(--wab);color:var(--wa)} .est.e-ok{background:var(--okb);color:var(--ok)} .est.e-revisar{background:var(--rvb);color:var(--rv)}
.donde{display:flex;align-items:center;gap:8px;flex-wrap:wrap;margin:5px 0}
.lbl{font-size:11px;text-transform:uppercase;letter-spacing:.05em;color:var(--mu);width:64px;flex:0 0 64px}
.ruta{display:flex;flex-wrap:wrap;align-items:center;gap:2px;min-width:0}
.chip{background:var(--bg);border:1px solid var(--bd);border-radius:6px;padding:1px 7px;font-family:Consolas,monospace;font-size:13px}
.sep{color:var(--mu);padding:0 2px}
.fname{font-family:Consolas,monospace;font-weight:700;font-size:15px;background:#ddf4ff;color:#0b5cad;border-radius:6px;padding:2px 10px;word-break:break-all}
.copiar,.abrir{font:inherit;font-size:12px;border:1px solid var(--bd);background:#fff;border-radius:6px;padding:2px 10px;cursor:pointer;color:var(--ac);text-decoration:none}
.copiar:hover,.abrir:hover{background:var(--bg)} .copiar.hecho{color:var(--ok);border-color:var(--ok)}
.cols{display:flex;flex-wrap:wrap;gap:5px;align-items:center;margin:6px 0}
.col{background:#fff8c5;border:1px solid #eac54f;border-radius:5px;padding:0 7px;font-size:12.5px}
.kvs{display:grid;grid-template-columns:1fr 1fr;gap:2px 18px;margin:6px 0;font-size:14px}
.kv span{display:inline-block;color:var(--mu);font-size:12px;text-transform:uppercase;letter-spacing:.04em;margin-right:6px}
.hoyarch{font-size:13.5px;margin-top:4px;color:var(--ok)} .hoyarch.falta{color:var(--wa);font-weight:600}
.editor{background:#0d1117;border-radius:8px;overflow:hidden;margin:6px 0;max-width:100%}
.editor .tab{background:#161b22;color:#8b949e;font-size:12px;padding:4px 12px;font-family:Consolas,monospace}
.editor code{display:block;padding:10px 14px;font:14px Consolas,monospace;color:#e6edf3;white-space:pre-wrap;word-break:break-all}
.editor .v{color:#79c0ff} .editor .viejo{color:#ff7b72;text-decoration:line-through} .editor .nuevo{color:#7ee787;font-weight:700}
.editor .actual{color:#ffa657} .editor .flecha{color:#8b949e;padding:0 10px}
.regla{font-size:14px;color:var(--tx)}
.mu{color:var(--mu)} .small{font-size:12.5px}
footer{color:var(--mu);font-size:12px;padding:20px 0 40px}
@media (max-width:640px){.kvs{grid-template-columns:1fr}.lbl{width:auto;flex:0 0 100%}}
"""

JS = r"""
(function () {
  var base = location.protocol === 'file:' ? decodeURI(location.pathname).replace(/[^\/]*$/, '') : null;
  document.querySelectorAll('[data-rel]').forEach(function (a) {
    var rel = a.getAttribute('data-rel');
    a.href = base ? 'vscode://file' + encodeURI(base + rel).replace(/#/g, '%23') : encodeURI(rel);
  });
  function win(rel) { return ((base || '').replace(/^\//, '') + rel).replace(/\//g, '\\'); }
  function copiar(t, b) {
    var ok = function () { var o = b.textContent; b.textContent = '¡Copiado!'; b.classList.add('hecho'); setTimeout(function () { b.textContent = o; b.classList.remove('hecho'); }, 1500); };
    if (navigator.clipboard) { navigator.clipboard.writeText(t).then(ok, function () { fallback(t); ok(); }); } else { fallback(t); ok(); }
  }
  function fallback(t) { var x = document.createElement('textarea'); x.value = t; document.body.appendChild(x); x.select(); try { document.execCommand('copy'); } catch (err) {} x.remove(); }
  document.querySelectorAll('.copiar').forEach(function (b) {
    b.addEventListener('click', function () {
      var v = b.getAttribute('data-copy');
      copiar(b.getAttribute('data-cmd') ? 'python "' + win(v) + '"' : win(v), b);
    });
  });
})();
"""


def guia():
    secciones, tiles = [], []
    total = {"cambiar": 0, "revisar": 0, "ok": 0}
    for pr in PROCESOS:
        h, c = proceso_html(pr)
        secciones.append(h)
        for k in total:
            total[k] += c[k]
        lin = {"Insuma": "ins", "Día a Día": "dd"}.get(pr["linea"], "amb")
        pills = "".join(f'<span class="pill {k}">{ESTADO_TXT[k]} {c[k]}</span>' for k in ("cambiar", "revisar", "ok") if c[k])
        tiles.append(f'<a class="tile l-{lin}" href="#{pr["clave"]}"><b>{e(pr["titulo"])}</b><div class="d">{e(pr["cuando"])}</div>'
                     f'<div class="c">{pills}</div></a>')
    return f"""<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Qué cambiar antes de correr</title><style>{CSS}</style></head><body>
<header><div class="wrap"><h1>Qué cambiar antes de correr</h1>
<p>Para cada proceso de Loyalty: qué Excel dejar, en qué carpeta exacta, con qué hoja y columnas, y qué línea de código cambiar.
<br>Retos que se están armando: <b>{RETO_TXT} {RETO[:4]}</b> · Seguimiento y medición: <b>{MES_SIG_TXT} {MES_SIG[:4]}</b>. <a href="PORTAL_LOYALTY.html">← Portal</a></p>
<div class="leyenda"><span>📄 Excel a dejar</span><span>✏️ Línea de código</span><span>▶️ Script a correr</span>
<span>⚠ por cambiar: {total['cambiar']}</span><span>● revisar: {total['revisar']}</span><span>✓ listo: {total['ok']}</span></div></div></header>
<main class="wrap">
<div class="tiles">{''.join(tiles)}</div>
<p class="mu small">"Copiar ruta" copia la ruta completa de Windows: pegarla en la barra del Explorador. "Abrir en VS Code" abre el archivo.
Los valores y archivos de esta página se leyeron el {HOY:%d/%m/%Y}; para actualizarlos: <code>python orquestador/generar_guia_inputs.py</code>.</p>
{''.join(secciones)}
<footer>Generado el {HOY:%d/%m/%Y} con orquestador/generar_guia_inputs.py. Los pasos están en la lista PROCESOS de ese script.</footer>
</main><script>{JS}</script></body></html>"""


# ------------------------------------------------------------------ Markdown (se lee en GitHub)
EMOJI_EST = {"ok": "✅", "cambiar": "⚠️", "revisar": "🔎"}


def _url(rel):
    from urllib.parse import quote
    return quote(rel.replace("\\", "/"))


def paso_md(n, p):
    out = []
    if p["tipo"] == "archivo":
        est, txt, hallados = estado_archivo(p)
        nombre = p["patron"] if p["exacto"] else f"…{p['patron']}….xlsx"
        out.append(f"#### {n}. 📄 Dejar este Excel{' (solo si cambia)' if p['opcional'] else ''} — {EMOJI_EST[est]} {txt}")
        filas = [("📁 Carpeta", f"`{p['carpeta']}/`"),
                 ("📄 Archivo", f"**`{nombre}`**" + ("" if p["exacto"] else " — el nombre solo tiene que *contener* ese texto")),
                 ("Hoja", p["hoja"]), ("Columnas", " · ".join(f"`{c}`" for c in p["columnas"])),
                 ("Qué es", p["que_es"]), ("Lo usa", p["lo_usa"]), ("Viene de", p["origen"]), ("Cuándo", p["cuando"]),
                 ("Hoy", "; ".join(f"**{a}** (modificado {f:%d/%m/%Y})" for a, f in hallados) if hallados else f"**{txt}**")]
        out += ["", "| | |", "|---|---|"] + [f"| **{k}** | {v.replace('|', '/')} |" for k, v in filas if v]
    elif p["tipo"] == "codigo":
        actual = leer_valor(p)
        est, txt = estado_codigo(p, actual)
        out.append(f"#### {n}. ✏️ {'Cambiar esta línea' if est != 'ok' else 'Línea (ya está bien)'} — {EMOJI_EST[est]} {txt}")
        out += ["", f"Archivo: [`{p['archivo']}`]({_url(p['archivo'])})", "", "```diff"]
        if est != "ok" and p["poner"] is not None:
            out += [f"- {p['var']} = {actual}", f"+ {p['var']} = {p['poner']}"]
        else:
            out += [f"  {p['var']} = {actual}"]
        out += ["```", "", p["regla"]]
    else:
        out.append(f"#### {n}. ▶️ Correr este script")
        out += ["", f"Archivo: [`{p['archivo']}`]({_url(p['archivo'])})", "", "```", f'python "{p["archivo"]}"', "```", "", p["que_hace"]]
    return out, est if p["tipo"] != "script" else "revisar"


def guia_md():
    cuerpo, resumen = [], []
    for pr in PROCESOS:
        bloques, estados = [], []
        for n, p in enumerate(pr["pasos"], 1):
            b, est = paso_md(n, p)
            bloques += b + [""]
            estados.append(est)
        c = {k: estados.count(k) for k in ("cambiar", "revisar", "ok")}
        intro = re.sub(r"<code>(.*?)</code>", r"`\1`", pr["intro"]).replace("<b>", "**").replace("</b>", "**")
        cuerpo += [f"## {pr['titulo']}", "", f"🗓 **{pr['cuando']}** · {pr['linea']} · notebook: [`{pr['notebook'].split('/')[-1]}`]({_url(pr['notebook'])})",
                   "", intro, ""] + bloques + ["---", ""]
        ancla = re.sub(r"[^\w\- ]", "", pr["titulo"].lower()).strip().replace(" ", "-")
        resumen.append(f"| [{pr['titulo']}](#{ancla}) | {pr['cuando']} | ⚠️ {c['cambiar']} | 🔎 {c['revisar']} | ✅ {c['ok']} |")
    return "\n".join([
        "# Qué cambiar antes de correr", "",
        "Para cada proceso de Loyalty: qué Excel dejar, en qué carpeta exacta, con qué hoja y columnas, y qué línea de código cambiar.", "",
        f"> **Retos que se están armando: {RETO_TXT} {RETO[:4]}** · **Seguimiento y medición: {MES_SIG_TXT} {MES_SIG[:4]}**  ",
        f"> Valores y archivos leídos el {HOY:%d/%m/%Y}. Para actualizar: `python orquestador/generar_guia_inputs.py`.", "",
        "**Leyenda:** 📄 Excel a dejar · ✏️ línea de código (en rojo lo que hay, en verde lo que va) · ▶️ script a correr · "
        "⚠️ por cambiar · 🔎 revisar · ✅ listo", "",
        "| Proceso | Cuándo | Por cambiar | Revisar | Listo |", "|---|---|---|---|---|", *resumen, "", "---", "", *cuerpo,
        "[← Volver al README](README.md)", ""])


if __name__ == "__main__":
    (RAIZ / "GUIA_INPUTS.html").write_text(guia(), encoding="utf-8")
    (RAIZ / "GUIA_INPUTS.md").write_text(guia_md(), encoding="utf-8")
    print("OK:", RAIZ / "GUIA_INPUTS.html", "y GUIA_INPUTS.md")
