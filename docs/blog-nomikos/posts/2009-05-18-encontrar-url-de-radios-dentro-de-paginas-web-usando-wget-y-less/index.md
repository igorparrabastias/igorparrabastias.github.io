---
title: "Encontrar URL de radios dentro de páginas web usando wget y less"
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a class="on" href="../../2009.html">2009</a><a href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">May</span><span class="d">18</span><span class="y">2009</span></div><h1 class="nk-title">Encontrar URL de radios dentro de páginas web usando wget y less<small>18 de mayo de 2009 · nomikos.info</small></h1></div>
<div class="nk-story">
<div class="photodropper"><a href="http://www.flickr.com/photos/12278642@N02/2947380305/" target="_blank" title="music@work"><img alt="music@work" border="0" loading="lazy" src="img/566ca9cbf8.jpg"/></a><br/><small><a href="http://creativecommons.org/licenses/by-nc-sa/2.0/" target="_blank" title="Attribution-NonCommercial-ShareAlike License"></a> <a href="http://www.photodropper.com/photos/" target="_blank">photo</a> credit: <a href="http://www.flickr.com/photos/12278642@N02/2947380305/" target="_blank" title="meeg-el">meeg-el</a></small></div>
<p>Generalmente las radios online dan un pequeño archivo que puedes bajar/abrir directamente con tu reproductor de música. Y así puedes guardarlo y ejecutarlo cada vez que quieras sin tener que visitar la página cada vez.</p>
<p>Eso es lo ideal. Pero también muchas buenas páginas web de radios tienen el reproductor incrustado. Eso no es ideal y lo vamos a arreglar altiro.</p>
<div style="clear:both"></div>
<blockquote><p>Nota para los vapuleados camaradas usuarios de MS-Windows:<br/>
Antes de seguir te digo que esto también lo puedes hacer en Windows mirando el código fuente (hay una opción para esto en el menú ver de Internet Explorer) y reingresando direcciones de frames, si es necesario, al mismo browser hasta encontrar el URL de la radio.</p></blockquote>
<p>Nos abocaremos a esta tarea usando los comandos wget y less, para los cuales este post es sólo una introducción, ya profundizaremos más en estas herramientas super cojonudas:<span id="more-311"></span></p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/>12<br/>13<br/>14<br/>15<br/>16<br/>17<br/>18<br/>19<br/>20<br/>21<br/></div></td><td><div class="bash codecolorer" style="white-space:nowrap"><span class="co0"># Baja la página</span><br/>
<span class="kw2">wget</span> http:<span class="sy0">//</span>www.elconquistadorfm.cl<span class="sy0">/</span>radio2.html<br/>
<br/>
<span class="co0"># Mira su código HTML (-i: case insensitive para búsquedas)</span><br/>
<span class="kw2">less</span> <span class="re5">-i</span> radio2.html<br/>
<br/>
<span class="co0"># Busca donde comienza la etiqueta object: Apreta / y escribe &lt;object</span><br/>
<span class="co0"># /&lt;object[ENTER]</span><br/>
<span class="co0"># Como usamos la opción -i encontrará tanto object como OBJECT</span><br/>
<br/>
<span class="co0"># Busca una etiqueta param cuyo atributo sea filename, url o src</span><br/>
<span class="co0"># y copia su valor. Por ejemplo:</span><br/>
<span class="co0"># &lt;param name="filename" value="mms://200.27.86.250/radioconquistador3"&gt;</span><br/>
<br/>
<span class="co0"># q para salir de less</span><br/>
<br/>
<span class="co0"># Ya tienes el URL. Ahora puedes abrirlo con tu reproductor preferido.</span><br/>
<br/>
<span class="co0"># Yo uso exaile para snap my fingers</span><br/>
exaile mms:<span class="sy0">//</span>200.27.86.250<span class="sy0">/</span>radioconquistador3 <span class="sy0">&amp;</span><br/>
<span class="co0"># Para recuperar la linea de comando [CONTROL]-c</span></div></td></tr></tbody></table></div>
<p><a href="http://exaile.org" target="_blank">Exaile</a> es el reproductor por defecto en <a href="http://zenwalk.org" target="_blank">Zenwalk 6</a>.</p>
<p>Hay páginas que incrustan el reproductor en etiquetas frame o iframe.</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/>12<br/>13<br/>14<br/></div></td><td><div class="bash codecolorer" style="white-space:nowrap"><span class="kw2">wget</span> http:<span class="sy0">//</span>www.digitalfm.cl<span class="sy0">/</span><br/>
<span class="kw2">less</span> <span class="re5">-i</span> index.html<br/>
<br/>
<span class="co0"># En este caso busca una etiqueta frame o iframe</span><br/>
<span class="co0"># /frame[ENTER]</span><br/>
<span class="co0"># &lt;frame src="/prontus_digitalfm/site/edic/base/port/inicio.html"&gt;</span><br/>
<span class="co0"># y copia el valor de su atributito src</span><br/>
<br/>
<span class="co0"># Vuele a salir de less y baja la página de ese frame directamente</span><br/>
<span class="co0"># y luego continua como antes</span><br/>
<br/>
<span class="kw2">wget</span> http:<span class="sy0">//</span>www.digitalfm.cl<span class="sy0">/</span>prontus_digitalfm<span class="sy0">/</span>site<span class="sy0">/</span>edic<span class="sy0">/</span>base<span class="sy0">/</span>port<span class="sy0">/</span>inicio.html<br/>
<span class="kw2">less</span> <span class="re5">-i</span> inicio.html<br/>
exaile mms:<span class="sy0">//</span>RUTASFM.mercurio.cl<span class="sy0">/</span>lowstreaminternet2004 <span class="sy0">&amp;</span></div></td></tr></tbody></table></div>
<p>Hay aún otros casos donde se usa ajax para  ejecutar el reproductor. Sólo te diré, y esto vale plata, que para tratar con páginas basadas en ajax debes analizar la transmisión de datos entre browser y servidor. Echa una mirada a <a href="http://www.wireshark.org/" target="_blank">wireshark</a>.</p>
<p>Para este último caso no está de más decir que puedes <a href="https://web.archive.org/web/2014/http://nomikos.info/enviar-un-mensaje-de-contacto/">contactarme</a> para obtener ayuda específica.</p>
<p class="nk-meta">Publicado en nomikos.info · recuperado de <a href="https://web.archive.org/web/20100125053333/http://nomikos.info/2009/05/18/encontrar-url-de-radios-dentro-de-paginas-web-usando-wget-y-less.html">Wayback Machine</a> (página archivada) · <a href="../../2009.html">más posts de 2009</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2009-05-16-funcion-php-para-transformar-fechas-formateadas-a-timeunix/index.html">← Función PHP para transformar fechas formateadas a unixtime</a><a class="next" href="../2009-05-29-uso-de-la-linea-de-comando-para-mysql-tutorial/index.html">Uso de la linea de comando para MySQL – Tutorial →</a></nav>
</div>
