---
title: "Función PHP para depurar."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a class="on" href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Jun</span><span class="y">2010</span></div><h1 class="nk-title">Función PHP para depurar.<small>junio de 2010 · nomikos.org</small></h1></div>
<div class="nk-story">
<p>Tal vez haya una mejor manera, pero este método lo uso hace mucho tiempo.</p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/></div></td><td><div class="php codecolorer"><span class="kw2">function</span> d<span class="br0">(</span><span class="re0">$var</span><span class="sy0">,</span> <span class="re0">$exit</span> <span class="sy0">=</span> <span class="nu0">0</span><span class="br0">)</span><br/>
<span class="br0">{</span><br/>
    <span class="kw1">echo</span> <span class="st_h">'&lt;pre&gt;'</span> <span class="sy0">.</span> <a href="http://www.php.net/var_export"><span class="kw3">var_export</span></a><span class="br0">(</span><span class="re0">$var</span><span class="sy0">,</span> <span class="nu0">1</span><span class="br0">)</span> <span class="sy0">.</span> <span class="st_h">'&lt;/pre&gt;'</span><span class="sy0">;</span><br/>
    <span class="co1">// detener script</span><br/>
    <span class="kw1">if</span> <span class="br0">(</span><span class="re0">$exit</span><span class="br0">)</span><br/>
        <a href="http://www.php.net/exit"><span class="kw3">exit</span></a><span class="sy0">;</span><br/>
<span class="br0">}</span></div></td></tr></tbody></table></div>
<p>Y dices:</p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/>12<br/>13<br/>14<br/>15<br/>16<br/></div></td><td><div class="php codecolorer"><span class="co2"># la puedes aplicar sobre cualquier tipo de variable:<br/>
</span><span class="co2"># enteros, cadenas, objetos, etc...<br/>
</span>d<span class="br0">(</span><span class="re0">$objeto</span><span class="br0">)</span><span class="sy0">;</span><br/>
<br/>
<span class="co2"># resultado de ejemplo:<br/>
</span>stdClass<span class="sy0">::</span>__set_state<span class="br0">(</span><a href="http://www.php.net/array"><span class="kw3">array</span></a><span class="br0">(</span><br/>
   <span class="st_h">'user_login'</span> <span class="sy0">=&gt;</span> <span class="st_h">'admin'</span><span class="sy0">,</span><br/>
   <span class="st_h">'user_email'</span> <span class="sy0">=&gt;</span> <span class="st_h">'direccion@email.com'</span><span class="sy0">,</span><br/>
<span class="br0">)</span><span class="br0">)</span><br/>
<br/>
<span class="re0">$cadena</span> <span class="sy0">=</span> <span class="st_h">'mi cadena'</span><span class="sy0">;</span><br/>
d<span class="br0">(</span><span class="re0">$cadena</span><span class="sy0">,</span><span class="nu0">1</span><span class="br0">)</span><span class="sy0">;</span><br/>
<br/>
<span class="co2"># resultado de ejemplo:<br/>
</span><span class="st_h">'mi cadena'</span><br/>
<span class="co1">// script detenido</span></div></td></tr></tbody></table></div>
<p>Más adelante me gustaría referirme a <a href="http://www.firephp.org/" target="_blank">firephp</a> que usa la consola de mensajes de <a href="http://getfirebug.com/" target="_blank">firebug</a>. La ventaja que tiene es no interrumpir el flujo del script, especialmente en depuración remota y en sitios online pero yo le veo un par de  desventajas cruciales… Para depuración de verdad: <a href="http://xdebug.org/" target="_blank">xdebug</a>…</p>
<p>No related posts.</p>
<p class="nk-meta">Publicado en nomikos.org · recuperado de <a href="https://web.archive.org/web/20140705074946/http://nomikos.org/2010/06/funcion-php-para-depurar/">Wayback Machine</a> (página archivada) · <a href="../../2010.html">más posts de 2010</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2010-05-31-repositorios-centosplus-y-rpmforgedag-en-centos/index.html">← Yum y repositorios centosplus y RPMforge/DAG en Centos.</a><a class="next" href="../2010-06-00-podcast-indispensables-en-el-botiquin-de-primeros-auxilios-de-todo-programador/index.html">Podcasts indispensables en el botiquín de primeros auxilios de todo programador. →</a></nav>
</div>
