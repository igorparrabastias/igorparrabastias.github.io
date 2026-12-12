---
title: "Cambiar mime-type de un archivo o su tipo – Solución."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a class="on" href="../../2009.html">2009</a><a href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Jul</span><span class="d">31</span><span class="y">2009</span></div><h1 class="nk-title">Cambiar mime-type de un archivo o su tipo – Solución.<small>31 de julio de 2009 · nomikos.info</small></h1></div>
<div class="nk-story">
<div class="photodropper"><a href="http://www.flickr.com/photos/42619175@N00/3488732836/" target="_blank" title="Of filing how i love thee"><img alt="Of filing how i love thee" border="0" loading="lazy" src="img/adee8d3ae0.jpg"/></a><br/><small><a href="http://creativecommons.org/licenses/by-nc-nd/2.0/" target="_blank" title="Attribution-NonCommercial-NoDerivs License"></a> <a href="http://www.photodropper.com/photos/" target="_blank">photo</a> credit: <a href="http://www.flickr.com/photos/42619175@N00/3488732836/" target="_blank" title="Scott MacLeod Liddle">Scott MacLeod Liddle</a></small></div>
<p><br style="clear:both"/></p>
<p>Hemos visto que en linux un archivo es reconocido por su contendo más que por su extensión. De eso dependerá el mime-type que automáticamente se le asigne. No podemos variarlo.</p>
<p>Si es así, mejor. El tipo recocido es más fidedigno que el que arbitrariamente le pudiésemos asignar mediante una extensión. Una antigua forma de hacer que el usuario disparára un virus era engañándolo con una extensión falsa. Por ejemplo: quiero_galleta.txt en vez de quiero_galleta.exe. Por si no lo sabías este virus te gueveaba pesado hasta que le dabas una galleta: galleta [ENTER].</p>
<blockquote><p>
Archivos involucrados:</p>
<p>/usr/share/applications/mimeinfo.cache<br/>
/usr/share/applications/geany.desktop</p>
<p>Yo uso geany como editor en zenwalk. Determina este último archivo según corresponda y edítalos como superusuario (su o sudo)
</p></blockquote>
<p><span id="more-677"></span></p>
<p>Primero asociemos el programa deseado al mime-type deseado. En este caso quiero abrir con geany archivos de tipo php pero también texto y html.</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/>12<br/>13<br/>14<br/></div></td><td><div class="bash codecolorer"><span class="kw2">sudo</span> <span class="kw2">vi</span> <span class="sy0">/</span>usr<span class="sy0">/</span>share<span class="sy0">/</span>applications<span class="sy0">/</span>mimeinfo.cache<br/>
<br/>
<span class="co0"># agrega</span><br/>
application<span class="sy0">/</span>x-php=geany.desktop<br/>
text<span class="sy0">/</span><span class="re2">plain</span>=geany.desktop<br/>
text<span class="sy0">/</span><span class="re2">html</span>=geany.desktop<br/>
<br/>
<span class="co0"># busca y si la hay borra cualquier anterior asociación</span><br/>
<span class="co0"># por ejemplo esta que asociaba texto al editor mousepad</span><br/>
text<span class="sy0">/</span><span class="re2">plain</span>=mousepad.desktop<br/>
<br/>
<span class="co0"># tip! lo siguiente hace a geany el editor por defecto</span><br/>
<span class="co0"># y mousepad lo anexará como segunda opción (botón segundario del mouse)</span><br/>
text<span class="sy0">/</span><span class="re2">plain</span>=geany.desktop;mousepad.desktop</div></td></tr></tbody></table></div>
<p>Segundo, digámosle a geany que puede manejar estos tipos de archivo</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/>12<br/>13<br/>14<br/>15<br/>16<br/>17<br/>18<br/></div></td><td><div class="bash codecolorer"><span class="kw2">sudo</span> <span class="kw2">vi</span> <span class="sy0">/</span>usr<span class="sy0">/</span>share<span class="sy0">/</span>applications<span class="sy0">/</span>geany.desktop<br/>
<br/>
<span class="br0">[</span>Desktop Entry<span class="br0">]</span><br/>
<span class="re2">Encoding</span>=UTF-<span class="nu0">8</span><br/>
<span class="re2">Name</span>=Geany<br/>
<span class="re2">GenericName</span>=Integrated Development Environment<br/>
GenericName<span class="br0">[</span>de<span class="br0">]</span>=Integrierte Entwicklungsumgebung<br/>
<span class="re2">Comment</span>=A fast and lightweight IDE using GTK2<br/>
Comment<span class="br0">[</span>de<span class="br0">]</span>=Eine kleine und schnelle integrierte Entwicklungsumgebung<br/>
Comment<span class="br0">[</span>pl<span class="br0">]</span>=Szybkie i lekkie IDE korzystajÄ~Ece z GTK+<span class="nu0">2</span><br/>
<span class="re2">Exec</span>=geany <span class="sy0">%</span>F<br/>
<span class="re2">Icon</span>=<span class="sy0">/</span>usr<span class="sy0">/</span>share<span class="sy0">/</span>pixmaps<span class="sy0">/</span>geany.png<br/>
<span class="re2">Terminal</span>=<span class="kw2">false</span><br/>
<span class="re2">Type</span>=Application<br/>
<span class="re2">Categories</span>=Application;GTK;Development;IDE;<br/>
<br/>
<span class="co0"># aqui agregamos application/x-php;text/plain;text/html al final</span><br/>
<span class="re2">MimeType</span>=text<span class="sy0">/</span>x-python;text<span class="sy0">/</span>x-perl;text<span class="sy0">/</span>x-pascal;text<span class="sy0">/</span>x-java;text<span class="sy0">/</span>x-tcl;text<span class="sy0">/</span>x-csrc;text<span class="sy0">/</span>x-chdr;text<span class="sy0">/</span>x-c++hdr;text<span class="sy0">/</span>x-c++src;application<span class="sy0">/</span>x-perl;application<span class="sy0">/</span>x-python;application<span class="sy0">/</span>x-shellscript;text<span class="sy0">/</span>x-sql;text<span class="sy0">/</span>x-latex;text<span class="sy0">/</span>x-makefile;application<span class="sy0">/</span>x-desktop;text<span class="sy0">/</span>x-asm;application<span class="sy0">/</span>x-php;text<span class="sy0">/</span>plain;text<span class="sy0">/</span>html</div></td></tr></tbody></table></div>
<p>Eso debiera ser suficiente. Pero también hay otro archivo que configura la aplicación por defecto para cada mime-type.</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/>12<br/>13<br/>14<br/>15<br/>16<br/>17<br/></div></td><td><div class="bash codecolorer"><span class="co0"># encuentra defaults.list</span><br/>
<span class="kw2">locate</span> defaults.list<br/>
<br/>
<span class="kw2">vi</span> <span class="sy0">/</span>home<span class="sy0">/</span>nomikos<span class="sy0">/</span>.local<span class="sy0">/</span>share<span class="sy0">/</span>applications<span class="sy0">/</span>defaults.list<br/>
<span class="br0">[</span>Default Applications<span class="br0">]</span><br/>
image<span class="sy0">/</span><span class="re2">jpeg</span>=gthumb.desktop<br/>
image<span class="sy0">/</span><span class="re2">gif</span>=gthumb.desktop<br/>
image<span class="sy0">/</span><span class="re2">png</span>=gthumb.desktop<br/>
<br/>
<span class="co0"># geany ya abre tipo php</span><br/>
application<span class="sy0">/</span>x-php=geany.desktop<br/>
application<span class="sy0">/</span><span class="re2">zip</span>=xarchiver.desktop<br/>
application<span class="sy0">/</span>x-rar=xarchiver.desktop<br/>
<br/>
<span class="co0"># agregemos tipos texto y html</span><br/>
text<span class="sy0">/</span><span class="re2">plain</span>=geany.desktop<br/>
text<span class="sy0">/</span><span class="re2">html</span>=geany.desktop</div></td></tr></tbody></table></div>
<p>ref: <a href="http://www.nongnu.org/gcmd/doc.html#mime" target="_blank">http://www.nongnu.org/gcmd/doc.html#mime</a></p>
<hr/><p><h2>Posts relacionados:</h2><ol><li><a href="../2009-07-31-cambiar-mime-type-de-un-archivo-o-su-tipo/index.html" rel="bookmark" title="Permanent Link: Cambiar mime-type de un archivo o su tipo.">Cambiar mime-type de un archivo o su tipo.</a></li>
<li><a href="../2010-07-12-codeigniter-como-acceder-a-valores-en-el-archivo-de-configuracion/index.html" rel="bookmark" title="Permanent Link: Codeigniter – Cómo acceder a valores en el archivo de configuración.">Codeigniter – Cómo acceder a valores en el archivo de configuración.</a></li>
<li><a href="../2009-08-01-chmod-modificacion-de-accesos-a-un-archivo/index.html" rel="bookmark" title="Permanent Link: Comando chmod – Modificación de accesos a un archivo.">Comando chmod – Modificación de accesos a un archivo.</a></li>
<li><a href="../2010-07-29-serverhttp-referer-null-solucion/index.html" http_referer']="" null.="" rel="bookmark" solución.'="" title="Permanent Link: $_SERVER[">$_SERVER['HTTP_REFERER'] null. Solución.</a></li>
</ol></p>
<p class="nk-meta">Publicado en nomikos.info · recuperado de <a href="https://web.archive.org/web/20101017160754/http://nomikos.info/2009/07/31/cambiar-mime-type-de-un-archivo-o-su-tipo-solucion.html">Wayback Machine</a> (página archivada) · <a href="../../2009.html">más posts de 2009</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2009-07-25-celebracion-en-nomikos-blog/index.html">← Celebración en NomikOS – Blog</a><a class="next" href="../2009-07-31-cambiar-mime-type-de-un-archivo-o-su-tipo/index.html">Cambiar mime-type de un archivo o su tipo. →</a></nav>
</div>
