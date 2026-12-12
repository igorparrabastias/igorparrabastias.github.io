---
title: "SheBang (sharp bang) #!."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a class="on" href="../../2009.html">2009</a><a href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Dic</span><span class="d">1</span><span class="y">2009</span></div><h1 class="nk-title">SheBang (sharp bang) #!.<small>1 de diciembre de 2009 · nomikos.org</small></h1></div>
<div class="nk-story">
<p>Los símbolos #! (sharp bang) aparecen en la primera línea de muchos scripts, especialmente los de perl. Tambien podemos usarlos en PHP. SheBang es un alias geek de sharp bang.</p>
<p>Nota: El shell es el intérprete de comandos en tu terminal linux. Generalmente bash.</p>
<p>Lo que hace es indicarle al shell que cargue el programa descrito a continuación de ! (bang) y que le pase el nombre del archivo (del script en que está) como primer parámetro.</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/>12<br/>13<br/>14<br/></div></td><td><div class="bash codecolorer"><span class="co0"># en archivo hello-world.php:</span><br/>
<span class="co0">#! /usr/bin/php</span><br/>
<span class="sy0">&lt;</span>?php<br/>
<span class="kw3">echo</span> <span class="st0">"Hello World!n"</span>;<br/>
?<span class="sy0">&gt;</span><br/>
<br/>
<span class="co0"># hacer archivo ejecutable</span><br/>
<span class="kw2">chmod</span> a+x hello-world.php<br/>
<br/>
<span class="co0"># ahora si ejecutamos</span><br/>
.<span class="sy0">/</span>hello-world.php<br/>
<br/>
<span class="co0"># producirá</span><br/>
Hello World<span class="sy0">!</span></div></td></tr></tbody></table></div>
<p>Como # inicia comentarios en PHP no será tomado en cuenta por el propio interprete PHP, sólo por el shell. Incluso no es necesaria la extensión .php.</p>
<p>Fuente: <a href="http://c2.com/cgi/wiki?SheBang">http://c2.com/cgi/wiki?SheBang</a></p>
<p>No related posts.</p>
<p class="nk-meta">Publicado en nomikos.org · recuperado de <a href="https://web.archive.org/web/20140702031859/http://nomikos.org/2009/12/shebang-sharp-bang/">Wayback Machine</a> (página archivada) · <a href="../../2009.html">más posts de 2009</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2009-12-01-ejemplos-de-expresiones-regulares-en-php/index.html">← Ejemplos de expresiones regulares en PHP</a><a class="next" href="../2009-12-13-un-honor-para-chile-richard-stallman-en-la-universidad-de-temuco/index.html">Un honor para Chile, Richard Stallman en la universidad de Temuco. →</a></nav>
</div>
