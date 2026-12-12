---
title: "TRON Legacy - análisis de comandos vistos en la película."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a class="on" href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Dic</span><span class="d">23</span><span class="y">2010</span></div><h1 class="nk-title">TRON Legacy - análisis de comandos vistos en la película.<small>23 de diciembre de 2010 · nomikos.org</small></h1></div>
<div class="nk-story">
<p>Estos comandos <i>ps</i> y <em>kill</em> se ven casi al principio de la película. En la vida real, también es muy común usarlos juntos.</p>
<h2>Identificar proceso</h2>
<p>Queremos listar todos los procesos (opción -e “every”) con toda la información posible (opción -f “full”) y filtrarla (|) para obtener todas las líneas (grep) que contengan “os12″ sin importar mayúsculas o minúsculas (opción -i)</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="bash codecolorer"><span class="kw2">ps</span> <span class="re5">-ef</span> <span class="sy0">|</span> <span class="kw2">grep</span> <span class="re5">-i</span> os12</div></td></tr></tbody></table></div>
<p><a href="img/39391ab41b.jpg"><img alt="" class="aligncenter size-full wp-image-2216" height="331" loading="lazy" src="img/39391ab41b.jpg" style="border:1px solid #383838" title="tron2-ps" width="630"/></a></p>
<h2>Matar proceso</h2>
<p>Una vez identificado el proceso (PID 17319) que contiene la palabra clave “os12″ enviarle una señal (kill) para que termine sus ejecución abruptamente (opción -9).</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="bash codecolorer"><span class="kw2">kill</span> <span class="re5">-9</span> <span class="nu0">17319</span></div></td></tr></tbody></table></div>
<p><a href="img/d905d32302.jpg"><img alt="" class="aligncenter size-full wp-image-2215" height="346" loading="lazy" src="img/d905d32302.jpg" style="border:1px solid #383838" title="tron2-kill" width="630"/></a></p>
<p>+info: <a href="../2010-11-09-como-forzar-el-cierre-de-aplicaciones-matar-que-no-responden-en-linux/index.html">Como forzar el cierre de aplicaciones (matar) que no responden en linux.</a></p>
<hr/>
<p>Y no sé si salieron más comandos en la película por que no terminé de verla. Me desilusionó bastante esta segunda parte. “Todo tiempo pasado fue mejor”, ah?</p>
<p>+info: </p>
<p>No related posts.</p>
<p class="nk-meta">Publicado en nomikos.org · recuperado de <a href="https://web.archive.org/web/20140630222857/http://nomikos.org/2010/12/tron-legacy-analisis-de-comandos-vistos-en-la-pelicula/">Wayback Machine</a> (página archivada) · <a href="../../2010.html">más posts de 2010</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2010-12-12-como-activar-y-desactivar-salvapantallasscreensaver-y-el-ahorro-de-energiapower-saving-del-monitor-en-linux-usando-xset/index.html">← Como activar y desactivar salvapantallas/screensaver y el ahorro de energia/power saving del monitor en linux usando xset.</a><a class="next" href="../2010-12-29-imagick-instalacion-en-ubuntu/index.html">Imagick: Instalación en Ubuntu. →</a></nav>
</div>
