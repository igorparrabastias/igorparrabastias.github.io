---
title: "Realizar una actualización automática de Wordpress sin dar datos de FTP."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a class="on" href="../../2009.html">2009</a><a href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Ago</span><span class="d">18</span><span class="y">2009</span></div><h1 class="nk-title">Realizar una actualización automática de Wordpress sin dar datos de FTP.<small>18 de agosto de 2009 · nomikos.info</small></h1></div>
<div class="nk-story">
<div class="photodropper"><a href="http://www.flickr.com/photos/72645106@N00/26655206/" target="_blank" title="200303281543"><img alt="200303281543" border="0" loading="lazy" src="img/e2a906dd94.jpg"/></a><br/><small><a href="http://creativecommons.org/licenses/by-sa/2.0/" target="_blank" title="Attribution-ShareAlike License"></a> <a href="http://www.photodropper.com/photos/" target="_blank">photo</a> credit: <a href="http://www.flickr.com/photos/72645106@N00/26655206/" target="_blank" title="mackz">mackz</a></small></div>
<p>WordPress se actualiza periódicamente. Una y hasta dos veces al mes aparece ese mensaje “Por favor actualiza a la última versión” al tope de la página de administración.</p>
<p>Afortunadamente desde la versión 2.7 se puede hacer automáticamente con sólo un click.</p>
<p>Al parecer no hay problemas en la mayoría de hostings compartidos. Pero si manejas tu propio hosting o VPS podría pasarte que WP te pide datos de acceso FTP para llevar a cabo la actualización. Ellos dicen, y de seguro que es así, que no guardan estos datos. Pero siempre es incómodo dar datos de autentificación en una línea abierta.</p>
<p>La manera más fácil y rápida de evitarlo es dando privilegios al servidor para que pueda sobreescribir el directorio de WP.</p>
<p>1.- Averigua qué usuario corre httpd (servidor Apache) o lighttpd (lighttpd), etc…</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/></div></td><td><div class="bash codecolorer">$ <span class="kw2">pstree</span> <span class="re5">-u</span> <span class="sy0">|</span> <span class="kw2">grep</span> httpd<br/>
<span class="sy0">|</span>-httpd---<span class="nu0">10</span><span class="sy0">*</span><span class="br0">[</span>httpd<span class="br0">(</span>apache<span class="br0">)</span><span class="br0">]</span></div></td></tr></tbody></table></div>
<p>Ahá! el usuario apache</p>
<p>2.- Hazlo dueño del directorio de tu blog.</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="bash codecolorer"><span class="kw2">chown</span> <span class="re5">-R</span> apache: myblog<span class="sy0">/</span></div></td></tr></tbody></table></div>
<p>3.- Corrre ahora la actualización automática desde el panel de administración de WP.</p>
<p>4.- Vuelve a hacerte dueño del directorio de tu blog. En este ejemplo usuario nomikos.</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="bash codecolorer"><span class="kw2">chown</span> <span class="re5">-R</span> nomikos: myblog<span class="sy0">/</span></div></td></tr></tbody></table></div>
<p>Eso es todo. No habrá tomado más de 1 minuto.</p>


<hr/><p><h2>Posts relacionados:</h2><ol><li><a href="../2010-12-01-mysql-registro-de-consultas-a-la-base-de-datos-continuacion/index.html" rel="bookmark" title="Permanent Link: MySQL: registro de consultas a la base de datos –continuación.">MySQL: registro de consultas a la base de datos –continuación.</a></li>
<li><a href="../2011-03-26-mysql-hacer-una-particion-propia-para-las-base-de-datos-mysql/index.html" rel="bookmark" title="Permanent Link: MySQL: Hacer una partición propia para las base de datos MySQL.">MySQL: Hacer una partición propia para las base de datos MySQL.</a></li>
<li><a href="../2010-11-27-mysql-registro-de-consultas-a-la-base-de-datos/index.html" rel="bookmark" title="Permanent Link: MySQL: registro de consultas a la base de datos.">MySQL: registro de consultas a la base de datos.</a></li>
<li><a href="../2010-06-08-wordpress-plugin-calculadora-chmod/index.html" rel="bookmark" title="Permanent Link: WordPress plugin – calculadora chmod.">WordPress plugin – calculadora chmod.</a></li>
<li><a href="../2009-07-14-creacion-de-urls-personalizados-para-plugins-de-wordpress-wp-rewrite/index.html" rel="bookmark" title="Permanent Link: Creación de URLs personalizados para plugins de wordpress.">Creación de URLs personalizados para plugins de wordpress.</a></li>
</ol></p>
<p class="nk-meta">Publicado en nomikos.info · recuperado de <a href="https://web.archive.org/web/20110519075011/http://nomikos.info/2009/08/18/realizar-una-actualizacion-automatica-de-wordpress-sin-dar-datos-de-ftp.html">Wayback Machine</a> (página archivada) · <a href="../../2009.html">más posts de 2009</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2009-08-18-el-desconocido-dakemberg-jean-mazarin/index.html">← EL DESCONOCIDO DAKEMBERG – Jean Mazarin.</a><a class="next" href="../2009-08-19-guake-un-terminal-para-linux-al-estilo-quake/index.html">Guake – Un terminal para linux al estilo Quake. →</a></nav>
</div>
