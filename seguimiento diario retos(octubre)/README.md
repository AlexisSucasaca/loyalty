# Seguimiento diario de retos

Notebooks que miden **día a día cuánto avanza cada cliente en su reto** del mes. Para cada cliente calculan cuánto compró dentro de la vigencia, si cumplió y cuántos puntos le corresponden.

> **Estado:** el material es de **octubre 2026**: la última actualización fue el 20-10-2026 y las salidas son del 07-10 al 20-10. No hay salidas de noviembre en esta carpeta.

## Notebooks

| Notebook | Reto que mide | Inputs | Salida |
|---|---|---|---|
| `SEGUIMIENTO_RETO_TICKET_TODAS_CIUDADES.ipynb` | Reto Ticket **Día a Día** (Cajamarca, Huánuco): avance en soles frente al objetivo | `IDS inscritos Reto.xlsx` (carpeta compartida de Loyalty 2026) | `Outputs Seguimiento/<CIUDAD>/<MES>/` en esa misma carpeta compartida |
| `SEGUIMIENTO_RETO_TICKET_DEX.ipynb` | Reto Ticket **Insuma** (Fuerzadex, MBA) | `IDS inscritos Reto-Insuma.xlsx` | Igual que el anterior |
| `MedicionRetoMixTicket.ipynb` | Reto Mix Ticket: compra en soles de la marca del reto. Octubre: Aceites Primor, metas S/ 50, 100 y 200 | `ACEITES RETO OCT.xlsx` | `Salidas/2026-10/SEGUIMIENTO_RETO_MIX_TICKET-<fecha>.xlsx` |
| `MedicionRetoMixAlacena.ipynb` | Retos por producto: comprar la cantidad pedida **en un solo pedido** de Día a Día. "Pedido" se toma como mismo cliente + mismo día | `BASE RETOS OCT - CAJAMARCA Y LIMA.xlsx` | `Salidas/2026-10/RETO_MIX_ALACENA_FINAL-<fecha>.xlsx`, `RETO_ALACENA_POR_CIUDAD_RETO-<fecha>.xlsx` y por ciudad |
| `MedicionRetoSurtido.ipynb` | Retos de surtido: imperdonables y estratégicos, contra la lista de SKUs de cada cliente | `Plantilla DD PUNTOS FINAL - con0.xlsx` (hoja `Carga`), `recomendaciones_sku_surtido_ideal.xlsx` | `Salidas/2026-10/RETO_SURTIDO_FINAL-<fecha>.xlsx` |
| `Seguimiento_Categorias_actualizado (2).ipynb` | Efectividad de los retos por categoría de Insuma | Plantilla de retos y `Retos Ins_MTD_Oct.xlsx` | `Efectividad_retos_insuma<fecha>.xlsx` / `Actualizacion_retos_insuma<fecha>.xlsx` (**por confirmar**) |

El detalle de los dos seguimientos del Reto Ticket (columnas, reglas y cuidados) está en [`README_SEGUIMIENTO_RETO_TICKET.md`](README_SEGUIMIENTO_RETO_TICKET.md).

## Cómo se corre

- **Qué se cambia cada mes:** solo la celda `1. CONFIGURACION` de cada notebook (archivo de inscritos, fechas de vigencia, retos y tabla de puntos). En los seguimientos de Reto Ticket, `MES_RETO = "auto"` toma el mes de ayer.
- **Orden el mismo día:** `MedicionRetoMixTicket` → `MedicionRetoMixAlacena` → `MedicionRetoSurtido`. El último agrega sus hojas al Excel combinado `RETOS_DIADIA_<CIUDAD>-<fecha>.xlsx` de cada ciudad.
- **Qué venta cuenta:**
  - **Retos Día a Día:** canal `Dia a Dia`, negocios CP1 y CP2, con IGV.
  - **Retos Insuma:** negocios ASG, ASP y ASL.

## Salidas (`Salidas/`)

```
Salidas/<AAAA-MM>/
├── RETO_MIX_ALACENA_FINAL-<dd-mm-aa>.xlsx, RETO_SURTIDO_FINAL-..., SEGUIMIENTO_RETO_MIX_TICKET-...   ← consolidado
└── CAJAMARCA/ · HUANUCO/ · LIMA/                                                                    ← un archivo por ciudad y día
```

Cada corrida genera archivos nuevos con la fecha en el nombre. No se sobrescriben.

## Otros archivos

- `Resumen Reto Mix Octubre.xlsx`, `Resumen Reto Ticket - Insuma Puntos Octubre.xlsx` y `Retos Ins_MTD_Oct.xlsx`: resúmenes de octubre.
- `reto_ticket_COMPARATIVO_ESCENARIOS 2.xlsx`: comparación de escenarios del Reto Ticket.

## Notas

- **Rutas fijas a otra carpeta.** Varios notebooks apuntan a `Documentos\trabajos\amenidades\loyalty\...` (la ubicación anterior) o a la carpeta compartida de Loyalty 2026, no a esta. Antes de correrlos aquí, revisar las rutas de la celda de configuración.
- **BigQuery:** billing en el proyecto `acpe-dev-uc-sandbox-aa`. La venta sale de `cr_venta_sell_out_actual`.
