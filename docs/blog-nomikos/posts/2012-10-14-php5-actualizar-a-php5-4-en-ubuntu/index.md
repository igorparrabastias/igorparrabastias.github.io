---
title: "PHP5: Actualizar a php5.4 en Ubuntu."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a class="on" href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Oct</span><span class="d">14</span><span class="y">2012</span></div><h1 class="nk-title">PHP5: Actualizar a php5.4 en Ubuntu.<small>14 de octubre de 2012 · nomikos.org</small></h1></div>
<div class="nk-story">
<p>Ya sea para programar en <em>localhost</em> o para un servidor en producción esa aconsejable usar la última versión de PHP. En estos momentos: 5.4</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/></div></td><td><div class="bash codecolorer"><span class="kw2">sudo</span> add-apt-repository ppa:ondrej<span class="sy0">/</span>php5<br/>
<span class="kw2">sudo</span> <span class="kw2">apt-get</span> update<br/>
<span class="kw2">sudo</span> <span class="kw2">apt-get</span> <span class="kw2">install</span> php5</div></td></tr></tbody></table></div>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/></div></td><td><div class="bash codecolorer">php <span class="re5">-v</span><br/>
PHP 5.4.6-<span class="nu0">2</span>~precise+<span class="nu0">1</span> <span class="br0">(</span>cli<span class="br0">)</span> <span class="br0">(</span>built: Aug <span class="nu0">30</span> <span class="nu0">2012</span> <span class="nu0">14</span>:<span class="nu0">38</span>:<span class="nu0">34</span><span class="br0">)</span> <br/>
Copyright <span class="br0">(</span>c<span class="br0">)</span> <span class="nu0">1997</span>-<span class="nu0">2012</span> The PHP Group<br/>
Zend Engine v2.4.0, Copyright <span class="br0">(</span>c<span class="br0">)</span> <span class="nu0">1998</span>-<span class="nu0">2012</span> Zend Technologies</div></td></tr></tbody></table></div>
<p><a href="img/222691ef73.png"><img alt="" class="aligncenter size-full wp-image-2340" height="183" loading="lazy" src="img/222691ef73.png" title="phpinfo() 2012-10-14 13-50-08" width="620"/></a></p>
<p>No related posts.</p>
<p class="nk-meta">Publicado en nomikos.org · recuperado de <a href="https://web.archive.org/web/20140701070124/http://nomikos.org/2012/10/php5-actualizar-a-php5-4-en-ubuntu/">Wayback Machine</a> (página archivada) · <a href="../../2012.html">más posts de 2012</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2012-10-03-encuentro-linux-2012-curico/index.html">← Encuentro Linux 2012</a><a class="next" href="../2012-10-14-php5-solucion-a-warning-creating-default-object-from-empty-value-in-y-mensajes-e-strict/index.html">PHP5: Solución a &quot;Warning: Creating default object from empty value in...&quot; y mensajes E_STRICT. →</a></nav>
</div>
