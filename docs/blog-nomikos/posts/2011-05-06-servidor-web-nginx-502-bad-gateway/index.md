---
title: "Servidor web nginx: 502 Bad Gateway."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a href="../../2010.html">2010</a><a class="on" href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">May</span><span class="d">6</span><span class="y">2011</span></div><h1 class="nk-title">Servidor web nginx: 502 Bad Gateway.<small>6 de mayo de 2011 · nomikos.info</small></h1></div>
<div class="nk-story">
<p>Estoy viendo que este error es muy común en nginx. Lo pagó caro mi ex-teclado cuando instalé este servidor la semana pasada. Así que aquí van un par de tutos (independientes entre sí):</p>
<p><strong>1.- Configurar el tamaño de buffers:</strong></p>
<p>Esto tiene que ver con el tamaño de página en memoria del sistema operativo huésped. Lo averiguas con:<span id="more-2371"></span></p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/></div></td><td><div class="bash codecolorer">$ getconf PAGESIZE<br/>
<span class="nu0">4096</span></div></td></tr></tbody></table></div>
<p>Nginx usa este valor si no se configura explícitamente, 4 kb parecen ser muy poco para el ruso bueno pa’l vodka y los huevos duros (este servidor es ruso). Así que lo arreglamos así:</p>
<p>Es necesario agregar o modificar un par de directivas en el archivo de configuración de nginx.</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/>12<br/>13<br/></div></td><td><div class="bash codecolorer">$ <span class="kw2">cat</span> <span class="sy0">/</span>etc<span class="sy0">/</span>nginx<span class="sy0">/</span>nginx.conf  <span class="sy0">//</span> En Ubuntu<br/>
user www-data;<br/>
worker_processes  <span class="nu0">1</span>;<br/>
... etc ...<br/>
http <span class="br0">{</span><br/>
    include       <span class="sy0">/</span>etc<span class="sy0">/</span>nginx<span class="sy0">/</span>mime.types;<br/>
... etc ...<br/>
<br/>
<span class="co0"># aqui estan</span><br/>
     fastcgi_buffers <span class="nu0">16</span> 16k;<br/>
     fastcgi_buffer_size 32k;<br/>
... etc ...<br/>
<span class="br0">}</span></div></td></tr></tbody></table></div>
<p><strong>2.- Reiniciar PHP</strong></p>
<p>Si lo anterior no ha resultado intenta  reiniciar PHP.-</p>
<p>En este caso lo uso con PHP, pero he visto este servidor  muy relacionado a java también.<br/>
Bueno pasa que, y por eso más que nada estoy escribiendo esto ahora, este servidor a diferencia de Apache corre PHP como CGI y no como módulo, lo que al parecer le resta estabilidad. He leído que <em>PHP-FPM</em> es una mejor opción frente a <em>spawn-fcgi</em>, que es el programa que hecha a correr PHP como CGI. Si no sabes que significa todo esto, pues yo tampoco. :\ Más adelante quizás lo veamos si este problema sigue dando la lata.</p>
<p>Lo que pasa es que algunos errores en el script PHP que comúnmente debieran ser, creo yo, manejados como “errores fatales” están matando el proceso entero. </p>
<p>Así que prueba a reiniciar PHP. En mi caso sería como sigue:</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="bash codecolorer">$ <span class="kw2">sudo</span> <span class="sy0">/</span>etc<span class="sy0">/</span>init.d<span class="sy0">/</span>php-fastcgi restart</div></td></tr></tbody></table></div>


<hr/><p><h2>Posts relacionados:</h2><ol><li><a href="../2011-05-12-descubre-el-origen-de-los-errores-en-tu-sitio-web-revisando-los-log-del-servidor/index.html" rel="bookmark" title="Permanent Link: Descubre el origen de los errores en tu sitio web revisando los log del servidor.">Descubre el origen de los errores en tu sitio web revisando los log del servidor.</a></li>
</ol></p>
<p class="nk-meta">Publicado en nomikos.info · recuperado de <a href="https://web.archive.org/web/20110903215245/http://nomikos.info/2011/05/06/servidor-web-nginx-502-bad-gateway.html">Wayback Machine</a> (página archivada) · <a href="../../2011.html">más posts de 2011</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2011-05-05-licencia-publica-no-seas-maricon/index.html">← Licencia pública “No seas maricón”.</a><a class="next" href="../2011-05-12-descubre-el-origen-de-los-errores-en-tu-sitio-web-revisando-los-log-del-servidor/index.html">Descubre el origen de los errores en tu sitio web revisando los log del servidor. →</a></nav>
</div>
