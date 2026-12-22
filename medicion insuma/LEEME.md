<!-- Generado por orquestador/html_a_md.py desde LEEME.html: no editar a mano -->
<sub>Versión para GitHub de <code>LEEME.html</code> (sin colores). Con formato completo: abrir el .html desde la carpeta de OneDrive.</sub>

<div class="nav"><a href="../README.md">← Portal de Loyalty</a></div><h1>Medición: exclusión del descuento digital Insuma</h1><p class="sub">Corrida mensual acción vs control.</p>
<p class="legend muted">Nivel de automatización: <span class="badge b-auto">Automático</span> corre solo, no se toca · <span class="badge b-param">Cambiar 1–2 parámetros</span> se cambia el mes u otro parámetro y se corre · <span class="badge b-man">Manual / revisar</span> hay valores fijos o pasos a mano · <span class="badge b-hist">Análisis puntual</span> análisis de una vez · <span class="badge b-hist">Histórico: no se corre</span></p>
<div class="lead">Mide qué pasó con las compras de los clientes a los que <b>se les desconectó el descuento digital de Insuma en mayo 2026</b>
(grupo acción, 443 clientes) frente a clientes parecidos que siguieron con el descuento (control). Brecha (pp) = venta mes/baseline de la acción −
la del control; baseline = promedio dic-25 a may-26. Se corre <b>una vez al mes</b>, cuando cierra el mes anterior (acordado: el viernes).</div>
<div class="nb"><h3>Exclusión descuento digital Insuma<span class="badge b-param">Cambiar 1–2 parámetros</span></h3><div class="path">exclusion_insuma_baseline_nov26_sandbox (1).ipynb</div>
<dl><dt>Qué hace</dt><dd>Todo el cálculo: cohortes por grupo (Global, Salsas, Aceites), emparejamiento 3 controles por acción, brechas por vista A (misma DEX) y B (con Medina 0302 y Minali 0286), IC 95%, DiD, embudo y balance. Reescribe la hoja Resumen con <code>crear_resumen_pivots.py</code>.</dd><dt>Entradas</dt><dd><code>inputs/EXCLUSIÓN DTO DIGITAL INSUMA PUNTOS 1.xlsx</code> · BigQuery: <code>cr_venta_cliente_dex_diario</code>, <code>cr_cliente_dex</code>, <code>cr_cliente_alicorp</code>, <code>s4_material_fert_hawa</code> (con caché en <code>cache/</code>).</dd><dt>Salidas</dt><dd><code>outputs/resultado_brechas_baseline_hasta_AAAAMM.xlsx</code> y <code>outputs/base_calculo_brechas_baseline_hasta_AAAAMM.xlsx</code> (la que se comparte).</dd>
<dt>Qué está automatizado</dt><dd>Pares acción–control <b>congelados</b> de <code>referencia/corrida_202609</code> (no cambian mes a mes), caché de BigQuery, validación de que los meses ya reportados no cambian.</dd><dt>Qué cambiar</dt><dd>Cada mes subir un mes en <b><code>MES_CIERRE</code></b> (hoy <code>"2026-11"</code>) y <b><code>MES_CIERRE_ANTERIOR</code></b> (hoy <code>"2026-10"</code>). Próxima corrida (cierre de diciembre): <code>"2026-12"</code> y <code>"2026-11"</code>.</dd></dl></div><div class="nb"><h3>Hoja Resumen (tablas dinámicas)<span class="badge b-auto">Automático</span></h3><div class="path">crear_resumen_pivots.py</div>
<dl><dt>Qué hace</dt><dd>Arma la hoja <code>Resumen</code> del Excel base.</dd><dt>Entradas</dt><dd>El Excel base.</dd><dt>Salidas</dt><dd>La hoja Resumen.</dd>
<dt>Qué está automatizado</dt><dd>Lo llama el notebook.</dd><dt>Qué cambiar</dt><dd>Nada.</dd></dl></div>
<h2>Revisar en cada corrida</h2>
<ol><li><b>Guardar y cerrar todos los Excel antes</b>: la última celda ejecuta <code>taskkill /F /IM EXCEL.EXE</code> y los cierra sin preguntar.</li>
<li>Sección 1: que no salga el AVISO de mes incompleto.</li>
<li>Sección 4.1: “Se usan los PARES ANTERIORES (congelados)”.</li>
<li>Sección 6.1: “OK: los meses ya reportados no cambian”.</li></ol>
<div class="box info"><h3>No lo genera el notebook</h3>El PPT <code>resumen_exclusion_insuma_hasta_AAAAMM.pptx</code> se actualiza a mano a partir del del mes anterior.</div>
<div class="box warn"><h3>Cuidados</h3><code>referencia/corrida_202609</code> no se borra (son los pares congelados). No usar Aceites PA (1 solo cliente acción).</div>
<p class="muted">Detalle completo en <code>README.md</code> de esta carpeta.</p>
<footer>Generado el 21/12/2026 a partir del código de los notebooks (no de sus resultados). Si cambias un notebook, actualiza esta página.</footer>
