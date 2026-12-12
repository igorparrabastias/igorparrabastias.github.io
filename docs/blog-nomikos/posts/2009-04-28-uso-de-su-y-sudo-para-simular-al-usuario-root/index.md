---
title: "Uso de su y sudo para simular al usuario root"
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a class="on" href="../../2009.html">2009</a><a href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Abr</span><span class="d">28</span><span class="y">2009</span></div><h1 class="nk-title">Uso de su y sudo para simular al usuario root<small>28 de abril de 2009 · nomikos.info</small></h1></div>
<div class="nk-story">
<div class="photodropper"><a href="http://www.flickr.com/photos/20836928@N00/2152798588/" target="_blank" title="Data storage - old and new"><img alt="Data storage - old and new" border="0" loading="lazy" src="img/ext-62bb9fe4f5f7.jpg"/></a><br/><small><a href="http://creativecommons.org/licenses/by-nc-nd/2.0/" target="_blank" title="Attribution-NonCommercial-NoDerivs License"></a> <a href="http://www.photodropper.com/photos/" target="_blank">photo</a> credit: <a href="http://www.flickr.com/photos/20836928@N00/2152798588/" target="_blank" title="Ian-S">Ian-S</a></small></div>
<p>La principal razón para usar siempre una cuenta de usuario normal, es decir, sin privilegios de superusuario (root) es incrementar la seguridad de no dañar el sistema,</p>
<div style="clear:both"></div>
<p>Con los comandos <i>su</i> y <i>sudo</i> podemos ejecutar comandos desde un terminal como si fueramos otro usuario, en particular, como usuario root.</p>
<p>La diferencia entre ambos comandos, <i>su</i> y <i>sudo</i>, es que <i>su</i> realiza un cambio permanente de usuario y <i>sudo</i> permite ejecutar un sólo comando como otro usuario.<span id="more-227"></span></p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/>12<br/></div></td><td><div class="bash codecolorer"><span class="kw2">su</span> = substitute user <span class="br0">(</span>sustituir usuario<span class="br0">)</span><br/>
<br/>
<span class="kw2">man</span> <span class="kw2">su</span><br/>
<span class="kw2">su</span> - cambiar ID de usuario o convertirse en superusuario<br/>
...<br/>
<br/>
<span class="kw2">man</span> <span class="kw2">sudo</span><br/>
<span class="kw2">sudo</span>, sudoedit - ejecuta un comando como otro usuario<br/>
...<br/>
<span class="co0"># sudoedit se usa para editar un archivo (no ejecutar un comando)</span><br/>
<span class="co0"># sudoedit = sudo -e</span><br/>
...</div></td></tr></tbody></table></div>
<p>Al compilar un paquete, generalmente hacemos:</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/></div></td><td><div class="bash codecolorer">.<span class="sy0">/</span>configure<br/>
<span class="kw2">make</span><br/>
<span class="kw2">sudo</span> <span class="kw2">make</span> <span class="kw2">install</span></div></td></tr></tbody></table></div>
<p>porque make install necesita escribir/modificar directorios/archivos con acceso de escritura restringido. Asi que lo hacemos como root.</p>
<p><strong>Podriamos entenderlos como:</strong></p>
<li>su (nombre_usuario): <i>sustituir usuario</i> (nombre_usuario).
<li>sudo (-u nombre_usuario) comando: <i>sustituir usuario (-u nombre_usuario) para hacer</i> comando.
<p>Usados sin especificar nombre_usuario (entre paréntesis) asume que se trata de asumir privilegios de root.</p>
<p><strong>NOTAS:</strong></p>
<li>Los usuarios permitidos para usar <i>sudo</i> así como sus privilegios deben especificarse en /etc/sudoers.
<li><i>sudo</i> mantiene autentificado (no exige password) por un período, en general, de 5 minutos. Esto puede ser modificado en /etc/sudoers.
<li>Para modificar /etc/sudoers debes hacerlo, por supuesto, como root.
<li>Todo uso de <i>sudo</i> (válido o rechazado) es registrado via <i>syslog</i>. Si es rechazado  es, además, informado via e-mail a root u otras autoridades descritas en /etc/sudoers.
<p><strong>Algunas opciones de <i>sudo</i>:</strong></p>
<li>sudo -u nombre_usuario: Ejecuta comando como nombre_usuario.
<li>sudo -i: Simula login inicial. Es parecido a <i>su</i>.
<li>sudo -l: Lista los comandos que puedes usar.
<li>sudo -v: Prolonga el período de autentificación de <i>sudo</i>, pidiendo password si es necesario, sin tener que ejecutar un comando. Esta opción como la anterior no informa de intentos fallidos (rechazados) de usar <i>sudo</i>.<br/>
<hr/><p><h2>Posts relacionados:</h2><ol><li><a href="../2010-05-29-moc-music-on-console-reproductor-de-audio-en-consola-para-linux/index.html" rel="bookmark" title="Permanent Link: MOC – music on console. Reproductor de audio en consola para linux">MOC – music on console. Reproductor de audio en consola para linux</a></li>
</ol></p> </li></li></li></li></li></li></li></li></li></li>
<p class="nk-meta">Publicado en nomikos.info · recuperado de <a href="https://web.archive.org/web/20100603044411/http://nomikos.info/2009/04/28/uso-de-su-y-sudo-para-simular-al-usuario-root.html">Wayback Machine</a> (página archivada) · <a href="../../2009.html">más posts de 2009</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2009-03-09-que-es-el-trackback/index.html">← Trackbacks, qué, cómo y porqué</a><a class="next" href="../2009-04-29-uso-de-comando-mail-en-linux/index.html">Uso de comando mail en linux →</a></nav>
</div>
