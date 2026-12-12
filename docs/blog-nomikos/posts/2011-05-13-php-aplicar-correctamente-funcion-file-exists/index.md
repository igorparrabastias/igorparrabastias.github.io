---
title: "PHP: Aplicar correctamente función file_exists."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a href="../../2010.html">2010</a><a class="on" href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">May</span><span class="d">13</span><span class="y">2011</span></div><h1 class="nk-title">PHP: Aplicar correctamente función file_exists.<small>13 de mayo de 2011 · nomikos.info</small></h1></div>
<div class="nk-story">
<p>Es muy común preguntar por la existencia de un archivo del cuál conocemos su ruta. Es decir:</p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="php codecolorer"><span class="st_h">'/ruta/al/archivo/'</span> <span class="sy0">.</span> <span class="re0">$my_file</span></div></td></tr></tbody></table></div>
<p>Y también es muy fácil cometer el error de escribir la siguiente sentencia:</p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="php codecolorer"><span class="kw1">if</span> <span class="br0">(</span><a href="http://www.php.net/file_exists"><span class="kw3">file_exists</span></a><span class="br0">(</span><span class="st_h">'/ruta/al/archivo/'</span> <span class="sy0">.</span> <span class="re0">$my_file</span><span class="br0">)</span><span class="br0">)</span> <span class="br0">{</span> <span class="br0">}</span></div></td></tr></tbody></table></div>
<p>El anterior condicional siempre será verdadero, sin importa si existe de verdad el archivo $my_file. Por ejemplo:<span id="more-2407"></span></p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/></div></td><td><div class="php codecolorer"><span class="re0">$my_file</span> <span class="sy0">=</span> <span class="st_h">''</span><span class="sy0">;</span> <span class="co1">// nombre vacio</span><br/>
<span class="kw1">if</span> <span class="br0">(</span><a href="http://www.php.net/file_exists"><span class="kw3">file_exists</span></a><span class="br0">(</span><span class="st_h">'/ruta/al/archivo/'</span> <span class="sy0">.</span> <span class="re0">$my_file</span><span class="br0">)</span><span class="br0">)</span> <span class="br0">{</span> <span class="br0">}</span> <span class="co1">// siempre TRUE</span></div></td></tr></tbody></table></div>
<p>es siempre verdadero por que como $my_file es vacío, en realidad estamos preguntando si existe ‘/ruta/al/archivo/’. Que con toda probabilidad sí existe.</p>
<h2>Aplicar correctamente función file_exists</h2>
<p></p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="php codecolorer"><span class="kw1">if</span> <span class="br0">(</span><span class="re0">$my_file</span> <span class="sy0">&amp;&amp;</span> <a href="http://www.php.net/file_exists"><span class="kw3">file_exists</span></a><span class="br0">(</span><span class="st_h">'/ruta/al/archivo/'</span> <span class="sy0">.</span> <span class="re0">$my_file</span><span class="br0">)</span><span class="br0">)</span> <span class="br0">{</span> <span class="br0">}</span></div></td></tr></tbody></table></div>
<p>Como vimos en un anterior post sobre <a href="../2010-11-16-php-debes-saber-esta-caracteristica-de-la-construccion-if/index.html"><em>if</em></a> la anterior sentencia primero chequea que $my_file no está vacío. En cuyo caso se detiene la comprobación y la condición resulta falsa.</p>
<p>Lo verdaderamente correcto sería preguntar primero si es una cadena de caracteres, un <em>string</em>.</p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="php codecolorer"><span class="kw1">if</span> <span class="br0">(</span><a href="http://www.php.net/is_string"><span class="kw3">is_string</span></a> <span class="br0">(</span><span class="re0">$my_file</span><span class="br0">)</span> <span class="sy0">&amp;&amp;</span> <span class="re0">$my_file</span> <span class="sy0">&amp;&amp;</span> <a href="http://www.php.net/file_exists"><span class="kw3">file_exists</span></a><span class="br0">(</span><span class="st_h">'/ruta/al/archivo/'</span> <span class="sy0">.</span> <span class="re0">$my_file</span><span class="br0">)</span><span class="br0">)</span> <span class="br0">{</span> <span class="br0">}</span></div></td></tr></tbody></table></div>
<p>Pero en un buen programa ese tipo de verificaciones deben hacerse de una manera general antes de usar las variables y por lo menos siempre asignar valores por defecto. En el caso de strings, podría ser la cadena nula: “”.</p>
<hr/> Y pasando a otro tema, recuerdas este? LA raja.
<p></p>


<hr/><p><h2>Posts relacionados:</h2><ol><li><a href="../2010-10-27-jquery-como-averiguar-si-existe-un-elemento-con-id-predeterminado/index.html" rel="bookmark" title="Permanent Link: jQuery: como averiguar si existe un elemento con “id” predeterminado.">jQuery: como averiguar si existe un elemento con “id” predeterminado.</a></li>
<li><a href="../2010-05-31-php-la-funcion-explode-es-sensible-a-mayusculas-y-minusculas/index.html" rel="bookmark" title="Permanent Link: PHP: La función explode es sensible a mayúsculas y minúsculas!!!">PHP: La función explode es sensible a mayúsculas y minúsculas!!!</a></li>
</ol></p>
<p class="nk-meta">Publicado en nomikos.info · recuperado de <a href="https://web.archive.org/web/20110525001422/http://nomikos.info/2011/05/13/php-aplicar-correctamente-funcion-file_exists.html">Wayback Machine</a> (página archivada) · <a href="../../2011.html">más posts de 2011</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2011-05-12-descubre-el-origen-de-los-errores-en-tu-sitio-web-revisando-los-log-del-servidor/index.html">← Descubre el origen de los errores en tu sitio web revisando los log del servidor.</a><a class="next" href="../2011-05-17-sql-resumen-de-consultas-en-dos-o-mas-tablas-join/index.html">MySQL: Resúmen de consultas en dos o más tablas (JOIN). →</a></nav>
</div>
