---
title: "Wordpress: Actualizar versión o plugins sin datos ftp ni cambiar permisos de archivos."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a class="on" href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Sep</span><span class="d">14</span><span class="y">2012</span></div><h1 class="nk-title">Wordpress: Actualizar versión o plugins sin datos ftp ni cambiar permisos de archivos.<small>14 de septiembre de 2012 · nomikos.org</small></h1></div>
<div class="nk-story">
<p><a href="img/46349931e6.png"><img alt="" class="aligncenter size-full wp-image-2283" height="56" loading="lazy" src="img/46349931e6.png" title="wp-update" width="347"/></a></p>
<p>Determinar que usuario corre apache (o httpd)</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/></div></td><td><div class="bash codecolorer">$ <span class="kw2">ps</span> aux <span class="sy0">|</span> <span class="kw2">grep</span> apache<br/>
www-data  <span class="nu0">1193</span>  <span class="nu0">0.0</span>  <span class="nu0">0.7</span>  <span class="nu0">64864</span> <span class="nu0">25416</span> ?        S    09:<span class="nu0">32</span>   <span class="nu0">0</span>:01 <span class="sy0">/</span>usr<span class="sy0">/</span>sbin<span class="sy0">/</span>apache2 <span class="re5">-k</span> start<br/>
www-data  <span class="nu0">3878</span>  <span class="nu0">0.0</span>  <span class="nu0">0.7</span>  <span class="nu0">64824</span> <span class="nu0">27168</span> ?        S    09:<span class="nu0">40</span>   <span class="nu0">0</span>:01 <span class="sy0">/</span>usr<span class="sy0">/</span>sbin<span class="sy0">/</span>apache2 <span class="re5">-k</span> start<br/>
www-data  <span class="nu0">3879</span>  <span class="nu0">0.0</span>  <span class="nu0">0.7</span>  <span class="nu0">66256</span> <span class="nu0">28564</span> ?        S    09:<span class="nu0">40</span>   <span class="nu0">0</span>:00 <span class="sy0">/</span>usr<span class="sy0">/</span>sbin<span class="sy0">/</span>apache2 <span class="re5">-k</span> start<br/>
www-data  <span class="nu0">5294</span>  <span class="nu0">0.0</span>  <span class="nu0">0.6</span>  <span class="nu0">62752</span> <span class="nu0">25144</span> ?        S    <span class="nu0">11</span>:<span class="nu0">11</span>   <span class="nu0">0</span>:01 <span class="sy0">/</span>usr<span class="sy0">/</span>sbin<span class="sy0">/</span>apache2 <span class="re5">-k</span> start<br/>
www-data  <span class="nu0">5299</span>  <span class="nu0">0.0</span>  <span class="nu0">0.6</span>  <span class="nu0">63220</span> <span class="nu0">24412</span> ?        S    <span class="nu0">11</span>:<span class="nu0">11</span>   <span class="nu0">0</span>:00 <span class="sy0">/</span>usr<span class="sy0">/</span>sbin<span class="sy0">/</span>apache2 <span class="re5">-k</span> start<br/>
...</div></td></tr></tbody></table></div>
<p>Cambiar temporalmente el dueño del directorio wordpress a www-data</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="bash codecolorer">$ <span class="kw2">sudo</span> <span class="kw2">chown</span> <span class="re5">-R</span> www-data <span class="sy0">/</span>var<span class="sy0">/</span>www<span class="sy0">/</span>apache<span class="sy0">/</span>wordpress</div></td></tr></tbody></table></div>
<p>Atualizar:</p>
<p><a href="img/2fe8abc750.png"><img alt="" class="aligncenter size-full wp-image-2284" height="263" loading="lazy" src="img/2fe8abc750.png" title="wp-update1" width="593"/></a></p>
<p>Volver al anterior dueño. Así puedes editar tus archivos entre otras cosas…</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="bash codecolorer">$ <span class="kw2">sudo</span> <span class="kw2">chown</span> <span class="re5">-R</span> nomikos <span class="sy0">/</span>var<span class="sy0">/</span>www<span class="sy0">/</span>apache<span class="sy0">/</span>wordpress</div></td></tr></tbody></table></div>
<p>No related posts.</p>
<p class="nk-meta">Publicado en nomikos.org · recuperado de <a href="https://web.archive.org/web/20140702052434/http://nomikos.org/2012/09/wordpress-actualizar-version-o-plugins-sin-datos-ftp-ni-cambiar-permisos-de-archivos/">Wayback Machine</a> (página archivada) · <a href="../../2012.html">más posts de 2012</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2012-09-10-solucion-a-hp-warning-php-startup-unable-to-load-dynamic-library-en-ubuntu/index.html">← Ubuntu: Solución a &quot;PHP Warning: PHP Startup: Unable to load dynamic library...&quot;</a><a class="next" href="../2012-09-30-gnucash-solucion-a-unable-to-retrieve-quotes-for-these-items/index.html">GnuCash: Solución a &quot;Unable to retrieve quotes for these items...&quot; →</a></nav>
</div>
