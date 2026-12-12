---
title: "Ubuntu: Solución a \"unable to qualify my own domain name...\" en localhost."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a class="on" href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Sep</span><span class="d">8</span><span class="y">2012</span></div><h1 class="nk-title">Ubuntu: Solución a &quot;unable to qualify my own domain name...&quot; en localhost.<small>8 de septiembre de 2012 · nomikos.org</small></h1></div>
<div class="nk-story">
<p>Edita /etc/hosts:</p>
<div class="codecolorer-container text blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="text codecolorer">sudo vi /etc/hosts</div></td></tr></tbody></table></div>
<p>OBS: Esto es sólo para localhost.<br/>
En vez de nomikos-linux usa tu propio hostname,</p>
<div class="codecolorer-container text blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/></div></td><td><div class="text codecolorer">127.0.0.1   localhost.localdomain localhost nomikos-linux<br/>
127.0.0.1   nomikos-linux</div></td></tr></tbody></table></div>
<p>Como obtener tu hostname:</p>
<div class="codecolorer-container text blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/></div></td><td><div class="text codecolorer">cat /etc/hostname <br/>
nomikos-linux</div></td></tr></tbody></table></div>
<p>Reiniciar servidor sendmail</p>
<div class="codecolorer-container text blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="text codecolorer">sudo service sendmail restart</div></td></tr></tbody></table></div>
<p>No related posts.</p>
<p class="nk-meta">Publicado en nomikos.org · recuperado de <a href="https://web.archive.org/web/20140702044150/http://nomikos.org/2012/09/solucion-a-unable-to-qualify-my-own-domain-name-en-ubuntu-localhost/">Wayback Machine</a> (página archivada) · <a href="../../2012.html">más posts de 2012</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2012-09-01-reemplazar-un-termino-recursivamente-en-todos-los-archivos-del-directorio-actual/index.html">← Reemplazar un término recursivamente en todos los archivos del directorio actual.</a><a class="next" href="../2012-09-10-solucion-a-hp-warning-php-startup-unable-to-load-dynamic-library-en-ubuntu/index.html">Ubuntu: Solución a &quot;PHP Warning: PHP Startup: Unable to load dynamic library...&quot; →</a></nav>
</div>
