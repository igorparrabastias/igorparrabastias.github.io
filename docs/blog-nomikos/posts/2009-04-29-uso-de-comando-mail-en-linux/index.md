---
title: "Uso de comando mail en linux"
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a class="on" href="../../2009.html">2009</a><a href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Abr</span><span class="d">29</span><span class="y">2009</span></div><h1 class="nk-title">Uso de comando mail en linux<small>29 de abril de 2009 · nomikos.info</small></h1></div>
<div class="nk-story">
<div class="photodropper"><a href="http://www.flickr.com/photos/22498907@N02/3216489032/" target="_blank" title="screens are getting boring"><img alt="screens are getting boring" border="0" loading="lazy" src="img/ext-39b0ebf67601.jpg"/></a><br/><small><a href="http://creativecommons.org/licenses/by-nc-nd/2.0/" target="_blank" title="Attribution-NonCommercial-NoDerivs License"></a> <a href="http://www.photodropper.com/photos/" target="_blank">photo</a> credit: <a href="http://www.flickr.com/photos/22498907@N02/3216489032/" target="_blank" title="Will Lion">Will Lion</a></small></div>
<p>No se trata de revivir mail/mailx o fomentar el uso de pine/alpine como MUA (Mail User Agent). Aunque alpine se sigue manteniendo muy al día. Incluso puede usar gmail como backend.</p>
<div style="clear:both"></div>
<p>Esto se trata de lo siguiente:</p>
<p>Te habrás encontrado alguna vez con un mensaje parecido a este?</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="bash codecolorer" style="white-space:nowrap">You have new mail <span class="kw1">in</span> <span class="sy0">/</span>var<span class="sy0">/</span>spool<span class="sy0">/</span>mail<span class="sy0">/</span>root</div></td></tr></tbody></table></div>
<p>Bien, con toda seguridad el sistema trata de informate algo. Generalmente son informes del demonio cron, aunque también pueden ser mensajes de e-mail, especialmente si estás en una LAN.<span id="more-252"></span></p>
<p>Para leer estos mensajes lo mejor es usar el comando <em>mail</em>, simplemente, por su sensillez de uso.</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/>12<br/></div></td><td><div class="bash codecolorer" style="white-space:nowrap">$           <span class="sy0">//</span> el signo $ representa el prompt del shell <span class="br0">(</span>no anotar<span class="br0">)</span><br/>
$ mail<br/>
<span class="sy0">&amp;</span>           <span class="sy0">//</span> prompt de mail<br/>
<span class="sy0">&amp;</span> h         <span class="sy0">//</span> lista mensajes<br/>
<span class="sy0">&amp;</span> <span class="nu0">4</span>         <span class="sy0">//</span> leer mensaje <span class="nu0">4</span><br/>
<span class="sy0">&amp;</span> +         <span class="sy0">//</span> leer siguiente<br/>
<span class="sy0">&amp;</span> -         <span class="sy0">//</span> leer anterior<br/>
<span class="sy0">&amp;</span> d <span class="nu0">2</span>-<span class="nu0">5</span>     <span class="sy0">//</span> borra mensajes <span class="nu0">2</span> al <span class="nu0">5</span><br/>
<span class="sy0">&amp;</span> d <span class="nu0">1</span> <span class="nu0">5</span> <span class="nu0">6</span>   <span class="sy0">//</span> borra mensajes <span class="nu0">1</span> <span class="nu0">5</span> y <span class="nu0">6</span><br/>
<span class="sy0">&amp;</span> q         <span class="sy0">//</span> salir y eliminar mensajes borrados<br/>
<span class="sy0">&amp;</span> x         <span class="sy0">//</span> salir sin eliminar mensajes borrados<br/>
<span class="sy0">&amp;</span> ?         <span class="sy0">//</span> ayuda</div></td></tr></tbody></table></div>
<p><em>mail</em> no viene en Zenwalk. Pero se puede instalar fácilmente:</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/></div></td><td><div class="bash codecolorer" style="white-space:nowrap"><span class="co0"># netpkg no es efectivo con sudo porque al instalar nuevos paquetes</span><br/>
<span class="co0"># se deben ejecutar varias acciones (sudo permite sólo una)</span><br/>
<span class="kw2">su</span><br/>
...<br/>
netpkg mailx</div></td></tr></tbody></table></div>
<p>Sí se encuentra en RHEL/Centos/Fedora y me inagino que en toda distro de varios CDs. Y con toda seguridad en cualquier Unix.</p>
<div class="wp-caption aligncenter" id="attachment_260" style="width: 310px"><a href="img/e5b8406f4d.png"><img alt="mail en linux" class="size-medium wp-image-260" height="205" loading="lazy" src="img/f1faed9927.png" title="linuxmail" width="300"/></a><p class="wp-caption-text">mail en linux</p></div>
<p>Bueno, si estás en modo consola porque no usar <em>mail</em> para enviar mensajes sencillos?</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/></div></td><td><div class="bash codecolorer" style="white-space:nowrap">$ mail <span class="re5">-s</span> <span class="st0">"Título de mensaje"</span> muchachines<span class="sy0">@</span>email.com <span class="br0">[</span>Enter<span class="br0">]</span><br/>
hola muchachines <span class="br0">[</span>Enter<span class="br0">]</span><br/>
cómo estan esos <span class="br0">[</span>Enter<span class="br0">]</span><br/>
shaolin <span class="br0">[</span>CTRL-D<span class="br0">]</span><br/>
Cc: <span class="br0">[</span>Enter<span class="br0">]</span><br/>
$</div></td></tr></tbody></table></div>
<p>Seguro que te responden de inmediato.</p>
<p class="nk-meta">Publicado en nomikos.info · recuperado de <a href="https://web.archive.org/web/20090930192714/http://nomikos.info/2009/04/29/uso-de-comando-mail-en-linux.html">Wayback Machine</a> (página archivada) · <a href="../../2009.html">más posts de 2009</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2009-04-28-uso-de-su-y-sudo-para-simular-al-usuario-root/index.html">← Uso de su y sudo para simular al usuario root</a><a class="next" href="../2009-04-30-desvarios-de-un-bloguito/index.html">Desvarios de un bloguito →</a></nav>
</div>
