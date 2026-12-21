
SELECT DATE_TRUNC(v.periodo, MONTH) AS periodo, v.cod_cliente_dex,
       COUNT(DISTINCT IF(v.tip_venta = 'Venta', v.id_pedido_venta, NULL)) AS n_ped
FROM `acpe-prod-dlk-shrd-gld.delivery_modelo_dimensional.cr_venta_cliente_dex_diario` v
WHERE v.periodo >= DATE '2026-05-01' AND v.periodo < DATE '2026-12-01' AND v.cod_sucursal IN ('0284', '0261', '0297', '0298', '0305')
GROUP BY 1, 2
