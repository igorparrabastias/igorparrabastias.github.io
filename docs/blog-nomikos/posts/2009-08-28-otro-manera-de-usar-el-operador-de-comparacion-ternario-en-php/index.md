---
title: "Otro manera de usar el operador de comparación ternario en PHP."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a class="on" href="../../2009.html">2009</a><a href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Ago</span><span class="d">28</span><span class="y">2009</span></div><h1 class="nk-title">Otro manera de usar el operador de comparación ternario en PHP.<small>28 de agosto de 2009 · nomikos.info</small></h1></div>
<div class="nk-story">
<p>Agarra tu pecesito y ejecuta esto:</p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/></div></td><td><div class="php codecolorer"><span class="re0">$enviar_a</span> <span class="sy0">=</span> <a href="http://www.php.net/array"><span class="kw3">array</span></a><span class="br0">(</span><span class="br0">)</span><span class="sy0">;</span><br/>
<span class="re0">$ID</span> <span class="sy0">=</span> <span class="st_h">'destinatario'</span><span class="sy0">;</span><br/>
<br/>
<a href="http://www.php.net/var_dump"><span class="kw3">var_dump</span></a><span class="br0">(</span><span class="re0">$enviar_a</span><span class="br0">)</span><span class="sy0">;</span><br/>
<a href="http://www.php.net/in_array"><span class="kw3">in_array</span></a><span class="br0">(</span><span class="re0">$ID</span><span class="sy0">,</span> <span class="re0">$enviar_a</span><span class="br0">)</span> ? <span class="kw4">null</span> <span class="sy0">:</span> <span class="re0">$enviar_a</span><span class="br0">[</span><span class="br0">]</span> <span class="sy0">=</span> <span class="re0">$ID</span><span class="sy0">;</span><br/>
<a href="http://www.php.net/var_dump"><span class="kw3">var_dump</span></a><span class="br0">(</span><span class="re0">$enviar_a</span><span class="br0">)</span><span class="sy0">;</span><br/>
<br/>
<a href="http://www.php.net/exit"><span class="kw3">exit</span></a><span class="sy0">;</span></div></td></tr></tbody></table></div>
<p>Funciona!</p>
<p>Acostumbro a usar el operador ternario “?” para asignar valores. Si no sabes que es esto revisa esto <a href="http://cl.php.net/operators.comparison" target="_blank">Comparison Operators</a> y busca “Ternary Operator”.</p>
<p>En resúmen:</p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="php codecolorer"><span class="re0">$val</span> <span class="sy0">=</span> <span class="re0">$expresion_verdadera</span> ? <span class="st_h">'asignar_este_valor_si_es_verdadera'</span> <span class="sy0">:</span> <span class="st_h">'asignar_este_valor_si_es_falsa'</span><span class="sy0">;</span></div></td></tr></tbody></table></div>
<p>Muchas veces me ha pasado que comienzo a escribirla cuando me doy cuenta  de que no es adecuada. Ej:</p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="php codecolorer"><span class="re0">$enviar_a</span><span class="br0">[</span><span class="br0">]</span> <span class="sy0">=</span> <span class="sy0">!</span> <a href="http://www.php.net/in_array"><span class="kw3">in_array</span></a><span class="br0">(</span><span class="re0">$ID</span><span class="sy0">,</span> <span class="re0">$enviar_a</span><span class="br0">)</span> ? <span class="re0">$ID</span> <span class="sy0">:</span> <span class="sy0">!</span>?<span class="co2">#</span></div></td></tr></tbody></table></div>
<p>con !?# quiero decir que en ese punto me doy cuenta que aqui no habría que usar este operador. Porque que en este caso no quiero asignar nada al array, cierto?</p>
<p>Es decir, traduciendo el anterior código, estamos diciendo: Asignar al array $enviar_a el valor $ID sólo si es ya que no está en él; lógico.</p>
<p>Pero este operador espera que pongas algo en el lugar de !?#, que es el valor que le asignarías al array $enviar_a si es que ya contiene $ID.</p>
<p>Bueno, lo podemos hacer así:</p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="php codecolorer"><span class="sy0">!</span> <a href="http://www.php.net/in_array"><span class="kw3">in_array</span></a><span class="br0">(</span><span class="re0">$ID</span><span class="sy0">,</span> <span class="re0">$enviar_a</span><span class="br0">)</span> ? <span class="re0">$enviar_a</span><span class="br0">[</span><span class="br0">]</span> <span class="sy0">=</span> <span class="re0">$ID</span> <span class="sy0">:</span> <span class="kw4">null</span><span class="sy0">;</span></div></td></tr></tbody></table></div>
<p>Dime que te gustó y te muestro otra construcción tan entretenida y elegantosa como esta. d^^</p>
<p class="nk-meta">Publicado en nomikos.info · recuperado de <a href="https://web.archive.org/web/20110814180402/http://nomikos.info/2009/08/28/otro-manera-de-usar-el-operador-de-comparacion-ternario-en-php.html">Wayback Machine</a> (página archivada) · <a href="../../2009.html">más posts de 2009</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2009-08-20-xml-en-10-puntos-resumen/index.html">← XML en 10 puntos – Resúmen.</a><a class="next" href="../2009-08-30-php-para-nostalgicos-y-con-criterio-formado/index.html">PHP para nostálgicos y con criterio formado. →</a></nav>
</div>
