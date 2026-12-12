---
title: "Uso de URLs personalizados para plugins de wordpress."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a class="on" href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Jun</span><span class="d">9</span><span class="y">2010</span></div><h1 class="nk-title">Uso de URLs personalizados para plugins de wordpress.<small>9 de junio de 2010 · nomikos.org</small></h1></div>
<div class="nk-story">
<p>En <a href="../2009-07-14-creacion-de-urls-personalizados-para-plugins-de-wordpress-wp-rewrite/index.html">creación de URLs personalizados para plugins de wordpress.</a> faltó una parte muy importante. Como acceder a estas nuevas variables. Yo me hice un buen lío para obtenerlas en los últimos plugins que hice.</p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/>12<br/>13<br/>14<br/>15<br/>16<br/>17<br/>18<br/>19<br/>20<br/>21<br/>22<br/>23<br/>24<br/>25<br/>26<br/>27<br/>28<br/></div></td><td><div class="php codecolorer"><span class="kw2">function</span> set_my_props<span class="br0">(</span><span class="re0">$name</span><span class="br0">)</span><br/>
<span class="br0">{</span><br/>
    <span class="kw1">if</span> <span class="br0">(</span><span class="re0">$_POST</span><span class="br0">[</span><span class="re0">$name</span><span class="br0">]</span><span class="br0">)</span><br/>
    <span class="br0">{</span><br/>
        <span class="kw1">return</span> <span class="re0">$_POST</span><span class="br0">[</span><span class="re0">$name</span><span class="br0">]</span><span class="sy0">;</span><br/>
    <span class="br0">}</span><br/>
    <span class="kw1">else</span> <span class="kw1">if</span> <span class="br0">(</span><span class="re0">$_GET</span><span class="br0">[</span><span class="re0">$name</span><span class="br0">]</span><span class="br0">)</span><br/>
    <span class="br0">{</span><br/>
        <span class="kw1">return</span> <span class="re0">$_GET</span><span class="br0">[</span><span class="re0">$name</span><span class="br0">]</span><span class="sy0">;</span><br/>
    <span class="br0">}</span><br/>
    <span class="kw1">else</span><br/>
    <span class="br0">{</span><br/>
        <span class="re0">$_get</span> <span class="sy0">=</span> <a href="http://www.php.net/explode"><span class="kw3">explode</span></a><span class="br0">(</span><span class="st_h">'/'</span><span class="sy0">,</span> <span class="re0">$_SERVER</span><span class="br0">[</span><span class="st_h">'REQUEST_URI'</span><span class="br0">]</span><span class="br0">)</span><span class="sy0">;</span><br/>
<br/>
        <span class="kw1">for</span> <span class="br0">(</span><span class="re0">$i</span> <span class="sy0">=</span> <a href="http://www.php.net/count"><span class="kw3">count</span></a><span class="br0">(</span><span class="re0">$_get</span><span class="br0">)</span><span class="sy0">;</span> <span class="re0">$i</span> <span class="sy0">&gt;=</span> <span class="nu0">0</span><span class="sy0">;</span> <span class="re0">$i</span><span class="sy0">--</span><span class="br0">)</span><br/>
        <span class="br0">{</span><br/>
            <span class="kw1">if</span> <span class="br0">(</span><span class="re0">$name</span> <span class="sy0">==</span> <span class="re0">$_get</span><span class="br0">[</span><span class="re0">$i</span><span class="br0">]</span><span class="br0">)</span><br/>
            <span class="br0">{</span><br/>
                <span class="kw1">return</span> <span class="re0">$_get</span><span class="br0">[</span><span class="re0">$i</span> <span class="sy0">+</span> <span class="nu0">1</span><span class="br0">]</span><span class="sy0">;</span><br/>
            <span class="br0">}</span><br/>
        <span class="br0">}</span><br/>
    <span class="br0">}</span><br/>
<br/>
    <span class="kw1">return</span> <span class="st_h">''</span><span class="sy0">;</span><br/>
<span class="br0">}</span><br/>
<br/>
<span class="co2"># cuanto vale stage?<br/>
</span><span class="re0">$stage</span> <span class="sy0">=</span> set_my_props<span class="br0">(</span><span class="st_h">'stage'</span><span class="br0">)</span><span class="sy0">;</span></div></td></tr></tbody></table></div>
<p>Ahora que no tengo tanto apuro me puse a buscar una forma menos estresante. Y claro que la hay! Usando <a href="http://codex.wordpress.org/Function_Reference/get_query_var" target="_blank">get_query_var</a>:</p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="php codecolorer"><span class="re0">$stage</span> <span class="sy0">=</span> get_query_var<span class="br0">(</span><span class="st_h">'stage'</span><span class="br0">)</span><span class="sy0">;</span></div></td></tr></tbody></table></div>
<p>OBS: Pero debes hacer todo esto antes: <a href="../2009-07-14-creacion-de-urls-personalizados-para-plugins-de-wordpress-wp-rewrite/index.html">creación de URLs personalizados para plugins de wordpress.</a>.-</p>
<p>· · ·</p>
<p><img alt="" class="alignnone" height="42" loading="lazy" src="img/ext-c40b2bddaa43.gif" width="31"/> <em>Empiezo a sentir como me cuelgan un par de orejas bien largas y dobladas para adelante.</em></p>
<p>No related posts.</p>
<p class="nk-meta">Publicado en nomikos.org · recuperado de <a href="https://web.archive.org/web/20140701073348/http://nomikos.org/2010/06/uso-de-urls-personalizados-para-plugins-de-wordpress/">Wayback Machine</a> (página archivada) · <a href="../../2010.html">más posts de 2010</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2010-06-08-midnight-commander-abrir-archivos-con-tus-programas-favoritos-caso-de-estudio-geany-para-archivos-php/index.html">← midnight-commander - Abrir archivos con tus programas favoritos. Caso de estudio: geany para archivos PHP.</a><a class="next" href="../2010-06-09-phpmyadmin-mostrar-todos-los-registros-y-otras-configuraciones-ocultas/index.html">phpMyAdmin: mostrar todos los registros y otras configuraciones ocultas. →</a></nav>
</div>
