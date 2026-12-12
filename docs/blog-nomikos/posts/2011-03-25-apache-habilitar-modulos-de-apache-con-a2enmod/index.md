---
title: "Apache: Habilitar módulos de apache con a2enmod."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a href="../../2010.html">2010</a><a class="on" href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Mar</span><span class="d">25</span><span class="y">2011</span></div><h1 class="nk-title">Apache: Habilitar módulos de apache con a2enmod.<small>25 de marzo de 2011 · nomikos.info</small></h1></div>
<div class="nk-story">
<p>El ejemplo por excelencia es habilitar <em>rewrite</em> para reescribir URLs. De nuevo ubuntu (y debian) facilita estas tareas para tu servidor local de trabajo.</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/></div></td><td><div class="bash codecolorer">$ <span class="kw2">sudo</span> a2enmod rewrite<br/>
Enabling module rewrite.<br/>
Run <span class="st_h">'/etc/init.d/apache2 restart'</span> to activate new configuration<span class="sy0">!</span><br/>
<br/>
$ <span class="kw2">sudo</span> service apache2 restart<br/>
 <span class="sy0">*</span> Restarting web server apache2</div></td></tr></tbody></table></div>
<p>Este comando viene con apache2 para ubuntu/debian. Si no está, debes instalar apache2.2-common (gracias por el tip a OzX en <a href="http://foro.undersecurity.net/read.php?28,3418">http://foro.undersecurity.net</a>):<span id="more-2286"></span></p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="bash codecolorer"><span class="kw2">apt-get</span> <span class="kw2">install</span> apache2.2-common</div></td></tr></tbody></table></div>
<h2>Centos/RHEL</h2>
<p>En Centos/RHEL esto no es difícil tampoco, debes editar <em>/etc/httpd/conf/httpd.conf</em> y buscar:</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="bash codecolorer">LoadModule rewrite_module modules<span class="sy0">/</span>mod_rewrite.so</div></td></tr></tbody></table></div>
<p>y asegurarte que no está comentado (un ; al comienzo) y luego reiniciar apache:</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="bash codecolorer"><span class="kw2">sudo</span> service httpd restart</div></td></tr></tbody></table></div>


<hr/><p><h2>Posts relacionados:</h2><ol><li><a href="../2010-12-29-imagick-instalacion-en-ubuntu/index.html" rel="bookmark" title="Permanent Link: Imagick: Instalación en Ubuntu.">Imagick: Instalación en Ubuntu.</a></li>
<li><a href="../2011-03-25-lamp-instalar-linux-apache-mysql-y-php-con-un-solo-comando-en-ubuntu/index.html" rel="bookmark" title="Permanent Link: LAMP: Instalar Linux, Apache, MySQL y PHP con un sólo comando en Ubuntu.">LAMP: Instalar Linux, Apache, MySQL y PHP con un sólo comando en Ubuntu.</a></li>
<li><a href="../2009-10-01-upgrade-php-5-2-en-centos/index.html" rel="bookmark" title="Permanent Link: Actualizando php 5.2 en Centos 5.">Actualizando php 5.2 en Centos 5.</a></li>
<li><a href="../2011-03-26-mysql-hacer-una-particion-propia-para-las-base-de-datos-mysql/index.html" rel="bookmark" title="Permanent Link: MySQL: Hacer una partición propia para las base de datos MySQL.">MySQL: Hacer una partición propia para las base de datos MySQL.</a></li>
<li><a href="../2010-05-30-link-simbolicos-en-servidores-web/index.html" rel="bookmark" title="Permanent Link: Link simbólicos en servidores web.">Link simbólicos en servidores web.</a></li>
</ol></p>
<p class="nk-meta">Publicado en nomikos.info · recuperado de <a href="https://web.archive.org/web/20110516082107/http://nomikos.info/2011/03/25/apache-habilitar-modulos-de-apache-con-a2enmod.html">Wayback Machine</a> (página archivada) · <a href="../../2011.html">más posts de 2011</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2011-03-22-juegos-simples-ultimate-assassin-2/index.html">← Juegos simples – Ultimate Assassin 2.</a><a class="next" href="../2011-03-25-lamp-instalar-linux-apache-mysql-y-php-con-un-solo-comando-en-ubuntu/index.html">LAMP: Instalar Linux, Apache, MySQL y PHP con un sólo comando en Ubuntu. →</a></nav>
</div>
