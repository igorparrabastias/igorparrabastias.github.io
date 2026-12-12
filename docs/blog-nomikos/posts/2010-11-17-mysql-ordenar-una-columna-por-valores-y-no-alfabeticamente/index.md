---
title: "MySQL: ordenar una columna por valores y no alfabéticamente."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a class="on" href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Nov</span><span class="d">17</span><span class="y">2010</span></div><h1 class="nk-title">MySQL: ordenar una columna por valores y no alfabéticamente.<small>17 de noviembre de 2010 · nomikos.org</small></h1></div>
<div class="nk-story">
<p>Lo usual es ordenar una columna alfabéticamente, por ejemplo, una columna de <em>fechas</em> o de nombres. Lo hacemos aaaaasí:</p>
<div class="codecolorer-container mysql blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/></div></td><td><div class="mysql codecolorer"><span class="co2"># usamos DESC o ASC para el sentido del orden</span><br/>
<a href="http://search.mysql.com/search?site=refman-%35%31&amp;q=SELECT"><span class="kw1">SELECT</span></a> tabla <a href="http://search.mysql.com/search?site=refman-%35%31&amp;q=ORDER%20BY"><span class="kw1">ORDER BY</span></a> fecha <a href="http://search.mysql.com/search?site=refman-%35%31&amp;q=DESC"><span class="kw1">DESC</span></a><span class="sy2">;</span></div></td></tr></tbody></table></div>
<p>Pero a veces necesitamos ordenar por ciertos valores contenidos en la columna  y no alfabéticamente. Por ejemplo llamemos a la siguiente columna <em>tipo</em>:</p>
<div class="codecolorer-container text blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/></div></td><td><div class="text codecolorer">A_tercero<br/>
B_primero<br/>
C_segundo</div></td></tr></tbody></table></div>
<p>queremos ordenarla en este sentido: comenzando con B_primero, siguiendo con C_segundo y al final con los valores A_tercero. O sea así:</p>
<div class="codecolorer-container text blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/></div></td><td><div class="text codecolorer">B_primero<br/>
C_segundo<br/>
A_tercero</div></td></tr></tbody></table></div>
<p>Pues usemos la función FIELD() aaaaaaasí:</p>
<div class="codecolorer-container mysql blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="mysql codecolorer"><a href="http://search.mysql.com/search?site=refman-%35%31&amp;q=SELECT"><span class="kw1">SELECT</span></a> tabla <a href="http://search.mysql.com/search?site=refman-%35%31&amp;q=ORDER%20BY"><span class="kw1">ORDER BY</span></a> <a href="http://dev.mysql.com/doc/refman/%35%2E%31/en/string-functions.html"><span class="kw13">FIELD</span></a><span class="br0">(</span>tipo<span class="sy2">,</span> <span class="st0">'B<span class="es1">_</span>primero'</span><span class="sy2">,</span> <span class="st0">'C<span class="es1">_</span>segundo'</span><span class="sy2">,</span> <span class="st0">'A<span class="es1">_</span>tercero'</span><span class="br0">)</span><span class="sy2">;</span></div></td></tr></tbody></table></div>
<p>Por supuesto que se puede reordenar por otras columnas como se hace usualmene, por ejemplo:</p>
<div class="codecolorer-container mysql blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="mysql codecolorer"><a href="http://search.mysql.com/search?site=refman-%35%31&amp;q=SELECT"><span class="kw1">SELECT</span></a> tabla <a href="http://search.mysql.com/search?site=refman-%35%31&amp;q=ORDER%20BY"><span class="kw1">ORDER BY</span></a> <a href="http://dev.mysql.com/doc/refman/%35%2E%31/en/string-functions.html"><span class="kw13">FIELD</span></a><span class="br0">(</span>tipo<span class="sy2">,</span> <span class="st0">'B<span class="es1">_</span>primero'</span><span class="sy2">,</span> <span class="st0">'C<span class="es1">_</span>segundo'</span><span class="sy2">,</span> <span class="st0">'A<span class="es1">_</span>tercero'</span><span class="br0">)</span><span class="sy2">,</span> fecha <a href="http://search.mysql.com/search?site=refman-%35%31&amp;q=DESC"><span class="kw1">DESC</span></a><span class="sy2">;</span></div></td></tr></tbody></table></div>
<p>Siempre podemos esperar estas maravillas de un gestor de bases de datos. Para eso son!</p>
<hr/>
<p><span class="nk-embed">[contenido embebido (Flash) que ya no funciona] <a href="https://www.youtube.com/watch?v=zJcajeGEezE">Ver vídeo en YouTube</a></span></p>
<p>No related posts.</p>
<p class="nk-meta">Publicado en nomikos.org · recuperado de <a href="https://web.archive.org/web/20140701170956/http://nomikos.org/2010/11/mysql-ordenar-una-columna-por-valores-y-no-alfabeticamente/">Wayback Machine</a> (página archivada) · <a href="../../2010.html">más posts de 2010</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2010-11-16-php-debes-saber-esta-caracteristica-de-la-construccion-if/index.html">← PHP: Debes saber esta característica de la estructura de control IF.</a><a class="next" href="../2010-11-27-mysql-registro-de-consultas-a-la-base-de-datos/index.html">MySQL: registro de consultas a la base de datos. →</a></nav>
</div>
