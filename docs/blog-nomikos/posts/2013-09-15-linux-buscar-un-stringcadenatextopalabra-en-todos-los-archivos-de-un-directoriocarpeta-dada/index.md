---
title: "linux: Buscar un string/cadena/texto/palabra en todos los archivos de un directorio/carpeta dada."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a class="on" href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Sep</span><span class="d">15</span><span class="y">2013</span></div><h1 class="nk-title">linux: Buscar un string/cadena/texto/palabra en todos los archivos de un directorio/carpeta dada.<small>15 de septiembre de 2013 · nomikos.org</small></h1></div>
<div class="nk-story">
<p>Puedes usar <em>grep</em> con la opcion <em>-rI</em> (recursive, ignore binary files), por ejemplo buscar <em>foreach</em>:</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/></div></td><td><div class="bash codecolorer"><span class="kw2">grep</span> <span class="re5">-rI</span> <span class="st_h">'foreach'</span> <span class="sy0">/</span>var<span class="sy0">/</span>www<span class="sy0">/</span>apache<span class="sy0">/</span>codeigniter<span class="sy0">/</span><br/>
<span class="sy0">/</span>var<span class="sy0">/</span>www<span class="sy0">/</span>apache<span class="sy0">/</span>codeigniter<span class="sy0">/</span>disqus-comment-system<span class="sy0">/</span>manage.php:endforeach;<br/>
<span class="sy0">/</span>var<span class="sy0">/</span>www<span class="sy0">/</span>apache<span class="sy0">/</span>codeigniter<span class="sy0">/</span>disqus-comment-system<span class="sy0">/</span>manage.php:<span class="sy0">&lt;</span>?php foreach <span class="br0">(</span>dsq_options<span class="br0">(</span><span class="br0">)</span> <span class="kw2">as</span> <span class="re1">$opt</span><span class="br0">)</span> <span class="br0">{</span><br/>
<span class="sy0">/</span>var<span class="sy0">/</span>www<span class="sy0">/</span>apache<span class="sy0">/</span>codeigniter<span class="sy0">/</span>disqus-comment-system<span class="sy0">/</span>manage.php:foreach <span class="br0">(</span>get_plugins<span class="br0">(</span><span class="br0">)</span> <span class="kw2">as</span> <span class="re1">$key</span> =<span class="sy0">&gt;</span> <span class="re1">$plugin</span><span class="br0">)</span> <span class="br0">{</span></div></td></tr></tbody></table></div>
<p>No related posts.</p>
<p class="nk-meta">Publicado en nomikos.org · recuperado de <a href="https://web.archive.org/web/20140625124717/http://nomikos.org/2013/09/linux-buscar-un-stringcadenatextopalabra-en-todos-los-archivos-de-un-directoriocarpeta-dada/">Wayback Machine</a> (página archivada) · <a href="../../2013.html">más posts de 2013</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2013-05-28-git-comparar-archivosbranchs-con-diff/index.html">← GIT: comparar archivos/branchs con diff</a><a class="next" href="../2013-09-15-linux-solucion-a-apachectl-command-not-found-o-could-not-find-apachectl-or-apache2ctl/index.html">linux: Solución a &quot;apachectl Command Not Found&quot; o &quot;Could not find 'apachectl' or 'apache2ctl'.&quot; →</a></nav>
</div>
