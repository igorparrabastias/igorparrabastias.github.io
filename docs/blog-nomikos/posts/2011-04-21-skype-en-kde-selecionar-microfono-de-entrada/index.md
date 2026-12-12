---
title: "Skype en KDE: Selecionar micrófono de entrada."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a href="../../2010.html">2010</a><a class="on" href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Abr</span><span class="d">21</span><span class="y">2011</span></div><h1 class="nk-title">Skype en KDE: Selecionar micrófono de entrada.<small>21 de abril de 2011 · nomikos.info</small></h1></div>
<div class="nk-story">
<p>No espero que esta sea una solución global. Sólo quiero dejar constancia de una que es sencilla y muy adecuada para evitar ponerse a editar archivos ocultos de configuración que lo mejor es que continúen ocultos. No queremos dejar bueno el micrófono a cambio de perder el terrible sorraund, cierto?</p>
<h2>Instalar o ejecutar pavucontrol</h2>
<p>pavucontrol (Pulse Audio Volume Control) permite elegir fácilmente las entradas y salidas para cada aplicación.<span id="more-2334"></span></p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/></div></td><td><div class="bash codecolorer"><span class="co0"># instalar </span><br/>
$ <span class="kw2">sudo</span> <span class="kw2">apt-get</span> <span class="kw2">install</span> pavucontrol<br/>
<span class="co0"># ejecutar</span><br/>
$ pavucontrol <span class="sy0">&amp;</span></div></td></tr></tbody></table></div>
<h2>Realiza una prueba en skype</h2>
<p>En Opciones &gt; dispositivos de sonido &gt; Hacer un llamada de prueba (Make a test call). </p>
<p><a href="https://web.archive.org/web/2014/http://nomikos.info/wp-content/uploads/2011/04/skype1.png"><em class="nk-missing">[imagen no recuperada: skype1.png]</em></a></p>
<h2>Seleccionar dispositivo de entrada</h2>
<p>Inmediatamente en <em>pavucontrol</em> selecciona la pestaña <em>recording</em> y elige el dispositivo correcto desde la lista. En mi caso el micrófono está incluido en la webcam VX-800.</p>
<p><a href="https://web.archive.org/web/2014/http://nomikos.info/wp-content/uploads/2011/04/skype.png"><em class="nk-missing">[imagen no recuperada: skype.png]</em></a></p>
<p>Es necesario estar corriendo una llamada para que aparezca <em>Skype</em> en <em>pavucontrol</em>. Así que también puedes hacerlo mientras haces una llamada a un contacto.</p>
<p class="nk-meta">Publicado en nomikos.info · recuperado de <a href="https://web.archive.org/web/20111105022735/http://nomikos.info/2011/04/21/skype-en-kde-selecionar-microfono-de-entrada.html">Wayback Machine</a> (página archivada) · <a href="../../2011.html">más posts de 2011</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2011-03-31-netbeans-usa-favoritos-para-organizar-mejor-tu-archivos-de-trabajo/index.html">← Netbeans: Usa favoritos para organizar mejor tu archivos de trabajo.</a><a class="next" href="../2011-04-27-musica-cine-y-television-legal-libre-y-gratuita-en-internet-una-guia-para-madres-y-profesoras/index.html">“Música, cine y televisión legal, libre y gratuita en Internet”: una guía para madres y profesoras. →</a></nav>
</div>
