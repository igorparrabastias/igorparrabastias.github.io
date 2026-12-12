---
title: "PHP: funciones anónimas en PHP (5.3+)."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a class="on" href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Oct</span><span class="d">29</span><span class="y">2010</span></div><h1 class="nk-title">PHP: funciones anónimas en PHP (5.3+).<small>29 de octubre de 2010 · nomikos.org</small></h1></div>
<div class="nk-story">
<p>En el post <a href="../2010-10-29-php-como-ordenar-array-multidimensionales/index.html">como ordenar array multidimensionales</a> usamos una función definida por el usuario para ordenar una array de 3 dimensiones.</p>
<p>A esta función le pusimos el esclarecedor nombre <em>miFuncionParaOrdenar</em>. Pero la verdad es que este nombre está demás si sólo queremos usar esta función en este caso en particular, es decir, es seguro que esta función no la usaremos en ninguna otra parte del script, pues sólo es para ordenar el tipo particular de array para la cual la creamos.<br/>
<span id="more-1983"></span><br/>
Luego evitemos ponerle nombre y de paso simplificamos el código, lo hacemos menos propenso a errores y por supuesto, queda más cachondo.</p>
<p>Usemos una función anónima (sin nombre) de esta manera:</p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/></div></td><td><div class="php codecolorer"><a href="http://www.php.net/usort"><span class="kw3">usort</span></a><span class="br0">(</span><span class="re0">$generalContainer</span><span class="sy0">,</span> <span class="kw2">function</span><span class="br0">(</span><span class="re0">$container1</span><span class="sy0">,</span> <span class="re0">$container2</span><span class="br0">)</span><br/>
<span class="br0">{</span><br/>
    <span class="kw1">if</span> <span class="br0">(</span><span class="re0">$container1</span><span class="br0">[</span><span class="st_h">'pos'</span><span class="br0">]</span> <span class="sy0">==</span> <span class="re0">$container2</span><span class="br0">[</span><span class="st_h">'pos'</span><span class="br0">]</span><span class="br0">)</span><br/>
    <span class="br0">{</span><br/>
        <span class="kw1">return</span> <span class="nu0">0</span><span class="sy0">;</span><br/>
    <span class="br0">}</span><br/>
<br/>
    <span class="kw1">return</span> <span class="re0">$container1</span><span class="br0">[</span><span class="st_h">'pos'</span><span class="br0">]</span> <span class="sy0">&lt;</span> <span class="re0">$container2</span><span class="br0">[</span><span class="st_h">'pos'</span><span class="br0">]</span> ? <span class="sy0">-</span><span class="nu0">1</span> <span class="sy0">:</span> <span class="nu0">1</span><span class="sy0">;</span><br/>
<span class="br0">}</span><span class="br0">)</span><span class="sy0">;</span></div></td></tr></tbody></table></div>
<p><strong>Nota:</strong> Sólo en PHP 5.3+</p>
<p>No related posts.</p>
<p class="nk-meta">Publicado en nomikos.org · recuperado de <a href="https://web.archive.org/web/20140701214435/http://nomikos.org/2010/10/php-funciones-anonimas-en-php/">Wayback Machine</a> (página archivada) · <a href="../../2010.html">más posts de 2010</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2010-10-29-php-codigo-para-extraer-algunos-contenidos-de-una-pagina-web-mediante-expresiones-regulares/index.html">← PHP: código para extraer algunos contenidos basados en etiquetas HTML o de clases de una pagina web mediante expresiones regulares.</a><a class="next" href="../2010-11-00-mysql-hacer-comentarios-dentro-de-las-consultas/index.html">MySQL: hacer comentarios dentro de las consultas. →</a></nav>
</div>
