---
title: "Comando chmod -R (recursivo) en directorios y archivos por separado."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a class="on" href="../../2009.html">2009</a><a href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Ago</span><span class="d">18</span><span class="y">2009</span></div><h1 class="nk-title">Comando chmod -R (recursivo) en directorios y archivos por separado.<small>18 de agosto de 2009 · nomikos.info</small></h1></div>
<div class="nk-story">
<div class="photodropper"><a href="http://www.flickr.com/photos/83776439@N00/3654723680/" target="_blank" title="Unix Magazin Final"><img alt="Unix Magazin Final" border="0" loading="lazy" src="img/5498649fc4.jpg"/></a><br/><small><a href="http://creativecommons.org/licenses/by-nc-nd/2.0/" target="_blank" title="Attribution-NonCommercial-NoDerivs License"></a> <a href="http://www.photodropper.com/photos/" target="_blank">photo</a> credit: <a href="http://www.flickr.com/photos/83776439@N00/3654723680/" target="_blank" title=""></a></small></div>
<p>En un post anterior hablamos exhaustivamente del comando chmod, que sirve para cambiar los privilegios de acceso a tus archivos en linux.</p>
<p>Vimos que con la opción -R podemos aplicar este comando recursivamente a un directorio, y así operar sobre todos los archivos y subdirectorios que contenga. Bien, espero que no hayas metido la pata ya.</p>
<p><br style="clear:both"/></p>
<p>Porque si así lo hacemos damos el mismo tipo de privilegios a directorios y archivos normales por igual.</p>
<p>Hace tiempo que tenía este problema con chmod. Recién ayer encontré un post sobre el tema <a href="http://rainsoftletters.wordpress.com/2008/07/22/recursively-chmodi-only-directories-or-files/" target="_blank">Recursively chmod only directories or files</a>.</p>
<p>Los siguientes comandos usan find y chmod conjuntamente.</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/>12<br/>13<br/>14<br/>15<br/>16<br/></br></div></td><td><div class="bash codecolorer"><span class="co0"># Encontrar directorios (-type d) en el directorio actual (.) y darles</span><br/>
<span class="co0"># acceso 755</span><br/>
<span class="kw2">find</span> . <span class="re5">-type</span> d <span class="re5">-exec</span> <span class="kw2">chmod</span> <span class="nu0">755</span> <span class="br0">{</span><span class="br0">}</span> \;<br/>
<br/>
<span class="co0"># Encontrar archivos (-type f) en el directorio actual (.) y darles</span><br/>
<span class="co0"># acceso 644</span><br/>
<span class="kw2">find</span> . <span class="re5">-type</span> f <span class="re5">-exec</span> <span class="kw2">chmod</span> <span class="nu0">644</span> <span class="br0">{</span><span class="br0">}</span> \;<br/>
<br/>
<span class="co0"># Encontrar archivos (-type f) html (-name '*.htm*') en el subdirectorio</span><br/>
<span class="co0"># web (./web) y darles acceso 644</span><br/>
<span class="kw2">find</span> .<span class="sy0">/</span>web <span class="re5">-type</span> f <span class="re5">-name</span> <span class="st_h">'*.htm*'</span> <span class="re5">-exec</span> <span class="kw2">chmod</span> <span class="nu0">644</span> <span class="br0">{</span><span class="br0">}</span> \;<br/>
<br/>
<span class="co0"># Encontrar archivos/directorios con permiso 777 (-perm 777) en el</span><br/>
<span class="co0"># directorio actual (.) y darles acceso 755. La opción -print entrega</span><br/>
<span class="co0"># más información sobre el resultado</span><br/>
<span class="kw2">find</span> . <span class="re5">-perm</span> <span class="nu0">777</span> <span class="re5">-exec</span> <span class="kw2">chmod</span> <span class="nu0">755</span> <span class="br0">{</span><span class="br0">}</span> \; <span class="re5">-print</span></div></td></tr></tbody></table></div>


<hr/><p><h2>Posts relacionados:</h2><ol><li><a href="../2011-07-12-bash-encontrar-y-copiar-ultimos-archivos-modificados/index.html" rel="bookmark" title="Permanent Link: Bash: Encontrar y copiar últimos archivos modificados.">Bash: Encontrar y copiar últimos archivos modificados.</a></li>
<li><a href="../2009-08-01-chmod-modificacion-de-accesos-a-un-archivo/index.html" rel="bookmark" title="Permanent Link: Comando chmod – Modificación de accesos a un archivo.">Comando chmod – Modificación de accesos a un archivo.</a></li>
<li><a href="../2010-06-08-wordpress-plugin-calculadora-chmod/index.html" rel="bookmark" title="Permanent Link: WordPress plugin – calculadora chmod.">WordPress plugin – calculadora chmod.</a></li>
<li><a href="../2010-05-25-listando-directorios-con-tree-sin-olvidar-a-midnight-commander-en-la-linea-de-comandos/index.html" rel="bookmark" title="Permanent Link: Listando directorios con tree (sin olvidar a midnight-commander) en la línea de comandos.">Listando directorios con tree (sin olvidar a midnight-commander) en la línea de comandos.</a></li>
<li><a href="../2010-05-23-script-para-borrar-una-linea-o-sustituir-texto-en-varios-archivos-usando-sed/index.html" rel="bookmark" title="Permanent Link: Script para borrar una línea o sustituir texto en varios archivos usando sed.">Script para borrar una línea o sustituir texto en varios archivos usando sed.</a></li>
</ol></p>
<p class="nk-meta">Publicado en nomikos.info · recuperado de <a href="https://web.archive.org/web/20111027190541/http://nomikos.info/2009/08/18/chmod-avanzado.html">Wayback Machine</a> (página archivada) · <a href="../../2009.html">más posts de 2009</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2009-08-18-algunas-verdades/index.html">← &quot;Algunas verdades&quot;.</a><a class="next" href="../2009-08-18-el-desconocido-dakemberg-jean-mazarin/index.html">EL DESCONOCIDO DAKEMBERG – Jean Mazarin. →</a></nav>
</div>
