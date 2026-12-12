---
title: "MOC - music on console. Error debido al volumen alto."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a class="on" href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">May</span><span class="d">31</span><span class="y">2010</span></div><h1 class="nk-title">MOC - music on console. Error debido al volumen alto.<small>31 de mayo de 2010 · nomikos.org</small></h1></div>
<div class="nk-story">
<p>El siguiente error puede aparecer en moc cuando tienes el volumen muy alto. Se supone que está arreglado en la última versión SVN.</p>
<blockquote><p>mocp: interface_elements.c:3436: iface_set_mixer_value: Assertion `value &gt;= 0 &amp;&amp; value &lt;= 100' failed.<br/>
Aborted</p></blockquote>
<p>Fuente: <a href="http://moc.daper.net/node/565" target="_blank">http://moc.daper.net/node/565</a></p>
<p>Una solución rápida es bajar el volumen con algún control que tengas en tu escritorio (y no me refiero al control remoto de la tele) y podrás iniciar mocp como de costumbre. ALSA (Advanced Linux Sound Architecture) es muy común en linux. Prueba a usar alsamixer para controlar el volumen.</p>
<div class="codecolorer-container text blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="text codecolorer">$ alsamixer</div></td></tr></tbody></table></div>
<p><a href="img/e2843b88b8.png"><img alt="" class="aligncenter size-full wp-image-1173" height="313" loading="lazy" src="img/e2843b88b8.png" title="alsamixer" width="619"/></a></p>
<p>Funciona con las teclas de cursor. TAB cambia entre playback y captura. ESC para salir.</p>
<p>No related posts.</p>
<p class="nk-meta">Publicado en nomikos.org · recuperado de <a href="https://web.archive.org/web/20140703005355/http://nomikos.org/2010/05/moc-music-on-console-error-debido-al-volumen-alto/">Wayback Machine</a> (página archivada) · <a href="../../2010.html">más posts de 2010</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2010-05-30-script-para-borrar-todos-los-procesos-generados-por-el-comando-at/index.html">← Script para borrar todos los procesos generados por el comando at.</a><a class="next" href="../2010-05-31-moc-music-on-console-edicion-de-playlist/index.html">MOC – music on console. Edición de playlist. →</a></nav>
</div>
