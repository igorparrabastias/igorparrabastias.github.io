---
title: "Como activar y desactivar salvapantallas/screensaver y el ahorro de energia/power saving del monitor en linux usando xset."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a class="on" href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Dic</span><span class="d">12</span><span class="y">2010</span></div><h1 class="nk-title">Como activar y desactivar salvapantallas/screensaver y el ahorro de energia/power saving del monitor en linux usando xset.<small>12 de diciembre de 2010 · nomikos.org</small></h1></div>
<div class="nk-story">
<p>Desde que uso KDE version 4.4+ se me hizo imposible evitar que el monitor entrara en modo de ahorro de energía a los 10 minutos de inactividad usando el panel de control (system settings). </p>
<p>Por fin he encontrado un modo de solucionar esto usando la linea de comando. Y el comando es <em>xset</em>.</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/>12<br/>13<br/>14<br/>15<br/>16<br/>17<br/>18<br/>19<br/>20<br/>21<br/>22<br/>23<br/>24<br/>25<br/>26<br/>27<br/></div></td><td><div class="bash codecolorer"><span class="co0"># viendo el manual de xset se encontrará todo lo que sigue</span><br/>
$ <span class="kw2">man</span> <span class="kw2">xset</span><br/>
<br/>
NAME<br/>
       <span class="kw2">xset</span> - user preference utility <span class="kw1">for</span> X<br/>
<br/>
SYNOPSIS<br/>
       <span class="kw2">xset</span> <span class="br0">[</span>-display display<span class="br0">]</span><br/>
       <span class="br0">[</span>-b<span class="br0">]</span> <span class="br0">[</span>b <span class="br0">{</span>on<span class="sy0">|</span>off<span class="br0">}</span><span class="br0">]</span> <span class="br0">[</span>b <span class="br0">[</span>volume <span class="br0">[</span>pitch <span class="br0">[</span>duration<span class="br0">]</span><span class="br0">]</span><span class="br0">]</span><span class="br0">]</span><br/>
       <span class="br0">[</span>-bc<span class="br0">]</span> <span class="br0">[</span><span class="kw2">bc</span><span class="br0">]</span><br/>
       <span class="br0">[</span>-c<span class="br0">]</span> <span class="br0">[</span>c <span class="br0">{</span>on<span class="sy0">|</span>off<span class="br0">}</span><span class="br0">]</span> <span class="br0">[</span>c <span class="br0">[</span>volume<span class="br0">]</span><span class="br0">]</span><br/>
       <span class="br0">[</span>+dpms<span class="br0">]</span> <span class="br0">[</span>-dpms<span class="br0">]</span><br/>
            <span class="br0">[</span>dpms standby <span class="br0">[</span> <span class="kw3">suspend</span> <span class="br0">[</span> off<span class="br0">]</span><span class="br0">]</span><span class="br0">]</span>      <span class="br0">[</span>dpms force <span class="br0">{</span>standby<span class="sy0">|</span><span class="kw3">suspend</span><span class="sy0">|</span>off<span class="sy0">|</span>on<span class="br0">}</span><span class="br0">]</span><br/>
       <span class="br0">[</span><span class="re2">fp</span>=pathlist<span class="br0">]</span> <span class="br0">[</span>-fp=pathlist<span class="br0">]</span> <span class="br0">[</span>+<span class="re2">fp</span>=pathlist<span class="br0">]</span> <span class="br0">[</span>fp-pathlist<span class="br0">]</span> <span class="br0">[</span>fp+pathlist<span class="br0">]</span><br/>
       <span class="br0">[</span>fp default<span class="br0">]</span> <span class="br0">[</span>fp rehash<span class="br0">]</span><br/>
       <span class="br0">[</span>-led <span class="br0">[</span>integer<span class="sy0">|</span>named indicator<span class="br0">]</span><span class="br0">]</span> <span class="br0">[</span>led <span class="br0">[</span>integer<span class="sy0">|</span>named indicator<span class="br0">]</span><span class="br0">]</span><br/>
       <span class="br0">[</span>led <span class="br0">{</span>on<span class="sy0">|</span>off<span class="br0">}</span><span class="br0">]</span><br/>
       <span class="br0">[</span>mouse <span class="br0">[</span>accel_mult<span class="br0">[</span><span class="sy0">/</span>accel_div<span class="br0">]</span> <span class="br0">[</span>threshold<span class="br0">]</span><span class="br0">]</span><span class="br0">]</span> <span class="br0">[</span>mouse default<span class="br0">]</span><br/>
       <span class="br0">[</span>p pixel color<span class="br0">]</span><br/>
       <span class="br0">[</span>-r <span class="br0">[</span>keycode<span class="br0">]</span><span class="br0">]</span>  <span class="br0">[</span>r <span class="br0">[</span>keycode<span class="br0">]</span><span class="br0">]</span> <span class="br0">[</span>r <span class="br0">{</span>on<span class="sy0">|</span>off<span class="br0">}</span><span class="br0">]</span> <span class="br0">[</span>r rate delay <span class="br0">[</span>rate<span class="br0">]</span><span class="br0">]</span><br/>
       <span class="br0">[</span>s <span class="br0">[</span>length <span class="br0">[</span>period<span class="br0">]</span><span class="br0">]</span><span class="br0">]</span> <span class="br0">[</span>s <span class="br0">{</span>blank<span class="sy0">|</span>noblank<span class="br0">}</span><span class="br0">]</span> <span class="br0">[</span>s <span class="br0">{</span>expose<span class="sy0">|</span>noexpose<span class="br0">}</span><span class="br0">]</span> <span class="br0">[</span>s <span class="br0">{</span>on<span class="sy0">|</span>off<span class="br0">}</span><span class="br0">]</span> <span class="br0">[</span>s default<span class="br0">]</span> <span class="br0">[</span>s activate<span class="br0">]</span> <span class="br0">[</span>s reset<span class="br0">]</span><br/>
       <span class="br0">[</span>q<span class="br0">]</span><br/>
<br/>
DESCRIPTION<br/>
       This program is used to <span class="kw1">set</span> various user preference options of the display.<br/>
<br/>
... etc ...</div></td></tr></tbody></table></div>
<p>Para ver la actual configuración:</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="bash codecolorer">$ <span class="kw2">xset</span> <span class="re5">-q</span></div></td></tr></tbody></table></div>
<p>Para desactivar el salvapantallas:</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="bash codecolorer">$ <span class="kw2">xset</span> s off</div></td></tr></tbody></table></div>
<p>Para activar y desactivar el ahorro de energía del monitor:</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/></div></td><td><div class="bash codecolorer"><span class="co0"># desactivar</span><br/>
$ <span class="kw2">xset</span> <span class="re5">-dpms</span><br/>
<span class="co0"># activar</span><br/>
$ <span class="kw2">xset</span> +dpms</div></td></tr></tbody></table></div>
<p>Para configurar los tiempos para cada uno de 3 modos (standby, suspend, off) se dan 3 valores numéricos en segundos en el siguiente orden:</p>
<blockquote><p>xset dpms [en espera] [suspender] [apagado]</p></blockquote>
<p>Luego para evitar efectivamente el apagado automático del monitor hacemos:</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/></div></td><td><div class="bash codecolorer"><span class="co0"># activamos</span><br/>
$ <span class="kw2">xset</span> +dpms<br/>
<span class="co0"># y luego configuramos </span><br/>
$ <span class="kw2">xset</span> dpms <span class="nu0">0</span> <span class="nu0">0</span> <span class="nu0">0</span></div></td></tr></tbody></table></div>
<p>No related posts.</p>
<p class="nk-meta">Publicado en nomikos.org · recuperado de <a href="https://web.archive.org/web/20140701051411/http://nomikos.org/2010/12/como-activar-y-desactivar-salvapantallasscreensaver-y-el-ahorro-de-energiapower-saving-del-monitor-en-linux-usando-xset/">Wayback Machine</a> (página archivada) · <a href="../../2010.html">más posts de 2010</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2010-12-11-midnight-commander-historial-de-entradas-por-teclado/index.html">← midnight-commander: historial de entradas por teclado.</a><a class="next" href="../2010-12-23-tron-legacy-analisis-de-comandos-vistos-en-la-pelicula/index.html">TRON Legacy - análisis de comandos vistos en la película. →</a></nav>
</div>
