"""Mes del reto que se sigue HOY. Es la unica regla de cambio de mes: los notebooks de seguimiento la importan.

Del dia 1 al DIA_CAMBIO_MES - 1 todavia se sigue el reto del mes anterior (se cierra con las ultimas ventas que
llegan a sell out). Desde el DIA_CAMBIO_MES se sigue el mes nuevo.
"""
import calendar
import os
import re
from datetime import date

DIA_CAMBIO_MES = 6

# Carpeta con los Excel de entrada, separados por canal y por mes: inputs\diadia\2026-11\, inputs\insuma\2026-11\, ...
INPUTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "inputs")

# ---- Carpetas fuera de esta carpeta ---------------------------------------------------------------------------
# Todo lo demas es relativo a esta carpeta: se puede copiar a cualquier lugar (por ejemplo, un OneDrive del equipo).
#
# CARPETA_IRIS: la carpeta compartida de Iris ("...Loyalty 2026\Retos"), donde se guardan los resultados del Ticket (Dia a Dia e
#   Insuma) y de Categorias. Por defecto se arma desde el OneDrive de quien corre el notebook, asi que cada persona debe tener
#   sincronizada esa carpeta. Si la tiene en otro lugar: definir la variable de entorno LOYALTY_IRIS, o poner aqui la ruta completa.
CARPETA_IRIS = os.environ.get("LOYALTY_IRIS") or os.path.join(
    os.path.expanduser("~"), "OneDrive - Grupo Alicorp", "Archivos de Iris Luzbelia Sutizal Pablo - Loyalty 2026", "Retos")

# CARPETA_CATEGORIAS: copia de los Excel diarios de Categorias Insuma (Actualizacion_retos_insumaa<dd_mm_aa>.xlsx). El comparativo
#   "vs. la corrida anterior" lee de aqui. Queda dentro de esta carpeta (Salidas\categorias).
CARPETA_CATEGORIAS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "Salidas", "categorias")

# Para volver a correr un mes a mano (ej. "2026-10"), ponerlo aqui. None = automatico.
MES_FORZADO = None


def mes_del_reto(hoy=None):
    """Mes del reto de hoy, formato 'YYYY-MM'."""
    if MES_FORZADO:
        return MES_FORZADO
    hoy = hoy or date.today()
    anio, mes = hoy.year, hoy.month
    if hoy.day < DIA_CAMBIO_MES:
        anio, mes = (anio - 1, 12) if mes == 1 else (anio, mes - 1)
    return f"{anio:04d}-{mes:02d}"


def fechas_del_reto(dia_inicio=1, hoy=None):
    """(FECHA_INICIO, FECHA_FIN) como 'YYYY-MM-DD': del `dia_inicio` al ultimo dia del mes del reto."""
    anio, mes = map(int, mes_del_reto(hoy).split("-"))
    return (date(anio, mes, dia_inicio).isoformat(),
            date(anio, mes, calendar.monthrange(anio, mes)[1]).isoformat())


# Insuma: texto del nombre de la DEX -> nombre de la hoja/carpeta de resultados (los mismos que ya usa Iris: FUERZADEX y MBADEX).
HOJA_POR_DEX = {"FUERZADEX": "FUERZADEX", "MBA": "MBADEX"}


def ids_del_mes(canal, mes=None):
    """{hoja: DataFrame} con los clientes inscritos del mes y su objetivo (columnas COD_CLIENTE y 'Objetivo en rango').

    Lee de inputs\\<canal>\\<mes>\\ y acepta dos formatos:
      1. Un libro "IDS inscritos ..." con una hoja visible por ciudad o DEX (el de siempre).
      2. Un libro por DEX "Retos <DEX> - <mes>.xlsx" con la hoja "Retos Ticket" (columnas Cliente y Objetivo Estandarizado).
      3. Un solo libro con las dos DEX en la hoja "Retos Ticket" (columnas Código Cliente, DEX y Objetivo (S/)): diciembre 2026.
    """
    import pandas as pd
    from openpyxl import load_workbook

    mes = mes or mes_del_reto()
    carpeta = os.path.join(INPUTS, canal, mes)
    existentes = sorted(os.listdir(carpeta)) if os.path.isdir(carpeta) else []
    libros = [n for n in existentes if n.lower().endswith((".xlsx", ".xlsm")) and not n.startswith("~$")]

    ids = [n for n in libros if "ids inscritos" in n.lower()]
    if len(ids) > 1:
        raise ValueError(f"Hay {len(ids)} libros 'IDS inscritos' en {carpeta}: {ids}. Deja solo uno.")
    if ids:
        ruta = os.path.join(carpeta, ids[0])
        wb = load_workbook(ruta, read_only=True)
        hojas = [ws.title for ws in wb.worksheets if ws.sheet_state == "visible"]
        wb.close()
        print(f"IDs inscritos de {mes}: {ids[0]}")
        return {h: pd.read_excel(ruta, sheet_name=h) for h in hojas}

    res = {}
    for n in libros:
        ruta = os.path.join(carpeta, n)
        wb = load_workbook(ruta, read_only=True)
        tiene = "Retos Ticket" in wb.sheetnames
        wb.close()
        if not tiene:
            continue
        # Noviembre: columnas Cliente y Objetivo Estandarizado. Diciembre: Código Cliente y Objetivo (S/).
        df = pd.read_excel(ruta, sheet_name="Retos Ticket").rename(columns={
            "Cliente": "COD_CLIENTE", "Código Cliente": "COD_CLIENTE",
            "Objetivo Estandarizado": "Objetivo en rango", "Objetivo (S/)": "Objetivo en rango"})
        falta = {"COD_CLIENTE", "Objetivo en rango"} - set(df.columns)
        if falta:
            raise ValueError(f"La hoja 'Retos Ticket' de {n} no trae las columnas {sorted(falta)} "
                             f"(Cliente o Código Cliente, y Objetivo Estandarizado u Objetivo (S/)). Tiene: {list(df.columns)}")
        # Los premios (puntos) los define Comercial: no se usan ni se pasan a los resultados.
        df = df.drop(columns=[c for c in df.columns if "premio" in str(c).lower() or "punto" in str(c).lower()])
        # Un libro puede traer varias DEX en la misma hoja (diciembre: Fuerzadex y MBA): una hoja de resultados por DEX.
        if "DEX" in df.columns and len(df):
            grupos = [(str(d).upper(), g) for d, g in df.groupby("DEX", sort=False)]
        else:
            grupos = [(n.upper(), df)]
        for dex, g in grupos:
            hoja = next((h for k, h in HOJA_POR_DEX.items() if k in dex), None)
            if hoja is None:
                hoja = "".join(ch for ch in n.upper().split(" - ")[0].replace("RETOS", "") if ch.isalnum())
            res[hoja] = g.reset_index(drop=True)
            print(f"IDs inscritos de {mes}: {n} (hoja 'Retos Ticket') -> {hoja}, {len(g)} clientes")
    if res:
        return res
    raise FileNotFoundError(
        f"Faltan los IDs inscritos de {mes} en {carpeta}: ni un libro 'IDS inscritos ...' ni uno 'Retos <DEX> - <mes>' con la hoja 'Retos Ticket'. "
        + (f"Hay: {existentes}. " if existentes else "La carpeta esta vacia o no existe. ")
        + "Dejalos ahi antes del dia 6; si todavia se sigue el mes anterior, revisa MES_FORZADO en mes_reto.py.")


def input_del_mes(canal, patron, descripcion, mes=None, varios="error", atras=0):
    """Ruta del Excel de entrada del mes: el unico archivo de inputs\\<canal>\\<mes>\\ cuyo nombre contiene `patron`.

    `canal` es "diadia" o "insuma". Si falta, se detiene con un mensaje claro: asi nunca se mide un mes con el Excel de otro.
    Si hay varios y varios="reciente", toma el mas reciente; con varios="error" (lo normal) pide dejar uno solo.
    `atras` = cuantos meses hacia atras seguir buscando si ese mes no lo trae (solo para archivos que no son de cada mes,
    como Status Retos, que llega "cuando llega uno nuevo"); avisa de que mes lo tomo.
    """
    mes = mes or mes_del_reto()
    anio, nmes = map(int, mes.split("-"))
    for n in range(atras + 1):
        a, i = divmod(anio * 12 + nmes - 1 - n, 12)
        m = f"{a:04d}-{i + 1:02d}"
        carpeta = os.path.join(INPUTS, canal, m)
        existentes = sorted(os.listdir(carpeta)) if os.path.isdir(carpeta) else []
        hallados = [os.path.join(carpeta, x) for x in existentes
                    if x.lower().endswith((".xlsx", ".xlsm", ".xls")) and not x.startswith("~$") and patron.lower() in x.lower()]
        if hallados:
            if n:
                print(f"[!] No hay {descripcion} en {mes}; se usa el de {m}.")
            break
    else:
        carpeta = os.path.join(INPUTS, canal, mes)
        existentes = sorted(os.listdir(carpeta)) if os.path.isdir(carpeta) else []
        raise FileNotFoundError(
            f"Falta {descripcion} de {mes}: no hay ningun Excel con '{patron}' en el nombre en {carpeta}. "
            + (f"Hay: {existentes}. " if existentes else "La carpeta esta vacia o no existe. ")
            + "Dejalo ahi antes del dia 6; si todavia se sigue el mes anterior, revisa MES_FORZADO en mes_reto.py.")
    if len(hallados) > 1 and varios != "reciente":
        raise ValueError(f"Hay {len(hallados)} Excel con '{patron}' en {carpeta}: {[os.path.basename(h) for h in hallados]}. Deja solo uno.")
    return max(hallados, key=os.path.getmtime) if len(hallados) > 1 else hallados[0]


# ---- Salidas ----------------------------------------------------------------------------------------------
# Salidas\<mes>\                 solo lo ULTIMO que se usa: RETOS_DIADIA_<ciudad>, Ticket escalas por ciudad, Ticket Insuma por DEX.
# Salidas\<mes>\detalle\<fecha>\ todo lo demas de ese dia (archivos por reto, consolidados) y los finales de dias anteriores.
SALIDAS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "Salidas")
_NOMBRE_CON_FECHA = re.compile(r"^(?P<tipo>.+)-(?P<d>\d{2})-(?P<m>\d{2})-(?P<a>\d{2})\.xlsx$", re.IGNORECASE)


def carpeta_salidas(mes=None):
    """Salidas\\<mes>\\: donde quedan solo los archivos finales mas recientes."""
    ruta = os.path.join(SALIDAS, mes or mes_del_reto())
    os.makedirs(ruta, exist_ok=True)
    return ruta


def carpeta_detalle(mes=None, fecha=None):
    """Salidas\\<mes>\\detalle\\<AAAA-MM-DD>\\ (por defecto, hoy): archivos de trabajo del dia."""
    ruta = os.path.join(carpeta_salidas(mes), "detalle", (fecha or date.today()).strftime("%Y-%m-%d"))
    os.makedirs(ruta, exist_ok=True)
    return ruta


def archivar_anteriores(mes=None):
    """Deja en Salidas\\<mes>\\ solo el archivo mas reciente de cada tipo (mismo nombre sin la fecha final -dd-mm-aa).

    Los anteriores se MUEVEN (no se borran) a Salidas\\<mes>\\detalle\\<su fecha>\\. Devuelve cuantos movio.
    """
    carpeta = carpeta_salidas(mes)
    por_tipo = {}
    for n in os.listdir(carpeta):
        ruta, m = os.path.join(carpeta, n), _NOMBRE_CON_FECHA.match(n)
        if n.startswith("~$") or not m or not os.path.isfile(ruta):
            continue
        fecha = date(2000 + int(m["a"]), int(m["m"]), int(m["d"]))
        por_tipo.setdefault(m["tipo"].upper(), []).append((fecha, os.path.getmtime(ruta), ruta))
    movidos = 0
    for archivos in por_tipo.values():
        for fecha, _, ruta in sorted(archivos)[:-1]:
            try:
                os.replace(ruta, os.path.join(carpeta_detalle(mes, fecha), os.path.basename(ruta)))
                movidos += 1
            except PermissionError:
                print(f"[!] No se pudo mover {os.path.basename(ruta)} a detalle (esta abierto en Excel): queda en {carpeta}.")
    return movidos
