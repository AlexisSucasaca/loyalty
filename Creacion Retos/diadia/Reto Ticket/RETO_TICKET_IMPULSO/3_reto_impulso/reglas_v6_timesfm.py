"""Reglas de exigencia del v6 (Reto_escalas_v6), solo con TimesFM P60/P70 y con reto mínimo. Lo corre el notebook 2 una vez por grupo.
No se corre solo: necesita ARCHIVO_CSV (y opcionalmente RETO_MINIMO) en sus variables globales."""


# ======================================== 0. Parámetros y funciones
import os, re, glob
import numpy as np
import pandas as pd

# ── Entrada: el CSV del mes ──────────────────────────────────────────────────
ARCHIVO_CSV = globals().get("ARCHIVO_CSV")   # lo pone el notebook 2: el CSV de cada grupo de categorías
# ─────────────────────────────────────────────────────────────────────────────

# ── Método ───────────────────────────────────────────────────────────────────
RECALCULAR_ESTABLE = True          # estable se calcula con la venta del grupo (CV de 12 meses, P35 de su DEX)
PCT_ESTABLE = 0.35                 # estable = CV de 12 meses <= este percentil de su DEX
MIN_HISTORIA = 6                   # meses desde la primera compra para poder ser estable
CREC_ESCALA = {1: 0.09, 2: 0.27}   # no estables: base x (1 + crecimiento)
PESO_3M = 0.25                     # base = PESO_3M x prom. 3 meses + (1 - PESO_3M) x prom. 6 meses

# ── Banda de seguridad, etapa A (%, frente al promedio 3m) ───────────────────
BANDA = {1: (0.05, 0.15), 2: (0.15, 0.30)}
USAR_BANDA_CELDA = True            # ancho de la banda según la volatilidad de la celda (DEX x seg. transaccional x seg. estratégico)
N_MIN_CELDA = 30
F_MIN, F_MAX = 0.75, 1.50
PISO_BANDA = 0.0

# ── Banda de seguridad, etapa B (S/, límite duro sobre el promedio 3m) ───────
USAR_LIMITE_GRILLA = True
LIM_PCT = {"piso": 0.35, "techo": 0.90}   # percentiles del incremento (S/) de la grilla
N_MIN_GRILLA = 30                         # clientes mínimos para usar la grilla; si no, seg. transaccional; si no, DEX
GAP_INC_MIN = {1: 0.02, 2: 0.05}          # el techo en S/ no baja el reto de (piso de la banda del segmento - GAP) sobre el prom. 3m

# ── Escalera por segmento transaccional ──────────────────────────────────────
USAR_BANDA_SEGMENTO = True                # False: banda y reglas únicas (como en v4)
SEG_ORDEN = ["1 Oro+", "2 Oro", "3 Plata", "4 Bronce"]    # de menor a mayor exigencia
META_SEG = {                              # centro de la banda en % sobre el prom. 3m, por segmento y escala
    "1 Oro+":   {1: 0.060, 2: 0.14},
    "2 Oro":    {1: 0.075, 2: 0.18},
    "3 Plata":  {1: 0.090, 2: 0.22},
    "4 Bronce": {1: 0.105, 2: 0.26},
}
ANCHO_BANDA = {1: 0.03, 2: 0.05}          # semiancho de la banda del segmento alrededor de su meta (la banda única usa +-5 y +-7.5)
CREC_SEG = {                              # reglas (no estables): base x (1 + crecimiento); ponderado ~ +9% / +27% como antes
    "1 Oro+":   {1: 0.065, 2: 0.21},
    "2 Oro":    {1: 0.080, 2: 0.25},
    "3 Plata":  {1: 0.095, 2: 0.29},
    "4 Bronce": {1: 0.110, 2: 0.33},
}
BOCA_ALIAS = {"MM": "BO"}                 # bocas que usan la grilla de otra boca (MM tiene 1 cliente: usa la grilla de BO)
FACTOR_SOLO_TECHO = True                  # el factor de volatilidad ensancha solo el techo de la banda del segmento; el piso queda fijo
CALIBRAR_TOTAL = True                     # desplaza las metas y las reglas por igual para que el reto total de cada escala iguale al de la banda única
SHIFT = {1: 0.0, 2: 0.0}                  # desplazamiento (fracción) que se suma a META_SEG y CREC_SEG; lo fija la calibración
USAR_BOCA = True                          # la grilla (límites y volatilidad) va por boca de salida
N_ORIGENES = 12                           # meses de historia para el diagnóstico de crecimiento real por segmento

# ── Solo TimesFM y reto mínimo ─────────────────────────────────────────────────
SOLO_TIMESFM = True                       # todos los clientes: escala 1 = P60 y escala 2 = P70 (sin reglas de promedio)
RETO_MINIMO = globals().get("RETO_MINIMO", {1: 20.0, 2: 22.0})   # S/: ningún cliente queda con un reto menor (al final de todo)
SIN_DEX = "Sin venta en las 3 DEX"        # clientes sin historia en las 3 DEX: reciben el reto mínimo

# ── Reporte ──────────────────────────────────────────────────────────────────
ESC_EXIGENCIA = 1                  # escala de las columnas "exigencia vs ..." de la hoja Reto
EJES = {"mes previo": "venta_ult", "prom 3m": "prom_3m", "año pasado": "venta_aa"}   # nombre del eje -> columna de referencia
pd.set_option("display.width", 220); pd.set_option("display.max_columns", None)
pd.set_option("display.float_format", "{:,.1f}".format)

MESES = ["ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sep", "oct", "nov", "dic"]
def mes_txt(p): return f"{MESES[p.month - 1]}-{str(p.year)[2:]}"

def clasificar_y_regla(W, corte_cv=None):
    """W: venta mensual cliente x mes (columnas Period), NaN antes de su primera compra.
    Devuelve por cliente: CV, si es estable, la regla de promedio (escalas 1 y 2) y las referencias de exigencia."""
    U12 = [ULTIMO_CERRADO - i for i in range(11, -1, -1)]
    m12 = W.reindex(columns=U12)
    hist = W.loc[:, :ULTIMO_CERRADO].notna().sum(axis=1)
    v6 = m12.iloc[:, -6:].fillna(0).to_numpy()
    r = pd.DataFrame(index=W.index)
    r["meses_historia"] = hist
    r["compras_3m"] = (m12.iloc[:, -3:].fillna(0) > 0).sum(axis=1)
    r["cv_12m"] = m12.std(axis=1, ddof=0) / m12.mean(axis=1)
    r["prom_3m"] = m12.iloc[:, -3:].fillna(0).mean(axis=1)
    r["prom_6m"] = v6.mean(axis=1)
    r["venta_ult"] = m12.iloc[:, -1].fillna(0)
    r["venta_aa"] = W.reindex(columns=[MES_AA]).iloc[:, 0].fillna(0)
    puede = (r["compras_3m"] >= 3) & (r["meses_historia"] >= MIN_HISTORIA) & r["cv_12m"].notna()
    if corte_cv is None:
        corte_cv = r.loc[puede, "cv_12m"].quantile(PCT_ESTABLE)
    r["estable"] = puede & (r["cv_12m"] <= corte_cv)
    r["base_regla"] = PESO_3M * r["prom_3m"] + (1 - PESO_3M) * r["prom_6m"]
    for e, g in CREC_ESCALA.items():
        r[f"regla_esc{e}"] = r["base_regla"] * (1 + g)
    return r, corte_cv

def factor_ancho(ref, obj):
    """Factor del ancho de la banda: CV mediano de la celda / CV mediano de la DEX, entre F_MIN y F_MAX.
    Celdas, de la más fina a la más gruesa (cada una solo con al menos N_MIN_CELDA clientes): boca x seg_t x seg_e, boca x seg_t, boca,
    seg_t x seg_e, seg_t; si ninguna alcanza, 1."""
    d = ref[ref["cv_12m"].notna() & (ref["prom_3m"] > 0)]
    med_dex = d["cv_12m"].median()
    f = pd.Series(np.nan, index=obj.index)
    niveles = [["boca", "seg_t", "seg_e"], ["boca", "seg_t"], ["boca"], ["seg_t", "seg_e"], ["seg_t"]] if USAR_BOCA else [["seg_t", "seg_e"], ["seg_t"]]
    for niv in niveles:
        g = d.groupby(niv)["cv_12m"].agg(["median", "size"])
        g = g.loc[g["size"] >= N_MIN_CELDA, "median"]
        llave = pd.MultiIndex.from_frame(obj[niv]) if len(niv) > 1 else pd.Index(obj[niv[0]])
        f = f.fillna(pd.Series(g.reindex(llave).to_numpy(), index=obj.index))
    return (f / med_dex).fillna(1.0).clip(F_MIN, F_MAX)

def centro_banda(r, e):
    """Centro de la banda en % para cada cliente: la meta de su segmento (+ desplazamiento calibrado) o el centro de la banda global."""
    c0 = sum(BANDA[e]) / 2
    if not USAR_BANDA_SEGMENTO:
        return pd.Series(c0, index=r.index)
    return r["seg_t"].map({s: m[e] + SHIFT[e] for s, m in META_SEG.items()}).astype(float).fillna(c0)

def crecimiento_regla(r, e):
    """Crecimiento de la regla de promedio para cada cliente: el de su segmento (+ desplazamiento calibrado) o el global."""
    if not USAR_BANDA_SEGMENTO:
        return pd.Series(CREC_ESCALA[e], index=r.index)
    return r["seg_t"].map({s: m[e] + SHIFT[e] for s, m in CREC_SEG.items()}).astype(float).fillna(CREC_ESCALA[e])

def topes_seguridad(r, e):
    """Topes en % sobre el prom. 3m que siguen la banda del cliente: (máximo que puede exigir el piso en S/, mínimo del techo en S/)."""
    cen, w0 = r[f"banda_centro_{e}"], r[f"banda_ancho_{e}"]
    return cen + w0, (cen - w0 - GAP_INC_MIN[e]).clip(lower=0)

def armar_reto(r, p60, p70, factor=None):
    """Reto base (modelo para estables y perfectos, reglas para el resto) llevado a la banda en % de su segmento (etapa A).
    Sin banda si el cliente no compró en los últimos 3 meses."""
    r = r.copy()
    r["p60"], r["p70"] = p60.reindex(r.index), p70.reindex(r.index)
    r["grupo"] = np.where(r["estable"], "Estable", "No estable")
    usa_modelo = pd.Series(True, index=r.index) if SOLO_TIMESFM else (r["estable"] | r["perfecto"])
    r["metodo"] = np.where(usa_modelo, "TimesFM", "Promedio + %")
    con3m = r["prom_3m"] > 0
    fac = factor.reindex(r.index).fillna(1.0) if (USAR_BANDA_CELDA and factor is not None) else pd.Series(1.0, index=r.index)
    r["factor_ancho"] = fac
    for e in BANDA:
        r[f"regla_esc{e}"] = r["base_regla"] * (1 + crecimiento_regla(r, e))
        sin = pd.Series(np.where(usa_modelo, r[{1: "p60", 2: "p70"}[e]], r[f"regla_esc{e}"]), index=r.index)
        cen = centro_banda(r, e)
        if USAR_BANDA_SEGMENTO:
            w0 = ANCHO_BANDA[e]
            w_piso = pd.Series(w0, index=r.index) if FACTOR_SOLO_TECHO else w0 * fac
        else:
            w0 = (BANDA[e][1] - BANDA[e][0]) / 2
            w_piso = w0 * fac
        w_techo = w0 * fac
        r[f"banda_centro_{e}"], r[f"banda_ancho_{e}"] = cen, w0
        piso = r["prom_3m"] * (1 + (cen - w_piso).clip(lower=PISO_BANDA))
        techo = r["prom_3m"] * (1 + cen + w_techo)
        r[f"escala_{e}_sin_banda"] = sin
        r[f"escala_{e}"] = sin.where(~con3m, sin.clip(piso, techo))
        r[f"banda_esc{e}"] = np.select([con3m & (sin < piso - 0.005), con3m & (sin > techo + 0.005)], ["subió al mínimo", "bajó al máximo"], "")
    r["escala_2"] = np.maximum(r["escala_2"], r["escala_1"])
    return r

def percentiles_grilla(ref, obj, col, e):
    """P35 y P90 del incremento (reto de la escala e - columna `col`) de cada grilla de `ref`, asignados a los clientes de `obj`.
    La grilla va por boca de salida. Niveles, de más fino a más grueso, cada uno solo con al menos N_MIN_GRILLA clientes:
    boca x grilla, boca x transaccional, boca, grilla (todas las bocas), transaccional; si ninguno alcanza, toda la DEX."""
    base = ref[ref[col] > 0]
    tmp = pd.DataFrame({"inc": base[f"escala_{e}"] - base[col], "seg_t": base["seg_t"], "seg_e": base["seg_e"], "boca": base["boca"]}).dropna(subset=["inc"])
    niveles = [(["boca", "seg_t", "seg_e"], "boca × grilla"), (["boca", "seg_t"], "boca × transaccional"), (["boca"], "boca"),
               (["seg_t", "seg_e"], "grilla (todas las bocas)"), (["seg_t"], "seg. transaccional")]
    if not USAR_BOCA:
        niveles = [(["seg_t", "seg_e"], "grilla"), (["seg_t"], "seg. transaccional")]
    piso = pd.Series(np.nan, index=obj.index); techo = piso.copy(); nivel = pd.Series("DEX", index=obj.index)
    for niv, etq in niveles:
        g = tmp.groupby(niv)["inc"].agg(n="size", lo=lambda s: s.quantile(LIM_PCT["piso"]), hi=lambda s: s.quantile(LIM_PCT["techo"]))
        g = g[g["n"] >= N_MIN_GRILLA]
        llave = pd.MultiIndex.from_frame(obj[niv]) if len(niv) > 1 else pd.Index(obj[niv[0]])
        lo = pd.Series(g["lo"].reindex(llave).to_numpy(), index=obj.index)
        hi = pd.Series(g["hi"].reindex(llave).to_numpy(), index=obj.index)
        usar = piso.isna() & lo.notna()
        piso, techo, nivel = piso.where(~usar, lo), techo.where(~usar, hi), nivel.where(~usar, etq)
    return pd.DataFrame({"piso": piso.fillna(tmp["inc"].quantile(LIM_PCT["piso"])),
                         "techo": techo.fillna(tmp["inc"].quantile(LIM_PCT["techo"])), "nivel": nivel})

def limites_grilla(ref, obj):
    """Piso y techo del incremento (S/ sobre el prom. 3m) para cada cliente de `obj`."""
    out = pd.DataFrame(index=obj.index)
    for e in (1, 2):
        t = percentiles_grilla(ref, obj, "prom_3m", e)
        out[f"inc_piso_{e}"], out[f"inc_techo_{e}"], out[f"lim_nivel_{e}"] = t["piso"], t["techo"], t["nivel"]
    return out

def acotar_incremento(r, lim):
    """Etapa B: acota el incremento (reto - prom. 3m) a [piso, techo] de su grilla, con los dos topes de seguridad en %."""
    r = r.copy()
    for c in lim.columns:
        r[c] = lim[c]
    con3m = r["prom_3m"] > 0
    for e in (1, 2):
        r[f"escala_{e}_pre_grilla"] = r[f"escala_{e}"]
        inc = r[f"escala_{e}"] - r["prom_3m"]
        if USAR_LIMITE_GRILLA:
            riel, inc_min = topes_seguridad(r, e)
            piso = np.minimum(r[f"inc_piso_{e}"], r["prom_3m"] * riel)
            techo = np.maximum(r[f"inc_techo_{e}"], r["prom_3m"] * inc_min)
            nuevo = inc.clip(piso, techo)
        else:
            nuevo = inc
        r[f"lim_grilla_esc{e}"] = np.select([con3m & (nuevo - inc > 0.005), con3m & (inc - nuevo > 0.005)], ["subió al piso", "bajó al techo"], "")
        r[f"escala_{e}"] = (r["prom_3m"] + nuevo).where(con3m, r[f"escala_{e}"])
    r["escala_2"] = np.maximum(r["escala_2"], r["escala_1"])
    sin_pron = r["escala_1"].isna()
    for e in (1, 2):                                                   # reto mínimo en S/ (al final de todo)
        r[f"min_esc{e}"] = np.where(r[f"escala_{e}"].isna() | (r[f"escala_{e}"] < RETO_MINIMO[e] - 0.005), f"subió al mínimo S/ {RETO_MINIMO[e]:g}", "")
        r[f"escala_{e}"] = np.fmax(r[f"escala_{e}"], RETO_MINIMO[e])
    r["escala_2"] = np.maximum(r["escala_2"], r["escala_1"])
    r["revisar"] = np.select(
        [sin_pron, r["prom_6m"] <= 0, r["min_esc1"] != "", r["escala_2"] > 3 * r["prom_6m"]],
        ["Sin pronóstico (no compra el grupo): reto mínimo", "Sin compra en 6 meses", "Subió al reto mínimo", "Escala 2 mayor a 3x su promedio de 6 meses"], "")
    return r

def semaforo(r, ref):
    """Exigencia de cada cliente contra los tres ejes: incremento en S/ y en %, y semáforo frente al P35-P90 del incremento de su grilla
    (percentiles calculados sobre `ref`, el reto antes del límite duro)."""
    r = r.copy()
    for e in (1, 2):
        for lbl, col in EJES.items():
            t = percentiles_grilla(ref, r, col, e)
            inc = r[f"escala_{e}"] - r[col]
            r[f"inc_{e}_{col}"] = inc.where(r[col] > 0)
            r[f"pct_{e}_{col}"] = (r[f"escala_{e}"] / r[col] - 1).where(r[col] > 0)
            r[f"sem_piso_{e}_{col}"], r[f"sem_techo_{e}_{col}"] = t["piso"], t["techo"]
            r[f"sem_{e}_{col}"] = np.select([r[col] <= 0, r[f"escala_{e}"].isna(), inc < t["piso"] - 0.005, inc > t["techo"] + 0.005],
                                            ["sin referencia", "sin reto", "bajo P35", "sobre P90"], "dentro")
    return r

def resumen_exigencia(d, por, e):
    """Cuadro resumen de la exigencia de la escala e, por grupo y por eje."""
    filas = {}
    for k, s in d.groupby(por):
        fila = {("general", "clientes"): len(s), ("general", "venta prom. 3m S/ (media)"): s["prom_3m"].mean()}
        for lbl, col in EJES.items():
            x = s[(s[col] > 0) & s[f"escala_{e}"].notna()]
            inc = x[f"escala_{e}"] - x[col]
            fila[(lbl, "clientes con ref.")] = len(x)
            fila[(lbl, "incremento medio S/")] = inc.mean()
            fila[(lbl, "incremento mediana S/")] = inc.median()
            fila[(lbl, "% ponderado")] = (x[f"escala_{e}"].sum() / x[col].sum() - 1) * 100 if len(x) else np.nan
            fila[(lbl, "% mediana por cliente")] = ((x[f"escala_{e}"] / x[col] - 1) * 100).median()
            fila[(lbl, "% dentro P35-P90")] = (x[f"sem_{e}_{col}"] == "dentro").mean() * 100 if len(x) else np.nan
        filas[k if isinstance(k, tuple) else (k,)] = fila
    t = pd.DataFrame.from_dict(filas, orient="index")
    t.index = pd.MultiIndex.from_tuples(t.index, names=por)
    t.columns = pd.MultiIndex.from_tuples(t.columns)
    return t

def resumen_completo(d, e):
    """Por DEX x segmento transaccional, con total por DEX y total general."""
    partes = []
    for dex in d["dex"].drop_duplicates():
        sub = d[d["dex"] == dex]
        partes.append(resumen_exigencia(sub, ["dex", "seg_t"], e))
        partes.append(resumen_exigencia(sub.assign(seg_t="(total DEX)"), ["dex", "seg_t"], e))
    partes.append(resumen_exigencia(d.assign(dex="Todas las DEX", seg_t="(total)"), ["dex", "seg_t"], e))
    return pd.concat(partes)

def tabla_limites(d):
    """Piso y techo (S/) por grilla y por eje, nivel usado en el límite duro y clientes movidos."""
    g = d.groupby(["dex", "boca", "seg_t", "seg_e"])
    t = pd.DataFrame({"clientes": g.size()})
    for e in (1, 2):
        for lbl, col in EJES.items():
            t[f"esc {e} · {lbl} · piso S/ (P{int(LIM_PCT['piso'] * 100)})"] = g[f"sem_piso_{e}_{col}"].first()
            t[f"esc {e} · {lbl} · techo S/ (P{int(LIM_PCT['techo'] * 100)})"] = g[f"sem_techo_{e}_{col}"].first()
        t[f"esc {e} · nivel del límite duro"] = g[f"lim_nivel_{e}"].first()
        t[f"esc {e} · suben al piso"] = g[f"lim_grilla_esc{e}"].apply(lambda s: int((s == "subió al piso").sum()))
        t[f"esc {e} · bajan al techo"] = g[f"lim_grilla_esc{e}"].apply(lambda s: int((s == "bajó al techo").sum()))
    return t

def efecto_limites(d, por):
    """Efecto del límite duro: clientes que mueve, reto total y % sobre el prom. 3m, antes y después."""
    filas = []
    for k, s in d.groupby(por):
        for e in (1, 2):
            m = (s["prom_3m"] > 0) & s[f"escala_{e}"].notna()
            s2, a, b = s[m], s.loc[m, f"escala_{e}_pre_grilla"], s.loc[m, f"escala_{e}"]
            x0, x1 = (a / s2["prom_3m"] - 1) * 100, (b / s2["prom_3m"] - 1) * 100
            filas.append({"grupo": k, "escala": e, "clientes": int(m.sum()),
                          "% suben al piso": (s2[f"lim_grilla_esc{e}"] == "subió al piso").mean() * 100,
                          "% bajan al techo": (s2[f"lim_grilla_esc{e}"] == "bajó al techo").mean() * 100,
                          "reto total vs antes %": (b.sum() / a.sum() - 1) * 100,
                          "incremento medio S/ antes": (a - s2["prom_3m"]).mean(), "incremento medio S/ después": (b - s2["prom_3m"]).mean(),
                          "% vs 3m P5 antes": x0.quantile(.05), "% vs 3m P50 antes": x0.median(), "% vs 3m P95 antes": x0.quantile(.95),
                          "% vs 3m P5 después": x1.quantile(.05), "% vs 3m P50 después": x1.median(), "% vs 3m P95 después": x1.quantile(.95)})
    return pd.DataFrame(filas).set_index(["grupo", "escala"])

def escalera(d):
    """Mediana del % de incremento sobre el prom. 3m por segmento transaccional, por DEX, tipo de cliente y escala.
    `creciente` = True si la mediana sube de Oro+ a Bronce en los 4 segmentos."""
    filas = []
    for dex in list(d["dex"].drop_duplicates()) + ["Todas"]:
        sub = d if dex == "Todas" else d[d["dex"] == dex]
        for tipo in ["Estable", "No estable", "Todos"]:
            s2 = sub if tipo == "Todos" else sub[sub["grupo"] == tipo]
            for e in (1, 2):
                fila = {"dex": dex, "tipo": tipo, "escala": e}
                for seg in SEG_ORDEN:
                    x = s2[(s2["seg_t"] == seg) & (s2["prom_3m"] > 0) & s2[f"escala_{e}"].notna()]
                    fila[seg] = (x[f"escala_{e}"] / x["prom_3m"] - 1).median() * 100 if len(x) else np.nan
                    fila[f"n {seg}"] = len(x)
                v = [fila[s] for s in SEG_ORDEN]
                fila["creciente"] = bool(not np.isnan(v).any() and all(v[k] < v[k + 1] for k in range(len(v) - 1)))
                filas.append(fila)
    return pd.DataFrame(filas).set_index(["dex", "tipo", "escala"])

def comparar_segmentos(base, nuevo):
    """Esfuerzo total (% ponderado = suma de retos / suma del prom. 3m - 1 y S/) por segmento: banda única vs escalera."""
    filas = []
    for seg in SEG_ORDEN + ["(otros)", "Total"]:
        if seg == "Total":
            ix = nuevo.index
        elif seg == "(otros)":
            ix = nuevo.index[~nuevo["seg_t"].isin(SEG_ORDEN)]
        else:
            ix = nuevo.index[nuevo["seg_t"] == seg]
        ix = ix[(nuevo.loc[ix, "prom_3m"] > 0).to_numpy()]
        if len(ix) == 0:
            continue
        m3 = nuevo.loc[ix, "prom_3m"].sum()
        fila = {"segmento": seg, "clientes": len(ix), "venta prom. 3m S/": m3}
        for e in (1, 2):
            a, b = base.loc[ix, f"escala_{e}"].sum(), nuevo.loc[ix, f"escala_{e}"].sum()
            fila[f"esc {e} % ponderado banda única"] = (a / m3 - 1) * 100
            fila[f"esc {e} % ponderado escalera"] = (b / m3 - 1) * 100
            fila[f"esc {e} cambio total S/"] = b - a
        filas.append(fila)
    return pd.DataFrame(filas).set_index("segmento")

def diagnostico_historico(W, meta_df):
    """Crecimiento REAL por DEX x segmento en los últimos N_ORIGENES meses: venta del mes t+H frente al prom. 3m hasta t, y % de
    clientes que habría alcanzado la meta de su segmento (escalas 1 y 2). El segmento es el del último cierre."""
    partes = []
    for i in range(N_ORIGENES):
        t = ULTIMO_CERRADO - H - i
        real = W.reindex(columns=[t + H]).iloc[:, 0].fillna(0)
        p3 = W.reindex(columns=[t - 2, t - 1, t]).fillna(0).mean(axis=1)
        d = pd.DataFrame({"dex": meta_df["dex"], "seg_t": meta_df["seg_t"], "real": real, "p3": p3})
        partes.append(d[d["p3"] > 0].assign(origen=str(t)))
    h = pd.concat(partes)
    h = h[h["seg_t"].isin(META_SEG.keys())].copy()
    h["g"] = h["real"] / h["p3"] - 1
    for e in (1, 2):
        meta = h["seg_t"].map({s: m[e] + SHIFT[e] for s, m in META_SEG.items()})
        h[f"hit{e}"] = h["real"] >= h["p3"] * (1 + meta)
    t = h.groupby(["dex", "seg_t"]).agg(observaciones=("g", "size"), crecimiento_mediano=("g", lambda s: s.median() * 100),
                                         P25=("g", lambda s: s.quantile(.25) * 100), P75=("g", lambda s: s.quantile(.75) * 100),
                                         alcanza_esc1=("hit1", lambda s: s.mean() * 100), alcanza_esc2=("hit2", lambda s: s.mean() * 100))
    t.columns = ["observaciones", "crecimiento real mediano %", "P25 %", "P75 %", "% que alcanza la meta esc. 1", "% que alcanza la meta esc. 2"]
    return t


def total_reto(d, e):
    """Reto total de la escala e (clientes con prom. 3m > 0), para calibrar el esfuerzo total."""
    m = (d["prom_3m"] > 0) & d[f"escala_{e}"].notna()
    return d.loc[m, f"escala_{e}"].sum()

def movidos_banda(d):
    """% de clientes que la banda en % (etapa A) sube al piso o baja al techo, por DEX, tipo de cliente y segmento."""
    filas = []
    for (dex, tipo, seg), s in d[d["seg_t"].isin(SEG_ORDEN)].groupby(["dex", "grupo", "seg_t"]):
        fila = {"dex": dex, "tipo": tipo, "segmento": seg, "clientes": len(s)}
        for e in (1, 2):
            fila[f"esc {e} sube al piso de la banda %"] = (s[f"banda_esc{e}"] == "subió al mínimo").mean() * 100
            fila[f"esc {e} baja al techo de la banda %"] = (s[f"banda_esc{e}"] == "bajó al máximo").mean() * 100
        filas.append(fila)
    return pd.DataFrame(filas).set_index(["dex", "tipo", "segmento"])


# ======================================== 1. Leer el CSV
if ARCHIVO_CSV is None:
    archivos = sorted(glob.glob("retos/*/base_reto_*.csv"))
    assert archivos, "No hay ningún base_reto_*.csv dentro de retos/: poner la ruta en ARCHIVO_CSV"
    ARCHIVO_CSV = archivos[-1]
m = re.search(r"base_reto_(\d{4})_(\d{2})\.csv$", ARCHIVO_CSV)
assert m, "El nombre del CSV debe ser base_reto_AAAA_MM.csv"
MES_RETO = pd.Period(f"{m.group(1)}-{m.group(2)}", "M")
TAG = f"{MES_RETO.year}_{MES_RETO.month:02d}"
CARPETA = os.path.dirname(ARCHIVO_CSV) or "."

df = pd.read_csv(ARCHIVO_CSV, dtype={"cod_cliente_dex": str}, encoding="utf-8-sig")
ORDEN_EXCEL = df["cod_cliente_dex"].tolist()                    # el orden del Excel de entrada
SIN = df[df["dex"] == SIN_DEX].copy()                           # sin historia en las 3 DEX: reciben el reto mínimo
df = df[df["dex"] != SIN_DEX].copy()
necesarias = ["cod_cliente_dex", "dex", "des_segmento_transaccional", "des_segmento_estrategico", "flg_cliente_perfecto", "p60", "p70", "estable"]
faltan = [c for c in necesarias if c not in df.columns]
assert not faltan, f"Al CSV le faltan columnas: {faltan}"
cols_venta = [c for c in df.columns if re.fullmatch(r"venta_\d{4}_\d{2}", c)]
meses = [pd.Period(c[6:].replace("_", "-"), "M") for c in cols_venta]
ULTIMO_CERRADO = max(meses)
H = MES_RETO.ordinal - ULTIMO_CERRADO.ordinal
assert 1 <= H <= 3, f"Horizonte raro: reto {MES_RETO} con último cierre {ULTIMO_CERRADO}"
MES_AA = MES_RETO - 12
ETQ_3M = f"{mes_txt(ULTIMO_CERRADO - 2)} a {mes_txt(ULTIMO_CERRADO)}"
print(f"CSV: {ARCHIVO_CSV} · {len(df):,} clientes · reto {mes_txt(MES_RETO)} · último cerrado {mes_txt(ULTIMO_CERRADO)} · horizonte {H} · año ant. {mes_txt(MES_AA)} · prom. 3m = {ETQ_3M}")

df["k"] = df["cod_cliente_dex"].str.strip().str.lstrip("0")
assert not df.duplicated(["dex", "k"]).any(), "Hay clientes repetidos dentro de una DEX"
assert not df["k"].duplicated().any(), "Hay clientes en más de una DEX"
df = df.set_index("k")
W = df[cols_venta].copy()
W.columns = meses
W = W.sort_index(axis=1)
META = pd.DataFrame({
    "cod_cliente_dex": df["cod_cliente_dex"], "dex": df["dex"],
    "seg_t": df["des_segmento_transaccional"].fillna("(sin segmento)"), "seg_e": df["des_segmento_estrategico"].fillna("(sin segmento)"),
    "perfecto": df["flg_cliente_perfecto"].fillna(0).astype(int).eq(1), "p60": df["p60"], "p70": df["p70"],
    "estable_csv": df["estable"].astype(str).str.lower().eq("true"),
    "boca_origen": df["cod_boca_salida"].fillna("(sin boca)") if "cod_boca_salida" in df.columns else "BO",
})
META["boca"] = META["boca_origen"].replace(BOCA_ALIAS)          # boca que define la grilla
display(META.groupby(["dex", "boca_origen"]).size().unstack(fill_value=0).rename_axis(columns="clientes por boca (MM usa la grilla de BO)"))
display(META.groupby("dex").agg(clientes=("cod_cliente_dex", "size"), perfectos=("perfecto", "sum"), estables_csv=("estable_csv", "sum"),
                                sin_pronostico=("p60", lambda s: int(s.isna().sum())), sin_segmento=("seg_t", lambda s: int((s == "(sin segmento)").sum()))))
if "prom_3m" in df.columns:
    chk = W.reindex(columns=[ULTIMO_CERRADO - 2, ULTIMO_CERRADO - 1, ULTIMO_CERRADO]).fillna(0).mean(axis=1)
    dif = (chk - df["prom_3m"]).abs().max()
    print(f"Chequeo: promedio 3m recalculado vs CSV, diferencia máxima S/ {dif:.3f}")
    assert dif < 0.5, "El promedio 3m recalculado no coincide con el del CSV: revisar el archivo"

# ======================================== 2. Reto: método, escalera calibrada, banda, límite duro y semáforo
def construir(usar_seg, verbose=False, shift=None, rapido=False):
    """Pipeline completo. `usar_seg` activa la escalera por segmento; `shift` fija el desplazamiento de las metas; `rapido` omite el semáforo."""
    global USAR_BANDA_SEGMENTO, SHIFT
    previo = (USAR_BANDA_SEGMENTO, SHIFT)
    USAR_BANDA_SEGMENTO = usar_seg
    if shift is not None:
        SHIFT = shift
    try:
        pre, partes = {}, []
        for dex, d in META.groupby("dex", sort=False):
            rc, corte = clasificar_y_regla(W.reindex(d.index))
            if not RECALCULAR_ESTABLE:
                rc["estable"] = d["estable_csv"].reindex(rc.index).fillna(False)
            rc["perfecto"] = d["perfecto"]
            rc["seg_t"], rc["seg_e"], rc["boca"] = d["seg_t"], d["seg_e"], d["boca"]
            rc["boca_origen"] = d["boca_origen"]
            fac = factor_ancho(rc, rc)
            pre[dex] = armar_reto(rc, d["p60"], d["p70"], factor=fac)
            fin = acotar_incremento(pre[dex], limites_grilla(pre[dex], pre[dex]))
            partes.append((fin if rapido else semaforo(fin, pre[dex])).assign(dex=dex))
            if verbose:
                print(f"{dex}: corte CV de estable {corte:.1%} · estables {int(rc['estable'].sum()):,} · perfectos {int(rc['perfecto'].sum()):,} · "
                      f"modelo {int((pre[dex]['metodo'] == 'TimesFM').sum()):,} · reglas {int((pre[dex]['metodo'] != 'TimesFM').sum()):,} · factor de ancho {fac.min():.2f} a {fac.max():.2f}")
        out = pd.concat(partes)
        out["cod_cliente_dex"] = META["cod_cliente_dex"].reindex(out.index)
        return out, pre
    finally:
        USAR_BANDA_SEGMENTO, SHIFT = previo

def calibrar_shift(objetivo, tol=1e-4):
    """Desplazamiento común (fracción) de las metas y las reglas por escala, tal que el reto total iguale `objetivo` (bisección)."""
    shift = {1: 0.0, 2: 0.0}
    for e in (1, 2):
        lo, hi = -0.08, 0.12
        for _ in range(16):
            mid = (lo + hi) / 2
            tot = total_reto(construir(True, shift={**shift, e: mid}, rapido=True)[0], e)
            if abs(tot / objetivo[e] - 1) < tol:
                lo = hi = mid
                break
            lo, hi = (mid, hi) if tot < objetivo[e] else (lo, mid)
        shift[e] = (lo + hi) / 2
    return shift

R_glob, _ = construir(False)          # banda y reglas únicas
SHIFT_CAL = {1: 0.0, 2: 0.0}
if CALIBRAR_TOTAL and USAR_BANDA_SEGMENTO:
    objetivo = {e: total_reto(R_glob, e) for e in (1, 2)}
    SHIFT_CAL = calibrar_shift(objetivo)
    SHIFT = SHIFT_CAL
    print(f"Calibración del total: desplazamiento de las metas {SHIFT_CAL[1] * 100:+.2f} pp (escala 1) y {SHIFT_CAL[2] * 100:+.2f} pp (escala 2)")
    print("Metas efectivas (escala 1 / escala 2):", {s: (round((m[1] + SHIFT[1]) * 100, 1), round((m[2] + SHIFT[2]) * 100, 1)) for s, m in META_SEG.items()})
R, PRE = construir(USAR_BANDA_SEGMENTO, verbose=True)

# ── validaciones ──
con = R["escala_1"].notna()
assert (R.loc[con, "escala_2"] >= R.loc[con, "escala_1"] - 0.01).all(), "Hay escala 2 menor que la escala 1"
assert R["metodo"].eq("TimesFM").all(), "Hay clientes que no usan TimesFM"
assert R["escala_1"].notna().all() and (R["escala_1"] >= RETO_MINIMO[1] - 0.01).all(), "Hay clientes sin reto o bajo el mínimo en la escala 1"
assert (R["escala_2"] >= RETO_MINIMO[2] - 0.01).all(), "Hay clientes bajo el mínimo en la escala 2"
if USAR_LIMITE_GRILLA:
    for e in (1, 2):
        m = (R["prom_3m"] > 0) & R[f"escala_{e}"].notna()
        riel, inc_min = topes_seguridad(R, e)
        inc = (R[f"escala_{e}"] - R["prom_3m"])[m]
        piso = np.minimum(R[f"inc_piso_{e}"], R["prom_3m"] * riel)[m]
        techo = np.maximum(R[f"inc_techo_{e}"], R["prom_3m"] * inc_min)[m]
        ok = ((inc >= piso - 0.01) & (inc <= techo + 0.01)) | ((e == 2) & (R.loc[m, "escala_2"] <= R.loc[m, "escala_1"] + 0.01)) | (R.loc[m, f"min_esc{e}"] != "")   # la escala 2 puede igualar a la 1
        assert ok.all(), f"Escala {e}: hay incrementos fuera del piso/techo"
if CALIBRAR_TOTAL and USAR_BANDA_SEGMENTO:
    for e in (1, 2):
        dif = total_reto(R, e) / total_reto(R_glob, e) - 1
        print(f"Escala {e}: reto total con escalera vs banda única {dif * 100:+.3f}%")
        assert abs(dif) < 0.002, f"La calibración no igualó el total de la escala {e}"
print("Validaciones OK · " + " · ".join(f"escala {e}: {int((R[f'min_esc{e}'] != '').sum()):,} suben al mínimo S/ {RETO_MINIMO[e]:g}" for e in (1, 2)))
display(pd.crosstab([R["dex"], R["perfecto"].map({True: "perfecto", False: "no perfecto"})], [R["grupo"], R["metodo"]], margins=True))
display(pd.crosstab([R["dex"], R["boca_origen"]], R["lim_nivel_1"], margins=True).rename_axis(columns="nivel de la grilla (escala 1)"))

# ======================================== 3. Resúmenes
RES = {e: resumen_completo(R, e) for e in (1, 2)}
for e in (1, 2):
    print(f"\n=== Escala {e}: exigencia por DEX x segmento transaccional ===")
    display(RES[e].round(1))

print("\n=== Semáforo: % de clientes por eje (incremento frente al P35-P90 de su grilla) ===")
for e in (1, 2):
    for lbl, col in EJES.items():
        t = pd.crosstab(R["dex"], R[f"sem_{e}_{col}"], normalize="index") * 100
        print(f"Escala {e} · vs {lbl}"); display(t.round(1))

print("\n=== Efecto del límite duro en S/ (antes = reto base + banda en %) ===")
display(efecto_limites(R, "dex").round(1))
display(efecto_limites(R, ["dex", "seg_t"]).round(1))

print("\n=== Escalera: mediana del % de incremento sobre el prom 3m, por segmento ===")
ESC_TAB = escalera(R)
display(ESC_TAB.round(1))
fallas = ESC_TAB[~ESC_TAB["creciente"] & (ESC_TAB[[f"n {s}" for s in SEG_ORDEN]].min(axis=1) >= 30)]
print(f"Filas con n >= 30 en los 4 segmentos donde NO crece de Oro+ a Bronce: {len(fallas)} de {int((ESC_TAB[[f'n {s}' for s in SEG_ORDEN]].min(axis=1) >= 30).sum())}")
if len(fallas):
    display(fallas.round(1))

print("\n=== Esfuerzo total por segmento: banda única vs escalera ===")
CMP = comparar_segmentos(R_glob, R)
display(CMP.round(1))

print("\n=== Historia: crecimiento real y % que habría alcanzado la meta de su segmento ===")
HIST = diagnostico_historico(W, META)
display(HIST.round(1))


print("\n=== Banda en %: clientes que sube al piso o baja al techo, por segmento y tipo ===")
MOV = movidos_banda(R)
display(MOV.round(1))


# ======================================== 4. Excel del grupo
from openpyxl.utils import get_column_letter
ETQ = {col: lbl for lbl, col in EJES.items()}
R = R.sort_values(["dex", "cod_cliente_dex"])

# ── Hoja Reto: las 12 columnas pedidas ──
OUT = pd.DataFrame({
    "cod_cliente_dex": R["cod_cliente_dex"], "dex": R["dex"],
    "des_segmento_transaccional": R["seg_t"], "des_segmento_estrategico": R["seg_e"],
    "flg_cliente_perfect": R["perfecto"].astype(int),
    "escala 1": R["escala_1"].round(2), "escala 2": R["escala_2"].round(2),
    "tipo_cliente": np.where(R["grupo"] == "Estable", "estable", "no estable"),
    "tipo_modelo": np.where(R["metodo"] == "TimesFM", "modelo", "reglas"),
    "exigencia vs mes previo": R[f"pct_{ESC_EXIGENCIA}_venta_ult"],
    "exigencia vs prom": R[f"pct_{ESC_EXIGENCIA}_prom_3m"],
    "exigencia vs año pasado": R[f"pct_{ESC_EXIGENCIA}_venta_aa"],
}).reset_index(drop=True)

# ── Hoja Base cliente: exigencia en S/ y % por eje, semáforo y límite aplicado ──
OUT["cod_boca_salida"] = R["boca_origen"].to_numpy()                       # al final: las 12 columnas pedidas quedan igual
BASE_CL = OUT.iloc[:, :9].copy()
BASE_CL.insert(2, "cod_boca_salida", R["boca_origen"].to_numpy())
for col, nombre in (("venta_ult", "venta mes previo S/"), ("prom_3m", "venta prom 3m S/"), ("venta_aa", "venta año pasado S/")):
    BASE_CL[nombre] = R[col].round(2).to_numpy()
BASE_CL["TimesFM P50 (base) S/"] = df["p50"].reindex(R.index).round(2).to_numpy()
BASE_CL["TimesFM P60 S/"], BASE_CL["TimesFM P70 S/"] = R["p60"].round(2).to_numpy(), R["p70"].round(2).to_numpy()
for e in (1, 2):
    BASE_CL[f"esc {e} · reto mínimo"] = R[f"min_esc{e}"].replace("", "no").to_numpy()
for e in (1, 2):
    for lbl, col in EJES.items():
        BASE_CL[f"esc {e} · incremento S/ vs {lbl}"] = R[f"inc_{e}_{col}"].round(2).to_numpy()
        BASE_CL[f"esc {e} · incremento % vs {lbl}"] = R[f"pct_{e}_{col}"].to_numpy()
for e in (1, 2):
    for lbl, col in EJES.items():
        BASE_CL[f"esc {e} · semáforo vs {lbl}"] = R[f"sem_{e}_{col}"].to_numpy()
for e in (1, 2):
    BASE_CL[f"esc {e} · límite aplicado"] = R[f"lim_grilla_esc{e}"].replace("", "ninguno").to_numpy()
    BASE_CL[f"esc {e} · nivel de la grilla"] = R[f"lim_nivel_{e}"].to_numpy()
BASE_CL["revisar"] = R["revisar"].replace("", "OK").to_numpy()

RES_GR = pd.concat({e: resumen_exigencia(R, ["dex", "boca", "seg_t", "seg_e"], e) for e in (1, 2)}, names=["escala"])
RES_BOCA = pd.concat({e: resumen_exigencia(R, ["dex", "boca_origen"], e) for e in (1, 2)}, names=["escala"])
LIM_TAB = tabla_limites(R)
EFECTO = pd.concat([efecto_limites(R, "dex").assign(nivel="DEX").reset_index(),
                    efecto_limites(R, ["dex", "seg_t"]).assign(nivel="DEX x seg. transaccional").reset_index()])
PARAM = pd.DataFrame({"parámetro": ["CSV de entrada", "mes del reto", "último mes cerrado", "horizonte H", "mismo mes año pasado", "promedio 3m",
                                    "método", "centro de la banda esc. 1", "centro de la banda esc. 2", "ancho de banda por celda", "límite duro (S/)",
                                    "N mínimo de la grilla", "tope del piso (riel)", "tope del techo (mínimo)", "semáforo",
                                    "estable: marca del CSV", "escala de las columnas de exigencia"],
                      "valor": [ARCHIVO_CSV, str(MES_RETO), str(ULTIMO_CERRADO), H, str(MES_AA), ETQ_3M,
                                "todos: TimesFM P60 (escala 1) y P70 (escala 2)",
                                {s: m[1] for s, m in META_SEG.items()} if USAR_BANDA_SEGMENTO else BANDA[1],
                                {s: m[2] for s, m in META_SEG.items()} if USAR_BANDA_SEGMENTO else BANDA[2], f"±{ANCHO_BANDA} · {USAR_BANDA_CELDA} ({F_MIN}-{F_MAX})",
                                f"P{int(LIM_PCT['piso'] * 100)}-P{int(LIM_PCT['techo'] * 100)} del incremento de la grilla ({'activo' if USAR_LIMITE_GRILLA else 'apagado'})",
                                N_MIN_GRILLA, "techo nominal de la banda del segmento", f"piso nominal de la banda menos {GAP_INC_MIN}", "P35-P90 contra mes previo, prom 3m y año pasado (no limita)",
                                not RECALCULAR_ESTABLE, ESC_EXIGENCIA]}).astype(str)
PARAM = pd.concat([PARAM, pd.DataFrame({
    "parámetro": ["escalera por segmento (metas base)", "reglas por segmento (no estables)", "ancho de banda del segmento (±)", "factor de volatilidad",
                  "grilla por boca de salida", "calibración del total", "desplazamiento calibrado de las metas"],
    "valor": [str(META_SEG), str(CREC_SEG), str(ANCHO_BANDA), "solo techo" if FACTOR_SOLO_TECHO else "piso y techo", str(USAR_BOCA), str(CALIBRAR_TOTAL),
              f"{SHIFT_CAL[1] * 100:+.2f} pp (escala 1) · {SHIFT_CAL[2] * 100:+.2f} pp (escala 2)"]})], ignore_index=True)

PARAM = pd.concat([PARAM, pd.DataFrame({"parámetro": ["reto mínimo S/ (escala 1, escala 2)", "clientes sin historia en las 3 DEX"],
                                        "valor": [str(RETO_MINIMO), f"{len(SIN):,} (reto mínimo)"]})], ignore_index=True)
if len(SIN):
    extra = pd.DataFrame({"cod_cliente_dex": SIN["cod_cliente_dex"].to_numpy(), "dex": SIN_DEX, "escala 1": RETO_MINIMO[1], "escala 2": RETO_MINIMO[2],
                          "tipo_modelo": "sin historia: reto mínimo"})
    OUT = pd.concat([OUT, extra], ignore_index=True)
    BASE_CL = pd.concat([BASE_CL, extra.assign(revisar="Sin historia en las 3 DEX: reto mínimo")], ignore_index=True)
SALIDA = f"{CARPETA}/RETO_ESCALAS_{TAG}.xlsx"
with pd.ExcelWriter(SALIDA, engine="openpyxl") as xw:
    OUT.to_excel(xw, sheet_name="Reto", index=False)
    BASE_CL.to_excel(xw, sheet_name="Base cliente", index=False)
    fila = 0
    for e in (1, 2):
        pd.DataFrame({f"Escala {e}": []}).to_excel(xw, sheet_name="Resumen exigencia", startrow=fila, index=False)
        RES[e].round(1).to_excel(xw, sheet_name="Resumen exigencia", startrow=fila + 1)
        fila += len(RES[e]) + 6
    RES_GR.round(1).to_excel(xw, sheet_name="Resumen grilla")
    RES_BOCA.round(1).to_excel(xw, sheet_name="Resumen boca")
    MOV.round(1).to_excel(xw, sheet_name="Banda por segmento")
    ESC_TAB.round(1).to_excel(xw, sheet_name="Escalera")
    CMP.round(1).to_excel(xw, sheet_name="Comparacion segmentos")
    HIST.round(1).to_excel(xw, sheet_name="Historia segmento")
    LIM_TAB.round(1).to_excel(xw, sheet_name="Limites grilla")
    EFECTO.round(1).to_excel(xw, sheet_name="Efecto limites", index=False)
    PARAM.to_excel(xw, sheet_name="Parametros", index=False)
    ws = xw.sheets["Reto"]
    ws.freeze_panes = "A2"; ws.auto_filter.ref = ws.dimensions
    for col, ancho, fmt in (("A", 16, "@"), ("B", 14, None), ("C", 26, None), ("D", 26, None), ("E", 20, "0"), ("F", 12, "#,##0.00"),
                            ("G", 12, "#,##0.00"), ("H", 14, None), ("I", 13, None), ("J", 24, "0.0%"), ("K", 18, "0.0%"), ("L", 24, "0.0%")):
        ws.column_dimensions[col].width = ancho
        if fmt:
            for celda in ws[col][1:]:
                celda.number_format = fmt
    wb_ = xw.sheets["Base cliente"]
    wb_.freeze_panes = "C2"; wb_.auto_filter.ref = wb_.dimensions
    for j, nombre in enumerate(BASE_CL.columns, start=1):
        letra = get_column_letter(j)
        wb_.column_dimensions[letra].width = 16 if j > 3 else 18
        fmt = "0.0%" if "incremento %" in nombre else ("#,##0.00" if ("S/" in nombre or nombre.startswith("escala")) else None)
        if fmt:
            for celda in wb_[letra][1:]:
                celda.number_format = fmt
    for nombre in ("Resumen exigencia", "Resumen grilla", "Resumen boca", "Banda por segmento", "Escalera", "Comparacion segmentos", "Historia segmento", "Limites grilla", "Efecto limites", "Parametros"):
        w = xw.sheets[nombre]
        for i in range(1, w.max_column + 1):
            w.column_dimensions[get_column_letter(i)].width = 24 if i <= 3 else 16
print(f"Excel: {SALIDA} · {len(OUT):,} clientes · hojas: {xw.book.sheetnames}")
display(OUT.groupby("dex").agg(clientes=("cod_cliente_dex", "size"), perfectos=("flg_cliente_perfect", "sum"),
                              estables=("tipo_cliente", lambda s: (s == "estable").sum())))
display(OUT.head(10))
