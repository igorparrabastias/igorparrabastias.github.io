---
title: "Cómo leer/montar ISO/MDF en linux."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a class="on" href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">May</span><span class="d">25</span><span class="y">2010</span></div><h1 class="nk-title">Cómo leer/montar ISO/MDF en linux.<small>25 de mayo de 2010 · nomikos.org</small></h1></div>
<div class="nk-story">
<p>Ya saben… Se trata de quemar un CD/DVD con un antiguo juego original… que encontré por ahí… para enchufarlo al viejo y azulado MS-Windows™</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/></div></td><td><div class="bash codecolorer">$ <span class="kw2">mkdir</span> fear<br/>
$ <span class="kw2">sudo</span> <span class="kw2">mount</span> <span class="re5">-t</span> iso9660 <span class="re5">-o</span> loop fear.mdf fear<span class="sy0">/</span></div></td></tr></tbody></table></div>
<p>Y luego usa brasero para quemar el disco con los archivos que ahora contiene el directorio fear.</p>
<p>Todos los créditos son para <a href="http://lindesk.com/2007/05/how-to-mount-isomdf-images-in-linux/" target="blank">How to Mount ISO/MDF Images in Linux</a>. Así que ya saben a donde ir a preguntar si terminan quemando algo más que el disco.</p>
<p><img alt="" class="aligncenter" height="552" loading="lazy" src="img/ext-da00f2076ed0.jpg" title="F.E.A.R." width="396"/></p>
<p>Y ahora</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/></div></td><td><div class="bash codecolorer">$ <span class="kw2">sudo</span> <span class="sy0">/</span>sbin<span class="sy0">/</span>shutdown <span class="re5">-r</span> now<br/>
<span class="co0"># (esto reinicia el equipo)</span></div></td></tr></tbody></table></div>
<p>No related posts.</p>
<p class="nk-meta">Publicado en nomikos.org · recuperado de <a href="https://web.archive.org/web/20140703094247/http://nomikos.org/2010/05/como-leermontar-isomdf-en-linux/">Wayback Machine</a> (página archivada) · <a href="../../2010.html">más posts de 2010</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2010-05-23-script-para-borrar-una-linea-o-sustituir-texto-en-varios-archivos-usando-sed/index.html">← Script para borrar una línea o sustituir texto en varios archivos usando sed.</a><a class="next" href="../2010-05-25-listando-directorios-con-tree-sin-olvidar-a-midnight-commander-en-la-linea-de-comandos/index.html">Listando directorios con tree (sin olvidar a midnight-commander) en la línea de comandos. →</a></nav>
</div>
