---
title: "vim: realizar búsquedas simples y con comodines."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a class="on" href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Nov</span><span class="d">5</span><span class="y">2010</span></div><h1 class="nk-title">vim: realizar búsquedas simples y con comodines.<small>5 de noviembre de 2010 · nomikos.org</small></h1></div>
<div class="nk-story">
<p>En <em>vim</em> (vi mejorado) buscas palabras apretando la barra inclinada “/” (aparecerá en la última línea del editor) y a continuación tipeando la palabra a buscar y luego [ENTER].</p>
<p>Avanzas y retrocedes entre las concordancias encontradas con n y N ([SHIFT-n]). Pero primero apreta [ESC] para asegurarte de no seguir escribiendo el término a buscar.</p>
<p>Por ejemplo busquemos las palabras <em>post_max_size y upload_max_filesize</em> útiles para editar el archivo php.ini.<span id="more-2028"></span></p>
<p>Nos servirá usar algunos comodines de esta manera: <em>max.*size$</em> con lo cual encontramos todas las palabras que contengan <em>max</em> y terminen con <em>size</em>. Luquea:</p>
<p><a href="img/d99c7875b3.png"><img alt="" class="aligncenter size-full wp-image-2035" height="445" loading="lazy" src="img/d99c7875b3.png" title="searching-in-vim" width="630"/></a></p>
<p>En general siempre puedes usar expresiones regulares para realizar búsquedas en vim. </p>
<hr/>
<p>Supongo que sabrás como editar en vim. Si no busca un tutorial de vim. Para salir del paso te digo que debes apretar <strong>i</strong> (i minúscula) para <em>i</em>nsertar texto donde está el cursor. Para guardar y salir apretas [ESC] :wq [ENTER].</p>
<p>No related posts.</p>
<p class="nk-meta">Publicado en nomikos.org · recuperado de <a href="https://web.archive.org/web/20140626122135/http://nomikos.org/2010/11/vim-realizar-busquedas-simples-y-con-comodines/">Wayback Machine</a> (página archivada) · <a href="../../2010.html">más posts de 2010</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2010-11-05-phpmyadmin-como-incrementar-el-tamano-de-archivos-para-importar/index.html">← phpMyAdmin: como incrementar el tamaño de archivos para importar.</a><a class="next" href="../2010-11-06-cambiar-puntos-de-montaje-para-pendrives-y-otros-dispositivos-removibles-en-linux/index.html">Cambiar puntos de montaje para pendrives y otros dispositivos removibles en linux. →</a></nav>
</div>
