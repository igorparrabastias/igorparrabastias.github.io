---
title: "Link simbólicos en servidores web."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a class="on" href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">May</span><span class="d">30</span><span class="y">2010</span></div><h1 class="nk-title">Link simbólicos en servidores web.<small>30 de mayo de 2010 · nomikos.org</small></h1></div>
<div class="nk-story">
<p>Aún no puedo tener un buen front-end para MySQL en linux –<a href="http://torasql.com/about" target="_blank">Tora (Toolkit for Oracle)</a> va ganado pero todavía hay algunos problemas. Asi que mientras tanto y como tantas veces y como todo el mundo termino recurriendo a phpmyadmin.</p>
<p>Una de las cosas más atractivas de ubuntu, si no la más, es la facilidad de instalación de paquetes. Asi que en vez de instalar phpmyadmin a mano –que en las últimas versiones (&gt; phpMyAdmin 3.3.0) ofrece un setup muy bueno, pero que es un tanto engorroso. O tal vez no… pero ubuntu tiene esto de acostumbrar a lo fácil y eso es algo que todavía me tiene aprehensivo. Lo fácil inevitablemente estanca el aprendizaje y eso es muy peligroso en una actividad que evoluciona tan rápido.</p>
<p>Pero = no + acabo de instalar phpmyadmin a lo fácil:</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="bash codecolorer"><span class="kw2">sudo</span> <span class="kw2">apt-get</span> <span class="kw2">install</span> phpmyadmin</div></td></tr></tbody></table></div>
<p>y de eso quiero hablar un poco: de como acceder via web a un directorio fuera del directorio raiz del servidor web.</p>
<p>Generalmente instalamos todo lo que queremos acceder desde http://localhost, en el directorio definido en DocumentRoot definido en /etc/httpd/conf/httpd.conf (fedora/centos/rhel) o en mi actual caso /etc/apache2/sites-available/default (ubuntu), por ejemplo:</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/></div></td><td><div class="bash codecolorer"><span class="sy0">&lt;</span>VirtualHost <span class="sy0">*</span>:<span class="nu0">80</span><span class="sy0">&gt;</span><br/>
 ServerAdmin root<span class="sy0">@</span>nomikos.org<br/>
 ServerName localhost<br/>
 ServerAlias localhost.localdomain<br/>
 DocumentRoot <span class="sy0">/</span>var<span class="sy0">/</span>www<span class="sy0">/</span>html<br/>
 ... etc ...</div></td></tr></tbody></table></div>
<p>También se puede acceder desde http://localhost a directorios fuera de DocumentRoot usando:</p>
<li> rutas relativas o absolutas.</li>
<li> URL rewriting.</li>
<li> links simbólicos.</li>
<p>Bueno ocurre que phpmyadmin ha sido instalado automáticamente en /usr/share/phpmyadmin, o sea fuera de /var/www/html que es mi DocumentRoot. En este caso lo más sencillo para acceder al programa será usar la tercera opción: un link simbólico.</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/>12<br/>13<br/>14<br/>15<br/>16<br/>17<br/></div></td><td><div class="bash codecolorer"><span class="co0"># este es el directorio que se accede desde localhost</span><br/>
<span class="nu0">12</span>:<span class="nu0">55</span>:<span class="nu0">25</span> nomikos<span class="sy0">@</span>nomikos-desktop <span class="sy0">/</span>var<span class="sy0">/</span>www<span class="sy0">/</span>html<br/>
$ ll<br/>
-rw-r--r--.  <span class="nu0">1</span> nomikos nomikos    <span class="nu0">25</span> <span class="nu0">2010</span>-05-<span class="nu0">10</span> <span class="nu0">15</span>:02 pi.php<br/>
drwx---rwx   <span class="nu0">5</span> nomikos nomikos  <span class="nu0">4096</span> <span class="nu0">2010</span>-05-<span class="nu0">11</span> <span class="nu0">16</span>:<span class="nu0">38</span> wpmu<br/>
<br/>
<span class="co0"># hacemos un link simbólico a /usr/share/phpmyadmin/</span><br/>
<span class="nu0">12</span>:<span class="nu0">55</span>:<span class="nu0">27</span> nomikos<span class="sy0">@</span>nomikos-desktop <span class="sy0">/</span>var<span class="sy0">/</span>www<span class="sy0">/</span>html<br/>
$ <span class="kw2">ln</span> <span class="re5">-s</span> <span class="sy0">/</span>usr<span class="sy0">/</span>share<span class="sy0">/</span>phpmyadmin<span class="sy0">/</span> phpmyadmin<br/>
<br/>
<span class="co0"># ahora tenemos phpmyadmin -&gt; /usr/share/phpmyadmin/</span><br/>
<span class="nu0">12</span>:<span class="nu0">55</span>:<span class="nu0">51</span> nomikos<span class="sy0">@</span>nomikos-desktop <span class="sy0">/</span>var<span class="sy0">/</span>www<span class="sy0">/</span>html<br/>
$ ll<br/>
total <span class="nu0">44</span><br/>
-rw-r--r--.  <span class="nu0">1</span> nomikos nomikos    <span class="nu0">25</span> <span class="nu0">2010</span>-05-<span class="nu0">10</span> <span class="nu0">15</span>:02 pi.php<br/>
lrwxrwxrwx   <span class="nu0">1</span> nomikos nomikos    <span class="nu0">22</span> <span class="nu0">2010</span>-05-<span class="nu0">30</span> <span class="nu0">12</span>:<span class="nu0">55</span> phpmyadmin -<span class="sy0">&gt;</span> <span class="sy0">/</span>usr<span class="sy0">/</span>share<span class="sy0">/</span>phpmyadmin<span class="sy0">/</span><br/>
drwx---rwx   <span class="nu0">5</span> nomikos nomikos  <span class="nu0">4096</span> <span class="nu0">2010</span>-05-<span class="nu0">11</span> <span class="nu0">16</span>:<span class="nu0">38</span> wpmu</div></td></tr></tbody></table></div>
<p>Ahora podemos entrar con http://localhost/phpmyadmin/</p>
<p><a href="img/bc67990ccd.png"><img alt="" class="aligncenter size-full wp-image-1101" height="440" loading="lazy" src="img/bc67990ccd.png" title="phpmyadmin" width="630"/></a></p>
<p>Por supuesto, esto también funciona en línea. Un cliente tiene un <a href="http://es.wikipedia.org/wiki/Servidor_virtual_privado" target="_blank">VPS</a> Centos en hostgator –que debo decir se ha portado muy bien con el soporte al cliente, al contrario de lo que se puede suponer por los bajos precios. Bueno el panel de control había instalado el servidor web en /usr/local/apache/htdocs y mi cliente había subido sus archivos a su directorio personal. Que hacemos? un link simbólico:</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/>12<br/>13<br/>14<br/></div></td><td><div class="bash codecolorer"><span class="nu0">14</span>:<span class="nu0">51</span>:<span class="nu0">37</span> <span class="br0">[</span> <span class="sy0">***</span> CLIENT SERVER <span class="sy0">***</span> <span class="br0">]</span> root<span class="sy0">@</span>vps <span class="sy0">/</span>usr<span class="sy0">/</span>local<span class="sy0">/</span>apache<br/>
<span class="co2">&lt;&lt;COMMENT<br/>
si existe htdocs lo borramos (con cui da do)<br/>
pregunta primero y dispara despues.<br/>
-rf borra recursivamente todo el contenido,<br/>
subdirectorios incluídos sin decir ni pío<br/>
COMMENT</span><br/>
<span class="kw2">rm</span> <span class="re5">-rf</span> htdocs<span class="sy0">/</span><br/>
<span class="co0"># ahora el link simbólico</span><br/>
$ <span class="kw2">ln</span> <span class="re5">-s</span> <span class="sy0">/</span>home<span class="sy0">/</span>cliente<span class="sy0">/</span>public_html<span class="sy0">/</span> htdocs<br/>
$ ll<br/>
...<br/>
lrwxrwxrwx <span class="nu0">1</span> root root <span class="nu0">24</span> May <span class="nu0">7</span> 08:<span class="nu0">55</span> htdocs -<span class="sy0">&gt;</span> <span class="sy0">/</span>home<span class="sy0">/</span>cliente<span class="sy0">/</span>public_html<br/>
...</div></td></tr></tbody></table></div>
<p>Por último debes asegurarte de que el directorio apuntado puede ser accedido por el mundo (others)</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="bash codecolorer">$ <span class="kw2">sudo</span> <span class="kw2">chmod</span> o+x <span class="sy0">/</span>home<span class="sy0">/</span>cliente<span class="sy0">/</span>public_html<span class="sy0">/</span></div></td></tr></tbody></table></div>
<p>Esto puede disparar una advertencia o error si esta habilitado suPHP, que en este momento no recuerdo. Si alguien pregunta lo vemos…</p>
<p>No related posts.</p>
<p class="nk-meta">Publicado en nomikos.org · recuperado de <a href="https://web.archive.org/web/20140702025122/http://nomikos.org/2010/05/link-simbolicos-en-servidores-web/">Wayback Machine</a> (página archivada) · <a href="../../2010.html">más posts de 2010</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2010-05-29-moc-music-on-console-reproductor-de-audio-en-consola-para-linux/index.html">← MOC - music on console. Reproductor de audio en consola para linux.</a><a class="next" href="../2010-05-30-script-para-borrar-todos-los-procesos-generados-por-el-comando-at/index.html">Script para borrar todos los procesos generados por el comando at. →</a></nav>
</div>
