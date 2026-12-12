---
title: "pecl y phpize: permiso denegado en directorio /tmp."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a href="../../2010.html">2010</a><a class="on" href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Ene</span><span class="d">11</span><span class="y">2011</span></div><h1 class="nk-title">pecl y phpize: permiso denegado en directorio /tmp.<small>11 de enero de 2011 · nomikos.org</small></h1></div>
<div class="nk-story">
<p>Esto es para dar solución a errores de este tipo:</p>
<blockquote><p>/usr/bin/phpize: /tmp/tmpIQp1FL/imagick-3.0.1/build/shtool: /bin/sh: bad interpreter: Permission denied</p></blockquote>
<p>cuando usas <em>pecl</em> para instalar extesiones de php. Por ejemplo:</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/>12<br/>13<br/>14<br/>15<br/></div></td><td><div class="bash codecolorer"><span class="br0">[</span>root<span class="sy0">@</span>app <span class="sy0">/</span><span class="br0">]</span><span class="co0"># pecl install imagick</span><br/>
downloading imagick-3.0.1.tgz ...<br/>
Starting to download imagick-3.0.1.tgz <span class="br0">(</span><span class="nu0">93</span>,<span class="nu0">920</span> bytes<span class="br0">)</span><br/>
.....................done: <span class="nu0">93</span>,<span class="nu0">920</span> bytes<br/>
<span class="nu0">13</span> <span class="kw3">source</span> files, building<br/>
running: phpize<br/>
Configuring <span class="kw1">for</span>:<br/>
PHP Api Version:         <span class="nu0">20041225</span><br/>
Zend Module Api No:      <span class="nu0">20050922</span><br/>
Zend Extension Api No:   <span class="nu0">220051025</span><br/>
<span class="sy0">/</span>usr<span class="sy0">/</span>bin<span class="sy0">/</span>phpize: <span class="sy0">/</span>tmp<span class="sy0">/</span>tmpIQp1FL<span class="sy0">/</span>imagick-3.0.1<span class="sy0">/</span>build<span class="sy0">/</span>shtool: <span class="sy0">/</span>bin<span class="sy0">/</span><span class="kw2">sh</span>: bad interpreter: Permission denied<br/>
Cannot <span class="kw2">find</span> autoconf. Please check your <span class="kw2">autoconf</span> installation and the <span class="re1">$PHP_AUTOCONF</span><br/>
environment variable is <span class="kw1">set</span> correctly and <span class="kw1">then</span> rerun this script.<br/>
<br/>
ERROR: <span class="sy0">`</span>phpize<span class="st_h">' failed</span></div></td></tr></tbody></table></div>
<h2>Solución:</h2>
<p>Esto se debe a que la partición /tmp ha sido montada con la opción <em>noexec</em> que no permite ejecutar nada dentro de él. Podemos comprobarlo usando <em>mount</em>:</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/></div></td><td><div class="bash codecolorer"><span class="br0">[</span>root<span class="sy0">@</span>app <span class="sy0">/</span><span class="br0">]</span><span class="co0"># mount</span><br/>
<span class="sy0">/</span>dev<span class="sy0">/</span>simfs on <span class="sy0">/</span> <span class="kw3">type</span> reiserfs <span class="br0">(</span>rw,usrquota,grpquota<span class="br0">)</span><br/>
<span class="sy0">/</span>proc on <span class="sy0">/</span>proc <span class="kw3">type</span> proc <span class="br0">(</span>rw<span class="br0">)</span><br/>
<span class="sy0">/</span>sys on <span class="sy0">/</span>sys <span class="kw3">type</span> sysfs <span class="br0">(</span>rw<span class="br0">)</span><br/>
none on <span class="sy0">/</span>dev<span class="sy0">/</span>pts <span class="kw3">type</span> devpts <span class="br0">(</span>rw<span class="br0">)</span><br/>
tmpfs on <span class="sy0">/</span>tmp <span class="kw3">type</span> tmpfs <span class="br0">(</span>rw,noexec,nosuid<span class="br0">)</span> <span class="sy0">//</span> <span class="sy0">&lt;</span>--------<br/>
none on <span class="sy0">/</span>proc<span class="sy0">/</span>sys<span class="sy0">/</span>fs<span class="sy0">/</span>binfmt_misc <span class="kw3">type</span> binfmt_misc <span class="br0">(</span>rw<span class="br0">)</span></div></td></tr></tbody></table></div>
<p>En un servidor en línea esto puede ser muy conveniente, así que puedes sobreescribir esta opción temporalmente así:</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="bash codecolorer"><span class="co0"># mount -o remount rw /tmp</span></div></td></tr></tbody></table></div>
<p>Ahora ejecuta pecl y luego, si quieres, vuelve a reajustar la partición.</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="bash codecolorer"><span class="kw2">mount</span> <span class="re5">-o</span> remount,noexec <span class="sy0">/</span>tmp</div></td></tr></tbody></table></div>
<p>Fuente : <a href="http://linuxhostingsupport.net/blog/usrbinphpize-binsh-bad-interpreter-permission-denied">http://linuxhostingsupport.net/blog/usrbinphpize-binsh-bad-interpreter-permission-denied</a></p>
<p>No related posts.</p>
<p class="nk-meta">Publicado en nomikos.org · recuperado de <a href="https://web.archive.org/web/20140701170045/http://nomikos.org/2011/01/pecl-y-phpize-permiso-denegado-en-directorio-tmp/">Wayback Machine</a> (página archivada) · <a href="../../2011.html">más posts de 2011</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2010-12-29-imagick-instalacion-en-ubuntu/index.html">← Imagick: Instalación en Ubuntu.</a><a class="next" href="../2011-03-22-joomla-cambiar-duracion-de-sesion-para-ampliar-periodo-de-autentificacion/index.html">Joomla: Cambiar duración de sesión para ampliar período de autentificación. →</a></nav>
</div>
