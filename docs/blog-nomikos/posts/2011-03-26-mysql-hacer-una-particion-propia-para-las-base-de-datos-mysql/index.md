---
title: "MySQL: Hacer una partición propia para las base de datos MySQL."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a href="../../2010.html">2010</a><a class="on" href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Mar</span><span class="d">26</span><span class="y">2011</span></div><h1 class="nk-title">MySQL: Hacer una partición propia para las base de datos MySQL.<small>26 de marzo de 2011 · nomikos.info</small></h1></div>
<div class="nk-story">
<p>Razones para esto puede haber muchas. Y tu tendrás la tuya si estas aquí. La mía la evidencio en <a href="http://stackoverflow.com/questions/5421922/own-partition-for-database-data">http://stackoverflow.com/questions/5421922/own-partition-for-database-data</a>.</p>
<p>Así que manos a la obra. Esto es para un servidor local con ubuntu. En Centos/RHEL la ubicación de los archivos puede variar y en vez de preocuparte de <em><a href="http://es.wikipedia.org/wiki/AppArmor">apparmor</a></em> debes revisar <em>selinux</em>.<span id="more-2299"></span></p>
<h2>Particionar</h2>
<p>Dedemos empezar haciendo una nueva partición ayudándonos con gparted sin olvidar modificar /<em>etc/fstab</em>. <a href="../2009-06-15-modificacion-de-particiones-con-gparted-en-linux-tutorial/index.html">Para esto sigue mi tutorial aquí</a>. En mi caso hice y monté la nueva partición en /mnt/db.</p>
<h2>Ahora trasladamos las bases datos</h2>
<p></p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/></div></td><td><div class="bash codecolorer"><span class="co0"># parar mysql</span><br/>
service mysql stop<br/>
<br/>
<span class="co0"># respaldar directorio de la base de datos</span><br/>
<span class="kw2">mv</span> <span class="sy0">/</span>var<span class="sy0">/</span>lib<span class="sy0">/</span>mysql<span class="br0">{</span>,.bak<span class="br0">}</span><br/>
<br/>
<span class="co0"># copiar directorio de la base de datos a la nueva partición</span><br/>
<span class="kw2">cp</span> <span class="re5">-r</span> <span class="sy0">/</span>var<span class="sy0">/</span>lib<span class="sy0">/</span>mysql<span class="sy0">/*</span> <span class="sy0">/</span>mnt<span class="sy0">/</span>db<span class="sy0">/</span></div></td></tr></tbody></table></div>
<h2>Modificamos /etc/mysql/my.cnf (archivo de configuración de mysql)</h2>
<p></p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/></div></td><td><div class="bash codecolorer"><span class="kw2">vi</span> <span class="sy0">/</span>etc<span class="sy0">/</span>mysql<span class="sy0">/</span>my.cnf <br/>
<span class="co0"># comentamos datadir original</span><br/>
<span class="co0"># datadir                = /var/lib/mysql</span><br/>
<span class="co0"># y agregamos el nuevo directorio</span><br/>
datadir         = <span class="sy0">/</span>mnt<span class="sy0">/</span>db</div></td></tr></tbody></table></div>
<h2>Damos los permisos adecuados</h2>
<p></p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="bash codecolorer"><span class="kw2">chown</span> <span class="re5">-R</span> mysql:mysql <span class="sy0">/</span>mnt<span class="sy0">/</span>db<span class="sy0">/</span></div></td></tr></tbody></table></div>
<h2>Actualizamos <em>apparmor</em> (un módulo de seguridad del kernel)</h2>
<p></p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/></div></td><td><div class="bash codecolorer"><span class="kw2">vi</span> <span class="sy0">/</span>etc<span class="sy0">/</span>apparmor.d<span class="sy0">/</span>usr.sbin.mysqld<br/>
<span class="co0"># comentamos configuracion original</span><br/>
<span class="co0">#  /var/lib/mysql/ r,</span><br/>
<span class="co0">#  /var/lib/mysql/** rwk,</span><br/>
<span class="co0"># y agregamos el nuevo directorio</span><br/>
  <span class="sy0">/</span>mnt<span class="sy0">/</span>db<span class="sy0">/</span> r,<br/>
  <span class="sy0">/</span>mnt<span class="sy0">/</span>db<span class="sy0">/**</span> rwk,<br/>
<br/>
<span class="co0"># reiniciar apparmor</span><br/>
<span class="sy0">/</span>etc<span class="sy0">/</span>init.d<span class="sy0">/</span>apparmor restart</div></td></tr></tbody></table></div>
<h2>Cruzar los dedos</h2>
<p></p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="bash codecolorer">service mysqld restart</div></td></tr></tbody></table></div>


<hr/><p><h2>Posts relacionados:</h2><ol><li><a href="../2010-11-27-mysql-registro-de-consultas-a-la-base-de-datos/index.html" rel="bookmark" title="Permanent Link: MySQL: registro de consultas a la base de datos.">MySQL: registro de consultas a la base de datos.</a></li>
<li><a href="../2010-12-01-mysql-registro-de-consultas-a-la-base-de-datos-continuacion/index.html" rel="bookmark" title="Permanent Link: MySQL: registro de consultas a la base de datos –continuación.">MySQL: registro de consultas a la base de datos –continuación.</a></li>


<li><a href="../2011-07-05-mysql-solucion-a-error-error-number-1062-duplicate-entry/index.html" rel="bookmark" title="Permanent Link: MySQL: Solución a error: Error Number: 1062 Duplicate entry…">MySQL: Solución a error: Error Number: 1062 Duplicate entry…</a></li>
</ol></p>
<p class="nk-meta">Publicado en nomikos.info · recuperado de <a href="https://web.archive.org/web/20110806201853/http://nomikos.info/2011/03/26/mysql-hacer-una-particion-propia-para-las-base-de-datos-mysql.html">Wayback Machine</a> (página archivada) · <a href="../../2011.html">más posts de 2011</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2011-03-26-bash-expansion-de-llaves/index.html">← Bash: Expansión de llaves.</a><a class="next" href="../2011-03-29-kde4-desactivar-sonidos-del-sistema-de-notificacion/index.html">KDE4+: Desactivar sonidos del sistema (de notificación). →</a></nav>
</div>
