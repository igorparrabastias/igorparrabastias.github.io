---
title: "CheckGmail Error: 200 OK – Solución definitiva."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a class="on" href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Ene</span><span class="d">28</span><span class="y">2013</span></div><h1 class="nk-title">CheckGmail Error: 200 OK – Solución definitiva.<small>28 de enero de 2013 · nomikos.org</small></h1></div>
<div class="nk-story">
<p>Google ha cambiado www.google.com/accounts/ a accounts.google.com/. Para que CheckGmail pueda funcionar de nuevo sigue estos pasos:</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="bash codecolorer"><span class="kw2">svn</span> <span class="kw2">co</span> https:<span class="sy0">//</span>checkgmail.svn.sourceforge.net<span class="sy0">/</span>svnroot<span class="sy0">/</span>checkgmail</div></td></tr></tbody></table></div>
<p>Cierra el programa si se abre.</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/></div></td><td><div class="bash codecolorer"><span class="kw3">cd</span> checkgmail<br/>
<span class="kw2">sed</span> <span class="re5">-i</span> <span class="st_h">'s#https://www.google.com/accounts#https://accounts.google.com#'</span> checkgmail</div></td></tr></tbody></table></div>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/></div></td><td><div class="bash codecolorer"><span class="kw2">sudo</span> <span class="kw2">cp</span> checkgmail <span class="sy0">/</span>usr<span class="sy0">/</span>bin<span class="sy0">/</span>checkgmail<br/>
<span class="kw2">rm</span> <span class="re5">-rf</span> ..<span class="sy0">/</span>checkgmail</div></td></tr></tbody></table></div>
<p>ref: <a href="http://sourceforge.net/tracker/?func=detail&amp;aid=3601433&amp;group_id=137480&amp;atid=738663#artifact_comment_6401446">http://sourceforge.net/tracker/?func=detail&amp;aid=3601433&amp;group_id=137480&amp;atid=738663#artifact_comment_6401446</a></p>
<p>No related posts.</p>
<p class="nk-meta">Publicado en nomikos.org · recuperado de <a href="https://web.archive.org/web/20140702035751/http://nomikos.org/2013/01/checkgmail-error-200-ok-solucion-definitiva/">Wayback Machine</a> (página archivada) · <a href="../../2013.html">más posts de 2013</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2013-01-27-establecer-teclado-espanol-distribucion-en-linux/index.html">← Establecer teclado español (distribución) en linux.</a><a class="next" href="../2013-02-07-tips-para-conectar-a-un-servidor-samba/index.html">Tips para conectar a un servidor samba. →</a></nav>
</div>
