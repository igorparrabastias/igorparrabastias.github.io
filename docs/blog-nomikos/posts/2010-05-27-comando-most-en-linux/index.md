---
title: "Comando most en linux."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a class="on" href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">May</span><span class="d">27</span><span class="y">2010</span></div><h1 class="nk-title">Comando most en linux.<small>27 de mayo de 2010 · nomikos.org</small></h1></div>
<div class="nk-story">
<p><em>most</em> es un visor para cualquier tipo de archivos incluso binarios. Prueba a hacer</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/></div></td><td><div class="bash codecolorer">$ <span class="kw2">cat</span> <span class="sy0">/</span>bin<span class="sy0">/</span><span class="kw2">ls</span><br/>
<span class="co0"># y luego </span><br/>
$ most <span class="sy0">/</span>bin<span class="sy0">/</span><span class="kw2">ls</span></div></td></tr></tbody></table></div>
<p>gran diferencia, verdad? es el visor predeterminado para revisar las páginas de manual de un sistema unix.</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="bash codecolorer"><span class="kw2">man</span> <span class="kw2">man</span></div></td></tr></tbody></table></div>
<p>Y también en <a href="../2009-05-30-uso-del-administrador-de-archivos-midnight-commander-y-gnome-commander-en-linux-tutorial/index.html">midnight commander</a>.</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/></div></td><td><div class="bash codecolorer"><span class="co0"># ~/.mc/bindings</span><br/>
...<br/>
  <span class="nu0">678</span> <span class="co0">### Default ###</span><br/>
  <span class="nu0">679</span> <br/>
  <span class="nu0">680</span> <span class="co0"># Default target for anything not described above</span><br/>
  <span class="nu0">681</span> default<span class="sy0">/*</span><br/>
  <span class="nu0">682</span>     <span class="re2">Open</span>=<br/>
  <span class="nu0">683</span>     <span class="re2">View</span>= <span class="co0"># (si no definimos nada aquí, usará most)</span><br/>
...</div></td></tr></tbody></table></div>
<p>Y seguramente lo tienes definido como tu <em>pager</em> por defecto en tu archivo .bashrc</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="bash codecolorer"><span class="kw3">export</span> <span class="re2">PAGER</span>=<span class="st0">"most"</span></div></td></tr></tbody></table></div>
<p>Fíjate que en la parte inferior muestra el porcentaje del archivo que estas viendo. Reencachado. Bueno lo que me trae a escribir esto es algo me tomó un buen rato encontrar –la verdad es que la solución se encuentra en la penúltima línea de ayuda del comando.</p>
<p>Cuando estás viendo algo con <em>most</em> la última línea dice clarito:</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="bash codecolorer">Press <span class="sy0">`</span>Q<span class="st_h">' to quit, `H'</span> <span class="kw1">for</span> <span class="kw3">help</span>, and SPACE to scroll.</div></td></tr></tbody></table></div>
<p>Con H muestra una ayuda super clara y concisa; aún así tenían que poner lo quería saber casi al final! Como hacer wrap (que es el arte de continuar en una nueva línea cuando la línea está llena, cresta… si hasta wikipedia le cuesta explicar que güa es <a href="http://en.wikipedia.org/wiki/Word_wrap" target="_blank">wrap</a>)</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/></div></td><td><div class="bash codecolorer">... bla bla ...<br/>
Miscellaneous:<br/>
<br/>
  W                      Toggle width between <span class="nu0">80</span> and <span class="nu0">132</span> char mode.<br/>
  Ctrl-X Ctrl-F          Read a <span class="kw2">file</span> from disk<br/>
  R, Ctrl-R              Redraw Screen.<br/>
  F                      Simulate <span class="kw2">tail</span> <span class="re5">-f</span> mode<br/>
  :o                     Toggle options:  b-binary, w-wrap, t-tab<br/>
  E                      Edit file.  Uses MOST_EDITOR and EDITOR<br/>
Press any key to continue.</div></td></tr></tbody></table></div>
<p>ahí está:</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="bash codecolorer">:ow</div></td></tr></tbody></table></div>
<p>por san guchito! que manera de sacar la vuelta!!!</p>
<p>No related posts.</p>
<p class="nk-meta">Publicado en nomikos.org · recuperado de <a href="https://web.archive.org/web/20140702040921/http://nomikos.org/2010/05/comando-most-en-linux/">Wayback Machine</a> (página archivada) · <a href="../../2010.html">más posts de 2010</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2010-05-25-listando-directorios-con-tree-sin-olvidar-a-midnight-commander-en-la-linea-de-comandos/index.html">← Listando directorios con tree (sin olvidar a midnight-commander) en la línea de comandos.</a><a class="next" href="../2010-05-29-kde-4-4/index.html">KDE 4.4. →</a></nav>
</div>
