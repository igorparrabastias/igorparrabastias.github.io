---
title: "MOC - music on console. Reproductor de audio en consola para linux."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a class="on" href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">May</span><span class="d">29</span><span class="y">2010</span></div><h1 class="nk-title">MOC - music on console. Reproductor de audio en consola para linux.<small>29 de mayo de 2010 · nomikos.org</small></h1></div>
<div class="nk-story">
<p>En un afán de economizar recursos heredado de los viejos tiempos o de simplemente poder acceder más rápidamente a las funciones de un programa mediante el teclado, siempre busco alternativas basadas en la consola o terminal.</p>
<p>Los reproductores de música generalmente son muy abusivos con el sistema. Te presento a <a href="http://moc.daper.net/" target="_blank">MOC</a> –music on console. Un reproductor de audio bastante completo si lo que básicamente quieres es escuchar radios on line y tus archivos locales de música. Permite guardar playlists, ver datos sobre la pista que está siendo ejecutada (nombre, duración, etc) y algo llamado “Replay Gain” que es lo que permite escuchar pistas de distintas fuentes a un mismo volumen –sin tener que estar ajustándolo manualmente a cada rato (debe ser algo común en la mayoría de los reproductores pero me llamó la atención el concepto. Es ese tipo de cosas que pasan desapercibidas pero que se notan inmediatamente cuando faltan).</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/></div></td><td><div class="bash codecolorer"><span class="co0"># fedora</span><br/>
<span class="kw2">sudo</span> yum <span class="kw2">install</span> moc<br/>
<span class="co0"># ubuntu</span><br/>
<span class="kw2">sudo</span> <span class="kw2">apt-get</span> <span class="kw2">install</span> moc</div></td></tr></tbody></table></div>
<p>Si esto no funciona, puedes bajarlo en <a href="http://moc.daper.net/download">http://moc.daper.net/download</a> e intentar compilarlo (<em>que el pingüino esté contigo</em>).</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/></div></td><td><div class="bash codecolorer"><span class="co0"># ejecutar moc</span><br/>
$ mocp<br/>
<span class="co0"># asi es muñec@ mocp</span><br/>
<br/>
<span class="co0"># moc (sin p) es para otra cosa</span><br/>
$ moc <span class="re5">-v</span><br/>
Qt Meta Object Compiler version <span class="nu0">26</span> <span class="br0">(</span>Qt 3.3.8b<span class="br0">)</span></div></td></tr></tbody></table></div>
<hr/>
<p><a href="img/c4c7920895.png"><img alt="" class="aligncenter size-medium wp-image-1069" height="223" loading="lazy" src="img/54b52296b0.png" title="moc - reproductor de audio" width="300"/></a></p>
<p><center><cite><em>Arriba moc tocando una radio en línea como el mejor, dub dubi dubi…<br/>Abajo moc cambiando de colores y agregando transparencia (apreta T).<br/>(El fondo pertenece a a la configuración del terminal).</em></cite></center></p>
<hr/>
<p>Algunos comandos básicos desde dentro de <em>moc</em> (distinguir entre minúsculas y mayúsculas):</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/>12<br/>13<br/>14<br/>15<br/>16<br/>17<br/>18<br/>19<br/>20<br/>21<br/>22<br/></div></td><td><div class="bash codecolorer"><span class="co0"># básico</span><br/>
h: ayuda concisa muy completa de comandos<br/>
ENTER: tócala sam<br/>
,: bajar volumen <span class="nu0">5</span><span class="sy0">%</span><br/>
.: subir volumen <span class="nu0">5</span><span class="sy0">%</span><br/>
s: parar<br/>
Q: salir<br/>
<br/>
<span class="co0"># comunes</span><br/>
ESPACIO: pausa<br/>
TAB: cambiar entre playlist y lista de archivos locales<br/>
a: agregar a playlist<br/>
d: sustraer a playlist<br/>
V: guardar playlist<br/>
o: tocar URL<br/>
CTRL-u: agregar URL a playlist <span class="br0">(</span>=<span class="sy0">&gt;</span> guardar<span class="br0">)</span><br/>
T: cambiar de colores y transparencia<br/>
<br/>
<span class="co0"># si quieres dejar libre el terminal para otro uso.</span><br/>
q: salir y dejar andando el servidor.<br/>
<span class="co0"># luego para matar el servidor</span><br/>
$ mocp <span class="re5">-x</span></div></td></tr></tbody></table></div>
<p>Hasta hace unos días no sabía como editar los nombres de las radios online agregadas al playlist, que es mi principal uso. Por casualidad llegué al archivo que define como <em>moc</em> lee y escribe los playlist: <a href="http://moc.sourcearchive.com/documentation/2.5.0~alpha4plus-psvn20091009/playlist__file_8c-source.html" target="_blank">playlist_file.c</a>. So, be continued…</p>
<p>No related posts.</p>
<p class="nk-meta">Publicado en nomikos.org · recuperado de <a href="https://web.archive.org/web/20140702051903/http://nomikos.org/2010/05/moc-music-on-console-reproductor-de-audio-en-consola-para-linux/">Wayback Machine</a> (página archivada) · <a href="../../2010.html">más posts de 2010</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2010-05-29-kde-4-4/index.html">← KDE 4.4.</a><a class="next" href="../2010-05-30-link-simbolicos-en-servidores-web/index.html">Link simbólicos en servidores web. →</a></nav>
</div>
