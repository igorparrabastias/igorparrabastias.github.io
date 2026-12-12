---
title: "CheckGmail Error: 200 OK - Solución temporal."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a class="on" href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Ene</span><span class="d">20</span><span class="y">2013</span></div><h1 class="nk-title">CheckGmail Error: 200 OK - Solución temporal.<small>20 de enero de 2013 · nomikos.org</small></h1></div>
<div class="nk-story">
<p>CheckGmail ha dejado de funcionar a mediados de Enero de 2013. En la bandeja de sistema muestra <i>Error: 200 OK</i>.</p>
<p>La solución definitiva está en: <a href="../2013-01-28-checkgmail-error-200-ok-solucion-definitiva/index.html">http://nomikos.org/2013/01/28/checkgmail-error-200-ok-solucion-definitiva/</a> Prefiérela.</p>
<hr/>
<h2>Solución</h2>
<p>Funciona de nuevo ejecutando el programa con la opción <i>-no_cookies</i></p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="bash codecolorer">checkgmail -no_cookies</div></td></tr></tbody></table></div>
<p>En Xfce (otros escritorios es similar) puedes editar su entrada de escritorio para ejecutarlo siempre con esta opción.<br/>
Estas entradas están en <i>/usr/share/applications</i>.</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/>12<br/></div></td><td><div class="bash codecolorer"><span class="kw2">sudo</span> <span class="kw2">vi</span> <span class="sy0">/</span>usr<span class="sy0">/</span>share<span class="sy0">/</span>applications<span class="sy0">/</span>checkgmail.desktop <br/>
<br/>
<span class="br0">[</span>Desktop Entry<span class="br0">]</span><br/>
<span class="re2">Version</span>=<span class="nu0">1.0</span><br/>
<span class="re2">Name</span>=CheckGMail<br/>
<span class="re2">GenericName</span>=CheckGMail<br/>
<span class="re2">Comment</span>=Gmail Notifier<br/>
<span class="re2">Exec</span>=checkgmail -no_cookies<br/>
<span class="re2">Icon</span>=checkgmail<br/>
<span class="re2">Terminal</span>=<span class="kw2">false</span><br/>
<span class="re2">Type</span>=Application<br/>
<span class="re2">Categories</span>=Network;</div></td></tr></tbody></table></div>
<p>ref: <a href="https://bbs.archlinux.org/viewtopic.php?pid=1219640">https://bbs.archlinux.org/viewtopic.php?pid=1219640</a></p>
<p>No related posts.</p>
<p class="nk-meta">Publicado en nomikos.org · recuperado de <a href="https://web.archive.org/web/20140702045859/http://nomikos.org/2013/01/checkgmail-error-200-ok-solucion/">Wayback Machine</a> (página archivada) · <a href="../../2013.html">más posts de 2013</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2013-01-02-php-5-3-trae-de-vuelta-la-instruccion-goto/index.html">← php 5.3 trae de vuelta la instrucción &quot;goto&quot;.</a><a class="next" href="../2013-01-27-como-eliminar-trabajos-de-la-cola-de-impresion-en-linux/index.html">Cómo eliminar trabajos de la cola de impresión en Linux. →</a></nav>
</div>
