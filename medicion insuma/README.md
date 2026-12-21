# Medición: exclusión del descuento digital Insuma

Mide qué pasó con las compras de los clientes a los que **se les desconectó el descuento digital de Insuma en mayo 2026** (grupo acción), comparándolos con clientes parecidos que siguieron con el descuento (grupo control).

Se corre **una vez al mes**, cuando cierra el mes anterior. Cada corrida agrega un mes y deja iguales los meses ya reportados.

## Cómo se mide

- **Brecha (pp)** = (venta del mes de la acción / su baseline) − (venta del mes del control / su baseline).
- **Baseline:** venta promedio mensual de **dic-25 a may-26**. Cada cliente se compara contra su propio nivel anterior.
- **Meses medidos:** desde **jun-26**, porque el descuento se desconectó en mayo. **ACUM** es el promedio mensual de todos los meses medidos.
- **Tres grupos**, cada uno con su propio emparejamiento: **Global** (volumen total), **Salsas** y **Aceites**.
- **Dos miradas:**
  - **Vista A:** el control sale de la misma DEX (0304 Fuerzadex, 0284 MBA).
  - **Vista B:** el control se completa con Medina (0302) para Fuerzadex y con Minali (0286) para MBA.
- **Reglas del emparejamiento:**
  - GA con GA y PA con PA.
  - Misma DEX y mismo segmento.
  - Volumen parecido: ±0.30 en logaritmo.
  - Solo clientes que compraron por Insuma en cada mes del baseline.
  - 3 controles por cliente acción.
- **Los pares están congelados.** Se usan siempre los de la primera corrida (`referencia/corrida_202609`) para que los meses ya reportados no cambien.

## Estructura

```
medicion insuma/
├── exclusion_insuma_baseline_nov26_sandbox (1).ipynb   ← notebook principal (todo el cálculo)
├── crear_resumen_pivots.py      ← arma la hoja "Resumen" (tablas dinámicas) del Excel base; lo reescribe el notebook
├── inputs/
│   └── EXCLUSIÓN DTO DIGITAL INSUMA PUNTOS 1.xlsx   ← grupo acción (443 clientes)
├── cache/                       ← descarga de BigQuery (panel_<hash>.parquet + su .sql)
├── referencia/corrida_202609/   ← pares acción–control originales y brechas de la 1ª corrida. NO BORRAR
└── outputs/                     ← resultados de cada corrida (sufijo _hasta_AAAAMM)
```

## Cada mes

1. Esperar a que la venta del mes esté completa. Lo acordado es correr el **viernes**.
2. En la celda de configuración, subir un mes en:
   - `MES_CIERRE`: el último mes cerrado, por ejemplo `"2026-12"`.
   - `MES_CIERRE_ANTERIOR`: el último mes ya reportado, por ejemplo `"2026-11"`.
3. **Guardar y cerrar todos los Excel abiertos.** La última celda ejecuta `taskkill /F /IM EXCEL.EXE`, que los cierra todos sin preguntar.
4. Correr todo el notebook. La primera vez descarga de BigQuery; después usa `cache/`.
5. Revisar:
   - **Sección 1:** que no aparezca el AVISO de mes incompleto.
   - **Sección 4.1:** que diga "Se usan los PARES ANTERIORES (congelados)".
   - **Sección 6.1:** que diga "OK: los meses ya reportados no cambian".

## Outputs (`outputs/`)

| Archivo | Qué es |
|---|---|
| `resultado_brechas_baseline_hasta_AAAAMM.xlsx` | Resultado principal: brechas por vista (hojas `brechas_vista_A/B`, rojo/verde = significativo), `detalle_largo` con IC 95% y volumen incremental, DiD, embudo y balance |
| `base_calculo_brechas_baseline_hasta_AAAAMM.xlsx` | Base acción–control mes a mes, con hoja `Resumen` (tablas dinámicas). Es el Excel que se comparte |
| `resumen_exclusion_insuma_hasta_AAAAMM.pptx` | PPT resumen. **No lo genera el notebook**: se actualizó aparte a partir del PPT de octubre |

**Historial:**
- `base_calculo_brechas_baseline.xlsx` (sin sufijo): es la base de la corrida de octubre, la que se compartió en noviembre.
- `base_accion_control_mes_a_mes_hasta_202611.xlsx`: es una versión anterior de la base de noviembre, con las tablas de la hoja Resumen pegadas. Usar `base_calculo_brechas_baseline_hasta_202611.xlsx`.

## Notas

- **Corridas reportadas:**

  | Corrida | Cierre | Meses medidos |
  |---|---|---|
  | Octubre | sep-26 | jun–sep |
  | Noviembre | oct-26 | jun–oct |
  | Diciembre | nov-26 | jun–nov |

  En noviembre de 2026 el volumen salió al 83% del de los meses anteriores. En BigQuery no cambió entre el 04-12 y el 07-12.
- **No usar Aceites PA.** Tiene 1 solo cliente acción, así que su "significancia" no es real.
- **Lectura hasta nov-26:** el total no es concluyente (vista A −6.5 pp, vista B +0.3 pp). Lo que se repite en las dos vistas es la caída en **MBA Huancayo** y en **PA**.
- **Datos de BigQuery:**
  - Billing en el proyecto `acpe-dev-uc-sandbox-aa`.
  - Tablas `cr_venta_cliente_dex_diario`, `cr_cliente_dex`, `cr_cliente_alicorp` y `s4_material_fert_hawa`.
