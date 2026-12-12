---
title: "Node.js: depurando aplicaciones node.js en Google Chrome"
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a class="on" href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Ene</span><span class="y">2014</span></div><h1 class="nk-title">Node.js: depurando aplicaciones node.js en Google Chrome<small>enero de 2014 · nomikos.org</small></h1></div>
<div class="nk-story">
<p>Instalar debugger:</p>
<div class="codecolorer-container text blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="text codecolorer">$ npm install -g node-inspector</div></td></tr></tbody></table></div>
<p>Arrancar aplicación con la opción <em>debug</em></p>
<div class="codecolorer-container text blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="text codecolorer">$ node --debug app.js</div></td></tr></tbody></table></div>
<p>Correr debugger</p>
<div class="codecolorer-container text blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/></div></td><td><div class="text codecolorer">$ node-inspector <br/>
Node Inspector v0.7.0-2<br/>
   info  - socket.io started<br/>
Visit http://127.0.0.1:8080/debug?port=5858 to start debugging.</div></td></tr></tbody></table></div>
<p>En Google Chrome ir a <a href="http://127.0.0.1:8080/debug?port=5858">http://127.0.0.1:8080/debug?port=5858</a></p>
<p><a href="img/af08542b80.png"><img alt="Screenshot - 01302014 - 02:06:41 PM" class="aligncenter size-medium wp-image-2570" height="168" loading="lazy" src="img/1a45c9b209.png" width="300"/></a></p>
<p>+info: <a href="https://npmjs.org/package/node-inspector">https://npmjs.org/package/node-inspector</a></p>
<p>No related posts.</p>
<p class="nk-meta">Publicado en nomikos.org · recuperado de <a href="https://web.archive.org/web/20140625121520/http://nomikos.org/2014/01/node-js-depurando-aplicaciones-node-js-en-google-chrome/">Wayback Machine</a> (página archivada) · <a href="../../2014.html">más posts de 2014</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2014-01-00-autocompletacion-para-git/index.html">← Autocompletación para git</a><a class="next" href="../2014-01-00-ocio-como-poner-juegos-online-en-flash-pantalla-completa/index.html">Ocio :) como poner juegos online en flash a pantalla completa. →</a></nav>
</div>
