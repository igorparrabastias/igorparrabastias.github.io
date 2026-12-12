---
title: "git: Borrar branchs / ramas"
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a class="on" href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Oct</span><span class="d">5</span><span class="y">2013</span></div><h1 class="nk-title">git: Borrar branchs / ramas<small>5 de octubre de 2013 · nomikos.org</small></h1></div>
<div class="nk-story">
<p>Borrar rama local:</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="bash codecolorer"><span class="kw2">git</span> branch <span class="re5">-d</span> local_branch</div></td></tr></tbody></table></div>
<p>Borrar rama remota:</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="bash codecolorer"><span class="kw2">git</span> push origin :remote_branch</div></td></tr></tbody></table></div>
<hr/>
<p>Ejemplos:</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/></div></td><td><div class="bash codecolorer"><span class="kw2">git</span> branch <span class="re5">-d</span> i18respuestaPredefinida i18temp <br/>
Deleted branch i18respuestaPredefinida <span class="br0">(</span>was 101eb79<span class="br0">)</span>.<br/>
Deleted branch i18temp <span class="br0">(</span>was ad6a3d8<span class="br0">)</span>.<br/>
<br/>
<span class="kw2">git</span> push origin :i18respuestaPredefinida :i18temp<br/>
To <span class="kw2">ssh</span>:<span class="sy0">//</span><span class="kw2">git</span><span class="sy0">@</span>bitbucket.org<span class="sy0">/</span>NomikOS3<span class="sy0">/</span>repo.git<br/>
 - <span class="br0">[</span>deleted<span class="br0">]</span>         i18respuestaPredefinida<br/>
 - <span class="br0">[</span>deleted<span class="br0">]</span>         i18temp</div></td></tr></tbody></table></div>
<p>No related posts.</p>
<p class="nk-meta">Publicado en nomikos.org · recuperado de <a href="https://web.archive.org/web/20140625081054/http://nomikos.org/2013/10/git-borrar-branchsramas/">Wayback Machine</a> (página archivada) · <a href="../../2013.html">más posts de 2013</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2013-09-15-linux-solucion-a-apachectl-command-not-found-o-could-not-find-apachectl-or-apache2ctl/index.html">← linux: Solución a &quot;apachectl Command Not Found&quot; o &quot;Could not find 'apachectl' or 'apache2ctl'.&quot;</a><a class="next" href="../2013-12-00-cambio-de-hora-en-servidor-remoto/index.html">Cambio de hora en servidor remoto →</a></nav>
</div>
