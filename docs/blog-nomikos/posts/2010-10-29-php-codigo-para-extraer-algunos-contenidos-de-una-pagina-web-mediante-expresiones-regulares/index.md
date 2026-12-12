---
title: "PHP: código para extraer algunos contenidos basados en etiquetas HTML o de clases de una pagina web mediante expresiones regulares."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a class="on" href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Oct</span><span class="d">29</span><span class="y">2010</span></div><h1 class="nk-title">PHP: código para extraer algunos contenidos basados en etiquetas HTML o de clases de una pagina web mediante expresiones regulares.<small>29 de octubre de 2010 · nomikos.org</small></h1></div>
<div class="nk-story">
<p>Supongamos que necesitas extraer contenido de una página web que se encuentre dentro de etiquetas HTML como</p>
<div class="codecolorer-container html4strict blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="html4strict codecolorer"><span class="sc2">&lt;<a href="http://december.com/html/4/element/b.html"><span class="kw2">b</span></a>&gt;</span>...<span class="sc2">&lt;<span class="sy0">/</span><a href="http://december.com/html/4/element/b.html"><span class="kw2">b</span></a>&gt;</span>, <span class="sc2">&lt;<a href="http://december.com/html/4/element/a.html"><span class="kw2">a</span></a> <span class="kw3">href</span><span class="sy0">=</span><span class="st0">""</span>&gt;</span>...<span class="sc2">&lt;<span class="sy0">/</span><a href="http://december.com/html/4/element/a.html"><span class="kw2">a</span></a>&gt;</span>, etc,</div></td></tr></tbody></table></div>
<p>o definidas por una clase como, por ejemplo:</p>
<div class="codecolorer-container html4strict blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="html4strict codecolorer"><span class="sc2">&lt;<a href="http://december.com/html/4/element/div.html"><span class="kw2">div</span></a> <span class="kw3">class</span><span class="sy0">=</span><span class="st0">"container_caption"</span>&gt;</span>...<span class="sc2">&lt;<span class="sy0">/</span><a href="http://december.com/html/4/element/div.html"><span class="kw2">div</span></a>&gt;</span></div></td></tr></tbody></table></div>
<p>La siguiente imagen muestra una interfaz para elegir estas opciones:</p>
<p><a href="img/765ffe40d9.png"><img alt="" class="aligncenter size-full wp-image-1993" height="142" loading="lazy" src="img/765ffe40d9.png" title="tag-type-selection" width="440"/></a><br/>
<span id="more-1992"></span></p>
<hr/>
<p>No explicaré esta función, pero atrévete a usarla y/o modificarla. Hará exactamente lo que suponemos + arriba:</p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/>12<br/></div></td><td><div class="php codecolorer"><span class="kw1">if</span> <span class="br0">(</span><span class="re0">$input</span><span class="br0">[</span><span class="st_h">'tag_category_type'</span><span class="br0">]</span> <span class="sy0">==</span> <span class="st_h">'HTML_tag'</span><span class="br0">)</span><br/>
<span class="br0">{</span><br/>
    <span class="re0">$regExp</span> <span class="sy0">=</span> <span class="st0">"/&lt;<span class="es4">{$input['tag_category']}</span>[^&gt;]*&gt;(.*?)<br/>
              &lt;/<span class="es4">{$input['tag_category']}</span>&gt;/si"</span><span class="sy0">;</span><br/>
    <a href="http://www.php.net/preg_match_all"><span class="kw3">preg_match_all</span></a><span class="br0">(</span><span class="re0">$regExp</span><span class="sy0">,</span> <span class="re0">$page</span><span class="sy0">,</span> <span class="re0">$recordsMatch</span><span class="sy0">,</span> PREG_SET_ORDER<span class="br0">)</span><span class="sy0">;</span><br/>
<span class="br0">}</span><br/>
<span class="kw1">else</span><br/>
<span class="br0">{</span><br/>
    <span class="re0">$regExp</span> <span class="sy0">=</span> <span class="st0">"/&lt;(w+)[^&gt;]*<span class="es4">{$input['tag_category_type']}</span>=['"</span><span class="br0">]</span>?<br/>
              <span class="br0">{</span><span class="re0">$input</span><span class="br0">[</span><span class="st_h">'tag_category'</span><span class="br0">]</span><span class="br0">}</span><span class="br0">[</span><span class="st_h">'"]?[^&gt;]*&gt;(.*?)&lt;/1&gt;/si";<br/>
    preg_match_all($regExp, $page, $recordsMatch, PREG_SET_ORDER);<br/>
}</span></div></td></tr></tbody></table></div>
<p>Los  contenidos quedarán en la variable $recordsMatch.</p>
<p>$page debe contener todo el código de la página y puede ser obtenido mediante <a href="http://php.net/manual/es/function.file-get-contents.php">file_get_contents</a> o mejor <a href="http://es.wikipedia.org/wiki/CURL">cURL</a>, pero esa es otra historia. Aquí lo que quiero mostrar es esta construcción que me dejo muy satisfecho. Con gusto responderé dudas al respecto.</p>
<p>No related posts.</p>
<p class="nk-meta">Publicado en nomikos.org · recuperado de <a href="https://web.archive.org/web/20140701165657/http://nomikos.org/2010/10/php-codigo-para-extraer-algunos-contenidos-de-una-pagina-web-mediante-expresiones-regulares/">Wayback Machine</a> (página archivada) · <a href="../../2010.html">más posts de 2010</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2010-10-29-php-como-ordenar-array-multidimensionales/index.html">← PHP: como ordenar array multidimensionales.</a><a class="next" href="../2010-10-29-php-funciones-anonimas-en-php/index.html">PHP: funciones anónimas en PHP (5.3+). →</a></nav>
</div>
