# Reto ticket e impulso: línea base de producción → reto de los clientes del Excel

Esta carpeta va completa: se puede copiar a otro lado y correr tal cual. Las rutas son relativas y no hay archivos de entrada fuera de `entrada/`.

```
RETO_TICKET_IMPULSO/
├── entrada/clientes_reto.xlsx                         ← los clientes del reto (hoja Carga, columna "Código de cliente" en la 2.ª fila)
├── 1_linea_base/
│   ├── Modelo_global_LightGBM_produccion.ipynb        ← línea base de TODAS las DEX (el notebook de producción, tal cual)
│   └── README.md                                      ← su detalle: parámetros, tablas, alerta, qué le toca a MLOps
├── 2_reto_ticket/
│   ├── 1_Base_cliente.ipynb                           ← a cada cliente del Excel, su línea base de la corrida
│   └── 2_Reto_exigencia_v6.ipynb                      ← reglas de exigencia v6 sobre la línea base
├── 3_reto_impulso/
│   ├── 1_TimesFM_impulso.ipynb                        ← venta de impulso y TimesFM (P50, P60, P70)
│   ├── 2_Reto_exigencia_impulso.ipynb                 ← reglas v6 sobre TimesFM
│   └── reglas_v6_timesfm.py                           ← las reglas (las usa el notebook 2)
├── 4_reto_final/Reto_final.ipynb                      ← junta ticket e impulso en un solo Excel
├── 5_version_3_DEX/                                   ← la versión de solo 3 DEX: modelo + reto ticket + reto final (con el impulso del paso 4)
│   ├── entrada/                                       ← los Excel que usa el modelo de 3 DEX y su línea base de dic-26
│   ├── 1_modelo/Modelo_global_LightGBM_3DEX.ipynb
│   ├── 2_reto_ticket/                                 ← 1_Base_cliente y 2_Reto_exigencia_v6
│   ├── 3_reto_final/Reto_final.ipynb                  ← ticket de 3 DEX + impulso de 3_reto_impulso
│   └── README.md                                      ← cómo correrla y en qué se diferencia
├── Guia_uso_comercial.html                            ← guía simple: qué se cambia, qué no y qué es automático
└── requirements.txt                                   ← Python 3.12
```

## Cómo correrlo (en este orden, cada notebook completo)

| Paso | Notebook | Qué hace | BigQuery | Sale |
|---|---|---|---|---|
| 1 | `1_linea_base/Modelo_global_LightGBM_produccion.ipynb` | Línea base de todos los clientes de todas las DEX (modelo LightGBM o base adaptada) | Lee y escribe `lb_glb_*` | `1_linea_base/salidas_produccion/` |
| 2 | `2_reto_ticket/1_Base_cliente.ipynb` | A cada cliente del Excel le asigna su línea base de la corrida del paso 1; lee su venta, segmento, boca y si es perfecto | Solo lee (sube los códigos a `reto_lbc_*`) | `2_reto_ticket/salidas/1_BASE_<mes>.xlsx` y el CSV del paso 3 |
| 3 | `2_reto_ticket/2_Reto_exigencia_v6.ipynb` | Reglas v6: escalera por segmento, banda en %, límite P35–P90 por grilla, reto mínimo S/ 20 / 22 | No | `2_reto_ticket/salidas/3_RETO_CLIENTE_<mes>.xlsx` (y el detalle) |
| 4 | `3_reto_impulso/1_TimesFM_impulso.ipynb` | Venta de impulso de cada cliente y pronóstico TimesFM | Lee, escribe `reto_tcat_*` y usa `AI.FORECAST` | `3_reto_impulso/salidas/` |
| 5 | `3_reto_impulso/2_Reto_exigencia_impulso.ipynb` | Reglas v6 sobre TimesFM (P60 = escala 1, P70 = escala 2) y reto mínimo | No | `3_reto_impulso/salidas/3_RETO_CLIENTE_TIMESFM_<mes>.xlsx` |
| 6 | `4_reto_final/Reto_final.ipynb` | Ticket + impulso por cliente. Si el impulso supera al ticket, queda en S/ 20 / 22 | No | `4_reto_final/salidas/RETO_FINAL_<mes>.xlsx` |

Los pasos 4 y 5 (impulso) no dependen de los pasos 1 a 3: se pueden correr antes o en paralelo. El paso 6 necesita los dos.

**Resultado final:** `4_reto_final/salidas/RETO_FINAL_<mes>.xlsx`, una fila por cliente del Excel con ticket escala 1 y 2 e impulso escala 1 y 2.

## El mes

- La línea base (paso 1) y el impulso (paso 4) toman **solos el mes anterior al de hoy**. Si se corre en diciembre, usan datos a noviembre y el reto es de **enero**.
- El reto ticket (pasos 2 y 3) toma el mes de la corrida del paso 1.
- El paso 6 se detiene si el ticket y el impulso no son del mismo mes.
- **Para fijar un mes** (por ejemplo, re-correr uno pasado): `ULTIMO_CERRADO = "2026-10"` en la primera celda del paso 1 **y** del paso 4.
- Los pasos 1 y 4 se detienen si el mes cerrado todavía no está cargado en las fuentes.

## Qué cubre cada reto

| | Clientes | DEX | Línea base / pronóstico |
|---|---|---|---|
| **Línea base** (paso 1) | Todos los clientes MM / AB / BO / PM | **Todas** | LightGBM (con 12+ meses de historia y compra reciente) o base adaptada |
| **Reto ticket** (pasos 2–3) | Los del Excel | La DEX donde compra cada uno, **cualquiera** | La de la corrida. Si el cliente no está en ella (otro grupo de precio), su base óptima con los pesos de la corrida |
| **Reto impulso** (pasos 4–5) | Los del Excel | **Solo las 3 DEX de hoy** (Huancayo, Minali, Rodríguez), como el reto impulso actual | TimesFM |

**Impulso** = `des_categoria IN ('Cereales', 'Galletas') OR des_marca = 'Inka Chips'`.

**Versión de solo 3 DEX** (`5_version_3_DEX/`): el modelo y el reto ticket con que se armó dic-26 (solo Huancayo, Minali y Rodríguez, solo bodegas, mes fijo), **puesta para el reto de ene-27**. Tiene su propio reto final, que la junta con el impulso del paso 4. Va aparte de los pasos 1 a 3; su README dice el orden.

## Qué se cambia normalmente

La guía para comercial (`Guia_uso_comercial.html`) tiene cada parámetro con su valor normal y ejemplos.

| Qué | Dónde |
|---|---|
| Los clientes del reto | Reemplazar `entrada/clientes_reto.xlsx`; mismo formato |
| El dataset de BigQuery de la línea base | `TABLA_DS` / `PREFIJO` en el paso 1 |
| Las reglas de exigencia (metas por segmento, bandas, mínimo) | Primera celda del paso 3 (ticket) y `RETO_MINIMO` en el paso 5 (impulso). Ojo: el total lo fija `CREC_ESCALA`; `CREC_SEG` solo lo reparte entre segmentos (la calibración vuelve al total) |
| El mínimo del impulso cuando supera al ticket | `MINIMO_IMPULSO` en el paso 6 |
| Las DEX del impulso | `DEX_RETO` en el paso 4 |
| Los nombres de las DEX en los Excel del ticket | `NOMBRE_DEX` en el paso 2 (las demás DEX salen con su código `cia-suc`) |

## Notas

- **Sin salidas:** los notebooks vienen vacíos, sin resultados de corridas anteriores (traían datos de clientes).
- **Tablas del sandbox:** el paso 1 escribe `lb_glb_*` y deja la línea base con historial, las métricas y la alerta; el detalle está en `1_linea_base/README.md`. El paso 2 sube solo los códigos a `reto_lbc_*`; el paso 4, a `reto_tcat_*`.
- **Perfectos:** se leen de `cr_cliente_dex_historico` (`flg_cliente_perfecto`) en el último mes cerrado. En el ticket, en la DEX de cada cliente; en el impulso, en Huancayo 0284.
- **Lo que no se probó con datos reales:** la carpeta se probó de punta a punta (pasos 1 a 6, Python 3.12) con datos simulados, sin BigQuery ni TimesFM. La primera corrida real es la prueba con datos de verdad. Conviene correr el paso 1 primero con `DEX_INCLUIR` y pocas DEX.
- **Se arma con** `_generadores/armar_reto_ticket_impulso.py` (fuera de esta carpeta): copia los notebooks vigentes y escribe los nuevos. Si cambia el notebook de producción, se vuelve a correr ese script.
