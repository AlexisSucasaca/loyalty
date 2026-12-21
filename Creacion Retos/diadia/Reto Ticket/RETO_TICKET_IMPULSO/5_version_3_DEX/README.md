# Versión de solo 3 DEX

Es el flujo con que se armó el reto ticket de dic-26: **un modelo global LightGBM solo para Huancayo (MBA 0284), Minali y Rodríguez**, y el reto ticket de los clientes del Excel sobre esa línea base. **Hoy está puesta para el reto de ene-27** (`ULTIMO_CERRADO = "2026-11"`, datos a nov-26).

```
5_version_3_DEX/
├── entrada/
│   ├── base_grupos_huancayo.xlsx                  ← clientes del piloto de Huancayo (hoja Asignación); los usa el modelo
│   ├── AVANCE INDICADORES DIADIA + ADECCO.xlsx    ← clientes de Minali y Rodríguez (hoja USUARIOS); los usa el modelo
│   └── linea_base_modelo_2026_12.xlsx             ← respaldo: la línea base de dic-26 (corrida de nov-26)
├── 1_modelo/Modelo_global_LightGBM_3DEX.ipynb     ← el modelo de 3 DEX (notebook de análisis completo: backtest, XGBoost, series de tiempo, anexos)
├── 2_reto_ticket/
│   ├── 1_Base_cliente.ipynb                       ← a cada cliente del Excel (../../entrada/clientes_reto.xlsx) le pone su línea base del modelo
│   └── 2_Reto_exigencia_v6.ipynb                  ← reglas v6, las mismas del paso 3 de la carpeta
├── 3_reto_final/Reto_final.ipynb                  ← junta este ticket con el impulso de ../3_reto_impulso
└── requirements.txt                               ← los de la carpeta + xgboost (Python 3.12)
```

## Cómo sacar el reto de ene-27 (ticket de 3 DEX + impulso)

Cada notebook completo ("Ejecutar todo"), en este orden. No hay que cambiar nada: el mes ya está puesto.

| # | Notebook | Qué hace | Sale |
|---|---|---|---|
| 1 | `1_modelo/Modelo_global_LightGBM_3DEX.ipynb` | Entrena el modelo de 3 DEX y saca la línea base de ene-27. Es largo (1–2 h). Lo que se necesita queda guardado en el **Anexo G**; lo que sigue (anexos H en adelante) es análisis y se puede cortar | `1_modelo/salidas/presentacion_global_2027_01_global.xlsx` |
| 2 | `2_reto_ticket/1_Base_cliente.ipynb` | A cada cliente del Excel, su línea base del paso 1 | `2_reto_ticket/salidas/1_BASE_2027_01.xlsx` |
| 3 | `2_reto_ticket/2_Reto_exigencia_v6.ipynb` | Reglas v6 | `2_reto_ticket/salidas/3_RETO_CLIENTE_2027_01.xlsx` |
| 4 | `../3_reto_impulso/1_TimesFM_impulso.ipynb` | Impulso con TimesFM. El mes es automático: corrido en diciembre da ene-27. Si se corre en enero, poner `ULTIMO_CERRADO = "2026-11"` | `../3_reto_impulso/salidas/` |
| 5 | `../3_reto_impulso/2_Reto_exigencia_impulso.ipynb` | Reglas sobre TimesFM | `../3_reto_impulso/salidas/3_RETO_CLIENTE_TIMESFM_2027_01.xlsx` |
| 6 | `3_reto_final/Reto_final.ipynb` | Ticket + impulso. Si el impulso supera al ticket, queda en S/ 20 / 22 | `3_reto_final/salidas/RETO_FINAL_2027_01.xlsx` |

Los pasos 4 y 5 no dependen de los pasos 1 a 3: se pueden correr en paralelo.

**Para otro mes:** cambiar `ULTIMO_CERRADO` en la primera celda del paso 1 **y** del paso 2 (el mismo valor). Las fechas que antes eran fijas (foto de perfectos, ventana de `cr_segmentacion`, afinidad) ya se mueven solas. El mes **no** es automático, a diferencia de la versión de todas las DEX. Para el respaldo de dic-26 sin volver a entrenar: en el paso 2, `ULTIMO_CERRADO = "2026-10"` y `EXCEL_LINEA_BASE = "../entrada/linea_base_modelo_2026_12.xlsx"`.

## Diferencias con la versión de todas las DEX (pasos 1 a 3)

| | Esta versión (3 DEX) | Todas las DEX |
|---|---|---|
| DEX | Huancayo, Minali, Rodríguez | Todas |
| Grupo de precio | Solo bodegas (BO) | BO = MM + AB + BO, y PM con su propio modelo |
| Clientes del modelo | Los de los dos Excel de `entrada/` | Todos los de las tablas, sin archivos de entrada |
| Mes | Fijo (`ULTIMO_CERRADO`) | Automático |
| Clientes sin línea base del modelo | Base óptima 20/30/50 | Base adaptada a sus meses de vida |
| Tablas del sandbox | `reto_glb_*` (modelo) y `reto_lbc_*` (base) | `lb_glb_*` y `reto_lbc_*` |

- Las dos versiones escriben `reto_lbc_clientes` y `reto_lbc_clientes_dex` en el sandbox. Se pisan, pero solo tienen códigos y cada notebook las vuelve a subir.
- **Perfectos:** el modelo los toma de la foto de `cr_cliente_dex_historico` del último mes cerrado (como el impulso). En la corrida de dic-26 era la foto de sep-26.
- Los notebooks van sin salidas. El modelo no se volvió a probar con datos reales en esta carpeta: es el notebook de la corrida de nov-26 con las rutas de los Excel y las fechas movidas.
