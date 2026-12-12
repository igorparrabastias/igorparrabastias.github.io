---
title: "PHP: haz que tus funciones siempre devuelvan valores válidos."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a class="on" href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Oct</span><span class="d">28</span><span class="y">2010</span></div><h1 class="nk-title">PHP: haz que tus funciones siempre devuelvan valores válidos.<small>28 de octubre de 2010 · nomikos.org</small></h1></div>
<div class="nk-story">
<p>De esta manera puedes evitar muchos errores especialmente con arrays. Por ejemplo en el siguiente código, el constructor <em>foreach</em> nunca fallará por actuar sobre una variable que no sea un array.</p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/>12<br/></div></td><td><div class="php codecolorer"><span class="kw2">function</span> setGeneralContainer<span class="br0">(</span><span class="br0">)</span><br/>
<span class="br0">{</span><br/>
    <span class="co1">// ... etc ...</span><br/>
    <span class="kw1">return</span> <a href="http://www.php.net/is_array"><span class="kw3">is_array</span></a><span class="br0">(</span><span class="re0">$generalContainer</span><span class="br0">)</span> ? <span class="re0">$generalContainer</span> <span class="sy0">:</span> <a href="http://www.php.net/array"><span class="kw3">array</span></a><span class="br0">(</span><span class="br0">)</span><span class="sy0">;</span><br/>
<span class="br0">}</span><br/>
<br/>
<span class="re0">$generalContainer</span> <span class="sy0">=</span> setGeneralContainer<span class="br0">(</span><span class="br0">)</span><span class="sy0">;</span><br/>
<br/>
<span class="kw1">foreach</span> <span class="br0">(</span><span class="re0">$generalContainer</span> <span class="kw1">as</span> <span class="re0">$container</span><span class="br0">)</span><br/>
<span class="br0">{</span><br/>
    <span class="co1">// ... etc ...</span><br/>
<span class="br0">}</span></div></td></tr></tbody></table></div>
<p><span id="more-1945"></span><br/>
Otras construcciones útiles para devolver siempre números y cadenas de caracteres:</p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/></div></td><td><div class="php codecolorer"><span class="kw2">function</span> setInteger<span class="br0">(</span><span class="br0">)</span><br/>
<span class="br0">{</span><br/>
    <span class="co1">// ... etc ...</span><br/>
    <span class="kw1">return</span> <a href="http://www.php.net/is_integer"><span class="kw3">is_integer</span></a><span class="br0">(</span><span class="re0">$var</span><span class="br0">)</span> ? <span class="re0">$var</span> <span class="sy0">:</span> <span class="nu0">0</span><span class="sy0">;</span><br/>
<span class="br0">}</span><br/>
<br/>
<span class="kw2">function</span> setString<span class="br0">(</span><span class="br0">)</span><br/>
<span class="br0">{</span><br/>
    <span class="co1">// ... etc ...</span><br/>
    <span class="kw1">return</span> <a href="http://www.php.net/is_string"><span class="kw3">is_string</span></a><span class="br0">(</span><span class="re0">$var</span><span class="br0">)</span> ? <span class="re0">$var</span> <span class="sy0">:</span> <span class="st_h">''</span><span class="sy0">;</span><br/>
<span class="br0">}</span></div></td></tr></tbody></table></div>
<p>No related posts.</p>
<p class="nk-meta">Publicado en nomikos.org · recuperado de <a href="https://web.archive.org/web/20140701215141/http://nomikos.org/2010/10/php-haz-que-tus-funciones-siempre-devuelvan-valores-validos/">Wayback Machine</a> (página archivada) · <a href="../../2010.html">más posts de 2010</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2010-10-27-jquery-como-averiguar-si-existe-un-elemento-con-id-predeterminado/index.html">← jQuery: como averiguar si existe un elemento con &quot;id&quot; predeterminado.</a><a class="next" href="../2010-10-28-crawl-video-test/index.html">Video crawler test 1 →</a></nav>
</div>
