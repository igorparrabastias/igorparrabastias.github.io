---
title: "Sobreescribiendo archivos de sólo lectura en vi."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a class="on" href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Jun</span><span class="d">5</span><span class="y">2010</span></div><h1 class="nk-title">Sobreescribiendo archivos de sólo lectura en vi.<small>5 de junio de 2010 · nomikos.org</small></h1></div>
<div class="nk-story">
<p>Esto es muy común. Estar editando un archivo en <em>vi</em> –o tal vez en cualquier otro editor de consola– y cuando vas a guardar simplemente se te prohíbe. Cuando ya pasa varias veces las imprecaciones ya no sirven de nada y empiezas a buscar una solución. Una vez lo hice y proponían unos manejos tan complicados que simplemente me dije que mejor sería tener cuidado de no volver a caer en la misma situación y usar siempre <em>sudo</em> antes de editar algún archivo que no fuera mío (de configuración principalmente). </p>
<p><a href="img/ccbc57c522.png"><img alt="" class="aligncenter size-full wp-image-1375" height="381" loading="lazy" src="img/ccbc57c522.png" title="read-only-in-vim" width="632"/></a></p>
<p>Pues no, siempre termina ocurriendo otra vez! Casi sin darme cuenta empecé a rodear el problema de una manera –ahora obvia– sencilla y rápida.</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/>12<br/>13<br/>14<br/>15<br/>16<br/>17<br/>18<br/></div></td><td><div class="bash codecolorer"><span class="co0"># en la última línea de vi aparece algo así:</span><br/>
<span class="sy0">/</span>etc<span class="sy0">/</span>php5<span class="sy0">/</span>conf.d<span class="sy0">/</span>xdebug.ini<span class="br0">[</span>+<span class="br0">]</span><span class="br0">[</span>RO<span class="br0">]</span><br/>
E45: <span class="st_h">'readonly'</span> option is <span class="kw1">set</span> <span class="br0">(</span>add <span class="sy0">!</span> to override<span class="br0">)</span><br/>
<span class="co0"># o algo así:</span><br/>
<span class="st0">"/etc/php5/conf.d/xdebug.ini"</span> E212: Can t open <span class="kw2">file</span> <span class="kw1">for</span> writing<br/>
<br/>
<span class="co0"># interrumpe el programa con [CTRL-z] y mira que permisos hay</span><br/>
$ ll <span class="sy0">/</span>etc<span class="sy0">/</span>php5<span class="sy0">/</span>conf.d<span class="sy0">/</span>xdebug.ini <br/>
<span class="re5">-rw-r--r--</span> <span class="nu0">1</span> root root <span class="nu0">309</span> <span class="nu0">2010</span>-06-05 <span class="nu0">16</span>:08 <span class="sy0">/</span>etc<span class="sy0">/</span>php5<span class="sy0">/</span>conf.d<span class="sy0">/</span>xdebug.ini<br/>
<br/>
<span class="co0"># da permisos de escritura a otros (o según corresponda)</span><br/>
$ <span class="kw2">sudo</span> <span class="kw2">chmod</span> o+<span class="kw2">w</span>  <span class="sy0">/</span>etc<span class="sy0">/</span>php5<span class="sy0">/</span>conf.d<span class="sy0">/</span>xdebug.ini<br/>
<br/>
<span class="co0"># vuelve a vi con fg y guarda y sale como de costumbre :wq o :wq!</span><br/>
$ <span class="kw3">fg</span><br/>
<br/>
<span class="co0"># vuelve a dejar los permisos como estaban</span><br/>
$ <span class="kw2">sudo</span> <span class="kw2">chmod</span> o-w  <span class="sy0">/</span>etc<span class="sy0">/</span>php5<span class="sy0">/</span>conf.d<span class="sy0">/</span>xdebug.ini</div></td></tr></tbody></table></div>
<p>Comando fg: <a href="http://www.computerhope.com/unix/ufg.htm" target="_blank">http://www.computerhope.com/unix/ufg.htm</a></p>
<p>No related posts.</p>
<p class="nk-meta">Publicado en nomikos.org · recuperado de <a href="https://web.archive.org/web/20140702041039/http://nomikos.org/2010/06/sobreescribiendo-archivos-de-solo-lectura-en-vi/">Wayback Machine</a> (página archivada) · <a href="../../2010.html">más posts de 2010</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2010-06-05-narracion-de-arthur-gordon-pym-edgar-allan-poe-podcast-en-6-capitulos/index.html">← Narración de Arthur Gordon Pym - Edgar Allan Poe (Podcast en 6 capítulos)</a><a class="next" href="../2010-06-05-midnight-commander-login-automatico-en-ftp/index.html">midnight-commander – login automático en FTP usando .netrc →</a></nav>
</div>
