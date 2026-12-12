---
title: "Netbeans: creación y uso de macros."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a class="on" href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Nov</span><span class="d">15</span><span class="y">2010</span></div><h1 class="nk-title">Netbeans: creación y uso de macros.<small>15 de noviembre de 2010 · nomikos.org</small></h1></div>
<div class="nk-story">
<p>Las <a href="http://es.wikipedia.org/wiki/Macro">macros</a> son conjuntos de intrucciones  que se pueden ejecutar en un sólo paso y se ejecutan mediante una acción simple. En netbeans es mediante una combinación de teclas o <em>shortcut</em>.</p>
<p>Vengo usando al menos 3 macros desde el tiempo en que usaba <a href="http://www.editplus.com/">editplus++</a> en MS-Windows. Todas para evitar escribir palabras que se usan a cada rato: echo(), debug() en PHP, alert() y últimamente console.debug() en javascript.<span id="more-2109"></span></p>
<blockquote><p>Netbeans &gt; herramientas &gt; opciones &gt; editor &gt; macros:</p></blockquote>
<p><a href="img/842787ce18.jpg"><img alt="" class="aligncenter size-full wp-image-2118" height="402" loading="lazy" src="img/842787ce18.jpg" title="netbeans-macro4" width="601"/></a></p>
<p>Para alert() las instrucciones son:</p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/></div></td><td><div class="php codecolorer"><span class="co2"># 1.- escribir alert();<br/>
</span><span class="co2"># 2.- retroceder 2 caracteres<br/>
</span><span class="co2"># 3.- pegar desde el portapapeles<br/>
</span><br/>
<span class="st0">"alert();"</span> caret<span class="sy0">-</span>backward caret<span class="sy0">-</span>backward paste<span class="sy0">-</span>from<span class="sy0">-</span>clipboard</div></td></tr></tbody></table></div>
<h2>Creación de macros</h2>
<p>NO ES NECESARIO escribir estas intrucciones a mano para hacer macros simples! Primero elige “Empezar grabación de macro” en el menú superior.<br/>
</p>
<p><a href="img/223ea2693a.jpg"><img alt="" class="aligncenter size-full wp-image-2113" height="480" loading="lazy" src="img/223ea2693a.jpg" title="netbeans-macro" width="469"/></a></p>
<p>Luego comienza a escribir como haces normalmente, mover el cursor (caret) y pegar, copiar, etc. Para terminar la grabación elige “Parar grabación de macro”. Con esto aparecerá una ventana para dar un nombre único a la macro.</p>
<p><a href="img/f59cb940f5.jpg"><img alt="" class="aligncenter size-full wp-image-2112" height="534" loading="lazy" src="img/f59cb940f5.jpg" title="netbeans-macro2" width="607"/></a></p>
<p>Ahora configura un atajo para la macro:</p>
<p><a href="img/871dd8ac05.jpg"><img alt="" class="aligncenter size-full wp-image-2111" height="532" loading="lazy" src="img/871dd8ac05.jpg" title="netbeans-macro3" width="604"/></a></p>
<p>Listo. Estas son las 4 macros que más uso. Puedes ingresarlas en el editor de  macros (primera imagen). Las 3 primeras pegan automáticamente. Si no quieres esto borra <em>paste-from-clipboard</em> en cada una.</p>
<div class="codecolorer-container c blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/></div></td><td><div class="c codecolorer"><span class="co2"># echo para PHP</span><br/>
<span class="st0">"&lt;?php echo ?&gt;"</span> caret<span class="sy0">-</span>backward caret<span class="sy0">-</span>backward caret<span class="sy0">-</span>backward <span class="st0">";"</span> caret<span class="sy0">-</span>backward <span class="st0">" "</span><br/>
<span class="co2"># debug para PHP (sigue el link de + abajo )</span><br/>
<span class="st0">"d();"</span> caret<span class="sy0">-</span>backward caret<span class="sy0">-</span>backward <span class="st0">",1"</span> caret<span class="sy0">-</span>backward caret<span class="sy0">-</span>backward paste<span class="sy0">-</span>from<span class="sy0">-</span>clipboard<br/>
<span class="co2"># alert() para javascript</span><br/>
<span class="st0">"alert();"</span> caret<span class="sy0">-</span>backward caret<span class="sy0">-</span>backward paste<span class="sy0">-</span>from<span class="sy0">-</span>clipboard<br/>
<span class="co2"># console.debug() para firebug</span><br/>
<span class="st0">"console.debug();"</span> caret<span class="sy0">-</span>backward caret<span class="sy0">-</span>backward paste<span class="sy0">-</span>from<span class="sy0">-</span>clipboard</div></td></tr></tbody></table></div>
<p>La función d(); la uso para depuración en PHP, puedes encontrarla aquí:<br/>
</p>
<h2>Uso de macros</h2>
<p>Simplemente pulsa la combinación de teclas que definiste como atajo para cada macro. Por ejemplo, en mi caso: [ALT][1] introducirá “&lt;?php echo ?&gt;” y dejará el cursor a continuación de “echo” para poder escribir alguna variable.</p>
<p>No related posts.</p>
<p class="nk-meta">Publicado en nomikos.org · recuperado de <a href="https://web.archive.org/web/20140702030314/http://nomikos.org/2010/11/netbeans-creacion-y-uso-de-macros/">Wayback Machine</a> (página archivada) · <a href="../../2010.html">más posts de 2010</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2010-11-10-javascript-definir-una-funcion-similar-a-htmlspecialchars-de-php/index.html">← Javascript: definir una función similar a htmlspecialchars de PHP.</a><a class="next" href="../2010-11-16-interfaces-de-usuario-simples/index.html">Interfaces de usuario simples. →</a></nav>
</div>
