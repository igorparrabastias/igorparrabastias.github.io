---
title: "Javascript: definir una función similar a trim de PHP."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a class="on" href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Oct</span><span class="d">26</span><span class="y">2010</span></div><h1 class="nk-title">Javascript: definir una función similar a trim de PHP.<small>26 de octubre de 2010 · nomikos.org</small></h1></div>
<div class="nk-story">
<p>En PHP usamos <a href="http://www.php.net/manual/es/function.trim.php">trim</a> para sacar los espacios en blanco del comienzo y final de una cadena. También actúa sobre saltos de línea y tabs.</p>
<p>En javascript podemos simularlo con expresiones regulares:</p>
<div class="codecolorer-container javascript blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/></div></td><td><div class="javascript codecolorer"><span class="kw2">function</span> trimPHP<span class="br0">(</span>string<span class="br0">)</span><br/>
<span class="br0">{</span><br/>
    <span class="kw1">return</span> string.<span class="me1">replace</span><span class="br0">(</span><span class="co2">/^s*|s*$/g</span><span class="sy0">,</span> <span class="st0">''</span><span class="br0">)</span><span class="sy0">;</span><br/>
<span class="br0">}</span></div></td></tr></tbody></table></div>
<p>No related posts.</p>
<p class="nk-meta">Publicado en nomikos.org · recuperado de <a href="https://web.archive.org/web/20140702084542/http://nomikos.org/2010/10/javascript-definir-una-funcion-similar-a-trim-de-php/">Wayback Machine</a> (página archivada) · <a href="../../2010.html">más posts de 2010</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2010-10-25-netbeans-te-ayuda-a-hacer-mejores-scripts-con-javascript-y-jquery/index.html">← Netbeans te ayuda a hacer mejores scripts con javascript y jQuery.</a><a class="next" href="../2010-10-27-jquery-como-averiguar-si-existe-un-elemento-con-id-predeterminado/index.html">jQuery: como averiguar si existe un elemento con &quot;id&quot; predeterminado. →</a></nav>
</div>
