---
title: "jQuery: como averiguar si existe un elemento con \"id\" predeterminado."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a class="on" href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Oct</span><span class="d">27</span><span class="y">2010</span></div><h1 class="nk-title">jQuery: como averiguar si existe un elemento con &quot;id&quot; predeterminado.<small>27 de octubre de 2010 · nomikos.org</small></h1></div>
<div class="nk-story">
<p>Una característica fundamental de jQuery es que todos sus métodos o funciones siempre devuelven un array. Y los elementos de un array de pueden contar con la propiedad “length” del array.</p>
<p>Luego para preguntar is existe un id predeterminado llamado, por ejemplo: idTest, dices:</p>
<div class="codecolorer-container javascript blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/></div></td><td><div class="javascript codecolorer"><span class="kw1">if</span> <span class="br0">(</span>jQuery<span class="br0">(</span><span class="st0">'#idTest'</span><span class="br0">)</span>.<span class="me1">length</span><span class="br0">)</span><br/>
<span class="br0">{</span><br/>
    <span class="kw3">alert</span><span class="br0">(</span><span class="st0">'id="idTest" existe en alguna parte del documento'</span><span class="br0">)</span><br/>
<span class="br0">}</span></div></td></tr></tbody></table></div>
<p><span id="more-1932"></span></p>
<h2>Ejemplo: Buscar un elemento con id=idVideo y si no existe crearlo.</h2>
<p></p>
<div class="codecolorer-container javascript blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/>12<br/>13<br/>14<br/>15<br/>16<br/>17<br/>18<br/></div></td><td><div class="javascript codecolorer">jQuery<span class="br0">(</span>document<span class="br0">)</span>.<span class="me1">ready</span><span class="br0">(</span><span class="kw2">function</span><span class="br0">(</span>$<span class="br0">)</span><span class="br0">{</span><br/>
    <span class="kw2">var</span> output_video_list <span class="sy0">=</span> document.<span class="me1">getElementById</span><span class="br0">(</span><span class="st0">'nomikos_video_list'</span><span class="br0">)</span><span class="sy0">;</span><br/>
    <span class="kw2">var</span> newdiv<span class="sy0">;</span><br/>
    <span class="kw1">if</span> <span class="br0">(</span> <span class="sy0">!</span> $<span class="br0">(</span><span class="st0">'#idVideo'</span><span class="br0">)</span>.<span class="me1">length</span><span class="br0">)</span><br/>
    <span class="br0">{</span><br/>
        <span class="co1">// crear un elemento div y asignarlo a la variable newdiv</span><br/>
        newdiv <span class="sy0">=</span> document.<span class="me1">createElement</span><span class="br0">(</span><span class="st0">'div'</span><span class="br0">)</span><span class="sy0">;</span><br/>
        <span class="co1">// asignarle id=idTest</span><br/>
        newdiv.<span class="me1">id</span> <span class="sy0">=</span> <span class="st0">'idVideo'</span><span class="sy0">;</span><br/>
        <span class="co1">// anexar div al documento</span><br/>
        output_video_list.<span class="me1">appendChild</span><span class="br0">(</span>newdiv<span class="br0">)</span><span class="sy0">;</span><br/>
    <span class="br0">}</span><br/>
    <span class="kw1">else</span><br/>
    <span class="br0">{</span><br/>
        <span class="co1">// Asignar el elemento con id=idTest a la variable newdiv</span><br/>
        newdiv <span class="sy0">=</span> document.<span class="me1">getElementById</span><span class="br0">(</span><span class="st0">'idVideo'</span><span class="br0">)</span><span class="sy0">;</span><br/>
    <span class="br0">}</span><br/>
<span class="br0">}</span><span class="br0">)</span><span class="sy0">;</span></div></td></tr></tbody></table></div>
<p>No related posts.</p>
<p class="nk-meta">Publicado en nomikos.org · recuperado de <a href="https://web.archive.org/web/20140702162241/http://nomikos.org/2010/10/jquery-como-averiguar-si-existe-un-elemento-con-id-predeterminado/">Wayback Machine</a> (página archivada) · <a href="../../2010.html">más posts de 2010</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2010-10-26-javascript-definir-una-funcion-similar-a-trim-de-php/index.html">← Javascript: definir una función similar a trim de PHP.</a><a class="next" href="../2010-10-28-php-haz-que-tus-funciones-siempre-devuelvan-valores-validos/index.html">PHP: haz que tus funciones siempre devuelvan valores válidos. →</a></nav>
</div>
