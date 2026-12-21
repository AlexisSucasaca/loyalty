-- =====================================================================================
-- RETOS POR CATEGORIA INSUMA -> LOOKER.  UNA SOLA CONSULTA: se pega en BigQuery y se programa cada dia.
--
-- Lee stg_plantilla_retos (la unica tabla que sube a mano 00_subir_plantilla_a_bigquery.ipynb, una vez al mes)
-- y deja lista gld_retos_categorias, que es la que lee Looker. Se puede correr las veces que se quiera:
--
--   Parte 1  crea in_cliente_sku y slv_cumplimiento si no existen.
--   Parte 2  arma in_cliente_sku (cliente x reto x SKU) SOLO de los meses con plantilla nueva o vuelta a subir.
--            Un mes ya armado no se toca, asi que no cambia aunque despues cambie el maestro de materiales.
--   Parte 3  recalcula slv_cumplimiento (cliente x reto) del mes anterior y del actual, como el seguimiento diario.
--   Parte 4  rehace gld_retos_categorias: una fila por cliente y reto (SI/NO y banderas 1/0). Looker lee solo esta tabla.
--
-- Para programarla: pegar todo en una consulta nueva > Programar > Crear consulta programada > cada dia, un rato despues de que se
-- actualiza sell out. La region de la programacion debe ser la de sell out (US). Antes hay que haber subido la plantilla con el notebook.
-- Si falla un ASSERT, la corrida sale en rojo con el motivo (revisar la plantilla subida).
--
-- Reglas por tipologia (las del notebook Seguimiento_Categorias):
--   E1  SKU = los de G2 si trae, si no toda la categoria G1. Cumple con una caja completa (UCO G1).
--       Premium = los SKU_PREMIUM que estan dentro de esos SKU.
--   E2  SKU = los de G2. Cumple con cualquier compra.
--   E3  SKU = toda la categoria G1 + los premium. Cumple con cualquier compra. Premium = SKU_PREMIUM (vacio: la lista G2).
--   E4  SKU = los de G2 + el premium. Cumple con cualquier compra. Premium = SKU_PREMIUM.
-- "Toda la categoria" = SKU de negocios Insuma (ASG, ASP, ASL) de esa des_categoria en el maestro de materiales.
--
-- Agregar o quitar SKU de un reto sin volver a subir el Excel: ver el final del archivo (filas origen = 'a mano', no se pisan).
-- Para el dataset: buscar y reemplazar `acpe-dev-uc-sandbox-aa.loyalty_retos_categorias` por el que se use.
-- Primera vez con meses mas viejos que el mes anterior: cambiar `desde` por el primer mes, p. ej. DATE '2026-08-01'.
-- =====================================================================================
DECLARE meses ARRAY<STRING>;
DECLARE desde DATE DEFAULT DATE_SUB(DATE_TRUNC(CURRENT_DATE('America/Lima'), MONTH), INTERVAL 1 MONTH);
DECLARE venta_desde DATE;   -- rango de sell out a leer (variables, no subconsultas: la tabla exige filtro de particion en `periodo`)
DECLARE venta_hasta DATE;

-- Fecha de la plantilla: puede venir como 2026-11-01 o como 01/11/2026.
CREATE TEMP FUNCTION fecha(x STRING) AS (
  COALESCE(SAFE.PARSE_DATE('%Y-%m-%d', SUBSTR(TRIM(x), 1, 10)), SAFE.PARSE_DATE('%d/%m/%Y', TRIM(x)))
);
-- '3004143, 6420340' -> ['000000000003004143', '000000000006420340'] (sin ND ni vacios)
CREATE TEMP FUNCTION skus(x STRING) AS (
  ARRAY(SELECT DISTINCT LPAD(TRIM(s), 18, '0') FROM UNNEST(SPLIT(IFNULL(x, ''), ',')) s
        WHERE TRIM(s) != '' AND UPPER(TRIM(s)) NOT IN ('ND', 'NAN'))
);


-- ===== PARTE 1. Tablas (solo se crean la primera vez) =================================
CREATE TABLE IF NOT EXISTS `acpe-dev-uc-sandbox-aa.loyalty_retos_categorias.in_cliente_sku` (
  mes_reto STRING OPTIONS (description = 'AAAA-MM del reto'),
  fecha_inicio DATE,
  fecha_fin DATE,
  negocio STRING,
  nombre_reto STRING,
  cod_tipologia STRING OPTIONS (description = 'E1, E2, E3, E4'),
  tipologia STRING,
  cliente STRING OPTIONS (description = 'cod_cliente_dex a 10 digitos'),
  boca_salida STRING,
  segmento_transaccional STRING,
  cod_material STRING OPTIONS (description = 'SKU a 18 digitos'),
  des_material STRING,
  es_premium BOOL OPTIONS (description = 'TRUE = cumplir con este SKU cuenta como premium'),
  uco_minima STRING OPTIONS (description = 'Solo E1: unidad de venta de la caja completa que se pide. NULL = cualquier compra'),
  origen STRING OPTIONS (description = 'plantilla / a mano'),
  fecha_carga TIMESTAMP
);

CREATE TABLE IF NOT EXISTS `acpe-dev-uc-sandbox-aa.loyalty_retos_categorias.slv_cumplimiento` (
  mes_reto STRING, negocio STRING, nombre_reto STRING, cod_tipologia STRING, tipologia STRING,
  fecha_inicio DATE, fecha_fin DATE, cliente STRING, boca_salida STRING, segmento_transaccional STRING,
  skus_del_reto INT64,
  cumplio_reto BOOL, fecha_cumplimiento DATE, materiales_cumplimiento STRING,
  aplica_premium BOOL, cumplio_premium BOOL, fecha_premium DATE,
  cambio_comportamiento STRING OPTIONS (description = 'SI = no compro esos SKU en los 3 meses previos; NO; NO APLICA = no cumplio'),
  datos_hasta DATE, fecha_actualizacion TIMESTAMP
);


-- ===== PARTE 2. Cliente x SKU, de los meses con plantilla nueva ========================
-- Meses por armar: los de plantilla nueva o vuelta a subir (su fecha_carga es mas reciente que la de in_cliente_sku).
SET meses = ARRAY(
  SELECT s.mes_reto
  FROM (SELECT mes_reto, MAX(fecha_carga) AS carga
        FROM `acpe-dev-uc-sandbox-aa.loyalty_retos_categorias.stg_plantilla_retos` GROUP BY 1) s
  LEFT JOIN (SELECT mes_reto, MAX(fecha_carga) AS carga
             FROM `acpe-dev-uc-sandbox-aa.loyalty_retos_categorias.in_cliente_sku` WHERE origen = 'plantilla' GROUP BY 1) i
    USING (mes_reto)
  WHERE i.carga IS NULL OR s.carga > i.carga
);

CREATE TEMP TABLE plantilla AS
SELECT
  mes_reto,
  fecha(Fecha_inicio) AS fecha_inicio, fecha(Fecha_fin) AS fecha_fin,
  TRIM(Negocio) AS negocio, TRIM(Nombre_Reto) AS nombre_reto,
  TRIM(Cod_Tipologia) AS cod_tipologia, TRIM(Tipologia) AS tipologia,
  LPAD(REGEXP_REPLACE(TRIM(Cliente), r'\.0+$', ''), 10, '0') AS cliente,
  NULLIF(TRIM(Boca_Salida), '') AS boca_salida,
  NULLIF(TRIM(des_segmento_transaccional), '') AS segmento_transaccional,
  NULLIF(TRIM(Objetivo_Reto_G1), '') AS categoria_g1,
  NULLIF(TRIM(UCO_G1), '') AS uco_g1,
  skus(Objetivo_Reto_G2) AS skus_g2,
  skus(SKU_PREMIUM) AS skus_premium
FROM `acpe-dev-uc-sandbox-aa.loyalty_retos_categorias.stg_plantilla_retos`
WHERE mes_reto IN UNNEST(meses) AND TRIM(IFNULL(Cliente, '')) != '';

ASSERT (SELECT COUNTIF(fecha_inicio IS NULL OR fecha_fin IS NULL OR FORMAT_DATE('%Y-%m', fecha_inicio) != mes_reto) FROM plantilla) = 0
  AS 'stg_plantilla_retos: hay fechas ilegibles o un mes_reto que no coincide con Fecha_inicio';

CREATE TEMP TABLE sku_reto AS
WITH reto AS (   -- la lista de SKU es la misma para todos los clientes de un reto de un mes
  SELECT mes_reto, negocio, nombre_reto, cod_tipologia,
         ANY_VALUE(categoria_g1) AS categoria_g1, ANY_VALUE(uco_g1) AS uco_g1,
         ANY_VALUE(skus_g2) AS skus_g2, ANY_VALUE(skus_premium) AS skus_premium
  FROM plantilla
  GROUP BY 1, 2, 3, 4
),
equiv AS (       -- G1 de la plantilla -> des_categoria del maestro (sin fila = el mismo nombre)
  SELECT * FROM UNNEST([STRUCT('Aceites' AS categoria_g1, 'Aceites' AS des_categoria),
                        ('Aceites', 'Aceites IDE')])
),
maestro AS (
  SELECT LPAD(CAST(cod_material AS STRING), 18, '0') AS cod_material,
         ANY_VALUE(des_categoria) AS des_categoria,
         LOGICAL_OR(cod_negocio IN ('ASG', 'ASP', 'ASL')) AS es_insuma
  FROM `acpe-prod-dlk-shrd-gld.gld_inventario.s4_material_fert_hawa`
  GROUP BY 1
),
categoria AS (   -- todos los SKU Insuma de la categoria G1
  SELECT r.mes_reto, r.negocio, r.nombre_reto, r.cod_tipologia, m.cod_material
  FROM reto r
  LEFT JOIN equiv e ON e.categoria_g1 = r.categoria_g1
  JOIN maestro m ON m.des_categoria = COALESCE(e.des_categoria, r.categoria_g1) AND m.es_insuma
),
premium AS (     -- E3 sin SKU_PREMIUM: el premium es la lista G2 (como en la plantilla de agosto)
  SELECT mes_reto, negocio, nombre_reto, cod_tipologia, s AS cod_material
  FROM reto, UNNEST(IF(cod_tipologia = 'E3' AND ARRAY_LENGTH(skus_premium) = 0, skus_g2, skus_premium)) s
),
base AS (
  SELECT mes_reto, negocio, nombre_reto, cod_tipologia, s AS cod_material
  FROM reto, UNNEST(skus_g2) s
  WHERE cod_tipologia IN ('E1', 'E2', 'E4')
  UNION DISTINCT
  SELECT c.mes_reto, c.negocio, c.nombre_reto, c.cod_tipologia, c.cod_material
  FROM categoria c JOIN reto r USING (mes_reto, negocio, nombre_reto, cod_tipologia)
  WHERE r.cod_tipologia = 'E3' OR (r.cod_tipologia = 'E1' AND ARRAY_LENGTH(r.skus_g2) = 0)
  UNION DISTINCT
  SELECT mes_reto, negocio, nombre_reto, cod_tipologia, cod_material
  FROM premium
  WHERE cod_tipologia IN ('E3', 'E4')
)
SELECT
  b.mes_reto, b.negocio, b.nombre_reto, b.cod_tipologia, b.cod_material,
  p.cod_material IS NOT NULL AS es_premium,           -- en E1 solo quedan los premium que estan en sus SKU
  IF(b.cod_tipologia = 'E1', r.uco_g1, NULL) AS uco_minima
FROM base b
JOIN reto r USING (mes_reto, negocio, nombre_reto, cod_tipologia)
LEFT JOIN premium p USING (mes_reto, negocio, nombre_reto, cod_tipologia, cod_material);

-- Todo reto debe quedar con SKU (si no, su categoria no existe en el maestro: revisar `equiv`).
ASSERT NOT EXISTS (
  SELECT 1 FROM (SELECT DISTINCT mes_reto, negocio, nombre_reto, cod_tipologia FROM plantilla) r
  LEFT JOIN sku_reto s USING (mes_reto, negocio, nombre_reto, cod_tipologia)
  WHERE s.cod_material IS NULL
) AS 'Hay retos sin SKU: su categoria G1 no esta en el maestro o la lista G2 viene vacia';

-- Rehace solo las filas de esos meses que vienen de la plantilla; los SKU agregados a mano se mantienen.
DELETE FROM `acpe-dev-uc-sandbox-aa.loyalty_retos_categorias.in_cliente_sku`
WHERE mes_reto IN UNNEST(meses) AND origen = 'plantilla';

INSERT INTO `acpe-dev-uc-sandbox-aa.loyalty_retos_categorias.in_cliente_sku`
WITH descripcion AS (
  SELECT LPAD(CAST(cod_material AS STRING), 18, '0') AS cod_material, ANY_VALUE(des_material) AS des_material
  FROM `acpe-prod-dlk-shrd-gld.gld_inventario.s4_material_fert_hawa`
  GROUP BY 1
)
SELECT
  p.mes_reto, p.fecha_inicio, p.fecha_fin, p.negocio, p.nombre_reto, p.cod_tipologia, p.tipologia,
  p.cliente, p.boca_salida, p.segmento_transaccional,
  s.cod_material, d.des_material, s.es_premium, s.uco_minima,
  'plantilla' AS origen, CURRENT_TIMESTAMP() AS fecha_carga
FROM (SELECT DISTINCT * EXCEPT (categoria_g1, uco_g1, skus_g2, skus_premium) FROM plantilla) p
JOIN sku_reto s USING (mes_reto, negocio, nombre_reto, cod_tipologia)
LEFT JOIN descripcion d USING (cod_material);


-- ===== PARTE 3. Cumplimiento por cliente y reto (mes anterior y actual) ================
CREATE TEMP TABLE base AS
SELECT * FROM `acpe-dev-uc-sandbox-aa.loyalty_retos_categorias.in_cliente_sku`
WHERE fecha_inicio >= desde;

SET (venta_desde, venta_hasta) = (
  SELECT AS STRUCT
    DATE_TRUNC(DATE_SUB(IFNULL(MIN(fecha_inicio), desde), INTERVAL 3 MONTH), MONTH),
    IFNULL(MAX(fecha_fin), CURRENT_DATE('America/Lima'))
  FROM base
);

-- Compras Insuma de esos clientes y SKU: desde 3 meses antes del primer inicio (para el cambio de comportamiento).
CREATE TEMP TABLE venta AS
WITH material AS (
  SELECT LPAD(CAST(cod_material AS STRING), 18, '0') AS cod_material,
         ANY_VALUE(cod_unidad_venta) AS cod_unidad_venta,
         ANY_VALUE(SAFE_CAST(num_peso_neto_unidad_almacenamiento AS FLOAT64)) AS peso_neto_ua
  FROM `acpe-prod-dlk-shrd-gld.gld_inventario.s4_material_fert_hawa`
  GROUP BY 1
),
pares AS (SELECT DISTINCT cliente, cod_material FROM base)
SELECT
  p.cliente, v.fec_dia_natural AS fecha, p.cod_material,
  ANY_VALUE(m.cod_unidad_venta) AS cod_unidad_venta,
  ANY_VALUE(m.peso_neto_ua) AS peso_neto_ua,
  SUM(SAFE_CAST(v.num_peso_real AS FLOAT64)) AS peso
FROM `acpe-prod-dlk-shrd-gld.delivery_reporte_comercial.cr_venta_sell_out_actual` v
JOIN pares p
  ON p.cliente = LPAD(TRIM(CAST(v.cod_cliente_dex AS STRING)), 10, '0')
 AND p.cod_material = LPAD(TRIM(CAST(v.cod_material_actual AS STRING)), 18, '0')
LEFT JOIN material m ON m.cod_material = p.cod_material
WHERE v.periodo BETWEEN venta_desde AND venta_hasta
  AND v.cod_negocio IN ('ASG', 'ASP', 'ASL')
  AND v.cod_clase_posicion = 'regular'
  AND v.des_pedido_web IN ('Nitro', 'Insuma')
  AND SAFE_CAST(v.num_peso_real AS FLOAT64) > 0
GROUP BY 1, 2, 3;

DELETE FROM `acpe-dev-uc-sandbox-aa.loyalty_retos_categorias.slv_cumplimiento`
WHERE mes_reto IN (SELECT DISTINCT mes_reto FROM base);

INSERT INTO `acpe-dev-uc-sandbox-aa.loyalty_retos_categorias.slv_cumplimiento`
WITH reto AS (    -- un reto por cliente
  SELECT mes_reto, negocio, nombre_reto, cod_tipologia, tipologia, fecha_inicio, fecha_fin, cliente,
         ANY_VALUE(boca_salida) AS boca_salida, ANY_VALUE(segmento_transaccional) AS segmento_transaccional,
         COUNT(DISTINCT cod_material) AS skus_del_reto,
         LOGICAL_OR(es_premium) AS aplica_premium
  FROM base
  GROUP BY 1, 2, 3, 4, 5, 6, 7, 8
),
compra AS (       -- compras dentro de la vigencia de SKU del reto, y si cuentan
  SELECT b.mes_reto, b.nombre_reto, b.cod_tipologia, b.cliente, b.cod_material, b.es_premium, v.fecha,
         -- E1 pide una caja completa (UCO); los demas, cualquier compra
         IFNULL(b.uco_minima IS NULL OR (v.cod_unidad_venta = b.uco_minima AND v.peso >= v.peso_neto_ua), FALSE) AS cuenta
  FROM base b
  JOIN venta v ON v.cliente = b.cliente AND v.cod_material = b.cod_material
              AND v.fecha BETWEEN b.fecha_inicio AND b.fecha_fin
),
res AS (
  SELECT mes_reto, nombre_reto, cod_tipologia, cliente,
         MIN(IF(cuenta, fecha, NULL)) AS fecha_cumplimiento,
         MIN(IF(cuenta AND es_premium, fecha, NULL)) AS fecha_premium
  FROM compra
  GROUP BY 1, 2, 3, 4
),
mat_dia AS (      -- SKU con los que cumplio el primer dia
  SELECT c.mes_reto, c.nombre_reto, c.cod_tipologia, c.cliente,
         ARRAY_AGG(DISTINCT c.cod_material ORDER BY c.cod_material) AS materiales
  FROM compra c
  JOIN res r USING (mes_reto, nombre_reto, cod_tipologia, cliente)
  WHERE c.cuenta AND c.fecha = r.fecha_cumplimiento
  GROUP BY 1, 2, 3, 4
),
antes AS (        -- ya compraba esos SKU en los 3 meses previos al reto?
  SELECT m.mes_reto, m.nombre_reto, m.cod_tipologia, m.cliente, LOGICAL_OR(v.cliente IS NOT NULL) AS ya_compraba
  FROM mat_dia m
  JOIN reto r USING (mes_reto, nombre_reto, cod_tipologia, cliente)
  LEFT JOIN venta v
    ON v.cliente = m.cliente
   AND v.cod_material IN UNNEST(m.materiales)
   AND v.fecha BETWEEN DATE_TRUNC(DATE_SUB(r.fecha_inicio, INTERVAL 3 MONTH), MONTH)
                   AND DATE_SUB(r.fecha_inicio, INTERVAL 1 DAY)
  GROUP BY 1, 2, 3, 4
)
SELECT
  r.mes_reto, r.negocio, r.nombre_reto, r.cod_tipologia, r.tipologia, r.fecha_inicio, r.fecha_fin,
  r.cliente, r.boca_salida, r.segmento_transaccional, r.skus_del_reto,
  res.fecha_cumplimiento IS NOT NULL AS cumplio_reto,
  res.fecha_cumplimiento,
  ARRAY_TO_STRING(m.materiales, ', ') AS materiales_cumplimiento,
  r.aplica_premium,
  IF(r.aplica_premium, res.fecha_premium IS NOT NULL, NULL) AS cumplio_premium,
  res.fecha_premium,
  CASE WHEN res.fecha_cumplimiento IS NULL THEN 'NO APLICA'
       WHEN a.ya_compraba THEN 'NO' ELSE 'SI' END AS cambio_comportamiento,
  (SELECT MAX(fecha) FROM venta) AS datos_hasta,
  CURRENT_TIMESTAMP() AS fecha_actualizacion
FROM reto r
LEFT JOIN res   USING (mes_reto, nombre_reto, cod_tipologia, cliente)
LEFT JOIN mat_dia m USING (mes_reto, nombre_reto, cod_tipologia, cliente)
LEFT JOIN antes a   USING (mes_reto, nombre_reto, cod_tipologia, cliente);


-- ===== PARTE 4. Tabla del dashboard (gold): una fila por cliente y reto, lista para mostrar ===
-- Es la unica tabla que lee Looker. Los totales se arman en Looker con las banderas 1/0:
--   Clientes = COUNT(cliente) | Cumplieron = SUM(flg_cumplio) | % cumplimiento = SUM(flg_cumplio) / COUNT(cliente)
--   Premium: SUM(flg_cumplio_premium) sobre SUM(flg_aplica_premium) | Cambio de comportamiento: SUM(flg_cambio_comportamiento)
CREATE OR REPLACE TABLE `acpe-dev-uc-sandbox-aa.loyalty_retos_categorias.gld_retos_categorias` AS
SELECT
  mes_reto, negocio, nombre_reto, cod_tipologia, tipologia, fecha_inicio, fecha_fin,
  cliente,
  IFNULL(boca_salida, '(sin dato)') AS boca_salida,
  IFNULL(segmento_transaccional, '(sin dato)') AS segmento_transaccional,
  skus_del_reto,
  IF(cumplio_reto, 'SI', 'NO') AS cumplio,
  fecha_cumplimiento,
  materiales_cumplimiento,
  IF(aplica_premium, 'SI', 'NO') AS aplica_premium,
  CASE WHEN NOT aplica_premium THEN 'NO APLICA' WHEN cumplio_premium THEN 'SI' ELSE 'NO' END AS cumplio_premium,
  fecha_premium,
  cambio_comportamiento,
  IF(cumplio_reto, 1, 0) AS flg_cumplio,
  IF(aplica_premium, 1, 0) AS flg_aplica_premium,
  IF(IFNULL(cumplio_premium, FALSE), 1, 0) AS flg_cumplio_premium,
  IF(cambio_comportamiento = 'SI', 1, 0) AS flg_cambio_comportamiento,
  datos_hasta,
  fecha_actualizacion
FROM `acpe-dev-uc-sandbox-aa.loyalty_retos_categorias.slv_cumplimiento`;


-- =====================================================================================
-- APARTE (NO forma parte de la consulta programada; se corre suelto cuando haga falta)
--
-- Agregar un SKU a TODOS los clientes de un reto, sin volver a subir el Excel (queda con origen = 'a mano'):
-- INSERT INTO `acpe-dev-uc-sandbox-aa.loyalty_retos_categorias.in_cliente_sku`
-- SELECT DISTINCT mes_reto, fecha_inicio, fecha_fin, negocio, nombre_reto, cod_tipologia, tipologia, cliente,
--        boca_salida, segmento_transaccional, '000000000001234567', 'NOMBRE DEL SKU', FALSE, uco_minima,
--        'a mano', CURRENT_TIMESTAMP()
-- FROM `acpe-dev-uc-sandbox-aa.loyalty_retos_categorias.in_cliente_sku`
-- WHERE mes_reto = '2026-11' AND nombre_reto = 'Reto Salsas';
--
-- Quitarlo:
-- DELETE FROM `acpe-dev-uc-sandbox-aa.loyalty_retos_categorias.in_cliente_sku`
-- WHERE mes_reto = '2026-11' AND nombre_reto = 'Reto Salsas' AND cod_material = '000000000001234567';
--
-- Ver lo que quedo para Looker:
-- SELECT * FROM `acpe-dev-uc-sandbox-aa.loyalty_retos_categorias.gld_retos_categorias` ORDER BY mes_reto, nombre_reto;
--
-- Resumen de lo armado en in_cliente_sku por mes y reto:
-- SELECT mes_reto, nombre_reto, cod_tipologia, COUNT(DISTINCT cliente) AS clientes, COUNT(DISTINCT cod_material) AS skus,
--        COUNT(DISTINCT IF(es_premium, cod_material, NULL)) AS skus_premium, COUNT(*) AS filas
-- FROM `acpe-dev-uc-sandbox-aa.loyalty_retos_categorias.in_cliente_sku`
-- GROUP BY 1, 2, 3 ORDER BY 1, 2;
-- =====================================================================================
