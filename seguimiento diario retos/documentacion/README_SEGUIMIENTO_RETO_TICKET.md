# Seguimiento del Reto Ticket: ciudades y DEX

> Guía completa del Reto Ticket (creación del objetivo y seguimiento, con todos los inputs y outputs): `README_RETO_TICKET.md`, en la carpeta raíz de loyalty. Este archivo cubre solo el seguimiento de ciudades y DEX.

Dos notebooks con la misma lógica. Miden, para cada cliente inscrito, **cuánto lleva comprado en el mes del reto** frente a su **objetivo en soles**, y lo comparan con el mes anterior.

| | Ciudades (Día a Día) | DEX (Insuma) |
|---|---|---|
| Notebook | `SEGUIMIENTO_RETO_TICKET_TODAS_CIUDADES.ipynb` | `SEGUIMIENTO_RETO_TICKET_DEX.ipynb` |
| Quiénes | Cajamarca y Huánuco | Fuerzadex y MBA |
| Negocio que cuenta | CP1, CP2 | ASG, ASP, ASL |
| Canal que cuenta | `des_pedido_web = 'Dia a Dia'` | `des_pedido_web` en `Insuma`, `Nitro` |
| Excel de inscritos | `IDS inscritos Reto.xlsx` | `IDS inscritos Reto-Insuma.xlsx` |
| Columna `vendedor` en la salida | Sí | No |

Los dos miden la venta **con IGV** (`mnt_venta_real_con_igv`).

---

## 1. Inputs

### Excel de inscritos (uno por notebook)

Desde el 03/11/2026 se lee de `seguimiento diario retos\inputs\<canal>\<mes>\` (el mes que se sigue hoy: del 1 al 5 el anterior, desde el 6 el nuevo). El libro de Iris se copia ahí cada mes. Los resultados se siguen guardando en la carpeta de Iris. Tiene **una hoja visible por ciudad o DEX**; el notebook procesa todas las hojas visibles e ignora las ocultas.

| Notebook | Carpeta de inputs | Hojas visibles hoy |
|---|---|---|
| Ciudades | `inputs\diadia\<mes>\IDS inscritos Reto.xlsx` | `CAJAMARCA`, `HUANUCO` |
| DEX | `inputs\insuma\<mes>\IDS inscritos Reto-Insuma.xlsx` | `FUERZADEX`, `MBADEX` |

Desde noviembre, el notebook DEX también acepta un libro por DEX con la hoja `Retos Ticket`: `Retos Fuerzadex - <mes>.xlsx` y `Retos MBA - <mes>.xlsx`. Ahí las columnas se llaman `Cliente` y `Objetivo Estandarizado`; el notebook las lee como `COD_CLIENTE` y `Objetivo en rango`, y los resultados siguen saliendo en `FUERZADEX` y `MBADEX`.

Columnas que lee de cada hoja:

| Columna | Para qué se usa |
|---|---|
| `COD_CLIENTE` | Código del cliente. Se rellena con ceros a 10 dígitos y se usa para consultar BigQuery. |
| `Objetivo en rango` | Objetivo en soles del cliente para el mes. Es el que se cargó al programa. |

Para que una ciudad o DEX **no** se procese, basta ocultar su hoja. Las hojas auxiliares (`... set`, meses pasados) deben estar ocultas.

### Tablas de BigQuery (proyecto `acpe-dev-uc-sandbox-aa`)

| Tabla | Campos | Para qué |
|---|---|---|
| `delivery_reporte_comercial.cr_venta_sell_out_actual` | `cod_cliente_dex`, `nom_cliente_dex`, `periodo`, `mnt_venta_real_con_igv`, `cod_negocio`, `des_pedido_web` | Venta del cliente en el mes anterior y en el mes del reto |
| `delivery_reporte_comercial.cr_venta_sell_out_actual` (solo Ciudades) | `cod_territorio_dex` | Vendedor(es) del cliente, tomados de sus compras de los dos meses |
| `delivery_cliente_gtm.cr_segmentacion` | `cod_interlocutor`, `des_segmento_transaccional`, `des_segmento_estrategica` | Segmentos del cliente (periodo `PERIODO_SEGMENTACION`, hoy `2026-09-01`) |

### Parámetro

| Parámetro | Valor | Qué hace |
|---|---|---|
| `MES_RETO` | `"auto"` | Cambia de mes el **día 6**: del 1 al 5 sigue el mes anterior (se cierra con las últimas ventas de sell out) y desde el 6 mide el mes nuevo. La regla está en `mes_reto.py` (`DIA_CAMBIO_MES`). Para repetir un mes pasado, ponerlo a mano, por ejemplo `"2026-09"`. |
| `PERIODO_SEGMENTACION` | `"2026-09-01"` | Periodo de `cr_segmentacion` del que salen los segmentos. No afecta la venta. |
| `HOJAS_A_PROCESAR` | `[]` | Vacío = todas las hojas visibles. También se puede listar solo algunas. |

---

## 2. Procesamiento

Para cada hoja visible del Excel:

1. **Lee los clientes** (`COD_CLIENTE`) y el `Objetivo en rango`.
2. **Consulta BigQuery** con esos clientes. El query arma una fila por cliente con:
   - su segmento transaccional y estratégico,
   - `Facturacion_MES_PASADO` y `Facturacion_MES_ACTUAL`: suma de `mnt_venta_real_con_igv` en cada mes, con el negocio y el canal de la tabla de arriba. Si no compró, queda en 0.
3. **Cruza** con el objetivo por código de cliente.
4. **Calcula dos columnas:**
   - `Avance_Reto` = `Facturacion_MES_ACTUAL / Objetivo_en_rango × 100`, redondeado a 2 decimales y con el signo `%`.
   - `EL AVANCE ES MAYOR A M-1?` = `SI` si `Facturacion_MES_ACTUAL > Facturacion_MES_PASADO`, si no `NO`.
5. **Exporta** un Excel por hoja.

El mes del reto y el mes anterior salen solo de `MES_RETO`; no hay fechas que cambiar a mano.

---

## 3. Outputs

Un Excel por ciudad o DEX, que se guarda en la misma carpeta del Excel de inscritos:

```
<carpeta del Excel de inscritos>\Outputs Seguimiento\<HOJA>\<AAAA-MM>\<HOJA>_SEGUIMIENTO_RETO_TICKET-<dd-mm-aa>.xlsx
```

Por ejemplo: `Outputs Seguimiento\CAJAMARCA\2026-10\CAJAMARCA_SEGUIMIENTO_RETO_TICKET-19-10-26.xlsx`. Las carpetas se crean solas. Si corres dos veces el mismo día, el archivo se sobrescribe.

Una sola hoja, `RETO_TICKET`, con una fila por cliente:

| Columna | Qué es |
|---|---|
| `cod_cliente` | Código de 10 dígitos |
| `nom_cliente_dex` | Nombre del cliente |
| `vendedor` | Código(s) de territorio. Solo en Ciudades |
| `des_segmento_transaccional`, `des_segmento_estrategica` | Segmentos del cliente |
| `Facturacion_MES_PASADO` | Venta con IGV del mes anterior |
| `Facturacion_MES_ACTUAL` | Venta con IGV del mes del reto, a la fecha |
| `Objetivo_en_rango` | Objetivo en soles del Excel de inscritos |
| `Avance_Reto` | % del objetivo alcanzado |
| `EL AVANCE ES MAYOR A M-1?` | `SI` o `NO` |

Al final, el notebook muestra una tabla resumen con las hojas procesadas y el número de clientes de cada una.

---

## 4. Cada mes

1. Dejar el Excel de inscritos del mes nuevo en `inputs\<canal>\<AAAA-MM>\` antes de la primera corrida del día 6 (crear la carpeta del mes si no existe). Del 1 al 5 el notebook sigue leyendo la carpeta del mes anterior, que no se toca.
2. Dejar visibles solo las hojas que se van a medir.
3. Correr el notebook completo. `MES_RETO = "auto"` no se toca.

## 5. Cosas a tener en cuenta

- **Qué ventas cuenta cada uno.** El seguimiento de Ciudades mide solo el canal Día a Día; la creación actual del objetivo de Ciudades también usa solo ese canal. El de DEX mide todo Alicorp Soluciones (ASG, ASP, ASL) por Insuma y Nitro; desde octubre 2026 ya no se filtra por categoría. Antes solo contaban Aceites y Salsas.
- **Clientes sin segmentación.** El query parte de `cr_segmentacion`, así que un cliente del Excel que no esté ahí en el periodo de segmentación **no aparece en la salida**. Conviene comparar el número de clientes del resumen con las filas del Excel de inscritos.
- **Objetivo vacío.** Si un cliente no tiene `Objetivo en rango`, `Avance_Reto` queda como `nan%`.
- **Periodo de segmentación.** Se cambia en `PERIODO_SEGMENTACION` (celda 2), no dentro del query. No afecta la venta, solo los segmentos.
