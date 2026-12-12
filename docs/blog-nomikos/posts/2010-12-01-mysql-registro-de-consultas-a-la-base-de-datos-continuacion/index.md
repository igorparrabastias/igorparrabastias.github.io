---
title: "MySQL: registro de consultas a la base de datos --continuación."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a class="on" href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Dic</span><span class="d">1</span><span class="y">2010</span></div><h1 class="nk-title">MySQL: registro de consultas a la base de datos --continuación.<small>1 de diciembre de 2010 · nomikos.org</small></h1></div>
<div class="nk-story">
<h2>Donde ubicar el archivo log – en este caso mysql.log</h2>
<p>Debe poder ser escrito por el usuario <em>mysql</em> para no hacer mayores cambios el mejor directorio para esto es /tmp ya que generalmente esta abierto para escritura para todos.</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/></div></td><td><div class="bash codecolorer">$ <span class="kw2">ls</span> <span class="re5">-ld</span> <span class="sy0">/</span>tmp<br/>
drwxrwxrwt <span class="nu0">16</span> root root <span class="nu0">40960</span> <span class="nu0">2010</span>-<span class="nu0">12</span>-01 <span class="nu0">13</span>:00 <span class="sy0">/</span>tmp</div></td></tr></tbody></table></div>
<p>Las tres <em>w</em> significan <em>writeable</em> para el dueño, el grupo y otros.</p>
<h2>Seguridad</h2>
<p>Este archivo –mysql.log– registrará todas las consultas a la base de datos incluyendo passwords, nombres de usuario, etc; eso depende de los programas que consultan la base de  datos. En un servidor o computador en que hay varios usuarios es mejor proteger este archivo deshabilitando la lectura por cualquiera.</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/></div></td><td><div class="bash codecolorer"><span class="co0"># dar permiso de lectura/escritura solo su dueño (usuario mysql)</span><br/>
$ <span class="kw2">sudo</span> <span class="kw2">chmod</span> <span class="nu0">600</span> <span class="sy0">/</span>tmp<span class="sy0">/</span>mysql.log <br/>
<span class="br0">[</span><span class="kw2">sudo</span><span class="br0">]</span> password <span class="kw1">for</span> nomikos: <br/>
$ <span class="kw2">ls</span> <span class="re5">-l</span> <span class="sy0">/</span>tmp<span class="sy0">/</span>mysql.log <br/>
<span class="re5">-rw-------</span> <span class="nu0">1</span> mysql mysql <span class="nu0">87398</span> <span class="nu0">2010</span>-<span class="nu0">12</span>-01 <span class="nu0">13</span>:<span class="nu0">20</span> <span class="sy0">/</span>tmp<span class="sy0">/</span>mysql.log</div></td></tr></tbody></table></div>
<h2>Como leer mysql.log</h2>
<p>Luego, como el archivo esta protegido contra lecturas, debes usar sudo.</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/></div></td><td><div class="bash codecolorer"><span class="co0"># revisar todo el archivo usando el comando less</span><br/>
$ <span class="kw2">sudo</span> <span class="kw2">less</span> <span class="sy0">/</span>tmp<span class="sy0">/</span>mysql.log <br/>
<span class="co0"># revisar la ultimas 100 lineas</span><br/>
$ <span class="kw2">sudo</span> <span class="kw2">tail</span> <span class="re5">-100</span> <span class="sy0">/</span>tmp<span class="sy0">/</span>mysql.log <br/>
<span class="co0"># ver todo lo que se va a agregando al archivo en vivo</span><br/>
$ <span class="kw2">sudo</span> <span class="kw2">tail</span> <span class="re5">-f</span> <span class="sy0">/</span>tmp<span class="sy0">/</span>mysql.log</div></td></tr></tbody></table></div>
<h2>Limitar tamaño del archivo mysql.log</h2>
<p>Bueno, este post está dirigido a programadores que generalmente trabajan aislados en localhost. Manejar una base de datos en linea es tarea para un administrador experimentado, pues la metidas de pata pueden ser letales, como se comprende fácilmente.</p>
<p>Ahora, este archivo puede crecer rápida y enormemente. Entre otras cosas agotar el espacio del directorio /tmp puede interrumpir muchos otros procesos e incluso colgar todo el sistema. En realidad el lugar más apropiado para poner archivos los con tamaño variable es /var/log/.</p>
<p>En un servidor en línea se usa rotación de archivos logs para incrementar la seguridad de no perder nada. Pero eso es tarea de administradores. Como nosotros sólo queremos revisar este archivo con fines de depuración, aquí va un pequeño script para limitar el tamaño… [luego] </p>
<p>No related posts.</p>
<p class="nk-meta">Publicado en nomikos.org · recuperado de <a href="https://web.archive.org/web/20140701025252/http://nomikos.org/2010/12/mysql-registro-de-consultas-a-la-base-de-datos-continuacion/">Wayback Machine</a> (página archivada) · <a href="../../2010.html">más posts de 2010</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2010-12-00-ie6-la-pesadilla-de-todo-desarrollador-web/index.html">← IE6 - La pesadilla de todo desarrollador web.</a><a class="next" href="../2010-12-07-uso-de-la-opcion-help-para-obtener-ayuda-sobre-comandos-en-linux/index.html">Uso de la opción --help para obtener ayuda sobre comandos en linux. →</a></nav>
</div>
