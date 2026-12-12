---
title: "phpMyAdmin: como incrementar el tamaño de archivos para importar."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a class="on" href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Nov</span><span class="d">5</span><span class="y">2010</span></div><h1 class="nk-title">phpMyAdmin: como incrementar el tamaño de archivos para importar.<small>5 de noviembre de 2010 · nomikos.org</small></h1></div>
<div class="nk-story">
<p>Lo siguiente es para dar solución al error de phpmyadmin:</p>
<blockquote><p>No se recibieron datos para importar. O no se envió el nombre del archivo, o el tamaño del archivo excedió el máximo permitido por su configuración PHP. Por favor, lea el FAQ 1.16. </p>
<p>o</p>
<p>No data was received to import. Either no file name was submitted, or the file size exceeded the maximum size permitted by your PHP configuration. See FAQ 1.16.</p></blockquote>
<p>Este error se origina por la configuración por defecto que trae PHP que sólo permite subir archivos al servidor con un máximo de 2Mb. Esta configuración y otras se encuentran ubicadas en el archivo php.ini.<span id="more-2029"></span></p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/></div></td><td><div class="bash codecolorer"><span class="co0"># buscar php.ini en el directorio /etc</span><br/>
$ <span class="kw2">sudo</span> <span class="kw2">find</span> <span class="sy0">/</span>etc <span class="re5">-type</span> f <span class="re5">-name</span> <span class="st_h">'php.ini'</span><br/>
<span class="sy0">/</span>etc<span class="sy0">/</span>php5<span class="sy0">/</span>apache2<span class="sy0">/</span>php.ini<br/>
<span class="sy0">/</span>etc<span class="sy0">/</span>php5<span class="sy0">/</span>cli<span class="sy0">/</span>php.ini</div></td></tr></tbody></table></div>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/></div></td><td><div class="bash codecolorer"><span class="co0"># editar php.ini</span><br/>
$ <span class="kw2">sudo</span> <span class="kw2">vi</span> <span class="sy0">/</span>etc<span class="sy0">/</span>php5<span class="sy0">/</span>apache2<span class="sy0">/</span>php.ini</div></td></tr></tbody></table></div>
<p>Debemos ubicar las palabras <em>post_max_size y upload_max_filesize</em>. Si usas vim (vi) como editor puedes aprender a realizar búsquedas en otro de mis <a href="../2010-11-05-vim-realizar-busquedas-simples-y-con-comodines/index.html">posts</a>. </p>
<p>Seremos generosos y le daremos permiso para que maneje archivos de hasta 200Mb. Esto, por supuesto,  depende de tí.</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/></div></td><td><div class="bash codecolorer">; Maximum <span class="kw2">size</span> of POST data that PHP will accept.<br/>
; http:<span class="sy0">//</span>php.net<span class="sy0">/</span>post-max-size<br/>
post_max_size = 200M</div></td></tr></tbody></table></div>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/></div></td><td><div class="bash codecolorer">; Maximum allowed <span class="kw2">size</span> <span class="kw1">for</span> uploaded files.<br/>
; http:<span class="sy0">//</span>php.net<span class="sy0">/</span>upload-max-filesize<br/>
upload_max_filesize = 200M</div></td></tr></tbody></table></div>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/></div></td><td><div class="bash codecolorer"><span class="co0"># reiniciar apache o apache2 en ubuntu</span><br/>
$ <span class="kw2">sudo</span> <span class="sy0">/</span>etc<span class="sy0">/</span>init.d<span class="sy0">/</span>apache2 restart</div></td></tr></tbody></table></div>
<p>No related posts.</p>
<p class="nk-meta">Publicado en nomikos.org · recuperado de <a href="https://web.archive.org/web/20140625050056/http://nomikos.org/2010/11/phpmyadmin-como-incrementar-el-tamano-de-archivos-para-importar/">Wayback Machine</a> (página archivada) · <a href="../../2010.html">más posts de 2010</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2010-11-05-jquery-test-de-captcha-super-simple-para-formularios-web/index.html">← jQuery: test de captcha super simple para formularios web.</a><a class="next" href="../2010-11-05-vim-realizar-busquedas-simples-y-con-comodines/index.html">vim: realizar búsquedas simples y con comodines. →</a></nav>
</div>
