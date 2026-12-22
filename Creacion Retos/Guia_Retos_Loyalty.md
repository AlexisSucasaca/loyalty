<!-- Generado por orquestador/html_a_md.py desde Guia_Retos_Loyalty.html: no editar a mano -->
<sub>Versión para GitHub de <code>Guia_Retos_Loyalty.html</code> (sin colores). Con formato completo: abrir el .html desde la carpeta de OneDrive.</sub>

<!-- ================================================================ MAPA -->
<section id="mapa" class="reto" data-programa="insuma" style="padding-top:32px">
<div class="reto-top">
<span class="pill insuma">Insuma Puntos</span>
<h2>Los 4 retos de Insuma en una mirada</h2>
<p class="muted">Toca un reto para ir a su explicación.</p>
</div>
<div class="mapa" style="padding-top:0">
<a href="#ticket-insuma">
<span class="pill insuma">Insuma</span>
<h3>Ticket Insuma</h3>
<span class="q">Que el cliente compre un monto total en el mes, un poco más de lo que viene comprando.</span>
<span class="meta">Meta en soles</span>
</a>
<a href="#mix-arboles">
<span class="pill insuma">Insuma · MBA y Fuerzadex</span>
<h3>Mix por árboles</h3>
<span class="q">Un reto por categoría según lo que el restaurante o la panadería compra hoy.</span>
<span class="meta">Reto según el SKU que compra</span>
</a>
<a href="#mix-categoria">
<span class="pill insuma">Insuma · MBA y Fuerzadex</span>
<h3>Mix por categoría</h3>
<span class="q">Que empiece a comprar una categoría, que vuelva a comprarla o que compre más.</span>
<span class="meta">Meta en unidades</span>
</a>
<a href="#canasta">
<span class="pill insuma">Insuma</span>
<h3>Canasta</h3>
<span class="q">Sumar una categoría nueva aprovechando otra que ya compra y que suele ir con ella.</span>
<span class="meta">Comprar la categoría a impulsar</span>
</a>
</div>
</section>
<!-- ================================================================ CALENDARIO -->
<section id="calendario" class="reto" data-programa="insuma">
<div class="reto-top">
<span class="label">Para todos los retos de Insuma</span>
<h2>¿Con qué meses se calcula?</h2>
<p>El reto de diciembre se arma a mediados de noviembre, cuando noviembre todavía no cierra. Por eso solo se usan meses completos, hasta octubre.</p>
</div>
<div class="cal-wrap" role="img" aria-label="Meses que usa cada reto: base mayo a julio, actual agosto a octubre, seis meses de mayo a octubre, noviembre en curso, reto en diciembre">
<div class="cal">
<div class="mes">May</div><div class="mes">Jun</div><div class="mes">Jul</div><div class="mes">Ago</div>
<div class="mes">Sep</div><div class="mes">Oct</div><div class="mes">Nov</div><div class="mes">Dic</div>
<div class="barra base" style="--g: 1 / 4">Antes (Mix)</div>
<div class="barra actual" style="--g: 4 / 7">Hoy (Mix)</div>
<div class="barra curso" style="--g: 7 / 8">Se arma</div>
<div class="barra reto" style="--g: 8 / 9">Reto</div>
<div class="barra seis" style="--g: 1 / 7">Últimos 6 meses (Ticket y Canasta)</div>
</div>
</div>
<p class="muted">Todos los retos de Insuma usan la misma lista de inscritos: <b>Inscritos - Insuma Puntos NOV</b>, con 1,051 clientes.</p>
</section>
<!-- ================================================================ TICKET INSUMA -->
<section id="ticket-insuma" class="reto" data-programa="insuma">
<div class="reto-top">
<span class="pill insuma">Insuma Puntos</span>
<h2>Reto Ticket Insuma</h2>
<p class="busca">Busca que cada cliente compre en el mes un monto total un poco mayor al que viene comprando.</p>
</div>
<div class="datos">
<div class="dato"><span class="label">Quién entra</span><strong>Todos los inscritos con compras</strong></div>
<div class="dato"><span class="label">Qué cuenta</span><strong>Compra total Insuma, con IGV</strong></div>
<div class="dato"><span class="label">Meta</span><strong>Un monto en soles por grupo</strong></div>
</div>
<div class="bloque">
<h3>¿Cómo se calcula la meta?</h3>
<ol class="pasos">
<li><div><b>Compra habitual.</b> Se mira lo que compró en los últimos 6 meses. Los meses raros, muy por encima o muy por debajo de lo normal, no cuentan. Los meses más recientes pesan más.</div></li>
<li><div><b>Tendencia.</b> Se ve si el cliente viene subiendo, estable, bajando o es muy irregular.</div></li>
<li><div><b>Crecimiento.</b> Según su tendencia se le pide crecer entre 0% y 15%. Al que viene subiendo se le pide más; al irregular, menos.</div></li>
<li><div><b>Grupos.</b> Se juntan los clientes que proyectan montos parecidos. Todo el grupo recibe la misma meta: el monto más alto del grupo, redondeado.</div></li>
<li><div><b>Clientes pequeños.</b> Los que proyectan hasta S/300 van a un grupo propio, para que su meta no sea un salto muy grande.</div></li>
</ol>
</div>
<div class="tabla">
<table>
<thead><tr><th>Si el cliente viene…</th><th>Crecimiento que se le pide</th></tr></thead>
<tbody>
<tr><td>Subiendo fuerte</td><td class="num">entre 7% y 15%</td></tr>
<tr><td>Subiendo</td><td class="num">entre 5% y 10%</td></tr>
<tr><td>Estable</td><td class="num">entre 3% y 6%</td></tr>
<tr><td>Bajando</td><td class="num">entre 2% y 5%</td></tr>
<tr><td>Bajando fuerte</td><td class="num">entre 1% y 3%</td></tr>
<tr><td>Muy irregular</td><td class="num">entre 0% y 3%</td></tr>
</tbody>
</table>
</div>
<div class="ejemplo">
<span class="tag-ej">Ejemplo con números inventados</span>
<ol class="num">
<li>Compró S/800, 900, 850, <s>1,500</s>, 950 y 1,000 en los últimos 6 meses. El mes de S/1,500 es raro y no cuenta.</li>
<li>Su compra habitual queda en S/1,000 (su último mes normal).</li>
<li>Viene estable: se le pide crecer 4% → proyecta S/1,040.</li>
<li>Cae en el grupo de clientes que proyectan entre S/980 y S/1,120.</li>
</ol>
<span class="final num">Meta del reto: S/1,200 en el mes</span>
</div>
<div class="entrega">
<h4>Qué recibe el equipo</h4>
<ul>
<li><b>reto_ticket_2026-12.xlsx</b>: cada cliente con su grupo y su meta.</li>
<li>Hoja <b>Excluidos</b>: inscritos sin meta y el motivo (por ejemplo, no compraron en 6 meses).</li>
</ul>
</div>
<details>
<summary>Detalle técnico (para analistas)</summary>
<div class="det">
<ul>
<li>Venta sell out ASG/ASP/ASL, todos los canales, <code>mnt_venta_real_con_igv</code>.</li>
<li>Tendencia: 4 meses cerrados. Score = 50% pendiente ponderada (pesos 1, 1.5, 2, 2) + 30% cambio último vs penúltimo + 20% último vs primero. CV &gt; 0.65 = volátil. Cortes del score en ±15 y ±40.</li>
<li>Base: meses fuera de la mediana ±35% se excluyen; promedio ponderado con pesos 1-1-1-3-3-3. Base a proyectar = máximo entre ese promedio y el último mes válido (mediana para volátil y sin patrón).</li>
<li>Tasa = tendencia propia (mediana de variaciones vs año anterior y mes a mes), acotada entre piso y tope del flag; si CV &gt; 0.60 se reduce a la mitad.</li>
<li>Grupos: k-means de 14 grupos sobre el ticket proyectado. Meta = máximo del grupo redondeado hacia arriba a 50 (bajo S/1,000), 100 (bajo S/4,500) o 500. Grupo extra hasta S/300.</li>
</ul>
</div>
</details>
</section>
<!-- ================================================================ MIX ARBOLES -->
<section id="mix-arboles" class="reto" data-programa="insuma">
<div class="reto-top">
<span class="pill insuma">Insuma Puntos · MBA y Fuerzadex</span>
<h2>Reto Mix por árboles de decisión</h2>
<p class="busca">Busca que restaurantes y panaderías amplíen su compra en categorías clave. El reto depende de lo que el cliente compra hoy.</p>
</div>
<div class="datos">
<div class="dato"><span class="label">Quién entra</span><strong>903 de 1,051 inscritos</strong></div>
<div class="dato"><span class="label">Quién no entra</span><strong>Bronce y Por Definir (148)</strong></div>
<div class="dato"><span class="label">Giros</span><strong>Restaurantes y Panaderías</strong></div>
</div>
<div class="bloque">
<h3>¿En qué grupo cae cada cliente? (por categoría)</h3>
<div class="ramas">
<div class="rama capt">
<h4>Captación</h4>
<span class="quien">No compró la categoría ni de mayo a julio ni de agosto a octubre.</span>
<span class="meta-r">Reto: <b>empezar a comprar</b> el producto indicado.</span>
</div>
<div class="rama react">
<h4>Reactivación</h4>
<span class="quien">Compró de mayo a julio, pero no de agosto a octubre.</span>
<span class="meta-r">Reto: <b>volver a comprar</b> la categoría.</span>
</div>
<div class="rama compra">
<h4>Compra</h4>
<span class="quien">Compró de agosto a octubre (basta una compra).</span>
<span class="meta-r">Reto: <b>según el SKU</b> que compra (tabla abajo).</span>
</div>
</div>
<p class="muted">Un cliente tiene como máximo un reto por categoría. Puede tener retos en varias categorías.</p>
</div>
<div class="tabla">
<table>
<thead><tr><th>Giro · Categoría</th><th>Captación</th><th>Reactivación</th><th>Si ya compra…</th></tr></thead>
<tbody>
<tr><td><b>Restaurantes · Aceites</b></td><td class="rc">Crisol + Cil</td><td class="rr">Crisol + Cil + Tondero</td><td class="rb">Tondero → Reto Crisol<br>Solo Friol → Reto Tondero</td></tr>
<tr><td><b>Restaurantes · Salsas</b></td><td class="rc">Escalonado a cajas Alacena y Macbel</td><td class="rr">Escalonado a cajas Alacena y Macbel</td><td class="rb">Alpesa en caja → Reto cajas Alacena / Macbel</td></tr>
<tr><td><b>Restaurantes · Detergentes</b></td><td class="rc">Sapolio Máximo Poder 9×1 kg</td><td class="rr">Sapolio Máximo Poder 9×1 kg</td><td class="rb">Sapolio Máximo Poder (13.5 kg, 9 kg o 9×1 kg) → Mantener formato<br>Tao → Pasar a Sapolio Máximo Poder 9×1 kg</td></tr>
<tr><td><b>Restaurantes · Lavavajillas</b></td><td class="rc">Lavavajillas Sapolio Profesional</td><td class="rr">Lavavajillas Sapolio Profesional</td><td class="muted">Sin reto</td></tr>
<tr><td><b>Restaurantes · Limpiavidrio</b></td><td class="rc">Limpiavidrio</td><td class="rr">Limpiavidrio</td><td class="muted">Sin reto</td></tr>
<tr><td><b>Panaderías · Detergentes</b></td><td class="rc">Sapolio Máximo Poder 9×1 kg</td><td class="rr">Sapolio Máximo Poder 9×1 kg</td><td class="rb">Igual que Restaurantes</td></tr>
<tr><td><b>Panaderías · Limpiatodo</b></td><td class="rc">Limpiatodo</td><td class="rr">Limpiatodo o Evolution</td><td class="rb">Pasar a Evolution</td></tr>
<tr><td><b>Panaderías · Lejía</b></td><td class="rc">Lejía</td><td class="rr">Lejía o Evolution</td><td class="rb">Pasar a Evolution</td></tr>
</tbody>
</table>
</div>
<div class="ejemplo">
<span class="tag-ej">Ejemplo</span>
<ol>
<li>Una pollería de Fuerzadex compró Friol en setiembre, pero nunca Tondero → en Aceites recibe el <b>Reto Tondero</b>.</li>
<li>No compró detergente en los 6 meses → en Detergentes recibe el reto de <b>captación con Sapolio Máximo Poder 9×1 kg</b>.</li>
<li>Compró limpiavidrio en junio y no volvió a comprar → recibe el reto de <b>reactivación de Limpiavidrio</b>.</li>
</ol>
<span class="final">Esa pollería tiene 3 retos, uno por categoría.</span>
</div>
<div class="entrega">
<h4>Qué recibe el equipo · reto_mix_arboles_bases_2026-12.xlsx</h4>
<ul>
<li><b>Resumen</b>: cantidad de clientes por giro, categoría, grupo y reto.</li>
<li><b>Una hoja por base</b>: por ejemplo <b>REST_Aceites_Capt</b> = captación de Aceites en Restaurantes.</li>
<li><b>Consolidado</b>: todos los clientes, incluidos los que compran sin reto.</li>
<li><b>Excluidos</b>, <b>Materiales_arbol</b> (SKUs de cada regla) y <b>Parametros</b>.</li>
</ul>
</div>
<details>
<summary>Detalle técnico (para analistas)</summary>
<div class="det">
<ul>
<li>Giro según <code>cod_grupo_precio_dex</code>: GA = Restaurantes, PA = Panaderías. Segmento según la columna Segmento del Excel de inscritos.</li>
<li>Unidades = peso vendido / peso del material, por cliente × material. Sin filtro de tipo de venta. Una devolución neta en agosto–octubre cuenta como no compra.</li>
<li>Las reglas de compra se evalúan en orden; gana la primera que cumple. Aceites IDE (Tondero) cuenta dentro de Aceites.</li>
<li>Clientes que compran sin SKU del árbol (por ejemplo, otros aceites, Alacena o Macbel, otras marcas de detergente) quedan sin reto y solo se ven en el Consolidado.</li>
</ul>
</div>
</details>
</section>
<!-- ================================================================ MIX CATEGORIA -->
<section id="mix-categoria" class="reto" data-programa="insuma">
<div class="reto-top">
<span class="pill insuma">Insuma Puntos · MBA y Fuerzadex</span>
<h2>Reto Mix por categoría</h2>
<p class="busca">Para cada categoría, busca que el cliente la empiece a comprar, vuelva a comprarla o compre un poco más. Incluye todas las categorías.</p>
</div>
<div class="ramas">
<div class="rama capt">
<h4>Captación</h4>
<span class="quien">Nunca compró la categoría: ni de mayo a octubre, ni de agosto a octubre del año pasado.</span>
<span class="meta-r">Meta: <b>1 unidad</b></span>
</div>
<div class="rama react">
<h4>Reactivación</h4>
<span class="quien">Compró de mayo a julio y dejó de comprar de agosto a octubre.</span>
<span class="meta-r">Meta: <b>1 unidad</b></span>
</div>
<div class="rama compra">
<h4>Upsell</h4>
<span class="quien">Compra, pero menos que los clientes parecidos a él (su mismo segmento).</span>
<span class="meta-r">Meta: <b>lo que compra hoy + 1 unidad</b></span>
</div>
</div>
<div class="ejemplo">
<span class="tag-ej">Ejemplo con números inventados</span>
<ol>
<li>Un cliente Oro compró 4 cajas de detergente de agosto a octubre.</li>
<li>Los clientes Oro parecidos compraron 7 cajas (la mitad compra más y la mitad compra menos).</li>
<li>Como compra menos que sus pares, entra a <b>Upsell</b>.</li>
</ol>
<span class="final">Meta del reto: 5 cajas</span>
</div>
<div class="entrega">
<h4>Qué recibe el equipo</h4>
<ul>
<li><b>reto_mix_bases_2026-12.xlsx</b>: una hoja por grupo (Captación, Reactivación, Upsell) con todas las categorías.</li>
<li><b>reto_ticket_categoria_2026-12.xlsx</b>: reto ticket en unidades por categoría. Meta = su compra habitual + 1 unidad.</li>
<li><b>reto_mix_metricas_2026-12.xlsx</b>: ranking de categorías y tamaño de la oportunidad, como referencia para priorizar.</li>
</ul>
</div>
<details>
<summary>Detalle técnico (para analistas)</summary>
<div class="det">
<ul>
<li>Grupo de pares (grilla) = segmento transaccional × estratégico. Si la grilla tiene menos de 5 clientes, se usa la mediana de toda la categoría.</li>
<li>Reto ticket por categoría: línea base = promedio de unidades de mayo–julio 2026 y agosto–octubre 2025.</li>
<li>Scoring de categorías = (oportunidad + venta + adopción) / 3, normalizado por DEX. Solo referencia; no filtra las bases.</li>
</ul>
</div>
</details>
</section>
<!-- ================================================================ CANASTA -->
<section id="canasta" class="reto" data-programa="insuma">
<div class="reto-top">
<span class="pill insuma">Insuma Puntos</span>
<h2>Reto Canasta</h2>
<p class="busca">Busca sumar una categoría que queremos impulsar, aprovechando otra que el cliente ya compra y que suele comprarse junto con ella (el <b>gancho</b>).</p>
</div>
<div class="datos">
<div class="dato"><span class="label">Categorías a impulsar</span><strong>Detergentes, Aceites, Salsas, Limpiadores y Prof Evolution</strong></div>
<div class="dato"><span class="label">Periodo</span><strong>Últimos 6 meses (mayo a octubre)</strong></div>
<div class="dato"><span class="label">Quién entra</span><strong>Compra el gancho y nunca la categoría a impulsar</strong></div>
</div>
<div class="bloque">
<h3>¿Cómo se arma?</h3>
<ol class="pasos">
<li><div><b>Qué se compra junto.</b> Se revisan todas las compras de los inscritos y se ve qué categorías aparecen el mismo día en el mismo cliente.</div></li>
<li><div><b>Elegir el gancho.</b> Para cada categoría a impulsar se elige la categoría que más se compra con ella, siempre que lo hagan al menos 100 clientes.</div></li>
<li><div><b>Armar la base.</b> Entran los clientes que compran el gancho pero no compraron la categoría a impulsar en ninguno de los 6 meses.</div></li>
</ol>
</div>
<div class="ejemplo">
<span class="tag-ej">Ejemplo ilustrativo</span>
<ol>
<li>Muchos clientes que compran Salsas también compran Detergentes el mismo día → Salsas es el gancho de Detergentes.</li>
<li>Un cliente compra Salsas todos los meses, pero nunca compró Detergentes.</li>
</ol>
<span class="final">Entra al reto: comprar Detergentes junto con su pedido de Salsas.</span>
</div>
<div class="entrega">
<h4>Qué recibe el equipo · reto_canasta_2026-12.xlsx</h4>
<ul>
<li>Una hoja por par <b>gancho → categoría a impulsar</b>, con lo que el cliente compró del gancho cada mes.</li>
<li>Hoja con todas las combinaciones de categorías y qué tan fuerte es cada una.</li>
</ul>
</div>
<details>
<summary>Detalle técnico (para analistas)</summary>
<div class="det">
<ul>
<li>Clientes: inscritos con estado Activo presentes en <code>cr_segmentacion</code> del último periodo publicado (como máximo noviembre).</li>
<li>Transacción = cliente × día. Pares con al menos 3 compras juntas. Métricas: soporte, confianza y lift.</li>
<li>Lift = qué tanto más se compran juntas de lo esperado por azar. Gancho = el par con mayor lift, con lift &gt; 1 y al menos 100 clientes distintos.</li>
</ul>
</div>
</details>
</section>
<!-- ================================================================ TICKET DIA A DIA -->
<section id="ticket-diadia" class="reto" data-programa="diadia">
<div class="reto-top">
<span class="pill diadia">Día a Día</span>
<h2>Reto Ticket Día a Día</h2>
<p class="busca">Busca que la bodega compre en el mes un monto de una marca: Aceites Primor, Pastas Don Vittorio o Detergentes Bolívar.</p>
</div>
<div class="datos">
<div class="dato"><span class="label">Dónde</span><strong>Cajamarca (Rodríguez) y Huancayo (MBA)</strong></div>
<div class="dato"><span class="label">Quién entra</span><strong>Bodegas activas o preregistradas, con segmento definido</strong></div>
<div class="dato"><span class="label">Meta</span><strong>Soles al mes por marca, en 3 montos por marca</strong></div>
</div>
<div class="bloque">
<h3>¿Con qué meses se calcula?</h3>
<p>Día a Día tiene su propio calendario: usa la historia hasta el mes anterior al reto. Para el reto de diciembre eso incluye noviembre, así que se arma desde el 1 de diciembre, cuando noviembre ya cerró.</p>
<div class="cal-wrap" role="img" aria-label="Meses del reto Día a Día de diciembre: previa junio a agosto, actual setiembre a noviembre, reto en diciembre">
<div class="cal" style="grid-template-columns: repeat(7, minmax(64px, 1fr)); min-width: 490px">
<div class="mes">Jun</div><div class="mes">Jul</div><div class="mes">Ago</div><div class="mes">Set</div>
<div class="mes">Oct</div><div class="mes">Nov</div><div class="mes">Dic</div>
<div class="barra base" style="--g: 1 / 4">Antes (ventana previa)</div>
<div class="barra actual" style="--g: 4 / 7">Hoy (ventana actual)</div>
<div class="barra reto" style="--g: 7 / 8">Reto</div>
</div>
</div>
</div>
<div class="bloque">
<h3>¿Quién recibe cada marca?</h3>
<p>Aceites y Pastas van a bodegas que compran sobre todo alimentos. Detergentes va a bodegas que compran al menos S/30 al mes de limpieza y cuidado personal, y que eso sea al menos el 15% de su compra.</p>
</div>
<div class="bloque">
<h3>¿En qué grupo cae y cuál es su meta? (por marca)</h3>
<div class="ramas">
<div class="rama capt">
<h4>Captación</h4>
<span class="quien">No compró la marca en los últimos 6 meses.</span>
<span class="meta-r">Meta: <b>un monto alcanzable</b>, que 3 de cada 4 bodegas parecidas ya superan.</span>
</div>
<div class="rama react">
<h4>Reactivación</h4>
<span class="quien">Compró hace 4 a 6 meses, pero no en los últimos 3.</span>
<span class="meta-r">Meta: <b>volver a lo que compraba</b> al mes.</span>
</div>
<div class="rama compra">
<h4>Upsell</h4>
<span class="quien">Compra hoy, pero menos que bodegas parecidas.</span>
<span class="meta-r">Meta: <b>llegar a lo que compra una bodega típica</b> de su grupo. Si ya compra más, no entra.</span>
</div>
</div>
</div>
<div class="bloque">
<h3>3 montos por marca, nuevos cada mes</h3>
<p>Para que en campo sea fácil de comunicar, cada marca tiene solo 3 montos de meta. A cada bodega se le asigna el monto más cercano a su meta personal.</p>
<p><b>Ningún monto es fijo.</b> Cada vez que se arma el reto, los 3 montos, la meta mínima y la meta máxima se calculan de nuevo con lo que compraron las bodegas ese mes, por separado para cada marca. Si las bodegas compran más Primor, los montos de Primor suben; si compran menos, bajan.</p>
<ul>
<li><b>Meta mínima:</b> lo que compra al mes una bodega chica de esa marca (9 de cada 10 compran más).</li>
<li><b>Meta máxima:</b> lo que compra al mes una bodega grande de esa marca (solo 1 de cada 20 compra más).</li>
</ul>
<p class="muted">Antes los montos eran S/50, 100 y 200, y la meta iba de S/20 a S/500 para las 3 marcas, todos los meses.</p>
</div>
<div class="ejemplo">
<span class="tag-ej">Ejemplo con números inventados</span>
<ol class="num">
<li>Una bodega de Huancayo compra S/60 al mes de Primor.</li>
<li>Las bodegas parecidas (mismo segmento y tamaño de compra) compran S/85 → su meta personal es S/90.</li>
<li>Este mes los 3 montos de Primor salieron S/80, S/130 y S/250. El más cercano a S/90 es S/80.</li>
</ol>
<span class="final num">Meta del reto: S/80 de Primor en el mes (S/20 más de lo que compra hoy)</span>
</div>
<div class="entrega">
<h4>Qué recibe el equipo · reto_ticket_diadia_AAAAMM.xlsx (más un archivo por ciudad)</h4>
<ul>
<li><b>Base_Ticket</b>: cada bodega con su marca, grupo, meta personal y meta final.</li>
<li><b>Grupos_Meta</b>: los 3 montos de cada marca de ese mes, la meta mínima y máxima, y cuántas bodegas hay en cada monto.</li>
<li><b>Decisiones</b>: las reglas usadas, escritas en simple.</li>
</ul>
</div>
<details>
<summary>Detalle técnico (para analistas)</summary>
<div class="det">
<ul>
<li>Universo: hoja USUARIOS, estatus Activo o Preregistro; DEX 0082 y 0284; <code>cod_grupo_precio_dex = BO</code>; negocio CP1/CP2. Se excluye "Por definir" en segmento transaccional o estratégico.</li>
<li>SKUs por <code>cod_familia</code>: Primor 053, 054, 726 · Don Vittorio 001, 002, 003 · Bolívar 11 familias de detergente (sin jabón).</li>
<li>Ventanas de 3 meses actual y 3 previos, hasta el mes anterior al reto. Gasto = promedio mensual.</li>
<li>Captación: P25 de su grilla (transaccional × estratégico; P25 general si hay menos de 5 compradores).</li>
<li>Upsell: percentil de su grupo de pares (P50; P75 en Bolívar), del grupo más específico con compradores suficientes: grilla × tercil (≥15) → grilla (≥5) → transaccional (≥5) → gasto actual +15%.</li>
<li>Meta redondeada hacia arriba a múltiplos de S/10 y acotada entre un piso y un techo que se recalculan en cada corrida, por marca: P10 y P95 del gasto mensual de los compradores de la marca en la ventana actual (<code>PISO_PERCENTIL</code>, <code>TECHO_PERCENTIL</code>). S/20 y S/500 solo como respaldo si la marca tiene menos de 5 compradores.</li>
<li>Montos: k-means de 3 grupos por marca sobre las metas personales del mes; monto = mediana del grupo redondeada a S/10; cada cliente al monto más cercano. La hoja Grupos_Meta trae los montos, el piso y el techo de ese mes.</li>
</ul>
</div>
</details>
</section>
<!-- ================================================================ GLOSARIO -->
<section id="glosario" class="reto" data-programa="ambos">
<div class="reto-top">
<h2>Glosario</h2>
</div>
<div class="glosario">
<div class="term"><b>Captación</b><span>Cliente que no compra la categoría o la marca. El reto busca que la pruebe.</span></div>
<div class="term"><b>Reactivación</b><span>Cliente que compraba y dejó de hacerlo. El reto busca que vuelva.</span></div>
<div class="term"><b>Upsell</b><span>Cliente que ya compra, pero menos que clientes parecidos. El reto busca que compre un poco más.</span></div>
<div class="term"><b>Ticket</b><span>Monto en soles que compra un cliente en el mes.</span></div>
<div class="term"><b>Segmento</b><span>Clasificación del cliente (Diamante, Oro +, Oro, Plata, Bronce). Se usa para compararlo con clientes parecidos.</span></div>
<div class="term"><b>Clientes parecidos</b><span>Clientes del mismo segmento y, cuando hay suficientes, de tamaño de compra similar.</span></div>
<div class="term"><b>Gancho</b><span>Categoría que el cliente ya compra y que suele comprarse junto con la que queremos impulsar.</span></div>
<div class="term"><b>Mes cerrado</b><span>Mes que ya terminó y cuya venta está completa. Las metas solo usan meses cerrados.</span></div>
</div>
</section>
<hr class="sep">
<footer>
<p>Preparado por Analytics · Loyalty. Reglas vigentes al 19 de noviembre de 2026.</p>
<p>Los ejemplos usan números inventados para explicar el cálculo; las cifras reales están en cada Excel.</p>
</footer>
