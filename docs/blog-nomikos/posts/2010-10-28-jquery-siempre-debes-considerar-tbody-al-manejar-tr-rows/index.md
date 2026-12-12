---
title: "jQuery: siempre debes considerar tbody al manejar filas (tr) de una tabla."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a class="on" href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Oct</span><span class="d">28</span><span class="y">2010</span></div><h1 class="nk-title">jQuery: siempre debes considerar tbody al manejar filas (tr) de una tabla.<small>28 de octubre de 2010 · nomikos.org</small></h1></div>
<div class="nk-story">
<p>El DOM de todo documento siempre va a incluir el elemento <em>tbody</em> en cada tabla que contenga. Esto es aunque no esté específicamente definido en el código HTML.<br/>
Así que debes considerar su existencia siempre que trates con tablas.</p>
<h2>Porque es importante hacer esta consideración:</h2>
<p>Al agregar incorrectamente filas (tr: table row) puedes terminar con una tabla como esta:</p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/></div></td><td><div class="php codecolorer"><span class="sy0">&lt;</span>table id<span class="sy0">=</span><span class="st0">"mi_tabla"</span><span class="sy0">&gt;</span><br/>
  <span class="sy0">&lt;</span>tbody<span class="sy0">&gt;</span><br/>
    <span class="sy0">&lt;</span>tr<span class="sy0">&gt;...&lt;/</span>tr<span class="sy0">&gt;</span><br/>
    <span class="sy0">&lt;</span>tr<span class="sy0">&gt;...&lt;/</span>tr<span class="sy0">&gt;</span><br/>
  <span class="sy0">&lt;/</span>tbody<span class="sy0">&gt;</span><br/>
  <span class="sy0">&lt;</span>tr<span class="sy0">&gt;...&lt;/</span>tr<span class="sy0">&gt;</span> <span class="co1">// fila fuera de tbody</span><br/>
<span class="sy0">&lt;/</span>table<span class="sy0">&gt;</span></div></td></tr></tbody></table></div>
<p><span id="more-1960"></span></p>
<p>Luego si quisieras borrar todas sus filas, algo como esto:</p>
<div class="codecolorer-container javascript blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="javascript codecolorer">$<span class="br0">(</span><span class="st0">'#mi_tabla'</span><span class="br0">)</span>.<span class="me1">children</span><span class="br0">(</span><span class="st0">'tr'</span><span class="br0">)</span>.<span class="me1">remove</span><span class="br0">(</span><span class="br0">)</span><span class="sy0">;</span></div></td></tr></tbody></table></div>
<p>va a fallar porque dejará intactas las filas dentro de tbody.</p>
<h2>Ejemplo de una manera correcta de agregar y borrar filas:</h2>
<p></p>
<div class="codecolorer-container javascript blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/></div></td><td><div class="javascript codecolorer">newRow <span class="sy0">=</span> document.<span class="me1">createElement</span><span class="br0">(</span><span class="st0">'tr'</span><span class="br0">)</span><span class="sy0">;</span><br/>
newCell <span class="sy0">=</span> document.<span class="me1">createElement</span><span class="br0">(</span><span class="st0">'td'</span><span class="br0">)</span><span class="sy0">;</span><br/>
newCell.<span class="me1">innerHTML</span> <span class="sy0">=</span> <span class="st0">'Ingresa dato: '</span><span class="sy0">;</span><br/>
newRow.<span class="me1">appendChild</span><span class="br0">(</span>newCell<span class="br0">)</span><span class="sy0">;</span><br/>
newCell <span class="sy0">=</span> document.<span class="me1">createElement</span><span class="br0">(</span><span class="st0">'td'</span><span class="br0">)</span><span class="sy0">;</span><br/>
newCell.<span class="me1">innerHTML</span> <span class="sy0">=</span> <span class="st0">'&lt;input type="text" name="dato"&gt;'</span><span class="sy0">;</span><br/>
newRow.<span class="me1">appendChild</span><span class="br0">(</span>newCell<span class="br0">)</span><span class="sy0">;</span><br/>
<span class="co1">// considerar siempre tbody</span><br/>
$<span class="br0">(</span><span class="st0">'#mi_tabla'</span><span class="br0">)</span>.<span class="me1">find</span><span class="br0">(</span><span class="st0">'tbody'</span><span class="br0">)</span>.<span class="me1">append</span><span class="br0">(</span>newRow<span class="br0">)</span><span class="sy0">;</span></div></td></tr></tbody></table></div>
<p>La manera correcta de borrarlas sería:<br/>
</p>
<div class="codecolorer-container javascript blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/></div></td><td><div class="javascript codecolorer"><span class="co1">// considerar siempre tbody</span><br/>
$<span class="br0">(</span><span class="st0">'#mi_tabla'</span><span class="br0">)</span>.<span class="me1">find</span><span class="br0">(</span><span class="st0">'tbody'</span><span class="br0">)</span>.<span class="me1">children</span><span class="br0">(</span><span class="st0">'tr'</span><span class="br0">)</span>.<span class="me1">remove</span><span class="br0">(</span><span class="br0">)</span><span class="sy0">;</span></div></td></tr></tbody></table></div>
<hr/>
<p><strong>Nota:</strong> Una excelente discusión sobre esto en <a href="http://stackoverflow.com/questions/171027/jquery-add-table-row">http://stackoverflow.com/questions/171027/jquery-add-table-row</a></p>
<p>No related posts.</p>
<p class="nk-meta">Publicado en nomikos.org · recuperado de <a href="https://web.archive.org/web/20140702025326/http://nomikos.org/2010/10/jquery-siempre-debes-considerar-tbody-al-manejar-tr-rows/">Wayback Machine</a> (página archivada) · <a href="../../2010.html">más posts de 2010</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2010-10-28-crawl-video-test/index.html">← Video crawler test 1</a><a class="next" href="../2010-10-29-php-como-ordenar-array-multidimensionales/index.html">PHP: como ordenar array multidimensionales. →</a></nav>
</div>
