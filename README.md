# Loyalty 2026 · Insuma Puntos y Día a Día

Código y documentación de las actividades de Loyalty: creación de retos, seguimiento diario, medición y grupos acción/control.

| 🗂 **[ÍNDICE: plan del mes con enlace a cada notebook](INDEX.md)** | 📄 [Qué cambiar antes de correr](GUIA_INPUTS.md) | ▶️ [Cómo ejecutar](#cómo-ejecutar) | 📚 [Actividades](#actividades) |
|---|---|---|---|

> **Este repositorio solo tiene código y documentación.** Los notebooks suben sin resultados (`nbstripout`) y los datos (Excel, CSV, parquet, presentaciones, carpetas de entradas y salidas) se quedan en OneDrive (ver `.gitignore`).  
> En la carpeta de OneDrive están además las versiones con colores (`PORTAL_LOYALTY.html`, `GUIA_INPUTS.html`, `LEEME.html`), con botones que abren cada notebook en VS Code: abrirlas con doble clic desde el Explorador. No se suben a GitHub porque aquí se verían como código; esta página y los `.md` tienen la misma información.

## 📅 Plan del mes por día hábil

Rojo = ejecución de criticidad alta · morado/gris = iteración · gris claro = continuo. El eje es el día hábil del mes (1 a 22). Los enlaces a los notebooks de cada fila están en el **[ÍNDICE](INDEX.md)**.

```mermaid
%%{init: {"gantt": {"leftPadding": 240, "barHeight": 22, "fontSize": 13}}}%%
gantt
    title Plan del mes por día hábil (sección Loyalty)
    dateFormat YYYY-MM-DD
    axisFormat %d
    tickInterval 1day
    section 1 · Reto ticket surtido · no parar
    Ejecución · Alexis :crit, 2000-01-01, 1d
    Iteración :2000-01-02, 1d
    section 2 · Brechas desconexión Insuma
    Ejecución · Diego :2000-01-04, 1d
    section 3 · Retos loyalty Insuma
    Ejecución · Diego :crit, 2000-01-11, 1d
    Iteración :2000-01-12, 1d
    section 4 · Retos mix aceite Cajamarca
    Ejecución · Diego :crit, 2000-01-13, 1d
    Iteración :2000-01-14, 1d
    section 5 · Reto ticket impulso · no parar
    Ejecución · Diego :crit, 2000-01-20, 1d
    Iteración :2000-01-21, 1d
    section 6 · Reto ticket total · no parar
    Ejecución · Diego :crit, 2000-01-20, 1d
    Iteración :2000-01-21, 1d
    section 7 · Seguimiento reto ticket · no parar
    producción · CMP y AS · diario · Diego :done, 2000-01-01, 22d
    section 8 · Seguimiento reto mix · no parar
    activo · CMP y AS · diario · Diego :done, 2000-01-01, 22d
```

## Qué cambiar antes de correr

👉 **[GUIA_INPUTS.md](GUIA_INPUTS.md)**: por cada proceso, qué Excel dejar (carpeta exacta, nombre, hoja y columnas) y qué línea de código cambiar, con lo que ya está listo y lo que falta.

## Actividades

| Actividad | Línea | Frecuencia | Orquestador |
|---|---|---|---|
| [Seguimiento diario de retos](#seguimiento-diario-de-retos) | Insuma y Día a Día | Diario | `seguimiento_diario` |
| [Reto Ticket e Impulso](#reto-ticket-e-impulso) | Día a Día | Mensual | `reto_ticket_impulso` |
| [Reto Marcas (ticket por marca)](#reto-marcas-ticket-por-marca) | Día a Día | Mensual | `reto_marcas` |
| [Reto Surtido (metas de surtido ideal)](#reto-surtido-metas-de-surtido-ideal) | Día a Día | Mensual | `reto_surtido` |
| [Grupos acción y control · MBA Huancayo](#grupos-acción-y-control--mba-huancayo) | Día a Día | Puntual | a mano |
| [Comparativa Reto Ticket nov-26 (estable / no estable)](#comparativa-reto-ticket-nov-26-estable--no-estable) | Día a Día | Puntual | a mano |
| [Reto Ticket Insuma](#reto-ticket-insuma) | Insuma Puntos | Mensual | `retos_insuma_ticket` |
| [Reto Mix Insuma (por categoría y por árboles)](#reto-mix-insuma-por-categoría-y-por-árboles) | Insuma Puntos | Mensual | `retos_insuma_mix` |
| [Reto Canasta Insuma (cross selling)](#reto-canasta-insuma-cross-selling) | Insuma Puntos | Mensual | `retos_insuma_canasta` |
| [Medición · exclusión del descuento digital Insuma](#medición--exclusión-del-descuento-digital-insuma) | Insuma Puntos | Mensual | `medicion_exclusion_insuma` |

## Cómo ejecutar

1. Cambiar los parámetros de la actividad en su notebook (casi siempre `MES_RETO`; ver las tablas de abajo).
2. Abrir [`orquestador/EJECUTAR_LOYALTY.ipynb`](orquestador/EJECUTAR_LOYALTY.ipynb) y en la celda 1 poner las claves en `CORRER` (p. ej. `CORRER = ["seguimiento_diario"]`).
3. *Run All*: muestra los parámetros actuales, corre cada notebook en su propio kernel y al final resume OK / ERROR. Las copias ejecutadas quedan en `orquestador/Ejecuciones/`.

Atajos: `retos_diadia` = reto_ticket_impulso, reto_marcas, reto_surtido · `retos_insuma` = retos_insuma_ticket, retos_insuma_mix, retos_insuma_canasta

## Insuma Puntos

### Reto Ticket Insuma

**Creación de retos · Mensual** · orquestador: `retos_insuma_ticket`

Paso 1: tendencia de compra de cada inscrito y proyección del mes en curso. Paso 2: objetivo en soles (base de 6 meses sin atípicos + crecimiento) agrupado en 14 grupos.

**Cuándo:** Antes de que empiece el reto (cambiar MES_RETO en config_retos.py).

| # | Notebook | Qué hace |
|---|---|---|
| 1 | [Paso 1 · Tendencia de clientes](Creacion%20Retos/insuma/01_reto_ticket/01_tendencia_clientes.ipynb) | outputs/01_reto_ticket/<MES>/tendencia_clientes_<MES>.xlsx |
| 2 | [Paso 2 · Objetivo del reto](Creacion%20Retos/insuma/01_reto_ticket/02_reto_ticket_objetivo.ipynb) | outputs/01_reto_ticket/<MES>/reto_ticket_<MES>.xlsx |

| Parámetro | Archivo | Qué poner / cuándo |
|---|---|---|
| `MES_RETO` | `Creacion Retos/insuma/config_retos.py` | Cada mes: el mes del reto (vale para los 5 notebooks de Insuma). |
| `ARCHIVO_INSCRITOS` | `Creacion Retos/insuma/config_retos.py` | Si llega una lista nueva (dejarla en 00_inputs/inscritos/). |
| `HOJA_INSCRITOS` | `Creacion Retos/insuma/config_retos.py` | Hoja de esa lista. |

Detalle: [Creacion Retos/LEEME.md](Creacion%20Retos/LEEME.md)

### Reto Mix Insuma (por categoría y por árboles)

**Creación de retos · Mensual** · orquestador: `retos_insuma_mix`

Por categoría: clientes para captación, reactivación y upsell, y un ticket por categoría (MBA y Fuerzadex). Por árboles de decisión: una base de clientes por cada rama de cada árbol.

**Cuándo:** Antes de que empiece el reto (mismo MES_RETO de config_retos.py).

| # | Notebook | Qué hace |
|---|---|---|
| 1 | [Reto Mix por categoría](Creacion%20Retos/insuma/02_reto_mix/reto_mix_mba_fuerzadex.ipynb) | outputs/02_reto_mix/<MES>/: bases, métricas y ticket por categoría. |
| 2 | [Reto Mix por árboles de decisión](Creacion%20Retos/insuma/02_reto_mix/reto_mix_arboles_bases.ipynb) | outputs/02_reto_mix/<MES>/reto_mix_arboles_bases_<MES>.xlsx (una hoja por árbol × rama). |

| Parámetro | Archivo | Qué poner / cuándo |
|---|---|---|
| `MES_RETO` | `Creacion Retos/insuma/config_retos.py` | El mismo de todo Insuma. |

> ⚠ Si Comercial cambia los árboles o los SKU de cada rama, se editan dentro del notebook de árboles.  

Detalle: [Creacion Retos/LEEME.md](Creacion%20Retos/LEEME.md)

### Reto Canasta Insuma (cross selling)

**Creación de retos · Mensual** · orquestador: `retos_insuma_canasta`

Busca productos 'gancho' que se compran junto con la categoría a impulsar (lift) y arma segmentos accionables.

**Cuándo:** Antes de que empiece el reto (mismo MES_RETO de config_retos.py).

| # | Notebook | Qué hace |
|---|---|---|
| 1 | [Reto Canasta](Creacion%20Retos/insuma/03_reto_canasta/reto_canasta_cross_selling.ipynb) | outputs/03_reto_canasta/<MES>/reto_canasta_<MES>.xlsx |

| Parámetro | Archivo | Qué poner / cuándo |
|---|---|---|
| `MES_RETO` | `Creacion Retos/insuma/config_retos.py` | El mismo de todo Insuma. |

Detalle: [Creacion Retos/LEEME.md](Creacion%20Retos/LEEME.md)

### Medición · exclusión del descuento digital Insuma

**Medición · Mensual** · orquestador: `medicion_exclusion_insuma`

Brecha (pp) de compras entre los 443 clientes a los que se les quitó el descuento digital en mayo 2026 (acción) y clientes parecidos que lo siguieron teniendo (control), con pares congelados de corrida_202609.

**Cuándo:** Día hábil 4 del mes (Brechas desconexión Insuma en el plan del equipo), con el mes anterior ya cerrado.

| # | Notebook | Qué hace |
|---|---|---|
| 1 | [Exclusión descuento digital Insuma](medicion%20insuma/exclusion_insuma_baseline_nov26_sandbox%20%281%29.ipynb) | outputs/resultado_brechas_… y base_calculo_brechas_baseline_hasta_AAAAMM.xlsx (la que se comparte). |

| Parámetro | Archivo | Qué poner / cuándo |
|---|---|---|
| `MES_CIERRE` | `medicion insuma/exclusion_insuma_baseline_nov26_sandbox (1).ipynb` | Cada mes: subir un mes (cierre de diciembre = "2026-12"). |
| `MES_CIERRE_ANTERIOR` | `medicion insuma/exclusion_insuma_baseline_nov26_sandbox (1).ipynb` | Cada mes: el último mes ya reportado. |

> ⚠ AL FINAL CIERRA TODOS LOS EXCEL ABIERTOS (taskkill /F /IM EXCEL.EXE): guardar y cerrar Excel antes de correrlo.  
> ⚠ El PPT resumen se actualiza a mano.  

Detalle: [medicion insuma/LEEME.md](medicion%20insuma/LEEME.md)

## Día a Día

### Reto Ticket e Impulso

**Creación de retos · Mensual** · orquestador: `reto_ticket_impulso`

Reto de ticket (escala 1 y 2) y de impulso (Cereales, Galletas, Inka Chips) por cliente. Paso 1: línea base LightGBM de todas las DEX. Pasos 2–3: línea base de cada cliente y reglas de exigencia v6. Pasos 4–5: impulso con TimesFM (AI.FORECAST), solo Huancayo, Minali y Rodríguez. Paso 6: junta ticket e impulso.

**Cuándo:** En el mes ANTERIOR al reto: corrido en diciembre usa datos a noviembre y arma el reto de enero.

| # | Notebook | Qué hace |
|---|---|---|
| 1 | [Paso 1 · Línea base (LightGBM)](Creacion%20Retos/diadia/Reto%20Ticket/RETO_TICKET_IMPULSO/1_linea_base/Modelo_global_LightGBM_produccion.ipynb) | Línea base de todos los clientes de todas las DEX. Escribe lb_glb_* en BigQuery. Se detiene si el mes cerrado no está cargado. |
| 2 | [Paso 2 · Base por cliente](Creacion%20Retos/diadia/Reto%20Ticket/RETO_TICKET_IMPULSO/2_reto_ticket/1_Base_cliente.ipynb) | A cada cliente del Excel le asigna su línea base de la corrida del paso 1. |
| 3 | [Paso 3 · Reto ticket (reglas v6)](Creacion%20Retos/diadia/Reto%20Ticket/RETO_TICKET_IMPULSO/2_reto_ticket/2_Reto_exigencia_v6.ipynb) | Escalera por segmento, banda, límite P35–P90 por grilla, mínimo S/ 20 / 22. |
| 4 | [Paso 4 · Impulso (TimesFM)](Creacion%20Retos/diadia/Reto%20Ticket/RETO_TICKET_IMPULSO/3_reto_impulso/1_TimesFM_impulso.ipynb) | Venta de impulso y pronóstico P50/P60/P70 con AI.FORECAST. Escribe reto_tcat_*. |
| 5 | [Paso 5 · Reto impulso](Creacion%20Retos/diadia/Reto%20Ticket/RETO_TICKET_IMPULSO/3_reto_impulso/2_Reto_exigencia_impulso.ipynb) | Reglas v6 sobre TimesFM (P60 = escala 1, P70 = escala 2). |
| 6 | [Paso 6 · Reto final](Creacion%20Retos/diadia/Reto%20Ticket/RETO_TICKET_IMPULSO/4_reto_final/Reto_final.ipynb) | Ticket + impulso por cliente en RETO_FINAL_<mes>.xlsx. Se detiene si no son del mismo mes. |

| Parámetro | Archivo | Qué poner / cuándo |
|---|---|---|
| — | `Creacion Retos/diadia/Reto Ticket/RETO_TICKET_IMPULSO/entrada/clientes_reto.xlsx` | Reemplazar por la lista de clientes del mes (hoja Carga). Nadie revisa que su 'Mes Objetivo' sea el del reto. |
| `ULTIMO_CERRADO` | `Creacion Retos/diadia/Reto Ticket/RETO_TICKET_IMPULSO/1_linea_base/Modelo_global_LightGBM_produccion.ipynb` | None = mes anterior al de hoy. Para correr el reto de enero EN enero: "2026-11" (aquí y en el paso 4). |
| `ULTIMO_CERRADO` | `Creacion Retos/diadia/Reto Ticket/RETO_TICKET_IMPULSO/3_reto_impulso/1_TimesFM_impulso.ipynb` | El mismo valor que en el paso 1. |
| `DEX_INCLUIR` | `Creacion Retos/diadia/Reto Ticket/RETO_TICKET_IMPULSO/1_linea_base/Modelo_global_LightGBM_produccion.ipynb` | None = todas las DEX. Para una prueba rápida: lista de pocas DEX. |

> ⚠ Todavía no se corrió con datos reales (solo con datos simulados): la primera corrida es la prueba.  
> ⚠ 5_version_3_DEX/ es la versión anterior (reto de dic-26); el orquestador no la corre.  

Detalle: [Creacion Retos/LEEME.md](Creacion%20Retos/LEEME.md)

### Reto Marcas (ticket por marca)

**Creación de retos · Mensual** · orquestador: `reto_marcas`

Meta en soles por cliente sobre la marca, según su estado con ella: captación, reactivación o activo. Hoy solo Aceites Primor (Pastas y Detergentes quedan comentados). Meta × FACTOR_META (3), llevada al monto más cercano de 60 / 140 / 250 / 350 / 600 / 800. Solo bodegas.

**Cuándo:** Desde el día 1 del mes del reto (necesita el mes anterior cerrado).

| # | Notebook | Qué hace |
|---|---|---|
| 1 | [Crear retos Día a Día](Creacion%20Retos/diadia/Reto%20Marcas/Crear_Retos_DiaDia.ipynb) | Deja reto_ticket_diadia_<MES>.xlsx (y uno por ciudad) con la hoja Base_Ticket en outputs/<MES>/. |

| Parámetro | Archivo | Qué poner / cuándo |
|---|---|---|
| `MES_RETO` | `Creacion Retos/diadia/Reto Marcas/Crear_Retos_DiaDia.ipynb` | Cada mes: el mes del reto. |
| `FACTOR_META` | `Creacion Retos/diadia/Reto Marcas/Crear_Retos_DiaDia.ipynb` | Multiplica la meta personalizada (hoy 3). |
| `AGRUPACION_META` | `Creacion Retos/diadia/Reto Marcas/Crear_Retos_DiaDia.ipynb` | 'fijos' = montos 60…800; 'kmeans' = montos por datos. |

> ⚠ Las metas incrementales con factor 3 son de 2 a 10 veces la venta mensual real (el QA del notebook lo avisa).  

Detalle: [Creacion Retos/LEEME.md](Creacion%20Retos/LEEME.md)

### Reto Surtido (metas de surtido ideal)

**Creación de retos · Mensual** · orquestador: `reto_surtido`

Meta de surtido ideal por cliente (imperdonables y estratégicos): max(base + CIERRE × (p90 − base), piso p55), tope 100 %; presupuesto del reto y SKUs a pedir. Rodríguez sale de la surtido_ideal_cia actual.

**Cuándo:** Desde el día 1 del mes del reto (necesita el mes anterior cerrado).

| # | Notebook | Qué hace |
|---|---|---|
| 1 | [Metas de surtido ideal (v14)](Creacion%20Retos/diadia/Reto%20Surtido/metas_surtido_ideal_v14.ipynb) | Deja metas_surtido_ideal_<MES>.xlsx y recomendaciones_sku_surtido_ideal_<MES>.xlsx en outputs/<MES>/. |

| Parámetro | Archivo | Qué poner / cuándo |
|---|---|---|
| `MES_RETO` | `Creacion Retos/diadia/Reto Surtido/metas_surtido_ideal_v14.ipynb` | Cada mes: el mes del reto. |
| — | `Creacion Retos/diadia/Reto Surtido/inputs/Giro_y_DEX_clientes.xlsx` | Reemplazar si llega un universo nuevo (hoja Clientes). Se lee solo de inputs/. |

> ⚠ Si la surtido_ideal_cia ya se refrescó con el mes nuevo, Rodríguez sale con cumplimiento bajo: revisar la línea 'Foto cia'.  

Detalle: [Creacion Retos/LEEME.md](Creacion%20Retos/LEEME.md)

### Grupos acción y control · MBA Huancayo

**Grupos acción y control · Puntual** · se corre a mano

Impacto de tener Día a Día en MBA Huancayo: acción = bodegas de MBA; control = DEX del sur sin Día a Día (DEXSUR, MADEX, AMBAS). Hay dos diseños: original (≥ 4 de 6 meses) y _frec2a6 (2 a 6 meses); falta decidir el oficial.

**Cuándo:** Análisis por etapas (emparejamiento may–oct 2026, medición nov 2026). No es una corrida mensual.

| # | Notebook | Qué hace |
|---|---|---|
| 1 | [1 · Escenarios (frec 2–6)](Grupos%20Accion%20y%20Control/diadia/GA_GC%20_huancayo/matching_accion_control_diadia_huancayo_escenarios_frec2a6.ipynb) | 3 controles × total + 5 categorías: embudo, n mínimo, pares. |
| 2 | [2 · Iteración de comparabilidad](Grupos%20Accion%20y%20Control/diadia/GA_GC%20_huancayo/matching_accion_control_diadia_huancayo_iteracion_comparabilidad_frec2a6.ipynb) | Itera el emparejamiento hasta lograr grupos comparables. |
| 3 | [3 · Medibilidad](Grupos%20Accion%20y%20Control/diadia/GA_GC%20_huancayo/matching_accion_control_diadia_huancayo_medibilidad_frec2a6.ipynb) | Mínimo de clientes por alcance y segmento. Sin BigQuery. |
| 4 | [4 · Medición de noviembre](Grupos%20Accion%20y%20Control/diadia/GA_GC%20_huancayo/matching_accion_control_diadia_huancayo_escenarios_medicion_nov_frec2a6.ipynb) | Brecha, IC 95 % bootstrap y ANCOVA sobre los pares ya armados. |

| Parámetro | Archivo | Qué poner / cuándo |
|---|---|---|
| — | `Grupos Accion y Control/diadia/GA_GC _huancayo/` | Fechas fijas en cada notebook (BASELINE may–oct, MES_MEDICION "2026-11"). Para medir otro mes hay que cambiarlas. |

> ⚠ Las versiones sin sufijo (≥ 4/6 meses) están en la misma carpeta; ver su LEEME.html.  

Detalle: [Grupos Accion y Control/LEEME.md](Grupos%20Accion%20y%20Control/LEEME.md)

### Comparativa Reto Ticket nov-26 (estable / no estable)

**Análisis · Puntual** · se corre a mano

Cumplimiento del Reto Ticket de noviembre por DEX × tipo de cliente y segmento; escenario de cierre.

**Cuándo:** Análisis de una vez (corte 26/11/2026).

| # | Notebook | Qué hace |
|---|---|---|
| 1 | [Comparativa estable / no estable](Analisis%20extra/diadia/comparativa%20reto%20ticket/analisis_reto_ticket_estable_noestable.ipynb) | Para repetirlo con otro mes hay que cambiar archivos y fecha de corte dentro del notebook. |

Detalle: [Analisis extra/LEEME.md](Analisis%20extra/LEEME.md)

## Comunes a Insuma y Día a Día

### Seguimiento diario de retos

**Seguimiento diario · Diario** · orquestador: `seguimiento_diario`

Mide con el sell out qué clientes ya cumplieron su reto y deja los Excel para Comercial. Un orquestador propio corre los 6 seguimientos en orden y al final dice cuáles salieron bien. El mes cambia solo: del día 1 al 5 se sigue el mes anterior; desde el día 6, el nuevo. Desde el 21/12/2026 esta es la carpeta oficial (la de Documentos\trabajos\amenidades\loyalty ya no se usa).

**Cuándo:** Cada mañana (15–30 min). Antes del día 6 de cada mes: dejar los inputs del mes nuevo.

| # | Notebook | Qué hace |
|---|---|---|
| 1 | [Orquestador del seguimiento](seguimiento%20diario%20retos/EJECUTAR_SEGUIMIENTOS_DIARIOS.ipynb) | Corre los 6 notebooks de abajo, cada uno en su kernel; guarda una copia ejecutada en Ejecuciones/ y resume OK / ERROR / SIN ARCHIVOS / NO APLICA. |
| 2 | [Surtido · Día a Día](seguimiento%20diario%20retos/MedicionRetoSurtido.ipynb) | Imperdonables y estratégicos: cumple si compra su meta de productos distintos de su lista. Crea el combinado RETOS_DIADIA_<ciudad>. |
| 3 | [Conservas y Aceites · Día a Día](seguimiento%20diario%20retos/MedicionRetoConservasAceites.ipynb) | Soles de las marcas del reto contra la meta de cada cliente. Agrega su hoja al combinado de Surtido. |
| 4 | [Reto Ticket · Día a Día](seguimiento%20diario%20retos/SEGUIMIENTO_RETO_TICKET_ESCALAS.ipynb) | Venta del mes contra la escala 1 y 2 de cada cliente, un Excel por DEX (a la carpeta de Iris). |
| 5 | [Reto Ticket · Insuma](seguimiento%20diario%20retos/SEGUIMIENTO_RETO_TICKET_DEX.ipynb) | Avance contra el objetivo en soles, una hoja por DEX (Fuerzadex y MBA). |
| 6 | [Retos por categoría · Insuma](seguimiento%20diario%20retos/Seguimiento_Categorias_actualizado%20%282%29.ipynb) | Cumplimiento y efectividad de los retos por categoría o SKU, con comparativo contra la corrida anterior. |
| 7 | [Retos por vendedor Huancayo · Día a Día](seguimiento%20diario%20retos/SEGUIMIENTO_RETOS_VENDEDOR_HUANCAYO.ipynb) | Avance de los 30 vendedores de Huancayo (se envía aparte a Ventas). |
| 8 | [Looker de Categorías (mensual)](seguimiento%20diario%20retos/looker_categorias/00_subir_plantilla_a_bigquery.ipynb) | Sube la plantilla del mes a BigQuery para el tablero. Se corre a mano una vez al mes. |

| Parámetro | Archivo | Qué poner / cuándo |
|---|---|---|
| `MES_FORZADO` | `seguimiento diario retos/mes_reto.py` | None = automático. Solo para repetir un mes: "AAAA-MM" y volver a None. |
| `MES` | `seguimiento diario retos/armar_plantilla_insuma.py` | Cada mes, antes del día 6: el mes nuevo (y correr el script). |
| `BASE_MES` | `seguimiento diario retos/armar_plantilla_insuma.py` | Cada mes: el mes anterior. |
| `MES_TEXTO` | `seguimiento diario retos/armar_plantilla_insuma.py` | Cada mes: el nombre del mes nuevo ("enero"). |
| `PERIODO_SEGMENTACION` | `seguimiento diario retos/SEGUIMIENTO_RETO_TICKET_DEX.ipynb` | Fijo: actualizar al último periodo publicado de cr_segmentacion. |
| `TABLAS_SURTIDO_CIA_CONGELADAS` | `seguimiento diario retos/MedicionRetoSurtido.ipynb` | Antes de fin de mes: agregar la copia de surtido_ideal_cia del mes que termina. |
| `OMITIR` | `seguimiento diario retos/EJECUTAR_SEGUIMIENTOS_DIARIOS.ipynb` | Para saltar un seguimiento un día (por clave). |
| — | `seguimiento diario retos/inputs/` | Antes del día 6: crear inputs/diadia/AAAA-MM/ e inputs/insuma/AAAA-MM/ con los Excel de Comercial (lista en inputs/LEEME.md). |

> ⚠ Celda 5 de Seguimiento_Categorias tiene el periodo de segmentación fijo ('2026-09-01').  
> ⚠ Leer los avisos [!] del resumen antes de enviar los Excel.  

Detalle: [seguimiento diario retos/LEEME.md](seguimiento%20diario%20retos/LEEME.md)

## Plan del mes: detalle por actividad

Sección Loyalty del calendario del equipo (E = ejecución, I = iteración). Diagrama arriba: [Plan del mes](#-plan-del-mes-por-día-hábil).

| Día hábil | Actividad | Responsable | Criticidad | No parar | Notebooks | Orquestador |
|---|---|---|---|---|---|---|
| 1 (ejecución), 2 (iteración) | Reto ticket surtido | Alexis · 1er hábil | alta | sí | [Metas surtido v14](Creacion%20Retos/diadia/Reto%20Surtido/metas_surtido_ideal_v14.ipynb) | `reto_surtido` |
| 4 (ejecución) | Brechas desconexión Insuma | Diego · AS | media |  | [Exclusión Insuma](medicion%20insuma/exclusion_insuma_baseline_nov26_sandbox%20%281%29.ipynb) | `medicion_exclusion_insuma` |
| 11 (ejecución), 12 (iteración) | Retos loyalty Insuma | Diego · AS | alta |  | [config (MES_RETO)](Creacion%20Retos/insuma/config_retos.py), [Ticket 1](Creacion%20Retos/insuma/01_reto_ticket/01_tendencia_clientes.ipynb), [Ticket 2](Creacion%20Retos/insuma/01_reto_ticket/02_reto_ticket_objetivo.ipynb), [Mix](Creacion%20Retos/insuma/02_reto_mix/reto_mix_mba_fuerzadex.ipynb), [Árboles](Creacion%20Retos/insuma/02_reto_mix/reto_mix_arboles_bases.ipynb), [Canasta](Creacion%20Retos/insuma/03_reto_canasta/reto_canasta_cross_selling.ipynb) | `retos_insuma` |
| 13 (ejecución), 14 (iteración) | Retos mix aceite Cajamarca | Diego | alta |  | [Reto Marcas](Creacion%20Retos/diadia/Reto%20Marcas/Crear_Retos_DiaDia.ipynb) | `reto_marcas` |
| 20 (ejecución), 21 (iteración) | Reto ticket impulso | Diego · día 28 | alta | sí | [TimesFM](Creacion%20Retos/diadia/Reto%20Ticket/RETO_TICKET_IMPULSO/3_reto_impulso/1_TimesFM_impulso.ipynb), [Exigencia impulso](Creacion%20Retos/diadia/Reto%20Ticket/RETO_TICKET_IMPULSO/3_reto_impulso/2_Reto_exigencia_impulso.ipynb), [Reto final](Creacion%20Retos/diadia/Reto%20Ticket/RETO_TICKET_IMPULSO/4_reto_final/Reto_final.ipynb) | `reto_ticket_impulso` |
| 20 (ejecución), 21 (iteración) | Reto ticket total | Diego · día 28 | alta | sí | [Línea base](Creacion%20Retos/diadia/Reto%20Ticket/RETO_TICKET_IMPULSO/1_linea_base/Modelo_global_LightGBM_produccion.ipynb), [Base cliente](Creacion%20Retos/diadia/Reto%20Ticket/RETO_TICKET_IMPULSO/2_reto_ticket/1_Base_cliente.ipynb), [Exigencia v6](Creacion%20Retos/diadia/Reto%20Ticket/RETO_TICKET_IMPULSO/2_reto_ticket/2_Reto_exigencia_v6.ipynb) | `reto_ticket_impulso` |
| todo el mes | Seguimiento reto ticket | Diego · MLOps | media | sí | Corre en producción (repositorio de MLOps); no está en esta carpeta. | — |
| todo el mes | Seguimiento reto mix | Diego · activo | media | sí | [Orquestador del seguimiento](seguimiento%20diario%20retos/EJECUTAR_SEGUIMIENTOS_DIARIOS.ipynb) | `seguimiento_diario` |

| Preparación | Qué | Clave |
|---|---|---|
| Antes del día 6 de cada mes | Inputs del mes nuevo del seguimiento, plantilla de Categorías (armar_plantilla_insuma.py), copia de surtido_ideal_cia, periodo de segmentación, Looker | `seguimiento_diario` |

**Backlog Loyalty (sin fecha):** Grupos acción y control Huancayo (Loyalty / CMP · Alexis · 1 d +2 · crit. media; En iteración u on going) · Despliegue y validación modelo reto ticket (Loyalty / CMP · Alexis · 3 d · crit. alta · on going; En iteración u on going) · Digitalización CPB (Loyalty / CMP · Alexis · ejecución de retos; Por iniciar) · Incrementalidad retos Aforza (Loyalty / CMP · Jessi · diagnóstico y marco metodológico; Por iniciar)


## Estructura

```
Loyalty/
├── PORTAL_LOYALTY.html         portal de actividades (abrir en el navegador)
├── orquestador/                EJECUTAR_LOYALTY.ipynb · catalogo.py · motor.py · generadores de documentación
├── Creacion Retos/             insuma/ (Ticket, Mix, Canasta) · diadia/ (Ticket e Impulso, Marcas, Surtido)
├── seguimiento diario retos/   seguimiento diario (orquestador propio)
├── medicion insuma/            exclusión del descuento digital
├── Grupos Accion y Control/    MBA Huancayo
├── Analisis extra/             análisis puntuales
├── seguimiento diario retos(octubre)/   histórico
```

## Requisitos

- Python 3.11 o 3.12: `pip install -r requirements.txt`.
- BigQuery: `gcloud auth application-default login` (billing `acpe-dev-uc-sandbox-aa`, datos en `acpe-prod-dlk-shrd-gld`).
- Para trabajar con el repositorio: `pip install nbstripout` y, dentro de la carpeta, `nbstripout --install --attributes .gitattributes` (así los notebooks nunca suben con resultados).
- El seguimiento diario necesita la carpeta de Iris en el OneDrive de quien lo corre (o `LOYALTY_IRIS`).

_Generado el 22/12/2026 con `python orquestador/generar_portal.py` desde `orquestador/catalogo.py`._
