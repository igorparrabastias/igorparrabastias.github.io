---
title: "Como forzar el cierre de aplicaciones (matar) que no responden en linux."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a class="on" href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Nov</span><span class="d">9</span><span class="y">2010</span></div><h1 class="nk-title">Como forzar el cierre de aplicaciones (matar) que no responden en linux.<small>9 de noviembre de 2010 · nomikos.org</small></h1></div>
<div class="nk-story">
<p>Te muestro 3 formas de forzar el cierre de aplicaciones y en general cualquier proceso. En unix a esta acción se le llama matar (kill) procesos.</p>
<h2>El más primitivo y efectivo es usando la línea de comando.</h2>
<p>Primero necesitas averiguar el pid del proceso (process identificator). Usamos <em>ps</em> con la opción <em>-e</em> que lista todos los procesos corriendo. Y lo filtramos con <em>grep</em> y el nombre o parte del nombre del proceso.</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/></div></td><td><div class="bash codecolorer"><span class="co0"># para firefox podemos hacer</span><br/>
$ <span class="kw2">ps</span> <span class="re5">-e</span> <span class="sy0">|</span><span class="kw2">grep</span> fire<br/>
<span class="nu0">12640</span> ?        00:00:00 firefox<br/>
<span class="nu0">12649</span> ?        01:08:<span class="nu0">31</span> firefox-bin</div></td></tr></tbody></table></div>
<p><span id="more-2071"></span></p>
<p>Ahora usamos el comando <em>kill</em> el cual manda una señal al proceso. Por defecto envía la señal TERM , la cual pide al proceso que termine en forma natural, como cuando haces click en [cerrar] del menú del programa o en la [X] de la ventana.<br/>
Esto es lo ideal por que da tiempo a guardar archivos y estados del programa. Pero cuando un programa no responde o se adueña del procesador/memoria puede ser necesario matarlo de verdad. Para esto le enviamos la señal KILL (9).</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/></div></td><td><div class="bash codecolorer"><span class="co0"># matar usando el pid y la señal KILL (9)</span><br/>
$ <span class="kw2">kill</span> <span class="re5">-9</span> <span class="nu0">12640</span></div></td></tr></tbody></table></div>
<h2>Usando los comandos top y htop.</h2>
<p>El comando <em>top</em> muestra los procesos que están corriendo de manera interactiva y con toda seguridad ya está incluida en tu linux. Para matar en top apretas <em>k</em> con lo que te pide ingresar el pid. </p>
<p><a href="img/dfd0dde988.png"><img alt="" class="aligncenter size-full wp-image-2078" height="470" loading="lazy" src="img/dfd0dde988.png" title="top" width="625"/></a></p>
<p>Mejor que top es <em>htop</em> (sudo apt-get install htop) que agrega colores y mas facilidad de uso mediante las teclas de cursor.</p>
<p><em>htop</em> es fácilmente configurable apretando [F2]. Puedes ocultar/mostrar columnas, cambiar el orden, que por defecto es por CPU, etc. Todo con la teclas de cursor, [ESPACIO], [ENTER] y [ESC].</p>
<p>Para matar en htop te mueves al proceso usando las teclas de cursor y apretando [F9]. Esto te muestra todas las señales disponibles a la izquierda. Te mueves a SIGKILL (9) y [ENTER].</p>
<p><a href="img/302fe5b2e3.png"><img alt="" class="aligncenter size-full wp-image-2073" height="470" loading="lazy" src="img/302fe5b2e3.png" title="htop" width="625"/></a></p>
<h2>Usando xkill de X</h2>
<p>El sistema de ventanas X con que corre tu linux y que es independiente de tu escritorio KDE, Gnome, XFCE,… te ofrece la forma más rápida y subrepticia de matar. Apretas [CTRL] [ALT] y [ESC]. Con esto tu cursor se transformará en una calavera. Sólo basta poner la calavera sobre la ventana víctima y disparar con el mouse. RIP.</p>
<p><a href="img/0f23bf6ba2.png"><img alt="" class="aligncenter size-full wp-image-2079" height="217" loading="lazy" src="img/0f23bf6ba2.png" title="xkill" width="575"/></a></p>
<p>No related posts.</p>
<p class="nk-meta">Publicado en nomikos.org · recuperado de <a href="https://web.archive.org/web/20140702045458/http://nomikos.org/2010/11/como-forzar-el-cierre-de-aplicaciones-matar-que-no-responden-en-linux/">Wayback Machine</a> (página archivada) · <a href="../../2010.html">más posts de 2010</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2010-11-08-video-crawler-test-2/index.html">← Video crawler test 2</a><a class="next" href="../2010-11-10-javascript-definir-una-funcion-similar-a-htmlspecialchars-de-php/index.html">Javascript: definir una función similar a htmlspecialchars de PHP. →</a></nav>
</div>
