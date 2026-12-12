---
title: "Apagar automáticamente el computador a una hora dada usando el comando shutdown."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a class="on" href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Oct</span><span class="d">19</span><span class="y">2010</span></div><h1 class="nk-title">Apagar automáticamente el computador a una hora dada usando el comando shutdown.<small>19 de octubre de 2010 · nomikos.org</small></h1></div>
<div class="nk-story">
<p>Usando la opción -h (halt) en 60 minutos más:</p>
<div class="codecolorer-container text blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/></div></td><td><div class="text codecolorer">$ sudo /sbin/shutdown -h +60 m<br/>
[sudo] password for nomikos:</div></td></tr></tbody></table></div>
<p>Esto envía un aviso periodicamente a todo los usuarios en sesión y previene ingresar (login) al sistema en lo últimos 5 minutos.<br/>
<span id="more-1888"></span></p>
<div class="codecolorer-container text blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="text codecolorer">The system is going down for halt in 60 minutes!</div></td></tr></tbody></table></div>
<p>A una hora determinada. Por ejemplo, en media hora pasada la medianoche:</p>
<div class="codecolorer-container text blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/></div></td><td><div class="text codecolorer">$ sudo /sbin/shutdown -h 00:30<br/>
[sudo] password for nomikos:</div></td></tr></tbody></table></div>
<p>Se puede cancelar el apagado con la opción -c (cancel) o con [CTRL+C] si se está en el mismo terminal.</p>
<div class="codecolorer-container text blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/></div></td><td><div class="text codecolorer">$ sudo /sbin/shutdown -c<br/>
[sudo] password for nomikos:</div></td></tr></tbody></table></div>
<p>La mejor aplicación para esto en un computador personal es poder salir de juerga mientras dejas corriendo un proceso. O lo más usual, dormirte escuchando tu canción de cuna preferida.</p>
<p>No related posts.</p>
<p class="nk-meta">Publicado en nomikos.org · recuperado de <a href="https://web.archive.org/web/20140702052328/http://nomikos.org/2010/10/apagar-automaticamente-el-computador-a-una-hora-dada-usando-el-comando-shutdown/">Wayback Machine</a> (página archivada) · <a href="../../2010.html">más posts de 2010</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2010-10-16-php-y-javascript-foreach-y-each-son-similares/index.html">← PHP y javascript: foreach() y $.each() son similares.</a><a class="next" href="../2010-10-25-css-solucion-simple-para-esquinas-redondeadas/index.html">CSS: solución simple para esquinas redondeadas. →</a></nav>
</div>
