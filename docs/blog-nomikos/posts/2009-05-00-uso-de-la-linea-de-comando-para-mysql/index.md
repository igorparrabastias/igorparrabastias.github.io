---
title: "Uso de la linea de comando para MySQL."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a class="on" href="../../2009.html">2009</a><a href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">May</span><span class="y">2009</span></div><h1 class="nk-title">Uso de la linea de comando para MySQL.<small>mayo de 2009 · nomikos.org</small></h1></div>
<div class="nk-story">
<div class="photodropper"><a href="http://www.flickr.com/photos/30647744@N00/4344183950/" target="_blank" title="MySQL database monitor"><img alt="MySQL database monitor" border="0" loading="lazy" src="img/ext-bebc5e9a37fb.jpg"/></a><br/><small><a href="http://creativecommons.org/licenses/by-sa/2.0/" target="_blank" title="Attribution-ShareAlike License"></a> <a href="http://www.photodropper.com/photos/" target="_blank">photo</a> credit: <a href="http://www.flickr.com/photos/30647744@N00/4344183950/" target="_blank" title="dmuth">dmuth</a></small></div>
<p>Esto es un tutorial introductorio (bastante bueno me permito decir). Si quieres una excelente lista de consulta rápida de comandos <a href="http://www.pantz.org/software/mysql/mysqlcommands.html" target="_blank">http://www.pantz.org/software/mysql/mysqlcommands.html</a></p>
<p><br style="clear:both"/></p>
<p>MySQL dispone de una interface/shell llamada mysql. Con ella podrás interactuar en forma rápida con tus bases de datos, especialmente si accades a un servidor remoto, como es el caso de servidores web.</p>
<p>Tiene capacidades readline lo que fundamentalmente te permite recorrer el historial de entradas/comandos usando las teclas de cursor (arriba y abajo) y autocompletación usando [TAB].</p>
<p>En adelante suponemos:</p>
<li> fanquito: nombre de usuario.</li>
<li> mibd: nombre de una base de datos.</li>
<li> mipassword: tu password de acceso a MySQL (Esta password no es necesariamente la misma de la de tu cuenta de usuario).</li>
<li> Las mayúsculas no son obligatorias aunque son muy usadas para mayor claridad como ya verás.</li>
<h2>Acceso a la linea de comando</h2>
<p>Simplemente escribe mysql.</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/></div></td><td><div class="bash codecolorer">$ mysql <span class="br0">[</span>ENTER<span class="br0">]</span><br/>
Welcome to the MySQL monitor.  Commands end with ; or g.<br/>
Your MySQL connection <span class="kw2">id</span> is <span class="nu0">22</span><br/>
Server version: 5.0.75-log Source distribution<br/>
<br/>
Type <span class="st_h">'help;'</span> or <span class="st_h">'h'</span> <span class="kw1">for</span> help. Type <span class="st_h">'c'</span> to <span class="kw2">clear</span> the buffer.<br/>
<br/>
mysql<span class="sy0">&gt;</span></div></td></tr></tbody></table></div>
<p>Asi es, tu prompt es ahora mysql&gt;. Y como muy amigablemente te recibe es con un: Tipée help si necesita ayuda.</p>
<h2>Super valiosa ayuda para usar la linea de comando</h2>
<p>Simplemente escribe help.</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/>12<br/>13<br/>14<br/>15<br/>16<br/>17<br/>18<br/>19<br/></div></td><td><div class="bash codecolorer">mysql<span class="sy0">&gt;</span> <span class="kw3">help</span><br/>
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
?         <span class="br0">(</span>?<span class="br0">)</span> Synonym <span class="kw1">for</span> <span class="st_h">'help'</span>.<br/>
<span class="kw2">clear</span>     <span class="br0">(</span>c<span class="br0">)</span> Clear command.<br/>
connect   <span class="br0">(</span>r<span class="br0">)</span> Reconnect to the server. Optional arguments are db<span class="sy0">/</span>host.<br/>
... <span class="br0">(</span>varios comandos<span class="br0">)</span> ...<br/>
<br/>
For server side <span class="kw3">help</span>, <span class="kw3">type</span> <span class="st_h">'help contents'</span><br/>
<br/>
mysql<span class="sy0">&gt;</span></div></td></tr></tbody></table></div>
<p>De aquí aprendemos 2 cosas muy importantes:</p>
<li> Para ejecutar un comando debes terminar su enunciado con un punto y coma (;) y [ENTER]. Puedes escribir en varias lineas. El shell te responderá en cada nueva linea con el símbolo (-&gt;) que significa que aún espera el punto y coma.</li>
<li> Y lejos, lo mejor: Te dice que si de verdad quieres ayuda tipées help contents.</li>
<p>Simplemente escribe help contents.</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/>12<br/>13<br/>14<br/>15<br/>16<br/>17<br/>18<br/>19<br/>20<br/>21<br/>22<br/>23<br/>24<br/>25<br/>26<br/>27<br/>28<br/>29<br/>30<br/>31<br/>32<br/>33<br/>34<br/>35<br/>36<br/>37<br/>38<br/>39<br/>40<br/>41<br/>42<br/>43<br/>44<br/></div></td><td><div class="bash codecolorer"><span class="co0"># ayuda en general</span><br/>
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
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/></div></td><td><div class="bash codecolorer"><span class="co0"># sólo en MySQL 5.0.2+</span><br/>
<span class="co0"># para versiones anteriores usa GRANT</span><br/>
CREATE USER fanquito IDENTIFIED BY <span class="st_h">'mipassword'</span>;<br/>
Query OK, <span class="nu0">0</span> rows affected <span class="br0">(</span><span class="nu0">0.01</span> sec<span class="br0">)</span></div></td></tr></tbody></table></div>
<p>Esto crea una cuenta identificada como fanquito (aqui cuenta y usuario son sinónimos) en localhost, que es el host donde te encuentras ahora mismo, y es lo que la mayor parte de las veces necesitarás. Este nuevo usuario no tiene ningún privilegio, estos se asignan con GRANT. Luego este comando “CREATE USER” puedes servirte para crear una lista de usuarios de los cuales aún no sabes que tareas van a realizar. La forma más realista de crear nuevos usuarios es con GRANT.</p>
<h2>Creación de una cuenta de usuario para MySQL con el comando GRANT</h2>
<p>GRANT permite crear usuarios y asignarle privilegios al mismo tiempo.</p>
<p>A todo esto los privilegios determinan que operaciones puedes realizar en que bases de datos (y sus tablas). Por ejemplo:</p>
<li> SELECT: leer.</li>
<li> INSERT: escribir.</li>
<li> DELETE: borrar.</li>
<li> UPDATE: actualizar.</li>
<p>Veamos:</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/></div></td><td><div class="bash codecolorer"><span class="co0"># crear el usuario "fanquito2" con password "mipassword"</span><br/>
<span class="co0"># que pueda leer y reescribir registros en todas las tablas de midb</span><br/>
mysql<span class="sy0">&gt;</span> GRANT SELECT, UPDATE, DELETE ON midb.<span class="sy0">*</span> TO fanquito2 IDENTIFIED<br/>
-<span class="sy0">&gt;</span> by <span class="st_h">'mipassword'</span>;<br/>
Query OK, <span class="nu0">0</span> rows affected <span class="br0">(</span><span class="nu0">0.01</span> sec<span class="br0">)</span></div></td></tr></tbody></table></div>
<p>Si el usuario ya existe sólo asigna/reasigna los nuevos privilegios y en este caso no es necesario agregar “IDENTIFIED by ‘mipassword’”.<br/>
Mirando más de cerca el enunciado. “ON midb.*” determina donde será efectivos los privilegios.</p>
<p>Usa:</p>
<li> *.* para todas las bases de datos.</li>
<li> midb.mitabla para especificar sólo cierta tabla.</li>
<p>Si un usuario ha metido la pata, como por ejemplo, borrando todos los registros de una tabla de acceso colectivo (shú) le puedes dar una buena patada así:</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/></div></td><td><div class="bash codecolorer"><span class="co0"># revocar todos los privilegios en toda la base de datos</span><br/>
<span class="co0"># para el usuario fanquito2</span><br/>
mysql<span class="sy0">&gt;</span> REVOKE <span class="sy0">*</span> ON rac.<span class="sy0">*</span> FROM fanquito2;<br/>
Query OK, <span class="nu0">0</span> rows affected <span class="br0">(</span><span class="nu0">0.01</span> sec<span class="br0">)</span></div></td></tr></tbody></table></div>
<p>Si sólo quieres quitarle la posibilidad de seguir cambiando el estado de la base de datos:</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/>12<br/>13<br/>14<br/></div></td><td><div class="bash codecolorer"><span class="co0"># averiguar que privilegios tiene el manos de hacha</span><br/>
mysql<span class="sy0">&gt;</span> SHOW GRANTS FOR fanquito2;<br/>
+----------------------------------------------------------------------+<br/>
<span class="sy0">|</span> Grants <span class="kw1">for</span> fanquito2<span class="sy0">@%</span>                                               <span class="sy0">|</span><br/>
+----------------------------------------------------------------------+<br/>
<span class="sy0">|</span> GRANT USAGE ON <span class="sy0">*</span>.<span class="sy0">*</span> TO <span class="st_h">'fanquito2'</span><span class="sy0">@</span><span class="st_h">'%'</span> IDENTIFIED BY PASSWORD <span class="st_h">'*CEE8'</span> <span class="sy0">|</span><br/>
<span class="sy0">|</span> GRANT SELECT, UPDATE, DELETE ON <span class="sy0">`</span>midb<span class="sy0">`</span>.<span class="sy0">*</span> TO <span class="st_h">'fanquito2'</span><span class="sy0">@</span><span class="st_h">'%'</span>          <span class="sy0">|</span><br/>
+----------------------------------------------------------------------+<br/>
<span class="nu0">3</span> rows <span class="kw1">in</span> <span class="kw1">set</span> <span class="br0">(</span><span class="nu0">0.00</span> sec<span class="br0">)</span><br/>
<br/>
<span class="co0"># revocar privilegios de escritura</span><br/>
<span class="co0"># para el usuario fanquito2</span><br/>
mysql<span class="sy0">&gt;</span> REVOKE UPDATE, DELETE ON rac.<span class="sy0">*</span> FROM fanquito2;<br/>
Query OK, <span class="nu0">0</span> rows affected <span class="br0">(</span><span class="nu0">0.00</span> sec<span class="br0">)</span></div></td></tr></tbody></table></div>
<p>Muy bien. Con eso debiera dejar de dar problemas el susodicho. Ahora si que si se trataba de la tabla con los datos de lo me debes:</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/></div></td><td><div class="bash codecolorer"><span class="co0"># borrar cuenta/usuario fanquito2</span><br/>
mysql<span class="sy0">&gt;</span> DROP USER fanquito2;<br/>
Query OK, <span class="nu0">0</span> rows affected <span class="br0">(</span><span class="nu0">0.01</span> sec<span class="br0">)</span></div></td></tr></tbody></table></div>
<h2>Datos comunes en scripts PHP referentes a bases de datos</h2>
<p>El script necesita saber tus datos de usuario en la base de datos para poder acceder en tu nombre. Generalmente se definen en una manera parecida a esta:</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/></div></td><td><div class="bash codecolorer">define<span class="br0">(</span><span class="st_h">'DB_TYPE'</span>, <span class="st_h">'mysql'</span><span class="br0">)</span>;<br/>
define<span class="br0">(</span><span class="st_h">'DB_NAME'</span>, <span class="st_h">'midb'</span><span class="br0">)</span>;<br/>
<span class="co0"># en el mismo servidor</span><br/>
define<span class="br0">(</span><span class="st_h">'DB_HOST'</span>, <span class="st_h">'localhost'</span><span class="br0">)</span>;<br/>
<span class="co0"># en la base de datos sudb un servidor remoto</span><br/>
define<span class="br0">(</span><span class="st_h">'DB_HOST'</span>, <span class="st_h">'sudb.servidorremoto.com'</span><span class="br0">)</span>;<br/>
define<span class="br0">(</span><span class="st_h">'DB_USER'</span>, <span class="st_h">'fanquito'</span><span class="br0">)</span>;<br/>
define<span class="br0">(</span><span class="st_h">'DB_PASS'</span>, <span class="st_h">'mipassword'</span><span class="br0">)</span>;</div></td></tr></tbody></table></div>
<p>La palabra reservada “define” es propia de PHP y asigna contantes. Estas a diferencia de las variables son superglobales o sea pueden ser accedidas desde cualquier función/clase (y no pueden ser redefinidas posteriormente).</p>
<h2>Importación y exportación de tablas y bases de datos</h2>
<p>Para empezar (que ingenuo fuí), una ventaja insuperable y que yo comúnmente aprovecho, por sobre una interface web como phpmyadmin, es la velocidad con que puedes importar y exportar tablas y bases de datos enteras.</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/></div></td><td><div class="bash codecolorer"><span class="co0"># importar archivo sql</span><br/>
<span class="co0"># no importa la extension sql. sólo debe ser un archivo de texto</span><br/>
<span class="co0"># con instrucciones entendibles por MySQL</span><br/>
mysql <span class="re5">-uroot</span> <span class="re5">-pmipassword</span> mibd <span class="sy0">&lt;</span> tubd.sql<br/>
<br/>
<span class="co0"># exportar base de datos entera a archivo sql</span><br/>
<span class="co0"># sabiamente agregamos .sql pero no es necesario</span><br/>
mysqldump <span class="re5">-u</span> root <span class="re5">-pmipassword</span> mibd <span class="sy0">&gt;</span> midb.sql<br/>
<br/>
<span class="co0"># exportar sólo una tabla</span><br/>
mysqldump <span class="re5">-uroot</span> <span class="re5">-p</span> mibd mitabla<span class="sy0">&gt;</span> mitabla.sql</div></td></tr></tbody></table></div>
<p>Fíjate que en el ultimo comando no escribimos la password, sólo “-p”. Esto es muy bueno si quieres mantener oculta tu password, tanto de ojos sobre tu hombro (como cuando aparecen sólo asteriscos en una página web) como de los logs del servidor.</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/></div></td><td><div class="bash codecolorer"><span class="co0"># usando la opción -p podrás ingresar tu password en una manera segura</span><br/>
$ mysqldump <span class="re5">-uroot</span> <span class="re5">-p</span> mibd mitabla<span class="sy0">&gt;</span> mitabla.sql<br/>
Enter password:</div></td></tr></tbody></table></div>
<p>Personalmente creo que en un ambiente distendido de trabajo como por ejemplo, el manejo normal de tu blog, es lícito escribir tu password en la linea de comando para posteriormente usar history y ejecutar comandos rápidamente. Depende de tí.</p>
<h2>Comandos muy usados para consultar tus tablas</h2>
<p>Vuelvo a decir que esta es la manera ideal de trabajar si quieres terminar antes de las 5 de la tarde para alcanzar a tomarte una cerveza antes de que llegue la noche.</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/>12<br/>13<br/>14<br/>15<br/>16<br/>17<br/>18<br/>19<br/>20<br/>21<br/>22<br/>23<br/>24<br/>25<br/>26<br/>27<br/>28<br/>29<br/>30<br/>31<br/>32<br/>33<br/>34<br/>35<br/>36<br/>37<br/>38<br/>39<br/>40<br/>41<br/>42<br/>43<br/>44<br/>45<br/>46<br/>47<br/>48<br/>49<br/>50<br/>51<br/>52<br/>53<br/>54<br/>55<br/>56<br/>57<br/>58<br/>59<br/>60<br/>61<br/>62<br/>63<br/>64<br/>65<br/>66<br/>67<br/>68<br/>69<br/></div></td><td><div class="bash codecolorer"><span class="co0"># mostrar todas las bases de datos</span><br/>
mysql<span class="sy0">&gt;</span> show databases;<br/>
+--------------------+<br/>
<span class="sy0">|</span> Database           <span class="sy0">|</span><br/>
+--------------------+<br/>
<span class="sy0">|</span> information_schema <span class="sy0">|</span><br/>
<span class="sy0">|</span> mysql              <span class="sy0">|</span><br/>
<span class="sy0">|</span> mibd               <span class="sy0">|</span><br/>
+--------------------+<br/>
<span class="nu0">4</span> rows <span class="kw1">in</span> <span class="kw1">set</span> <span class="br0">(</span><span class="nu0">0.00</span> sec<span class="br0">)</span><br/>
<br/>
<span class="co0"># trabajar con una en particular</span><br/>
mysql<span class="sy0">&gt;</span> use mibd;<br/>
Reading table information <span class="kw1">for</span> completion of table and column names<br/>
You can turn off this feature to get a quicker startup with <span class="re5">-A</span><br/>
<br/>
Database changed<br/>
<br/>
<span class="co0"># mostrar sus tablas</span><br/>
mysql<span class="sy0">&gt;</span> show tables;<br/>
+---------------------------------------------+<br/>
<span class="sy0">|</span> Tables_in_rac                               <span class="sy0">|</span><br/>
+---------------------------------------------+<br/>
<span class="sy0">|</span> data_control                        <span class="sy0">|</span><br/>
<span class="sy0">|</span> data_record1                        <span class="sy0">|</span><br/>
<span class="sy0">|</span> data_record2                        <span class="sy0">|</span><br/>
<span class="sy0">|</span> data_source                         <span class="sy0">|</span><br/>
<span class="sy0">|</span> data_status_autotrader_control      <span class="sy0">|</span><br/>
<span class="sy0">|</span> data_status_ebay_control            <span class="sy0">|</span><br/>
<span class="sy0">|</span> data_status_exchangeandmart_control <span class="sy0">|</span><br/>
<span class="sy0">|</span> data_status_fish4_control           <span class="sy0">|</span><br/>
+---------------------------------------------+<br/>
<span class="nu0">8</span> rows <span class="kw1">in</span> <span class="kw1">set</span> <span class="br0">(</span><span class="nu0">0.00</span> sec<span class="br0">)</span><br/>
<br/>
<span class="co0"># mostrar estructura de una tabla en particular</span><br/>
mysql<span class="sy0">&gt;</span> describe data_control;<br/>
+--------------+-------------+------+-----+---------+----------------+<br/>
<span class="sy0">|</span> Field        <span class="sy0">|</span> Type        <span class="sy0">|</span> Null <span class="sy0">|</span> Key <span class="sy0">|</span> Default <span class="sy0">|</span> Extra          <span class="sy0">|</span><br/>
+--------------+-------------+------+-----+---------+----------------+<br/>
<span class="sy0">|</span> <span class="kw2">id</span>           <span class="sy0">|</span> int<span class="br0">(</span><span class="nu0">11</span><span class="br0">)</span>     <span class="sy0">|</span> NO   <span class="sy0">|</span> PRI <span class="sy0">|</span> NULL    <span class="sy0">|</span> auto_increment <span class="sy0">|</span><br/>
<span class="sy0">|</span> shedule_on   <span class="sy0">|</span> tinyint<span class="br0">(</span><span class="nu0">1</span><span class="br0">)</span>  <span class="sy0">|</span> NO   <span class="sy0">|</span>     <span class="sy0">|</span> <span class="nu0">0</span>       <span class="sy0">|</span>                <span class="sy0">|</span><br/>
<span class="sy0">|</span> admin        <span class="sy0">|</span> varchar<span class="br0">(</span><span class="nu0">20</span><span class="br0">)</span> <span class="sy0">|</span> NO   <span class="sy0">|</span>     <span class="sy0">|</span>         <span class="sy0">|</span>                <span class="sy0">|</span><br/>
<span class="sy0">|</span> password     <span class="sy0">|</span> varchar<span class="br0">(</span><span class="nu0">32</span><span class="br0">)</span> <span class="sy0">|</span> NO   <span class="sy0">|</span>     <span class="sy0">|</span>         <span class="sy0">|</span>                <span class="sy0">|</span><br/>
<span class="sy0">|</span> data         <span class="sy0">|</span> tinyint<span class="br0">(</span><span class="nu0">1</span><span class="br0">)</span>  <span class="sy0">|</span> NO   <span class="sy0">|</span>     <span class="sy0">|</span> <span class="nu0">1</span>       <span class="sy0">|</span>                <span class="sy0">|</span><br/>
+--------------+-------------+------+-----+---------+----------------+<br/>
<span class="nu0">5</span> rows <span class="kw1">in</span> <span class="kw1">set</span> <span class="br0">(</span><span class="nu0">0.02</span> sec<span class="br0">)</span><br/>
<br/>
<span class="co0"># en una tabla de autos (170000 aprox.) con varias</span><br/>
<span class="co0"># características (columnas)</span><br/>
<span class="co0"># quiero saber cuantos hay de cada uno (columna marca)</span><br/>
mysql<span class="sy0">&gt;</span> <span class="kw1">select</span> distinct<span class="br0">(</span>marca<span class="br0">)</span>,count<span class="br0">(</span><span class="kw2">id</span><span class="br0">)</span> <span class="kw2">as</span> c from data_record1 group by<br/>
-<span class="sy0">&gt;</span> marca order by c desc;<br/>
+---------------+-------+<br/>
<span class="sy0">|</span> marca         <span class="sy0">|</span> c     <span class="sy0">|</span><br/>
+---------------+-------+<br/>
<span class="sy0">|</span> VAUXHALL      <span class="sy0">|</span> <span class="nu0">32514</span> <span class="sy0">|</span><br/>
<span class="sy0">|</span> RENAULT       <span class="sy0">|</span> <span class="nu0">30945</span> <span class="sy0">|</span><br/>
<span class="sy0">|</span> PEUGEOT       <span class="sy0">|</span> <span class="nu0">29008</span> <span class="sy0">|</span><br/>
<span class="sy0">|</span> MERCEDES-BENZ <span class="sy0">|</span> <span class="nu0">22985</span> <span class="sy0">|</span><br/>
<span class="sy0">|</span> CITROEN       <span class="sy0">|</span> <span class="nu0">21015</span> <span class="sy0">|</span><br/>
<span class="sy0">|</span> TOYOTA        <span class="sy0">|</span> <span class="nu0">17921</span> <span class="sy0">|</span><br/>
<span class="sy0">|</span> FIAT          <span class="sy0">|</span> <span class="nu0">16676</span> <span class="sy0">|</span><br/>
... etc ...<br/>
+---------------+-------+<br/>
<span class="nu0">100</span> rows <span class="kw1">in</span> <span class="kw1">set</span> <span class="br0">(</span><span class="nu0">4.39</span> sec<span class="br0">)</span><br/>
<br/>
<span class="co0"># borrar todos los que no indican año</span><br/>
mysql<span class="sy0">&gt;</span> delete from data_record1 where <span class="re2">year</span>=<span class="st_h">''</span>;<br/>
Query OK, <span class="nu0">0</span> rows affected <span class="br0">(</span><span class="nu0">0.11</span> sec<span class="br0">)</span></div></td></tr></tbody></table></div>
<h2>Definir password de root</h2>
<p>Aclaremos que este root se refiere al usuario root del conjunto de usuarios de MySQL y no del sistema operativo. Son distintos. Cuando se instala MySQL viene el usuario root predefinido y sin password.</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/></div></td><td><div class="bash codecolorer"><span class="co0"># definir una password para root</span><br/>
<span class="co0"># primero seleccionamos la bases de datos "mysql"</span><br/>
<span class="co0"># esta es parte de MySQL y siempre existe</span><br/>
mysql<span class="sy0">&gt;</span> USE mysql;<br/>
<br/>
mysql<span class="sy0">&gt;</span> UPDATE user SET <span class="re2">password</span>=PASSWORD<span class="br0">(</span><span class="st0">"mipassword"</span><span class="br0">)</span> WHERE <span class="re2">user</span>=<span class="st0">"root"</span>;<br/>
<br/>
<span class="co0"># recargar cache interno de MySQL</span><br/>
mysql<span class="sy0">&gt;</span> FLUSH PRIVILEGES;</div></td></tr></tbody></table></div>
<h2>Recuperar password de root</h2>
<p>Sin comentarios.<br/>
Para esto debes ser root en el sistema operativo de tal manera que puedas reiniciar el demonio mysqld.</p>
<p>Te daré los pasos calcados. Haz lo mismo que yo nena.</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/>12<br/>13<br/>14<br/>15<br/>16<br/>17<br/>18<br/>19<br/>20<br/>21<br/>22<br/>23<br/>24<br/>25<br/>26<br/>27<br/>28<br/>29<br/>30<br/>31<br/>32<br/>33<br/>34<br/>35<br/>36<br/>37<br/>38<br/>39<br/>40<br/></div></td><td><div class="bash codecolorer">mysql<span class="sy0">&gt;</span> cabeza de pollo de nuevo olvidaste tu password <span class="sy0">&gt;</span>:<span class="br0">(</span><br/>
<br/>
<span class="co0"># asumir privilegios de root</span><br/>
<span class="kw2">su</span><span class="br0">[</span>ENTER<span class="br0">]</span><br/>
password:<br/>
<br/>
<span class="co0"># parar mysld</span><br/>
$ service stop mysqld<br/>
Stopping the mysqld service<br/>
<br/>
<span class="co0"># iniciar mysqld sin cargar tabla de privilegios</span><br/>
$ mysqld_safe <span class="re5">--skip-grant-tables</span> <span class="sy0">&amp;</span><br/>
Starting mysqld daemon with databases from <span class="sy0">/</span>var<span class="sy0">/</span>lib<span class="sy0">/</span>mysql<br/>
<br/>
$ mysql <span class="re5">-uroot</span><br/>
ERROR <span class="nu0">2002</span> <span class="br0">(</span>HY000<span class="br0">)</span>: Can<span class="st_h">'t connect to local MySQL server through<br/>
socket '</span><span class="sy0">/</span>var<span class="sy0">/</span>run<span class="sy0">/</span>mysql<span class="sy0">/</span>mysql.sock<span class="st_h">' (2)<br/>
<br/>
# si, no es na'</span> <span class="kw2">as</span>í<br/>
<span class="co0"># dijo clarito: Starting mysqld daemon with databases from /var/lib/mysql</span><br/>
<br/>
$ <span class="kw3">cd</span> <span class="sy0">/</span>var<span class="sy0">/</span>lib<span class="sy0">/</span>mysql<span class="sy0">/</span><br/>
$ mysql <span class="re5">-uroot</span><br/>
Welcome to the MySQL monitor.  Commands end with ; or g.<br/>
Your MySQL connection <span class="kw2">id</span> is <span class="nu0">1</span><br/>
Server version: 5.0.75-log Source distribution<br/>
<br/>
Type <span class="st_h">'help;'</span> or <span class="st_h">'h'</span> <span class="kw1">for</span> help. Type <span class="st_h">'c'</span> to <span class="kw2">clear</span> the buffer.<br/>
<br/>
<span class="co0"># reasignar password para root</span><br/>
mysql<span class="sy0">&gt;</span> UPDATE user SET <span class="re2">password</span>=PASSWORD<span class="br0">(</span><span class="st0">"mipassword"</span><span class="br0">)</span> WHERE <span class="re2">user</span>=<span class="st0">"root"</span>;<br/>
Query OK, <span class="nu0">3</span> rows affected <span class="br0">(</span><span class="nu0">0.01</span> sec<span class="br0">)</span><br/>
Rows matched: <span class="nu0">3</span>  Changed: <span class="nu0">3</span>  Warnings: <span class="nu0">0</span><br/>
<br/>
<span class="co0"># abandonar la linea de comando</span><br/>
mysql<span class="sy0">&gt;</span> <span class="kw3">exit</span><br/>
<br/>
<span class="co0"># reiniciar mysqld</span><br/>
<span class="br0">[</span><span class="nu0">17</span>:<span class="nu0">47</span>:<span class="nu0">40</span> root<span class="sy0">@</span>zenwalk<span class="br0">]</span>$ service restart mysqld<br/>
Restarting the mysqld service</div></td></tr></tbody></table></div>
<p>Muy bien, me he alargado bastante en esto que sólo iba a ser una entrentención mañanera antes de trabajar de veras. Así que ponte con unos comentarios tú también, vale, colega?</p>
<p>No related posts.</p>
<p class="nk-meta">Publicado en nomikos.org · recuperado de <a href="https://web.archive.org/web/20140627034901/http://nomikos.org/2009/05/uso-de-la-linea-de-comando-para-mysql/">Wayback Machine</a> (página archivada) · <a href="../../2009.html">más posts de 2009</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2009-04-30-desvarios-de-un-bloguito/index.html">← Desvarios de un bloguito</a><a class="next" href="../2009-05-16-autocompletacion-en-vim/index.html">Autocompletación en vim →</a></nav>
</div>
