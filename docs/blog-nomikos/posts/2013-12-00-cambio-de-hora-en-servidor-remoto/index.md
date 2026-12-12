---
title: "Cambio de hora en servidor remoto"
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a class="on" href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Dic</span><span class="y">2013</span></div><h1 class="nk-title">Cambio de hora en servidor remoto<small>diciembre de 2013 · nomikos.org</small></h1></div>
<div class="nk-story">
<p>Esto lo hice para poder ver la hora correcta en logs cuando depuro. </p>
<p>En Centos:</p>
<div class="codecolorer-container text blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/></div></td><td><div class="text codecolorer"># date<br/>
Tue Dec 31 09:18:06 EST 2013<br/>
# mv /etc/localtime /etc/localtime.bak<br/>
# ln -s /usr/share/zoneinfo/America/Santiago /etc/localtime<br/>
# date<br/>
Tue Dec 31 11:18:10 CLST 2013</div></td></tr></tbody></table></div>
<p>En Debian, te dara una interfaz gráfica para seleccionar:</p>
<div class="codecolorer-container text blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/></div></td><td><div class="text codecolorer"># dpkg-reconfigure tzdata<br/>
... interfaz gráfica ...<br/>
Current default time zone: 'Etc/UTC'<br/>
Local time is now:      Tue Dec 31 12:01:07 UTC 2013.<br/>
Universal Time is now:  Tue Dec 31 15:01:07 UTC 2013.</div></td></tr></tbody></table></div>
<p>No related posts.</p>
<p class="nk-meta">Publicado en nomikos.org · recuperado de <a href="https://web.archive.org/web/20140625050045/http://nomikos.org/2013/12/cambio-de-hora-en-servidor-remoto/">Wayback Machine</a> (página archivada) · <a href="../../2013.html">más posts de 2013</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2013-10-05-git-borrar-branchsramas/index.html">← git: Borrar branchs / ramas</a><a class="next" href="../2014-01-00-autocompletacion-para-git/index.html">Autocompletación para git →</a></nav>
</div>
