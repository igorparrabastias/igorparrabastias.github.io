---
title: "Cambiar mime-type de un archivo o su tipo."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a class="on" href="../../2009.html">2009</a><a href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Jul</span><span class="d">31</span><span class="y">2009</span></div><h1 class="nk-title">Cambiar mime-type de un archivo o su tipo.<small>31 de julio de 2009 · nomikos.info</small></h1></div>
<div class="nk-story">
<p>La siguiente imagen es de gnome-commander. Si se fijan en el panel izquierdo verán que archivos con la misma extensión se consideran de distinto tipo.</p>
<p><img alt="Screenshot-8" class="aligncenter size-full wp-image-675" height="370" loading="lazy" src="img/5b69e10f4a.png" title="Screenshot-8" width="624"/><span id="more-674"></span></p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/></div></td><td><div class="bash codecolorer"><span class="br0">[</span><span class="nu0">15</span>:<span class="nu0">47</span>:<span class="nu0">21</span> nomikos<span class="sy0">@</span>zenwalk<span class="br0">]</span>$ ll<br/>
<span class="co0"># este se abre como texto</span><br/>
<span class="re5">-rw-r--r--</span> <span class="nu0">1</span> nomikos <span class="kw2">users</span> <span class="nu0">20487</span> <span class="nu0">2009</span>-07-<span class="nu0">31</span> <span class="nu0">15</span>:<span class="nu0">27</span> listing-list-map.tpl<br/>
<span class="co0"># este se abre como html</span><br/>
<span class="re5">-rw-r--r--</span> <span class="nu0">1</span> nomikos <span class="kw2">users</span>  <span class="nu0">5391</span> <span class="nu0">2009</span>-07-<span class="nu0">31</span> <span class="nu0">15</span>:<span class="nu0">30</span> listing-detail.tpl<br/>
<span class="co0"># estos se abren como php</span><br/>
<span class="re5">-rw-r--r--</span> <span class="nu0">1</span> nomikos <span class="kw2">users</span>  <span class="nu0">2256</span> <span class="nu0">2009</span>-07-<span class="nu0">31</span> 06:<span class="nu0">45</span> listing-list.tpl<br/>
<span class="re5">-rw-r--r--</span> <span class="nu0">1</span> nomikos <span class="kw2">users</span>  <span class="nu0">1929</span> <span class="nu0">2009</span>-07-<span class="nu0">31</span> 04:<span class="nu0">50</span> sidebar.tpl</div></td></tr></tbody></table></div>
<p>El comando <i>file</i> permite determinar el tipo de un archivo analizando su contenido y comparandolo con algunos patrones reconocibles.</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/>12<br/>13<br/>14<br/></div></td><td><div class="bash codecolorer"><span class="br0">[</span><span class="nu0">15</span>:<span class="nu0">47</span>:<span class="nu0">22</span> nomikos<span class="sy0">@</span>zenwalk<span class="br0">]</span>$ <span class="kw2">file</span> <span class="sy0">*</span><br/>
listing-detail.tpl:   ASCII English text<br/>
listing-list-map.tpl: ASCII text, with very long lines<br/>
listing-list.tpl:     PHP script text<br/>
sidebar.tpl:          PHP script text<br/>
<br/>
<span class="co0"># listing-detail.tpl empieza:</span><br/>
<span class="sy0">&lt;</span>script <span class="re2">type</span>=<span class="st0">"text/javascript"</span><span class="sy0">&gt;</span> ...<br/>
<br/>
<span class="co0"># listing-list-map.tpl empieza:</span><br/>
texto plano ...<br/>
<br/>
<span class="co0"># listing-list.tpl y sidebar.tpl empiezan:</span><br/>
<span class="sy0">&lt;</span>?php</div></td></tr></tbody></table></div>
<h2>Conclusión</h2>
<p>En linux no se puede cambiar la manera en que son reconocidos los archivos a menos que incluyamos en su primera línea un patrón con el tipo deseado. (No es una demostración pero seguro que basta)</p>
<p>ref: <a href="http://www.webmasterworld.com/forum40/469.htm" target="_blank">http://www.webmasterworld.com/forum40/469.htm</a></p>
<hr/><p><h2>Posts relacionados:</h2><ol><li><a href="../2009-07-31-cambiar-mime-type-de-un-archivo-o-su-tipo-solucion/index.html" rel="bookmark" title="Permanent Link: Cambiar mime-type de un archivo o su tipo – Solución.">Cambiar mime-type de un archivo o su tipo – Solución.</a></li>
<li><a href="../2009-08-01-chmod-modificacion-de-accesos-a-un-archivo/index.html" rel="bookmark" title="Permanent Link: Comando chmod – Modificación de accesos a un archivo.">Comando chmod – Modificación de accesos a un archivo.</a></li>
<li><a href="../2010-07-12-codeigniter-como-acceder-a-valores-en-el-archivo-de-configuracion/index.html" rel="bookmark" title="Permanent Link: Codeigniter – Cómo acceder a valores en el archivo de configuración.">Codeigniter – Cómo acceder a valores en el archivo de configuración.</a></li>
</ol></p>
<p class="nk-meta">Publicado en nomikos.info · recuperado de <a href="https://web.archive.org/web/20100817100328/http://nomikos.info/2009/07/31/cambiar-mime-type-de-un-archivo-o-su-tipo.html">Wayback Machine</a> (página archivada) · <a href="../../2009.html">más posts de 2009</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2009-07-31-cambiar-mime-type-de-un-archivo-o-su-tipo-solucion/index.html">← Cambiar mime-type de un archivo o su tipo – Solución.</a><a class="next" href="../2009-08-01-chmod-modificacion-de-accesos-a-un-archivo/index.html">Comando chmod – Modificación de accesos a un archivo →</a></nav>
</div>
