---
title: "SSH autologin en servidores 1and1"
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a class="on" href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Mar</span><span class="y">2014</span></div><h1 class="nk-title">SSH autologin en servidores 1and1<small>marzo de 2014 · nomikos.org</small></h1></div>
<div class="nk-story">
<p>1and1 tiene un sistema muy particular de acceso via SSH, parece más seguro, pero es un coñazo en todo caso. Lo odio.</p>
<p>Como root haz:</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/></div></td><td><div class="bash codecolorer"><span class="kw2">mkdir</span> <span class="sy0">/</span>var<span class="sy0">/</span>www<span class="sy0">/</span>vhosts<span class="sy0">/</span>youruser<span class="sy0">/</span>.ssh<br/>
<span class="kw2">vi</span> <span class="sy0">/</span>var<span class="sy0">/</span>www<span class="sy0">/</span>vhosts<span class="sy0">/</span>youruser<span class="sy0">/</span>.ssh<span class="sy0">/</span>authorized_keys2<br/>
<span class="sy0">//</span> pega tu llave pública<br/>
<span class="kw2">chmod</span> <span class="nu0">700</span> <span class="sy0">/</span>var<span class="sy0">/</span>www<span class="sy0">/</span>vhosts<span class="sy0">/</span>youruser<span class="sy0">/</span>.ssh<br/>
<span class="kw2">chmod</span> <span class="nu0">600</span> <span class="sy0">/</span>var<span class="sy0">/</span>www<span class="sy0">/</span>vhosts<span class="sy0">/</span>youruser<span class="sy0">/</span>.ssh<span class="sy0">/</span>authorized_keys2<br/>
<span class="kw2">chown</span> <span class="re5">-R</span> youruser <span class="sy0">/</span>var<span class="sy0">/</span>www<span class="sy0">/</span>vhosts<span class="sy0">/</span>youruser<span class="sy0">/</span>.ssh</div></td></tr></tbody></table></div>
<p>Ahora ya puedes hacer:</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="bash codecolorer"><span class="kw2">ssh</span> youruser<span class="sy0">@</span>host</div></td></tr></tbody></table></div>
<p><a href="img/2357d7ace8.png"><img alt="ssh - 03262014 - 02:21:23 PM" class="aligncenter size-medium wp-image-2592" height="180" loading="lazy" src="img/663a78fef7.png" width="300"/></a></p>
<p>No related posts.</p>
<p class="nk-meta">Publicado en nomikos.org · recuperado de <a href="https://web.archive.org/web/20140625110016/http://nomikos.org/2014/03/ssh-autologin-en-servidores-1and1-3/">Wayback Machine</a> (página archivada) · <a href="../../2014.html">más posts de 2014</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2014-03-00-reportar-como-spam-correo-basura-toda-invitacion-redes-que-quieres-evitar-pertenecer/index.html">← Reportar como spam (correo basura) toda invitación a redes que no quieres evitar pertenecer.</a><a class="next" href="../2014-04-00-acerca-del-fallo-heartbleed/index.html">Acerca del fallo Heartbleed. →</a></nav>
</div>
