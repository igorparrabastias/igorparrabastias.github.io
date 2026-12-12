---
title: "MySQL: registro de consultas a la base de datos."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a class="on" href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Nov</span><span class="d">27</span><span class="y">2010</span></div><h1 class="nk-title">MySQL: registro de consultas a la base de datos.<small>27 de noviembre de 2010 · nomikos.org</small></h1></div>
<div class="nk-story">
<p>¿Te gustaría saber que consultas a la base de datos realiza tu script y en que orden se están ejecutando? Pues simplemente activa la función de registro (log) del servidor. Esto es muy útil también cuando investigas el funcionamiento de algún programa hecho por otras personas. </p>
<p>En la sección  [mysqld] del archivo de configuración de mysql (generalmente se llama my.cnf) agrega la ubicación del archivo para guardar los registros.</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/>12<br/>13<br/>14<br/>15<br/>16<br/>17<br/>18<br/>19<br/>20<br/>21<br/>22<br/>23<br/>24<br/>25<br/>26<br/>27<br/>28<br/>29<br/>30<br/>31<br/>32<br/>33<br/>34<br/></div></td><td><div class="bash codecolorer"><span class="co0"># puedes buscar la ubicación exacta de my.cnf así:</span><br/>
$ <span class="kw2">sudo</span> <span class="kw2">find</span> <span class="sy0">/</span>etc <span class="re5">-name</span> <span class="st_h">'my.cnf'</span> <span class="re5">-type</span> f<br/>
<span class="br0">[</span><span class="kw2">sudo</span><span class="br0">]</span> password <span class="kw1">for</span> nomikos: <br/>
<span class="sy0">/</span>etc<span class="sy0">/</span>mysql<span class="sy0">/</span>my.cnf   <br/>
<br/>
<span class="co0"># edita el archivo usando sudo</span><br/>
$ <span class="kw2">sudo</span> <span class="kw2">vi</span> <span class="sy0">/</span>etc<span class="sy0">/</span>mysql<span class="sy0">/</span>my.cnf <br/>
<br/>
<span class="co0"># muevete a la sección [mysqld]</span><br/>
  ... etc ...<br/>
  <span class="br0">[</span>mysqld<span class="br0">]</span><br/>
  <span class="co0">#</span><br/>
  <span class="co0"># * Basic Settings</span><br/>
  <span class="co0">#</span><br/>
  ... etc ...<br/>
  user        = mysql<br/>
  socket      = <span class="sy0">/</span>var<span class="sy0">/</span>run<span class="sy0">/</span>mysqld<span class="sy0">/</span>mysqld.sock<br/>
  port        = <span class="nu0">3306</span><br/>
  ... etc ...<br/>
  <span class="co0"># * Logging and Replication</span><br/>
  <span class="co0">#</span><br/>
  <span class="co0"># Both location gets rotated by the cronjob.</span><br/>
  <span class="co0"># Be aware that this log type is a performance killer.</span><br/>
  <span class="co0"># As of 5.1 you can enable the log at runtime!</span><br/>
  <span class="co0">#general_log_file        = /var/log/mysql/mysql.log</span><br/>
  <span class="co0">#general_log             = 1</span><br/>
  log_error                = <span class="sy0">/</span>var<span class="sy0">/</span>log<span class="sy0">/</span>mysql<span class="sy0">/</span>error.log<br/>
  ... etc ...<br/>
<br/>
  <span class="co0"># aqui viene:</span><br/>
  log                      = <span class="sy0">/</span>tmp<span class="sy0">/</span>mysql.log<br/>
<br/>
<span class="co0"># reinicia mysql</span><br/>
$ service mysql restart</div></td></tr></tbody></table></div>
<p>___<br/>
Continua en: <a href="../2010-12-01-mysql-registro-de-consultas-a-la-base-de-datos-continuacion/index.html">http://nomikos.org/2010/12/01/mysql-registro-de-consultas-a-la-base-de-datos-continuacion.html</a></p>
<p>No related posts.</p>
<p class="nk-meta">Publicado en nomikos.org · recuperado de <a href="https://web.archive.org/web/20140701233830/http://nomikos.org/2010/11/mysql-registro-de-consultas-a-la-base-de-datos/">Wayback Machine</a> (página archivada) · <a href="../../2010.html">más posts de 2010</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2010-11-17-mysql-ordenar-una-columna-por-valores-y-no-alfabeticamente/index.html">← MySQL: ordenar una columna por valores y no alfabéticamente.</a><a class="next" href="../2010-12-00-ie6-la-pesadilla-de-todo-desarrollador-web/index.html">IE6 - La pesadilla de todo desarrollador web. →</a></nav>
</div>
