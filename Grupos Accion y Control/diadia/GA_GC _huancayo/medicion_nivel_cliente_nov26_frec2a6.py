"""Medición de noviembre 2026 a NIVEL CLIENTE: soles, kg, pedidos y ticket por cliente (grupo con reto vs control).

Usa los mismos pares (outputs/frec_2a6/comparables_diadia_huancayo.xlsx, hoja pares, configuración elegida en 'seleccion'),
la misma referencia (promedio mensual may-oct 2026) y el mismo bootstrap agrupado por control que
matching_accion_control_diadia_huancayo_escenarios_medicion_nov_frec2a6.ipynb. Lo único nuevo es el conteo de pedidos.

Definiciones (por par; el cliente de acción y el de control entran una vez por par):
  soles / kg por cliente   = promedio por cliente del mes (clientes sin compra cuentan 0).
  pedidos por cliente      = promedio por cliente de pedidos distintos con tip_venta = 'Venta' (id_pedido_venta).
  ticket                   = soles netos / pedidos (S/ por pedido), calculado sobre el total del grupo.
  brecha por cliente       = valor de noviembre del grupo con reto - valor que habría tenido creciendo como el control
                             (referencia del grupo con reto x índice del control). Para soles y kg es el 'incremental' de la
                             medición anterior dividido entre los pares.
  brecha en %              = índice reto - índice control (puntos).
IC 95%: bootstrap agrupado por control (1,000 remuestreos, semilla 42).

Uso: python medicion_nivel_cliente_nov26_frec2a6.py   (desde la carpeta del proyecto)
"""
import hashlib
import pathlib
import numpy as np
import pandas as pd
import db_dtypes  # noqa: F401  (lectura de parquet con tipo dbdate)
from google.cloud import bigquery

CARPETA = pathlib.Path(__file__).resolve().parent
OUTD = CARPETA / "outputs" / "frec_2a6"
CACHE, SQLD = CARPETA / "cache", CARPETA / "sql"
PROJECT_ID = "acpe-dev-uc-sandbox-aa"
VENTA = "`acpe-prod-dlk-shrd-gld.delivery_modelo_dimensional.cr_venta_cliente_dex_diario`"
SUC = "'0284', '0261', '0297', '0298', '0305'"
BASE = pd.period_range("2026-05", "2026-10", freq="M"); MES = pd.Period("2026-11", freq="M")
N_BOOT, SEED, MIN_PARES = 1000, 42, 50
CATS = ["Aceites", "Detergentes", "Pastas", "Galletas", "Cereales"]; SEGS = ["1 Oro+", "2 Oro", "3 Plata", "4 Bronce"]
MESES = list(BASE) + [MES]


def norm_id(s): return s.astype(str).str.strip().str.replace(r"\.0$", "", regex=True).str.replace(r"\D", "", regex=True).str.zfill(10)


def consultar(nombre, sql):
    SQLD.mkdir(exist_ok=True); (SQLD / f"{nombre}.sql").write_text(sql, encoding="utf-8")
    cp = CACHE / f"{nombre}_{hashlib.md5(sql.encode()).hexdigest()[:10]}.parquet"
    if cp.exists(): print(f"{nombre}: caché {cp.name}"); return pd.read_parquet(cp)
    df = bigquery.Client(project=PROJECT_ID).query(sql).to_dataframe(); df.to_parquet(cp, index=False)
    print(f"{nombre}: {len(df):,} filas descargadas"); return df


SQL_PED_TOTAL = f"""
SELECT DATE_TRUNC(v.periodo, MONTH) AS periodo, v.cod_cliente_dex,
       COUNT(DISTINCT IF(v.tip_venta = 'Venta', v.id_pedido_venta, NULL)) AS n_ped
FROM {VENTA} v
WHERE v.periodo >= DATE '2026-05-01' AND v.periodo < DATE '2026-12-01' AND v.cod_sucursal IN ({SUC})
GROUP BY 1, 2
"""
SQL_PED_CAT = f"""
WITH mat AS (
  SELECT cod_material_historico AS cod_material, ANY_VALUE(des_categoria) AS categoria
  FROM `acpe-prod-dlk-shrd-gld.delivery_modelo_dimensional.cr_material` GROUP BY 1
)
SELECT DATE_TRUNC(v.periodo, MONTH) AS periodo, v.cod_cliente_dex, m.categoria,
       COUNT(DISTINCT IF(v.tip_venta = 'Venta', v.id_pedido_venta, NULL)) AS n_ped
FROM {VENTA} v JOIN mat m USING (cod_material)
WHERE v.periodo >= DATE '2026-05-01' AND v.periodo < DATE '2026-12-01' AND v.cod_sucursal IN ({SUC})
  AND v.des_negocio IN ('Core', 'Value') AND m.categoria IN ({", ".join(repr(c) for c in CATS)})
GROUP BY 1, 2, 3
"""


def limpiar(df):
    df = df.copy(); df["cod_cliente_dex"] = norm_id(df.cod_cliente_dex); df["periodo"] = pd.to_datetime(df.periodo).dt.to_period("M")
    for c in ("soles", "kg", "n_ped"):
        if c in df: df[c] = df[c].astype(float)
    return df


def main():
    sel = pd.read_excel(OUTD / "comparables_diadia_huancayo.xlsx", "seleccion")[["escenario", "alcance", "cfg"]]
    pares = pd.read_excel(OUTD / "comparables_diadia_huancayo.xlsx", "pares", dtype={"cod_accion": str, "cod_control": str})
    pares = pares.merge(sel, on=["escenario", "alcance", "cfg"]); pares["cod_accion"] = norm_id(pares.cod_accion); pares["cod_control"] = norm_id(pares.cod_control)
    ids = sorted(set(pares.cod_accion) | set(pares.cod_control))

    tot = limpiar(pd.read_parquet(CACHE / "medicion_total_nov26_cierre_6375dafe9b.parquet"))
    cat = limpiar(pd.read_parquet(CACHE / "medicion_categoria_nov26_cierre_b2f5d7ccb6.parquet"))
    ptot = limpiar(consultar("pedidos_total_nov26", SQL_PED_TOTAL)); pcat = limpiar(consultar("pedidos_categoria_nov26", SQL_PED_CAT))

    def mat(d, col): return d.groupby(["cod_cliente_dex", "periodo"])[col].sum().unstack("periodo").reindex(index=ids, columns=MESES).fillna(0.0)
    MATS = {"TOTAL": {"soles": mat(tot, "soles"), "kg": mat(tot, "kg"), "ped": mat(ptot, "n_ped")}}
    for c in CATS:
        MATS[c] = {"soles": mat(cat[cat.categoria == c], "soles"), "kg": mat(cat[cat.categoria == c], "kg"), "ped": mat(pcat[pcat.categoria == c], "n_ped")}

    filas = []
    for (esc, alc), p0 in pares.groupby(["escenario", "alcance"]):
        M = MATS[alc]
        for seg in ["GLOBAL"] + SEGS:
            p = p0 if seg == "GLOBAL" else p0[p0.seg_oct == seg]
            if len(p) < MIN_PARES: continue
            a, c = p.cod_accion.values, p.cod_control.values
            rng = np.random.default_rng(SEED); codes, uniq = pd.factorize(p.cod_control.values)
            Wb = rng.multinomial(len(uniq), np.full(len(uniq), 1 / len(uniq)), size=N_BOOT).astype(float)[:, codes]
            W = np.vstack([np.ones(len(p)), Wb])          # fila 0 = estimación puntual
            ref = {m: (M[m].loc[a, BASE].mean(1).values, M[m].loc[c, BASE].mean(1).values) for m in M}
            nov = {m: (M[m].loc[a, MES].values, M[m].loc[c, MES].values) for m in M}
            n = W.sum(1)
            lv = {}                                       # niveles por cliente (ponderados)
            for m in M:
                lv[m] = {"ra": W @ ref[m][0] / n, "ya": W @ nov[m][0] / n, "rc": W @ ref[m][1] / n, "yc": W @ nov[m][1] / n}
            out = {}
            for m in ("soles", "kg", "ped"):
                L = lv[m]; ia, ic = L["ya"] / L["ra"], L["yc"] / L["rc"]
                out[m] = {"brecha_cli": L["ya"] - L["ra"] * ic, "brecha_pct": (ia - ic) * 100}
            Ls, Lp = lv["soles"], lv["ped"]
            Ta_r, Ta_n, Tc_r, Tc_n = Ls["ra"] / Lp["ra"], Ls["ya"] / Lp["ya"], Ls["rc"] / Lp["rc"], Ls["yc"] / Lp["yc"]
            out["ticket"] = {"brecha_cli": Ta_n - Ta_r * (Tc_n / Tc_r), "brecha_pct": (Ta_n / Ta_r - Tc_n / Tc_r) * 100}
            niv = {"soles": lv["soles"], "kg": lv["kg"], "ped": lv["ped"], "ticket": {"ra": Ta_r, "ya": Ta_n, "rc": Tc_r, "yc": Tc_n}}
            for m in ("soles", "kg", "ped", "ticket"):
                r = {"control": esc, "alcance": alc, "segmento": seg, "pares": len(p), "metrica": m}
                for k in ("ra", "ya", "rc", "yc"): r[{"ra": "reto_may_oct", "ya": "reto_nov", "rc": "control_may_oct", "yc": "control_nov"}[k]] = niv[m][k][0]
                for k, lab in (("brecha_cli", "brecha_por_cliente"), ("brecha_pct", "brecha_pct")):
                    v = out[m][k]; r[lab] = v[0]; r[lab + "_ic95_lo"] = np.nanpercentile(v[1:], 2.5); r[lab + "_ic95_hi"] = np.nanpercentile(v[1:], 97.5)
                filas.append(r)
    res = pd.DataFrame(filas)
    res["seguro"] = (res.brecha_por_cliente_ic95_lo > 0) | (res.brecha_por_cliente_ic95_hi < 0)
    res.to_parquet(CACHE / "medicion_nivel_cliente_nov26.parquet", index=False)
    print(res.shape)
    return res


if __name__ == "__main__":
    main()
