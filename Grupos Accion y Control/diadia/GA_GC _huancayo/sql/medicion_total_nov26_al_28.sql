
WITH base AS (
  SELECT DATE_TRUNC(v.periodo, MONTH) AS periodo, v.cod_cliente_dex, v.cod_material, v.mnt_total, v.num_peso_neto
  FROM `acpe-prod-dlk-shrd-gld.delivery_modelo_dimensional.cr_venta_cliente_dex_diario` v
  WHERE v.periodo >= DATE '2025-05-01' AND v.periodo < DATE '2026-11-30'
    AND v.cod_sucursal IN ('0284', '0261', '0297', '0298', '0305') AND EXTRACT(DAY FROM v.fec_documento) <= 28
),
mat AS (SELECT periodo, cod_cliente_dex, cod_material, SUM(num_peso_neto) AS kg_mat FROM base GROUP BY 1, 2, 3),
agg AS (SELECT periodo, cod_cliente_dex, SUM(mnt_total) AS soles, SUM(num_peso_neto) AS kg FROM base GROUP BY 1, 2),
sku AS (SELECT periodo, cod_cliente_dex, COUNTIF(kg_mat > 0) AS n_sku FROM mat GROUP BY 1, 2)
SELECT agg.periodo, agg.cod_cliente_dex, agg.soles, agg.kg, sku.n_sku
FROM agg JOIN sku USING (periodo, cod_cliente_dex)
