---
title: "Imagick: Instalación en Ubuntu."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a class="on" href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Dic</span><span class="d">29</span><span class="y">2010</span></div><h1 class="nk-title">Imagick: Instalación en Ubuntu.<small>29 de diciembre de 2010 · nomikos.org</small></h1></div>
<div class="nk-story">
<p>Ubuntu nuevamente me sorprende gratamente. Estoy trabajando en una aplicación en que necesito convertir documentos pdf a imágenes. Es bien engorroso (y puede llegar a ser muy demoroso) instalar todo a mano.</p>
<p>En ubuntu sólo hacemos:</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/></div></td><td><div class="bash codecolorer">$ <span class="kw2">sudo</span> <span class="kw2">apt-get</span> <span class="kw2">install</span> php5-imagick<br/>
$ <span class="kw2">sudo</span> service apache2 restart</div></td></tr></tbody></table></div>
<p>Comprobamos listando los módulos instalados:</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/></div></td><td><div class="bash codecolorer">$ php -m<span class="sy0">|</span><span class="kw2">grep</span> imagick<br/>
imagick</div></td></tr></tbody></table></div>
<p>Y 15 segundos después puedes seguir dedicando tu tiempo a lo que realmente importa. LA raja.</p>
<p>No related posts.</p>
<p class="nk-meta">Publicado en nomikos.org · recuperado de <a href="https://web.archive.org/web/20140701053116/http://nomikos.org/2010/12/imagick-instalacion-en-ubuntu/">Wayback Machine</a> (página archivada) · <a href="../../2010.html">más posts de 2010</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2010-12-23-tron-legacy-analisis-de-comandos-vistos-en-la-pelicula/index.html">← TRON Legacy - análisis de comandos vistos en la película.</a><a class="next" href="../2011-01-11-pecl-y-phpize-permiso-denegado-en-directorio-tmp/index.html">pecl y phpize: permiso denegado en directorio /tmp. →</a></nav>
</div>
