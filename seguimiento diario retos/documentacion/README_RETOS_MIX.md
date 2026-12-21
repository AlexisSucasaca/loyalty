# Seguimiento diario de los retos Mix

Guía de los cinco notebooks de seguimiento que se corren juntos cada día con `EJECUTAR_SEGUIMIENTOS_DIARIOS.ipynb`. Para cada reto dice **a quién mide, qué tiene que lograr el cliente, qué Excel necesita y qué Excel deja**. Está escrita con lo que corre en **noviembre 2026**.

| # | Reto | Notebook |
|---|---|---|
| 1 | Mix Alacena (retos por producto) | `MedicionRetoMixAlacena` |
| 2 | Surtido (Imperdonables y Estratégicos) | `MedicionRetoSurtido` |
| 3 | Conservas y Aceites | `MedicionRetoConservasAceites` |
| 4 | Reto Ticket Día a Día (2 escalas, por DEX) | `SEGUIMIENTO_RETO_TICKET_ESCALAS` |
| 5 | Retos por categoría Insuma | `Seguimiento_Categorias_actualizado (2)` |

> Los archivos de entrada de cada mes están descritos uno por uno en `inputs\LEEME.md`. El Reto Ticket de ciudades y el de Insuma (DEX) tienen su propia guía: `README_SEGUIMIENTO_RETO_TICKET.md`.

---

## 1. Los cinco retos de un vistazo

| Reto | A quién mide (noviembre) | Qué tiene que lograr el cliente | Cumple cuando… |
|---|---|---|---|
| **Mix Alacena** | Cajamarca y Lima, Día a Día | Comprar un producto concreto en **un solo pedido** | Tiene un pedido con la cantidad pedida de cada producto de su reto |
| **Surtido** | Huancayo y Huánuco, Día a Día | Comprar productos **distintos de su propia lista** de surtido ideal (imperdonables y estratégicos) | Los productos distintos que compró llegan a su meta |
| **Conservas y Aceites** | Huancayo y Cajamarca, Día a Día | Comprar soles de las marcas del reto (en noviembre, solo Aceites) | Su venta neta del mes llega a su meta en S/ |
| **Ticket Día a Día** | MBA Huancayo, Minali y Rodríguez | Vender en el mes más que su escala 1 o su escala 2 | La venta del mes llega a la escala |
| **Categorías Insuma** | Fuerzadex y MBA, Insuma | Una compra de la categoría o de los SKU de su reto (varía por reto) | Cumple la regla de su tipología (E1 a E4) |

Los retos por producto de noviembre son cinco: Casino Turrón (six pack), Bolívar Cuidado Total 730 g, Inka Chips Salada 33 g (tira x6), Panetón Blanca Flor 900 g (bolsa) y Mayonesa Alacena 50 g (tira = 8 sachets). El orquestador todavía los llama "7 retos": eran siete en octubre.

**Qué venta cuenta.** Los cuatro primeros miden solo pedidos **Día a Día** de productos Core + Value (negocios CP1 y CP2). Categorías Insuma mide Insuma y Nitro (negocios ASG, ASP y ASL). Los puntos **no** salen en ningún Excel: los define Comercial y los archivos solo dicen SI/NO.

---

## 2. Cómo se corre

Se abre `EJECUTAR_SEGUIMIENTOS_DIARIOS.ipynb` y se corre completo. Va ejecutando los notebooks uno tras otro y al final muestra un resumen.

- **Orden.** Alacena corre primero y crea el Excel combinado de cada ciudad; Surtido y Conservas y Aceites le agregan sus hojas. Por eso no hay que cambiar ese orden. Ticket Día a Día y Categorías son independientes.
- **Mes que se sigue.** Del día 1 al 5 se sigue el mes anterior; desde el día 6, el mes nuevo (regla en `mes_reto.py`). Para repetir un mes a mano: `MES_FORZADO = "AAAA-MM"` en ese archivo, y volver a `None` después.
- **Si un notebook falla**, el orquestador sigue con el siguiente y al final lista el error. Cada notebook ya ejecutado, con todos sus resultados, queda en `Ejecuciones\<fecha y hora>\`.
- **Estados.** `OK`; `ERROR` (mirar la copia en `Ejecuciones`); `SIN ARCHIVOS` (terminó sin error pero no generó ningún Excel, revisar); `NO APLICA` (ese notebook no corre este mes: en noviembre, Mix Ticket Primor y Ticket de ciudades).
- **Avisos.** Las líneas con `[!]` no son errores; son cosas a revisar (por ejemplo, clientes sin ciudad o sin lista).

Resumen que muestra el orquestador al final (corrida de noviembre; tiempos de referencia):

| Notebook | Estado | Tiempo | Excel nuevos | Avisos |
|---|---|---|---|---|
| Mix Alacena | OK | 01:39 | 6 | 0 |
| Surtido | OK | 05:17 | 6 | 0 |
| Conservas y Aceites | OK | 02:36 | 5 | 2 |
| Ticket Día a Día (2 escalas) | OK | 00:42 | 3 | 1 |
| Categorías Insuma | OK | 01:47 | 4 | 0 |

---

## 3. Qué dejar cada mes y dónde

Todos los archivos se dejan **antes del día 6** en `inputs\<canal>\<AAAA-MM>\` (se crea la carpeta del mes). El notebook encuentra cada archivo por una parte de su nombre. Si falta uno, o hay dos iguales, se detiene con un aviso que dice cuál.

| Reto | Carpeta | El nombre contiene | Qué trae |
|---|---|---|---|
| Alacena | `diadia` | `base_simplificada_retos` | Una fila por cliente y producto (`Código cliente`, `SKU`, `Objetivo`) |
| Surtido | `diadia` | `Cliente-Perfecto` | Plantilla de carga: inscritos y meta de cada tipo (`Meta 1`). Solo tienen reto los de meta mayor a 0 |
| Surtido | `diadia` | `recomendaciones_sku_surtido_ideal` | La lista de productos de cada cliente (hoja `Detalle SKU x Cliente`) |
| Surtido | `diadia` | `clientes_reto_adicional` (opcional) | Clientes adicionales con su meta |
| Surtido | `diadia` | `adicionales_reto_surtido` (opcional) | Clientes que se suman al reto aunque no estén en la plantilla |
| Conservas y Aceites | `diadia` | `Reto_Aceites` | Inscritos de Huancayo y Cajamarca con su objetivo en S/ |
| Ticket Día a Día | `diadia` | cualquier nombre; su primera hoja trae `cod_cliente_dex`, `dex`, `escala 1`, `escala 2` | La base del reto por DEX |
| Ticket Día a Día | `diadia` | `Cliente-Perfecto` (opcional) | Clientes con escalas que no están en la base; se suman |
| Categorías Insuma | `insuma` | `PlatntillaRetos` | Un reto por cliente (hoja `CategoriaMES_ACTUAL`) |

---

## 4. Qué sale y dónde

### Alacena, Surtido y Conservas y Aceites

Salen en `Salidas\<AAAA-MM>\` con la fecha de corrida (`dd-mm-aa`). Si se corre dos veces el mismo día, el archivo se sobrescribe.

| Archivo | Qué es |
|---|---|
| `Salidas\<mes>\<CIUDAD>\RETOS_DIADIA_<CIUDAD>-<fecha>.xlsx` | **El combinado de la ciudad**: hoja `tablas` (% que cumplen y no cumplen, por reto) y una hoja por reto. Las hojas de detalle van ocultas |
| `Salidas\<mes>\<CIUDAD>\RETO_MIX_ALACENA_FINAL_<CIUDAD>-<fecha>.xlsx` | Solo los retos por producto |
| `Salidas\<mes>\<CIUDAD>\RETO_SURTIDO_FINAL_<CIUDAD>-<fecha>.xlsx` | Solo Imperdonables y Estratégicos |
| `Salidas\<mes>\<CIUDAD>\RETO_CONSERVAS_ACEITES_FINAL_<CIUDAD>-<fecha>.xlsx` | Solo Aceites |
| `Salidas\<mes>\` (los consolidados de todas las ciudades) | `RETO_MIX_ALACENA_FINAL-`, `RETO_SURTIDO_FINAL-`, `SEGUIMIENTO_RETO_CONSERVAS_ACEITES-` y `RETO_ALACENA_POR_CIUDAD_RETO-` (una hoja por ciudad y reto) |

En cada hoja de reto hay **una fila por cliente inscrito**. Columnas principales:

| Reto | Columnas propias | Todas traen además |
|---|---|---|
| Alacena | `productos_requeridos`, `productos_comprados`, `fecha_misma_compra_antes_reto`, `pedidos_que_cumplen` | `cod_cliente_dex`, `nom_cliente_dex`, `ciudad`, `vendedor` (solo Huánuco), `reto`, **`cumplio_reto` (SI/NO)**, `fecha_compra_cumplimiento` |
| Surtido | `meta_skus`, `skus_en_lista`, `skus_comprados`, `faltan`, `avance_pct`, **`cumplimiento_objetivo_pct` y `cumplimiento_real_pct` (en las hojas Imperdonables y Estrategicos)**, `productos_comprados`, `productos_pendientes`, `ultima_compra_lista` | (las mismas) |
| Conservas y Aceites | `productos_comprados`, `meta_soles`, `venta_reto` | (las mismas) |

> En `Salidas` también aparecen archivos `RETOS_MIX_<CIUDAD>` con la misma estructura de hojas. Los notebooks los guardan como `RETOS_DIADIA_<CIUDAD>`; ninguno genera el nombre `RETOS_MIX_`.

### Ticket Día a Día (2 escalas)

Un Excel por DEX en la carpeta de Iris: `...\Reto Ticket\Reto Ticket\Outputs Seguimiento\<DEX>\<mes>\<CIUDAD>_SEGUIMIENTO_RETO_TICKET_ESCALAS-<fecha>.xlsx` (`HUANCAYO_` = MBA, `HUANUCO_` = Minali, `CAJAMARCA_` = Rodríguez). Hoja `RETO_TICKET` con una fila por cliente y hoja `RESUMEN` por segmento, tipo de cliente y boca de salida. Columnas clave: `Escala 1 S/`, `Escala 2 S/`, `Facturacion_MES_PASADO`, `Facturacion_MES_ACTUAL`, `Avance escala 1 %`, `Avance escala 2 %`, `Falta escala 1 S/`, `Falta escala 2 S/`, **`Escala lograda`** y `EL AVANCE ES MAYOR A M-1?`.

### Categorías Insuma

En la carpeta de Iris: `...\Reto 2026 Insuma Puntos\1- Automatizacion Insuma\Reto _categoria\Outputs Seguimiento\<AAAA-MM>\`, y una copia del detalle en `Salidas\categorias\` (desde el 16/12/2026; antes era `loyalty\retos_categorias\`).

| Archivo | Qué es |
|---|---|
| `Actualizacion_retos_insumaa<dd_mm_aa>.xlsx` | Una fila por cliente y reto: **`CUMPLIO_RETO` (SÍ/NO)**, `FECHA_CUMPLIMIENTO`, `MATERIALES_COMPRADOS`, `COMPRO_CATEGORIA_G1`, `CUMPLIO_SKU_PREMIUM`, `CAMBIO_COMPORTAMIENTO`, `FECHA_ULTIMA_COMPRA_ANTERIOR` |
| `Efectividad_retos_insuma<dd_mm_aa>.xlsx` | Hoja `efectividad` (cuántos cumplieron por reto) y hoja `comparativo` frente a la corrida anterior |

(`insumaa`, con doble "a", es el nombre real del archivo.) Hay un tablero de Looker en preparación con estos resultados: ver la carpeta `looker_categorias`.

---

## 5. Cómo se decide si cumplió

**Mix Alacena.** Un *pedido* es lo que compró un cliente en un día por Día a Día (el sell out no trae número de pedido). Cumple si en un solo pedido compró la cantidad pedida de cada producto de su reto. La fecha de cumplimiento es la del primer pedido que cumplió.

<details>
<summary>Detalle y fórmulas</summary>

- Las unidades salen de `cajas de sell out × unidades por caja` del maestro de materiales, en la unidad base de cada producto (bolsa o sachet, six pack, tira).
- Una devolución (nota de crédito, que llega "Sin Asignar") se descuenta del pedido más cercano en fecha del mismo cliente y producto.
- Un producto cuenta en el pedido si le quedan, netas, las unidades que pide su nivel. En noviembre todos los retos tienen un solo nivel, con 1 unidad (la mayonesa, 8 sachets = 1 tira).
- `fecha_misma_compra_antes_reto` es el último pedido de los 6 meses previos que ya tenía esa combinación. Vacía = no la hacía antes, así que el reto cambió su comportamiento.
</details>

**Surtido.** Cada cliente tiene su lista de productos, separada en imperdonables y estratégicos, y una meta de productos distintos por tipo. Cumple si compró, por Día a Día en el mes, tantos productos distintos de su lista como indica su meta. Los que ya compraba también cuentan.

<details>
<summary>Detalle y fórmulas</summary>

- Un producto cuenta si su compra neta del mes (compras del canal menos devoluciones asociadas) es mayor a 0.
- `cumplio_reto = SI` si `skus_comprados >= meta_skus`; `avance_pct = skus_comprados / meta_skus × 100` (tope 100); `faltan = meta_skus − skus_comprados` (mínimo 0).
- En las hojas **Imperdonables** y **Estrategicos** (Huancayo y Huánuco), dos columnas más, las dos en % y sobre el tamaño de **su lista**: `cumplimiento_objetivo_pct = meta_skus / skus_en_lista × 100` (qué parte de su lista tiene que comprar) y `cumplimiento_real_pct = skus_comprados / skus_en_lista × 100` (qué parte ya compró). El cliente cumple cuando el real alcanza al objetivo. Se agregaron el 26/11/2026; los Excel de días anteriores no las traen.
- La fecha de cumplimiento es el día en que compró por primera vez el producto número `meta`.
- Tienen el reto solo los clientes con meta mayor a 0 en la plantilla de carga (2,730 en MBA Huancayo y Minali) y los 24 de MBA Huancayo del archivo `adicionales_reto_surtido`: 2,754 en total. Si un cliente está en los dos, vale la meta de la plantilla.
- A quien tiene meta y no tiene lista en el Excel (los 269 de `clientes_reto_adicional` y los 24 adicionales) se le toma la lista de la tabla `acpe-prod-uc-ml.dev.surtido_ideal_cia` (X = imperdonable, Z = estratégico). Si tampoco está ahí, no se sigue.
</details>

**Conservas y Aceites.** Cada cliente tiene su meta en soles. Cumple si lo que compró de las marcas del reto en el mes (Capri, Cil, Cocinero y Primor), restadas las devoluciones, llega a su meta. En noviembre solo hay Aceites; Conservas salió del notebook.

<details>
<summary>Detalle y fórmulas</summary>

- `venta_reto = venta del canal (con IGV, neta de descuentos) + devoluciones asociadas`. Una devolución se resta si el cliente compró ese mismo producto por Día a Día en la vigencia.
- `cumplio_reto = SI` si `venta_reto >= meta_soles`.
- La fecha de cumplimiento es el día en que el acumulado neto llegó a la meta; si cruzó, bajó por una devolución y volvió a cruzar, se toma el último cruce.
- La ciudad sale de la DEX de la última compra del cliente en los últimos 6 meses (Rodríguez = Cajamarca, Minali = Huánuco, Fuerzadex = Lima, MBA = Huancayo).
</details>

**Ticket Día a Día (2 escalas).** Cada cliente tiene dos metas en soles: la escala 1 (moderada) y la escala 2 (más exigente). Se compara lo que vendió en el mes con cada una.

<details>
<summary>Detalle y fórmulas</summary>

- Venta con IGV, productos Core + Value (CP1 y CP2), **solo pedidos Día a Día** (decisión del 09/11/2026). La meta, en cambio, se calculó con toda la compra del cliente.
- `Avance escala N % = venta del mes / escala N × 100`; `Falta escala N S/ = escala N − venta del mes` (mínimo 0).
- `Escala lograda` = `Escala 2` si venta ≥ escala 2; `Escala 1` si venta ≥ escala 1; `Ninguna` si no; `Sin reto` si no tiene escala 1.
- `EL AVANCE ES MAYOR A M-1?` = `SI` si la venta del mes supera la del mes anterior.
- Las escalas se redondean al sol, como en el Excel de carga.
- Si la plantilla `Cliente-Perfecto` trae clientes con escalas que no están en la base, se suman (en noviembre, 486 de MBA Huancayo).
</details>

**Categorías Insuma.** Cada cliente tiene un reto con una tipología:

| Tipología | Cumple cuando… |
|---|---|
| **E1** | Compra una caja completa (UCO) de la categoría. Si el reto lista SKU, solo cuenta la caja de esos SKU; si trae SKU premium, se marca aparte |
| **E2** | Compra cualquier SKU del reto |
| **E3** | Compra cualquier SKU de la categoría. Si compra un SKU premium, se marca aparte |
| **E4** | Compra un SKU del reto; el premium se contabiliza por separado |

<details>
<summary>Detalle y fórmulas</summary>

- Venta de negocios ASG, ASP y ASL, canales Nitro e Insuma, clase de posición `regular`, desde agosto de 2025.
- En E1 se compara lo comprado de un SKU contra su peso neto de caja (`UCO_G1`).
- `CAMBIO_COMPORTAMIENTO` = `SÍ` si el cliente que cumplió **no** compró esos productos en los 3 meses anteriores al inicio del reto; `NO` si ya los compraba; `NO APLICA` si no cumplió.
- El cruce con `Status Retos` está **desactivado desde el 06/11/2026** (la celda está comentada): el Excel no trae `DIGITALIZADOR` ni `FECHA_CUMPLIMIENTO_CLIENTES`.
</details>

---

## 6. Qué cambió en noviembre

- Mix Ticket Primor y Ticket Día a Día por ciudades **no corren** desde noviembre (salen como `NO APLICA`). El Ticket de Día a Día pasó a dos escalas por DEX.
- Conservas salió del notebook de Conservas y Aceites; en noviembre solo mide Aceites, en Huancayo y Cajamarca (en octubre eran Aceites y Conservas, solo en Huancayo).
- Surtido ahora incluye Huancayo (MBA) y los inscritos salen de la plantilla `Cliente-Perfecto`.
- Los retos por producto pasaron de siete a cinco y son solo del 1 al 30; en octubre empezaban el 5.

## 7. Si algo sale mal

| Pasa esto | Qué hacer |
|---|---|
| "Falta el archivo…" | Dejarlo en la carpeta que dice el aviso, con la parte del nombre de la sección 3 |
| "Hay dos archivos…" | Dejar solo uno en esa carpeta |
| Cliente sin ciudad (`SIN CIUDAD`) | Su DEX no está en `CIUDAD_POR_DEX` de ese notebook: agregarla. Esos clientes no generan Excel de ciudad |
| Un control del QA sale en `False` | No usar esa salida hasta revisarlo. En Alacena y Surtido el notebook se detiene y no genera el Excel |
| `SIN ARCHIVOS` | Abrir su copia en `Ejecuciones\` y ver qué pasó |
| Hay que repetir un mes | `MES_FORZADO = "AAAA-MM"` en `mes_reto.py` (y volver a `None`) |
