---
title: "Actualizando php 5.2 en Centos 5."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a class="on" href="../../2009.html">2009</a><a href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Oct</span><span class="d">1</span><span class="y">2009</span></div><h1 class="nk-title">Actualizando php 5.2 en Centos 5.<small>1 de octubre de 2009 · nomikos.info</small></h1></div>
<div class="nk-story">
<p>Centos 5 viene con php 5.1.6.<br/>
Hay importantes paquetes que necesitan php 5.2+ como por ejemplo phpmyadmin 3.2.2. Encontré un repositorio dedicado a esto.</p>
<p>Haz un nuevo archivo:</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="bash codecolorer"><span class="kw2">vi</span> <span class="sy0">/</span>etc<span class="sy0">/</span>yum.repos.d<span class="sy0">/</span>centos-test.repo</div></td></tr></tbody></table></div>
<p>Agrega estas líneas:</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/></div></td><td><div class="bash codecolorer"><span class="br0">[</span>c5-testing<span class="br0">]</span><br/>
<span class="re2">name</span>=CentOS-<span class="nu0">5</span> Testing<br/>
<span class="re2">baseurl</span>=http:<span class="sy0">//</span>dev.centos.org<span class="sy0">/</span>centos<span class="sy0">/</span><span class="nu0">5</span><span class="sy0">/</span>testing<span class="sy0">/</span><span class="re1">$basearch</span><span class="sy0">/</span><br/>
<span class="re2">enabled</span>=<span class="nu0">0</span><br/>
<span class="re2">gpgcheck</span>=<span class="nu0">1</span><br/>
<span class="re2">gpgkey</span>=http:<span class="sy0">//</span>dev.centos.org<span class="sy0">/</span>centos<span class="sy0">/</span>RPM-GPG-KEY-CentOS-testing</div></td></tr></tbody></table></div>
<p>Ejecuta la actualización con yum</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="bash codecolorer">yum <span class="re5">--enablerepo</span>=c5-testing update php</div></td></tr></tbody></table></div>
<p>Ahora lo tienes…</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/></div></td><td><div class="bash codecolorer">php <span class="re5">-v</span><br/>
PHP 5.2.9 <span class="br0">(</span>cli<span class="br0">)</span> <span class="br0">(</span>built: Jul  <span class="nu0">8</span> <span class="nu0">2009</span> 06:03:<span class="nu0">36</span><span class="br0">)</span><br/>
Copyright <span class="br0">(</span>c<span class="br0">)</span> <span class="nu0">1997</span>-<span class="nu0">2009</span> The PHP Group<br/>
Zend Engine v2.2.0, Copyright <span class="br0">(</span>c<span class="br0">)</span> <span class="nu0">1998</span>-<span class="nu0">2009</span> Zend Technologies</div></td></tr></tbody></table></div>
<p>Aprovecha de actualizar php-mcrypt para tranquilizar a phpmyadmin.</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="bash codecolorer">yum <span class="re5">--enablerepo</span>=c5-testing update php-mcrypt</div></td></tr></tbody></table></div>
<p>Chequea que php-mcrypt sea de la misma version que php (5.2.9 en este caso).</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/></div></td><td><div class="bash codecolorer">rpm <span class="re5">-qa</span> <span class="sy0">|</span> <span class="kw2">grep</span> php-mcrypt<br/>
php-mcrypt-5.2.9-<span class="nu0">2</span>.el5.centos.3</div></td></tr></tbody></table></div>
<p>Ahora las extensiones para php son cargadas desde sus propios archivos .ini ubicados en /etc/php.d</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="bash codecolorer"><span class="kw2">vi</span> <span class="sy0">/</span>etc<span class="sy0">/</span>php.d<span class="sy0">/</span>mcrypt.ini</div></td></tr></tbody></table></div>
<p>Para habilitar mcrypt asegúrate de remover ; en la segunda línea.</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/></div></td><td><div class="bash codecolorer">; Enable mcrypt extension module<br/>
<span class="re2">extension</span>=mcrypt.so</div></td></tr></tbody></table></div>
<p>Reinicia apache</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="bash codecolorer">service httpd restart</div></td></tr></tbody></table></div>
<h2>Actualización 11/Enero/2011</h2>
<p>Recién acabo de de instalar otro servidor LAMP en Centos 5 totalmente en blanco. En este caso y como recomendamos en este post <a href="../2010-05-31-repositorios-centosplus-y-rpmforgedag-en-centos/index.html">Yum y repositorios centosplus y RPMforge/DAG en Centos.</a> debes haber instalado <i>yum-priorities</i>. Entonces, en este caso no olvides darle prioridad alta a este repositorio. O sea <i>/etc/yum.repos.d/centos-test.repo</i> debiera quedar así:</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/></div></td><td><div class="bash codecolorer"><span class="br0">[</span>c5-testing<span class="br0">]</span><br/>
<span class="re2">name</span>=CentOS-<span class="nu0">5</span> Testing<br/>
<span class="re2">baseurl</span>=http:<span class="sy0">//</span>dev.centos.org<span class="sy0">/</span>centos<span class="sy0">/</span><span class="nu0">5</span><span class="sy0">/</span>testing<span class="sy0">/</span><span class="re1">$basearch</span><span class="sy0">/</span><br/>
<span class="re2">enabled</span>=<span class="nu0">0</span><br/>
<span class="re2">gpgcheck</span>=<span class="nu0">1</span><br/>
<span class="re2">gpgkey</span>=http:<span class="sy0">//</span>dev.centos.org<span class="sy0">/</span>centos<span class="sy0">/</span>RPM-GPG-KEY-CentOS-testing<br/>
<span class="re2">priority</span>=<span class="nu0">2</span></div></td></tr></tbody></table></div>


<hr/><p><h2>Posts relacionados:</h2><ol><li><a href="../2010-05-31-repositorios-centosplus-y-rpmforgedag-en-centos/index.html" rel="bookmark" title="Permanent Link: Yum y repositorios centosplus y RPMforge/DAG en Centos.">Yum y repositorios centosplus y RPMforge/DAG en Centos.</a></li>
</ol></p>
<p class="nk-meta">Publicado en nomikos.info · recuperado de <a href="https://web.archive.org/web/20111024151754/http://nomikos.info/2009/10/01/upgrade-php-5-2-en-centos.html">Wayback Machine</a> (página archivada) · <a href="../../2009.html">más posts de 2009</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2009-09-07-un-reconocimiento-a-los-colegas-usuarios-de-apple-si-en-el-fondo-aun-son-computadores-apple/index.html">← Un reconocimiento a los colegas usuarios de Apple. Sí, en el fondo aún son computadores Apple.</a><a class="next" href="../2009-10-23-wordpress-escapa-automaticamente-las-comillas-simples/index.html">Wordpress escapa automáticamente las comillas simples!. →</a></nav>
</div>
