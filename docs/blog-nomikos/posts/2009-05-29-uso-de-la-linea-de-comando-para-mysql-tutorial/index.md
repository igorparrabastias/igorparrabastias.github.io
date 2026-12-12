---
title: "Uso de la linea de comando para MySQL – Tutorial"
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a class="on" href="../../2009.html">2009</a><a href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">May</span><span class="d">29</span><span class="y">2009</span></div><h1 class="nk-title">Uso de la linea de comando para MySQL – Tutorial<small>29 de mayo de 2009 · nomikos.info</small></h1></div>
<div class="nk-story">
<div class="photodropper"><a href="http://www.flickr.com/photos/39551285@N06/3633370269/" target="_blank" title="mysql by NomikOS3, on Flickr"><img alt="mysql" height="164" loading="lazy" src="img/445935c56e.jpg" width="240"/></a></div>
<p>Esto es un tutorial introductorio (bastante bueno me permito decir). Si quieres una excelente lista de consulta rápida de comandos <a href="http://www.pantz.org/software/mysql/mysqlcommands.html" target="_blank">http://www.pantz.org/software/mysql/mysqlcommands.html</a></p>
<div style="clear:both;height:10px"></div>
<p>MySQL dispone de una interface/shell llamada mysql. Con ella podrás interactuar en forma rápida con tus bases de datos, especialmente si accedes a un servidor remoto, como es el caso de servidores web.</p>
<p>Tiene capacidades <a href="http://tiswww.case.edu/php/chet/readline/rltop.html" target="_blank">readline</a> lo que fundamentalmente te permite recorrer el historial de entradas/comandos usando las teclas de cursor (arriba y abajo) y autocompletación usando [TAB].</p>
<p>En adelante suponemos:</p>
<li> fanquito: nombre de usuario
<li> mibd: nombre de una base de datos
<li> mipassword: tu password de acceso a MySQL (Esta password no es necesariamente la misma de la de tu cuenta de usuario)
<li> Las mayúsculas no son obligatorias aunque son muy usadas para mayor claridad como ya verás.<br/>
<h2>Acceso a la linea de comando</h2>
<p>Simplemente escribe mysql.</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/></div></td><td><div class="bash codecolorer" style="white-space:nowrap">$ mysql <span class="br0">[</span>ENTER<span class="br0">]</span><br/>
Welcome to the MySQL monitor.  Commands end with ; or \g.<br/>
Your MySQL connection <span class="kw2">id</span> is <span class="nu0">22</span><br/>
Server version: 5.0.75-log Source distribution<br/>
<br/>
Type <span class="st_h">'help;'</span> or <span class="st_h">'\h'</span> <span class="kw1">for</span> help. Type <span class="st_h">'\c'</span> to <span class="kw2">clear</span> the buffer.<br/>
<br/>
mysql<span class="sy0">&gt;</span></div></td></tr></tbody></table></div>
<p>Asi es, tu prompt es ahora mysql&gt;. Y como muy amigablemente te recibe es con un: Tipée help si necesita ayuda.<span id="more-379"></span></p>
<h2>Super valiosa ayuda para usar la linea de comando</h2>
<p>Simplemente escribe help.</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/>12<br/>13<br/>14<br/>15<br/>16<br/>17<br/>18<br/>19<br/></div></td><td><div class="bash codecolorer" style="white-space:nowrap">mysql<span class="sy0">&gt;</span> <span class="kw3">help</span><br/>
<br/>
For information about MySQL products and services, visit:<br/>
   http:<span class="sy0">//</span>www.mysql.com<span class="sy0">/</span><br/>
For developer information, including the MySQL Reference Manual, visit:<br/>
   http:<span class="sy0">//</span>dev.mysql.com<span class="sy0">/</span><br/>
To buy MySQL Network Support, training, or other products, visit:<br/>
   https:<span class="sy0">//</span>shop.mysql.com<span class="sy0">/</span><br/>
<br/>
List of all MySQL commands:<br/>
Note that all text commands must be first on line and end with <span class="st_h">';'</span><br/>
?         <span class="br0">(</span>\?<span class="br0">)</span> Synonym <span class="kw1">for</span> <span class="st_h">'help'</span>.<br/>
<span class="kw2">clear</span>     <span class="br0">(</span>\c<span class="br0">)</span> Clear command.<br/>
connect   <span class="br0">(</span>\r<span class="br0">)</span> Reconnect to the server. Optional arguments are db<span class="sy0">/</span>host.<br/>
... <span class="br0">(</span>varios comandos<span class="br0">)</span> ...<br/>
<br/>
For server side <span class="kw3">help</span>, <span class="kw3">type</span> <span class="st_h">'help contents'</span><br/>
<br/>
mysql<span class="sy0">&gt;</span></div></td></tr></tbody></table></div>
<p>De aquí aprendemos 2 cosas muy importantes:</p>
<li> Para ejecutar un comando debes terminar su enunciado con un punto y coma (;) y [ENTER]. Puedes escribir en varias lineas. El shell te responderá en cada nueva linea con el símbolo (-&gt;) que significa que aún espera el punto y coma.
<li> Y lejos, lo mejor: Te dice que si de verdad quieres ayuda tipées help contents.
<p>Simplemente escribe help contents.</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/>12<br/>13<br/>14<br/>15<br/>16<br/>17<br/>18<br/>19<br/>20<br/>21<br/>22<br/>23<br/>24<br/>25<br/>26<br/>27<br/>28<br/>29<br/>30<br/>31<br/>32<br/>33<br/>34<br/>35<br/>36<br/>37<br/>38<br/>39<br/>40<br/>41<br/>42<br/>43<br/>44<br/></div></td><td><div class="bash codecolorer" style="white-space:nowrap"><span class="co0"># ayuda en general</span><br/>
mysql<span class="sy0">&gt;</span> <span class="kw3">help</span> contents<br/>
You asked <span class="kw1">for</span> <span class="kw3">help</span> about <span class="kw3">help</span> category: <span class="st0">"Contents"</span><br/>
For <span class="kw2">more</span> information, <span class="kw3">type</span> <span class="st_h">'help &lt;item&gt;'</span>, where <span class="sy0">&lt;</span>item<span class="sy0">&gt;</span> is one of the<br/>
following categories:<br/>
   Account Management<br/>
   Administration<br/>
   Data Definition<br/>
   Data Manipulation<br/>
   Data Types<br/>
   Functions<br/>
   Functions and Modifiers <span class="kw1">for</span> Use with GROUP BY<br/>
   Geographic Features<br/>
   Language Structure<br/>
   Storage Engines<br/>
   Stored Routines<br/>
   Table Maintenance<br/>
   Transactions<br/>
   Triggers<br/>
<br/>
<span class="co0"># ayuda sobre comandos de adminstración</span><br/>
mysql<span class="sy0">&gt;</span> <span class="kw3">help</span> administration<br/>
You asked <span class="kw1">for</span> <span class="kw3">help</span> about <span class="kw3">help</span> category: <span class="st0">"Administration"</span><br/>
For <span class="kw2">more</span> information, <span class="kw3">type</span> <span class="st_h">'help &lt;item&gt;'</span>, where <span class="sy0">&lt;</span>item<span class="sy0">&gt;</span> is one of the<br/>
following topics:<br/>
   DESCRIBE<br/>
   FLUSH QUERY CACHE<br/>
   HELP COMMAND<br/>
   HELP STATEMENT<br/>
<br/>
<span class="co0"># ayuda sobre comando DESCRIBE</span><br/>
mysql<span class="sy0">&gt;</span> <span class="kw3">help</span> describe<br/>
Name: <span class="st_h">'DESCRIBE'</span><br/>
Description:<br/>
Syntax:<br/>
<span class="br0">{</span>DESCRIBE <span class="sy0">|</span> DESC<span class="br0">}</span> tbl_name <span class="br0">[</span>col_name <span class="sy0">|</span> wild<span class="br0">]</span><br/>
<br/>
DESCRIBE provides information about the columns <span class="kw1">in</span> a table. It is a<br/>
shortcut <span class="kw1">for</span> SHOW COLUMNS FROM. As of MySQL 5.0.1, these statements<br/>
also display information <span class="kw1">for</span> views. <span class="br0">(</span>See <span class="br0">[</span>HELP SHOW COLUMNS<span class="br0">]</span>.<span class="br0">)</span><br/>
<br/>
URL: http:<span class="sy0">//</span>dev.mysql.com<span class="sy0">/</span>doc<span class="sy0">/</span>refman<span class="sy0">/</span><span class="nu0">5.0</span><span class="sy0">/</span>en<span class="sy0">/</span>describe.html<br/>
<br/>
mysql<span class="sy0">&gt;</span></div></td></tr></tbody></table></div>
<h2>Creación de una cuenta de usuario para MySQL</h2>
<p>MySQL tiene un subconjunto propio de usuarios y estos deben ser creados explícitamente.</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/></div></td><td><div class="bash codecolorer" style="white-space:nowrap"><span class="co0"># sólo en MySQL 5.0.2+</span><br/>
<span class="co0"># para versiones anteriores usa GRANT</span><br/>
CREATE USER fanquito IDENTIFIED BY <span class="st_h">'mipassword'</span>;<br/>
Query OK, <span class="nu0">0</span> rows affected <span class="br0">(</span><span class="nu0">0.01</span> sec<span class="br0">)</span></div></td></tr></tbody></table></div>
<p>Esto crea una cuenta identificada como fanquito (aqui cuenta y usuario son sinónimos) en localhost, que es el host donde te encuentras ahora mismo, y es lo que la mayor parte de las veces necesitarás. Este nuevo usuario no tiene ningún privilegio, estos se asignan con GRANT. Luego este comando “CREATE USER” puedes servirte para crear una lista de usuarios de los cuales aún no sabes que tareas van a realizar. La forma más realista de crear nuevos usuarios es con GRANT.</p>
<h2>Creación de una cuenta de usuario para MySQL con el comando GRANT</h2>
<p>GRANT permite crear usuarios y asignarle privilegios al mismo tiempo.</p>
<p>A todo esto los privilegios determinan que operaciones puedes realizar en que bases de datos (y sus tablas). Por ejemplo:</p>
<li> SELECT: leer
<li> INSERT: escribir
<li> DELETE: borrar
<li> UPDATE: actualizar
<p>Veamos:</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/></div></td><td><div class="bash codecolorer" style="white-space:nowrap"><span class="co0"># crear el usuario "fanquito2" con password "mipassword"</span><br/>
<span class="co0"># que pueda leer y reescribir registros en todas las tablas de midb</span><br/>
mysql<span class="sy0">&gt;</span> GRANT SELECT, UPDATE, DELETE ON midb.<span class="sy0">*</span> TO fanquito2 IDENTIFIED<br/>
-<span class="sy0">&gt;</span> by <span class="st_h">'mipassword'</span>;<br/>
Query OK, <span class="nu0">0</span> rows affected <span class="br0">(</span><span class="nu0">0.01</span> sec<span class="br0">)</span></div></td></tr></tbody></table></div>
<p>Si el usuario ya existe sólo asigna/reasigna los nuevos privilegios y en este caso no es necesario agregar “IDENTIFIED by ‘mipassword’”.<br/>
Mirando más de cerca el enunciado. “ON midb.*” determina donde será efectivos los privilegios.</p>
<p>Usa:</p>
<li> *.* para todas las bases de datos.
<li> midb..* para todas las tablas de una bases de datos.
</li></li></li></li></li></li></li></li></li></li></li></li>
<p class="nk-meta">Publicado en nomikos.info · recuperado de <a href="https://web.archive.org/web/20100304072344/http://nomikos.info/2009/05/29/uso-de-la-linea-de-comando-para-mysql-tutorial.html">Wayback Machine</a> (página archivada) · <a href="../../2009.html">más posts de 2009</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2009-05-18-encontrar-url-de-radios-dentro-de-paginas-web-usando-wget-y-less/index.html">← Encontrar URL de radios dentro de páginas web usando wget y less</a><a class="next" href="../2009-05-30-uso-del-administrador-de-archivos-midnight-commander-y-gnome-commander-en-linux-tutorial/index.html">Uso del administrador de archivos “midnight-commander” y “gnome-commander” en linux – Tutorial. →</a></nav>
</div>
