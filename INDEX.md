# Índice de Loyalty · plan del mes y notebooks

| 🏠 [Inicio (README)](README.md) | 📄 [Qué cambiar antes de correr](GUIA_INPUTS.md) | ▶️ [Orquestador](orquestador/EJECUTAR_LOYALTY.ipynb) |
|---|---|---|

## 📅 Plan del mes por día hábil

🔴 rojo = ejecución de criticidad alta · morado/gris = iteración o ejecución de criticidad media · gris claro = continuo. El eje es el día hábil del mes (1 a 22). **El número de cada fila es el de la tabla de abajo: ahí está el enlace a sus notebooks.**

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

## 📓 Notebooks de cada fila del plan

| # | Actividad | Día hábil | Responsable | Criticidad | Notebooks (clic para abrir) | Orquestador |
|---|---|---|---|---|---|---|
| **1** | **Reto ticket surtido** | 1 (ejecución), 2 (iteración) | Alexis · 1er hábil | 🔴 alta · ⛔ no parar | 📓 [Metas surtido v14](Creacion%20Retos/diadia/Reto%20Surtido/metas_surtido_ideal_v14.ipynb) | `reto_surtido` |
| **2** | **Brechas desconexión Insuma** | 4 (ejecución) | Diego · AS | 🟤 media | 📓 [Exclusión Insuma](medicion%20insuma/exclusion_insuma_baseline_nov26_sandbox%20%281%29.ipynb) | `medicion_exclusion_insuma` |
| **3** | **Retos loyalty Insuma** | 11 (ejecución), 12 (iteración) | Diego · AS | 🔴 alta | 📓 [config (MES_RETO)](Creacion%20Retos/insuma/config_retos.py)<br>📓 [Ticket 1](Creacion%20Retos/insuma/01_reto_ticket/01_tendencia_clientes.ipynb)<br>📓 [Ticket 2](Creacion%20Retos/insuma/01_reto_ticket/02_reto_ticket_objetivo.ipynb)<br>📓 [Mix](Creacion%20Retos/insuma/02_reto_mix/reto_mix_mba_fuerzadex.ipynb)<br>📓 [Árboles](Creacion%20Retos/insuma/02_reto_mix/reto_mix_arboles_bases.ipynb)<br>📓 [Canasta](Creacion%20Retos/insuma/03_reto_canasta/reto_canasta_cross_selling.ipynb) | `retos_insuma` |
| **4** | **Retos mix aceite Cajamarca** | 13 (ejecución), 14 (iteración) | Diego | 🔴 alta | 📓 [Reto Marcas](Creacion%20Retos/diadia/Reto%20Marcas/Crear_Retos_DiaDia.ipynb) | `reto_marcas` |
| **5** | **Reto ticket impulso** | 20 (ejecución), 21 (iteración) | Diego · día 28 | 🔴 alta · ⛔ no parar | 📓 [TimesFM](Creacion%20Retos/diadia/Reto%20Ticket/RETO_TICKET_IMPULSO/3_reto_impulso/1_TimesFM_impulso.ipynb)<br>📓 [Exigencia impulso](Creacion%20Retos/diadia/Reto%20Ticket/RETO_TICKET_IMPULSO/3_reto_impulso/2_Reto_exigencia_impulso.ipynb)<br>📓 [Reto final](Creacion%20Retos/diadia/Reto%20Ticket/RETO_TICKET_IMPULSO/4_reto_final/Reto_final.ipynb) | `reto_ticket_impulso` |
| **6** | **Reto ticket total** | 20 (ejecución), 21 (iteración) | Diego · día 28 | 🔴 alta · ⛔ no parar | 📓 [Línea base](Creacion%20Retos/diadia/Reto%20Ticket/RETO_TICKET_IMPULSO/1_linea_base/Modelo_global_LightGBM_produccion.ipynb)<br>📓 [Base cliente](Creacion%20Retos/diadia/Reto%20Ticket/RETO_TICKET_IMPULSO/2_reto_ticket/1_Base_cliente.ipynb)<br>📓 [Exigencia v6](Creacion%20Retos/diadia/Reto%20Ticket/RETO_TICKET_IMPULSO/2_reto_ticket/2_Reto_exigencia_v6.ipynb) | `reto_ticket_impulso` |
| **7** | **Seguimiento reto ticket** | todo el mes | Diego · MLOps | 🟤 media · ⛔ no parar | _Corre en producción (repositorio de MLOps); no está en esta carpeta._ | — |
| **8** | **Seguimiento reto mix** | todo el mes | Diego · activo | 🟤 media · ⛔ no parar | 📓 [Orquestador del seguimiento](seguimiento%20diario%20retos/EJECUTAR_SEGUIMIENTOS_DIARIOS.ipynb) | `seguimiento_diario` |

> Para correrlos: abrir el notebook desde la carpeta de OneDrive (o todos juntos con el orquestador, poniendo su clave en `CORRER`). En GitHub se ve el código, sin resultados.

## 🗂 Todas las actividades y sus notebooks

### Insuma Puntos

| Actividad | Etapa | Notebooks en orden | Detalle |
|---|---|---|---|
| **Reto Ticket Insuma**<br><sub>Mensual · Antes de que empiece el reto (cambiar MES_RETO en config_retos.py).</sub> | Creación de retos | 1. [Paso 1 · Tendencia de clientes](Creacion%20Retos/insuma/01_reto_ticket/01_tendencia_clientes.ipynb)<br>2. [Paso 2 · Objetivo del reto](Creacion%20Retos/insuma/01_reto_ticket/02_reto_ticket_objetivo.ipynb) | [LEEME](Creacion%20Retos/LEEME.md) |
| **Reto Mix Insuma (por categoría y por árboles)**<br><sub>Mensual · Antes de que empiece el reto (mismo MES_RETO de config_retos.py).</sub> | Creación de retos | 1. [Reto Mix por categoría](Creacion%20Retos/insuma/02_reto_mix/reto_mix_mba_fuerzadex.ipynb)<br>2. [Reto Mix por árboles de decisión](Creacion%20Retos/insuma/02_reto_mix/reto_mix_arboles_bases.ipynb) | [LEEME](Creacion%20Retos/LEEME.md) |
| **Reto Canasta Insuma (cross selling)**<br><sub>Mensual · Antes de que empiece el reto (mismo MES_RETO de config_retos.py).</sub> | Creación de retos | 1. [Reto Canasta](Creacion%20Retos/insuma/03_reto_canasta/reto_canasta_cross_selling.ipynb) | [LEEME](Creacion%20Retos/LEEME.md) |
| **Medición · exclusión del descuento digital Insuma**<br><sub>Mensual · Día hábil 4 del mes (Brechas desconexión Insuma en el plan del equipo), con el mes anterior ya cerrado.</sub> | Medición | 1. [Exclusión descuento digital Insuma](medicion%20insuma/exclusion_insuma_baseline_nov26_sandbox%20%281%29.ipynb) | [LEEME](medicion%20insuma/LEEME.md) |

### Día a Día

| Actividad | Etapa | Notebooks en orden | Detalle |
|---|---|---|---|
| **Reto Ticket e Impulso**<br><sub>Mensual · En el mes ANTERIOR al reto: corrido en diciembre usa datos a noviembre y arma el reto de enero.</sub> | Creación de retos | 1. [Paso 1 · Línea base (LightGBM)](Creacion%20Retos/diadia/Reto%20Ticket/RETO_TICKET_IMPULSO/1_linea_base/Modelo_global_LightGBM_produccion.ipynb)<br>2. [Paso 2 · Base por cliente](Creacion%20Retos/diadia/Reto%20Ticket/RETO_TICKET_IMPULSO/2_reto_ticket/1_Base_cliente.ipynb)<br>3. [Paso 3 · Reto ticket (reglas v6)](Creacion%20Retos/diadia/Reto%20Ticket/RETO_TICKET_IMPULSO/2_reto_ticket/2_Reto_exigencia_v6.ipynb)<br>4. [Paso 4 · Impulso (TimesFM)](Creacion%20Retos/diadia/Reto%20Ticket/RETO_TICKET_IMPULSO/3_reto_impulso/1_TimesFM_impulso.ipynb)<br>5. [Paso 5 · Reto impulso](Creacion%20Retos/diadia/Reto%20Ticket/RETO_TICKET_IMPULSO/3_reto_impulso/2_Reto_exigencia_impulso.ipynb)<br>6. [Paso 6 · Reto final](Creacion%20Retos/diadia/Reto%20Ticket/RETO_TICKET_IMPULSO/4_reto_final/Reto_final.ipynb) | [LEEME](Creacion%20Retos/LEEME.md) |
| **Reto Marcas (ticket por marca)**<br><sub>Mensual · Desde el día 1 del mes del reto (necesita el mes anterior cerrado).</sub> | Creación de retos | 1. [Crear retos Día a Día](Creacion%20Retos/diadia/Reto%20Marcas/Crear_Retos_DiaDia.ipynb) | [LEEME](Creacion%20Retos/LEEME.md) |
| **Reto Surtido (metas de surtido ideal)**<br><sub>Mensual · Desde el día 1 del mes del reto (necesita el mes anterior cerrado).</sub> | Creación de retos | 1. [Metas de surtido ideal (v14)](Creacion%20Retos/diadia/Reto%20Surtido/metas_surtido_ideal_v14.ipynb) | [LEEME](Creacion%20Retos/LEEME.md) |
| **Grupos acción y control · MBA Huancayo**<br><sub>Puntual · Análisis por etapas (emparejamiento may–oct 2026, medición nov 2026). No es una corrida mensual.</sub> | Grupos acción y control | 1. [1 · Escenarios (frec 2–6)](Grupos%20Accion%20y%20Control/diadia/GA_GC%20_huancayo/matching_accion_control_diadia_huancayo_escenarios_frec2a6.ipynb)<br>2. [2 · Iteración de comparabilidad](Grupos%20Accion%20y%20Control/diadia/GA_GC%20_huancayo/matching_accion_control_diadia_huancayo_iteracion_comparabilidad_frec2a6.ipynb)<br>3. [3 · Medibilidad](Grupos%20Accion%20y%20Control/diadia/GA_GC%20_huancayo/matching_accion_control_diadia_huancayo_medibilidad_frec2a6.ipynb)<br>4. [4 · Medición de noviembre](Grupos%20Accion%20y%20Control/diadia/GA_GC%20_huancayo/matching_accion_control_diadia_huancayo_escenarios_medicion_nov_frec2a6.ipynb) | [LEEME](Grupos%20Accion%20y%20Control/LEEME.md) |
| **Comparativa Reto Ticket nov-26 (estable / no estable)**<br><sub>Puntual · Análisis de una vez (corte 26/11/2026).</sub> | Análisis | 1. [Comparativa estable / no estable](Analisis%20extra/diadia/comparativa%20reto%20ticket/analisis_reto_ticket_estable_noestable.ipynb) | [LEEME](Analisis%20extra/LEEME.md) |

### Insuma y Día a Día

| Actividad | Etapa | Notebooks en orden | Detalle |
|---|---|---|---|
| **Seguimiento diario de retos**<br><sub>Diario · Cada mañana (15–30 min). Antes del día 6 de cada mes: dejar los inputs del mes nuevo.</sub> | Seguimiento diario | 1. [Orquestador del seguimiento](seguimiento%20diario%20retos/EJECUTAR_SEGUIMIENTOS_DIARIOS.ipynb)<br>2. [Surtido · Día a Día](seguimiento%20diario%20retos/MedicionRetoSurtido.ipynb)<br>3. [Conservas y Aceites · Día a Día](seguimiento%20diario%20retos/MedicionRetoConservasAceites.ipynb)<br>4. [Reto Ticket · Día a Día](seguimiento%20diario%20retos/SEGUIMIENTO_RETO_TICKET_ESCALAS.ipynb)<br>5. [Reto Ticket · Insuma](seguimiento%20diario%20retos/SEGUIMIENTO_RETO_TICKET_DEX.ipynb)<br>6. [Retos por categoría · Insuma](seguimiento%20diario%20retos/Seguimiento_Categorias_actualizado%20%282%29.ipynb)<br>7. [Retos por vendedor Huancayo · Día a Día](seguimiento%20diario%20retos/SEGUIMIENTO_RETOS_VENDEDOR_HUANCAYO.ipynb)<br>8. [Looker de Categorías (mensual)](seguimiento%20diario%20retos/looker_categorias/00_subir_plantilla_a_bigquery.ipynb) | [LEEME](seguimiento%20diario%20retos/LEEME.md) |

## Backlog Loyalty (sin fecha)

| Actividad | Detalle | Estado |
|---|---|---|
| Grupos acción y control Huancayo | Loyalty / CMP · Alexis · 1 d +2 · crit. media | En iteración u on going |
| Despliegue y validación modelo reto ticket | Loyalty / CMP · Alexis · 3 d · crit. alta · on going | En iteración u on going |
| Digitalización CPB | Loyalty / CMP · Alexis · ejecución de retos | Por iniciar |
| Incrementalidad retos Aforza | Loyalty / CMP · Jessi · diagnóstico y marco metodológico | Por iniciar |

_Generado el 22/12/2026 con `python orquestador/generar_portal.py` desde `orquestador/catalogo.py`._
