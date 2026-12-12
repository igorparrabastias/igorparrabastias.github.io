---
title: "midnight-commander - Abrir archivos con tus programas favoritos. Caso de estudio: geany para archivos PHP."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a class="on" href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Jun</span><span class="d">8</span><span class="y">2010</span></div><h1 class="nk-title">midnight-commander - Abrir archivos con tus programas favoritos. Caso de estudio: geany para archivos PHP.<small>8 de junio de 2010 · nomikos.org</small></h1></div>
<div class="nk-story">
<p>Gnome-commander es excelente pero en la transferencia de archivos via FTP es super lento y también en el borrado de muchos archivos –este no tiene por que ser tu caso. Así que uso midnight -commander para FTP o Secure FTP y gnome-commander para navegar por mis archivos y abrirlos con [F4] o [ENTER]. Usar dos administradores de archivos a la vez puede ser un poco molesto y a veces puedes quedarte con la mente en blanco y la mirada clavada en el infinito por tardes enteras. </p>
<p>Finalmente me dí tiempo para leer detenidamente el archivo ~/.mc/bindings y sorprendentemente la solución resultó muy sencilla. Por lo menos para el editor <a href="http://www.geany.org/" target="_blank">geany</a> que es el que más uso.</p>
<h2>Editar archivo de extensiones</h2>
<blockquote><p>[F9] -&gt; Command -&gt; Edit extension file</p></blockquote>
<p>Esto abrirá ~/.mc/bindings dentro de <em>mc</em> usando <em>vi</em> o <em>mcedit</em>. Si quieres usar otro editor abre ~/.mc/bindings directamente. </p>
<p><a href="img/2029ee4603.jpg"><img alt="" class="aligncenter size-full wp-image-1427" height="390" loading="lazy" src="img/2029ee4603.jpg" title="midnight-commander-edit-extension-file" width="577"/></a></p>
<h2>Agregar la extensión PHP</h2>
<p>Yo uso php, tpl e inc para archivos PHP:</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/></div></td><td><div class="bash codecolorer"><span class="co0"># PHP</span><br/>
regex<span class="sy0">/</span>.<span class="br0">(</span>php<span class="sy0">|</span>tpl<span class="sy0">|</span>inc<span class="br0">)</span>$<br/>
<span class="re2">Open</span>=<span class="sy0">/</span>usr<span class="sy0">/</span>bin<span class="sy0">/</span>geany <span class="sy0">%</span>f <span class="sy0">&amp;</span></div></td></tr></tbody></table></div>
<p><a href="img/c7eece2895.jpg"><img alt="" class="aligncenter size-full wp-image-1424" height="390" loading="lazy" src="img/c7eece2895.jpg" title="midnight-commander-edit-extension-file2" width="577"/></a></p>
<p><strong>Nota:</strong> “&amp;” es muy importante para correr el programa en segundo plano. No lo olvides si quieres seguir usando <em>mc</em> después de abrir el programa especificado.</p>
<p>Claro, <em>mc</em> usa por defecto <em>mcedit</em> como editor y es parte integral de éste. <em>mcedit</em> siempre me confundió por estar acostumbrado a usar <em>vi</em> en el terminal y lo cambié por éste en este mismo archivo hace mucho tiempo. Eso fue fácil. Para usar <em>most</em> y <em>vi</em> por defecto al presionar [F3] (visor) y [F4] (editor) sólo tienes que dejar vacíos <em>Open</em> y <em>View</em> en la sección <em>default</em> al final del archivo:</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/></div></td><td><div class="bash codecolorer"><span class="co0"># Default target for anything not described above</span><br/>
default<span class="sy0">/*</span><br/>
<span class="re2">Open</span>=<br/>
<span class="re2">View</span>=</div></td></tr></tbody></table></div>
<h2>Otros programas</h2>
<p>Estos pasos son genéricos y tu puedes hacerlos para cualquier otro tipo de archivo. Primero busca si ya está, por ejemplo para C hay esta definición:</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/></div></td><td><div class="bash codecolorer"><span class="co0"># C++</span><br/>
regex<span class="sy0">/</span>.<span class="br0">(</span>C<span class="sy0">|</span><span class="kw2">cc</span><span class="sy0">|</span><span class="kw2">cpp</span><span class="br0">)</span>$<br/>
<span class="re2">Open</span>=sensible-editor <span class="sy0">%</span>f</div></td></tr></tbody></table></div>
<p>En este caso puedes cambiar sensible-editor (generalmente apunta a <em>vi</em>) por el programa que quieras. %f es el nombre de archivo que será pasado al programa y es el que tienes seleccionado bajo el cursor, es decir deja %f como está. %f también hace que si estás sobre un archivo remoto (mediante FTP por ejemplo) lo baja, lo almacena temporalmente y lo abre con el programa especificado. No olvides “&amp;” al final.</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/></div></td><td><div class="bash codecolorer"><span class="co0"># Identificador</span><br/>
regex<span class="sy0">/</span>.<span class="br0">(</span>extensiones<span class="br0">)</span>$<br/>
<span class="re2">Open</span>=<span class="sy0">/</span>ruta<span class="sy0">/</span>programa <span class="sy0">%</span>f <span class="sy0">&amp;</span></div></td></tr></tbody></table></div>
<h2>Cha chaaan!!!</h2>
<p>Ahora [ENTER] y voilâ:</p>
<p><a href="img/a5410888ca.jpg"><img alt="" class="aligncenter size-full wp-image-1429" height="540" loading="lazy" src="img/a5410888ca.jpg" title="midnight-commander-edit-extension-file3" width="607"/></a></p>
<hr/>
<p>Quizá no todo resulte tan fácil. Netbeans aún se resiste a este tratamiento. Paciencia Juana…</p>
<p>No related posts.</p>
<p class="nk-meta">Publicado en nomikos.org · recuperado de <a href="https://web.archive.org/web/20140701073802/http://nomikos.org/2010/06/midnight-commander-abrir-archivos-con-tus-programas-favoritos-caso-de-estudio-geany-para-archivos-php/">Wayback Machine</a> (página archivada) · <a href="../../2010.html">más posts de 2010</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2010-06-08-wordpress-plugin-calculadora-chmod/index.html">← Wordpress plugin - calculadora chmod.</a><a class="next" href="../2010-06-09-uso-de-urls-personalizados-para-plugins-de-wordpress/index.html">Uso de URLs personalizados para plugins de wordpress. →</a></nav>
</div>
