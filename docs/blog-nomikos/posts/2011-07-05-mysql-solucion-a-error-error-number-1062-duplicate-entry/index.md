---
title: "MySQL: Solución a error: Error Number: 1062 Duplicate entry…"
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a href="../../2010.html">2010</a><a class="on" href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Jul</span><span class="d">5</span><span class="y">2011</span></div><h1 class="nk-title">MySQL: Solución a error: Error Number: 1062 Duplicate entry…<small>5 de julio de 2011 · nomikos.info</small></h1></div>
<div class="nk-story">
<p>Este error se genera cuando intentas agregar una clave UNIQUE a una columna de una tabla. Lo cual es muy bueno si necesitas estar seguro de nunca tener valores repetidos o duplicados.</p>
<blockquote><p>
Ejemplo:</p>
<p>Error Number: 1062 Duplicate entry ’12000′ for key ‘name’</p></blockquote>
<p>Procedamos a borrar las filas repetidas. Que quede claro vamos a <strong>borrar las filas repetidas</strong>.</p>
<p>Lo mejor es usar la linea de comando, tanto en MS-Windows como en Linux es lo mismo.</p>
<h2>Ingresar a linea de comando:</h2>
<div class="codecolorer-container sql blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/></div></td><td><div class="sql codecolorer">$ mysql <span class="sy0">-</span>u root <span class="sy0">-</span>p<br/>
Enter password: <br/>
Welcome <span class="kw1">TO</span> the MySQL monitor<span class="sy0">.</span>  Commands end <span class="kw1">WITH</span> ; <span class="kw1">OR</span> \g<span class="sy0">.</span><br/>
Your MySQL connection id <span class="kw1">IS</span> <span class="nu0">376</span><br/>
 <span class="sy0">...</span></div></td></tr></tbody></table></div>
<h2>Revisa cuales son las filas a borrar:</h2>
<div class="codecolorer-container sql blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/></div></td><td><div class="sql codecolorer">mysql<span class="sy0">&gt;</span> <span class="kw1">SELECT</span> name<span class="sy0">,</span> COUNT<span class="br0">(</span><span class="sy0">*</span><span class="br0">)</span> c <span class="kw1">FROM</span> mi_tabla <span class="kw1">GROUP</span> <span class="kw1">BY</span> name <span class="kw1">HAVING</span> c <span class="sy0">&gt;</span> <span class="nu0">1</span>;<br/>
<span class="sy0">+</span><span class="co1">------+---+</span><br/>
<span class="sy0">|</span> name <span class="sy0">|</span> c <span class="sy0">|</span><br/>
<span class="sy0">+</span><span class="co1">------+---+</span><br/>
<span class="sy0">|</span> valor  <span class="sy0">|</span> <span class="nu0">5</span> <span class="sy0">|</span><br/>
<span class="sy0">+</span><span class="co1">------+---+</span><br/>
<span class="nu0">1</span> row <span class="kw1">IN</span> <span class="kw1">SET</span> <span class="br0">(</span><span class="nu0">0.00</span> sec<span class="br0">)</span></div></td></tr></tbody></table></div>
<h2>Borrar las filas repetidas:</h2>
<p>Forzamos a agregar la clave UNIQUE con IGNORE, que ignora el susodicho error.</p>
<div class="codecolorer-container sql blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/></div></td><td><div class="sql codecolorer">mysql<span class="sy0">&gt;</span> <span class="kw1">ALTER</span> <span class="kw1">IGNORE</span> <span class="kw1">TABLE</span> mi_tabla <span class="kw1">ADD</span> <span class="kw1">UNIQUE</span> <span class="kw1">KEY</span> <span class="br0">(</span>name<span class="br0">)</span>;  <br/>
Query OK<span class="sy0">,</span> <span class="nu0">123</span> rows affected <span class="br0">(</span><span class="nu0">0.05</span> sec<span class="br0">)</span><br/>
Records: <span class="nu0">123</span>  Duplicates: <span class="nu0">4</span>  Warnings: <span class="nu0">0</span><br/>
<br/>
mysql<span class="sy0">&gt;</span></div></td></tr></tbody></table></div>
<p>Hemos borrado las lineas duplicadas y agregado la clave UNIQUE. Ahora no olvides poner en tu script un chequeo de la no existencias de un valor antes de agregarlo. </p>
<p>Liztaylor.</p>
<hr/>
<p>Si no sabes tu password lo mejor es cambiarla. Busca “Recuperar password de root” en mi siguiente post: .</p>


<hr/><p><h2>Posts relacionados:</h2><ol><li><a href="../2010-11-27-mysql-registro-de-consultas-a-la-base-de-datos/index.html" rel="bookmark" title="Permanent Link: MySQL: registro de consultas a la base de datos.">MySQL: registro de consultas a la base de datos.</a></li>
<li><a href="../2010-12-01-mysql-registro-de-consultas-a-la-base-de-datos-continuacion/index.html" rel="bookmark" title="Permanent Link: MySQL: registro de consultas a la base de datos –continuación.">MySQL: registro de consultas a la base de datos –continuación.</a></li>
<li><a href="../2011-03-26-mysql-hacer-una-particion-propia-para-las-base-de-datos-mysql/index.html" rel="bookmark" title="Permanent Link: MySQL: Hacer una partición propia para las base de datos MySQL.">MySQL: Hacer una partición propia para las base de datos MySQL.</a></li>

<li><a href="../2010-11-17-mysql-ordenar-una-columna-por-valores-y-no-alfabeticamente/index.html" rel="bookmark" title="Permanent Link: MySQL: ordenar una columna por valores y no alfabéticamente.">MySQL: ordenar una columna por valores y no alfabéticamente.</a></li>
</ol></p>
<p class="nk-meta">Publicado en nomikos.info · recuperado de <a href="https://web.archive.org/web/20111116070814/http://nomikos.info/2011/07/05/mysql-solucion-a-error-error-number-1062-duplicate-entry.html">Wayback Machine</a> (página archivada) · <a href="../../2011.html">más posts de 2011</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2011-06-25-dec-pdp-11-ya-no-hacen-las-computadoras-como-antes/index.html">← DEC PDP-11: Ya no hacen las computadoras como antes.</a><a class="next" href="../2011-07-07-mysql-sumar-el-total-de-varias-columnas/index.html">MySQL: Sumar el total de varias columnas. →</a></nav>
</div>
