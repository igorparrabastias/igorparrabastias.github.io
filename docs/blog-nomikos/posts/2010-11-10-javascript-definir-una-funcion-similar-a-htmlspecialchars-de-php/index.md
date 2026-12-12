---
title: "Javascript: definir una función similar a htmlspecialchars de PHP."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a class="on" href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Nov</span><span class="d">10</span><span class="y">2010</span></div><h1 class="nk-title">Javascript: definir una función similar a htmlspecialchars de PHP.<small>10 de noviembre de 2010 · nomikos.org</small></h1></div>
<div class="nk-story">
<p>En los formularios HTML usamos etiquetas INPUT de tipo TEXT para introducir texto:</p>
<div class="codecolorer-container html4strict blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="html4strict codecolorer"><span class="sc2">&lt;<a href="http://december.com/html/4/element/input.html"><span class="kw2">input</span></a> <span class="kw3">type</span><span class="sy0">=</span><span class="st0">"text"</span> <span class="kw3">name</span><span class="sy0">=</span><span class="st0">"mi_texto"</span> <span class="kw3">size</span><span class="sy0">=</span><span class="st0">"40"</span> <span class="kw3">value</span><span class="sy0">=</span><span class="st0">"-texto-aqui-"</span>&gt;</span></div></td></tr></tbody></table></div>
<p>Como fácilmente se ve, si introducimos texto que contenga comillas <b>“</b> o corchetes <b>&lt;, &gt;</b> quebramos el código HTML.</p>
<p>En PHP usamos <a href="http://www.php.net/manual/es/function.htmlspecialchars.php">htmlspecialchars</a> para convertir estos caracteres a entidades HTML.</p>
<p>    * &amp; (ampersand) es &amp;amp;<br/>
    * ” (comilla doble) es &amp;quot;<br/>
    * ‘ (comilla simple) es &amp;#039; (sólo si se especifica)<br/>
    * &lt; (menor que) es &amp;lt;<br/>
    * &gt; (mayor que) es &amp;gt;</p>
<p>En javascript podemos simularlo con expresiones regulares:</p>
<div class="codecolorer-container javascript blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/></div></td><td><div class="javascript codecolorer"><span class="kw2">function</span> htmlspecialcharsPHP<span class="br0">(</span>string<span class="br0">)</span><br/>
<span class="br0">{</span><br/>
    string <span class="sy0">=</span> string.<span class="me1">replace</span><span class="br0">(</span><span class="co2">/&amp;/g</span><span class="sy0">,</span> <span class="st0">'&amp;amp;'</span><span class="br0">)</span><span class="sy0">;</span><br/>
    string <span class="sy0">=</span> string.<span class="me1">replace</span><span class="br0">(</span><span class="co2">/"/g</span><span class="sy0">,</span> <span class="st0">'&amp;quot;'</span><span class="br0">)</span><span class="sy0">;</span><br/>
    string <span class="sy0">=</span> string.<span class="me1">replace</span><span class="br0">(</span><span class="co2">/&lt;/g</span><span class="sy0">,</span> <span class="st0">'&amp;lt;'</span><span class="br0">)</span><span class="sy0">;</span><br/>
    string <span class="sy0">=</span> string.<span class="me1">replace</span><span class="br0">(</span><span class="co2">/&gt;/g</span><span class="sy0">,</span> <span class="st0">'&amp;gt;'</span><span class="br0">)</span><span class="sy0">;</span><br/>
    <span class="kw1">return</span> string<span class="sy0">;</span><br/>
<span class="br0">}</span></div></td></tr></tbody></table></div>
<p>No related posts.</p>
<p class="nk-meta">Publicado en nomikos.org · recuperado de <a href="https://web.archive.org/web/20140702054811/http://nomikos.org/2010/11/javascript-definir-una-funcion-similar-a-htmlspecialchars-de-php/">Wayback Machine</a> (página archivada) · <a href="../../2010.html">más posts de 2010</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2010-11-09-como-forzar-el-cierre-de-aplicaciones-matar-que-no-responden-en-linux/index.html">← Como forzar el cierre de aplicaciones (matar) que no responden en linux.</a><a class="next" href="../2010-11-15-netbeans-creacion-y-uso-de-macros/index.html">Netbeans: creación y uso de macros. →</a></nav>
</div>
