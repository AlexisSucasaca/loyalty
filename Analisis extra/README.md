# Análisis extra

Análisis **puntuales** que apoyan a los retos: no son corridas mensuales fijas. Cada subcarpeta responde una pregunta concreta de negocio.

| Carpeta | Pregunta |
|---|---|
| `diadia/comparativa reto ticket/` | ¿Cómo va el cumplimiento del Reto Ticket Día a Día de noviembre 2026, según el tipo de cliente? |
| `surtido/` | ¿Qué meta de surtido ideal darle a cada cliente y qué SKUs debería pedir? |

## `diadia/comparativa reto ticket/`

Notebook: `analisis_reto_ticket_estable_noestable.ipynb`, con **corte al 26-nov-2026**.

**Qué analiza:**
- Cumplimiento del Reto Ticket por **DEX** (MBA Huancayo, Rodríguez–Cajamarca, Minali–Huánuco) × **tipo de cliente** (estable / no estable) y por segmento.
- Si una exigencia mayor del reto se traduce en menos cumplimiento.
- La venta actual frente a la de **noviembre 2025**, que se baja de BigQuery y queda guardada en `venta_nov2025_bq.csv`.
- Un escenario de cierre del mes.

| Inputs | Outputs |
|---|---|
| `BASE_3DEX_2026_11.xlsx` | `analisis_reto_ticket_estable_noestable_2026-11-26.xlsx` |
| `prd_..._SEGUIMIENTO_RETO_TICKET_2026-11*.xlsx` (seguimiento de Cajamarca, Huancayo y Huánuco) | `foco_cierre_reto_ticket_2026-11-26.xlsx` |
| `Copia de Plantilla-Cliente-Perfecto-con surtido Noviembre 2026.xlsx` (**no está en la carpeta**) | `reporte_reto_ticket_nov2026.html` (reporte para abrir en el navegador) |

## `surtido/`

Notebooks de **metas e incentivos de surtido ideal**. `v15_registrados` es la versión más reciente y `v14` la anterior.

- **Cómo se corre:**
  - En la celda de parámetros, cambiar `MES_CIERRE` y, en v15, también `ARCHIVO_UNIVERSO`.
  - La ventana de 3 meses y los nombres de los Excel se calculan solos.
- **Meta:** `meta = max(base + CIERRE × (p90 − base), piso p55)`, con tope de 100%.
  - `base` es el cumplimiento del cliente en la ventana.
  - El p90 y el piso salen de su celda DEX × tipo × segmentación.
- **Regla de seguridad:** un cliente sin meta no recibe presupuesto de reto.
- **Fuentes por DEX:**
  - **Fuerzadex, Minali y MBA:** `cr_surtido_ideal`.
  - **Rodríguez:** `surtido_ideal_cia`.
- **Universo:**
  - **v14:** inscritos.
  - **v15:** también acepta el registro de clientes (`Registrados_sin_reto_*.xlsx`, hoja `Sin reto`).

| Inputs | Outputs (mes 2026-11) |
|---|---|
| `Giro_y_DEX_clientes.xlsx`, `Registrados_sin_reto_Dic2026 (1).xlsx` | `metas_surtido_ideal_2026-11_registrados_sin_reto.xlsx` |
| | `recomendaciones_sku_surtido_ideal_2026-11_registrados_sin_reto.xlsx` |
| | `skus_a_pedir_surtido_ideal_2026-11_tope95_min1_registrados_sin_reto.xlsx` |
| | `skus_a_pedir_surtido_ideal_2026-11_tope95_min1 1.xlsx` (unos 7.7 MB; parece de una corrida anterior, **por confirmar**) |

## Notas

- **BigQuery:** billing en el proyecto `acpe-dev-uc-sandbox-aa`.
