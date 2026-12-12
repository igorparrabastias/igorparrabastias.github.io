---
title: "Git: Solucionando conflictos."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a class="on" href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Feb</span><span class="d">9</span><span class="y">2013</span></div><h1 class="nk-title">Git: Solucionando conflictos.<small>9 de febrero de 2013 · nomikos.org</small></h1></div>
<div class="nk-story">
<p>No es nada terrible. Cuando ocurren conflictos después de un <em>merge</em> o <em>rebase</em>, git los muestra muy claramente en su salida textual:</p>
<p><a href="https://web.archive.org/web/2014/http://nomikos.org/wp-content/uploads/2013/02/Screenshot-git-conflict.png"><em class="nk-missing">[imagen no recuperada: Screenshot-git-conflict.png]</em></a></p>
<p>y los muestra muy claramente en los archivos afectados. Sólo tienes que elegir cual bloque es el que deseas conservar:</p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/></div></td><td><div class="php codecolorer"><span class="sy0">&lt;&lt;&lt;&lt;&lt;&lt;&lt;</span> HEAD<br/>
<span class="br0">[</span>bloque <span class="nu0">1</span><span class="br0">]</span><br/>
<span class="sy0">=======</span><br/>
<span class="br0">[</span>bloque <span class="nu0">2</span><span class="br0">]</span><br/>
<span class="sy0">&gt;&gt;&gt;&gt;&gt;&gt;&gt;</span> nombre git del archivo</div></td></tr></tbody></table></div>
<p><a href="https://web.archive.org/web/2014/http://nomikos.org/wp-content/uploads/2013/02/Screenshot-git-conflict2.png"><em class="nk-missing">[imagen no recuperada: Screenshot-git-conflict2.png]</em></a></p>
<p>borrando todo lo demás.</p>
<p><a href="https://web.archive.org/web/2014/http://nomikos.org/wp-content/uploads/2013/02/Screenshot-git-conflict3.png"><em class="nk-missing">[imagen no recuperada: Screenshot-git-conflict3.png]</em></a></p>
<p>Luego de editar probablemente debas añadirlo para el próximo <em>commit</em></p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="php codecolorer">git add my_archivo</div></td></tr></tbody></table></div>
<p>No related posts.</p>
<p class="nk-meta">Publicado en nomikos.org · recuperado de <a href="https://web.archive.org/web/20140626185201/http://nomikos.org/2013/02/git-solucionando-conflictos/">Wayback Machine</a> (página archivada) · <a href="../../2013.html">más posts de 2013</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2013-02-07-tips-para-conectar-a-un-servidor-samba/index.html">← Tips para conectar a un servidor samba.</a><a class="next" href="../2013-03-11-actualizar-hora-timetzdata-en-chile-2013-en-ubuntu/index.html">Actualizar hora time/tzdata 2013 en Ubuntu. →</a></nav>
</div>
