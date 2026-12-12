---
title: "Script para borrar todos los procesos generados por el comando at."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a class="on" href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">May</span><span class="d">30</span><span class="y">2010</span></div><h1 class="nk-title">Script para borrar todos los procesos generados por el comando at.<small>30 de mayo de 2010 · nomikos.org</small></h1></div>
<div class="nk-story">
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/></div></td><td><div class="bash codecolorer"><span class="co0">#!/bin/bash</span><br/>
<br/>
<span class="kw1">for</span> job <span class="kw1">in</span> $<span class="br0">(</span>atq <span class="sy0">|</span> <span class="kw2">awk</span> <span class="st_h">'{print $1}'</span><span class="br0">)</span><br/>
<span class="kw1">do</span><br/>
atrm <span class="re1">$job</span><br/>
<span class="kw1">done</span></div></td></tr></tbody></table></div>
<p>Fuente: <a href="http://ubuntuforums.org/showthread.php?t=714439" target="_blank">http://ubuntuforums.org/showthread.php?t=714439</a></p>
<p>No related posts.</p>
<p class="nk-meta">Publicado en nomikos.org · recuperado de <a href="https://web.archive.org/web/20140702050250/http://nomikos.org/2010/05/script-para-borrar-todos-los-procesos-generados-por-el-comando-at/">Wayback Machine</a> (página archivada) · <a href="../../2010.html">más posts de 2010</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2010-05-30-link-simbolicos-en-servidores-web/index.html">← Link simbólicos en servidores web.</a><a class="next" href="../2010-05-31-moc-music-on-console-error-debido-al-volumen-alto/index.html">MOC - music on console. Error debido al volumen alto. →</a></nav>
</div>
