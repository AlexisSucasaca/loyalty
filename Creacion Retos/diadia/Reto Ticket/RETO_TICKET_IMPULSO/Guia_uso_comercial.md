<!-- Generado por orquestador/html_a_md.py desde Guia_uso_comercial.html: no editar a mano -->
<sub>Versión para GitHub de <code>Guia_uso_comercial.html</code> (sin colores). Con formato completo: abrir el .html desde la carpeta de OneDrive.</sub>

<div class="pagina">
<header>
<h1>Reto ticket e impulso: cómo se corre cada mes</h1>
<p>Guía simple de la carpeta <code>RETO_TICKET_IMPULSO</code>: qué hace cada paso, qué cambias tú, qué no se toca y qué ya está automatizado.</p>
</header>
<section>
<h2>En corto</h2>
<div class="resumen">
<div class="tarjeta">
<div class="grande">1 Excel de entrada</div>
La lista de clientes del reto. Es lo único que cambias cada mes, y solo si cambian los clientes.
</div>
<div class="tarjeta">
<div class="grande">6 notebooks, en orden</div>
Se corre cada uno completo, de arriba abajo, sin editar nada. El mes y los cálculos se ajustan solos.
</div>
<div class="tarjeta">
<div class="grande">1 Excel final</div>
<code>RETO_FINAL_&lt;mes&gt;.xlsx</code>: una fila por cliente con <b>ticket</b> escala 1 y 2 e <b>impulso</b> escala 1 y 2.
</div>
</div>
</section>
<section>
<h2>Antes de empezar (una sola vez)</h2>
<table>
<tr><th>Qué</th><th>Cómo</th></tr>
<tr><td>Python 3.12 con las librerías</td><td>En una terminal, dentro de la carpeta: <code>pip install -r requirements.txt</code></td></tr>
<tr><td>Acceso a BigQuery</td><td>Permiso de lectura a las tablas comerciales y de escritura al sandbox. Si es la primera vez en esa computadora: <code>gcloud auth application-default login</code></td></tr>
<tr><td>Abrir los notebooks</td><td>Con Jupyter o VS Code, <b>abriendo cada notebook desde su propia carpeta</b>: las rutas son relativas a ella</td></tr>
</table>
<p class="nota" style="margin-top:10px"><b>Correr un notebook</b> = abrirlo y usar <b>"Ejecutar todo"</b> (<i>Run All</i>). Se espera a que termine la última celda. Si algo falla, el notebook se detiene con un mensaje (ver <a href="#errores">Si un notebook se detiene</a>).</p>
</section>
<section>
<h2>El mes es automático</h2>
<p>No hay que decirle a los notebooks para qué mes es el reto. Toman <b>el mes anterior al de hoy</b> como último mes con datos y arman el reto <b>dos meses adelante</b>:</p>
<div class="linea-tiempo">
<div class="mes datos"><b>Noviembre</b><span>último mes con datos (cerrado)</span></div>
<div class="mes hoy"><b>Diciembre</b><span>hoy: se corren los notebooks</span></div>
<div class="mes reto"><b>Enero</b><span>mes del reto</span></div>
</div>
<p>Se deja un mes de margen porque el reto debe estar listo antes de que empiece su mes.</p>
<div class="aviso"><b>Si el mes anterior todavía no está cargado,</b> los pasos 1 y 4 se detienen y avisan: <i>"… todavía no está completo en: …"</i>. No hay que arreglar nada: se espera a que se cargue la venta y se vuelve a correr.</div>
<p class="nota" style="margin-top:12px">Para rehacer un mes pasado (por ejemplo, el reto de diciembre con datos a octubre), se escribe <code>ULTIMO_CERRADO = "2026-10"</code> en la primera celda del paso 1 <b>y</b> del paso 4. Es el único caso en que se toca el mes.</p>
</section>
<section>
<h2>Los 6 pasos</h2>
<p class="nota">Los pasos 4 y 5 (impulso) no dependen de los pasos 1 a 3: se pueden correr antes o al mismo tiempo. El paso 6 necesita los dos.</p>
<div class="pasos">
<div class="paso">
<div class="num">1</div>
<div>
<h3>Línea base de todos los clientes <small>· 1_linea_base / Modelo_global_LightGBM_produccion</small></h3>
<p>Estima cuánto va a comprar cada cliente en el mes del reto si no hubiera reto: su <b>línea base</b>. Se hace para <b>todas las DEX</b>, no solo las del reto.</p>
<p>Usa un modelo (LightGBM) que parte de los promedios de compra del cliente y los corrige con lo que aprendió del historial: estacionalidad, categorías, promociones y segmento. Antes de entregar, se prueba en los últimos 6 meses contra la venta real y contra el promedio de 3 meses.</p>
<p><span class="etiqueta">Lee y escribe en BigQuery</span><span class="etiqueta">Es el más largo</span><span class="etiqueta">Deja una alerta si el modelo empeora</span></p>
</div>
</div>
<div class="paso">
<div class="num">2</div>
<div>
<h3>Línea base de los clientes del Excel <small>· 2_reto_ticket / 1_Base_cliente</small></h3>
<p>Toma a cada cliente del Excel y le pone <b>su línea base del paso 1</b>, en la DEX donde compra. Agrega su segmento, su boca de salida, si es perfecto y si es estable o no.</p>
<p><span class="etiqueta">Solo lee BigQuery</span><span class="etiqueta">No entrena nada</span></p>
</div>
</div>
<div class="paso">
<div class="num">3</div>
<div>
<h3>Reto ticket <small>· 2_reto_ticket / 2_Reto_exigencia_v6</small></h3>
<p>Convierte la línea base en las <b>escalas 1 y 2</b> con las reglas de exigencia v6. Más abajo se explica cómo.</p>
<p><span class="etiqueta">No usa BigQuery</span><span class="etiqueta">Sale: 3_RETO_CLIENTE_&lt;mes&gt;.xlsx</span></p>
</div>
</div>
<div class="paso impulso">
<div class="num">4</div>
<div>
<h3>Pronóstico de impulso <small>· 3_reto_impulso / 1_TimesFM_impulso</small></h3>
<p>Arma la venta mensual de <b>impulso</b> de cada cliente del Excel (Cereales, Galletas e Inka Chips) y pide a <b>TimesFM</b>, un modelo de series de tiempo de Google que corre en BigQuery, el pronóstico del mes del reto. Igual que hoy, solo cubre las 3 DEX del reto: Huancayo, Minali y Rodríguez.</p>
<p><span class="etiqueta">Lee BigQuery y usa TimesFM</span></p>
</div>
</div>
<div class="paso impulso">
<div class="num">5</div>
<div>
<h3>Reto impulso <small>· 3_reto_impulso / 2_Reto_exigencia_impulso</small></h3>
<p>Aplica las mismas reglas v6 al pronóstico de impulso.</p>
<p><span class="etiqueta">No usa BigQuery</span><span class="etiqueta">Sale: 3_RETO_CLIENTE_TIMESFM_&lt;mes&gt;.xlsx</span></p>
</div>
</div>
<div class="paso final">
<div class="num">6</div>
<div>
<h3>Reto final <small>· 4_reto_final / Reto_final</small></h3>
<p>Junta ticket e impulso en un solo Excel, en el mismo orden del Excel de entrada. Si el impulso de un cliente pide <b>más que su ticket</b> en alguna escala, su impulso baja a S/ 20 / 22.</p>
<p><span class="etiqueta">No usa BigQuery</span><span class="etiqueta">Sale: RETO_FINAL_&lt;mes&gt;.xlsx</span></p>
</div>
</div>
</div>
</section>
<section>
<h2>Qué cambias, qué no y qué hace solo</h2>
<div class="tres">
<div class="col cambias">
<h3>✔ Lo que cambias tú</h3>
<ul>
<li><b>La lista de clientes:</b> se reemplaza <code>entrada/clientes_reto.xlsx</code> por la nueva, con el mismo formato: hoja <code>Carga</code> y columna <code>Código de cliente</code> en la 2.ª fila. Los códigos van solo con números.</li>
<li><b>La exigencia del ticket, solo si comercial lo decide:</b> el % total y su reparto por segmento, en el paso 3.</li>
<li><b>Los mínimos:</b> S/ 20 / 22 del ticket (paso 3), del impulso (paso 5) y el del impulso cuando supera al ticket (paso 6).</li>
<li><b>El mes,</b> solo para rehacer un mes pasado (ver arriba).</li>
<li>El detalle de cada parámetro está en <a href="#cambiar">Qué cambiar en cada notebook</a>.</li>
</ul>
</div>
<div class="col notocar">
<h3>✖ Lo que no se toca</h3>
<ul>
<li><b>Las celdas que no son la primera.</b> Tienen las consultas y los cálculos.</li>
<li><b>Los nombres de los archivos</b> en las carpetas <code>salidas</code>. Cada paso busca por nombre lo que dejó el anterior.</li>
<li><b>Las tablas y el dataset de BigQuery,</b> salvo que analítica o MLOps pidan otro.</li>
<li><b>Los parámetros del modelo</b> del paso 1: árboles, umbrales y meses de prueba.</li>
<li><b>Las reglas del impulso</b> (bandas y límites) en <code>reglas_v6_timesfm.py</code>, y lo optimista del pronóstico (<code>CONF_P60</code>, <code>CONF_P70</code>) en el paso 4. Solo analítica.</li>
<li><b>El orden de los pasos</b> y la estructura de la carpeta: las rutas son relativas.</li>
</ul>
</div>
<div class="col solo">
<h3>⚙ Lo que ya está automatizado</h3>
<ul>
<li>El <b>mes</b> del reto y el chequeo de que el mes esté cargado.</li>
<li>Las <b>variables</b> del modelo y los <b>pesos de los promedios</b>: se vuelven a elegir en cada corrida.</li>
<li>La <b>DEX</b> de cada cliente, si es <b>estable</b> y si es <b>perfecto</b> (con la foto del último mes cerrado).</li>
<li>La línea base de <b>clientes nuevos</b> o con poca historia.</li>
<li>El <b>reto mínimo</b> para quien no tiene venta.</li>
<li>La <b>calibración</b> del total y los <b>límites</b> en soles.</li>
<li>La regla <b>impulso ≤ ticket</b>.</li>
<li>Los <b>chequeos</b>: mismos clientes y mismo mes en ticket e impulso, y que nadie quede sin reto.</li>
</ul>
</div>
</div>
</section>
<section id="cambiar">
<h2>Qué cambiar en cada notebook</h2>
<p><b>Solo se cambia la primera celda de código</b> de cada notebook, la de parámetros. Todo lo demás se deja igual. En un mes normal <b>no se cambia ningún parámetro</b>: solo se reemplaza el Excel de clientes y se corre todo.</p>
<div class="aviso" style="margin-top:0">
<b>Cómo cambiar un valor:</b> se edita solo lo que está a la derecha del <code>=</code>, se guarda y se usa "Ejecutar todo".
<ul style="margin:6px 0 0;padding-left:18px">
<li>Los textos van entre comillas: <code>"2026-10"</code>. <code>None</code> va sin comillas y significa "automático".</li>
<li>Los % van como decimal, con punto: <code>0.095</code> = 9.5%. Los soles, igual: <code>20.0</code>.</li>
<li>No se borran las comas, las llaves <code>{ }</code> ni los corchetes <code>[ ]</code>. Lo que va después de <code>#</code> es un comentario y no cambia nada.</li>
<li>Si se cambió algo solo para una corrida (por ejemplo, el mes), hay que dejarlo como estaba al terminar.</li>
</ul>
</div>
<h3 style="margin-top:20px">Paso 1 · Línea base <span class="nota">(1_linea_base / Modelo_global_LightGBM_produccion)</span></h3>
<table>
<tr><th>Parámetro</th><th>Valor normal</th><th>Cuándo se cambia</th><th>Ejemplo</th></tr>
<tr><td><code>ULTIMO_CERRADO</code></td><td><code>None</code> (automático)</td><td>Solo para rehacer un mes pasado. Va junto con el mismo cambio en el paso 4</td><td><code>ULTIMO_CERRADO = "2026-10"</code> → reto de dic-26</td></tr>
<tr><td><code>DEX_INCLUIR</code></td><td><code>None</code> (todas las DEX)</td><td>Para una prueba rápida con pocas DEX. No sirve para el reto: deja fuera a los clientes de las demás DEX</td><td><code>DEX_INCLUIR = ["D911-0284"]</code></td></tr>
<tr><td><code>TABLA_DS</code>, <code>PREFIJO</code></td><td>Sandbox, <code>"lb_glb_"</code></td><td>Solo si analítica o MLOps indican otro dataset</td><td>—</td></tr>
<tr><td>Todo lo demás</td><td colspan="3">No se toca: son los parámetros del modelo y de la prueba</td></tr>
</table>
<h3 style="margin-top:20px">Paso 2 · Línea base de los clientes del Excel <span class="nota">(2_reto_ticket / 1_Base_cliente)</span></h3>
<table>
<tr><th>Parámetro</th><th>Valor normal</th><th>Cuándo se cambia</th><th>Ejemplo</th></tr>
<tr><td><code>EXCEL_CLIENTES</code></td><td><code>"../entrada/clientes_reto.xlsx"</code></td><td>Casi nunca: se reemplaza el archivo, no la ruta</td><td>—</td></tr>
<tr><td><code>HOJA_CLIENTES</code>, <code>FILA_TITULOS</code>, <code>COL_CODIGO</code></td><td><code>"Carga"</code>, <code>1</code>, <code>"Código de cliente"</code></td><td>Solo si cambia la plantilla del Excel. <code>FILA_TITULOS</code> cuenta desde 0: <code>1</code> es la 2.ª fila</td><td>Títulos en la 1.ª fila: <code>FILA_TITULOS = 0</code></td></tr>
<tr><td><code>NOMBRE_DEX</code></td><td>Huancayo, Minali y Rodríguez</td><td>Para que otra DEX salga con su nombre en los Excel y no con su código</td><td>Agregar <code>"D100-0001": "Nombre"</code> dentro de las llaves</td></tr>
<tr><td><code>PERIODO_PERFECTOS</code></td><td><code>None</code> (el último mes cerrado)</td><td>Para usar otra foto de clientes perfectos</td><td><code>PERIODO_PERFECTOS = "2026-09"</code></td></tr>
<tr><td><code>TAG_LINEA_BASE</code></td><td><code>None</code> (la última corrida del paso 1)</td><td>Para usar una corrida anterior del paso 1</td><td><code>TAG_LINEA_BASE = "2027_01"</code></td></tr>
</table>
<h3 style="margin-top:20px">Paso 3 · Reto ticket <span class="nota">(2_reto_ticket / 2_Reto_exigencia_v6)</span></h3>
<div class="aviso" style="margin-top:0"><b>Importante: hay dos perillas distintas.</b> El <b>total</b> que se exige lo fija <code>CREC_ESCALA</code>. <code>CREC_SEG</code> solo decide <b>cómo se reparte</b> entre segmentos: después, el notebook mueve todos los % por igual (la "calibración") para volver al total de <code>CREC_ESCALA</code>. Por eso, si se suben todos los % de <code>CREC_SEG</code>, el total no cambia. Para exigir más o menos a todos, se cambia <code>CREC_ESCALA</code>.</div>
<table>
<tr><th>Parámetro</th><th>Valor normal</th><th>Qué hace</th><th>Ejemplo</th></tr>
<tr><td><code>CREC_ESCALA</code></td><td><code>{1: 0.09, 2: 0.27}</code></td><td><b>Exigencia total:</b> en promedio, +9% sobre la línea base en la escala 1 y +27% en la escala 2</td><td>Exigir algo más: <code>{1: 0.10, 2: 0.30}</code></td></tr>
<tr><td><code>CREC_SEG</code></td><td>Escala 1 / 2: Oro+ 6.5% / 21% · Oro 8% / 25% · Plata 9.5% / 29% · Bronce 11% / 33%</td><td><b>Reparto entre segmentos:</b> quién aporta más del total. Hoy exige más a Bronce que a Oro+</td><td>Más diferencia entre segmentos: <code>"4 Bronce": {1: 0.12, 2: 0.35},</code></td></tr>
<tr><td><code>META_SEG</code>, <code>ANCHO_BANDA</code></td><td>Oro+ 6% / 14% … Bronce 10.5% / 26%; ancho ±3% / ±5%</td><td>La <b>banda de seguridad</b>: cuánto por encima de su promedio de 3 meses puede quedar el reto de cada segmento</td><td>Cambiarlo con analítica</td></tr>
<tr><td><code>RETO_MINIMO</code></td><td><code>{1: 20.0, 2: 22.0}</code></td><td>Ningún cliente queda con un reto menor (en soles)</td><td><code>{1: 25.0, 2: 28.0}</code></td></tr>
<tr><td><code>DECIMALES_FINAL</code></td><td><code>0</code></td><td>Decimales de las escalas en el Excel final (0 = soles enteros)</td><td><code>2</code></td></tr>
<tr><td>Todo lo demás</td><td colspan="3">Límites en soles, volatilidad y calibración: no se tocan sin analítica</td></tr>
</table>
<h3 style="margin-top:20px">Paso 4 · Pronóstico de impulso <span class="nota">(3_reto_impulso / 1_TimesFM_impulso)</span></h3>
<table>
<tr><th>Parámetro</th><th>Valor normal</th><th>Cuándo se cambia</th><th>Ejemplo</th></tr>
<tr><td><code>ULTIMO_CERRADO</code></td><td><code>None</code> (automático)</td><td>Solo para rehacer un mes pasado; el mismo valor que en el paso 1</td><td><code>ULTIMO_CERRADO = "2026-10"</code></td></tr>
<tr><td><code>DEX_RETO</code></td><td>Huancayo, Minali y Rodríguez</td><td>Si el impulso se extiende a otra DEX</td><td>Agregar <code>"Nombre": ("D100", "0001"),</code></td></tr>
<tr><td><code>GRUPOS</code>, <code>CONF_P60</code>, <code>CONF_P70</code></td><td colspan="3">No se tocan: qué productos son impulso y qué tan optimista es el pronóstico. Solo con analítica</td></tr>
</table>
<h3 style="margin-top:20px">Paso 5 · Reto impulso <span class="nota">(3_reto_impulso / 2_Reto_exigencia_impulso)</span></h3>
<table>
<tr><th>Parámetro</th><th>Valor normal</th><th>Qué hace</th><th>Ejemplo</th></tr>
<tr><td><code>RETO_MINIMO</code></td><td><code>{1: 20.0, 2: 22.0}</code></td><td>Mínimo del reto impulso, en soles</td><td><code>{1: 15.0, 2: 18.0}</code></td></tr>
<tr><td><code>DECIMALES_FINAL</code></td><td><code>0</code></td><td>Decimales de las escalas (0 = soles enteros)</td><td><code>2</code></td></tr>
</table>
<h3 style="margin-top:20px">Paso 6 · Reto final <span class="nota">(4_reto_final / Reto_final)</span></h3>
<table>
<tr><th>Parámetro</th><th>Valor normal</th><th>Qué hace</th><th>Ejemplo</th></tr>
<tr><td><code>MINIMO_IMPULSO</code></td><td><code>{1: 20, 2: 22}</code></td><td>Valor al que baja el impulso cuando pide más que el ticket</td><td><code>{1: 15, 2: 18}</code></td></tr>
<tr><td><code>TAG</code></td><td><code>None</code> (el mes más reciente)</td><td>Para juntar un mes anterior</td><td><code>TAG = "2026_12"</code></td></tr>
</table>
</section>
<section>
<h2>Cómo se arma el reto de un cliente</h2>
<h3>Ticket</h3>
<div class="cadena">
<div class="eslabon"><b>1. Línea base</b>Lo que compraría sin reto (paso 1)</div><div class="flecha">→</div>
<div class="eslabon"><b>2. % por segmento</b>Se suma un % que sube de Oro+ a Bronce</div><div class="flecha">→</div>
<div class="eslabon"><b>3. Banda de seguridad</b>Ni muy cerca ni muy lejos de su promedio de 3 meses</div><div class="flecha">→</div>
<div class="eslabon"><b>4. Límite en soles</b>Por grilla y boca de salida</div><div class="flecha">→</div>
<div class="eslabon"><b>5. Mínimo</b>S/ 20 escala 1 · S/ 22 escala 2</div>
</div>
<p>Además, el total de todos los retos se <b>calibra</b> para que la exigencia por segmento no pida, en conjunto, más ni menos que una regla pareja para todos.</p>
<table>
<tr><th>Cliente</th><th>De dónde sale su línea base</th></tr>
<tr><td>Con 12 meses o más de historia y compra reciente</td><td>El modelo LightGBM</td></tr>
<tr><td>Nuevo o con poca historia</td><td>Un promedio ponderado de sus meses de compra, adaptado a los meses que tiene</td></tr>
<tr><td>Fuera del modelo (otro grupo de precio)</td><td>El mismo promedio ponderado, con los pesos de la corrida</td></tr>
<tr><td>Sin compra en ninguna DEX</td><td>No tiene: recibe el reto mínimo S/ 20 / 22</td></tr>
</table>
<div class="ejemplo"><b>Ejemplo ilustrativo:</b> una bodega Plata con línea base de S/ 500. Con el % de Plata, la escala 1 queda cerca de S/ 548 (+9.5%) y la escala 2 cerca de S/ 645 (+29%). Después, la banda, el límite en soles y la calibración pueden subirla o bajarla un poco. Las cifras reales salen en el Excel del paso 3.</div>
<h3 style="margin-top:20px">Impulso</h3>
<p>Es la misma idea, pero parte del <b>pronóstico de TimesFM</b>: la escala 1 sale de un pronóstico algo optimista y la escala 2 de uno más optimista. Después pasa por las mismas bandas, límites y mínimo. Al final, si pide más que el ticket, baja a S/ 20 / 22.</p>
<p class="nota">Impulso = categoría Cereales o Galletas, o marca Inka Chips.</p>
</section>
<section id="errores">
<h2>Si un notebook se detiene</h2>
<p class="nota">Los notebooks están hechos para detenerse con un mensaje claro antes de dejar un reto equivocado.</p>
<table>
<tr><th>Mensaje (en resumen)</th><th>Qué significa</th><th>Qué hacer</th></tr>
<tr><td><i>"… todavía no está completo en …"</i></td><td>El mes anterior aún no está cargado en las tablas de venta. Lo revisan el paso 1 y el paso 4</td><td>Esperar la carga y volver a correr el paso que se detuvo</td></tr>
<tr><td><i>"No hay ninguna corrida en …"</i></td><td>Se corrió el paso 2 antes del 1</td><td>Correr primero el paso 1</td></tr>
<tr><td><i>"No encuentro la columna 'Código de cliente'"</i></td><td>El Excel de clientes no tiene el formato de la plantilla</td><td>Hoja <code>Carga</code>, títulos en la 2.ª fila</td></tr>
<tr><td><i>"Hay códigos con formato raro"</i></td><td>Hay códigos con letras, espacios o símbolos</td><td>Corregirlos en el Excel: solo números</td></tr>
<tr><td><i>"No hay reto impulso de &lt;mes&gt;"</i></td><td>Ticket e impulso son de meses distintos</td><td>Correr los pasos 4 y 5 para el mismo mes</td></tr>
<tr><td><i>"… clientes del ticket no tienen reto impulso"</i></td><td>Ticket e impulso se corrieron con Excel distintos</td><td>Volver a correr con el mismo Excel</td></tr>
<tr><td>El paso 1 termina con <b>ALERTA</b></td><td>No es un error: el modelo se equivocó más que en la corrida anterior, o no le ganó al promedio de 3 meses</td><td>La línea base se genera igual. Avisar a analítica antes de enviar el reto. El detalle está en <code>alerta_&lt;mes&gt;.html</code></td></tr>
</table>
</section>
<section>
<h2>Qué se entrega</h2>
<table>
<tr><th>Archivo</th><th>Para qué</th></tr>
<tr><td><code>4_reto_final/salidas/RETO_FINAL_&lt;mes&gt;.xlsx</code> · hoja <b>Reto</b></td><td><b>El reto a cargar:</b> código, ticket escala 1 y 2, impulso escala 1 y 2</td></tr>
<tr><td>La misma, hoja <b>Impulso ajustado</b></td><td>Los clientes cuyo impulso bajó a S/ 20 / 22 por superar al ticket</td></tr>
<tr><td><code>2_reto_ticket/salidas/2_BASE_EXIGENCIA_&lt;mes&gt;.xlsx</code></td><td>El detalle del ticket por cliente: línea base, % de exigencia, semáforo y límites. Sirve para revisar o responder dudas</td></tr>
<tr><td><code>1_linea_base/salidas_produccion/linea_base_global_&lt;mes&gt;.xlsx</code></td><td>Qué tan bien le fue al modelo, por DEX, y la línea base de todos los clientes</td></tr>
</table>
</section>
<section>
<h2>Checklist del mes</h2>
<ul class="check">
<li>Ya cerró y se cargó la venta del mes anterior</li>
<li>Reemplacé <code>entrada/clientes_reto.xlsx</code> (si cambió la lista)</li>
<li>Corrí el paso 1 y revisé si dice OK o ALERTA</li>
<li>Corrí los pasos 2 y 3 (ticket)</li>
<li>Corrí los pasos 4 y 5 (impulso)</li>
<li>Corrí el paso 6 y abrí <code>RETO_FINAL_&lt;mes&gt;.xlsx</code></li>
<li>El mes del archivo final es el del reto (2 meses después del último cerrado)</li>
<li>Revisé la hoja <b>Impulso ajustado</b></li>
</ul>
</section>
<section>
<h2>Versión de solo 3 DEX</h2>
<p>La carpeta <code>5_version_3_DEX</code> tiene el modelo y el reto ticket con que se armó el reto de diciembre 2026: solo Huancayo, Minali y Rodríguez, y solo bodegas. <b>Hoy está puesta para el reto de enero 2027</b> (datos a noviembre). A diferencia de la versión principal, <b>su mes no es automático</b>.</p>
<p><b>Para sacar el reto de enero 2027 con esta versión</b> (cada notebook con "Ejecutar todo", sin cambiar nada):</p>
<ol>
<li><code>5_version_3_DEX/1_modelo/Modelo_global_LightGBM_3DEX.ipynb</code>: entrena el modelo y saca la línea base. Tarda 1–2 horas. Lo necesario queda guardado al terminar el <b>Anexo G</b>; lo que sigue es análisis y se puede detener.</li>
<li><code>5_version_3_DEX/2_reto_ticket/1_Base_cliente.ipynb</code> y luego <code>2_Reto_exigencia_v6.ipynb</code>: el reto ticket.</li>
<li><code>3_reto_impulso/1_TimesFM_impulso.ipynb</code> y luego <code>2_Reto_exigencia_impulso.ipynb</code>: el impulso. Si se corre en enero, poner <code>ULTIMO_CERRADO = "2026-11"</code> en el primero.</li>
<li><code>5_version_3_DEX/3_reto_final/Reto_final.ipynb</code>: junta los dos. Sale <code>RETO_FINAL_2027_01.xlsx</code>.</li>
</ol>
<p><b>Para otro mes:</b> cambiar <code>ULTIMO_CERRADO</code> en la primera celda del modelo (paso 1) y de <code>1_Base_cliente</code>, con el mismo valor. Su README tiene el detalle.</p>
</section>
</div>
