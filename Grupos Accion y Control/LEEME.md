<!-- Generado por orquestador/html_a_md.py desde LEEME.html: no editar a mano -->
<sub>Versión para GitHub de <code>LEEME.html</code> (sin colores). Con formato completo: abrir el .html desde la carpeta de OneDrive.</sub>

<div class="nav"><a href="../README.md">← Portal de Loyalty</a></div><h1>Grupos acción y control</h1><p class="sub">Impacto de Día a Día en MBA Huancayo.</p>
<p class="legend muted">Nivel de automatización: <span class="badge b-auto">Automático</span> corre solo, no se toca · <span class="badge b-param">Cambiar 1–2 parámetros</span> se cambia el mes u otro parámetro y se corre · <span class="badge b-man">Manual / revisar</span> hay valores fijos o pasos a mano · <span class="badge b-hist">Análisis puntual</span> análisis de una vez · <span class="badge b-hist">Histórico: no se corre</span></p>
<div class="lead">Grupos <b>acción vs control</b> para medir el impacto de tener Día a Día en <b>MBA Huancayo (0284)</b>: acción = bodegas (BO) de MBA en la plantilla
Cliente-Perfecto de noviembre; control = BO de DEX del sur sin Día a Día en 3 escenarios (<b>DEXSUR</b> Cusco 0261 + Sicuani 0305, <b>MADEX</b> Tacna 0297 + Ilo 0298, <b>AMBAS</b>).
Emparejamiento con may–oct 2026; medición <b>noviembre 2026</b>. Es un análisis por etapas, no una corrida mensual. <code>insuma/</code> está vacía.</div>
<div class="box warn"><h3>Hay dos versiones del diseño y falta decidir la oficial</h3>
<ul><li><b>Original</b> (notebooks sin sufijo, salidas en <code>outputs/</code>): elegibles con compra ≥ 4 de 6 meses (categorías).</li>
<li><b><code>_frec2a6</code></b> (11/12, salidas en <code>outputs/frec_2a6/</code>): elegibles con 2 a 6 meses de compra y emparejados por la misma frecuencia. Con esta versión se armó la PPT <code>presentacion_equipo_comercial_diadia_huancayo_frec2a6*.pptx</code>.</li></ul>
El <code>README.md</code> de la carpeta todavía no menciona la versión <code>_frec2a6</code> ni <code>build_ppt_diadia_huancayo_frec2a6.py</code>.</div>
<h2>Orden de los notebooks</h2>
<p>Cada uno lee lo que deja el anterior en <code>outputs/</code> (o <code>outputs/frec_2a6/</code>). Los de la versión <code>_frec2a6</code> tienen el mismo papel.</p>
<table><tr><th>#</th><th>Notebook (y su variante _frec2a6)</th><th>Qué hace</th><th>Salida</th></tr>
<tr><td>1</td><td><code>matching_accion_control_diadia_huancayo</code></td><td>Primera versión: total con un solo control. <b>Obsoleto</b> frente al de escenarios.</td><td><code>grupos_accion_control_diadia_huancayo_*.xlsx</code></td></tr>
<tr><td>2</td><td><code>…_escenarios</code> · <code>…_escenarios_frec2a6</code></td><td>3 controles × total + 5 categorías (Aceites, Detergentes, Pastas, Galletas, Cereales): embudo, n mínimo, pares.</td><td><code>escenarios_n_minimo_paralelismo_diadia_huancayo.xlsx</code></td></tr>
<tr><td>3</td><td><code>…_escenarios_comparabilidad</code></td><td>4 pruebas de equivalencia: ¿acción y control son comparables en may–oct?</td><td><code>comparabilidad_ventana_diadia_huancayo.xlsx</code></td></tr>
<tr><td>4</td><td><code>…_iteracion_comparabilidad</code> · <code>…_frec2a6</code></td><td>Itera el emparejamiento (precio/kg, meses, volatilidad, SKU) hasta lograr grupos comparables y elige uno por control.</td><td><code>comparables_diadia_huancayo.xlsx</code> (hoja <code>pares</code>)</td></tr>
<tr><td>5</td><td><code>…_medibilidad</code> · <code>…_frec2a6</code></td><td>Mínimo de clientes por alcance y segmento (margen 5–10 %) y dónde sí se puede medir. Sin BigQuery.</td><td><code>medibilidad_minimo_clientes_diadia_huancayo.xlsx</code></td></tr>
<tr><td>6</td><td><code>…_escenarios_medicion_nov</code> · <code>…_frec2a6</code></td><td>Mide noviembre sobre los pares ya armados (no re-empareja): brecha, IC 95 % bootstrap, ANCOVA, banda de ruido.</td><td><code>medicion_escenarios_nov_diadia_huancayo_nov26_cierre.xlsx</code></td></tr>
<tr><td>—</td><td><code>build_ppt_diadia_huancayo_frec2a6.py</code></td><td>Arma la PPT del equipo comercial leyendo <code>outputs/frec_2a6/</code>. Uso: <code>python build_ppt_diadia_huancayo_frec2a6.py &lt;carpeta&gt; &lt;salida.pptx&gt;</code> (el Python 3.14 tiene python-pptx).</td><td><code>presentacion_equipo_comercial_*_frec2a6*.pptx</code></td></tr>
<tr><td>—</td><td><code>matching_accion_control_cunza (1)</code></td><td>Ejercicio aparte (clientes “cunza”); su input <code>clientes_cunza.xlsx</code> no está en la carpeta.</td><td>—</td></tr></table>
<h2>Qué está automatizado y qué cambiar</h2>
<table><tr><th>Tema</th><th>Cómo está</th></tr>
<tr><td>Último mes cerrado</td><td><span class="badge b-auto">Automático</span> <code>ULTIMO_CERRADO = hoy − 1 mes</code>.</td></tr>
<tr><td>Ventana de emparejamiento y mes medido</td><td><span class="badge b-man">Fijo</span> <code>BASELINE = may–oct 2026</code>, <code>MES_MEDICION = "2026-11"</code>, <code>SEG_PERIODO</code> y <code>PERIODO_INDEP = "2026-10-01"</code>. Para medir otro mes hay que cambiarlos (y decidir si se re-empareja).</td></tr>
<tr><td>Medición parcial</td><td><code>MEDIR_PARCIAL</code>: <code>True</code> mide el mes a la fecha (días 1..D); en el de medición _frec2a6 está en <code>True</code>, se apaga solo cuando el mes ya cerró.</td></tr>
<tr><td>BigQuery</td><td>Caché en <code>cache/</code> (parquet con hash de la query); <code>FORCE_REFRESH = True</code> para volver a bajar.</td></tr>
<tr><td>Inputs</td><td><code>base hyco alexis.xlsx</code> (~60 MB, tarda en abrir/sincronizar), <code>base_grupos_huancayo.xlsx</code> (estratos B1/B2/B3, solo para zoom), plantilla Cliente-Perfecto nov (universo acción).</td></tr></table>
<p class="muted">Otras carpetas: <code>sql/</code> (queries por cierre), <code>legacy/</code> (material que ya no se usa; ver <code>legacy/LEEME.txt</code>). Presentaciones: <code>presentacion_comparabilidad_diadia_huancayo.html</code> y las <code>presentacion_equipo_comercial_*.pptx</code>.</p>
<p class="muted">La medición de la exclusión del descuento Insuma está en <a href="../medicion%20insuma/LEEME.md">medicion insuma</a>.</p>
<footer>Generado el 21/12/2026 a partir del código de los notebooks (no de sus resultados). Si cambias un notebook, actualiza esta página.</footer>
