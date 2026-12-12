---
title: "MySQL: Resúmen de consultas en dos o más tablas (JOIN)."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a href="../../2010.html">2010</a><a class="on" href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">May</span><span class="d">17</span><span class="y">2011</span></div><h1 class="nk-title">MySQL: Resúmen de consultas en dos o más tablas (JOIN).<small>17 de mayo de 2011 · nomikos.info</small></h1></div>
<div class="nk-story">
<p>En general para obtener registros de dos o más tablas podemos usar la combinación implícita:</p>
<div class="codecolorer-container sql blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/></div></td><td><div class="sql codecolorer"><span class="kw1">SELECT</span> <span class="sy0">*</span><br/>
<span class="kw1">FROM</span>   empleado<span class="sy0">,</span> departamento<br/>
<span class="kw1">WHERE</span>  empleado<span class="sy0">.</span>IDDepartamento <span class="sy0">=</span> departamento<span class="sy0">.</span>IDDepartamento</div></td></tr></tbody></table></div>
<p>Esta construcción obtendrá datos de ambas tablas a la vez.</p>
<p>PERO a veces necesitamos obtener a como de lugar los datos de una de las tablas, SIN IMPORTAR que se cumplan condiciones en las otras. Para esto usamos LEFT JOIN o RIGTH JOIN.<span id="more-2422"></span></p>
<p>LEFT/RIGHT indican que se obtengan los datos de la tablas que se encuentre a la izquierda (primera en aparecer en la consulta) o a la derecha (segunda en aparecer en la consulta).</p>
<p>Así de sencillo. En todo caso esto no es fácil de entender a la primera. Dejo aquí un diagrama que ayuda a decidir como consultar:</p>
<div style="background-color:white"><a href="https://web.archive.org/web/2014/http://nomikos.info/wp-content/uploads/2011/05/resumen_multitabla.gif"><em class="nk-missing">[imagen no recuperada: resumen_multitabla.gif]</em></a></div>
<p>Este diagrama pertenece al excelente curso “AulaClic. Curso de SQL” y puedes encontrarlo <a href="http://www.aulaclic.es/sql/index.htm">aaaaquí</a>.</p>
<p>Fuente: <a href="http://www.aulaclic.es/sql/t_3_5.htm">AulaClic: Tema 3. Las consultas multitabla (V)</a><br/>
Fuente: <a href="http://es.wikipedia.org/wiki/Join#de_tabla_izquierda_.28LEFT_OUTER_JOIN_o_LEFT_JOIN.29">Wikipedia: LEFT_OUTER_JOIN_o_LEFT_JOIN</a></p>
<hr/>No todo va a ser estudio… Aquí un recuerdo de Kid Creole y sus magnífic@s Cocos.
<p></p>


<hr/><p><h2>Posts relacionados:</h2><ol><li><a href="../2010-11-27-mysql-registro-de-consultas-a-la-base-de-datos/index.html" rel="bookmark" title="Permanent Link: MySQL: registro de consultas a la base de datos.">MySQL: registro de consultas a la base de datos.</a></li>
<li><a href="../2010-12-01-mysql-registro-de-consultas-a-la-base-de-datos-continuacion/index.html" rel="bookmark" title="Permanent Link: MySQL: registro de consultas a la base de datos –continuación.">MySQL: registro de consultas a la base de datos –continuación.</a></li>
<li><a href="../2011-03-26-mysql-hacer-una-particion-propia-para-las-base-de-datos-mysql/index.html" rel="bookmark" title="Permanent Link: MySQL: Hacer una partición propia para las base de datos MySQL.">MySQL: Hacer una partición propia para las base de datos MySQL.</a></li>


</ol></p>
<p class="nk-meta">Publicado en nomikos.info · recuperado de <a href="https://web.archive.org/web/20110707015920/http://nomikos.info/2011/05/17/sql-resumen-de-consultas-en-dos-o-mas-tablas-join.html">Wayback Machine</a> (página archivada) · <a href="../../2011.html">más posts de 2011</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2011-05-13-php-aplicar-correctamente-funcion-file-exists/index.html">← PHP: Aplicar correctamente función file_exists.</a><a class="next" href="../2011-05-18-netbeans-como-tener-a-la-vista-la-ruta-completa-del-archivo-que-se-esta-editando/index.html">Netbeans: Como tener a la vista la ruta completa del archivo que se está editando. →</a></nav>
</div>
