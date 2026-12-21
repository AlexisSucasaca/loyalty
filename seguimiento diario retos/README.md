# Seguimiento diario de retos Loyalty

Cada mañana se mide, con el sell out, **qué clientes ya cumplieron su reto** y se dejan Excel listos para Comercial. Esta carpeta tiene los notebooks que hacen esa medición, los archivos de entrada de cada mes y las salidas de cada día.

Actualizado el 10/12/2026 (mes en curso: **diciembre 2026**).

**Dónde leer más**

| Si buscas… | Mira |
|---|---|
| Cómo se corre y qué hace cada reto (resumen) | este archivo |
| Reglas, columnas y fórmulas de los retos Mix (Surtido, Aceites, Ticket escalas, Categorías) | `documentacion\README_RETOS_MIX.md` (escrito con lo de noviembre; los cambios de diciembre están en la sección 6 de este archivo) |
| Ticket por ciudades y por DEX Insuma | `documentacion\README_SEGUIMIENTO_RETO_TICKET.md` |
| Qué Excel dejar cada mes y cómo se llaman | `inputs\LEEME.md` |
| Tablero de Looker de categorías Insuma | `looker_categorias\` |

---

## 1. Qué se hace, en una línea

1. Comercial manda cada mes los **clientes inscritos y su meta** (Excel).
2. Nosotros los dejamos en `inputs\<canal>\<mes>\`.
3. Cada día se corre **un solo notebook** (`EJECUTAR_SEGUIMIENTOS_DIARIOS.ipynb`) que consulta el sell out en BigQuery, calcula el avance de cada cliente y deja los Excel en `Salidas\` y en la carpeta compartida de Iris.
4. Los Excel se envían a Comercial. Solo dicen **SÍ/NO cumplió** y el avance; los puntos los define Comercial y no salen en ningún archivo.

---

## 2. Los retos que se miden hoy (diciembre 2026)

| Reto | Notebook | A quién mide | Qué tiene que lograr el cliente |
|---|---|---|---|
| **Surtido** (Imperdonables y Estratégicos) | `MedicionRetoSurtido` | Huancayo, Cajamarca y Huánuco, Día a Día | Comprar productos **distintos de su propia lista** hasta llegar a su meta |
| **Conservas y Aceites** (Aceites core) | `MedicionRetoConservasAceites` | Huancayo y Cajamarca, Día a Día | Comprar en soles de aceites Capri, Cil, Cocinero y Primor hasta su meta |
| **Ticket Día a Día** (2 escalas) | `SEGUIMIENTO_RETO_TICKET_ESCALAS` | MBA Huancayo, Rodríguez (Cajamarca) y Minali (Huánuco) | Vender en el mes más que su escala 1 o su escala 2 |
| **Ticket Insuma** (por DEX) | `SEGUIMIENTO_RETO_TICKET_DEX` | Fuerzadex y MBA, Insuma | Llegar a su objetivo en soles del mes (con IGV) |
| **Categorías Insuma** | `Seguimiento_Categorias_actualizado (2)` | Clientes Insuma con un reto de categoría o producto | Comprar la categoría o los SKU de su reto (tipologías E1 a E4) |
| **Retos por vendedor, Huancayo** | `SEGUIMIENTO_RETOS_VENDEDOR_HUANCAYO` | Los 30 vendedores de Huancayo y sus clientes | Avance de Cuota, Impulso, Imperdonables, Estratégicos y Aceites core, agrupado por vendedor. **Se envía aparte a Ventas** |

**Qué venta cuenta.** Los de Día a Día miden solo pedidos **Día a Día** de productos Core + Value (negocios CP1 y CP2), con IGV. Insuma y Categorías miden Insuma y Nitro (negocios ASG, ASP y ASL).

**Ya no corren** (se quitaron del orquestador el 14/12/2026):

| Notebook | Último mes | Motivo |
|---|---|---|
| `MedicionRetoMixTicket` (Aceites Primor) | octubre | En noviembre el reto de Aceites pasó a Conservas y Aceites |
| `SEGUIMIENTO_RETO_TICKET_TODAS_CIUDADES` | octubre | El Ticket Día a Día pasó a dos escalas por DEX |
| `MedicionRetoMixAlacena` (retos por producto) | noviembre | En diciembre no hay retos por producto |

Los tres notebooks están en `archivo\notebooks_fuera_de_uso\`. **Para repetir octubre o noviembre** (`MES_FORZADO` en `mes_reto.py`) hay que copiar de vuelta a la raíz el notebook que corresponda y volver a agregar su línea en `NOTEBOOKS` y `MESES_VALIDOS` del orquestador; la versión anterior del orquestador, con las tres líneas, está en `backups\2026-12-14_antes_quitar_notebooks_orquestador\`.

Lima no tiene retos de Día a Día en diciembre. Sus clientes Insuma sí entran por Ticket Insuma (Fuerzadex) y Categorías.

---

## 3. Rutina diaria

1. **Abrir** `EJECUTAR_SEGUIMIENTOS_DIARIOS.ipynb` y correr todas las celdas.
2. **Esperar** (entre 15 y 30 minutos en total, según el día). Va corriendo cada notebook en su propio kernel y al final muestra una tabla resumen.
3. **Revisar el resumen:**

| Estado | Qué significa | Qué hacer |
|---|---|---|
| `OK` | Terminó y dejó Excel | Nada |
| `ERROR` | Falló | Abrir su copia en `Ejecuciones\<fecha_hora>\` y ver la celda con error |
| `SIN ARCHIVOS` | Terminó pero no dejó ningún Excel | Revisar igual: algo no se generó |
| `NO APLICA` | No corre este mes | Nada |

4. **Revisar los avisos `[!]`**. No son errores, son cosas que mirar: por ejemplo, clientes sin lista o una meta mayor que la lista. Cuando salga uno nuevo, entenderlo antes de enviar.
5. **Enviar** los Excel del día a Comercial. El de vendedores de Huancayo va en su propia cadena de correo.

Si un notebook falla, el orquestador sigue con el siguiente y lo lista al final. Para correr solo uno, abrirlo y correrlo completo, o poner en la celda 1 del orquestador `OMITIR = ["surtido", ...]` con las claves que no se quieren.

> **Si el kernel tarda en arrancar.** El orquestador espera hasta 300 s y reintenta una vez (`ESPERA_KERNEL`, `INTENTOS_KERNEL`). Puede pasar cuando quedaron procesos de Python abiertos de una corrida anterior o OneDrive está sincronizando. Se resuelve solo; si termina en `ERROR`, volver a correr solo ese notebook.

<details>
<summary>Claves del orquestador y orden de ejecución</summary>

Orden: `surtido`, `conservas_aceites`, `ticket_escalas`, `ticket_dex`, `categorias`, `vendedor_huancayo`. El orden de los dos primeros no se cambia: Surtido deja el Excel combinado de cada ciudad (`RETOS_DIADIA_<ciudad>`) y Aceites le agrega su hoja.

`MESES_VALIDOS` dice desde qué mes corren `ticket_escalas` (noviembre) y `vendedor_huancayo` (diciembre); fuera de rango sale `NO APLICA`. `CARPETAS_SALIDA` son las carpetas donde se cuenta cuántos Excel nuevos dejó cada notebook. Cada notebook ejecutado, con todos sus resultados, se guarda en `Ejecuciones\<fecha_hora>\`.
</details>

---

## 4. Cada mes: qué hacer (checklist)

La regla clave: **del día 1 al 5 se sigue el mes anterior; desde el día 6, el mes nuevo** (`mes_reto.py`, `DIA_CAMBIO_MES = 6`). Todo lo del mes nuevo debe estar listo **antes del día 6**.

1. Crear `inputs\diadia\AAAA-MM\` y `inputs\insuma\AAAA-MM\`.
2. Dejar ahí los Excel que manda Comercial (la lista de nombres está en `inputs\LEEME.md`). Los notebooks los encuentran por una parte del nombre; si falta uno o hay dos iguales, se detienen y dicen cuál.
3. **Insuma Categorías:** armar la plantilla con `armar_plantilla_insuma.py` (cambiar `MES` y `BASE_MES` al inicio). Deja `PlatntillaRetos_<mes>.xlsx` y `_mapeo_skus_retos.csv` en `inputs\insuma\<mes>\`. Revisar los SKU de los retos nuevos contra el maestro de materiales.
4. **Surtido:** guardar una copia de la tabla `surtido_ideal_cia` del mes que termina (ver sección 7).
5. Ajustar `MESES_VALIDOS` y `OMITIR` en el orquestador si algún reto empieza o termina.
6. Correr el orquestador el día 6 y revisar que los inscritos de cada reto coincidan con lo que mandó Comercial.
7. Para repetir un mes: `MES_FORZADO = "AAAA-MM"` en `mes_reto.py` (y volver a `None` después).

---

## 5. Dónde queda cada cosa

```
seguimiento diario retos\
  README.md                        <- este archivo
  EJECUTAR_SEGUIMIENTOS_DIARIOS.ipynb   <- lo único que se corre cada día
  mes_reto.py                      <- regla del mes (día 6) y búsqueda de inputs; lo usan todos
  armar_plantilla_insuma.py        <- arma la plantilla de Categorías cada mes
  <6 notebooks de seguimiento activos>.ipynb
  inputs\    diadia\<mes>\   insuma\<mes>\   LEEME.md
  Salidas\   <mes>\<CIUDAD>\  y consolidados de <mes>\   |   categorias\ (copia diaria de Categorías)
  Ejecuciones\<fecha_hora>\        <- copia de cada notebook tal como corrió (con resultados)
  backups\<fecha>_<motivo>\        <- copia de un notebook antes de cambiarlo
  documentacion\                   <- guías por reto y presentaciones de reglas
  looker_categorias\               <- tablero de Looker de Categorías Insuma
  archivo\                         <- material que ya no se usa (no lo lee ningún notebook activo)
      notebooks_fuera_de_uso\      Mix Ticket, Ticket por ciudades y Alacena
      salidas_antiguas\<mes>\      los RETOS_MIX_<CIUDAD>-*.xlsx de oct-nov (nombre viejo; hoy se llaman RETOS_DIADIA_)
      reportes_octubre_noviembre\  inputs_sueltos_noviembre\  scripts_viejos\
```

**Dónde sale cada Excel**

| Reto | Salida |
|---|---|
| Surtido, Aceites | `Salidas\<mes>\<CIUDAD>\RETO_SURTIDO_FINAL_<CIUDAD>-<dd-mm-aa>.xlsx` y `RETO_CONSERVAS_ACEITES_FINAL_<CIUDAD>-<dd-mm-aa>.xlsx`; además el combinado `RETOS_DIADIA_<CIUDAD>-<fecha>.xlsx` (hoja `tablas` + una hoja por reto) y los consolidados de todas las ciudades en `Salidas\<mes>\` |
| Retos por vendedor | `Salidas\<mes>\HUANCAYO\SEGUIMIENTO_VENDEDORES_HUANCAYO-<fecha>.xlsx` (hojas `RESUMEN`, `DETALLE`, `PARAMETROS`) |
| Ticket Día a Día (escalas) | Carpeta de Iris: `Retos 2026 DiaDia puntos\Reto ticket\Reto Ticket\Outputs Seguimiento\<DEX>\<mes>\<CIUDAD>_SEGUIMIENTO_RETO_TICKET_ESCALAS-<fecha>.xlsx` |
| Ticket Insuma (DEX) | Carpeta de Iris: `Reto 2026 Insuma Puntos\1- Automatizacion Insuma\Reto_ticket\Outputs Seguimiento\<DEX>\<mes>\` |
| Categorías Insuma | Carpeta de Iris: `...\Reto _categoria\Outputs Seguimiento\<mes>\` (`Actualizacion_retos_insumaa<fecha>.xlsx` y `Efectividad_retos_insuma<fecha>.xlsx`), con copia del detalle en `Salidas\categorias\` (de ahí lee el comparativo "vs. la corrida anterior") |

Si se corre dos veces el mismo día, el archivo de ese día se sobrescribe.

### Copiar esta carpeta a otro lugar (OneDrive del equipo, otro usuario)

Todo es relativo a esta carpeta, salvo la carpeta compartida de Iris, que se arma **sola desde el OneDrive de quien corre el notebook**: `CARPETA_IRIS` en `mes_reto.py` (por defecto `C:\Users\<tu usuario>\OneDrive - Grupo Alicorp\Archivos de Iris Luzbelia Sutizal Pablo - Loyalty 2026\Retos`). Cada persona que corra el orquestador necesita:

1. **Esa carpeta de Iris sincronizada en su OneDrive.** Si la tiene en otro lugar: crear la variable de entorno `LOYALTY_IRIS` con la ruta completa, o cambiar `CARPETA_IRIS` en `mes_reto.py` (es el único lugar). Si la ruta no existe, el Ticket y Categorías fallan al guardar.
2. **Acceso a BigQuery con su cuenta** (`gcloud auth application-default login`) y el proyecto `acpe-dev-uc-sandbox-aa`.
3. **Python con** pandas, numpy, openpyxl, google-cloud-bigquery, pandas-gbq y jupyter_client (para el orquestador).

Los resultados diarios del Ticket y de Categorías van a la carpeta de Iris, así que quedan en un solo lugar aunque lo corra otra persona. Lo demás (`Salidas`, `Ejecuciones`) queda dentro de la carpeta copiada. Si dos personas corren el mismo día, el Excel de ese día se sobrescribe: conviene acordar quién lo corre.

---

## 6. Qué cambió en diciembre

| Reto | Cambio |
|---|---|
| **Ticket escalas** | Las escalas ya no vienen en `BASE_3DEX`: salen de `Objetivos_3DEX_Dic2026.xlsx`, una hoja por ciudad (Huancayo = MBA Huancayo, Cajamarca = Rodríguez, Huánuco = Minali). El notebook reconoce el formato solo; noviembre sigue funcionando igual. Diciembre: 7,335 clientes |
| **Surtido** | Las metas salen de `Objetivos_3DEX` (columnas `Imperdonables: SKUs a pedir` y `Estratégicos: SKUs a pedir`) y las listas de `skus_a_pedir_*.xlsx`. Reemplazan a la plantilla `Cliente-Perfecto` y a `recomendaciones_sku_surtido_ideal`. Ahora también incluye Cajamarca. En Imperdonables y Estratégicos hay dos columnas nuevas desde el 26/11: `cumplimiento_objetivo_pct` (meta ÷ lista) y `cumplimiento_real_pct` (comprados ÷ lista) |
| **Aceites core** | Ya no hay archivo `Reto_Aceites`: la meta sale de `Objetivos_3DEX` (columna `Aceites core: meta de compra (S/)`, hojas Huancayo y Cajamarca). La definición del producto sigue igual que en noviembre (sin confirmar con Comercial; ver sección 8) |
| **Ticket Insuma** | Comercial manda un solo libro (`Retos Insuma Puntos`) con las dos DEX en la hoja `Retos Ticket`; `mes_reto.py` las separa en FUERZADEX y MBADEX. Los puntos no se leen |
| **Categorías Insuma** | La plantilla ya no la manda Comercial armada: la arma `armar_plantilla_insuma.py` desde la hoja `Retos Mix` de su libro. 12 retos, 900 clientes. Se agregó la equivalencia `Limpiadores Light Duty y Especializados` |
| **Alacena** | Apagado; el 14/12 se quitó del orquestador junto con Mix Ticket y Ticket por ciudades |
| **Retos por vendedor** | Notebook nuevo, para Huancayo, con envío aparte a Ventas (con copia a sus jefes). Mide Cuota, Impulso, Imperdonables, Estratégicos y Aceites core por vendedor. Impulso = categorías Cereales y Galletas, o marca Inka Chips, solo CP1 y CP2 |

<details>
<summary>Cómo se mide cada cosa del reporte por vendedor</summary>

- **Cuota:** venta con IGV del mes, Día a Día, CP1/CP2. Es la misma cifra que Ticket escalas de MBA Huancayo (en el primer corte: S/ 613,106).
- **Impulso:** `des_categoria IN ('Cereales','Galletas') OR des_marca = 'Inka Chips'`, Día a Día, CP1/CP2, con IGV.
- **Imperdonables y Estratégicos:** productos distintos de su lista con compra neta > 0; meta = `SKUs a pedir` del Excel por vendedor. Coincide con el notebook de Surtido.
- **Aceites core:** venta de Aceites de Capri, Cil, Cocinero y Primor, restando devoluciones por cliente y producto; coincide con el notebook de Aceites.
- Un cliente atendido por varios vendedores aparece en cada uno; el total de Huancayo cuenta clientes únicos.
- Sin puntos en ninguna salida.
</details>

---

## 7. Cosas que conviene saber

- **`surtido_ideal_cia` se sobrescribe.** Es la tabla de listas de Surtido. A comienzos de diciembre la reescribieron con la foto de diciembre mientras todavía se medía noviembre y salieron alertas falsas. Para noviembre se usa la copia `acpe-dev-uc-sandbox-aa.dev.surtido_ideal_cia_RECUPERADA` (`TABLAS_SURTIDO_CIA_CONGELADAS` en `MedicionRetoSurtido`). Antes de que la reescriban otra vez, conviene guardar una copia del mes y agregarla ahí.
- **Código de material.** Surtido y el reporte por vendedor cruzan los productos de la lista **solo por `cod_material_historico`** (desde el 16/12/2026; antes caían al código actual si no coincidía el histórico). Si el Excel de SKUs a pedir trae un código actual y el sell out registra la venta con otro histórico, esa compra no cuenta. En diciembre pasa con Cil 500 ml (`3101040`, se vende como `3107045`), Bolívar bebés 1.5 kg (`8400632`, como `8400691`) y Limpia Todo lavanda (`8317239`, como `8317170`). La lista de SKU que miden los retos de Huancayo, con los que no tienen venta, está en `SKUS_MEDIDOS_RETOS_VENDEDOR_HUANCAYO-<fecha>.xlsx`.
- **Devoluciones.** Las notas de crédito llegan al sell out como `des_pedido_web = 'Sin Asignar'`. Los notebooks las descuentan del cliente y producto cuando el cliente lo compró por el canal del reto.
- **DEX no es ciudad.** Rodríguez = Cajamarca, Minali = Huánuco, MBA = Huancayo, Fuerzadex = Lima. Un cliente sin DEX conocida sale como `SIN CIUDAD` y no genera Excel de ciudad: agregar la DEX a `CIUDAD_POR_DEX` del notebook.
- **Meta mayor que la lista.** Si el aviso dice que hay clientes con meta mayor que su lista, no se pueden cumplir: avisar a Comercial.
- **Excel abierto.** Si un Excel de entrada está abierto en el computador, Windows lo bloquea. Cerrarlo o dejar una copia.

---

## 8. Pendientes y dudas abiertas

| Tema | Qué falta |
|---|---|
| **Aceites core** | El archivo solo dice "core". Se asumió la misma definición del reto de noviembre (categoría Aceites; Capri, Cil, Cocinero, Primor; CP1/CP2). Confirmar con Comercial |
| **Limpia Todo (Insuma)** | Se usaron los SKU de octubre (8317212 a 8317217). Confirmar si corresponden los 8317231 a 8317235 |
| **Detergente premium (8410190)** | En el maestro no dice "Máximo Poder"; confirmar que es el SKU correcto |
| **Lavavajillas** | Se tomó toda la categoría Sapolio de lavavajillas; confirmar con Comercial |
| **Surtido: metas por vendedor** | En 65 clientes de Imperdonables y 2 de Estratégicos, la meta del Excel por vendedor difiere de `A pedir` del Excel de SKUs. Se usó la del vendedor (coincide al 100 % con `Objetivos_3DEX`) |
| **Correo de vendedores** | El texto está redactado, falta enviarlo (ponerle la fecha de "Datos sell out hasta" que sale en `PARAMETROS`) |
| **Looker** | Falta subir la plantilla de octubre y programar `consulta_diaria.sql` (ver `looker_categorias\`) |

---

## 9. Glosario

| Término | Qué es |
|---|---|
| **Día a Día** | Canal de pedidos de bodegas atendidos por los DEX (`des_pedido_web = 'Dia a Dia'`) |
| **DEX** | Distribuidor exclusivo: MBA (Huancayo), Rodríguez (Cajamarca), Minali (Huánuco), Fuerzadex (Lima) |
| **CP1 y CP2** | Negocios Core + Value (consumo masivo) |
| **ASG, ASP y ASL** | Negocios de Alicorp Soluciones; son los que se miden por Insuma y Nitro |
| **Escala 1 / 2** | Meta moderada y meta más exigente del Ticket Día a Día |
| **Imperdonable / Estratégico** | Productos de la lista de surtido ideal de cada cliente: los que no pueden faltar y los que conviene sumar |
| **Impulso** | Reto de Cereales, Galletas e Inka Chips (Huancayo, por vendedor) |
| **Sell out** | Venta del DEX a sus clientes; es la tabla `cr_venta_sell_out_actual` |
| **E1 a E4** | Tipologías de los retos de Categorías Insuma (ver `documentacion\README_RETOS_MIX.md`) |
