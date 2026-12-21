"""Arma la plantilla de Retos por categoria Insuma de un mes (PlatntillaRetos_<mes>.xlsx) a partir del Excel de Comercial.

Entrada : inputs\\insuma\\<mes>\\ el Excel "Retos Insuma Puntos - <Mes>" (hoja "Retos Mix": una fila por cliente y reto).
Salida  : inputs\\insuma\\<mes>\\PlatntillaRetos_<mes_en_texto>.xlsx (hoja CategoriaMES_ACTUAL, las 19 columnas de siempre)
          + inputs\\insuma\\<mes>\\_mapeo_skus_retos.csv (cada SKU de cada reto con su nombre del maestro, para revisar).

La plantilla la leen "Retos por categoria Insuma" (Seguimiento_Categorias_actualizado) y el Looker (looker_categorias).
Los puntos (Puntos EXTRA) NO pasan a la plantilla: los define Comercial.

Cada mes se cambia MES y RETOS: un reto que ya existia hereda sus SKU de la plantilla del mes anterior (BASE_MES); los nuevos
se escriben a mano en RETOS, con los SKU del maestro de materiales. Se revisa el mapeo antes de usarla.
"""
import os
import re
import sys
import unicodedata
from datetime import datetime

import pandas as pd

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from mes_reto import INPUTS, input_del_mes

MES = "2026-12"
BASE_MES = "2026-11"                      # plantilla de la que se heredan los SKU de los retos que ya existian
MES_TEXTO = "diciembre"
HOJA_ORIGEN = "Retos Mix"
HOJA_SALIDA = "CategoriaMES_ACTUAL"
TABLA_MATERIALES = "acpe-prod-dlk-shrd-gld.gld_inventario.s4_material_fert_hawa"

# SKU nuevos de limpieza (maestro de materiales, 06/12/2026).
LIMPIA_TODO_4_2L = ["8317212", "8317213", "8317214", "8317215", "8317216", "8317217"]   # LIMP. SAPOLIO PROF <aroma> 4.2L 4UND (los de noviembre)
EVOLUTION_1_8L = ["8315151", "8315154"]                                                 # MULTIQUAT y GRASFORT 1.8L 6UND
LAVAVAJILLAS = ["8305378", "8305162", "8305329", "8305302", "8305301", "8305163", "8305190", "8305332", "8305191", "8305333", "8305192"]
LIMPIAVIDRIOS_4L = ["8315148"]                                                          # LIMPIAVIDRIOS SAPOLIO PROF. 4L 4UN
DETERGENTE_MAX_PODER = ["8410218", "8410219", "8410223"]                                # 140 g pack, 9 kg, 9x1 kg
DETERGENTE_PREMIUM = ["8410190", "8410223"]                                             # 13.5 kg y 9x1 kg

TIP_E2 = "Almenos un SKU del objetivo G2"

# Reto de Comercial (como viene en el Excel) -> como se llama en la plantilla.
#   "heredar": nombre del reto en la plantilla del mes anterior (copia G1, UCO, G2, cantidad, premium, tipologia y tipologia E1-E4)
#   "cambios": campos que se cambian respecto a lo heredado
#   "nuevo"  : reto sin antecedente (se escriben todos sus campos)
RETOS = {
    "Aceites - Captación (Escalonado)":               {"nombre": "Reto Aceites Captación", "heredar": "Reto Aceites Captación"},
    "Aceites - Reactivación (Escalonado)":            {"nombre": "Reto Aceites Reactivación", "heredar": "Reto Aceites Reactivación"},
    "Aceites - Subida de Tier Crisol":                {"nombre": "Reto Aceites Tiering Crisol", "heredar": "Reto Aceites Tiering Crisol"},
    "Aceites - Subida de Tier Tondero":               {"nombre": "Reto Aceites Tiering Tondero", "heredar": "Reto Aceites Tiering Tondero"},
    "Detergentes (Escalonado)":                       {"nombre": "Reto Detergente", "heredar": "Reto Detergente",
                                                       "cambios": {"Objetivo Reto G2": DETERGENTE_MAX_PODER, "SKU_PREMIUM": DETERGENTE_PREMIUM}},
    "Salsas - Captación & Reactivación (Escalonado)": {"nombre": "Reto Salsas", "heredar": "Reto Salsas"},
    "Salsas - Subida de Tier Alacena y Macbel":       {"nombre": "Reto Salsas Tiering Alacena & Macbel", "heredar": "Reto Salsas Tiering Alacena & Macbel"},
    "Limpia Todo - Captación": {"nombre": "Reto Limpia Todo Captación", "nuevo": {
        "Cod_Tipología": "E2", "Objetivo Reto G1": "Limpiadores Light Duty", "Objetivo Reto G2": LIMPIA_TODO_4_2L, "CANTIDAD G2": "1",
        "Tipologia": TIP_E2, "detalle": "Limpia Todo - Captación"}},
    "Limpia Todo + Evolution - Reactivación": {"nombre": "Reto Limpia Todo + Evolution Reactivación", "nuevo": {
        "Cod_Tipología": "E2", "Objetivo Reto G1": "Limpiadores Light Duty y Especializados",       # ver CATEGORIAS_EQUIV en el notebook de Categorias
        "Objetivo Reto G2": LIMPIA_TODO_4_2L + EVOLUTION_1_8L, "CANTIDAD G2": "1", "Tipologia": TIP_E2,
        "detalle": "Limpia Todo + Evolution - Reactivación"}},
    "Evolution": {"nombre": "Reto Evolution", "nuevo": {
        "Cod_Tipología": "E2", "Objetivo Reto G1": "Limpiadores Especializados", "Objetivo Reto G2": EVOLUTION_1_8L, "CANTIDAD G2": "1",
        "Tipologia": TIP_E2, "detalle": "Evolution"}},
    "Lavavajillas": {"nombre": "Reto Lavavajillas", "nuevo": {
        "Cod_Tipología": "E2", "Objetivo Reto G1": "Lavavajillas", "Objetivo Reto G2": LAVAVAJILLAS, "CANTIDAD G2": "1",
        "Tipologia": TIP_E2, "detalle": "Lavavajillas"}},
    "Limpiavidrios": {"nombre": "Reto Limpiavidrios", "nuevo": {
        "Cod_Tipología": "E2", "Objetivo Reto G1": "Limpiadores Especializados", "Objetivo Reto G2": LIMPIAVIDRIOS_4L, "CANTIDAD G2": "1",
        "Tipologia": TIP_E2, "detalle": "Limpiavidrios"}},
}


def juntar(valor):
    return ", ".join(valor) if isinstance(valor, list) else valor


def cliente_texto(serie):
    return serie.astype(str).str.strip().str.replace(r"\.0+$", "", regex=True)


def main():
    from google.cloud import bigquery

    # ---- Origen: lo que mando Comercial ------------------------------------------------------
    ruta_origen = input_del_mes("insuma", "Retos Insuma Puntos", "el Excel de retos de Insuma de Comercial", mes=MES)
    mix = pd.read_excel(ruta_origen, sheet_name=HOJA_ORIGEN, dtype=str)
    mix.columns = [str(c).strip() for c in mix.columns]
    for c in ("Código Cliente", "Reto", "Seg Trx", "Boca Salida"):
        assert c in mix.columns, f"A la hoja '{HOJA_ORIGEN}' le falta la columna '{c}'. Tiene: {list(mix.columns)}"
    mix["Código Cliente"] = cliente_texto(mix["Código Cliente"])
    sin_mapa = sorted(set(mix["Reto"]) - set(RETOS))
    assert not sin_mapa, f"Retos del Excel que no estan en RETOS (agregarlos): {sin_mapa}"
    assert not mix.duplicated(["Código Cliente", "Reto"]).any(), "Hay un cliente repetido dentro de un mismo reto"

    # ---- Base: la plantilla del mes anterior (sus columnas y los SKU de los retos que ya existian) -------------
    ruta_base = input_del_mes("insuma", "PlatntillaRetos", "la plantilla del mes anterior", mes=BASE_MES)
    base = pd.read_excel(ruta_base, sheet_name=HOJA_SALIDA, dtype=str)
    columnas = list(base.columns)
    por_reto = base.drop_duplicates("Nombre Reto").set_index("Nombre Reto")

    anio, mes = map(int, MES.split("-"))
    f_ini = datetime(anio, mes, 1)
    f_fin = pd.Period(MES, freq="M").end_time.normalize().to_pydatetime()
    campos_lista = ("Objetivo Reto G2", "SKU_PREMIUM")

    definicion = {}
    for reto, cfg in RETOS.items():
        if "heredar" in cfg:
            fila = {k: (None if pd.isna(v) else v) for k, v in por_reto.loc[cfg["heredar"]].to_dict().items()}
            fila.update(cfg.get("cambios", {}))
        else:
            fila = {c: None for c in columnas}
            fila.update(cfg["nuevo"])
            fila["Tipo de Reto"] = por_reto["Tipo de Reto"].iloc[0]
        fila["Nombre Reto"] = cfg["nombre"]
        fila["Nombre_Reto"] = f"{cfg['nombre']} {MES_TEXTO}"
        for c in campos_lista:
            fila[c] = juntar(fila.get(c)) or None
        definicion[reto] = fila

    # ---- Una fila por cliente y reto -------------------------------------------------------------
    filas = []
    for _, r in mix.iterrows():
        d = dict(definicion[r["Reto"]])
        d.update({"Fecha_inicio": f_ini, "Fecha_fin": f_fin, "Cliente": int(r["Código Cliente"]),
                  "des_segmento_transaccional": r["Seg Trx"], "des_segmento_estrategica": None,
                  "Boca Salida": r["Boca Salida"], "Negocio": "Insuma", "flg_inscripcion_reto": "SI"})
        filas.append(d)
    plantilla = pd.DataFrame(filas)[columnas]
    plantilla = plantilla.sort_values(["Nombre Reto", "Cliente"]).reset_index(drop=True)

    # ---- Revision de los SKU contra el maestro de materiales --------------------------------------
    skus = sorted({s.strip() for campo in campos_lista for v in plantilla[campo].dropna().unique() for s in str(v).split(",") if s.strip()})
    cliente_bq = bigquery.Client(project="acpe-dev-uc-sandbox-aa")
    maestro = cliente_bq.query(f"""
        SELECT LTRIM(CAST(cod_material AS STRING), '0') AS sku, ANY_VALUE(des_material) AS des_material,
               ANY_VALUE(des_categoria) AS des_categoria, LOGICAL_OR(cod_negocio IN ('ASG', 'ASP', 'ASL')) AS es_insuma
        FROM `{TABLA_MATERIALES}` WHERE LTRIM(CAST(cod_material AS STRING), '0') IN UNNEST(@skus) GROUP BY 1""",
        job_config=bigquery.QueryJobConfig(query_parameters=[bigquery.ArrayQueryParameter("skus", "STRING", skus)])).to_dataframe()
    faltan = sorted(set(skus) - set(maestro["sku"]))
    assert not faltan, f"SKU que no estan en el maestro de materiales: {faltan}"
    nombre_sku = maestro.set_index("sku")

    mapeo = []
    for reto, fila in definicion.items():
        cfg = RETOS[reto]
        for campo, rol in (("Objetivo Reto G2", "objetivo G2"), ("SKU_PREMIUM", "premium")):
            origen = "nuevo en este mes" if ("nuevo" in cfg or campo in cfg.get("cambios", {})) else f"heredado de {BASE_MES}"
            for s in [x.strip() for x in str(fila.get(campo) or "").split(",") if x.strip()]:
                mapeo.append({"reto": fila["Nombre Reto"], "tipologia": fila["Cod_Tipología"], "rol": rol, "origen": origen, "sku": s,
                              "des_material": nombre_sku.loc[s, "des_material"], "des_categoria": nombre_sku.loc[s, "des_categoria"],
                              "es_insuma": bool(nombre_sku.loc[s, "es_insuma"]), "categoria_G1_del_reto": fila["Objetivo Reto G1"]})
    mapeo = pd.DataFrame(mapeo)
    fuera = mapeo[~mapeo["es_insuma"]]
    nuevos_fuera = fuera[fuera["origen"] == "nuevo en este mes"]
    assert nuevos_fuera.empty, f"SKU nuevos que no son de Alicorp Soluciones (ASG/ASP/ASL): {nuevos_fuera[['reto', 'sku']].values.tolist()}"
    if len(fuera):
        print(f"[i] {fuera['sku'].nunique()} SKU heredados de {BASE_MES} no son ASG/ASP/ASL en el maestro (ya estaban asi en noviembre); "
              f"retos: {sorted(fuera['reto'].unique())}")

    # ---- Escritura -------------------------------------------------------------------------------
    carpeta = os.path.join(INPUTS, "insuma", MES)
    ruta_salida = os.path.join(carpeta, f"PlatntillaRetos_{MES_TEXTO}.xlsx")
    with pd.ExcelWriter(ruta_salida, engine="openpyxl", datetime_format="yyyy-mm-dd") as w:
        plantilla.to_excel(w, sheet_name=HOJA_SALIDA, index=False)
    mapeo.to_csv(os.path.join(carpeta, "_mapeo_skus_retos.csv"), index=False, encoding="utf-8-sig")

    print(f"Origen   : {os.path.basename(ruta_origen)} -> {len(mix):,} filas, {mix['Código Cliente'].nunique():,} clientes")
    print(f"Base     : {os.path.basename(ruta_base)} ({BASE_MES})")
    print(f"Plantilla: {ruta_salida}")
    print(f"           {len(plantilla):,} filas | {plantilla['Cliente'].nunique():,} clientes | {plantilla['Nombre Reto'].nunique()} retos")
    resumen = plantilla.groupby(["Nombre Reto", "Cod_Tipología"]).agg(clientes=("Cliente", "nunique")).reset_index()
    print(resumen.to_string(index=False))
    print(f"SKU revisados contra el maestro: {len(skus)} (todos existen; los nuevos son ASG/ASP/ASL). Mapeo: _mapeo_skus_retos.csv")
    return plantilla, mapeo


if __name__ == "__main__":
    main()
