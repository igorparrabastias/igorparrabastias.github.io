---
title: "Función PHP para transformar fechas formateadas a unixtime"
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a class="on" href="../../2009.html">2009</a><a href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">May</span><span class="d">16</span><span class="y">2009</span></div><h1 class="nk-title">Función PHP para transformar fechas formateadas a unixtime<small>16 de mayo de 2009 · nomikos.info</small></h1></div>
<div class="nk-story">
<p>Función para transformar fechas formateadas a unixtime. En este historico momento son las:</p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:630px"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/></div></td><td><div class="php codecolorer" style="font-family:Monaco,Lucida Console,monospace"><span class="kw2">&lt;?php</span><br/>
<a href="http://www.php.net/echo"><span class="kw3">echo</span></a> <a href="http://www.php.net/time"><span class="kw3">time</span></a><span class="br0">(</span><span class="br0">)</span><span class="sy0">;</span><br/>
<span class="co2"># 1242485685</span><br/>
<span class="sy1">?&gt;</span></div></td></tr></tbody></table></div>
<p>Unixtime es el tiempo en segundos desde el 1/1/1970 y es muy útil para almacenar y procesar fechas.<br/>
Por lo mismo no es adecuado para fechas anteriores. Por ejemplo para fechas de nacimiento.<span id="more-278"></span></p>
<p>Suponemos fechas con formato:</p>
<p>mes-dia-año hora:minutos</p>
<p>Pero puede ser cualquier otro. Sólo modifica donde sea necesario: en el primer argumento de date().</p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:630px"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/>12<br/>13<br/>14<br/>15<br/>16<br/>17<br/>18<br/>19<br/>20<br/>21<br/>22<br/>23<br/>24<br/>25<br/>26<br/>27<br/>28<br/>29<br/>30<br/></div></td><td><div class="php codecolorer" style="font-family:Monaco,Lucida Console,monospace"><span class="kw2">&lt;?php</span><br/>
<br/>
<span class="kw2">function</span> makeUnixtime<span class="br0">(</span><span class="re0">$date</span><span class="sy0">,</span> <span class="re0">$sep</span> <span class="sy0">=</span> <span class="st_h">' '</span><span class="br0">)</span><br/>
<span class="br0">{</span><br/>
    <span class="co2"># retornamos siempre un entero</span><br/>
    <span class="kw1">if</span> <span class="br0">(</span> <span class="sy0">!</span> <span class="re0">$date</span><span class="br0">)</span><br/>
        <span class="kw1">return</span> <span class="nu0">0</span><span class="sy0">;</span><br/>
<br/>
    <span class="re0">$date</span> <span class="sy0">=</span> <a href="http://www.php.net/explode"><span class="kw3">explode</span></a><span class="br0">(</span><span class="re0">$sep</span><span class="sy0">,</span> <span class="re0">$date</span><span class="br0">)</span><span class="sy0">;</span><br/>
<br/>
    <span class="co2"># a veces hay fechas del tipo: Hoy 12:50</span><br/>
    <span class="kw1">if</span> <span class="br0">(</span><span class="re0">$date</span><span class="br0">[</span><span class="nu0">0</span><span class="br0">]</span> <span class="sy0">==</span> <span class="st_h">'Hoy'</span><span class="br0">)</span><br/>
        <span class="co2"># en tal caso determinamos m-d-y sin la hora</span><br/>
        <span class="re0">$date</span><span class="br0">[</span><span class="nu0">0</span><span class="br0">]</span> <span class="sy0">=</span> <a href="http://www.php.net/date"><span class="kw3">date</span></a><span class="br0">(</span><span class="st0">"m-d-y"</span><span class="sy0">,</span> <a href="http://www.php.net/time"><span class="kw3">time</span></a><span class="br0">(</span><span class="br0">)</span><span class="br0">)</span><span class="sy0">;</span><br/>
    <span class="kw1">else</span> <span class="kw1">if</span> <span class="br0">(</span><span class="re0">$date</span><span class="br0">[</span><span class="nu0">0</span><span class="br0">]</span> <span class="sy0">==</span> <span class="st_h">'Ayer'</span><span class="br0">)</span><br/>
        <span class="co2"># lo mismo pero 12 horas antes</span><br/>
        <span class="re0">$date</span><span class="br0">[</span><span class="nu0">0</span><span class="br0">]</span> <span class="sy0">=</span> <a href="http://www.php.net/date"><span class="kw3">date</span></a><span class="br0">(</span><span class="st0">"m-d-y"</span><span class="sy0">,</span> <a href="http://www.php.net/time"><span class="kw3">time</span></a><span class="br0">(</span><span class="br0">)</span> <span class="sy0">-</span> <span class="nu0">3600</span> <span class="sy0">*</span> <span class="nu0">12</span><span class="br0">)</span><span class="sy0">;</span><br/>
<br/>
    <span class="re0">$date1</span> <span class="sy0">=</span> <a href="http://www.php.net/explode"><span class="kw3">explode</span></a><span class="br0">(</span><span class="st_h">'-'</span><span class="sy0">,</span> <span class="re0">$date</span><span class="br0">[</span><span class="nu0">0</span><span class="br0">]</span><span class="br0">)</span><span class="sy0">;</span><br/>
    <span class="re0">$date2</span> <span class="sy0">=</span> <a href="http://www.php.net/explode"><span class="kw3">explode</span></a><span class="br0">(</span><span class="st_h">':'</span><span class="sy0">,</span> <span class="re0">$date</span><span class="br0">[</span><span class="nu0">1</span><span class="br0">]</span><span class="br0">)</span><span class="sy0">;</span><br/>
<br/>
    <span class="co2"># ahora date1 es un array que contiene: mes, dia, año</span><br/>
    <span class="co2"># ahora date2 es un array que contiene: hora, minutos</span><br/>
    <span class="co2"># usamos mktime con: hora, minutos, 0segundos, mes, dia, año</span><br/>
    <span class="re0">$date</span> <span class="sy0">=</span> <a href="http://www.php.net/mktime"><span class="kw3">mktime</span></a><span class="br0">(</span><span class="re0">$date2</span><span class="br0">[</span><span class="nu0">0</span><span class="br0">]</span><span class="sy0">,</span> <span class="re0">$date2</span><span class="br0">[</span><span class="nu0">1</span><span class="br0">]</span><span class="sy0">,</span> <span class="nu0">0</span><span class="sy0">,</span> <span class="re0">$date1</span><span class="br0">[</span><span class="nu0">0</span><span class="br0">]</span><span class="sy0">,</span> <span class="re0">$date1</span><span class="br0">[</span><span class="nu0">1</span><span class="br0">]</span><span class="sy0">,</span> <span class="re0">$date1</span><span class="br0">[</span><span class="nu0">2</span><span class="br0">]</span><span class="br0">)</span><span class="sy0">;</span><br/>
<br/>
    <span class="co2"># retornamos siempre un entero</span><br/>
    <span class="kw1">return</span> <a href="http://www.php.net/is_integer"><span class="kw3">is_integer</span></a><span class="br0">(</span><span class="re0">$date</span><span class="br0">)</span> ? <span class="re0">$date</span> <span class="sy0">:</span> <span class="nu0">0</span><span class="sy0">;</span><br/>
<span class="br0">}</span><br/>
<span class="sy1">?&gt;</span></div></td></tr></tbody></table></div>
<p>Ejemplo de uso:</p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:630px"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/></div></td><td><div class="php codecolorer" style="font-family:Monaco,Lucida Console,monospace"><span class="kw2">&lt;?php</span><br/>
<span class="re0">$unixtime</span> <span class="sy0">=</span> makeUnixtime<span class="br0">(</span><span class="st_h">'Ayer 03:55'</span><span class="br0">)</span><span class="sy0">;</span><br/>
<span class="re0">$unixtime</span> <span class="sy0">=</span> makeUnixtime<span class="br0">(</span><span class="st_h">'05-01-08 08:11'</span><span class="br0">)</span><span class="sy0">;</span><br/>
<span class="re0">$unixtime</span> <span class="sy0">=</span> makeUnixtime<span class="br0">(</span><span class="st_h">'12-18-08, 3:59'</span><span class="sy0">,</span> <span class="st_h">', '</span><span class="br0">)</span><span class="sy0">;</span><br/>
<span class="sy1">?&gt;</span></div></td></tr></tbody></table></div>
<p class="akst_link">
</p>
<p><h2>Posts relacionados:</h2><ol><li><a href="../2009-06-17-funcion-php-para-reinvertir-bbcode/index.html" rel="bookmark" title="Permanent Link: Función PHP para reinvertir BBCode">Función PHP para reinvertir BBCode</a></li></ol></p>
<p class="nk-meta">Publicado en nomikos.info · recuperado de <a href="https://web.archive.org/web/20090709133553/http://nomikos.info/2009/05/16/funcion-php-para-transformar-fechas-formateadas-a-timeunix.html">Wayback Machine</a> (página archivada) · <a href="../../2009.html">más posts de 2009</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2009-05-16-autocompletacion-en-vim/index.html">← Autocompletación en vim</a><a class="next" href="../2009-05-18-encontrar-url-de-radios-dentro-de-paginas-web-usando-wget-y-less/index.html">Encontrar URL de radios dentro de páginas web usando wget y less →</a></nav>
</div>
