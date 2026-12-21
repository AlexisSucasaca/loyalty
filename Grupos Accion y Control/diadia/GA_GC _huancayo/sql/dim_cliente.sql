
WITH cli AS (
  -- cr_cliente_dex tiene ~35 duplicados a nivel país: 1 fila por cliente
  SELECT cod_cliente_dex,
         ANY_VALUE(cod_grupo_precio_dex)                      AS gp_bq,
         LOGICAL_OR(IFNULL(flg_cliente_perfecto, FALSE))      AS flg_perfecto,
         COUNT(*)                                             AS n_filas_dim
  FROM `acpe-prod-dlk-shrd-gld.delivery_modelo_dimensional.cr_cliente_dex`
  WHERE cod_sucursal IN ('0284', '0261', '0297', '0298', '0305')
  GROUP BY cod_cliente_dex
),
seg AS (
  SELECT cod_interlocutor, cod_boca_salida,
         des_segmento_transaccional AS seg_oct,
         des_segmento_estrategica   AS seg_estr_oct
  FROM `acpe-prod-dlk-shrd-gld.delivery_cliente_gtm.cr_segmentacion`
  WHERE periodo = DATE '2026-10-01'
),
ind AS (   -- independencia digital: llave cod_cliente (+ cod_sucursal), 1 fila por cliente en el mes
  SELECT cod_cliente,
         LOGICAL_OR(IFNULL(flg_cliente_independiente, FALSE)) AS flg_indep,
         ANY_VALUE(des_estadio_independencia)                  AS estadio_indep,
         ANY_VALUE(prc_pedido_independiente)                   AS prc_pedido_indep
  FROM `acpe-prod-dlk-shrd-gld.delivery_independencia_digital.cr_cliente_independiente`
  WHERE periodo = DATE '2026-10-01' AND cod_sucursal IN ('0284', '0261', '0297', '0298', '0305')
  GROUP BY cod_cliente
)
SELECT cli.*, seg.cod_boca_salida, seg.seg_oct, seg.seg_estr_oct,
       IFNULL(ind.flg_indep, FALSE) AS flg_indep, IFNULL(ind.estadio_indep, '(sin registro)') AS estadio_indep,
       ind.prc_pedido_indep
FROM cli
LEFT JOIN seg ON seg.cod_interlocutor = cli.cod_cliente_dex
LEFT JOIN ind ON ind.cod_cliente = cli.cod_cliente_dex
