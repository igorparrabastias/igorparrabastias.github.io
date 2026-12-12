---
title: "Reutilización de comandos en bash con history y fc"
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a class="on" href="../../2009.html">2009</a><a href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Feb</span><span class="d">20</span><span class="y">2009</span></div><h1 class="nk-title">Reutilización de comandos en bash con history y fc<small>20 de febrero de 2009 · nomikos.info</small></h1></div>
<div class="nk-story">
<div class="photodropper"><a href="http://www.flickr.com/photos/67909013@N00/139352889/" target="_blank"><img alt="Cancer of america" border="0" class="nk-subimg small" loading="lazy" src="img/sub-5b96b160011f.png"/></a><small class="nk-sub">Imagen sustituta (la original se perdió): <a href="https://commons.wikimedia.org/wiki/File:Bash_screenshot.png">Bash screenshot.png</a>, Emx, GPL</small><br/></div>
<h2>history</h2>
<p>Bash mantiene un registro de todos los comandos que ejecutas en una terminal y los guarda al final de cada sesión en tu fichero personal .bash_history</p>
<p>Con toda seguridad ya has usado este registro al recuperar comandos anteriormente tipeados al apretar la flecha de cursor hacia arriba. Pero hay mucho más.</p>
<div style="clear:both"></div>
<p>Para ver estos comandos usa el comando history:</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="bash codecolorer" style="font-family:Monaco,Lucida Console,monospace"><span class="kw3">history</span></div></td></tr></tbody></table></div>
<p>en tu fichero .bashrc puedes configurar como funciona history</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/>12<br/></div></td><td><div class="bash codecolorer" style="font-family:Monaco,Lucida Console,monospace"><span class="co0"># guardar últimos 3000 comandos</span><br/>
<span class="kw3">export</span> <span class="re2">HISTFILESIZE</span>=<span class="nu0">3000</span><br/>
<br/>
<span class="co0"># no guardar comandos duplicados en todos los terminales abiertos</span><br/>
<span class="kw3">export</span> <span class="re2">HISTCONTROL</span>=ignoreboth<br/>
<br/>
<span class="co0"># alias para listar comandos ingresando parte de este</span><br/>
<span class="co0"># ej: hist ssh lista todos las sesiones ssh que has hecho</span><br/>
<span class="kw3">alias</span> <span class="re2">hist</span>=<span class="st_h">'history | grep $1'</span><br/>
<br/>
<span class="co0"># no guardar ciertos comandos</span><br/>
<span class="kw3">declare</span> <span class="re5">-x</span> <span class="re2">HISTIGNORE</span>=<span class="st_h">'ls:ll:ps -A'</span></div></td></tr></tbody></table></div>
<p><span id="more-91"></span></p>
<h2>fc</h2>
<p>fc es la abreviación de “fix command”. Viene de la antigüedad y la idea es que te permite modificar en un editor alguno de los útimos comandos que hayas usado. Usa help para saber más de él aunque yo pienso que su única utilidad en la actualidad es que es más corto que escribir history y sólo lista los últimos. Para ello úsalo con el modificador -l.</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/></div></td><td><div class="bash codecolorer" style="font-family:Monaco,Lucida Console,monospace"><span class="co0"># ayuda sobre fc</span><br/>
<span class="kw3">help</span> <span class="kw3">fc</span><br/>
<br/>
<span class="co0"># listar últimos comandos</span><br/>
<span class="kw3">fc</span> <span class="re5">-l</span><br/>
<br/>
<span class="co0"># editar comando n</span><br/>
<span class="kw3">fc</span> n <span class="br0">(</span>con n siendo el número del comando listado<span class="br0">)</span></div></td></tr></tbody></table></div>
<p>Este comando tiene una particularidad que puede ser muy peligrosa (por lo inesperado) o emocionante (si eso es posible) y es que el comando editado se ejecutará automáticamente al salir del editor. En verdad esto puede ser resultar emocionante si logras usarlo en un script.</p>
<p>Finalmente de que valdría sólo poder ver los comandos que has usado pero de lejos, sin poder tocarlos.</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/></div></td><td><div class="bash codecolorer" style="font-family:Monaco,Lucida Console,monospace"><span class="co0"># ejecuta el comando n</span><br/>
<span class="sy0">!</span>n<br/>
<br/>
<span class="co0"># ejecuta el úlitmo comando que empiece con com...</span><br/>
<span class="sy0">!</span>com...</div></td></tr></tbody></table></div>
<h2>Ejemplo de uso del comando “!”</h2>
<p><a href="img/72ff440033.png"><img alt="bash history fc" class="aligncenter size-medium wp-image-97" height="204" loading="lazy" src="img/288808541b.png" title="bash history fc" width="300"/></a></p>
<h2>Algunos atajos!</h2>
<p>Adquirir estas habilidades harán mucho más agradables tus sesiones obligadas con el terminal, como por ejemplo al usar <a href="http://es.wikipedia.org/wiki/Secure_Shell" target="_blank">SSH</a>.</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/>12<br/>13<br/>14<br/>15<br/>16<br/>17<br/></div></td><td><div class="bash codecolorer" style="font-family:Monaco,Lucida Console,monospace"><span class="co0"># ir al primer comando en history</span><br/>
<span class="br0">[</span>ALT<span class="br0">]</span> + <span class="sy0">&lt;</span><br/>
<span class="co0"># cancelar cambios a la actual linea</span><br/>
<span class="br0">[</span>ALT<span class="br0">]</span> + r<br/>
<span class="co0"># (reverse-i-search)</span><br/>
<span class="br0">[</span>CTRL<span class="br0">]</span> + r + <span class="br0">(</span>tipea un comando anteriormente ingresado<span class="br0">)</span><br/>
<br/>
<span class="co0"># estos son fantasticos:</span><br/>
<span class="co0"># moverse por el último argumento de comandos anteriores</span><br/>
<span class="br0">[</span>ALT<span class="br0">]</span> + .<br/>
<span class="br0">[</span>ALT<span class="br0">]</span> + _<br/>
<span class="co0"># por ejemplo aqui escribimos un argumento bastante largo</span><br/>
<span class="kw2">mkdir</span> <span class="sy0">/</span>var<span class="sy0">/</span>www<span class="sy0">/</span>html<span class="sy0">/</span>wordpress<span class="sy0">/</span>wp-content<span class="sy0">/</span>plugins<span class="sy0">/</span>nuevo-directorio<br/>
<span class="co0"># si hacemos</span><br/>
<span class="kw3">cd</span> <span class="br0">[</span>ALT<span class="br0">]</span> + .<br/>
<span class="co0"># completará a:</span><br/>
<span class="kw3">cd</span> <span class="sy0">/</span>var<span class="sy0">/</span>www<span class="sy0">/</span>html<span class="sy0">/</span>wordpress<span class="sy0">/</span>wp-content<span class="sy0">/</span>plugins<span class="sy0">/</span>nuevo-directorio</div></td></tr></tbody></table></div>
<p>Puedes encontrar más atajos como estos usa el manual online de bash</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/></div></td><td><div class="bash codecolorer" style="font-family:Monaco,Lucida Console,monospace"><span class="kw2">man</span> <span class="kw2">bash</span><br/>
<span class="co0"># para ubicar info relativa a history</span><br/>
<span class="co0"># tipea /history [ENTER]</span></div></td></tr></tbody></table></div>
<p class="nk-meta">Publicado en nomikos.info · recuperado de <a href="https://web.archive.org/web/20090803034310/http://nomikos.info/2009/02/20/reutilizacion-de-comandos-en-bash-con-history-y-fc.html">Wayback Machine</a> (página archivada) · <a href="../../2009.html">más posts de 2009</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2009-02-20-modificacion-dinamica-de-un-array-usando-foreach-y-while/index.html">← Modificación dinámica de un array usando foreach y while.</a><a class="next" href="../2009-03-01-recuperacion-de-archivos-borrados-en-linux-y-como-convertir-un-sistema-de-archivos-ufs-de-ext3-a-ext2/index.html">Recuperación de archivos borrados en linux y cómo convertir un sistema de archivos UFS de ext3 a ext2 →</a></nav>
</div>
