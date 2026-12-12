---
title: "PHP y javascript: foreach() y $.each() son similares."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a class="on" href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Oct</span><span class="d">16</span><span class="y">2010</span></div><h1 class="nk-title">PHP y javascript: foreach() y $.each() son similares.<small>16 de octubre de 2010 · nomikos.org</small></h1></div>
<div class="nk-story">
<p>La funcionalidad de la construcción foreach de PHP se puede conseguir en javascript por medio de la función $.each() de jQuery. En el siguiente ejemplo iteramos sobre un array llamado <em>jsonRecords</em> que contiene una lista de videos con sus títulos y foto con el fin de mostrarlos en una lista.</p>
<div class="codecolorer-container javascript blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/></div></td><td><div class="javascript codecolorer"><span class="kw2">var</span> output <span class="sy0">=</span> document.<span class="me1">getElementById</span><span class="br0">(</span><span class="st0">"nomikos_video_list"</span><span class="br0">)</span><span class="sy0">;</span><br/>
$<span class="br0">(</span><span class="st0">"#nomikos_video_list"</span><span class="br0">)</span>.<span class="me1">html</span><span class="br0">(</span><span class="st0">"Hay "</span> <span class="sy0">+</span> jsonRecords.<span class="me1">length</span> <span class="sy0">+</span> <span class="st0">" videos.&lt;hr /&gt;"</span><span class="br0">)</span><span class="sy0">;</span><br/>
$.<span class="me1">each</span><span class="br0">(</span>jsonRecords<span class="sy0">,</span> <span class="kw2">function</span><span class="br0">(</span> i<span class="sy0">,</span> <span class="kw1">item</span> <span class="br0">)</span><span class="br0">{</span><br/>
    newspan <span class="sy0">=</span> document.<span class="me1">createElement</span><span class="br0">(</span><span class="st0">"div"</span><span class="br0">)</span><span class="sy0">;</span><br/>
    newspan.<span class="me1">innerHTML</span> <span class="sy0">=</span> <span class="st0">''</span><span class="sy0">;</span><br/>
    newspan.<span class="me1">innerHTML</span> <span class="sy0">+=</span> <span class="st0">'&lt;p&gt;&lt;img src="'</span> <span class="sy0">+</span> <span class="kw1">item</span>.<span class="me1">thumbnail_loc</span> <span class="sy0">+</span> <span class="st0">'" /&gt;'</span><span class="sy0">;</span><br/>
    newspan.<span class="me1">innerHTML</span> <span class="sy0">+=</span> <span class="st0">'&lt;hr /&gt; '</span> <span class="sy0">+</span> <span class="kw1">item</span>.<span class="me1">title</span> <span class="sy0">+</span> <span class="st0">'&lt;/p&gt;'</span><span class="sy0">;</span><br/>
    output.<span class="me1">appendChild</span><span class="br0">(</span>newspan<span class="br0">)</span><span class="sy0">;</span><br/>
<span class="br0">}</span><span class="br0">)</span><span class="sy0">;</span></div></td></tr></tbody></table></div>
<p><span id="more-1884"></span><br/>
En particular, en este caso,  <em>jsonRecords</em> está codificado en formato json que hemos obtenido mediante AJAX. Pero puede ser cualquier array bien construído.</p>
<p><strong>Continue y break en $.each()</strong></p>
<p>Las instrucciones continue y break de PHP se pueden emular retornando verdadero o falso:</p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/></div></td><td><div class="php codecolorer"><span class="kw1">foreach</span> <span class="br0">(</span><span class="re0">$recordsMatch</span> <span class="kw1">as</span> <span class="re0">$url</span><span class="br0">)</span><br/>
<span class="br0">{</span><br/>
    <span class="kw1">if</span> <span class="br0">(</span><span class="re0">$input_depth_counting</span><span class="sy0">++</span> <span class="sy0">&gt;=</span> <span class="re0">$input_depth</span><span class="br0">)</span><br/>
        <span class="kw1">break</span><span class="sy0">;</span><br/>
<br/>
    <span class="kw1">if</span> <span class="br0">(</span> <span class="sy0">!</span> <span class="re0">$page</span> <span class="sy0">=</span> <span class="re0">$cURL</span><span class="sy0">-&gt;</span><span class="me1">get</span><span class="br0">(</span><span class="re0">$url</span><span class="br0">)</span><span class="br0">)</span><br/>
        <span class="kw1">continue</span><span class="sy0">;</span><br/>
<br/>
 <span class="sy0">***</span> <br/>
<span class="br0">}</span></div></td></tr></tbody></table></div>
<div class="codecolorer-container javascript blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/></div></td><td><div class="javascript codecolorer">$.<span class="me1">each</span><span class="br0">(</span>jsonRecords<span class="sy0">,</span> <span class="kw2">function</span><span class="br0">(</span> i<span class="sy0">,</span> <span class="kw1">item</span> <span class="br0">)</span><span class="br0">{</span><br/>
   <span class="kw1">if</span> <span class="br0">(</span> i <span class="sy0">&gt;</span> <span class="nu0">10</span><span class="br0">)</span><br/>
      <span class="kw1">return</span> <span class="kw2">false</span><span class="sy0">;</span> <span class="co2">/* similar a break */</span><br/>
<br/>
   <span class="kw1">if</span> <span class="br0">(</span> <span class="sy0">!</span> <span class="kw1">item</span>.<span class="me1">title</span><span class="br0">)</span><br/>
      <span class="kw1">return</span> <span class="kw2">true</span><span class="sy0">;</span> <span class="co2">/* similar a continue */</span><br/>
<br/>
 <span class="sy0">***</span> <br/>
<span class="br0">}</span><span class="br0">)</span><span class="sy0">;</span></div></td></tr></tbody></table></div>
<p>No related posts.</p>
<p class="nk-meta">Publicado en nomikos.org · recuperado de <a href="https://web.archive.org/web/20140702054758/http://nomikos.org/2010/10/php-y-javascript-foreach-y-each-son-similares/">Wayback Machine</a> (página archivada) · <a href="../../2010.html">más posts de 2010</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2010-08-15-un-excelente-resumen-para-potenciar-tu-ingles/index.html">← Un excelente resumen para potenciar tu inglés.</a><a class="next" href="../2010-10-19-apagar-automaticamente-el-computador-a-una-hora-dada-usando-el-comando-shutdown/index.html">Apagar automáticamente el computador a una hora dada usando el comando shutdown. →</a></nav>
</div>
