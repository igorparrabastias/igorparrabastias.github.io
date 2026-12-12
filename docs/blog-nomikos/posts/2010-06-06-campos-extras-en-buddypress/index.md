---
title: "Campos extras en buddypress"
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a class="on" href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Jun</span><span class="d">6</span><span class="y">2010</span></div><h1 class="nk-title">Campos extras en buddypress<small>6 de junio de 2010 · nomikos.info</small></h1></div>
<div class="nk-story">
<p>Estas son las principales funciones de buddypress para manejar datos de usuarios agregados mediante  “Profile Field Setup”:</p>
<p><a href="img/714644f68e.png"><img alt="" class="aligncenter size-full wp-image-1392" height="443" loading="lazy" src="img/714644f68e.png" title="Profile Field Setup ‹ WPMU jobs – NomikOS — WordPress" width="568"/></a></p>
<p>Ubicación: <a href="http://bp-dev.org/phpxref/nav.html?bp-xprofile.php.source.html#l835" target="_blank">/wp-content/plugins/buddypress/bp-xprofile.php</a></p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/>12<br/>13<br/>14<br/>15<br/>16<br/>17<br/></div></td><td><div class="php codecolorer"><span class="co4">/**<br/>
 * xprofile_get_field_data()<br/>
 *<br/>
 * Fetches profile data for a specific field for the user.<br/>
 */</span><br/>
<span class="kw2">function</span> xprofile_get_field_data<span class="br0">(</span> <span class="re0">$field</span><span class="sy0">,</span> <span class="re0">$user_id</span> <span class="sy0">=</span> <span class="kw4">null</span> <span class="br0">)</span> <span class="br0">{</span><br/>
<br/>
<span class="co4">/**<br/>
 * xprofile_set_field_data()<br/>
 *<br/>
 * A simple function to set profile data for a specific field for a specific user.<br/>
 */</span><br/>
<span class="kw2">function</span> xprofile_set_field_data<span class="br0">(</span> <span class="re0">$field</span><span class="sy0">,</span> <span class="re0">$user_id</span><span class="sy0">,</span> <span class="re0">$value</span><span class="sy0">,</span> <span class="re0">$is_required</span> <span class="sy0">=</span> <span class="kw4">false</span> <span class="br0">)</span> <span class="br0">{</span><br/>
<br/>
<span class="kw2">function</span> xprofile_delete_field_data<span class="br0">(</span> <span class="re0">$field</span><span class="sy0">,</span> <span class="re0">$user_id</span> <span class="br0">)</span> <span class="br0">{</span><br/>
<br/>
<span class="kw2">function</span> xprofile_check_is_required_field<span class="br0">(</span> <span class="re0">$field_id</span> <span class="br0">)</span> <span class="br0">{</span></div></td></tr></tbody></table></div>
<p><strong>Ejemplo:</strong></p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/></div></td><td><div class="php codecolorer"><span class="kw2">function</span> init<span class="br0">(</span><span class="br0">)</span><br/>
<span class="br0">{</span><br/>
    <span class="kw2">global</span> <span class="re0">$wpdb</span><span class="sy0">;</span><br/>
    <span class="kw2">global</span> <span class="re0">$userdata</span><span class="sy0">;</span><br/>
<br/>
    <span class="re0">$gender</span> <span class="sy0">=</span> xprofile_get_field_data<span class="br0">(</span><span class="st_h">'gender'</span><span class="sy0">,</span> <span class="re0">$userdata</span><span class="sy0">-&gt;</span><span class="me1">ID</span><span class="br0">)</span><span class="sy0">;</span><br/>
    <span class="sy0">...</span></div></td></tr></tbody></table></div>


<hr/><p><h2>Posts relacionados:</h2><ol><li><a href="../2011-07-07-mysql-sumar-el-total-de-varias-columnas/index.html" rel="bookmark" title="Permanent Link: MySQL: Sumar el total de varias columnas.">MySQL: Sumar el total de varias columnas.</a></li>
<li><a href="../2010-11-16-php-debes-saber-esta-caracteristica-de-la-construccion-if/index.html" rel="bookmark" title="Permanent Link: PHP: Debes saber esta característica de la estructura de control IF.">PHP: Debes saber esta característica de la estructura de control IF.</a></li>
</ol></p>
<p class="nk-meta">Publicado en nomikos.info · recuperado de <a href="https://web.archive.org/web/20111109035353/http://nomikos.info/2010/06/06/campos-extras-en-buddypress.html">Wayback Machine</a> (página archivada) · <a href="../../2010.html">más posts de 2010</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2010-06-05-midnight-commander-login-automatico-en-ftp/index.html">← midnight-commander – login automático en FTP usando .netrc</a><a class="next" href="../2010-06-06-netbeans-no-tiene-word-wrap-what/index.html">Netbeans no tiene word wrap… What? →</a></nav>
</div>
