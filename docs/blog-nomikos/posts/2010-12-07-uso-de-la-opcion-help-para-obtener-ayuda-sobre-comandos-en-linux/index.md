---
title: "Uso de la opción --help para obtener ayuda sobre comandos en linux."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a class="on" href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Dic</span><span class="d">7</span><span class="y">2010</span></div><h1 class="nk-title">Uso de la opción --help para obtener ayuda sobre comandos en linux.<small>7 de diciembre de 2010 · nomikos.org</small></h1></div>
<div class="nk-story">
<p>Para obtener ayuda sobre un comando debes usar la opción <em>–help</em>:</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/>12<br/></div></td><td><div class="bash codecolorer"><span class="co0"># ayuda sobre comando ls (listar)</span><br/>
$ <span class="kw2">ls</span> <span class="re5">--help</span><br/>
Usage: <span class="kw2">ls</span> <span class="br0">[</span>OPTION<span class="br0">]</span>... <span class="br0">[</span>FILE<span class="br0">]</span>...<br/>
List information about the FILEs <span class="br0">(</span>the current directory by default<span class="br0">)</span>.<br/>
Sort entries alphabetically <span class="kw1">if</span> none of <span class="re5">-cftuvSUX</span> nor --sort.<br/>
<br/>
Mandatory arguments to long options are mandatory <span class="kw1">for</span> short options too.<br/>
  -a, <span class="re5">--all</span>                  <span class="kw1">do</span> not ignore entries starting with .<br/>
  -A, <span class="re5">--almost-all</span>           <span class="kw1">do</span> not list implied . and ..<br/>
      <span class="re5">--author</span>               with -l, print the author of each <span class="kw2">file</span><br/>
<br/>
 ... etc ...</div></td></tr></tbody></table></div>
<blockquote><p><strong>Nota:</strong> Es lo mismo usar –help que -h? No, la opción <em>-h</em> es usada en unix. La opción –help es usada en linux o más generalmente en programas <a href="http://es.wikipedia.org/wiki/GNU">GNU</a>. </p></blockquote>
<p>Cuando la ayuda se extiende por más de una página usa una tubería  (pipe) al comando <em>more</em>. Con esto podrás avanzar línea a línea con [ENTER]:</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="bash codecolorer">$ <span class="kw2">ls</span> <span class="re5">--help</span> <span class="sy0">|</span> <span class="kw2">more</span></div></td></tr></tbody></table></div>
<p>También puedes entubar al comando <em>less</em>. Con esto podrás avanzar y retroceder línea a línea o página a página.</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="bash codecolorer">$ <span class="kw2">ls</span> <span class="re5">--help</span> <span class="sy0">|</span> <span class="kw2">less</span></div></td></tr></tbody></table></div>
<p>Cuando sabes que un comando tiene un opción en particular puedes verla directamente filtrando la salida con <em>grep</em>.</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/></div></td><td><div class="bash codecolorer"><span class="co0"># ayuda sobre comando cp (copiar)</span><br/>
$ <span class="kw2">cp</span> <span class="re5">--help</span> <span class="sy0">|</span> <span class="kw2">grep</span> parent<br/>
      <span class="re5">--parents</span>             use full <span class="kw3">source</span> <span class="kw2">file</span> name under DIRECTORY</div></td></tr></tbody></table></div>
<p>Esto también sirve para buscar en la ayuda.</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/></div></td><td><div class="bash codecolorer">$ <span class="kw2">cp</span> <span class="re5">--help</span> <span class="sy0">|</span> <span class="kw2">grep</span> recursive<br/>
      <span class="re5">--copy-contents</span>       copy contents of special files when recursive<br/>
  -R, -r, <span class="re5">--recursive</span>       copy directories recursively</div></td></tr></tbody></table></div>
<p>No related posts.</p>
<p class="nk-meta">Publicado en nomikos.org · recuperado de <a href="https://web.archive.org/web/20140701052251/http://nomikos.org/2010/12/uso-de-la-opcion-help-para-obtener-ayuda-sobre-comandos-en-linux/">Wayback Machine</a> (página archivada) · <a href="../../2010.html">más posts de 2010</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2010-12-01-mysql-registro-de-consultas-a-la-base-de-datos-continuacion/index.html">← MySQL: registro de consultas a la base de datos --continuación.</a><a class="next" href="../2010-12-10-netbeans-como-recuperar-archivos-borrados-y-anteriores-versiones/index.html">Netbeans: como recuperar archivos borrados y anteriores versiones. →</a></nav>
</div>
