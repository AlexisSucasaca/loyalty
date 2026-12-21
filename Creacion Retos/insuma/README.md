# Creación de retos Insuma

Tres retos que salen de la misma lista de inscritos y de la venta sell out ASG/ASP/ASL (BigQuery).

```
insuma/
├── config_retos.py            ← MES_RETO + Excel de inscritos (lo único que se cambia cada mes)
├── 00_inputs/inscritos/       ← UNA sola copia vigente del Excel de inscritos (archivo y hoja se definen en config_retos.py)
├── 01_reto_ticket/            ← Reto Ticket Insuma: objetivo en SOLES por cliente
│   ├── 01_tendencia_clientes.ipynb
│   └── 02_reto_ticket_objetivo.ipynb
├── 02_reto_mix/               ← Reto Mix (captación / reactivación / upsell) + Ticket por categoría en UNIDADES. Solo MBA y Fuerzadex
│   ├── reto_mix_mba_fuerzadex.ipynb
│   └── reto_mix_arboles_bases.ipynb   ← bases por árbol de decisión (captación / reactivación / compra por SKU)
├── 03_reto_canasta/           ← Cross-selling: gancho → categoría a impulsar
│   └── reto_canasta_cross_selling.ipynb
└── outputs/                   ← todos los resultados: outputs/<reto>/<MES_RETO>/<archivo>
    ├── 01_reto_ticket/2026-11/ · 2026-12/ ...
    ├── 02_reto_mix/2026-11/ · 2026-12/ ...
    └── 03_reto_canasta/2026-11/ · 2026-12/ ...
```

## Cada mes

1. Si llegó una lista nueva de inscritos, ponla en `00_inputs/inscritos/` y cambia `ARCHIVO_INSCRITOS` en `config_retos.py`.
2. Cambia `MES_RETO` en `config_retos.py` (ej. `"2026-12"`).
3. Corre los notebooks. El Reto Ticket va en orden (01 → 02); el Mix y la Canasta son independientes.

| Fecha | Reto 2026-11 | Regla |
|---|---|---|
| Mes en curso al armar el reto | 2026-10 | `MES_RETO - 1` |
| Último mes cerrado | 2026-09 | `MES_RETO - 2` |
| Periodo de `cr_segmentacion` (Canasta) | 2026-10-01 | `"auto"`: el último publicado que no pase de `MES_RETO - 1` |

## Inputs → Outputs

| Notebook | Inputs | Output (`outputs/<reto>/<MES_RETO>/`) | Hojas |
|---|---|---|---|
| `01_reto_ticket/01_tendencia_clientes` | Inscritos + `cr_venta_sell_out_actual` (9 meses + venta diaria) | `tendencia_clientes_<MES>.xlsx` | Tendencia, Parametros |
| `01_reto_ticket/02_reto_ticket_objetivo` | Output anterior + `cr_venta_sell_out_actual` (18 meses) | `reto_ticket_<MES>.xlsx` | Ticket_Reto, Excluidos, Parametros |
| `02_reto_mix/reto_mix_mba_fuerzadex` | Inscritos (MBA + Fuerzadex) + `cr_venta_cliente_dex_diario`, `cr_cliente_dex`, `cr_cliente_alicorp`, `s4_material_fert_hawa` | `reto_mix_bases_<MES>.xlsx` | Base_Captacion, Base_Reactivacion, Base_Upsell, Muestra_Clientes_Consolidada, Parametros |
| | | `reto_mix_metricas_<MES>.xlsx` | 12 hojas de scoring, diagnóstico y dimensionamiento, más Parametros |
| | | `reto_ticket_categoria_<MES>.xlsx` | Base_Reto_Ticket, Resumen_por_Categoria, Resumen_por_Segmento, Parametros |
| `02_reto_mix/reto_mix_arboles_bases` | Inscritos (MBA + Fuerzadex, sin Bronce / Por Definir / Sin Asignar; giro GA/PA) + `cr_venta_cliente_dex_diario` | `reto_mix_arboles_bases_<MES>.xlsx` | Una hoja por árbol × rama (captación, reactivación, compra), resumen y Parametros |
| `03_reto_canasta/reto_canasta_cross_selling` | Inscritos + `cr_venta_sell_out_actual` + `cr_segmentacion` | `reto_canasta_<MES>.xlsx` | OUTPUT <mm>, una hoja por par gancho → categoría, Parametros |

## Notas

- Cada Excel trae una hoja `Parametros` (mes, ventanas, archivo de inscritos, fecha de corrida).
- `reto_ticket_<MES>.xlsx` → hoja `Excluidos`: inscritos sin objetivo y el motivo (sin venta, sin tendencia o ticket 0).
- Con `PERIODO_SEGMENTACION = "auto"`, la Canasta busca en BigQuery el último periodo publicado en `cr_segmentacion` (como máximo `MES_RETO - 1`). Si el del mes en curso aún no sale, usa el anterior y lo avisa. Para forzar un periodo, pon la fecha en `config_retos.py` (ej. `"2026-10-01"`).
- Luego dice cuántos clientes de la lista están en esa segmentación; los que no están, no entran a la canasta.
- `reto_mix_arboles_bases` estaba en `Creacion Retos/posibles retos/` (`reto_mix_arboles_bases_dic.ipynb`); se movió a `02_reto_mix/` el 2026-12-17 al volverse un reto recurrente. Sus outputs siempre fueron a `outputs/02_reto_mix/<MES_RETO>/`. Usa la misma regla de captación/reactivación que `reto_mix_mba_fuerzadex`.
- Los outputs de `2026-11` se generaron antes de esta reorganización y se renombraron. Por eso no tienen hoja `Parametros`, y la Canasta usó la segmentación de 2026-05.
