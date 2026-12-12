---
title: "PHP: como ordenar array multidimensionales."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a class="on" href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Oct</span><span class="d">29</span><span class="y">2010</span></div><h1 class="nk-title">PHP: como ordenar array multidimensionales.<small>29 de octubre de 2010 · nomikos.org</small></h1></div>
<div class="nk-story">
<h2>Caso trivial: ordenar un array simple:</h2>
<p>Lo usual es ordenar arrays simples como por ejemplo, por orden alfabético. Para eso usamos <em>sort()</em>:</p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/>12<br/>13<br/>14<br/>15<br/></div></td><td><div class="php codecolorer"><span class="re0">$frutas</span> <span class="sy0">=</span> <a href="http://www.php.net/array"><span class="kw3">array</span></a> <span class="br0">(</span><br/>
  <span class="nu0">0</span> <span class="sy0">=&gt;</span> <span class="st_h">'manzanas'</span><span class="sy0">,</span><br/>
  <span class="nu0">1</span> <span class="sy0">=&gt;</span> <span class="st_h">'ciruelas'</span><span class="sy0">,</span><br/>
  <span class="nu0">2</span> <span class="sy0">=&gt;</span> <span class="st_h">'peras'</span><span class="sy0">,</span><br/>
  <span class="nu0">3</span> <span class="sy0">=&gt;</span> <span class="st_h">'duraznos'</span><span class="sy0">,</span><br/>
<span class="br0">)</span><br/>
<br/>
<a href="http://www.php.net/sort"><span class="kw3">sort</span></a><span class="br0">(</span><span class="re0">$frutas</span><span class="br0">)</span><span class="sy0">;</span><br/>
<br/>
<span class="re0">$frutas</span> <span class="sy0">=</span> <a href="http://www.php.net/array"><span class="kw3">array</span></a> <span class="br0">(</span><br/>
  <span class="nu0">0</span> <span class="sy0">=&gt;</span> <span class="st_h">'ciruelas'</span><span class="sy0">,</span><br/>
  <span class="nu0">1</span> <span class="sy0">=&gt;</span> <span class="st_h">'duraznos'</span><span class="sy0">,</span><br/>
  <span class="nu0">2</span> <span class="sy0">=&gt;</span> <span class="st_h">'manzanas'</span><span class="sy0">,</span><br/>
  <span class="nu0">3</span> <span class="sy0">=&gt;</span> <span class="st_h">'peras'</span><span class="sy0">,</span><br/>
<span class="br0">)</span></div></td></tr></tbody></table></div>
<p><span id="more-1973"></span><br/>
</p>
<h2>Caso complejo: ordenar una array de 3 dimensiones:</h2>
<p>Aquí tenemos un array de 3 dimensiones: Un array (<em>$generalContainer</em>) que contiene arrays con los elementos <em>type, data y pos</em> de los cuales <em>data</em> es a su vez un array.</p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/>12<br/>13<br/>14<br/>15<br/>16<br/>17<br/>18<br/>19<br/>20<br/>21<br/>22<br/>23<br/>24<br/>25<br/>26<br/>27<br/>28<br/>29<br/>30<br/>31<br/>32<br/>33<br/>34<br/>35<br/>36<br/>37<br/>38<br/>39<br/>40<br/>41<br/>42<br/>43<br/>44<br/>45<br/>46<br/>47<br/>48<br/>49<br/>50<br/>51<br/>52<br/>53<br/>54<br/>55<br/>56<br/>57<br/>58<br/>59<br/>60<br/>61<br/>62<br/>63<br/>64<br/>65<br/>66<br/>67<br/>68<br/></div></td><td><div class="php codecolorer"><span class="re0">$generalContainer</span> <span class="sy0">=</span> <a href="http://www.php.net/array"><span class="kw3">array</span></a> <span class="br0">(</span><br/>
  <span class="nu0">0</span> <span class="sy0">=&gt;</span><br/>
  <a href="http://www.php.net/array"><span class="kw3">array</span></a> <span class="br0">(</span><br/>
    <span class="st_h">'type'</span> <span class="sy0">=&gt;</span> <span class="st_h">'video'</span><span class="sy0">,</span><br/>
    <span class="st_h">'data'</span> <span class="sy0">=&gt;</span><br/>
    <a href="http://www.php.net/array"><span class="kw3">array</span></a> <span class="br0">(</span><br/>
      <span class="nu0">0</span> <span class="sy0">=&gt;</span> <span class="st_h">'&lt;embed src="http://www.youtube.com/v/q0IlJ_oLPoE'</span><span class="sy0">,</span><br/>
      <span class="nu0">1</span> <span class="sy0">=&gt;</span> <span class="st_h">'http://www.youtube.com/v/q0IlJ_oLPoE'</span><span class="sy0">,</span><br/>
      <span class="nu0">2</span> <span class="sy0">=&gt;</span> <span class="st_h">'q0IlJ_oLPoE'</span><span class="sy0">,</span><br/>
    <span class="br0">)</span><span class="sy0">,</span><br/>
    <span class="st_h">'pos'</span> <span class="sy0">=&gt;</span> <span class="nu0">11272</span><span class="sy0">,</span><br/>
  <span class="br0">)</span><span class="sy0">,</span><br/>
  <span class="nu0">1</span> <span class="sy0">=&gt;</span><br/>
  <a href="http://www.php.net/array"><span class="kw3">array</span></a> <span class="br0">(</span><br/>
    <span class="st_h">'type'</span> <span class="sy0">=&gt;</span> <span class="st_h">'video'</span><span class="sy0">,</span><br/>
    <span class="st_h">'data'</span> <span class="sy0">=&gt;</span><br/>
    <a href="http://www.php.net/array"><span class="kw3">array</span></a> <span class="br0">(</span><br/>
      <span class="nu0">0</span> <span class="sy0">=&gt;</span> <span class="st_h">'&lt;embed src="http://www.youtube.com/v/FHixChYgGRI'</span><span class="sy0">,</span><br/>
      <span class="nu0">1</span> <span class="sy0">=&gt;</span> <span class="st_h">'http://www.youtube.com/v/FHixChYgGRI'</span><span class="sy0">,</span><br/>
      <span class="nu0">2</span> <span class="sy0">=&gt;</span> <span class="st_h">'FHixChYgGRI'</span><span class="sy0">,</span><br/>
    <span class="br0">)</span><span class="sy0">,</span><br/>
    <span class="st_h">'pos'</span> <span class="sy0">=&gt;</span> <span class="nu0">19707</span><span class="sy0">,</span><br/>
  <span class="br0">)</span><span class="sy0">,</span><br/>
  <span class="nu0">2</span> <span class="sy0">=&gt;</span><br/>
  <a href="http://www.php.net/array"><span class="kw3">array</span></a> <span class="br0">(</span><br/>
    <span class="st_h">'type'</span> <span class="sy0">=&gt;</span> <span class="st_h">'title'</span><span class="sy0">,</span><br/>
    <span class="st_h">'data'</span> <span class="sy0">=&gt;</span><br/>
    <a href="http://www.php.net/array"><span class="kw3">array</span></a> <span class="br0">(</span><br/>
      <span class="nu0">0</span> <span class="sy0">=&gt;</span> <span class="st_h">'&lt;a href="http://nomikos.org/2010/10/28/crawl-video-test.html" rel="bookmark"&gt;Video crawler test 1&lt;/a&gt;'</span><span class="sy0">,</span><br/>
      <span class="nu0">1</span> <span class="sy0">=&gt;</span> <span class="st_h">'a'</span><span class="sy0">,</span><br/>
      <span class="nu0">2</span> <span class="sy0">=&gt;</span> <span class="st_h">'Video crawler test 1'</span><span class="sy0">,</span><br/>
    <span class="br0">)</span><span class="sy0">,</span><br/>
    <span class="st_h">'pos'</span> <span class="sy0">=&gt;</span> <span class="nu0">10622</span><span class="sy0">,</span><br/>
  <span class="br0">)</span><span class="sy0">,</span><br/>
  <span class="nu0">3</span> <span class="sy0">=&gt;</span><br/>
  <a href="http://www.php.net/array"><span class="kw3">array</span></a> <span class="br0">(</span><br/>
    <span class="st_h">'type'</span> <span class="sy0">=&gt;</span> <span class="st_h">'category'</span><span class="sy0">,</span><br/>
    <span class="st_h">'data'</span> <span class="sy0">=&gt;</span><br/>
    <a href="http://www.php.net/array"><span class="kw3">array</span></a> <span class="br0">(</span><br/>
      <span class="nu0">0</span> <span class="sy0">=&gt;</span> <span class="st_h">'&lt;a href="http://nomikos.org/category/jquery-y-oop-javascript" title="View all posts in jQuery y OOP Javascript" rel="category tag"&gt;jQuery y OOP Javascript&lt;/a&gt;'</span><span class="sy0">,</span><br/>
      <span class="nu0">1</span> <span class="sy0">=&gt;</span> <span class="st_h">'a'</span><span class="sy0">,</span><br/>
      <span class="nu0">2</span> <span class="sy0">=&gt;</span> <span class="st_h">'jQuery y OOP Javascript'</span><span class="sy0">,</span><br/>
    <span class="br0">)</span><span class="sy0">,</span><br/>
    <span class="st_h">'pos'</span> <span class="sy0">=&gt;</span> <span class="nu0">9654</span><span class="sy0">,</span><br/>
  <span class="br0">)</span><span class="sy0">,</span><br/>
  <span class="nu0">4</span> <span class="sy0">=&gt;</span><br/>
  <a href="http://www.php.net/array"><span class="kw3">array</span></a> <span class="br0">(</span><br/>
    <span class="st_h">'type'</span> <span class="sy0">=&gt;</span> <span class="st_h">'category'</span><span class="sy0">,</span><br/>
    <span class="st_h">'data'</span> <span class="sy0">=&gt;</span><br/>
    <a href="http://www.php.net/array"><span class="kw3">array</span></a> <span class="br0">(</span><br/>
      <span class="nu0">0</span> <span class="sy0">=&gt;</span> <span class="st_h">'&lt;a href="http://nomikos.org/category/personal" title="View all posts in Personal" rel="category tag"&gt;Personal&lt;/a&gt;'</span><span class="sy0">,</span><br/>
      <span class="nu0">1</span> <span class="sy0">=&gt;</span> <span class="st_h">'a'</span><span class="sy0">,</span><br/>
      <span class="nu0">2</span> <span class="sy0">=&gt;</span> <span class="st_h">'Personal'</span><span class="sy0">,</span><br/>
    <span class="br0">)</span><span class="sy0">,</span><br/>
    <span class="st_h">'pos'</span> <span class="sy0">=&gt;</span> <span class="nu0">12005</span><span class="sy0">,</span><br/>
  <span class="br0">)</span><span class="sy0">,</span><br/>
  <span class="nu0">5</span> <span class="sy0">=&gt;</span><br/>
  <a href="http://www.php.net/array"><span class="kw3">array</span></a> <span class="br0">(</span><br/>
    <span class="st_h">'type'</span> <span class="sy0">=&gt;</span> <span class="st_h">'tag'</span><span class="sy0">,</span><br/>
    <span class="st_h">'data'</span> <span class="sy0">=&gt;</span><br/>
    <a href="http://www.php.net/array"><span class="kw3">array</span></a> <span class="br0">(</span><br/>
      <span class="nu0">0</span> <span class="sy0">=&gt;</span> <span class="st_h">'&lt;a href="http://nomikos.org/tag/video" rel="tag"&gt;video&lt;/a&gt;'</span><span class="sy0">,</span><br/>
      <span class="nu0">1</span> <span class="sy0">=&gt;</span> <span class="st_h">'a'</span><span class="sy0">,</span><br/>
      <span class="nu0">2</span> <span class="sy0">=&gt;</span> <span class="st_h">'video'</span><span class="sy0">,</span><br/>
    <span class="br0">)</span><span class="sy0">,</span><br/>
    <span class="st_h">'pos'</span> <span class="sy0">=&gt;</span> <span class="nu0">8195</span><span class="sy0">,</span><br/>
  <span class="br0">)</span><span class="sy0">,</span><br/>
<span class="br0">)</span></div></td></tr></tbody></table></div>
<p>Ahora queremos ordenar este array por el elemento numérico <em>pos</em>.</p>
<p></p>
<h2>Solución usando usort():</h2>
<p>Para esto usamos <em>usort()</em>. La <em>u</em> se refiere a <em>user defined function</em> o sea ordenar mediante una función definida por el  usuario.</p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/>12<br/></div></td><td><div class="php codecolorer"><a href="http://www.php.net/usort"><span class="kw3">usort</span></a><span class="br0">(</span><span class="re0">$generalContainer</span><span class="sy0">,</span> <span class="st_h">'miFuncionParaOrdenar'</span><span class="br0">)</span><span class="sy0">;</span><br/>
<br/>
<span class="co1">// y aquí definimos nuestra función:</span><br/>
<span class="kw2">function</span> miFuncionParaOrdenar <span class="br0">(</span><span class="re0">$container1</span><span class="sy0">,</span> <span class="re0">$container2</span><span class="br0">)</span><br/>
<span class="br0">{</span><br/>
    <span class="kw1">if</span> <span class="br0">(</span><span class="re0">$container1</span><span class="br0">[</span><span class="st_h">'pos'</span><span class="br0">]</span> <span class="sy0">==</span> <span class="re0">$container2</span><span class="br0">[</span><span class="st_h">'pos'</span><span class="br0">]</span><span class="br0">)</span><br/>
    <span class="br0">{</span><br/>
        <span class="kw1">return</span> <span class="nu0">0</span><span class="sy0">;</span><br/>
    <span class="br0">}</span><br/>
<br/>
    <span class="kw1">return</span> <span class="re0">$container1</span><span class="br0">[</span><span class="st_h">'pos'</span><span class="br0">]</span> <span class="sy0">&lt;</span> <span class="re0">$container2</span><span class="br0">[</span><span class="st_h">'pos'</span><span class="br0">]</span> ? <span class="sy0">-</span><span class="nu0">1</span> <span class="sy0">:</span> <span class="nu0">1</span><span class="sy0">;</span><br/>
<span class="br0">}</span></div></td></tr></tbody></table></div>
<p>Esta función siempre debe similar a esta. Compara de a dos datos cada vez:</p>
<li> si son iguales devuelve 0</li>
<li> si el primero es menor devuelve -1</li>
<li> si el segundo es menor devuelve 1</li>
<p></p>
<h2>Resultado:</h2>
<p></p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/>12<br/>13<br/>14<br/>15<br/>16<br/>17<br/>18<br/>19<br/>20<br/>21<br/>22<br/>23<br/>24<br/>25<br/>26<br/>27<br/>28<br/>29<br/>30<br/>31<br/>32<br/>33<br/>34<br/>35<br/>36<br/>37<br/>38<br/>39<br/>40<br/>41<br/>42<br/>43<br/>44<br/>45<br/>46<br/>47<br/>48<br/>49<br/>50<br/>51<br/>52<br/>53<br/>54<br/>55<br/>56<br/>57<br/>58<br/>59<br/>60<br/>61<br/>62<br/>63<br/>64<br/>65<br/>66<br/>67<br/>68<br/></div></td><td><div class="php codecolorer"><a href="http://www.php.net/array"><span class="kw3">array</span></a> <span class="br0">(</span><br/>
  <span class="nu0">0</span> <span class="sy0">=&gt;</span> <br/>
  <a href="http://www.php.net/array"><span class="kw3">array</span></a> <span class="br0">(</span><br/>
    <span class="st_h">'type'</span> <span class="sy0">=&gt;</span> <span class="st_h">'tag'</span><span class="sy0">,</span><br/>
    <span class="st_h">'data'</span> <span class="sy0">=&gt;</span> <br/>
    <a href="http://www.php.net/array"><span class="kw3">array</span></a> <span class="br0">(</span><br/>
      <span class="nu0">0</span> <span class="sy0">=&gt;</span> <span class="st_h">'&lt;a href="http://nomikos.org/tag/video" rel="tag"&gt;video&lt;/a&gt;'</span><span class="sy0">,</span><br/>
      <span class="nu0">1</span> <span class="sy0">=&gt;</span> <span class="st_h">'a'</span><span class="sy0">,</span><br/>
      <span class="nu0">2</span> <span class="sy0">=&gt;</span> <span class="st_h">'video'</span><span class="sy0">,</span><br/>
    <span class="br0">)</span><span class="sy0">,</span><br/>
    <span class="st_h">'pos'</span> <span class="sy0">=&gt;</span> <span class="nu0">8195</span><span class="sy0">,</span><br/>
  <span class="br0">)</span><span class="sy0">,</span><br/>
  <span class="nu0">1</span> <span class="sy0">=&gt;</span> <br/>
  <a href="http://www.php.net/array"><span class="kw3">array</span></a> <span class="br0">(</span><br/>
    <span class="st_h">'type'</span> <span class="sy0">=&gt;</span> <span class="st_h">'category'</span><span class="sy0">,</span><br/>
    <span class="st_h">'data'</span> <span class="sy0">=&gt;</span> <br/>
    <a href="http://www.php.net/array"><span class="kw3">array</span></a> <span class="br0">(</span><br/>
      <span class="nu0">0</span> <span class="sy0">=&gt;</span> <span class="st_h">'&lt;a href="http://nomikos.org/category/jquery-y-oop-javascript" title="View all posts in jQuery y OOP Javascript" rel="category tag"&gt;jQuery y OOP Javascript&lt;/a&gt;'</span><span class="sy0">,</span><br/>
      <span class="nu0">1</span> <span class="sy0">=&gt;</span> <span class="st_h">'a'</span><span class="sy0">,</span><br/>
      <span class="nu0">2</span> <span class="sy0">=&gt;</span> <span class="st_h">'jQuery y OOP Javascript'</span><span class="sy0">,</span><br/>
    <span class="br0">)</span><span class="sy0">,</span><br/>
    <span class="st_h">'pos'</span> <span class="sy0">=&gt;</span> <span class="nu0">9654</span><span class="sy0">,</span><br/>
  <span class="br0">)</span><span class="sy0">,</span><br/>
  <span class="nu0">2</span> <span class="sy0">=&gt;</span> <br/>
  <a href="http://www.php.net/array"><span class="kw3">array</span></a> <span class="br0">(</span><br/>
    <span class="st_h">'type'</span> <span class="sy0">=&gt;</span> <span class="st_h">'title'</span><span class="sy0">,</span><br/>
    <span class="st_h">'data'</span> <span class="sy0">=&gt;</span> <br/>
    <a href="http://www.php.net/array"><span class="kw3">array</span></a> <span class="br0">(</span><br/>
      <span class="nu0">0</span> <span class="sy0">=&gt;</span> <span class="st_h">'&lt;a href="http://nomikos.org/2010/10/28/crawl-video-test.html" rel="bookmark"&gt;Video crawler test 1&lt;/a&gt;'</span><span class="sy0">,</span><br/>
      <span class="nu0">1</span> <span class="sy0">=&gt;</span> <span class="st_h">'a'</span><span class="sy0">,</span><br/>
      <span class="nu0">2</span> <span class="sy0">=&gt;</span> <span class="st_h">'Video crawler test 1'</span><span class="sy0">,</span><br/>
    <span class="br0">)</span><span class="sy0">,</span><br/>
    <span class="st_h">'pos'</span> <span class="sy0">=&gt;</span> <span class="nu0">10622</span><span class="sy0">,</span><br/>
  <span class="br0">)</span><span class="sy0">,</span><br/>
  <span class="nu0">3</span> <span class="sy0">=&gt;</span> <br/>
  <a href="http://www.php.net/array"><span class="kw3">array</span></a> <span class="br0">(</span><br/>
    <span class="st_h">'type'</span> <span class="sy0">=&gt;</span> <span class="st_h">'video'</span><span class="sy0">,</span><br/>
    <span class="st_h">'data'</span> <span class="sy0">=&gt;</span> <br/>
    <a href="http://www.php.net/array"><span class="kw3">array</span></a> <span class="br0">(</span><br/>
      <span class="nu0">0</span> <span class="sy0">=&gt;</span> <span class="st_h">'&lt;embed src="http://www.youtube.com/v/q0IlJ_oLPoE'</span><span class="sy0">,</span><br/>
      <span class="nu0">1</span> <span class="sy0">=&gt;</span> <span class="st_h">'http://www.youtube.com/v/q0IlJ_oLPoE'</span><span class="sy0">,</span><br/>
      <span class="nu0">2</span> <span class="sy0">=&gt;</span> <span class="st_h">'q0IlJ_oLPoE'</span><span class="sy0">,</span><br/>
    <span class="br0">)</span><span class="sy0">,</span><br/>
    <span class="st_h">'pos'</span> <span class="sy0">=&gt;</span> <span class="nu0">11272</span><span class="sy0">,</span><br/>
  <span class="br0">)</span><span class="sy0">,</span><br/>
  <span class="nu0">4</span> <span class="sy0">=&gt;</span> <br/>
  <a href="http://www.php.net/array"><span class="kw3">array</span></a> <span class="br0">(</span><br/>
    <span class="st_h">'type'</span> <span class="sy0">=&gt;</span> <span class="st_h">'category'</span><span class="sy0">,</span><br/>
    <span class="st_h">'data'</span> <span class="sy0">=&gt;</span> <br/>
    <a href="http://www.php.net/array"><span class="kw3">array</span></a> <span class="br0">(</span><br/>
      <span class="nu0">0</span> <span class="sy0">=&gt;</span> <span class="st_h">'&lt;a href="http://nomikos.org/category/personal" title="View all posts in Personal" rel="category tag"&gt;Personal&lt;/a&gt;'</span><span class="sy0">,</span><br/>
      <span class="nu0">1</span> <span class="sy0">=&gt;</span> <span class="st_h">'a'</span><span class="sy0">,</span><br/>
      <span class="nu0">2</span> <span class="sy0">=&gt;</span> <span class="st_h">'Personal'</span><span class="sy0">,</span><br/>
    <span class="br0">)</span><span class="sy0">,</span><br/>
    <span class="st_h">'pos'</span> <span class="sy0">=&gt;</span> <span class="nu0">12005</span><span class="sy0">,</span><br/>
  <span class="br0">)</span><span class="sy0">,</span><br/>
  <span class="nu0">5</span> <span class="sy0">=&gt;</span> <br/>
  <a href="http://www.php.net/array"><span class="kw3">array</span></a> <span class="br0">(</span><br/>
    <span class="st_h">'type'</span> <span class="sy0">=&gt;</span> <span class="st_h">'video'</span><span class="sy0">,</span><br/>
    <span class="st_h">'data'</span> <span class="sy0">=&gt;</span> <br/>
    <a href="http://www.php.net/array"><span class="kw3">array</span></a> <span class="br0">(</span><br/>
      <span class="nu0">0</span> <span class="sy0">=&gt;</span> <span class="st_h">'&lt;embed src="http://www.youtube.com/v/FHixChYgGRI'</span><span class="sy0">,</span><br/>
      <span class="nu0">1</span> <span class="sy0">=&gt;</span> <span class="st_h">'http://www.youtube.com/v/FHixChYgGRI'</span><span class="sy0">,</span><br/>
      <span class="nu0">2</span> <span class="sy0">=&gt;</span> <span class="st_h">'FHixChYgGRI'</span><span class="sy0">,</span><br/>
    <span class="br0">)</span><span class="sy0">,</span><br/>
    <span class="st_h">'pos'</span> <span class="sy0">=&gt;</span> <span class="nu0">19707</span><span class="sy0">,</span><br/>
  <span class="br0">)</span><span class="sy0">,</span><br/>
<span class="br0">)</span></div></td></tr></tbody></table></div>
<p>Como ves ahora están ordenados por el elemento <em>pos</em>. La raja!</p>
<p>No related posts.</p>
<p class="nk-meta">Publicado en nomikos.org · recuperado de <a href="https://web.archive.org/web/20140701213142/http://nomikos.org/2010/10/php-como-ordenar-array-multidimensionales/">Wayback Machine</a> (página archivada) · <a href="../../2010.html">más posts de 2010</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2010-10-28-jquery-siempre-debes-considerar-tbody-al-manejar-tr-rows/index.html">← jQuery: siempre debes considerar tbody al manejar filas (tr) de una tabla.</a><a class="next" href="../2010-10-29-php-codigo-para-extraer-algunos-contenidos-de-una-pagina-web-mediante-expresiones-regulares/index.html">PHP: código para extraer algunos contenidos basados en etiquetas HTML o de clases de una pagina web mediante expresiones regulares. →</a></nav>
</div>
