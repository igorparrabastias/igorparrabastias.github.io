---
title: "PHP: Debes saber esta característica de la estructura de control IF."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a class="on" href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Nov</span><span class="d">16</span><span class="y">2010</span></div><h1 class="nk-title">PHP: Debes saber esta característica de la estructura de control IF.<small>16 de noviembre de 2010 · nomikos.org</small></h1></div>
<div class="nk-story">
<p>Las condiciones que <em>if</em> verifica para correr su código asignado se comprueban de izquierda a derecha.</p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/></div></td><td><div class="php codecolorer"><span class="kw1">if</span> <span class="br0">(</span> condiciones a verificar <span class="br0">)</span><br/>
<span class="br0">{</span><br/>
    código asignado<br/>
<span class="br0">}</span></div></td></tr></tbody></table></div>
<p>PERO ADEMAS, deja de realizar las comprobaciones si encuentra que una condición es falsa. Esto es muy valioso para evitar errores de tipo <em>PHP Warning</em> y <em>PHP Notice </em> al involucrar condiciones con arrays y objetos.<span id="more-2098"></span></p>
<p>Supongamos que $no_objeto es tratado como un objeto:</p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/></div></td><td><div class="php codecolorer"><span class="re0">$no_objeto</span> <span class="sy0">=</span> <span class="kw4">null</span><span class="sy0">;</span><br/>
<span class="kw1">if</span> <span class="br0">(</span><span class="re0">$no_objeto</span><span class="sy0">-&gt;</span><span class="me1">propiedad</span><span class="br0">)</span> <span class="br0">{</span> <span class="br0">}</span></div></td></tr></tbody></table></div>
<p>Esto fallará miserablemente y arrojará este error:<br/>
<em>Notice: Trying to get property of non-object in /var/www/html/test.php on line 5 </em></p>
<p>Pero si aprovechamos bien esta característica de las que les hablo:</p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/></div></td><td><div class="php codecolorer"><span class="re0">$no_objeto</span> <span class="sy0">=</span> <span class="kw4">null</span><span class="sy0">;</span><br/>
<span class="co2"># comprobar primero $no_objeto<br/>
</span><span class="kw1">if</span> <span class="br0">(</span><span class="re0">$no_objeto</span> <span class="sy0">&amp;&amp;</span> <span class="re0">$no_objeto</span><span class="sy0">-&gt;</span><span class="me1">propiedad</span><span class="br0">)</span> <span class="br0">{</span> <span class="br0">}</span></div></td></tr></tbody></table></div>
<p>Esto anda maravillosamente porque primero comprueba $no_objeto. Como es <em>null</em> (en este caso, pero esto es aplicable a cualquier variable) es considerado como <em>falso</em> y no continúa a comprobar $no_objeto-&gt;propiedad que provocaría un error.</p>
<p>Esto es muy sencillo de verificar.</p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/>12<br/></div></td><td><div class="php codecolorer"><span class="re0">$variable</span> <span class="sy0">=</span> <span class="kw4">null</span><span class="sy0">;</span><br/>
<br/>
<span class="kw1">if</span> <span class="br0">(</span> <span class="re0">$variable</span> <span class="sy0">&amp;&amp;</span> combrobar_segunda_condicion<span class="br0">(</span><span class="br0">)</span> <span class="br0">)</span><br/>
    <a href="http://www.php.net/die"><span class="kw3">die</span></a><span class="br0">(</span><span class="st_h">'if EJECUTADO.'</span><span class="br0">)</span><span class="sy0">;</span><br/>
<span class="kw1">else</span><br/>
    <a href="http://www.php.net/die"><span class="kw3">die</span></a><span class="br0">(</span><span class="st_h">'if NO EJECUTADO.'</span><span class="br0">)</span><span class="sy0">;</span><br/>
<br/>
<span class="kw2">function</span> combrobar_segunda_condicion<span class="br0">(</span><span class="br0">)</span><br/>
<span class="br0">{</span><br/>
    <span class="kw1">echo</span> <span class="st_h">'COMPROBADO.'</span><span class="sy0">;</span><br/>
    <span class="kw1">return</span> <span class="kw4">true</span><span class="sy0">;</span><br/>
<span class="br0">}</span></div></td></tr></tbody></table></div>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/></div></td><td><div class="php codecolorer"><span class="re0">$variable</span> <span class="sy0">=</span> <span class="kw4">true</span><span class="sy0">;</span><br/>
<span class="co2"># resulta en<br/>
</span>COMPROBADO<span class="sy0">.</span><span class="kw1">if</span> EJECUTADO<span class="sy0">.</span><br/>
<br/>
<span class="re0">$variable</span> <span class="sy0">=</span> <span class="kw4">false</span><span class="sy0">;</span><br/>
<span class="co2"># resulta en<br/>
</span><span class="kw1">if</span> NO EJECUTADO<span class="sy0">.</span></div></td></tr></tbody></table></div>
<p>El no saber esto me trajo problemas en muchas ocasiones cuando programaba con E_NOTICE activado (lo cual no es usual pero si aconsejable). Seguro que los hará tan felices como a mí y trabajarán de ahora en adelante con una sonrisa de oreja a oreja.</p>
<p>No related posts.</p>
<p class="nk-meta">Publicado en nomikos.org · recuperado de <a href="https://web.archive.org/web/20140702035443/http://nomikos.org/2010/11/php-debes-saber-esta-caracteristica-de-la-construccion-if/">Wayback Machine</a> (página archivada) · <a href="../../2010.html">más posts de 2010</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2010-11-16-interfaces-de-usuario-simples/index.html">← Interfaces de usuario simples.</a><a class="next" href="../2010-11-17-mysql-ordenar-una-columna-por-valores-y-no-alfabeticamente/index.html">MySQL: ordenar una columna por valores y no alfabéticamente. →</a></nav>
</div>
