---
title: "Reemplazar un término recursivamente en todos los archivos del directorio actual."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a class="on" href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Sep</span><span class="d">1</span><span class="y">2012</span></div><h1 class="nk-title">Reemplazar un término recursivamente en todos los archivos del directorio actual.<small>1 de septiembre de 2012 · nomikos.org</small></h1></div>
<div class="nk-story">
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="bash codecolorer"><span class="kw2">find</span> .<span class="sy0">/</span> <span class="re5">-type</span> f <span class="re5">-exec</span> <span class="kw2">sed</span> <span class="re5">-i</span> <span class="st_h">'s/manzanas/naranjas/g'</span> <span class="br0">{</span><span class="br0">}</span> ;</div></td></tr></tbody></table></div>
<blockquote><p>
Notas:</p>
<li><em>sed</em> es case-sensitive. Asi que reemplaza mayúsculas con mayúsculas y minúsculas con minúsculas.</li>
<li><em>‘s/manzanas/naranjas/gI’</em> es case-insensitive (<em>I</em> al final)</li>
<li><em>sed -i</em> sobreescribe el archivo en que se reemplaza</li>
</blockquote>
<p>No related posts.</p>
<p class="nk-meta">Publicado en nomikos.org · recuperado de <a href="https://web.archive.org/web/20140702054804/http://nomikos.org/2012/09/reemplazar-un-termino-recursivamente-en-todos-los-archivos-del-directorio-actual/">Wayback Machine</a> (página archivada) · <a href="../../2012.html">más posts de 2012</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2012-08-17-hello-world/index.html">← Linux  &amp;&amp; PHP5 @ NomikOS – BLOG » Hello world!</a><a class="next" href="../2012-09-08-solucion-a-unable-to-qualify-my-own-domain-name-en-ubuntu-localhost/index.html">Ubuntu: Solución a &quot;unable to qualify my own domain name...&quot; en localhost. →</a></nav>
</div>
