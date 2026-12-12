---
title: "GIT: comparar archivos/branchs con diff"
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a class="on" href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">May</span><span class="d">28</span><span class="y">2013</span></div><h1 class="nk-title">GIT: comparar archivos/branchs con diff<small>28 de mayo de 2013 · nomikos.org</small></h1></div>
<div class="nk-story">
<p>Estando en un determinado branch, por ejemplo, “mainForm”,</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="bash codecolorer">$ <span class="kw2">git</span> checkout mainForm</div></td></tr></tbody></table></div>
<p>quieres comparar que diferencias hay con el branch “master”. Usa git-diff, aaaasí:</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/>12<br/>13<br/>14<br/></div></td><td><div class="bash codecolorer">$ <span class="kw2">git</span> <span class="kw2">diff</span> master <br/>
<span class="kw2">diff</span> <span class="re5">--git</span> a<span class="sy0">/</span>application<span class="sy0">/</span>views<span class="sy0">/</span>admin<span class="sy0">/</span>list.php b<span class="sy0">/</span>application<span class="sy0">/</span>views<span class="sy0">/</span>admin<span class="sy0">/</span>list.php<br/>
index f4082d8..93cb4f9 <span class="nu0">100644</span><br/>
<span class="re5">---</span> a<span class="sy0">/</span>application<span class="sy0">/</span>views<span class="sy0">/</span>admin<span class="sy0">/</span>list.php<br/>
+++ b<span class="sy0">/</span>application<span class="sy0">/</span>views<span class="sy0">/</span>admin<span class="sy0">/</span>list.php<br/>
<span class="sy0">@@</span> -<span class="nu0">11</span>,<span class="nu0">7</span> +<span class="nu0">11</span>,<span class="nu0">7</span> <span class="sy0">@@</span><br/>
             <span class="br0">{</span><br/>
                 <span class="re1">$aux</span><span class="br0">[</span><span class="re1">$val</span>-<span class="sy0">&gt;</span>registrar<span class="br0">]</span> = <span class="re1">$val</span>-<span class="sy0">&gt;</span>registrar;<br/>
             <span class="br0">}</span><br/>
-            <span class="sy0">//</span><span class="kw3">echo</span> Form::<span class="kw1">select</span><span class="br0">(</span><span class="st_h">'filter-registrar'</span>, <span class="re1">$aux</span>, null, array<span class="br0">(</span><span class="st0">"id"</span> =<span class="sy0">&gt;</span> <span class="st0">"filter-registrar"</span><span class="br0">)</span><span class="br0">)</span>;<br/>
+            <span class="kw3">echo</span> Form::<span class="kw1">select</span><span class="br0">(</span><span class="st_h">'filter-registrar'</span>, <span class="re1">$aux</span>, null, array<span class="br0">(</span><span class="st0">"id"</span> =<span class="sy0">&gt;</span> <span class="st0">"filter-registrar"</span><span class="br0">)</span><span class="br0">)</span>;<br/>
         <span class="br0">}</span><br/>
         ?<span class="sy0">&gt;</span><br/>
         <span class="sy0">&lt;</span><span class="kw1">select</span> <span class="kw2">id</span> =<span class="st0">"per-page"</span><span class="sy0">&gt;</span></div></td></tr></tbody></table></div>
<p>Mostrará todos los archivos que difieren, en el ejemplo: <em>application/views/admin/list.php</em><br/>
Las lineas que empiezan con – no estan en el presente branch: mainForm<br/>
Las lineas que empiezan con + sí estan en el presente branch: mainForm</p>
<p>No related posts.</p>
<p class="nk-meta">Publicado en nomikos.org · recuperado de <a href="https://web.archive.org/web/20140701070307/http://nomikos.org/2013/05/git-comparar-archivosbranchs-con-diff/">Wayback Machine</a> (página archivada) · <a href="../../2013.html">más posts de 2013</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2013-04-26-windows-8-activacion/index.html">← Windows 8 – Activación</a><a class="next" href="../2013-09-15-linux-buscar-un-stringcadenatextopalabra-en-todos-los-archivos-de-un-directoriocarpeta-dada/index.html">linux: Buscar un string/cadena/texto/palabra en todos los archivos de un directorio/carpeta dada. →</a></nav>
</div>
