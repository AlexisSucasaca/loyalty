# Qué cambiar antes de correr

Para cada proceso de Loyalty: qué Excel dejar, en qué carpeta exacta, con qué hoja y columnas, y qué línea de código cambiar.

> **Retos que se están armando: febrero 2027** · **Seguimiento y medición: enero 2027**  
> Valores y archivos leídos el 22/12/2026. Para actualizar: `python orquestador/generar_guia_inputs.py`.

**Leyenda:** 📄 Excel a dejar · ✏️ línea de código (en rojo lo que hay, en verde lo que va) · ▶️ script a correr · ⚠️ por cambiar · 🔎 revisar · ✅ listo

| Proceso | Cuándo | Por cambiar | Revisar | Listo |
|---|---|---|---|---|
| [Seguimiento diario de retos](#seguimiento-diario-de-retos) | Antes del día 6 de enero (desde el día 6 se sigue el mes nuevo) | ⚠️ 8 | 🔎 3 | ✅ 1 |
| [Reto Surtido](#reto-surtido) | Reto de febrero · día hábil 1 de febrero (iteración el 2) · Alexis | ⚠️ 1 | 🔎 0 | ✅ 1 |
| [Brechas desconexión Insuma (medición exclusión)](#brechas-desconexión-insuma-medición-exclusión) | Día hábil 4 de enero · Diego | ⚠️ 2 | 🔎 0 | ✅ 1 |
| [Retos loyalty Insuma (Ticket, Mix y Canasta)](#retos-loyalty-insuma-ticket-mix-y-canasta) | Reto de febrero · día hábil 11 de enero (iteración el 12) · Diego | ⚠️ 1 | 🔎 2 | ✅ 1 |
| [Retos mix aceite Cajamarca (Reto Marcas)](#retos-mix-aceite-cajamarca-reto-marcas) | Reto de febrero · día hábil 13 de enero (iteración el 14) · Diego | ⚠️ 2 | 🔎 1 | ✅ 0 |
| [Reto ticket total e impulso](#reto-ticket-total-e-impulso) | Reto de febrero · día hábil 20 de enero (~día 28, iteración el 21) · Diego | ⚠️ 1 | 🔎 0 | ✅ 3 |

---

## Seguimiento diario de retos

🗓 **Antes del día 6 de enero (desde el día 6 se sigue el mes nuevo)** · Insuma y Día a Día · notebook: [`EJECUTAR_SEGUIMIENTOS_DIARIOS.ipynb`](seguimiento%20diario%20retos/EJECUTAR_SEGUIMIENTOS_DIARIOS.ipynb)

Cada mes se crea una carpeta nueva **2027-01** dentro de `inputs/diadia` y `inputs/insuma`. Los notebooks encuentran cada Excel por una parte del nombre (sin importar mayúsculas), así que el resto del nombre puede cambiar. La carpeta del mes anterior no se toca.

#### 1. 📄 Dejar este Excel — ⚠️ la carpeta aún no existe

| | |
|---|---|
| **📁 Carpeta** | `seguimiento diario retos/inputs/diadia/2027-01/` |
| **📄 Archivo** | **`…Objetivos_3DEX….xlsx`** — el nombre solo tiene que *contener* ese texto |
| **Hoja** | Una hoja por ciudad: Huancayo, Cajamarca, Huánuco |
| **Columnas** | `Código cliente` · `Ticket escala 1 (S/)` · `Ticket escala 2 (S/)` · `Imperdonables: SKUs a pedir` · `Estratégicos: SKUs a pedir` · `Aceites core: meta de compra (S/)` |
| **Qué es** | Metas del mes por cliente: ticket, surtido y aceites core |
| **Lo usa** | Reto Ticket escalas · Surtido · Conservas y Aceites |
| **Viene de** | Comercial |
| **Hoy** | **la carpeta aún no existe** |

#### 2. 📄 Dejar este Excel — ⚠️ la carpeta aún no existe

| | |
|---|---|
| **📁 Carpeta** | `seguimiento diario retos/inputs/diadia/2027-01/` |
| **📄 Archivo** | **`…skus_a_pedir….xlsx`** — el nombre solo tiene que *contener* ese texto |
| **Hoja** | Detalle SKUs y SKUs a Pedir |
| **Columnas** | `Cliente` · `Tipo` · `Ranking` · `SKU` · `Descripción` · `Categoría` |
| **Qué es** | Lista de productos de surtido de cada cliente |
| **Lo usa** | Surtido Día a Día |
| **Viene de** | Sale del Reto Surtido (outputs) / Comercial |
| **Hoy** | **la carpeta aún no existe** |

#### 3. 📄 Dejar este Excel — ⚠️ la carpeta aún no existe

| | |
|---|---|
| **📁 Carpeta** | `seguimiento diario retos/inputs/diadia/2027-01/` |
| **📄 Archivo** | **`…por_vendedor….xlsx`** — el nombre solo tiene que *contener* ese texto |
| **Hoja** | Detalle clientes |
| **Qué es** | Metas de cada cliente por vendedor de Huancayo |
| **Lo usa** | Retos por vendedor Huancayo |
| **Viene de** | Comercial |
| **Hoy** | **la carpeta aún no existe** |

#### 4. 📄 Dejar este Excel — ⚠️ la carpeta aún no existe

| | |
|---|---|
| **📁 Carpeta** | `seguimiento diario retos/inputs/insuma/2027-01/` |
| **📄 Archivo** | **`…Retos Insuma Puntos….xlsx`** — el nombre solo tiene que *contener* ese texto |
| **Hoja** | Retos Ticket y Retos Mix |
| **Columnas** | `Código Cliente` · `DEX` · `Objetivo (S/)` |
| **Qué es** | Retos Insuma del mes: ticket por cliente (hoja Retos Ticket) y retos por categoría (hoja Retos Mix) |
| **Lo usa** | Reto Ticket Insuma · plantilla de Categorías |
| **Viene de** | Comercial |
| **Hoy** | **la carpeta aún no existe** |

#### 5. ✏️ Cambiar esta línea — ⚠️ cambiar

Archivo: [`seguimiento diario retos/armar_plantilla_insuma.py`](seguimiento%20diario%20retos/armar_plantilla_insuma.py)

```diff
- MES = "2026-12"
+ MES = "2027-01"
```

El mes nuevo

#### 6. ✏️ Cambiar esta línea — ⚠️ cambiar

Archivo: [`seguimiento diario retos/armar_plantilla_insuma.py`](seguimiento%20diario%20retos/armar_plantilla_insuma.py)

```diff
- BASE_MES = "2026-11"
+ BASE_MES = "2026-12"
```

El mes anterior (de ahí hereda los SKU)

#### 7. ✏️ Cambiar esta línea — ⚠️ cambiar

Archivo: [`seguimiento diario retos/armar_plantilla_insuma.py`](seguimiento%20diario%20retos/armar_plantilla_insuma.py)

```diff
- MES_TEXTO = "diciembre"
+ MES_TEXTO = "enero"
```

Nombre del mes nuevo, en minúsculas

#### 8. ▶️ Correr este script

Archivo: [`seguimiento diario retos/armar_plantilla_insuma.py`](seguimiento%20diario%20retos/armar_plantilla_insuma.py)

```
python "seguimiento diario retos/armar_plantilla_insuma.py"
```

Correrlo después de dejar el Excel de Retos Insuma Puntos: crea PlatntillaRetos_enero.xlsx y _mapeo_skus_retos.csv en la carpeta insuma del mes (revisar el CSV).

#### 9. ✏️ Cambiar esta línea — ⚠️ falta 2026-12

Archivo: [`seguimiento diario retos/MedicionRetoSurtido.ipynb`](seguimiento%20diario%20retos/MedicionRetoSurtido.ipynb)

```diff
  TABLAS_SURTIDO_CIA_CONGELADAS = {"2026-11": "acpe-dev-uc-sandbox-aa.dev.surtido_ideal_cia_RECUPERADA"}
```

Antes de fin de mes: agregar "2026-12": "<copia de surtido_ideal_cia de diciembre>". Así el mes que termina no se mide con la lista nueva.

#### 10. ✏️ Cambiar esta línea — 🔎 revisar

Archivo: [`seguimiento diario retos/SEGUIMIENTO_RETO_TICKET_DEX.ipynb`](seguimiento%20diario%20retos/SEGUIMIENTO_RETO_TICKET_DEX.ipynb)

```diff
  PERIODO_SEGMENTACION = "2026-09-01"
```

El último periodo publicado de cr_segmentacion (AAAA-MM-01).

#### 11. ✏️ Cambiar esta línea — 🔎 revisar

Archivo: [`seguimiento diario retos/Seguimiento_Categorias_actualizado (2).ipynb`](seguimiento%20diario%20retos/Seguimiento_Categorias_actualizado%20%282%29.ipynb)

```diff
  celda 5: WHERE periodo = '2026-09-01'
```

El mismo periodo de segmentación que arriba.

#### 12. ✏️ Línea (ya está bien) — ✅ listo

Archivo: [`seguimiento diario retos/mes_reto.py`](seguimiento%20diario%20retos/mes_reto.py)

```diff
  MES_FORZADO = None
```

None = el mes cambia solo el día 6. Solo para repetir un mes: "AAAA-MM", y volver a None.

---

## Reto Surtido

🗓 **Reto de febrero · día hábil 1 de febrero (iteración el 2) · Alexis** · Día a Día · notebook: [`metas_surtido_ideal_v14.ipynb`](Creacion%20Retos/diadia/Reto%20Surtido/metas_surtido_ideal_v14.ipynb)

Lee el universo de clientes solo de su carpeta `inputs/`. Todo lo demás sale de BigQuery.

#### 1. ✏️ Cambiar esta línea — ⚠️ cambiar

Archivo: [`Creacion Retos/diadia/Reto Surtido/metas_surtido_ideal_v14.ipynb`](Creacion%20Retos/diadia/Reto%20Surtido/metas_surtido_ideal_v14.ipynb)

```diff
- MES_RETO = "2027-01"
+ MES_RETO = "2027-02"
```

Mes del reto que se está armando (febrero)

#### 2. 📄 Dejar este Excel (solo si cambia) — ✅ está

| | |
|---|---|
| **📁 Carpeta** | `Creacion Retos/diadia/Reto Surtido/inputs/` |
| **📄 Archivo** | **`Giro_y_DEX_clientes.xlsx`** |
| **Hoja** | Clientes |
| **Columnas** | `Codigo Cliente` · `Nombre` · `DEX` · `Ciudad` · `Giro` |
| **Qué es** | Universo de clientes del reto |
| **Cuándo** | Solo si llega un universo nuevo: reemplazarlo con el MISMO nombre |
| **Hoy** | **Giro_y_DEX_clientes.xlsx** (modificado 01/12/2026) |

---

## Brechas desconexión Insuma (medición exclusión)

🗓 **Día hábil 4 de enero · Diego** · Insuma · notebook: [`exclusion_insuma_baseline_nov26_sandbox (1).ipynb`](medicion%20insuma/exclusion_insuma_baseline_nov26_sandbox%20%281%29.ipynb)

Se sube un mes cada corrida. El Excel de la exclusión no cambia. **Al final cierra todos los Excel abiertos**: guardar antes.

#### 1. ✏️ Cambiar esta línea — ⚠️ cambiar

Archivo: [`medicion insuma/exclusion_insuma_baseline_nov26_sandbox (1).ipynb`](medicion%20insuma/exclusion_insuma_baseline_nov26_sandbox%20%281%29.ipynb)

```diff
- MES_CIERRE = "2026-11"
+ MES_CIERRE = "2026-12"
```

El mes que acaba de cerrar (en enero se mide diciembre)

#### 2. ✏️ Cambiar esta línea — ⚠️ cambiar

Archivo: [`medicion insuma/exclusion_insuma_baseline_nov26_sandbox (1).ipynb`](medicion%20insuma/exclusion_insuma_baseline_nov26_sandbox%20%281%29.ipynb)

```diff
- MES_CIERRE_ANTERIOR = "2026-10"
+ MES_CIERRE_ANTERIOR = "2026-11"
```

El último mes ya reportado

#### 3. 📄 Dejar este Excel (solo si cambia) — ✅ está

| | |
|---|---|
| **📁 Carpeta** | `medicion insuma/inputs/` |
| **📄 Archivo** | **`EXCLUSIÓN DTO DIGITAL INSUMA PUNTOS 1.xlsx`** |
| **Qué es** | Lista de los 443 clientes excluidos (acción) |
| **Cuándo** | No se cambia |
| **Hoy** | **EXCLUSIÓN DTO DIGITAL INSUMA PUNTOS 1.xlsx** (modificado 03/11/2026) |

---

## Retos loyalty Insuma (Ticket, Mix y Canasta)

🗓 **Reto de febrero · día hábil 11 de enero (iteración el 12) · Diego** · Insuma · notebook: [`config_retos.py`](Creacion%20Retos/insuma/config_retos.py)

Un solo archivo de configuración vale para los 5 notebooks de Insuma.

#### 1. ✏️ Cambiar esta línea — ⚠️ cambiar

Archivo: [`Creacion Retos/insuma/config_retos.py`](Creacion%20Retos/insuma/config_retos.py)

```diff
- MES_RETO = "2027-01"
+ MES_RETO = "2027-02"
```

Mes del reto que se está armando (febrero); vale para los 5 notebooks

#### 2. 📄 Dejar este Excel (solo si cambia) — ✅ hay 2: dejar solo uno

| | |
|---|---|
| **📁 Carpeta** | `Creacion Retos/insuma/00_inputs/inscritos/` |
| **📄 Archivo** | **`…Inscritos….xlsx`** — el nombre solo tiene que *contener* ese texto |
| **Columnas** | `Código Cliente` |
| **Qué es** | Lista de inscritos de Insuma Puntos |
| **Viene de** | Comercial |
| **Cuándo** | Si llega una lista nueva: dejarla aquí y poner su nombre y hoja abajo |
| **Hoy** | **Inscritos - Insuma Puntos NOV.xlsx** (modificado 16/11/2026); **Inscritos Insuma Puntos - 14.10.xlsx** (modificado 22/10/2026) |

#### 3. ✏️ Cambiar esta línea — 🔎 revisar

Archivo: [`Creacion Retos/insuma/config_retos.py`](Creacion%20Retos/insuma/config_retos.py)

```diff
  ARCHIVO_INSCRITOS = "Inscritos - Insuma Puntos NOV.xlsx"
```

Nombre exacto del Excel de inscritos que se usa

#### 4. ✏️ Cambiar esta línea — 🔎 revisar

Archivo: [`Creacion Retos/insuma/config_retos.py`](Creacion%20Retos/insuma/config_retos.py)

```diff
  HOJA_INSCRITOS = "Hoja1"
```

Hoja de ese Excel

---

## Retos mix aceite Cajamarca (Reto Marcas)

🗓 **Reto de febrero · día hábil 13 de enero (iteración el 14) · Diego** · Día a Día · notebook: [`Crear_Retos_DiaDia.ipynb`](Creacion%20Retos/diadia/Reto%20Marcas/Crear_Retos_DiaDia.ipynb)

Hoy solo Aceites. La historia llega hasta el mes anterior al reto: si ese mes no cerró, el notebook avisa [!].

#### 1. ✏️ Cambiar esta línea — ⚠️ cambiar

Archivo: [`Creacion Retos/diadia/Reto Marcas/Crear_Retos_DiaDia.ipynb`](Creacion%20Retos/diadia/Reto%20Marcas/Crear_Retos_DiaDia.ipynb)

```diff
- MES_RETO = "2027-01"
+ MES_RETO = "2027-02"
```

Mes del reto que se está armando (febrero)

#### 2. 📄 Dejar este Excel — ⚠️ es de un reto anterior: reemplazar con la del reto de febrero

| | |
|---|---|
| **📁 Carpeta** | `Creacion Retos/diadia/` |
| **📄 Archivo** | **`AVANCE INDICADORES DIADIA + ADECCO.xlsx`** |
| **Hoja** | USUARIOS |
| **Columnas** | `Código de cliente` · `DEX` · `Nombre` · `Estatus` |
| **Qué es** | Clientes del reto (Activo y Preregistro de Rodríguez y MBA) |
| **Cuándo** | Reemplazar con la versión del mes, MISMO nombre. También vale dentro de Reto Marcas/inputs/ |
| **Hoy** | **AVANCE INDICADORES DIADIA + ADECCO.xlsx** (modificado 23/10/2026) |

#### 3. ✏️ Cambiar esta línea — 🔎 revisar

Archivo: [`Creacion Retos/diadia/Reto Marcas/Crear_Retos_DiaDia.ipynb`](Creacion%20Retos/diadia/Reto%20Marcas/Crear_Retos_DiaDia.ipynb)

```diff
  FACTOR_META = 3
```

Multiplica la meta (hoy se usa 3)

---

## Reto ticket total e impulso

🗓 **Reto de febrero · día hábil 20 de enero (~día 28, iteración el 21) · Diego** · Día a Día · notebook: [`Modelo_global_LightGBM_produccion.ipynb`](Creacion%20Retos/diadia/Reto%20Ticket/RETO_TICKET_IMPULSO/1_linea_base/Modelo_global_LightGBM_produccion.ipynb)

Se corre en el mes anterior al reto: el reto de febrero se corre en enero (con diciembre cerrado). La fecha sale sola; lo que siempre se cambia es la lista de clientes.

#### 1. 📄 Dejar este Excel — ⚠️ es de un reto anterior: reemplazar con la del reto de febrero

| | |
|---|---|
| **📁 Carpeta** | `Creacion Retos/diadia/Reto Ticket/RETO_TICKET_IMPULSO/entrada/` |
| **📄 Archivo** | **`clientes_reto.xlsx`** |
| **Hoja** | Carga (títulos en la fila 2) |
| **Columnas** | `Código de cliente` · `Mes Objetivo` |
| **Qué es** | Clientes del reto del mes |
| **Viene de** | Comercial |
| **Cuándo** | SIEMPRE: reemplazar con la lista del mes, MISMO nombre. Nadie revisa que 'Mes Objetivo' sea el correcto |
| **Hoy** | **clientes_reto.xlsx** (modificado 21/12/2026) |

#### 2. ✏️ Línea (ya está bien) — ✅ listo

Archivo: [`Creacion Retos/diadia/Reto Ticket/RETO_TICKET_IMPULSO/1_linea_base/Modelo_global_LightGBM_produccion.ipynb`](Creacion%20Retos/diadia/Reto%20Ticket/RETO_TICKET_IMPULSO/1_linea_base/Modelo_global_LightGBM_produccion.ipynb)

```diff
  ULTIMO_CERRADO = None
```

None = mes anterior a hoy. Solo si se corre en el mismo mes del reto: el mes de dos meses atrás ("AAAA-MM").

#### 3. ✏️ Línea (ya está bien) — ✅ listo

Archivo: [`Creacion Retos/diadia/Reto Ticket/RETO_TICKET_IMPULSO/3_reto_impulso/1_TimesFM_impulso.ipynb`](Creacion%20Retos/diadia/Reto%20Ticket/RETO_TICKET_IMPULSO/3_reto_impulso/1_TimesFM_impulso.ipynb)

```diff
  ULTIMO_CERRADO = None
```

El mismo valor que en la línea base

#### 4. ✏️ Línea (ya está bien) — ✅ listo

Archivo: [`Creacion Retos/diadia/Reto Ticket/RETO_TICKET_IMPULSO/1_linea_base/Modelo_global_LightGBM_produccion.ipynb`](Creacion%20Retos/diadia/Reto%20Ticket/RETO_TICKET_IMPULSO/1_linea_base/Modelo_global_LightGBM_produccion.ipynb)

```diff
  DEX_INCLUIR = None
```

None = todas las DEX. Lista de DEX solo para una prueba rápida

---

[← Volver al README](README.md)
