# -*- coding: utf-8 -*-
"""Catalogo de actividades de Loyalty (Insuma Puntos y Dia a Dia).

Es la UNICA lista de actividades: de aqui salen
  - el portal PORTAL_LOYALTY.html y el README.md de la raiz (generar_portal.py), y
  - lo que puede correr el orquestador EJECUTAR_LOYALTY.ipynb.

Si se agrega, cambia o retira un notebook, se actualiza aqui y se vuelve a correr
    python orquestador/generar_portal.py

Rutas: siempre relativas a la carpeta Loyalty, con "/" (funciona en Windows).

Campos de cada actividad
  clave       nombre corto para el orquestador (CORRER = ["clave", ...])
  nombre      titulo para el portal
  linea       "Insuma", "Dia a Dia" o "Insuma y Dia a Dia"
  etapa       Creacion de retos / Seguimiento / Medicion / Grupos accion y control / Analisis
  frecuencia  Diario / Mensual / Puntual
  cuando      cuando correrlo
  que_hace    resumen de negocio
  carpeta     carpeta de la actividad (tiene su LEEME.html con el detalle)
  notebooks   [(ruta, titulo, que hace)] en el orden en que se corren
  ejecutar    notebooks que corre el orquestador, en orden (None = no se corre con el orquestador)
  parametros  [(archivo, variable o None, que cambiar y cuando)]; el orquestador muestra el valor
              actual de cada variable antes de correr
  avisos      cosas a revisar antes o despues de correr
"""

from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent        # carpeta Loyalty

LINEAS = ["Insuma", "Dia a Dia", "Insuma y Dia a Dia"]
ETAPAS = ["Seguimiento", "Creacion de retos", "Medicion", "Grupos accion y control", "Analisis"]

ACTIVIDADES = [
    # =====================================================================================
    # INSUMA Y DIA A DIA
    # =====================================================================================
    dict(
        clave="seguimiento_diario",
        nombre="Seguimiento diario de retos",
        linea="Insuma y Dia a Dia",
        etapa="Seguimiento",
        frecuencia="Diario",
        cuando="Cada mañana (15–30 min). Antes del día 6 de cada mes: dejar los inputs del mes nuevo.",
        que_hace=("Mide con el sell out qué clientes ya cumplieron su reto y deja los Excel para Comercial. "
                  "Un orquestador propio corre los 6 seguimientos en orden y al final dice cuáles salieron bien. "
                  "El mes cambia solo: del día 1 al 5 se sigue el mes anterior; desde el día 6, el nuevo. "
                  "Desde el 21/12/2026 esta es la carpeta oficial (la de Documentos\\trabajos\\amenidades\\loyalty ya no se usa)."),
        carpeta="seguimiento diario retos",
        notebooks=[
            ("seguimiento diario retos/EJECUTAR_SEGUIMIENTOS_DIARIOS.ipynb", "Orquestador del seguimiento",
             "Corre los 6 notebooks de abajo, cada uno en su kernel; guarda una copia ejecutada en Ejecuciones/ y resume OK / ERROR / SIN ARCHIVOS / NO APLICA."),
            ("seguimiento diario retos/MedicionRetoSurtido.ipynb", "Surtido · Día a Día",
             "Imperdonables y estratégicos: cumple si compra su meta de productos distintos de su lista. Crea el combinado RETOS_DIADIA_<ciudad>."),
            ("seguimiento diario retos/MedicionRetoConservasAceites.ipynb", "Conservas y Aceites · Día a Día",
             "Soles de las marcas del reto contra la meta de cada cliente. Agrega su hoja al combinado de Surtido."),
            ("seguimiento diario retos/SEGUIMIENTO_RETO_TICKET_ESCALAS.ipynb", "Reto Ticket · Día a Día",
             "Venta del mes contra la escala 1 y 2 de cada cliente, un Excel por DEX (a la carpeta de Iris)."),
            ("seguimiento diario retos/SEGUIMIENTO_RETO_TICKET_DEX.ipynb", "Reto Ticket · Insuma",
             "Avance contra el objetivo en soles, una hoja por DEX (Fuerzadex y MBA)."),
            ("seguimiento diario retos/Seguimiento_Categorias_actualizado (2).ipynb", "Retos por categoría · Insuma",
             "Cumplimiento y efectividad de los retos por categoría o SKU, con comparativo contra la corrida anterior."),
            ("seguimiento diario retos/SEGUIMIENTO_RETOS_VENDEDOR_HUANCAYO.ipynb", "Retos por vendedor Huancayo · Día a Día",
             "Avance de los 30 vendedores de Huancayo (se envía aparte a Ventas)."),
            ("seguimiento diario retos/looker_categorias/00_subir_plantilla_a_bigquery.ipynb", "Looker de Categorías (mensual)",
             "Sube la plantilla del mes a BigQuery para el tablero. Se corre a mano una vez al mes."),
        ],
        ejecutar=["seguimiento diario retos/EJECUTAR_SEGUIMIENTOS_DIARIOS.ipynb"],
        parametros=[
            ("seguimiento diario retos/mes_reto.py", "MES_FORZADO", "None = automático. Solo para repetir un mes: \"AAAA-MM\" y volver a None."),
            ("seguimiento diario retos/armar_plantilla_insuma.py", "MES", "Cada mes, antes del día 6: el mes nuevo (y correr el script)."),
            ("seguimiento diario retos/armar_plantilla_insuma.py", "BASE_MES", "Cada mes: el mes anterior."),
            ("seguimiento diario retos/armar_plantilla_insuma.py", "MES_TEXTO", "Cada mes: el nombre del mes nuevo (\"enero\")."),
            ("seguimiento diario retos/SEGUIMIENTO_RETO_TICKET_DEX.ipynb", "PERIODO_SEGMENTACION", "Fijo: actualizar al último periodo publicado de cr_segmentacion."),
            ("seguimiento diario retos/MedicionRetoSurtido.ipynb", "TABLAS_SURTIDO_CIA_CONGELADAS", "Antes de fin de mes: agregar la copia de surtido_ideal_cia del mes que termina."),
            ("seguimiento diario retos/EJECUTAR_SEGUIMIENTOS_DIARIOS.ipynb", "OMITIR", "Para saltar un seguimiento un día (por clave)."),
            ("seguimiento diario retos/inputs/", None, "Antes del día 6: crear inputs/diadia/AAAA-MM/ e inputs/insuma/AAAA-MM/ con los Excel de Comercial (lista en inputs/LEEME.md)."),
        ],
        avisos=["Celda 5 de Seguimiento_Categorias tiene el periodo de segmentación fijo ('2026-09-01').",
                "Leer los avisos [!] del resumen antes de enviar los Excel."],
    ),

    # =====================================================================================
    # DIA A DIA
    # =====================================================================================
    dict(
        clave="reto_ticket_impulso",
        nombre="Reto Ticket e Impulso",
        linea="Dia a Dia",
        etapa="Creacion de retos",
        frecuencia="Mensual",
        cuando="En el mes ANTERIOR al reto: corrido en diciembre usa datos a noviembre y arma el reto de enero.",
        que_hace=("Reto de ticket (escala 1 y 2) y de impulso (Cereales, Galletas, Inka Chips) por cliente. "
                  "Paso 1: línea base LightGBM de todas las DEX. Pasos 2–3: línea base de cada cliente y reglas de exigencia v6. "
                  "Pasos 4–5: impulso con TimesFM (AI.FORECAST), solo Huancayo, Minali y Rodríguez. Paso 6: junta ticket e impulso."),
        carpeta="Creacion Retos/diadia/Reto Ticket/RETO_TICKET_IMPULSO",
        notebooks=[
            ("Creacion Retos/diadia/Reto Ticket/RETO_TICKET_IMPULSO/1_linea_base/Modelo_global_LightGBM_produccion.ipynb", "Paso 1 · Línea base (LightGBM)",
             "Línea base de todos los clientes de todas las DEX. Escribe lb_glb_* en BigQuery. Se detiene si el mes cerrado no está cargado."),
            ("Creacion Retos/diadia/Reto Ticket/RETO_TICKET_IMPULSO/2_reto_ticket/1_Base_cliente.ipynb", "Paso 2 · Base por cliente",
             "A cada cliente del Excel le asigna su línea base de la corrida del paso 1."),
            ("Creacion Retos/diadia/Reto Ticket/RETO_TICKET_IMPULSO/2_reto_ticket/2_Reto_exigencia_v6.ipynb", "Paso 3 · Reto ticket (reglas v6)",
             "Escalera por segmento, banda, límite P35–P90 por grilla, mínimo S/ 20 / 22."),
            ("Creacion Retos/diadia/Reto Ticket/RETO_TICKET_IMPULSO/3_reto_impulso/1_TimesFM_impulso.ipynb", "Paso 4 · Impulso (TimesFM)",
             "Venta de impulso y pronóstico P50/P60/P70 con AI.FORECAST. Escribe reto_tcat_*."),
            ("Creacion Retos/diadia/Reto Ticket/RETO_TICKET_IMPULSO/3_reto_impulso/2_Reto_exigencia_impulso.ipynb", "Paso 5 · Reto impulso",
             "Reglas v6 sobre TimesFM (P60 = escala 1, P70 = escala 2)."),
            ("Creacion Retos/diadia/Reto Ticket/RETO_TICKET_IMPULSO/4_reto_final/Reto_final.ipynb", "Paso 6 · Reto final",
             "Ticket + impulso por cliente en RETO_FINAL_<mes>.xlsx. Se detiene si no son del mismo mes."),
        ],
        ejecutar=[
            "Creacion Retos/diadia/Reto Ticket/RETO_TICKET_IMPULSO/1_linea_base/Modelo_global_LightGBM_produccion.ipynb",
            "Creacion Retos/diadia/Reto Ticket/RETO_TICKET_IMPULSO/2_reto_ticket/1_Base_cliente.ipynb",
            "Creacion Retos/diadia/Reto Ticket/RETO_TICKET_IMPULSO/2_reto_ticket/2_Reto_exigencia_v6.ipynb",
            "Creacion Retos/diadia/Reto Ticket/RETO_TICKET_IMPULSO/3_reto_impulso/1_TimesFM_impulso.ipynb",
            "Creacion Retos/diadia/Reto Ticket/RETO_TICKET_IMPULSO/3_reto_impulso/2_Reto_exigencia_impulso.ipynb",
            "Creacion Retos/diadia/Reto Ticket/RETO_TICKET_IMPULSO/4_reto_final/Reto_final.ipynb",
        ],
        parametros=[
            ("Creacion Retos/diadia/Reto Ticket/RETO_TICKET_IMPULSO/entrada/clientes_reto.xlsx", None,
             "Reemplazar por la lista de clientes del mes (hoja Carga). Nadie revisa que su 'Mes Objetivo' sea el del reto."),
            ("Creacion Retos/diadia/Reto Ticket/RETO_TICKET_IMPULSO/1_linea_base/Modelo_global_LightGBM_produccion.ipynb", "ULTIMO_CERRADO",
             "None = mes anterior al de hoy. Para correr el reto de enero EN enero: \"2026-11\" (aquí y en el paso 4)."),
            ("Creacion Retos/diadia/Reto Ticket/RETO_TICKET_IMPULSO/3_reto_impulso/1_TimesFM_impulso.ipynb", "ULTIMO_CERRADO",
             "El mismo valor que en el paso 1."),
            ("Creacion Retos/diadia/Reto Ticket/RETO_TICKET_IMPULSO/1_linea_base/Modelo_global_LightGBM_produccion.ipynb", "DEX_INCLUIR",
             "None = todas las DEX. Para una prueba rápida: lista de pocas DEX."),
        ],
        avisos=["Todavía no se corrió con datos reales (solo con datos simulados): la primera corrida es la prueba.",
                "5_version_3_DEX/ es la versión anterior (reto de dic-26); el orquestador no la corre."],
    ),
    dict(
        clave="reto_marcas",
        nombre="Reto Marcas (ticket por marca)",
        linea="Dia a Dia",
        etapa="Creacion de retos",
        frecuencia="Mensual",
        cuando="Desde el día 1 del mes del reto (necesita el mes anterior cerrado).",
        que_hace=("Meta en soles por cliente sobre la marca, según su estado con ella: captación, reactivación o activo. "
                  "Hoy solo Aceites Primor (Pastas y Detergentes quedan comentados). Meta × FACTOR_META (3), llevada al "
                  "monto más cercano de 60 / 140 / 250 / 350 / 600 / 800. Solo bodegas."),
        carpeta="Creacion Retos/diadia/Reto Marcas",
        notebooks=[("Creacion Retos/diadia/Reto Marcas/Crear_Retos_DiaDia.ipynb", "Crear retos Día a Día",
                    "Deja reto_ticket_diadia_<MES>.xlsx (y uno por ciudad) con la hoja Base_Ticket en outputs/<MES>/.")],
        ejecutar=["Creacion Retos/diadia/Reto Marcas/Crear_Retos_DiaDia.ipynb"],
        parametros=[
            ("Creacion Retos/diadia/Reto Marcas/Crear_Retos_DiaDia.ipynb", "MES_RETO", "Cada mes: el mes del reto."),
            ("Creacion Retos/diadia/Reto Marcas/Crear_Retos_DiaDia.ipynb", "FACTOR_META", "Multiplica la meta personalizada (hoy 3)."),
            ("Creacion Retos/diadia/Reto Marcas/Crear_Retos_DiaDia.ipynb", "AGRUPACION_META", "'fijos' = montos 60…800; 'kmeans' = montos por datos."),
        ],
        avisos=["Las metas incrementales con factor 3 son de 2 a 10 veces la venta mensual real (el QA del notebook lo avisa)."],
    ),
    dict(
        clave="reto_surtido",
        nombre="Reto Surtido (metas de surtido ideal)",
        linea="Dia a Dia",
        etapa="Creacion de retos",
        frecuencia="Mensual",
        cuando="Desde el día 1 del mes del reto (necesita el mes anterior cerrado).",
        que_hace=("Meta de surtido ideal por cliente (imperdonables y estratégicos): max(base + CIERRE × (p90 − base), piso p55), "
                  "tope 100 %; presupuesto del reto y SKUs a pedir. Rodríguez sale de la surtido_ideal_cia actual."),
        carpeta="Creacion Retos/diadia/Reto Surtido",
        notebooks=[("Creacion Retos/diadia/Reto Surtido/metas_surtido_ideal_v14.ipynb", "Metas de surtido ideal (v14)",
                    "Deja metas_surtido_ideal_<MES>.xlsx y recomendaciones_sku_surtido_ideal_<MES>.xlsx en outputs/<MES>/.")],
        ejecutar=["Creacion Retos/diadia/Reto Surtido/metas_surtido_ideal_v14.ipynb"],
        parametros=[
            ("Creacion Retos/diadia/Reto Surtido/metas_surtido_ideal_v14.ipynb", "MES_RETO", "Cada mes: el mes del reto."),
            ("Creacion Retos/diadia/Reto Surtido/inputs/Giro_y_DEX_clientes.xlsx", None, "Reemplazar si llega un universo nuevo (hoja Clientes). Se lee solo de inputs/."),
        ],
        avisos=["Si la surtido_ideal_cia ya se refrescó con el mes nuevo, Rodríguez sale con cumplimiento bajo: revisar la línea 'Foto cia'."],
    ),
    dict(
        clave="grupos_ac_huancayo",
        nombre="Grupos acción y control · MBA Huancayo",
        linea="Dia a Dia",
        etapa="Grupos accion y control",
        frecuencia="Puntual",
        cuando="Análisis por etapas (emparejamiento may–oct 2026, medición nov 2026). No es una corrida mensual.",
        que_hace=("Impacto de tener Día a Día en MBA Huancayo: acción = bodegas de MBA; control = DEX del sur sin Día a Día "
                  "(DEXSUR, MADEX, AMBAS). Hay dos diseños: original (≥ 4 de 6 meses) y _frec2a6 (2 a 6 meses); falta decidir el oficial."),
        carpeta="Grupos Accion y Control",
        notebooks=[
            ("Grupos Accion y Control/diadia/GA_GC _huancayo/matching_accion_control_diadia_huancayo_escenarios_frec2a6.ipynb", "1 · Escenarios (frec 2–6)",
             "3 controles × total + 5 categorías: embudo, n mínimo, pares."),
            ("Grupos Accion y Control/diadia/GA_GC _huancayo/matching_accion_control_diadia_huancayo_iteracion_comparabilidad_frec2a6.ipynb", "2 · Iteración de comparabilidad",
             "Itera el emparejamiento hasta lograr grupos comparables."),
            ("Grupos Accion y Control/diadia/GA_GC _huancayo/matching_accion_control_diadia_huancayo_medibilidad_frec2a6.ipynb", "3 · Medibilidad",
             "Mínimo de clientes por alcance y segmento. Sin BigQuery."),
            ("Grupos Accion y Control/diadia/GA_GC _huancayo/matching_accion_control_diadia_huancayo_escenarios_medicion_nov_frec2a6.ipynb", "4 · Medición de noviembre",
             "Brecha, IC 95 % bootstrap y ANCOVA sobre los pares ya armados."),
        ],
        ejecutar=None,
        parametros=[("Grupos Accion y Control/diadia/GA_GC _huancayo/", None,
                     "Fechas fijas en cada notebook (BASELINE may–oct, MES_MEDICION \"2026-11\"). Para medir otro mes hay que cambiarlas.")],
        avisos=["Las versiones sin sufijo (≥ 4/6 meses) están en la misma carpeta; ver su LEEME.html."],
    ),
    dict(
        clave="analisis_reto_ticket_nov",
        nombre="Comparativa Reto Ticket nov-26 (estable / no estable)",
        linea="Dia a Dia",
        etapa="Analisis",
        frecuencia="Puntual",
        cuando="Análisis de una vez (corte 26/11/2026).",
        que_hace="Cumplimiento del Reto Ticket de noviembre por DEX × tipo de cliente y segmento; escenario de cierre.",
        carpeta="Analisis extra",
        notebooks=[("Analisis extra/diadia/comparativa reto ticket/analisis_reto_ticket_estable_noestable.ipynb", "Comparativa estable / no estable",
                    "Para repetirlo con otro mes hay que cambiar archivos y fecha de corte dentro del notebook.")],
        ejecutar=None,
        parametros=[],
        avisos=[],
    ),

    # =====================================================================================
    # INSUMA
    # =====================================================================================
    dict(
        clave="retos_insuma_ticket",
        nombre="Reto Ticket Insuma",
        linea="Insuma",
        etapa="Creacion de retos",
        frecuencia="Mensual",
        cuando="Antes de que empiece el reto (cambiar MES_RETO en config_retos.py).",
        que_hace=("Paso 1: tendencia de compra de cada inscrito y proyección del mes en curso. "
                  "Paso 2: objetivo en soles (base de 6 meses sin atípicos + crecimiento) agrupado en 14 grupos."),
        carpeta="Creacion Retos",
        notebooks=[
            ("Creacion Retos/insuma/01_reto_ticket/01_tendencia_clientes.ipynb", "Paso 1 · Tendencia de clientes",
             "outputs/01_reto_ticket/<MES>/tendencia_clientes_<MES>.xlsx"),
            ("Creacion Retos/insuma/01_reto_ticket/02_reto_ticket_objetivo.ipynb", "Paso 2 · Objetivo del reto",
             "outputs/01_reto_ticket/<MES>/reto_ticket_<MES>.xlsx"),
        ],
        ejecutar=["Creacion Retos/insuma/01_reto_ticket/01_tendencia_clientes.ipynb",
                  "Creacion Retos/insuma/01_reto_ticket/02_reto_ticket_objetivo.ipynb"],
        parametros=[
            ("Creacion Retos/insuma/config_retos.py", "MES_RETO", "Cada mes: el mes del reto (vale para los 5 notebooks de Insuma)."),
            ("Creacion Retos/insuma/config_retos.py", "ARCHIVO_INSCRITOS", "Si llega una lista nueva (dejarla en 00_inputs/inscritos/)."),
            ("Creacion Retos/insuma/config_retos.py", "HOJA_INSCRITOS", "Hoja de esa lista."),
        ],
        avisos=[],
    ),
    dict(
        clave="retos_insuma_mix",
        nombre="Reto Mix Insuma (por categoría y por árboles)",
        linea="Insuma",
        etapa="Creacion de retos",
        frecuencia="Mensual",
        cuando="Antes de que empiece el reto (mismo MES_RETO de config_retos.py).",
        que_hace=("Por categoría: clientes para captación, reactivación y upsell, y un ticket por categoría (MBA y Fuerzadex). "
                  "Por árboles de decisión: una base de clientes por cada rama de cada árbol."),
        carpeta="Creacion Retos",
        notebooks=[
            ("Creacion Retos/insuma/02_reto_mix/reto_mix_mba_fuerzadex.ipynb", "Reto Mix por categoría",
             "outputs/02_reto_mix/<MES>/: bases, métricas y ticket por categoría."),
            ("Creacion Retos/insuma/02_reto_mix/reto_mix_arboles_bases.ipynb", "Reto Mix por árboles de decisión",
             "outputs/02_reto_mix/<MES>/reto_mix_arboles_bases_<MES>.xlsx (una hoja por árbol × rama)."),
        ],
        ejecutar=["Creacion Retos/insuma/02_reto_mix/reto_mix_mba_fuerzadex.ipynb",
                  "Creacion Retos/insuma/02_reto_mix/reto_mix_arboles_bases.ipynb"],
        parametros=[("Creacion Retos/insuma/config_retos.py", "MES_RETO", "El mismo de todo Insuma.")],
        avisos=["Si Comercial cambia los árboles o los SKU de cada rama, se editan dentro del notebook de árboles."],
    ),
    dict(
        clave="retos_insuma_canasta",
        nombre="Reto Canasta Insuma (cross selling)",
        linea="Insuma",
        etapa="Creacion de retos",
        frecuencia="Mensual",
        cuando="Antes de que empiece el reto (mismo MES_RETO de config_retos.py).",
        que_hace="Busca productos 'gancho' que se compran junto con la categoría a impulsar (lift) y arma segmentos accionables.",
        carpeta="Creacion Retos",
        notebooks=[("Creacion Retos/insuma/03_reto_canasta/reto_canasta_cross_selling.ipynb", "Reto Canasta",
                    "outputs/03_reto_canasta/<MES>/reto_canasta_<MES>.xlsx")],
        ejecutar=["Creacion Retos/insuma/03_reto_canasta/reto_canasta_cross_selling.ipynb"],
        parametros=[("Creacion Retos/insuma/config_retos.py", "MES_RETO", "El mismo de todo Insuma.")],
        avisos=[],
    ),
    dict(
        clave="medicion_exclusion_insuma",
        nombre="Medición · exclusión del descuento digital Insuma",
        linea="Insuma",
        etapa="Medicion",
        frecuencia="Mensual",
        cuando="Día hábil 4 del mes (Brechas desconexión Insuma en el plan del equipo), con el mes anterior ya cerrado.",
        que_hace=("Brecha (pp) de compras entre los 443 clientes a los que se les quitó el descuento digital en mayo 2026 (acción) "
                  "y clientes parecidos que lo siguieron teniendo (control), con pares congelados de corrida_202609."),
        carpeta="medicion insuma",
        notebooks=[("medicion insuma/exclusion_insuma_baseline_nov26_sandbox (1).ipynb", "Exclusión descuento digital Insuma",
                    "outputs/resultado_brechas_… y base_calculo_brechas_baseline_hasta_AAAAMM.xlsx (la que se comparte).")],
        ejecutar=["medicion insuma/exclusion_insuma_baseline_nov26_sandbox (1).ipynb"],
        parametros=[
            ("medicion insuma/exclusion_insuma_baseline_nov26_sandbox (1).ipynb", "MES_CIERRE", "Cada mes: subir un mes (cierre de diciembre = \"2026-12\")."),
            ("medicion insuma/exclusion_insuma_baseline_nov26_sandbox (1).ipynb", "MES_CIERRE_ANTERIOR", "Cada mes: el último mes ya reportado."),
        ],
        avisos=["AL FINAL CIERRA TODOS LOS EXCEL ABIERTOS (taskkill /F /IM EXCEL.EXE): guardar y cerrar Excel antes de correrlo.",
                "El PPT resumen se actualiza a mano."],
    ),
]

# Atajos para el orquestador: CORRER = ["retos_diadia"] equivale a sus actividades, en ese orden.
ALIAS = {
    "retos_diadia": ["reto_ticket_impulso", "reto_marcas", "reto_surtido"],
    "retos_insuma": ["retos_insuma_ticket", "retos_insuma_mix", "retos_insuma_canasta"],
}

# Carpetas de referencia que ya no se corren (salen en el portal, no en el orquestador).
HISTORICO = [
    ("seguimiento diario retos(octubre)", "Seguimiento diario de octubre 2026", "Versión anterior del seguimiento. Reemplazada; no correr."),
    ("1. Proyecto_RetoTicket", "Proyecto Reto Ticket (modelo de pronóstico)", "Gantt y PPT técnica del modelo LightGBM. Sin notebooks."),
    ("Analisis extra", "Metas de surtido ideal v14 / v15 (Analisis extra/surtido)", "Origen del Reto Surtido; v15 acepta registrados sin reto."),
]


# =========================================================================================
# PLAN MENSUAL DEL EQUIPO (calendario por dia habil, seccion Loyalty)
# Nombres tal cual el calendario del equipo. dias = [(desde, hasta, tipo)] con tipo
# "E" ejecucion, "I" iteracion / levantamiento, "C" continuo (todo el mes).
# claves = actividades del catalogo (o atajos); abrir = notebooks que abre la fila del portal.
# =========================================================================================
_RT = "Creacion Retos/diadia/Reto Ticket/RETO_TICKET_IMPULSO/"
PLAN_MENSUAL = [
    dict(nombre="Reto ticket surtido", responsable="Alexis", frente="", criticidad="alta", no_parar=True,
         nota="1er hábil", dias=[(1, 1, "E"), (2, 2, "I")], claves=["reto_surtido"],
         abrir=[("Creacion Retos/diadia/Reto Surtido/metas_surtido_ideal_v14.ipynb", "Metas surtido v14")]),
    dict(nombre="Brechas desconexión Insuma", responsable="Diego", frente="AS", criticidad="media", no_parar=False,
         nota="", dias=[(4, 4, "E")], claves=["medicion_exclusion_insuma"],
         abrir=[("medicion insuma/exclusion_insuma_baseline_nov26_sandbox (1).ipynb", "Exclusión Insuma")]),
    dict(nombre="Retos loyalty Insuma", responsable="Diego", frente="AS", criticidad="alta", no_parar=False,
         nota="", dias=[(11, 11, "E"), (12, 12, "I")], claves=["retos_insuma"],
         abrir=[("Creacion Retos/insuma/config_retos.py", "config (MES_RETO)"),
                ("Creacion Retos/insuma/01_reto_ticket/01_tendencia_clientes.ipynb", "Ticket 1"),
                ("Creacion Retos/insuma/01_reto_ticket/02_reto_ticket_objetivo.ipynb", "Ticket 2"),
                ("Creacion Retos/insuma/02_reto_mix/reto_mix_mba_fuerzadex.ipynb", "Mix"),
                ("Creacion Retos/insuma/02_reto_mix/reto_mix_arboles_bases.ipynb", "Árboles"),
                ("Creacion Retos/insuma/03_reto_canasta/reto_canasta_cross_selling.ipynb", "Canasta")]),
    dict(nombre="Retos mix aceite Cajamarca", responsable="Diego", frente="", criticidad="alta", no_parar=False,
         nota="", dias=[(13, 13, "E"), (14, 14, "I")], claves=["reto_marcas"],
         abrir=[("Creacion Retos/diadia/Reto Marcas/Crear_Retos_DiaDia.ipynb", "Reto Marcas")]),
    dict(nombre="Reto ticket impulso", responsable="Diego", frente="", criticidad="alta", no_parar=True,
         nota="día 28", dias=[(20, 20, "E"), (21, 21, "I")], claves=["reto_ticket_impulso"],
         abrir=[(_RT + "3_reto_impulso/1_TimesFM_impulso.ipynb", "TimesFM"),
                (_RT + "3_reto_impulso/2_Reto_exigencia_impulso.ipynb", "Exigencia impulso"),
                (_RT + "4_reto_final/Reto_final.ipynb", "Reto final")]),
    dict(nombre="Reto ticket total", responsable="Diego", frente="", criticidad="alta", no_parar=True,
         nota="día 28", dias=[(20, 20, "E"), (21, 21, "I")], claves=["reto_ticket_impulso"],
         abrir=[(_RT + "1_linea_base/Modelo_global_LightGBM_produccion.ipynb", "Línea base"),
                (_RT + "2_reto_ticket/1_Base_cliente.ipynb", "Base cliente"),
                (_RT + "2_reto_ticket/2_Reto_exigencia_v6.ipynb", "Exigencia v6")]),
    dict(nombre="Seguimiento reto ticket", responsable="Diego", frente="MLOps", criticidad="media", no_parar=True,
         nota="", dias=[(1, 22, "C")], texto="producción · CMP y AS · diario", claves=[],
         abrir=[], fuera="Corre en producción (repositorio de MLOps); no está en esta carpeta."),
    dict(nombre="Seguimiento reto mix", responsable="Diego", frente="", criticidad="media", no_parar=True,
         nota="activo", dias=[(1, 22, "C")], texto="activo · CMP y AS · diario", claves=["seguimiento_diario"],
         abrir=[("seguimiento diario retos/EJECUTAR_SEGUIMIENTOS_DIARIOS.ipynb", "Orquestador del seguimiento")]),
]
DIAS_HABILES_MES = 22
SEMANAS = [("Semana 1", 1, 5), ("Semana 2", 6, 10), ("Semana 3", 11, 15), ("Semana 4", 16, 20), ("Cierre", 21, 22)]

BACKLOG = [  # (nombre, detalle tal cual el calendario, estado, clave del catalogo o "")
    ("Grupos acción y control Huancayo", "Loyalty / CMP · Alexis · 1 d +2 · crit. media", "En iteración u on going", "grupos_ac_huancayo"),
    ("Despliegue y validación modelo reto ticket", "Loyalty / CMP · Alexis · 3 d · crit. alta · on going", "En iteración u on going", ""),
    ("Digitalización CPB", "Loyalty / CMP · Alexis · ejecución de retos", "Por iniciar", ""),
    ("Incrementalidad retos Aforza", "Loyalty / CMP · Jessi · diagnóstico y marco metodológico", "Por iniciar", ""),
]

_FERIADOS_FIJOS = ["01-01", "05-01", "06-07", "06-29", "07-23", "07-28", "07-29", "08-06", "08-30",
                   "10-08", "11-01", "12-08", "12-09", "12-25"]   # feriados nacionales de Peru


def _feriados(anio):
    import datetime
    from dateutil.easter import easter
    p = easter(anio)
    fechas = {datetime.date(anio, int(m), int(d)) for m, d in (f.split("-") for f in _FERIADOS_FIJOS)}
    return fechas | {p - datetime.timedelta(days=3), p - datetime.timedelta(days=2)}   # jueves y viernes santo


def dia_habil(fecha=None):
    """Numero de dia habil del mes (lunes a viernes sin feriados nacionales). None si la fecha no es habil."""
    import datetime
    fecha = fecha or datetime.date.today()
    fer = _feriados(fecha.year)
    habil = lambda d: d.weekday() < 5 and d not in fer   # noqa: E731
    if not habil(fecha):
        return None
    return sum(habil(fecha.replace(day=k)) for k in range(1, fecha.day + 1))


def plan_del_dia(n):
    """Filas del plan con algo que hacer el dia habil n (sin las continuas)."""
    return [(p, t) for p in PLAN_MENSUAL for d, h, t in p["dias"] if t != "C" and d <= n <= h]


def plan_de_actividad(clave):
    """Filas del plan que usan esta actividad (directo o por atajo)."""
    return [p for p in PLAN_MENSUAL if any(clave in ALIAS.get(c, [c]) for c in p["claves"])]


def actividad(clave):
    for a in ACTIVIDADES:
        if a["clave"] == clave:
            return a
    raise KeyError(f"No existe la actividad '{clave}'. Claves: {[a['clave'] for a in ACTIVIDADES]} · atajos: {list(ALIAS)}")


def expandir(claves):
    """Convierte claves y atajos en la lista de actividades, sin repetir y en el orden pedido."""
    salida = []
    for c in claves:
        for k in ALIAS.get(c, [c]):
            a = actividad(k)
            if a not in salida:
                salida.append(a)
    return salida
