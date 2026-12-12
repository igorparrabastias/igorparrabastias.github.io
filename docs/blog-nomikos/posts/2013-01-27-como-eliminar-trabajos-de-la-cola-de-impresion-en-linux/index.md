---
title: "Cómo eliminar trabajos de la cola de impresión en Linux."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a class="on" href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Ene</span><span class="d">27</span><span class="y">2013</span></div><h1 class="nk-title">Cómo eliminar trabajos de la cola de impresión en Linux.<small>27 de enero de 2013 · nomikos.org</small></h1></div>
<div class="nk-story">
<p>El comando “lpq” enumera todos los archivos en la cola, así como el usuario, el número de trabajo, el tamaño y los directorios raíz de la cual se originan los trabajos de impresión.</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="bash codecolorer">lpq</div></td></tr></tbody></table></div>
<p>Remover todos los trabajos para un usuario:</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="bash codecolorer">lprm usuario_nombre</div></td></tr></tbody></table></div>
<p>Remover todos los trabajos en una impresora en particular:</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="bash codecolorer">lprm <span class="re5">-p</span> impresora_nombre</div></td></tr></tbody></table></div>
<p>Remover todos los trabajos del usuario actual:</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="bash codecolorer">lprm -</div></td></tr></tbody></table></div>
<p>Remover trabajos por su número:</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="bash codecolorer">lprm numero</div></td></tr></tbody></table></div>
<p>No related posts.</p>
<p class="nk-meta">Publicado en nomikos.org · recuperado de <a href="https://web.archive.org/web/20140625105334/http://nomikos.org/2013/01/como-eliminar-trabajos-de-la-cola-de-impresion-en-linux/">Wayback Machine</a> (página archivada) · <a href="../../2013.html">más posts de 2013</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2013-01-20-checkgmail-error-200-ok-solucion/index.html">← CheckGmail Error: 200 OK - Solución temporal.</a><a class="next" href="../2013-01-27-establecer-teclado-espanol-distribucion-en-linux/index.html">Establecer teclado español (distribución) en linux. →</a></nav>
</div>
