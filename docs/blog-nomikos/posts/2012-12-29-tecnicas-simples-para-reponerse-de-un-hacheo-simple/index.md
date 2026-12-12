---
title: "Técnicas simples para reponerse de un hackeo simple."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a class="on" href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Dic</span><span class="d">29</span><span class="y">2012</span></div><h1 class="nk-title">Técnicas simples para reponerse de un hackeo simple.<small>29 de diciembre de 2012 · nomikos.org</small></h1></div>
<div class="nk-story">
<p>Es segunda que vez que me pasa esto.<br/>
Me acuerdo que tengo un blog, lo visito y me aparece un monicaco yanqui o árabe dándoselas de hacker. Gente de mierda que no tiene nada mejor que hacer.<br/>
Las razones del hackeo no vienen al caso tratarlas ahora. Soluciones para salir del paso.</p>
<p><a href="img/68c6bac058.jpg"><img alt="" class="aligncenter size-medium wp-image-2368" height="205" loading="lazy" src="img/68c6bac058.jpg" title="fuck-hackers" width="300"/></a></p>
<p>Intenta lo siguiente, ojalá te sirva.</p>
<p>NOTA: Debes tener acceso SSH por terminal o por cpanel, FTP tambien sirve:</p>
<h2>1.- Busca archivos modificados últimamente y rectifícalos</h2>
<p>Entra al directorio raiz de tu sitio y busca. En linux puedes hacerlo así:</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/></div></td><td><div class="bash codecolorer"> <span class="kw2">find</span> . <span class="re5">-type</span> f <span class="re5">-mtime</span> <span class="re5">-7</span> <span class="re5">-print</span><br/>
.<span class="sy0">/</span>wp-content<span class="sy0">/</span>themes<span class="sy0">/</span>aeros<span class="sy0">/</span>index.php <span class="sy0">//</span> .<span class="sy0">/</span>wp-admin<span class="sy0">/</span>error_log</div></td></tr></tbody></table></div>
<p>OBS: -7 son  días, pon el número que te sirva.</p>
<p>Ve a ver el contenido del o los archivos sospechosos o simplemente reemplázalos por el respaldo que tengas. El caso mostrado es muy común.</p>
<p>Si no puedes realizar una búsqueda en el mismo sitio, baja todo el directorio raíz (puedes hacerse con una backup usando cpanel) y usa algún programa para buscar archivos modificados los últimos x días. Cualquier administrador de archivos debiera servir.</p>
<h2>2.- Recuperar acceso al panel de control de WordPress</h2>
<p>Si te encuentras que tu password ya no sirve no intentes usar “Recuperar password” usando tu nombre de usuario porque seguramente enviará un aviso al ConchadeSuMadre. Abre phpmyamdin y revisa la tabla de usuarios wp_users. Asegúrate de que el email de administrador es el tuyo. Sólo ahora puedes “Recuperar tu password” desde el panel de wordpress.</p>
<hr/>
<p>TIP: Fíjate en los recuadros de la siguiente imagen. ID=1 y user_login=admin son los principales puntos débiles para ser hackeado a este nivel.<br/>
Siempre crea un nuevo usuario administrador con un nombre de usuario distinto a “admin” y luego borra el usuario por defecto “admin”. Sólo con esto te ahorraras la mayor parte de estos malos ratos.</p>
<p><a href="img/c54b37a6c0.png"><img alt="" class="aligncenter size-full wp-image-2369" height="311" loading="lazy" src="img/c54b37a6c0.png" title="wp_user" width="608"/></a></p>
<p>No related posts.</p>
<p class="nk-meta">Publicado en nomikos.org · recuperado de <a href="https://web.archive.org/web/20140702054817/http://nomikos.org/2012/12/tecnicas-simples-para-reponerse-de-un-hacheo-simple/">Wayback Machine</a> (página archivada) · <a href="../../2012.html">más posts de 2012</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2012-12-06-xfce-a-barra-de-titulos-desaparecida-title-bar-mising/index.html">← Xfce: Solución a &quot;Barra de títulos desaparecida (title bar mising)&quot;.</a><a class="next" href="../2013-01-02-php-5-3-trae-de-vuelta-la-instruccion-goto/index.html">php 5.3 trae de vuelta la instrucción &quot;goto&quot;. →</a></nav>
</div>
