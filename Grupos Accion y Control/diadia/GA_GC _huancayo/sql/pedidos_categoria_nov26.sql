
WITH mat AS (
  SELECT cod_material_historico AS cod_material, ANY_VALUE(des_categoria) AS categoria
  FROM `acpe-prod-dlk-shrd-gld.delivery_modelo_dimensional.cr_material` GROUP BY 1
)
SELECT DATE_TRUNC(v.periodo, MONTH) AS periodo, v.cod_cliente_dex, m.categoria,
       COUNT(DISTINCT IF(v.tip_venta = 'Venta', v.id_pedido_venta, NULL)) AS n_ped
FROM `acpe-prod-dlk-shrd-gld.delivery_modelo_dimensional.cr_venta_cliente_dex_diario` v JOIN mat m USING (cod_material)
WHERE v.periodo >= DATE '2026-05-01' AND v.periodo < DATE '2026-12-01' AND v.cod_sucursal IN ('0284', '0261', '0297', '0298', '0305')
  AND v.des_negocio IN ('Core', 'Value') AND m.categoria IN ('Aceites', 'Detergentes', 'Pastas', 'Galletas', 'Cereales')
GROUP BY 1, 2, 3
