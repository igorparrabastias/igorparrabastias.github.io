---
title: "Algunas ideas para acceder a wp-admin cuando tienes acceso ftp al directorio de plugins"
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a class="on" href="../../2009.html">2009</a><a href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Jul</span><span class="d">24</span><span class="y">2009</span></div><h1 class="nk-title">Algunas ideas para acceder a wp-admin cuando tienes acceso ftp al directorio de plugins<small>24 de julio de 2009 · nomikos.info</small></h1></div>
<div class="nk-story">
<p>Me encontraba ayer haciendo unos pequeños ajustes a un plugin de wordpress que desarrollé para un cliente. Lo hacia en forma remota mediante ftp.<br/>
En algún momento era necesario testear en el panel de control de WP pero no contaba con los datos de acceso.<br/>
Siempre es una molestia dar a terceros muchos datos, especialmente, de autentificación.</p>
<p>Así que pensé en un par de buenas ideas para poder seguir adelante y las comento aquí para no olvidarlas.</p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/></div></td><td><div class="php codecolorer" style="white-space:nowrap"><span class="co2"># inicializar una nueva opción en la base de datos de WP<br/>
</span>update_option<span class="br0">(</span><span class="st_h">'pageid'</span><span class="sy0">,</span> <span class="st_h">'valor de inicio'</span><span class="br0">)</span><span class="sy0">;</span><br/>
<a href="http://www.php.net/die"><span class="kw3">die</span></a><span class="br0">(</span><span class="st_h">'OK'</span><span class="br0">)</span><span class="sy0">;</span><br/>
<span class="co2"># correr el script en forma remota y luego borrar estas lineas</span></div></td></tr></tbody></table></div>
<p>Seguramente para un desarrollador veterano de WP le parecerá de lo más obvio y será una práctica habitual, pero para mí fué bastante excitante descubrirlo.</p>
<h2>Obtener datos de acceso a wp-admin</h2>
<p>Esto es más complicado y sólo deberías hacerlo con la autorización de tu cliente.</p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/></div></td><td><div class="php codecolorer" style="white-space:nowrap"><span class="co2"># crear una nueva cuenta de usuario para tí<br/>
</span><span class="co2"># darte acceso de admin<br/>
</span><span class="co2"># borrar la cuenta</span></div></td></tr></tbody></table></div>
<p>luego continuamos…</p>
<p><h2>Posts relacionados:</h2><ol><li><a href="../2009-07-14-creacion-de-urls-personalizados-para-plugins-de-wordpress-wp-rewrite/index.html" rel="bookmark" title="Permanent Link: Creación de URLs personalizados para plugins de wordpress">Creación de URLs personalizados para plugins de wordpress</a></li></ol></p>
<p class="nk-meta">Publicado en nomikos.info · recuperado de <a href="https://web.archive.org/web/20091231042822/http://nomikos.info/2009/07/24/algunas-ideas-para-acceder-a-wp-admin-cuando-tienes-acceso-ftp-al-directorio-de-plugins.html">Wayback Machine</a> (página archivada) · <a href="../../2009.html">más posts de 2009</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2009-07-15-premios-20blogs-2009/index.html">← Premios 20Blogs 2009</a><a class="next" href="../2009-07-25-celebracion-en-nomikos-blog/index.html">Celebración en NomikOS – Blog →</a></nav>
</div>
