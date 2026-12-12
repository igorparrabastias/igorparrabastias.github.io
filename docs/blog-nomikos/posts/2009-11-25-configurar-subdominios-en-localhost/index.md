---
title: "Configurar subdominios en localhost"
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a class="on" href="../../2009.html">2009</a><a href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Nov</span><span class="d">25</span><span class="y">2009</span></div><h1 class="nk-title">Configurar subdominios en localhost<small>25 de noviembre de 2009 · nomikos.info</small></h1></div>
<div class="nk-story">
Para obtener subdominios en localhost (en servidor apache) como http://misubdominio.localhost o para instalar Wordpress MU (WP multiusuario) http://localhost.localdomain
En httpd.conf (en /etc/apache/httpd.conf o similar) agrega algo como:
1234567891011121314<VirtualHost *:80>
ServerName localhost.localdomain
ServerAdmin nomikos@localhost.localdomain
DocumentRoot /var/www/html/
    <Directory /var/www/html/>
        Options Indexes FollowSymLinks MultiViews
        AllowOverride All
        Order allow, deny
        Allow [...]


<h2>Related posts:</h2><ol><li><a href="../2009-08-18-realizar-una-actualizacion-automatica-de-wordpress-sin-dar-datos-de-ftp/index.html" rel="bookmark" title="Permanent Link: Realizar una actualización automática de Wordpress sin dar datos de FTP.">Realizar una actualización automática de Wordpress sin dar datos de FTP.</a></li></ol>
<p class="nk-meta">Publicado en nomikos.info · recuperado de <a href="https://web.archive.org/web/20100205054012/http://nomikos.info/feed/rss">Wayback Machine</a> (feed RSS) · <a href="../../2009.html">más posts de 2009</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2009-11-24-perfiles-y-multiples-instancias-en-firefox/index.html">← Perfiles y múltiples instancias en Firefox.</a><a class="next" href="../2009-11-29-tron/index.html">Tron →</a></nav>
</div>
