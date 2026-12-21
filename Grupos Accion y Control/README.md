# Grupos acción y control

Aquí se arman grupos **acción vs control** para medir el impacto de un programa: cuánto más (o menos) compra un cliente con el programa frente a uno comparable sin él.

| Carpeta | Estado |
|---|---|
| `diadia/GA_GC _huancayo/` | **Activa.** Impacto de **Día a Día en MBA Huancayo** |
| `insuma/` | Vacía por ahora |

> La medición de la exclusión del descuento digital Insuma está en otra carpeta: `../medicion insuma/`.

## Día a Día Huancayo (`diadia/GA_GC _huancayo/`)

| Tema | Definición |
|---|---|
| Acción | Bodegas (BO) de **MBA Huancayo (0284)** que están en la plantilla `Plantilla-Cliente-Perfecto-con surtido Noviembre 2026 vf (1).xlsx` |
| Control | BO de una DEX del sur **sin Día a Día**, en 3 escenarios: **DEXSUR** (Cusco 0261 + Sicuani 0305), **MADEX** (Tacna 0297 + Ilo 0298) y **AMBAS** (las 4 sucursales) |
| Alcances | **TOTAL** y 5 categorías: Aceites, Detergentes, Pastas, Galletas y Cereales (solo Core y Value) |
| Ventana de emparejamiento | **may–oct 2026** |
| Medición | **noviembre 2026**, sobre los pares ya armados (no se vuelve a emparejar) |
| Emparejamiento | Exacto por segmento × independiente × cliente perfecto. Caliper de venta y kg. Asignación óptima (algoritmo húngaro) |

### Notebooks (en orden)

Cada uno lee lo que deja el anterior en `outputs/`.

| # | Notebook | Qué hace | Output en `outputs/` |
|---|---|---|---|
| 1 | `matching_accion_control_diadia_huancayo.ipynb` | Primera versión: **total** (venta y kg) con un solo control (`DEX_CONTROL`) | `grupos_accion_control_diadia_huancayo_<sufijo>.xlsx` |
| 2 | `..._escenarios.ipynb` | Repite el diseño para **3 controles × total + 5 categorías**. Calcula el **n mínimo** y prueba el **paralelismo** | `escenarios_n_minimo_paralelismo_diadia_huancayo.xlsx`, `paralelismo_escenarios.png` |
| 3 | `..._escenarios_comparabilidad.ipynb` | Comprueba con pruebas de **equivalencia** si acción y control son comparables en may–oct (balance, brecha mensual, distribución) | `comparabilidad_ventana_diadia_huancayo.xlsx`, `comparabilidad_*.png` |
| 4 | `..._iteracion_comparabilidad.ipynb` | **Itera el emparejamiento** hasta lograr grupos comparables: al inicio salían 0 de 18 diseños | `comparables_diadia_huancayo.xlsx`, `iteracion_comparabilidad.png` |
| 5 | `..._medibilidad.ipynb` | Calcula el **mínimo de clientes** por alcance y segmento (margen de error de 5% a 10%) y dónde sí se puede medir | `medibilidad_minimo_clientes_diadia_huancayo.xlsx` |
| 6 | `..._escenarios_medicion_nov.ipynb` | **Mide noviembre** sobre los pares comparables: brecha, IC 95% bootstrap, ANCOVA y banda de ruido | `medicion_escenarios_nov_diadia_huancayo_nov26_cierre.xlsx`, `medicion_escenarios_nov26_cierre.png` |

`matching_accion_control_cunza (1).ipynb` es un ejercicio **aparte**: el emparejamiento de clientes "cunza", que lee `clientes_cunza.xlsx`. Ese archivo no está en la carpeta.

### Inputs

| Archivo | Qué trae |
|---|---|
| `base hyco alexis.xlsx` | Maestro de clientes y universo (hojas `maestro`, `base total clientes` / `clientes con retos nov`) |
| `base_grupos_huancayo.xlsx` | Hoja `Asignación`: estrato B1/B2/B3 |
| `Plantilla-Cliente-Perfecto-con surtido Noviembre 2026 vf (1).xlsx` | Universo de acción (hoja `Carga`, filtrado a MBA) |

### Otras carpetas

- `cache/`: descargas de BigQuery en `.parquet`. El nombre lleva un hash de la query. Con `FORCE_REFRESH = True` se vuelve a descargar.
- `sql/`: queries de dimensión de cliente y de medición, por cierre.
- `legacy/`: material que ya no se usa. Ver `legacy/LEEME.txt`. Incluye el universo anterior (`clientes con retos nov`), decks y documentos viejos, y enfoques abandonados (paralelismo antes de mayo).

### Presentaciones vigentes

- `presentacion_comparabilidad_diadia_huancayo.html`
- `presentacion_equipo_comercial_diadia_huancayo.pptx`

## Notas

- **BigQuery:** billing en el proyecto `acpe-dev-uc-sandbox-aa`. Los datos se leen de `acpe-prod-dlk-shrd-gld`.
- `base hyco alexis.xlsx` pesa unos 60 MB. Tarda en abrir y en sincronizar con OneDrive.
