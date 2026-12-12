---
title: "MySQL: hacer comentarios dentro de las consultas."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a class="on" href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Nov</span><span class="y">2010</span></div><h1 class="nk-title">MySQL: hacer comentarios dentro de las consultas.<small>noviembre de 2010 · nomikos.org</small></h1></div>
<div class="nk-story">
<p>Los comentarios en el código sirven tanto para explicar como para bloquear la ejecución de código sin tener que borrarlo. Aunque menos frecuente tambien es muy útil en consultas SQL. Basta un ejemplo:</p>
<div class="codecolorer-container mysql blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/></div></td><td><div class="mysql codecolorer"><a href="http://search.mysql.com/search?site=refman-%35%31&amp;q=SELECT"><span class="kw1">SELECT</span></a> Name<br/>
<a href="http://search.mysql.com/search?site=refman-%35%31&amp;q=FROM"><span class="kw1">FROM</span></a> locations<span class="sy2">,</span> events<br/>
<a href="http://search.mysql.com/search?site=refman-%35%31&amp;q=WHERE"><span class="kw1">WHERE</span></a><br/>
<span class="coMULTI">/* comentario aclaratorio */</span><br/>
locations.PkID <span class="sy1">=</span> events.LocID<br/>
<a href="http://dev.mysql.com/doc/refman/%35%2E%31/en/non-typed-operators.html"><span class="kw10">AND</span></a><br/>
setType <span class="sy1">=</span> <span class="st0">'live'</span><br/>
<span class="coMULTI">/* codigo comentado: setType &lt;&gt; 'live' */</span><br/>
<a href="http://dev.mysql.com/doc/refman/%35%2E%31/en/non-typed-operators.html"><span class="kw10">AND</span></a> isApproved <span class="sy1">=</span> <span class="nu0">1</span><br/>
<a href="http://search.mysql.com/search?site=refman-%35%31&amp;q=ORDER%20BY"><span class="kw1">ORDER BY</span></a> events.LocID<span class="sy2">;</span></div></td></tr></tbody></table></div>
<p>No related posts.</p>
<p class="nk-meta">Publicado en nomikos.org · recuperado de <a href="https://web.archive.org/web/20140701180240/http://nomikos.org/2010/11/mysql-hacer-comentarios-dentro-de-las-consultas/">Wayback Machine</a> (página archivada) · <a href="../../2010.html">más posts de 2010</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2010-10-29-php-funciones-anonimas-en-php/index.html">← PHP: funciones anónimas en PHP (5.3+).</a><a class="next" href="../2010-11-05-formatear-un-pendrive-en-linux/index.html">Formatear un pendrive en linux. →</a></nav>
</div>
