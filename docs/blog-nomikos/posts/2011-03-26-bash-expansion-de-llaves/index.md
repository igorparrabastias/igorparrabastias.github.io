---
title: "Bash: Expansión de llaves."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a href="../../2010.html">2010</a><a class="on" href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Mar</span><span class="d">26</span><span class="y">2011</span></div><h1 class="nk-title">Bash: Expansión de llaves.<small>26 de marzo de 2011 · nomikos.info</small></h1></div>
<div class="nk-story">
<p>Que tal si en vez de hacer algo como esto:</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="bash codecolorer"><span class="kw2">mv</span> <span class="sy0">/</span>ruta<span class="sy0">/</span>archivo_o_directorio <span class="sy0">/</span>ruta<span class="sy0">/</span>archivo_o_directorio.bak</div></td></tr></tbody></table></div>
<p>Haces esto:</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="bash codecolorer"><span class="kw2">mv</span> <span class="sy0">/</span>ruta<span class="sy0">/</span>archivo_o_directorio<span class="br0">{</span>,.bak<span class="br0">}</span></div></td></tr></tbody></table></div>
<p>Es decir,  te ahorras bastante al escribir, cierto? Esto es posible gracias a la expansión de llaves que es parte de <em><a href="http://es.wikipedia.org/wiki/Bash">bash</a></em></p>
<h2>Ejemplos</h2>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/></div></td><td><div class="bash codecolorer">  <span class="br0">{</span>aa,bb,<span class="kw2">cc</span>,<span class="kw2">dd</span><span class="br0">}</span>  =<span class="sy0">&gt;</span> aa bb <span class="kw2">cc</span> <span class="kw2">dd</span><br/>
  <span class="br0">{</span><span class="nu0">0</span>..12<span class="br0">}</span>        =<span class="sy0">&gt;</span> <span class="nu0">0</span> <span class="nu0">1</span> <span class="nu0">2</span> <span class="nu0">3</span> <span class="nu0">4</span> <span class="nu0">5</span> <span class="nu0">6</span> <span class="nu0">7</span> <span class="nu0">8</span> <span class="nu0">9</span> <span class="nu0">10</span> <span class="nu0">11</span> <span class="nu0">12</span><br/>
  <span class="br0">{</span><span class="nu0">3</span>..-<span class="nu0">2</span><span class="br0">}</span>        =<span class="sy0">&gt;</span> <span class="nu0">3</span> <span class="nu0">2</span> <span class="nu0">1</span> <span class="nu0">0</span> <span class="re5">-1</span> <span class="re5">-2</span><br/>
  <span class="br0">{</span>a..g<span class="br0">}</span>         =<span class="sy0">&gt;</span> a b c d e f g<br/>
  <span class="br0">{</span>g..a<span class="br0">}</span>         =<span class="sy0">&gt;</span> g f e d c b a</div></td></tr></tbody></table></div>
<p>Con sufijos y prefijos:</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="bash codecolorer"> a<span class="br0">{</span><span class="nu0">0</span>..3<span class="br0">}</span>b       =<span class="sy0">&gt;</span> a0b a1b a2b a3b</div></td></tr></tbody></table></div>
<p>Que es lo que usamos para abreviar el comando <em>move</em>:</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/></div></td><td><div class="bash codecolorer"><span class="kw2">mv</span> <span class="sy0">/</span>ruta<span class="sy0">/</span>archivo_o_directorio<span class="br0">{</span>,.bak<span class="br0">}</span><br/>
<span class="co0"># esto se expande a:</span><br/>
<span class="kw2">mv</span> <span class="sy0">/</span>ruta<span class="sy0">/</span>archivo_o_directorio <span class="sy0">/</span>ruta<span class="sy0">/</span>archivo_o_directorio.bak</div></td></tr></tbody></table></div>
<hr/>
<p>Fuentes: <a href="http://www.linuxjournal.com/content/bash-brace-expansion">http://www.linuxjournal.com/content/bash-brace-expansion</a></p>


<hr/><p><h2>Posts relacionados:</h2><ol><li><a href="../2009-02-20-reutilizacion-de-comandos-en-bash-con-history-y-fc/index.html" rel="bookmark" title="Permanent Link: Reutilización de comandos en bash con history y fc.">Reutilización de comandos en bash con history y fc.</a></li>
</ol></p>
<p class="nk-meta">Publicado en nomikos.info · recuperado de <a href="https://web.archive.org/web/20110404135656/http://nomikos.info/2011/03/26/bash-expansion-de-llaves.html">Wayback Machine</a> (página archivada) · <a href="../../2011.html">más posts de 2011</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2011-03-25-php-en-todo-script-en-que-la-hora-del-pais-sea-importante-debes-configurar-la-zona-horaria-adecuada/index.html">← PHP: En todo script en que la hora del país sea importante debes configurar la zona horaria adecuada.</a><a class="next" href="../2011-03-26-mysql-hacer-una-particion-propia-para-las-base-de-datos-mysql/index.html">MySQL: Hacer una partición propia para las base de datos MySQL. →</a></nav>
</div>
