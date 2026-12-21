
WITH base AS (
  SELECT DATE_TRUNC(periodo, MONTH) AS periodo, cod_cliente_dex, cod_sucursal, cod_material,
         mnt_total, num_peso_neto
  FROM `acpe-prod-dlk-shrd-gld.delivery_modelo_dimensional.cr_venta_cliente_dex_diario`
  WHERE periodo >= DATE '2025-05-01' AND periodo < DATE '2026-11-30'
    AND EXTRACT(DAY FROM fec_documento) <= 28
    AND cod_sucursal IN ('0284', '0297', '0298')
),
suc AS (   -- sucursal del mes = la de mayor venta del cliente en ese mes
  SELECT periodo, cod_cliente_dex,
         ARRAY_AGG(cod_sucursal ORDER BY soles_suc DESC LIMIT 1)[OFFSET(0)] AS cod_sucursal,
         COUNT(*) AS n_sucursales
  FROM (SELECT periodo, cod_cliente_dex, cod_sucursal, SUM(mnt_total) AS soles_suc
        FROM base GROUP BY 1, 2, 3)
  GROUP BY 1, 2
),
mat AS (   -- kg neto por SKU para contar SKU realmente comprados (neto de devoluciones)
  SELECT periodo, cod_cliente_dex, cod_material, SUM(num_peso_neto) AS kg_mat
  FROM base GROUP BY 1, 2, 3
),
agg AS (
  SELECT periodo, cod_cliente_dex, SUM(mnt_total) AS soles, SUM(num_peso_neto) AS kg
  FROM base GROUP BY 1, 2
),
sku AS (
  SELECT periodo, cod_cliente_dex, COUNTIF(kg_mat > 0) AS n_sku
  FROM mat GROUP BY 1, 2
)
SELECT agg.periodo, agg.cod_cliente_dex, suc.cod_sucursal, suc.n_sucursales,
       agg.soles, agg.kg, sku.n_sku
FROM agg
JOIN suc USING (periodo, cod_cliente_dex)
JOIN sku USING (periodo, cod_cliente_dex)
