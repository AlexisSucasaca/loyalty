# Creación de retos Loyalty

Aquí se arman **cada mes las bases de los retos**: qué cliente entra a qué reto y con qué meta. Hay dos programas:

| Programa | Carpeta | DEX / ciudades | Venta que se usa |
|---|---|---|---|
| **Insuma Puntos** | `insuma/` | Fuerzadex (Lima, 0304) y MBA (Huancayo, 0284) | Negocios ASG, ASP, ASL (Alicorp Soluciones) |
| **Día a Día** | `diadia/` | Rodríguez (Cajamarca) y MBA (Huancayo) | Negocios CP1, CP2 |

`Guia_Retos_Loyalty.html` es una guía para abrir en el navegador. Explica cada reto, con qué meses se calcula y cómo se arma la meta.

## Estructura

```
Creacion Retos/
├── Guia_Retos_Loyalty.html          ← guía de todos los retos (para negocio)
├── insuma/                          ← retos Insuma Puntos (tiene su propio README.md)
│   ├── config_retos.py              ← MES_RETO + Excel de inscritos: lo único que se cambia cada mes
│   ├── 00_inputs/inscritos/         ← Excel vigente de inscritos
│   ├── 01_reto_ticket/              ← Reto Ticket: meta en soles (paso 01 → paso 02)
│   ├── 02_reto_mix/                 ← Reto Mix por categoría (captación / reactivación / upsell) + ticket por categoría
│   ├── 03_reto_canasta/             ← Reto Canasta (cross selling: gancho → categoría)
│   └── outputs/<reto>/<AAAA-MM>/    ← resultados
├── posibles retos/
│   └── reto_mix_arboles_bases_dic.ipynb   ← Reto Mix por árboles de decisión (Insuma)
└── diadia/                          ← retos Día a Día
    ├── AVANCE INDICADORES DIADIA + ADECCO.xlsx   ← input compartido: clientes (hoja USUARIOS)
    ├── Reto Ticket/                 ← reto de ticket por escalas
    ├── Reto Marcas/                 ← reto de ticket por marca
    └── outputs/                     ← salida anterior (ver notas)
```

## Insuma Puntos (`insuma/`)

El detalle está en [`insuma/README.md`](insuma/README.md). En resumen:

1. Si llega una lista nueva de inscritos, dejarla en `00_inputs/inscritos/` y cambiar `ARCHIVO_INSCRITOS` en `config_retos.py`.
2. Cambiar `MES_RETO` en `config_retos.py`.
3. Correr los notebooks:
   - **Reto Ticket:** en orden, `01_tendencia_clientes` y después `02_reto_ticket_objetivo`.
   - **Mix y Canasta:** son independientes.

**Reto Mix por árboles** (`posibles retos/reto_mix_arboles_bases_dic.ipynb`):
- Arma una base de clientes por cada rama de cada árbol: captación, reactivación y compra según el SKU.
- Universo: inscritos de MBA y Fuerzadex, sin Bronce, Por Definir ni Sin Asignar. GA = Restaurantes y PA = Panaderías.
- Usa el mismo `insuma/config_retos.py`.
- Guarda en `insuma/outputs/02_reto_mix/<MES>/reto_mix_arboles_bases_<MES>.xlsx`.

## Día a Día (`diadia/`)

Los dos notebooks leen los clientes de `AVANCE INDICADORES DIADIA + ADECCO.xlsx` (hoja `USUARIOS`, estatus Activo o Preregistro). Primero lo buscan en `inputs/` de su carpeta y, si no está, en `diadia/`. Cada mes solo se cambia `MES_RETO`.

| Notebook | Qué hace | Output |
|---|---|---|
| `Reto Ticket/Reto_escalas_v6.ipynb` | Reto de ticket **por escalas**. La base de dinero de cada cliente sale del pronóstico de **TimesFM (`AI.FORECAST` en BigQuery)**: P60 para la escala 1 y P70 para la escala 2. La escalera está calibrada por segmento | `Reto Ticket/outputs/<MES>/RETO_ESCALAS_<MES>.xlsx` y `base_reto_<MES>.csv` |
| `Reto Marcas/Crear_Retos_DiaDia.ipynb` | Reto de ticket **por marca**: Aceites Primor, Pastas Don Vittorio y Detergentes Bolívar. Solo bodegas (`BO`) de Cajamarca y Huancayo. La meta depende del estado del cliente con la marca: captación, reactivación o activo (upsell) | `Reto Marcas/outputs/<MES>/reto_ticket_diadia_<MES>.xlsx` + un archivo por ciudad |

## Notas

- Cada Excel de salida de Insuma tiene una hoja `Parametros` con el mes, las ventanas, el archivo de inscritos y la fecha de corrida.
- `diadia/outputs/01_reto_ticket/2026-12/reto_ticket_diadia_2026-12.xlsx` es del 23-11, anterior al de `Reto Marcas/outputs/2026-12/` (26-11). Parece una salida previa del reto por marca, de antes de mover los outputs dentro de `Reto Marcas/`. **Por confirmar.** Para diciembre, usar el de `Reto Marcas/outputs/`.
- Las carpetas `inputs/` de `Reto Ticket` y `Reto Marcas` están vacías. El Excel de clientes se toma de `diadia/`.
- **BigQuery:** billing en el proyecto `acpe-dev-uc-sandbox-aa`. Los datos se leen de `acpe-prod-dlk-shrd-gld`.
