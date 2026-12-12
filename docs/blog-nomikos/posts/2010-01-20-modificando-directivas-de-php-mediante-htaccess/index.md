---
title: "Modificando directivas de PHP mediante .htaccess"
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a class="on" href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Ene</span><span class="d">20</span><span class="y">2010</span></div><h1 class="nk-title">Modificando directivas de PHP mediante .htaccess<small>20 de enero de 2010 · nomikos.info</small></h1></div>
<div class="nk-story">
<p>Hoy he debido instalar buddypress sobre PHP5, y me he encontrado con este error:</p>
<blockquote><p>Warning: Call-time pass-by-reference has been deprecated; If you would like to pass it by reference, modify the declaration of apply_filters(). If you would like to enable call-time pass-by-reference, you can set allow_call_time_pass_reference to true in your INI file in /var/www/html/wpmu/wp-content/plugins/buddypress/bp-core/bp-core-templatetags.php on line xxx</p></blockquote>
<p>La solución es tan sencilla y el problema puede ser tan común mientras buddypress no actualice su core que la señalo aquí de una patada:</p>
<p>Agrega en el archivo (oculto) .htaccess que se encuentra en la base de tu instalación de WordPress esta declaración:</p>
<div class="codecolorer-container text blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="text codecolorer" style="white-space:nowrap">php_value allow_call_time_pass_reference on</div></td></tr></tbody></table></div>
<p>Eso es todo, lo que sigue sólo es para perder un poco más de tiempo sacando la vuelta.</p>
<h2>php.ini y .htaccess<br/>
<h2>
<p>Generalmente este archivo ya existe porque contiene las declaraciones necesarias para hacer que WP entienda <em>pretty urls</em>.</p>
<p>Puedes ver una lista de las directivas de PHP en <a href="http://php.net/manual/en/ini.core.php">http://php.net/manual/en/ini.core.php</a>. Estas directivas se configuran generalmente en php.ini, pero cuando no tienes acceso a este archivo o sólo quieres variar el comportamiento de PHP en algún directorio en particular, como en este caso que lo hacemos sólo para WP/BP, puedes usar php_value en .htaccess. </p>
<p>En todo caso, no todas las directivas pueden ser cambiadas de esta forma. Revisa el link anterior para verificar esto (columna Changeable).</p>
</h2></h2>
<p class="nk-meta">Publicado en nomikos.info · recuperado de <a href="https://web.archive.org/web/20100310195828/http://nomikos.info/2010/01/20/modificando-directivas-de-php-mediante-htaccess.html">Wayback Machine</a> (página archivada) · <a href="../../2010.html">más posts de 2010</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2009-12-13-un-honor-para-chile-richard-stallman-en-la-universidad-de-temuco/index.html">← Un honor para Chile, Richard Stallman en la universidad de Temuco.</a><a class="next" href="../2010-02-19-no-package-gnome-doc-utils-found/index.html">No package ‘gnome-doc-utils’ found →</a></nav>
</div>
