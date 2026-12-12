---
title: "MySQL: Sumar el total de varias columnas."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a href="../../2010.html">2010</a><a class="on" href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Jul</span><span class="d">7</span><span class="y">2011</span></div><h1 class="nk-title">MySQL: Sumar el total de varias columnas.<small>7 de julio de 2011 · nomikos.info</small></h1></div>
<div class="nk-story">
<p>El estamento es autoexplicativo:</p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="php codecolorer"><span class="re0">$sql</span> <span class="sy0">=</span> <span class="st0">"SELECT SUM(opt_ssl) + SUM(opt_lock) + SUM(opt_privacy) AS c FROM g_domains WHERE user_id = '<span class="es4">$user_id</span>'"</span><span class="sy0">;</span></div></td></tr></tbody></table></div>
<p>Usando Activerecord de Codeignitter sería (la idea es genérica):</p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/></div></td><td><div class="php codecolorer"><span class="re0">$data</span><span class="br0">[</span><span class="st_h">'total'</span><span class="br0">]</span> <span class="sy0">=</span> <span class="nu0">0</span><span class="sy0">;</span><br/>
<span class="re0">$query</span> <span class="sy0">=</span> <span class="re0">$this</span><span class="sy0">-&gt;</span><span class="me1">db</span><span class="sy0">-&gt;</span><span class="me1">query</span><span class="br0">(</span><span class="re0">$sql</span><span class="br0">)</span><span class="sy0">;</span><br/>
<span class="kw1">if</span> <span class="br0">(</span><span class="re0">$query</span><span class="sy0">-&gt;</span><span class="me1">num_rows</span><span class="br0">(</span><span class="br0">)</span> <span class="sy0">&gt;</span> <span class="nu0">0</span><span class="br0">)</span><br/>
<span class="br0">{</span><br/>
    <span class="re0">$data</span><span class="br0">[</span><span class="st_h">'total'</span><span class="br0">]</span> <span class="sy0">=</span> <span class="br0">(</span>string<span class="br0">)</span> <span class="re0">$query</span><span class="sy0">-&gt;</span><span class="me1">row</span><span class="br0">(</span><span class="st_h">'c'</span><span class="br0">)</span><span class="sy0">;</span><br/>
<span class="br0">}</span></div></td></tr></tbody></table></div>


<hr/><p><h2>Posts relacionados:</h2><ol><li><a href="../2011-03-26-mysql-hacer-una-particion-propia-para-las-base-de-datos-mysql/index.html" rel="bookmark" title="Permanent Link: MySQL: Hacer una partición propia para las base de datos MySQL.">MySQL: Hacer una partición propia para las base de datos MySQL.</a></li>
<li><a href="../2011-07-05-mysql-solucion-a-error-error-number-1062-duplicate-entry/index.html" rel="bookmark" title="Permanent Link: MySQL: Solución a error: Error Number: 1062 Duplicate entry…">MySQL: Solución a error: Error Number: 1062 Duplicate entry…</a></li>

<li><a href="../2010-11-17-mysql-ordenar-una-columna-por-valores-y-no-alfabeticamente/index.html" rel="bookmark" title="Permanent Link: MySQL: ordenar una columna por valores y no alfabéticamente.">MySQL: ordenar una columna por valores y no alfabéticamente.</a></li>

</ol></p>
<p class="nk-meta">Publicado en nomikos.info · recuperado de <a href="https://web.archive.org/web/20111116070820/http://nomikos.info/2011/07/07/mysql-sumar-el-total-de-varias-columnas.html">Wayback Machine</a> (página archivada) · <a href="../../2011.html">más posts de 2011</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2011-07-05-mysql-solucion-a-error-error-number-1062-duplicate-entry/index.html">← MySQL: Solución a error: Error Number: 1062 Duplicate entry…</a><a class="next" href="../2011-07-12-bash-encontrar-y-copiar-ultimos-archivos-modificados/index.html">Bash: Encontrar y copiar últimos archivos modificados. →</a></nav>
</div>
