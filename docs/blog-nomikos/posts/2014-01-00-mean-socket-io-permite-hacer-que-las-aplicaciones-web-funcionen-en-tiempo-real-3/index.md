---
title: "mean: Socket.io permite hacer que las aplicaciones web funcionen en tiempo real."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a class="on" href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Ene</span><span class="y">2014</span></div><h1 class="nk-title">mean: Socket.io permite hacer que las aplicaciones web funcionen en tiempo real.<small>enero de 2014 · nomikos.org</small></h1></div>
<div class="nk-story">
<p>En el servidor:</p>
<div class="codecolorer-container javascript blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/></div></td><td><div class="javascript codecolorer"><span class="kw2">var</span> io <span class="sy0">=</span> require<span class="br0">(</span><span class="st0">'socket.io'</span><span class="br0">)</span>.<span class="me1">listen</span><span class="br0">(</span><span class="nu0">80</span><span class="br0">)</span><span class="sy0">;</span><br/>
io.<span class="me1">sockets</span>.<span class="me1">on</span><span class="br0">(</span><span class="st0">'connection'</span><span class="sy0">,</span> <span class="kw2">function</span> <span class="br0">(</span>socket<span class="br0">)</span> <span class="br0">{</span><br/>
  socket.<span class="me1">emit</span><span class="br0">(</span><span class="st0">'news'</span><span class="sy0">,</span> <span class="br0">{</span> hello<span class="sy0">:</span> <span class="st0">'world'</span> <span class="br0">}</span><span class="br0">)</span><span class="sy0">;</span><br/>
  socket.<span class="me1">on</span><span class="br0">(</span><span class="st0">'my other event'</span><span class="sy0">,</span> <span class="kw2">function</span> <span class="br0">(</span>data<span class="br0">)</span> <span class="br0">{</span><br/>
    console.<span class="me1">log</span><span class="br0">(</span>data<span class="br0">)</span><span class="sy0">;</span><br/>
  <span class="br0">}</span><span class="br0">)</span><span class="sy0">;</span><br/>
<span class="br0">}</span><span class="br0">)</span><span class="sy0">;</span></div></td></tr></tbody></table></div>
<p>En el cliente:</p>
<div class="codecolorer-container javascript blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/></div></td><td><div class="javascript codecolorer"><span class="sy0">&lt;</span>script src<span class="sy0">=</span><span class="st0">"/socket.io/socket.io.js"</span><span class="sy0">&gt;&lt;/</span>script<span class="sy0">&gt;</span><br/>
<span class="sy0">&lt;</span>script<span class="sy0">&gt;</span><br/>
  <span class="kw2">var</span> socket <span class="sy0">=</span> io.<span class="me1">connect</span><span class="br0">(</span><span class="st0">'http://localhost'</span><span class="br0">)</span><span class="sy0">;</span><br/>
  socket.<span class="me1">on</span><span class="br0">(</span><span class="st0">'news'</span><span class="sy0">,</span> <span class="kw2">function</span> <span class="br0">(</span>data<span class="br0">)</span> <span class="br0">{</span><br/>
    console.<span class="me1">log</span><span class="br0">(</span>data<span class="br0">)</span><span class="sy0">;</span><br/>
    socket.<span class="me1">emit</span><span class="br0">(</span><span class="st0">'my other event'</span><span class="sy0">,</span> <span class="br0">{</span> my<span class="sy0">:</span> <span class="st0">'data'</span> <span class="br0">}</span><span class="br0">)</span><span class="sy0">;</span><br/>
  <span class="br0">}</span><span class="br0">)</span><span class="sy0">;</span><br/>
<span class="sy0">&lt;/</span>script<span class="sy0">&gt;</span></div></td></tr></tbody></table></div>
<p>Este simple tipo de procedimientos permiten actualizar el navegador instantáneamente. Util para chats, despliegue de informes o  logs, juegos. Etc…</p>
<p>ref: <a href="http://socket.io/#how-to-use">http://socket.io/#how-to-use</a></p>
<p>No related posts.</p>
<p class="nk-meta">Publicado en nomikos.org · recuperado de <a href="https://web.archive.org/web/20140625133114/http://nomikos.org/2014/01/mean-socket-io-permite-hacer-que-las-aplicaciones-web-funcionen-en-tiempo-real-3/">Wayback Machine</a> (página archivada) · <a href="../../2014.html">más posts de 2014</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2014-01-00-ocio-como-poner-juegos-online-en-flash-pantalla-completa/index.html">← Ocio :) como poner juegos online en flash a pantalla completa.</a><a class="next" href="../2014-03-00-reportar-como-spam-correo-basura-toda-invitacion-redes-que-quieres-evitar-pertenecer/index.html">Reportar como spam (correo basura) toda invitación a redes que no quieres evitar pertenecer. →</a></nav>
</div>
