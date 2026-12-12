---
title: "Wordpress escapa automáticamente las comillas simples!."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a class="on" href="../../2009.html">2009</a><a href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Oct</span><span class="d">23</span><span class="y">2009</span></div><h1 class="nk-title">Wordpress escapa automáticamente las comillas simples!.<small>23 de octubre de 2009 · nomikos.info</small></h1></div>
<div class="nk-story">
<p>En wp-settings.php alrededor de la línea 581 de wordpress 2.8 encontramos:</p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/>12<br/></div></td><td><div class="php codecolorer"><span class="co1">// If already slashed, strip.</span><br/>
<span class="kw1">if</span> <span class="br0">(</span> <a href="http://www.php.net/get_magic_quotes_gpc"><span class="kw3">get_magic_quotes_gpc</span></a><span class="br0">(</span><span class="br0">)</span> <span class="br0">)</span> <span class="br0">{</span><br/>
    <span class="re0">$_GET</span>    <span class="sy0">=</span> stripslashes_deep<span class="br0">(</span><span class="re0">$_GET</span>   <span class="br0">)</span><span class="sy0">;</span><br/>
    <span class="re0">$_POST</span>   <span class="sy0">=</span> stripslashes_deep<span class="br0">(</span><span class="re0">$_POST</span>  <span class="br0">)</span><span class="sy0">;</span><br/>
    <span class="re0">$_COOKIE</span> <span class="sy0">=</span> stripslashes_deep<span class="br0">(</span><span class="re0">$_COOKIE</span><span class="br0">)</span><span class="sy0">;</span><br/>
<span class="br0">}</span><br/>
<br/>
<span class="co1">// Escape with wpdb.</span><br/>
<span class="re0">$_GET</span>    <span class="sy0">=</span> add_magic_quotes<span class="br0">(</span><span class="re0">$_GET</span>   <span class="br0">)</span><span class="sy0">;</span><br/>
<span class="re0">$_POST</span>   <span class="sy0">=</span> add_magic_quotes<span class="br0">(</span><span class="re0">$_POST</span>  <span class="br0">)</span><span class="sy0">;</span><br/>
<span class="re0">$_COOKIE</span> <span class="sy0">=</span> add_magic_quotes<span class="br0">(</span><span class="re0">$_COOKIE</span><span class="br0">)</span><span class="sy0">;</span><br/>
<span class="re0">$_SERVER</span> <span class="sy0">=</span> add_magic_quotes<span class="br0">(</span><span class="re0">$_SERVER</span><span class="br0">)</span><span class="sy0">;</span></div></td></tr></tbody></table></div>
<p>O sea que independientemente de tu configuración en php.ini:</p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/></div></td><td><div class="php codecolorer"><span class="sy0">;</span> Magic quotes <span class="kw1">for</span> incoming GET<span class="sy0">/</span>POST<span class="sy0">/</span>Cookie data<span class="sy0">.</span><br/>
magic_quotes_gpc <span class="sy0">=</span> Off</div></td></tr></tbody></table></div>
<p>WP siempre escapará las comillas.</p>
<p>Luego en teoría no sería necesario usar addslashes o addslashes_gpc:</p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="php codecolorer"><span class="re0">$keyword</span> <span class="sy0">=</span> addslashes_gpc<span class="br0">(</span><a href="http://www.php.net/trim"><span class="kw3">trim</span></a><span class="br0">(</span><span class="re0">$_POST</span><span class="br0">[</span><span class="st_h">'keyword'</span><span class="br0">]</span><span class="br0">)</span><span class="br0">)</span><span class="sy0">;</span></div></td></tr></tbody></table></div>
<p>Y siempre deberíamos usar stripslashes al reescribir datos pasados por $_POST:</p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="php codecolorer">&lt;input type="text" name="keyword" value="<span class="kw2">&lt;?php</span> <span class="kw1">echo</span> <a href="http://www.php.net/htmlspecialchars"><span class="kw3">htmlspecialchars</span></a><span class="br0">(</span><a href="http://www.php.net/stripslashes"><span class="kw3">stripslashes</span></a><span class="br0">(</span><span class="re0">$_POST</span><span class="br0">[</span><span class="st_h">'keyword'</span><span class="br0">]</span><span class="br0">)</span><span class="br0">)</span> <span class="sy1">?&gt;</span>"&gt;</div></td></tr></tbody></table></div>
<p>La verdad es que no me gusta nada. Pero no queda más que aceptarlo como una medida de seguridad adecuada para permitir la creación de tantos plugins para WP a la mayor cantidad de codificadores.</p>
<p>Como sea, es mejor no olvidar esta característica de WP.</p>
<hr/><p><h2>Posts relacionados:</h2><ol><li><a href="../2010-06-09-uso-de-urls-personalizados-para-plugins-de-wordpress/index.html" rel="bookmark" title="Permanent Link: Uso de URLs personalizados para plugins de wordpress.">Uso de URLs personalizados para plugins de wordpress.</a></li>
<li><a href="../2009-07-14-creacion-de-urls-personalizados-para-plugins-de-wordpress-wp-rewrite/index.html" rel="bookmark" title="Permanent Link: Creación de URLs personalizados para plugins de wordpress.">Creación de URLs personalizados para plugins de wordpress.</a></li>
<li><a href="../2009-08-18-realizar-una-actualizacion-automatica-de-wordpress-sin-dar-datos-de-ftp/index.html" rel="bookmark" title="Permanent Link: Realizar una actualización automática de WordPress sin dar datos de FTP.">Realizar una actualización automática de WordPress sin dar datos de FTP.</a></li>
</ol></p>
<p class="nk-meta">Publicado en nomikos.info · recuperado de <a href="https://web.archive.org/web/20100914233341/http://nomikos.info/2009/10/23/wordpress-escapa-automaticamente-las-comillas-simples.html">Wayback Machine</a> (página archivada) · <a href="../../2009.html">más posts de 2009</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2009-10-01-upgrade-php-5-2-en-centos/index.html">← Actualizando php 5.2 en Centos 5.</a><a class="next" href="../2009-11-00-jquery-esencial-presentacion-powerpoint/index.html">jQuery esencial –Presentación PowerPoint. →</a></nav>
</div>
