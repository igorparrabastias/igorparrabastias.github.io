---
title: "PHP: Limitar acceso a un script dedicado a tareas cron."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a href="../../2010.html">2010</a><a class="on" href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Oct</span><span class="d">13</span><span class="y">2011</span></div><h1 class="nk-title">PHP: Limitar acceso a un script dedicado a tareas cron.<small>13 de octubre de 2011 · nomikos.info</small></h1></div>
<div class="nk-story">
<p>Es muy común hacer script que deben ser gatillados por cron jobs.</p>
<p><a href="https://web.archive.org/web/2014/http://nomikos.info/wp-content/uploads/2011/10/cron.png"><em class="nk-missing">[imagen no recuperada: cron.png]</em></a></p>
<p>Pues siendo así no debes olvidar restringir el acceso a él desde Internet. Es decir prohibir todo acceso desde fuera del servidor:</p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/></div></td><td><div class="php codecolorer"><span class="kw1">if</span> <span class="br0">(</span><span class="re0">$_SERVER</span><span class="br0">[</span><span class="st_h">'REMOTE_ADDR'</span><span class="br0">]</span> <span class="sy0">!=</span> <span class="re0">$_SERVER</span><span class="br0">[</span><span class="st_h">'SERVER_ADDR'</span><span class="br0">]</span><span class="br0">)</span><br/>
<span class="br0">{</span><br/>
    <a href="http://www.php.net/die"><span class="kw3">die</span></a><span class="br0">(</span><span class="st_h">'Invalid Request MF!'</span><span class="br0">)</span><span class="sy0">;</span><br/>
<span class="br0">}</span></div></td></tr></tbody></table></div>


<hr/><p><h2>Posts relacionados:</h2><ol><li><a href="../2009-07-24-algunas-ideas-para-acceder-a-wp-admin-cuando-tienes-acceso-ftp-al-directorio-de-plugins/index.html" rel="bookmark" title="Permanent Link: Algunas ideas para acceder a wp-admin cuando tienes acceso ftp al directorio de plugins.">Algunas ideas para acceder a wp-admin cuando tienes acceso ftp al directorio de plugins.</a></li>
<li><a href="../2010-06-02-funcion-php-para-obtener-ip-del-cliente/index.html" rel="bookmark" title="Permanent Link: Función PHP para obtener IP del cliente.">Función PHP para obtener IP del cliente.</a></li>
<li><a href="../2011-03-25-php-en-todo-script-en-que-la-hora-del-pais-sea-importante-debes-configurar-la-zona-horaria-adecuada/index.html" rel="bookmark" title="Permanent Link: PHP: En todo script en que la hora del país sea importante debes configurar la zona horaria adecuada.">PHP: En todo script en que la hora del país sea importante debes configurar la zona horaria adecuada.</a></li>
</ol></p>
<p class="nk-meta">Publicado en nomikos.info · recuperado de <a href="https://web.archive.org/web/20111023224004/http://nomikos.info/2011/10/13/php-limitar-acceso-a-un-script-dedicado-a-tareas-cron.html">Wayback Machine</a> (página archivada) · <a href="../../2011.html">más posts de 2011</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2011-09-21-netbeans-autocompletacion-de-funciones-para-codeigniter-y-otros-frameworks/index.html">← Netbeans: Autocompletación de funciones para codeigniter y otros frameworks.</a><a class="next" href="../2012-08-00-linus-torvalds-el-fundador-de-linux-le-envia-una-postal-a-nvidia/index.html">Linus Torvalds, el fundador de Linux le envia una postal a Nvidia. →</a></nav>
</div>
