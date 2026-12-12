---
title: "Netbeans te ayuda a hacer mejores scripts con javascript y jQuery."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a class="on" href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Oct</span><span class="d">25</span><span class="y">2010</span></div><h1 class="nk-title">Netbeans te ayuda a hacer mejores scripts con javascript y jQuery.<small>25 de octubre de 2010 · nomikos.org</small></h1></div>
<div class="nk-story">
<p>La mayoría de los buenos editores e IDEs (incluido vim) te ofrece autocompletación. Y netbeans lo hace magníficamente. Aquí vemos como activar la autocompletación para jQuery para obtener este tipo de ayuda:</p>
<p><a href="img/62f02ca069.png"><img alt="" class="alignright size-630 wp-image-1903" height="378" loading="lazy" src="img/f621b7ba74.png" title="netbeans-completion-jquery" width="630"/></a><br/>
<span id="more-1900"></span><br/>
Para forzar la ayuda puedes colocas el cursor sobre la palabra de interés y apretar [CTRL+º]</p>
<p>En el caso de javascript sólo basta editar archivos con extensión js para obtener autocompletación automáticamente. Como ves aquí netbeans te informa si alguna función no es soportada por algún navegador.</p>
<p><a href="img/2c829619f2.png"><img alt="" class="alignright size-630 wp-image-1902" height="378" loading="lazy" src="img/8a6ffd778f.png" title="netbeans-completion-javascript" width="630"/></a></p>
<p>Para indicar los navegadores que te interesa soportar lo configuras en tools &gt; options &gt; miscellaneous &gt; targeted browsers.</p>
<p><a href="img/31dca0b325.png"><img alt="" class="alignright size-630 wp-image-1901" height="368" loading="lazy" src="img/045fa49bd2.png" title="netbeans-completion-options" width="630"/></a></p>
<p><br style="clear:both"/></p>
<hr/>
<h2>Para tener autocompletación de jQuery:</h2>
<p></p>
<li> Baja la última versión minimizada de <a href="http://docs.jquery.com/Downloading_jQuery">jQuery</a>. Actualmente <a href="http://code.jquery.com/jquery-1.4.3.min.js">http://code.jquery.com/jquery-1.4.3.min.js</a>.</li>
<li> Agrega el archivo a algún proyecto. Sólo basta ponerlo en algún directorio que este incluido en el proyecto como se puede ver en la ventana izquierda.</li>
<li> Borra el cache de netbeans y reinicia el programa.</li>
<p></p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/></div></td><td><div class="bash codecolorer"><span class="co0"># buscar cache de netbeans en tu directorio personal</span><br/>
$ <span class="kw2">find</span> ~<span class="sy0">/</span>.netbeans <span class="re5">-type</span> d <span class="re5">-name</span> cache<br/>
<span class="sy0">/</span>home<span class="sy0">/</span>nomikos<span class="sy0">/</span>.netbeans<span class="sy0">/</span><span class="nu0">6.9</span><span class="sy0">/</span>var<span class="sy0">/</span>cache<br/>
<span class="sy0">/</span>home<span class="sy0">/</span>nomikos<span class="sy0">/</span>.netbeans<span class="sy0">/</span><span class="nu0">6.8</span><span class="sy0">/</span>var<span class="sy0">/</span>cache<br/>
<br/>
<span class="co0"># borrarlo</span><br/>
$ <span class="kw2">rm</span> <span class="re5">-rf</span> <span class="sy0">/</span>home<span class="sy0">/</span>nomikos<span class="sy0">/</span>.netbeans<span class="sy0">/</span><span class="nu0">6.8</span><span class="sy0">/</span>var<span class="sy0">/</span>cache</div></td></tr></tbody></table></div>
<p>Al reiniciar netbeans se pasará algún tiempo analizando tus proyectos momento en que encontrará y activará el soporte para jQuery.</p>
<p>No related posts.</p>
<p class="nk-meta">Publicado en nomikos.org · recuperado de <a href="https://web.archive.org/web/20140702033035/http://nomikos.org/2010/10/netbeans-te-ayuda-a-hacer-mejores-scripts-con-javascript-y-jquery/">Wayback Machine</a> (página archivada) · <a href="../../2010.html">más posts de 2010</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2010-10-25-css-solucion-simple-para-esquinas-redondeadas/index.html">← CSS: solución simple para esquinas redondeadas.</a><a class="next" href="../2010-10-26-javascript-definir-una-funcion-similar-a-trim-de-php/index.html">Javascript: definir una función similar a trim de PHP. →</a></nav>
</div>
