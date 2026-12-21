"""
Configuración común de los retos Insuma.

Cada mes solo cambias MES_RETO (y ARCHIVO_INSCRITOS si llega una lista nueva de inscritos).
La importan los notebooks de 01_reto_ticket, 02_reto_mix y 03_reto_canasta.
"""
from datetime import datetime
from pathlib import Path

import pandas as pd

# ============================================================
# LO ÚNICO QUE CAMBIAS CADA MES
# ============================================================
MES_RETO = "2027-01"                                    # mes en que corre el reto
ARCHIVO_INSCRITOS = "Inscritos - Insuma Puntos NOV.xlsx"    # dentro de 00_inputs/inscritos/
HOJA_INSCRITOS = "Hoja1"                                     # el de 14.10 usaba "Activos"

# ============================================================
# FECHAS DERIVADAS (no tocar)
# El reto se arma a mitad del mes anterior, cuando ese mes aún no cierra:
#   Reto 2026-11 -> mes en curso 2026-10, último mes cerrado 2026-09
# ============================================================
_reto = pd.Period(MES_RETO, freq="M")
MES_A_PROYECTAR = str(_reto - 1)        # '2026-10': mes en curso al armar el reto
ULTIMO_MES_CERRADO = str(_reto - 2)     # '2026-09'

# Periodo de cr_segmentacion que usa la Canasta:
#   "auto" = el último periodo publicado en BigQuery que no pase de MES_A_PROYECTAR
#            (si el del mes en curso aún no sale, toma el anterior y lo avisa)
#   o una fecha fija para forzarlo, ej. "2026-10-01"
PERIODO_SEGMENTACION = "auto"

# ============================================================
# CONSTANTES
# ============================================================
PROJECT_ID = "acpe-dev-uc-sandbox-aa"
COD_NEGOCIO = ["ASG", "ASP", "ASL"]     # Alicorp Soluciones (Insuma)

CARPETA_INSUMA = Path(__file__).resolve().parent
RUTA_INSCRITOS = CARPETA_INSUMA / "00_inputs" / "inscritos" / ARCHIVO_INSCRITOS
COL_CODIGO = "Código Cliente"

# Salida del paso 1 del Reto Ticket = entrada del paso 2
CARPETA_OUTPUTS = CARPETA_INSUMA / "outputs"        # outputs/<reto>/<MES_RETO>/<archivo>
RUTA_TENDENCIA = (CARPETA_OUTPUTS / "01_reto_ticket" / MES_RETO
                  / f"tendencia_clientes_{MES_RETO}.xlsx")


def carpeta_salida(reto: str) -> Path:
    """outputs/<reto>/<MES_RETO>/ ('01_reto_ticket', '02_reto_mix', '03_reto_canasta'). La crea si no existe."""
    p = CARPETA_OUTPUTS / reto / MES_RETO
    p.mkdir(parents=True, exist_ok=True)
    return p


def cargar_inscritos(solo_activos: bool = False) -> pd.DataFrame:
    """Inscritos del Excel con cod_cliente_dex a 10 dígitos (como en BigQuery), sin duplicados."""
    df = pd.read_excel(RUTA_INSCRITOS, sheet_name=HOJA_INSCRITOS, dtype={COL_CODIGO: str})
    df.columns = df.columns.str.strip()
    if solo_activos and "Estado" in df.columns:
        df = df[df["Estado"].astype(str).str.strip().str.lower() == "activo"]
    cod = df[COL_CODIGO].astype(str).str.strip().str.replace(r"\.0$", "", regex=True)
    ok = cod.str.fullmatch(r"\d+")
    df = df[ok].copy()
    df["cod_cliente_dex"] = cod[ok].str.zfill(10)
    return df.drop_duplicates("cod_cliente_dex")


def tabla_parametros(**extra) -> pd.DataFrame:
    """Hoja 'Parametros' que va en cada Excel de salida: deja registrado con qué se corrió."""
    base = {
        "MES_RETO": MES_RETO,
        "MES_A_PROYECTAR": MES_A_PROYECTAR,
        "ULTIMO_MES_CERRADO": ULTIMO_MES_CERRADO,
        "ARCHIVO_INSCRITOS": ARCHIVO_INSCRITOS,
        "COD_NEGOCIO": ", ".join(COD_NEGOCIO),
        "FECHA_CORRIDA": datetime.now().strftime("%Y-%m-%d %H:%M"),
    }
    base.update({k: str(v) for k, v in extra.items()})
    return pd.DataFrame(list(base.items()), columns=["parametro", "valor"])
