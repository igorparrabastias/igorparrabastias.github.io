---
title: "Comando chmod – Modificación de accesos a un archivo"
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a class="on" href="../../2009.html">2009</a><a href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Ago</span><span class="d">1</span><span class="y">2009</span></div><h1 class="nk-title">Comando chmod – Modificación de accesos a un archivo<small>1 de agosto de 2009 · nomikos.info</small></h1></div>
<div class="nk-story">
<div class="wp-chmod-calc">
</div>
<blockquote><p>
No he podido hacer que esta calculadora aparezca en otro lugar más que en el principio. Es un muy sencillo plugin WP que hice para enmascarar el script en javascript desarrollado por <a href="alphamegahosting.com" target="_blank">Jeroen Vermeulen</a>. Si lo quieres deja un comentario y si no, también. Como ves es un excelente juguete para practicar lo que aquí veremos.</p>
<p>NomikOS.-</p>
</blockquote>
<h2>Introducción</h2>
<p>El comando chmod (<u>ch</u>ange <u>mod</u>e) permite asignar a un archivo o directorio distintos tipo de accesos –o permisos de acceso–  a distintos tipos de usuarios.</p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/></div></td><td><div class="php codecolorer" style="white-space:nowrap">man <a href="http://www.php.net/chmod"><span class="kw3">chmod</span></a><br/>
NAME<br/>
       <a href="http://www.php.net/chmod"><span class="kw3">chmod</span></a> <span class="sy0">-</span> change <a href="http://www.php.net/file"><span class="kw3">file</span></a> mode bits<br/>
SYNOPSIS<br/>
       <a href="http://www.php.net/chmod"><span class="kw3">chmod</span></a> <span class="br0">[</span>OPTION<span class="br0">]</span><span class="sy0">...</span> MODE<span class="br0">[</span><span class="sy0">,</span>MODE<span class="br0">]</span><span class="sy0">...</span> <a href="http://www.php.net/file"><span class="kw3">FILE</span></a><span class="sy0">...</span><br/>
       <a href="http://www.php.net/chmod"><span class="kw3">chmod</span></a> <span class="br0">[</span>OPTION<span class="br0">]</span><span class="sy0">...</span> OCTAL<span class="sy0">-</span>MODE <a href="http://www.php.net/file"><span class="kw3">FILE</span></a><span class="sy0">...</span><br/>
       <a href="http://www.php.net/chmod"><span class="kw3">chmod</span></a> <span class="br0">[</span>OPTION<span class="br0">]</span><span class="sy0">...</span> <span class="sy0">--</span>reference<span class="sy0">=</span>RFILE <a href="http://www.php.net/file"><span class="kw3">FILE</span></a><span class="sy0">...</span><br/>
<br/>
<span class="co2"># o sea basicamente el formato es:<br/>
</span><a href="http://www.php.net/chmod"><span class="kw3">chmod</span></a> <span class="br0">[</span>opciones<span class="br0">]</span> permisos archivo<span class="br0">[</span>s<span class="br0">]</span></div></td></tr></tbody></table></div>
<h2>Tipos de permisos</h2>
<p>Tenemos 3 tipos de permisos de acceso que pueden ser otorgados o revocados a cada archivo:</p>
<blockquote>
<li><b>r</b> read: lectura
<li><b>w</b> write: escritura –modificación, borrado, renombrado
<li><b>x</b> execute: ejecución –si es archivo, acceso si es directorio
</li></li></li></blockquote>
<h2>Tipos de usuarios</h2>
<p>Tenemos 4 tipo de usuarios: usuario, grupo, otros y todos.</p>
<blockquote>
<li><b>u</b> user: dueño del archivo
<li><b>g</b> group: grupo al que pertenece el archivo
<li><b>o</b> others: el resto de usuarios
<li><b>a</b> all: todos los usuarios
</li></li></li></li></blockquote>
<h2>Opciones</h2>
<p>Los más usados son:</p>
<blockquote>
<li><b>R</b> recursive: aplica el comando recursivamente a todos los archivos y subdirectorios de un directorio.
<li><b>v</b> verbose: informa de resultados por cada archivo procesado (no muy útil en verdad).
<p>Recuerda que las opciones siempre se anteceden por un (y sólo un) guión (-). Por ejemplo:</p>
<p>chmod -vR ugo=rwx archivo
</p></li></li></blockquote>
<h2>Operadores</h2>
<p>Los permisos pueden ser otorgados de la siguiente manera. Luego veremos otra forma, la octal.</p>
<blockquote>
<li><b>+</b> agrega permiso
<li><b>-</b> elimina permiso
<li><b>=</b> hace igual a (los ejemplos aclararán esto)
</li></li></li></blockquote>
<h2>Ejemplos con notación literal</h2>
<p>Para entender la diferencia entre = y +/- fíjate muy bien en los comentarios (nada más) y (y mantiene los demás)</p>
<div class="codecolorer-container fortran blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/>12<br/>13<br/>14<br/>15<br/>16<br/>17<br/>18<br/>19<br/>20<br/>21<br/>22<br/>23<br/></div></td><td><div class="fortran codecolorer" style="white-space:nowrap"># en general haremos combinaciones<span class="sy0">:</span> ugoa <span class="br0">[</span>operador<span class="br0">]</span> permisos<br/>
<span class="co1">chmod u/g/o/a +/-/= r/w/x</span><br/>
<br/>
# puedes definir varios accesos a varios archivos en un sólo paso<br/>
# separando por comas los permisos y por espacios los archivos<br/>
<span class="co1">chmod u+rwx, go+rx, go-w archivo1 archivo2</span><br/>
<br/>
# dueño lee, escribe y ejecuta <span class="br0">(</span>es decir, permite todo tipo de acceso<span class="br0">)</span><br/>
<span class="co1">chmod u=rwx archivo</span><br/>
<br/>
# grupo lee y ejecuta <span class="br0">(</span>nada más<span class="br0">)</span><br/>
# otros leen y escriben <span class="br0">(</span>nada más<span class="br0">)</span><br/>
<span class="co1">chmod g=rx, o=rw archivo</span><br/>
<br/>
# dueño agrega permiso de escritura <span class="br0">(</span>y mantiene los demás<span class="br0">)</span><br/>
# grupo agrega permisos de lectura y ejecución <span class="br0">(</span>y mantiene los demás<span class="br0">)</span><br/>
# grupo elimina permisos de escritura <span class="br0">(</span>y mantiene los demás<span class="br0">)</span><br/>
<span class="co1">chmod u+w, g+rx, g-w archivo</span><br/>
<br/>
# ahora dicho más sencillamente<span class="sy0">:</span><br/>
# grupo y otros sólo pueden ejecutar el archivo<br/>
# el dueño puede leerlo y ejecutarlo manteniendo otros permisos ya dados<br/>
<span class="co1">chmod go=x, u+rx archivo</span></div></td></tr></tbody></table></div>
<h2>Modo octal</h2>
<p>Con lo ya visto puedes definir todos los tipos de permisos de una manera bastante representativa, verdad? Cuando ya tienes más experiencia buscas elegancia y eficiencia. Con el modo octal logras esto.<br/>
Le llamamos octal porque usa números en <a href="http://es.wikipedia.org/wiki/Sistema_octal" target="_blank">base 8</a>: un modo de contar con el que podemos obtener todos los números (0 .. infinito) usando sólo los dígitos 0 a 7.</p>
<blockquote><p>
Solo recuerda esto. En una escala de 1 a 7:</p>
<li> Lo más preciado es poder leer un archivo. Le damos un  4.
<li> Después, es poder escribir en él –no necesariamente leerlo. Le damos un 2.
<li> Lo mínimo que podemos hacer con un archivo es poder ejecutarlo –sin saber como está escrito ni poder modificarlo. Le damos un 1.
<li> En verdad, lo mínimo que podemos hacer con un archivo es nada. Le damos un 0.
<p>Ahora, si podemos hacer todo lo que queramos con el archivo –leerlo, modificarlo y ejecutarlo– le damos la suma de todos, un 7 (4+2+1)</p>
<p>Asimilándolo al formato r-w-x tenemos:</p>
<li> <b>r</b> -leer- es un <b>4</b>
<li> <b>w</b> -escribir- es un <b>2</b>
<li> <b>x</b> -ejecutar- es un <b>1</b>
</li></li></li></li></li></li></li></blockquote>
<p>Ahora que sabemos que como interpretar estos números, los usaremos escribiéndolos en un determinado orden.<br/>
Este orden determina a que tipo de usuario (<i>ugo</i>) le asignamos que tipo de permiso –dado por los números 4,2,1,0,7; basándonos en su posición.</p>
<blockquote>
<li> posición 1: <b>u</b> -dueño
<li> posición 2: <b>g</b> -grupo
<li> posición 3: <b>o</b> -otros
<p>posición 1 posición 2  posición 3 -&gt; u g o</p>
<p>Nota:</p>
<p>El tipo de usuarios <i>a</i> (all: todos) está implicita, ya que u+g+o=a<br/>
usuario + grupo + otros = todos
</p></li></li></li></blockquote>
<p>Eso es todo. Sencillo verdad?</p>
<h2>Ejemplos con notación octal</h2>
<p>Fíjate como obtenemos todas las combinaciones posibles sumando los permisos básicos 4, 2 y 1.</p>
<div class="codecolorer-container fortran blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/>12<br/>13<br/>14<br/></div></td><td><div class="fortran codecolorer" style="white-space:nowrap"># dueño puede leer, escribir y ejecutar <span class="br0">(</span><span class="nu0">4</span><span class="sy0">+</span><span class="nu0">2</span><span class="sy0">+</span><span class="nu0">1</span><span class="br0">)</span><br/>
# grupo puede escribir y ejecutar <span class="br0">(</span><span class="nu0">2</span><span class="sy0">+</span><span class="nu0">1</span><span class="br0">)</span> <span class="sy0">--</span>no leer<br/>
# otros no tiene ningún acceso <span class="br0">(</span><span class="nu0">0</span><span class="br0">)</span><br/>
<span class="co1">chmod 730 archivo</span><br/>
<br/>
# este tipo de permiso es muy usado en archivos de servidores web<br/>
# dueño puede leer y escribir <span class="br0">(</span><span class="nu0">4</span><span class="sy0">+</span><span class="nu0">2</span><span class="br0">)</span><br/>
# grupo y otros sólo pueden leer <span class="br0">(</span><span class="nu0">4</span><span class="br0">)</span><br/>
<span class="co1">chmod 644 archivo</span><br/>
<br/>
# este tipo de permiso es muy usado en directorios de servidores web<br/>
# dueño puede leer, escribir y acceder al directorio<br/>
# grupo y otros pueden leer y acceder <span class="br0">(</span><span class="nu0">4</span><span class="sy0">+</span><span class="nu0">1</span><span class="br0">)</span> achivos al directorio<br/>
<span class="co1">chmod 755 directorio</span></div></td></tr></tbody></table></div>
<p>La notación r-w-x es la usada por el comando <i>ls -l</i> para decirnos los permisos de cada archivo:</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/></div></td><td><div class="bash codecolorer" style="white-space:nowrap">drwxr-xr-x  2 nomikos <span class="kw2">users</span>      104 2009-07-10 03:54 backups<br/>
<span class="re5">-rwxr-xr-x</span>  1 nomikos <span class="kw2">users</span>   103282 2009-07-10 03:56 program<br/>
<span class="re5">-rw-r--r--</span>  1 nomikos <span class="kw2">users</span> <span class="nu0">19734183</span> <span class="nu0">2009</span>-07-<span class="nu0">31</span> 07:<span class="nu0">27</span> blog.sql</div></td></tr></tbody></table></div>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/></div></td><td><div class="php codecolorer" style="white-space:nowrap"><span class="sy0">-</span>rwxr<span class="sy0">-</span>xr<span class="sy0">-</span>x <span class="co1">// se representa como 755 en notación octal.</span><br/>
<span class="sy0">-</span>rw<span class="sy0">-</span>rw<span class="sy0">-</span>r<span class="sy0">--</span> <span class="co1">// se representa como 664 en notación octal.</span><br/>
<span class="sy0">-</span>r<span class="sy0">-</span>x<span class="sy0">------</span> <span class="co1">// se representa como 500 en notación octal.</span></div></td></tr></tbody></table></div>
<blockquote><p>
El primer guión (-) dice que es un archivo regular, podría ser (d) de directorio, (l) link simbólico y otros.
</p></blockquote>
<p>Por último, en general los links simbólicos siempre muestran todos los permisos para todos los tipos de usuarios:</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/></div></td><td><div class="bash codecolorer" style="white-space:nowrap">lrwxrwxrwx   <span class="nu0">1</span> root root     <span class="nu0">3</span> <span class="nu0">2009</span>-07-<span class="nu0">18</span> <span class="nu0">15</span>:<span class="nu0">50</span> X11R6 -<span class="sy0">&gt;</span> X11<br/>
lrwxrwxrwx   <span class="nu0">1</span> root root     <span class="nu0">8</span> <span class="nu0">2009</span>-07-<span class="nu0">18</span> <span class="nu0">15</span>:<span class="nu0">50</span> adm -<span class="sy0">&gt;</span> <span class="sy0">/</span>var<span class="sy0">/</span>adm</div></td></tr></tbody></table></div>
<p>Eso es normal y no significa que el archivo apuntado tenga esos permisos. Si aplicas chmod a uno de estos archivos –los links tambien son archivos– los permisos se darán al archivo apuntado.</p>
<p><h2>Posts relacionados:</h2><ol><li><a href="../2009-08-18-chmod-avanzado/index.html" rel="bookmark" title="Permanent Link: Comando chmod -R (recursivo) en directorios y archivos por separado">Comando chmod -R (recursivo) en directorios y archivos por separado</a></li></ol></p>
<p class="nk-meta">Publicado en nomikos.info · recuperado de <a href="https://web.archive.org/web/20090928040917/http://nomikos.info/2009/08/01/chmod-modificacion-de-accesos-a-un-archivo.html">Wayback Machine</a> (página archivada) · <a href="../../2009.html">más posts de 2009</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2009-07-31-cambiar-mime-type-de-un-archivo-o-su-tipo/index.html">← Cambiar mime-type de un archivo o su tipo.</a><a class="next" href="../2009-08-01-frases-celebres-sobre-linux/index.html">Frases celebres sobre linux. →</a></nav>
</div>
