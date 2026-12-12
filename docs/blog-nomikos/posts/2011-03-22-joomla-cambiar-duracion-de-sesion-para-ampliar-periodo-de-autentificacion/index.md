---
title: "Joomla: Cambiar duración de sesión para ampliar período de autentificación."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a href="../../2010.html">2010</a><a class="on" href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Mar</span><span class="d">22</span><span class="y">2011</span></div><h1 class="nk-title">Joomla: Cambiar duración de sesión para ampliar período de autentificación.<small>22 de marzo de 2011 · nomikos.info</small></h1></div>
<div class="nk-story">
<p>En el archivo de configuración (configuration.php) que se encuentra en la raíz de la instalación joomla:</p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/></div></td><td><div class="php codecolorer"><span class="kw2">&lt;?php</span><br/>
<span class="kw2">class</span> JConfig <span class="br0">{</span><br/>
    <span class="kw2">public</span> <span class="re0">$offline</span> <span class="sy0">=</span> <span class="st_h">'0'</span><span class="sy0">;</span><br/>
    <span class="kw2">public</span> <span class="re0">$offline_message</span> <span class="sy0">=</span> <span class="st_h">'Genio trabajando'</span><span class="sy0">;</span><br/>
    <span class="kw2">public</span> <span class="re0">$sitename</span> <span class="sy0">=</span> <span class="st_h">'TEST'</span><span class="sy0">;</span><br/>
<span class="sy0">...</span><br/>
    <span class="kw2">public</span> <span class="re0">$log_path</span> <span class="sy0">=</span> <span class="st_h">'/var/www/html/joomla/logs'</span><span class="sy0">;</span><br/>
    <span class="kw2">public</span> <span class="re0">$tmp_path</span> <span class="sy0">=</span> <span class="st_h">'/var/www/html/joomla/tmp'</span><span class="sy0">;</span><br/>
    <span class="kw2">public</span> <span class="re0">$lifetime</span> <span class="sy0">=</span> <span class="st_h">'15'</span><span class="sy0">;</span> <span class="co1">// en minutos</span><br/>
    <span class="kw2">public</span> <span class="re0">$session_handler</span> <span class="sy0">=</span> <span class="st_h">'database'</span><span class="sy0">;</span><br/>
<span class="br0">}</span></div></td></tr></tbody></table></div>
<p><span id="more-2247"></span><br/>
La duración de la sesión en minutos se configura con la variable $lifetime.</p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/></div></td><td><div class="php codecolorer"><span class="kw2">&lt;?php</span><br/>
<span class="kw2">class</span> JConfig <span class="br0">{</span><br/>
<span class="sy0">...</span><br/>
    <span class="kw2">public</span> <span class="re0">$lifetime</span> <span class="sy0">=</span> <span class="st_h">'60*24'</span><span class="sy0">;</span> <span class="co1">// un día (24 horas)</span><br/>
<span class="sy0">...</span><br/>
<span class="br0">}</span></div></td></tr></tbody></table></div>


<hr/><p><h2>Posts relacionados:</h2><ol><li><a href="../2010-11-06-cambiar-puntos-de-montaje-para-pendrives-y-otros-dispositivos-removibles-en-linux/index.html" rel="bookmark" title="Permanent Link: Cambiar puntos de montaje para pendrives y otros dispositivos removibles en linux.">Cambiar puntos de montaje para pendrives y otros dispositivos removibles en linux.</a></li>
<li><a href="../2009-07-31-cambiar-mime-type-de-un-archivo-o-su-tipo-solucion/index.html" rel="bookmark" title="Permanent Link: Cambiar mime-type de un archivo o su tipo – Solución.">Cambiar mime-type de un archivo o su tipo – Solución.</a></li>
</ol></p>
<p class="nk-meta">Publicado en nomikos.info · recuperado de <a href="https://web.archive.org/web/20111114201753/http://nomikos.info/2011/03/22/joomla-cambiar-duracion-de-sesion-para-ampliar-periodo-de-autentificacion.html">Wayback Machine</a> (página archivada) · <a href="../../2011.html">más posts de 2011</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2011-01-11-pecl-y-phpize-permiso-denegado-en-directorio-tmp/index.html">← pecl y phpize: permiso denegado en directorio /tmp.</a><a class="next" href="../2011-03-22-juegos-simples-ultimate-assassin-2/index.html">Juegos simples – Ultimate Assassin 2. →</a></nav>
</div>
