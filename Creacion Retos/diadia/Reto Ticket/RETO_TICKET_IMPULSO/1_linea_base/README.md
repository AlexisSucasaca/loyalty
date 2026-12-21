# Línea base global (LightGBM) · entrega para automatizar

Notebook mensual que calcula la **línea base** (venta CP1 + CP2 esperada, S/ con IGV) de **todos los clientes de todas las DEX del Perú** para el mes que está **2 meses adelante**. Usa un modelo por grupo de precio:

| Grupo de modelo | Grupos de precio del maestro de clientes |
|---|---|
| `BO` | MM, AB y BO |
| `PM` | PM |

Cada corrida reentrena los modelos y deja la línea base, las métricas y el registro de la corrida en BigQuery, con historial. También calcula si hay **alerta** de degradación.

| Archivo | Qué es |
|---|---|
| `Modelo_global_LightGBM_produccion.ipynb` | El notebook. La primera celda de código tiene los parámetros (tag `parameters`) |
| `requirements.txt` | Paquetes y versiones para **Python 3.12**, probados en un entorno limpio con Python 3.12.16. También corre en 3.11 |
| `README.md` | Este documento |

---

## 1. Cómo se corre

Una vez al mes, sin cambiar nada:

```bash
pip install -r requirements.txt
papermill Modelo_global_LightGBM_produccion.ipynb ejecuciones/linea_base_$(date +%Y%m).ipynb --cwd .
```

- **El mes es automático.** Con `ULTIMO_CERRADO = None`, toma el mes anterior a la fecha de la corrida. Si corre en dic-26, usa datos hasta nov-26 y calcula la línea base de **ene-27**.
- **Para volver a correr un mes pasado:** `-p ULTIMO_CERRADO 2026-10`.
- **Para una corrida de prueba con pocas DEX:** `-y "DEX_INCLUIR: ['D911-0284', 'D100-0001']"`.
- **Para escribir en otro dataset:** `-p TABLA_DS proyecto.dataset -p PREFIJO lb_glb_`.

Todos los parámetros de la primera celda se pueden pasar con `-p` / `-y` (`papermill … --help-notebook` los lista).

### Cómo termina

| Resultado | Qué significa | Qué hacer |
|---|---|---|
| Termina sin error | La corrida está completa. Leer `resumen_corrida_<mes>.json` → `alerta` | Si `alerta = true`, enviar el correo de alerta; si no, el de OK (sección 4) |
| `RuntimeError: <mes> todavía no está completo…` | El mes cerrado aún no está cargado en las fuentes: tiene menos del 80% de la venta promedio de los 3 meses anteriores | **Reintentar más tarde** (por ejemplo, cada día hasta el día 10). No es una falla del modelo |
| Cualquier otra excepción | Falla de la corrida | Avisar al equipo. Las tablas de historial no se tocan hasta el paso 9, al final |

### Parámetros que conviene exponer

| Parámetro | Por defecto | Para qué |
|---|---|---|
| `ULTIMO_CERRADO` | `None` (automático) | Fijar el mes cerrado (`"2026-10"`) |
| `DEX_INCLUIR` | `None` (todas) | Limitar a una lista de DEX `"cia-suc"` |
| `PROYECTO`, `TABLA_DS`, `PREFIJO` | `acpe-dev-uc-sandbox-aa`, `acpe-dev-uc-sandbox-aa.dev`, `lb_glb_` | Dónde se escriben las tablas. **Cambiar al dataset de producción** |
| `ESCRIBIR_BQ` | `True` | `False` = corrida en seco (no escribe historial) |
| `SALIDAS` | `salidas_produccion` | Carpeta local de archivos y artefactos |
| `BORRAR_INTERMEDIOS` | `True` | Borra el dataset intermedio por lotes al terminar |
| `LOTE_CLIENTES` | `100000` | Clientes por lote al armar el dataset. Bajar si falta memoria |
| `MAX_FILAS_ENTRENAR` | `1000000` | Tope de filas de entrenamiento por grupo (muestra fija de clientes). Bajar si falta memoria o tiempo |
| `MIN_PCT_MES_CERRADO` | `80` | Umbral del chequeo de carga del mes |
| `ALERTA_MAPE_PTS`, `ALERTA_DEX_PTS` | `2.0`, `5.0` | Umbrales de la alerta (sección 4) |

Los demás parámetros (`GRUPOS_MODELO`, filtros, parámetros del LightGBM) son definiciones del modelo. Se cambian solo con el equipo de analítica.

---

## 2. Entradas

**No tiene archivos de entrada.** Solo lee BigQuery (`acpe-prod-dlk-shrd-gld`):

| Tabla | Para qué |
|---|---|
| `delivery_reporte_comercial.cr_venta_sell_out_actual` | Venta mensual por cliente, volumen y categorías |
| `delivery_modelo_dimensional.cr_venta_cliente_dex_diario` | Días con compra; chequeo de carga del mes |
| `delivery_modelo_dimensional.cr_cliente_dex` | Maestro: grupo de precio y fecha de creación |
| `gld_cliente.dex_cliente_detalle` | Inversión en promociones |
| `delivery_cliente_gtm.cr_segmentacion` | Segmento transaccional, estratégico y boca de salida |
| `gld_inventario.s4_material_fert_hawa`, `delivery_modelo_dimensional.cr_material` | Materiales CP1 / CP2 y su categoría |

La cuenta de servicio necesita **leer** esas tablas y **crear, borrar y escribir tablas y vistas** en el dataset de salida.

---

## 3. Salidas

### 3.1 Tablas en BigQuery (`{TABLA_DS}.{PREFIJO}*`)

| Tabla | Una fila por | Al correr de nuevo | Para quién |
|---|---|---|---|
| **`lb_glb_linea_base`** | mes objetivo × cliente | Agrega el mes; si se vuelve a correr el mismo mes, **reemplaza ese mes** | Historial de líneas base |
| **`lb_glb_linea_base_vigente`** (vista) | cliente | Siempre el último mes objetivo | **Lo que consumen las reglas del reto** |
| **`lb_glb_metricas`** | versión × ventana × grupo × DEX × segmento × tipo × opción | Agrega cada ejecución | Seguimiento del modelo |
| **`lb_glb_registro`** | versión × grupo | Agrega cada ejecución | Seguimiento y alerta |
| `lb_glb_universo`, `lb_glb_clientes_modelo`, `lb_glb_panel`, `lb_glb_frec`, `lb_glb_promo` | — | Se reemplazan | Intermedias, del proceso |

`lb_glb_linea_base` está particionada por `mes_objetivo` y agrupada por `grupo_modelo, dex`. `lb_glb_metricas` está particionada por `ultimo_cerrado`.

**`lb_glb_linea_base`**

| Columna | Qué es |
|---|---|
| `mes_objetivo` (DATE) | Mes de la línea base (primer día del mes) |
| `ultimo_cerrado` (DATE) | Último mes con datos |
| `version`, `fecha_corrida` | Ejecución que la generó |
| `id` | Cliente = `código|compañía|sucursal` (el mismo código puede existir en otra DEX) |
| `cliente_dex`, `cia`, `suc`, `dex` | Código, compañía, sucursal y DEX (`cia-suc`) |
| `grupo_modelo` | `BO` o `PM` |
| `segmento` | Segmento transaccional de hoy |
| `tipo` | `Estable` / `No estable` (solo los clientes con modelo) |
| **`linea_base`** | **La línea base, S/ con IGV** |
| `fuente_linea_base` | `modelo` / `base adaptada` / `sin venta` |
| `motivo` | Por qué no usa el modelo: menos de 12 meses de historia, sin compra en el año, segmento sin asignar / por definir o sin compra en los 3 últimos meses |
| `meses_historia_12` | Meses con historia dentro de los 12 últimos |
| `prom_3m`, `base_25_75`, `venta_mismo_mes_anio_anterior`, `cv_12m_pct` | Referencias: promedio de 3 meses, 25% prom. 3 m + 75% prom. 6 m, venta del mismo mes del año anterior y variabilidad de 12 meses |

**`lb_glb_metricas`**
- **Llave:** `version`, `ultimo_cerrado`, `mes_objetivo`, `ventana` (etiqueta), `ventana_tipo` (`prueba limpia` / `elección` / `6 meses` / `mes`), `grupo_modelo`, `dex`, `segmento`, `tipo` (`Total` = sin corte) y `opcion` (`LightGBM` / `Prom. 3 m` / `Base 25/75`).
- **Métricas:** `mape_mediano` (la principal), `rmse`, `wape`, `mae`, `error_abs_mediano`, `sesgo_total`, `sesgo_mediano`, `mape_p25`, `mape_p75`, `pct_corto`, `pct_pasa`, `ticket_real`, `ticket_pronosticado`, `clientes` y `cliente_mes`.
- **Comparación con la referencia:** las diferencias contra el promedio de 3 meses (`d_*_vs_prom_3m`) y el bootstrap (`bootstrap_*`, solo en la prueba limpia del LightGBM).

**`lb_glb_registro`**, por grupo:
- **Identificación:** `version`, `fecha_corrida`, `ultimo_cerrado`, `mes_objetivo`.
- **Clientes:** `clientes_linea_base`, `clientes_modelo`, `clientes_base_adaptada`, `clientes_sin_venta`, `linea_base_total`.
- **Modelo:** `pesos_base`, `n_variables`, `variables`, `parametros`, `filas_entrenamiento`, `ruta_modelo`.
- **Prueba limpia:** `mape_mediano_modelo`, `mape_mediano_prom3m`, `rmse_modelo`, `rmse_prom3m`, `bootstrap_mape_lectura`.
- **Contra la corrida anterior:** `version_anterior`, `mape_mediano_anterior`, `d_mape_vs_anterior`, `dex_que_empeoran`.
- **Resultado:** **`alerta`** y `motivo_alerta`.

Consultas típicas:

```sql
-- línea base vigente
SELECT * FROM `acpe-dev-uc-sandbox-aa.dev.lb_glb_linea_base_vigente`;

-- cómo evoluciona el modelo en cada reentrenamiento
SELECT fecha_corrida, grupo_modelo, mape_mediano_modelo, mape_mediano_prom3m, d_mape_vs_anterior, alerta, motivo_alerta
FROM `acpe-dev-uc-sandbox-aa.dev.lb_glb_registro` ORDER BY fecha_corrida, grupo_modelo;

-- MAPE mediano por DEX en cada reentrenamiento (prueba limpia)
SELECT version, grupo_modelo, dex, mape_mediano, d_mape_mediano_vs_prom_3m
FROM `acpe-dev-uc-sandbox-aa.dev.lb_glb_metricas`
WHERE ventana_tipo = 'prueba limpia' AND opcion = 'LightGBM' AND segmento = 'Total' AND tipo = 'Total';
```

### 3.2 Archivos (carpeta `SALIDAS`; `<mes>` = mes objetivo, p. ej. `2027_01`)

| Archivo | Qué es |
|---|---|
| `resumen_corrida_<mes>.json` | **Para el orquestador:** `alerta`, motivos por grupo y rutas de los archivos |
| `alerta_<mes>.html` | **Cuerpo del correo** |
| `linea_base_global_<mes>.xlsx` | Reporte para analítica: registro, línea base agregada, métricas, bootstrap, DEX que empeoran, variables, embudos |
| `linea_base_por_cliente_<mes>.parquet`, `backtest_por_cliente_<mes>.parquet` | Detalle por cliente |
| `modelo_BO_<mes>.txt`, `modelo_PM_<mes>.txt`, `config_<mes>.json` | **Artefactos del modelo**: LightGBM (formato texto) y lo necesario para reusarlo (variables, pesos de la base, categorías, parámetros) |

---

## 4. Alerta

Se evalúa por grupo, en la prueba limpia (los 3 últimos meses del backtest):
- **Alerta** si el **MAPE mediano sube más de `ALERTA_MAPE_PTS` (2) pts** contra la corrida anterior.
- **Alerta** si el modelo **deja de ganarle al promedio de 3 meses** (bootstrap por cliente distinto de "mejor").
- **Informativo:** las DEX cuyo MAPE mediano sube más de `ALERTA_DEX_PTS` (5) pts.

En la primera corrida no hay con qué comparar, y solo aplica la segunda regla.

Ejemplo de `resumen_corrida_<mes>.json`:

```json
{"version": "20261205_080000", "ultimo_cerrado": "2026-11", "mes_objetivo": "2027-01", "alerta": true,
 "grupos": {"BO": {"alerta": true, "motivo": "MAPE mediano sube 3.0 pts vs. la corrida anterior (22.3% → 25.3%)",
                   "mape_mediano_modelo": 25.27, "mape_mediano_prom3m": 31.45, "clientes_linea_base": 1735},
            "PM": {"alerta": false, "motivo": null, "...": "..."}},
 "dex_que_empeoran": 1,
 "tablas_bigquery": {"linea_base": "...", "linea_base_vigente": "...", "metricas": "...", "registro": "..."},
 "archivos": {"reporte": "...", "correo_html": "...", "linea_base_por_cliente": "...", "config": "...", "modelos": ["..."]}}
```

---

## 5. Qué queda del lado de MLOps

- [ ] Programar la corrida mensual (Composer / Airflow, Vertex Pipelines o Cloud Scheduler) con papermill.
- [ ] Reintentar cuando el notebook se detiene por mes incompleto (sección 1).
- [ ] Enviar el correo al terminar: `alerta_<mes>.html` como cuerpo, y el asunto según `alerta` del JSON. Definir los destinatarios.
- [ ] Avisar también cuando la corrida **falla**, no solo cuando hay alerta.
- [ ] Subir los artefactos (`modelo_*.txt`, `config_*.json`, el reporte Excel y el notebook ejecutado) a GCS o a un registro de modelos, por versión.
- [ ] Apuntar `TABLA_DS` / `PREFIJO` al dataset de producción y dar lectura de `lb_glb_linea_base_vigente` a los consumidores.
- [ ] Entorno: Python 3.12 con `requirements.txt` (incluye `scikit-learn`, que LightGBM necesita), cuenta de servicio con los permisos de la sección 2, y memoria y disco suficientes (sección 6).
- [ ] Guardar los logs de cada ejecución (el notebook ejecutado por papermill ya los trae).

---

## 6. Recursos y riesgos conocidos

- **Primera corrida:** hacerla con `DEX_INCLUIR` y 2 o 3 DEX, y `ESCRIBIR_BQ = False` o un dataset de prueba. Así se validan las consultas, los tipos de las tablas y los tiempos antes de correr todas las DEX. El volumen de todas las DEX no se ha medido todavía.
- **Memoria y disco:** el pico de memoria depende de `LOTE_CLIENTES` y de `MAX_FILAS_ENTRENAR`. El dataset intermedio por lotes (`SALIDAS/dataset_pronostico_<mes>/`) puede ocupar varios GB durante la corrida y se borra al final.
- **Las tablas de historial se crean con las columnas de la primera corrida.** Si una versión futura del notebook agrega columnas, hay que agregarlas antes en BigQuery (`ALTER TABLE … ADD COLUMN`), o la carga falla.
- **Segmentos:** `cr_segmentacion` se cruza solo por código de cliente, porque no trae compañía ni sucursal. Un código que existe en dos DEX recibe el mismo segmento en las dos. El paso 1 imprime cuántos son.
- **Quién no recibe línea base:** los clientes sin grupo de precio MM / AB / BO / PM en el maestro, y los que solo aparecen en la venta sin estar en el maestro.
