
WITH mat AS (   -- 1 fila por material (cod_material_historico es único)
  SELECT cod_material_historico AS cod_material, ANY_VALUE(des_categoria) AS categoria
  FROM `acpe-prod-dlk-shrd-gld.delivery_modelo_dimensional.cr_material`
  GROUP BY 1
),
base AS (
  SELECT DATE_TRUNC(v.periodo, MONTH) AS periodo, v.cod_cliente_dex, m.categoria, v.cod_material,
         v.mnt_total, v.num_peso_neto
  FROM `acpe-prod-dlk-shrd-gld.delivery_modelo_dimensional.cr_venta_cliente_dex_diario` v
  JOIN mat m USING (cod_material)
  WHERE v.periodo >= DATE '2025-05-01' AND v.periodo < DATE '2026-12-01'
    AND v.cod_sucursal IN ('0284', '0261', '0297', '0298', '0305')
    AND v.des_negocio IN ('Core', 'Value')
    AND m.categoria IN ('Aceites', 'Detergentes', 'Pastas', 'Galletas', 'Cereales')
),
agg AS (
  SELECT periodo, cod_cliente_dex, categoria, SUM(mnt_total) AS soles, SUM(num_peso_neto) AS kg
  FROM base GROUP BY 1, 2, 3
),
sku AS (
  SELECT periodo, cod_cliente_dex, categoria, COUNTIF(kg_mat > 0) AS n_sku
  FROM (SELECT periodo, cod_cliente_dex, categoria, cod_material, SUM(num_peso_neto) AS kg_mat
        FROM base GROUP BY 1, 2, 3, 4)
  GROUP BY 1, 2, 3
)
SELECT agg.*, sku.n_sku
FROM agg JOIN sku USING (periodo, cod_cliente_dex, categoria)
