---
title: "Ubuntu: Solución a \"PHP Warning: PHP Startup: Unable to load dynamic library...\""
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a class="on" href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Sep</span><span class="d">10</span><span class="y">2012</span></div><h1 class="nk-title">Ubuntu: Solución a &quot;PHP Warning: PHP Startup: Unable to load dynamic library...&quot;<small>10 de septiembre de 2012 · nomikos.org</small></h1></div>
<div class="nk-story">
<blockquote><p>PHP Warning:  PHP Startup: Unable to load dynamic library ‘/usr/lib/php5/20090626+lfs/imap.so’ – /usr/lib/php5/20090626+lfs/imap.so: cannot open shared object file: No such file or directory in Unknown on line 0</p>
<p>PHP Warning:  PHP Startup: Unable to load dynamic library ‘/usr/lib/php5/20090626+lfs/snmp.so’ – /usr/lib/php5/20090626+lfs/snmp.so: cannot open shared object file: No such file or directory in Unknown on line 0</p></blockquote>
<p>Fácil:</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/></div></td><td><div class="bash codecolorer"><span class="kw2">sudo</span> <span class="kw2">apt-get</span> <span class="kw2">install</span> php5-imap<br/>
<span class="kw2">sudo</span> <span class="kw2">apt-get</span> <span class="kw2">install</span> php5-snmp</div></td></tr></tbody></table></div>
<p>No related posts.</p>
<p class="nk-meta">Publicado en nomikos.org · recuperado de <a href="https://web.archive.org/web/20140702054725/http://nomikos.org/2012/09/solucion-a-hp-warning-php-startup-unable-to-load-dynamic-library-en-ubuntu/">Wayback Machine</a> (página archivada) · <a href="../../2012.html">más posts de 2012</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2012-09-08-solucion-a-unable-to-qualify-my-own-domain-name-en-ubuntu-localhost/index.html">← Ubuntu: Solución a &quot;unable to qualify my own domain name...&quot; en localhost.</a><a class="next" href="../2012-09-14-wordpress-actualizar-version-o-plugins-sin-datos-ftp-ni-cambiar-permisos-de-archivos/index.html">Wordpress: Actualizar versión o plugins sin datos ftp ni cambiar permisos de archivos. →</a></nav>
</div>
