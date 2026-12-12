---
title: "Descubre el origen de los errores en tu sitio web revisando los log del servidor."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a href="../../2010.html">2010</a><a class="on" href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">May</span><span class="d">12</span><span class="y">2011</span></div><h1 class="nk-title">Descubre el origen de los errores en tu sitio web revisando los log del servidor.<small>12 de mayo de 2011 · nomikos.info</small></h1></div>
<div class="nk-story">
<p>Cuando obtienes errores inexplicables a primera vista en tu sitio web lo primero, lo primero y repito lo primero, para que no se me olvide de nuevo a mi tampoco, es revisar los logs de errores.</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/></div></td><td><div class="bash codecolorer"><span class="co0"># en apache/ubuntu</span><br/>
$ <span class="kw2">tail</span> <span class="sy0">/</span>var<span class="sy0">/</span>log<span class="sy0">/</span>apache2<span class="sy0">/</span>error.log<br/>
<span class="co0"># en apache/centos</span><br/>
$ <span class="kw2">tail</span> <span class="sy0">/</span>var<span class="sy0">/</span>log<span class="sy0">/</span>httpd<span class="sy0">/</span>error_log<br/>
<span class="co0"># en nginx/ubuntu</span><br/>
$ <span class="kw2">tail</span> <span class="sy0">/</span>var<span class="sy0">/</span>log<span class="sy0">/</span>nginx<span class="sy0">/</span>error.log</div></td></tr></tbody></table></div>
<p><span id="more-2378"></span></p>
<p><strong>cpanel</strong></p>
<p>Si sólo puedes acceder a tu sitio mediante cpanel u otro panel de control, también deben estar disponibles estos logs. Aquí se ve clarito “Error Log” a la derecha.</p>
<p><a href="https://web.archive.org/web/2014/http://nomikos.info/wp-content/uploads/2011/05/cpanellogin.net-2011-05-12-13h-20m-36s.png"><em class="nk-missing">[imagen no recuperada: cpanellogin.net-2011-05-12-13h-20m-36s.png]</em></a></p>
<p>Este log sólo guarda errores concernientes al servidor, si también quieres que registre los errores de PHP:</p>
<p><strong>Errores de PHP</strong></p>
<p>En php.ini debes tener activado el log errores:</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="bash codecolorer">log_errors = On</div></td></tr></tbody></table></div>
<p>Ten en cuenta que la siguiente directiva activa/desactiva el despliege de errores a la salida estándar o sea al navegador. Es muy útil (talvez fundamental) al desarrollar. Pero en un sitio en línea pónlo en Off y revisa errores usando sólo el log.</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="bash codecolorer">display_errors = On</div></td></tr></tbody></table></div>
<p>De nuevo si no tienes acceso a php.ini del servidor puedes configurar estas directivas al comienzo de tu aplicación usando <a href="http://www.php.net/manual/es/function.ini-set.php">ini-set</a>:</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/></div></td><td><div class="bash codecolorer">ini_set<span class="br0">(</span><span class="st_h">'log_errors'</span>, <span class="st_h">'On'</span><span class="br0">)</span><br/>
ini_set<span class="br0">(</span><span class="st_h">'display_errors'</span>, <span class="st_h">'Off'</span><span class="br0">)</span></div></td></tr></tbody></table></div>
<p>Hey! tambien puedes hacerlo mediante .htaccess de apache:</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/></div></td><td><div class="bash codecolorer">php_flag log_errors On<br/>
php_flag display_errors Off</div></td></tr></tbody></table></div>
<p><strong>Cambiar ubicación del log de errores de PHP</strong></p>
<p>En php.ini puedes indicar un archivo al cual enviar los errores. Por supuesto este archivo de tener permisos de escritura para el servidor: 646 o 666 son apropiados.</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/></div></td><td><div class="bash codecolorer"><span class="co0"># en php.ini</span><br/>
error_log = <span class="sy0">/</span>ruta<span class="sy0">/</span>al<span class="sy0">/</span>archivo<br/>
<span class="co0"># o dentro de la aplicación</span><br/>
ini_set<span class="br0">(</span><span class="st_h">'error_log'</span>, <span class="st_h">'/ruta/al/archivo'</span><span class="br0">)</span>;</div></td></tr></tbody></table></div>
<hr/>
<p>Lamento decir que todo esto depende de otras configuraciones del servidor. Pero generalmente funcionarán. Por ejemplo algunos hostings compartidos no permiten usar .htaccess pero sí un php.ini local en el directorio raiz.</p>
<p>Si tienes problemas pregunta no más, seguro que ya pasé por eso y si no lo vemos.</p>


<hr/><p><h2>Posts relacionados:</h2><ol><li><a href="../2011-05-06-servidor-web-nginx-502-bad-gateway/index.html" rel="bookmark" title="Permanent Link: Servidor web nginx: 502 Bad Gateway.">Servidor web nginx: 502 Bad Gateway.</a></li>
<li><a href="../2010-12-01-mysql-registro-de-consultas-a-la-base-de-datos-continuacion/index.html" rel="bookmark" title="Permanent Link: MySQL: registro de consultas a la base de datos –continuación.">MySQL: registro de consultas a la base de datos –continuación.</a></li>
</ol></p>
<p class="nk-meta">Publicado en nomikos.info · recuperado de <a href="https://web.archive.org/web/20111117015606/http://nomikos.info/2011/05/12/descubre-el-origen-de-los-errores-en-tu-sitio-web-revisando-los-log-del-servidor.html">Wayback Machine</a> (página archivada) · <a href="../../2011.html">más posts de 2011</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2011-05-06-servidor-web-nginx-502-bad-gateway/index.html">← Servidor web nginx: 502 Bad Gateway.</a><a class="next" href="../2011-05-13-php-aplicar-correctamente-funcion-file-exists/index.html">PHP: Aplicar correctamente función file_exists. →</a></nav>
</div>
