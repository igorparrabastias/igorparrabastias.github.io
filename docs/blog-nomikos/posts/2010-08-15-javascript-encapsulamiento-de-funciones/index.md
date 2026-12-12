---
title: "Javascript: encapsulamiento de funciones."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a class="on" href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Ago</span><span class="d">15</span><span class="y">2010</span></div><h1 class="nk-title">Javascript: encapsulamiento de funciones.<small>15 de agosto de 2010 · nomikos.org</small></h1></div>
<div class="nk-story">
<p>Encapsulamiento es una técnica de programación orientada a objetos que en programación web permite fijar espacios de variables más confiables. Esto es muy necesario para hacer desarrollo con javascript en ambientes de fuente abierta en que muchas personar aportan código. Esto significa evitar hacer caer un programa por usar variables o funciones propias de la plataforma, o que otros programadores, por no hacer esto, han definido en un ambiente global. Seguro que si cometes uno de estos errores te haces famoso de la peor forma dentro de la comunidad en que estés participando. Esto es muy probable, por ejemplo, en plataformas como WordPress o Codeigniter.<br/>
<span id="more-1867"></span><br/>
Te reseño la base de la técnica y tu la adoptas como quieras. En javascript todo es un objeto, incluso las funciones. Por esto puedes construir una única función clase que acceda a todas las funciones que desarrolles, para luego llamarlas como unica_funcion.my_funcion(). En mi caso, nombro esta única función mezclando mi alias y el nombre del proyecto en particular:</p>
<div class="codecolorer-container javascript blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/>12<br/>13<br/></div></td><td><div class="javascript codecolorer"><span class="kw2">var</span> nomikosObjectHelios <span class="sy0">=</span> <span class="br0">{</span><br/>
    <span class="co1">// variable</span><br/>
    <span class="kw2">var</span> aux <span class="sy0">=</span> <span class="nu0">0</span><span class="sy0">;</span><br/>
    <span class="co1">// construcción con jquery para chequear botones tipo radio</span><br/>
    check_radio<span class="sy0">:</span> <span class="kw2">function</span><span class="br0">(</span><span class="br0">)</span> <span class="br0">{</span><br/>
        <span class="kw2">var</span> aux <span class="sy0">=</span> jQuery<span class="br0">(</span><span class="st0">'input:radio[name=main_catID]:checked'</span><span class="br0">)</span>.<span class="me1">val</span><span class="br0">(</span><span class="br0">)</span><span class="sy0">;</span><br/>
        <span class="kw1">return</span> aux<span class="sy0">;</span><br/>
    <span class="br0">}</span><span class="sy0">,</span><br/>
    <span class="co1">// otra función (a continuación de una coma)</span><br/>
    say_hello<span class="sy0">:</span> <span class="kw2">function</span> <span class="br0">(</span><span class="br0">)</span> <span class="br0">{</span><br/>
        <span class="kw3">alert</span><span class="br0">(</span><span class="st0">"hola mundo"</span><span class="br0">)</span><span class="sy0">;</span><br/>
    <span class="br0">}</span><br/>
<span class="br0">}</span></div></td></tr></tbody></table></div>
<p>Luego puedes llamar a todas tus funciones usando el objeto nomikosObjectHelios:</p>
<div class="codecolorer-container javascript blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/></div></td><td><div class="javascript codecolorer">    <span class="kw1">if</span> <span class="br0">(</span>nomikosObjectHelios<span class="br0">)</span><br/>
    <span class="kw1">if</span> <span class="br0">(</span> <span class="sy0">!</span> nomikosObjectHelios.<span class="me1">check_radio</span><span class="br0">(</span><span class="br0">)</span><span class="br0">)</span><span class="br0">{</span><br/>
        <span class="kw3">alert</span><span class="br0">(</span><span class="st0">"No ha elegido categoría"</span><span class="br0">)</span><span class="sy0">;</span><br/>
    <span class="br0">}</span></div></td></tr></tbody></table></div>
<p>No related posts.</p>
<p class="nk-meta">Publicado en nomikos.org · recuperado de <a href="https://web.archive.org/web/20140702054718/http://nomikos.org/2010/08/javascript-encapsulamiento-de-funciones/">Wayback Machine</a> (página archivada) · <a href="../../2010.html">más posts de 2010</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2010-08-15-debugbar-extension-tipo-firebug-para-internet-explorer/index.html">← Debugbar - Extensión tipo Firebug para Internet Explorer.</a><a class="next" href="../2010-08-15-un-excelente-resumen-para-potenciar-tu-ingles/index.html">Un excelente resumen para potenciar tu inglés. →</a></nav>
</div>
