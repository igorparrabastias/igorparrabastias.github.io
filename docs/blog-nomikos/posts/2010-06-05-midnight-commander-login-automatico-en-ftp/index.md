---
title: "midnight-commander – login automático en FTP usando .netrc"
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a class="on" href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Jun</span><span class="d">5</span><span class="y">2010</span></div><h1 class="nk-title">midnight-commander – login automático en FTP usando .netrc<small>5 de junio de 2010 · nomikos.info</small></h1></div>
<div class="nk-story">
<p>Crea un archivo oculto de configuración <em>.netrc</em> en tu directorio personal con permisos de acceso privado (read/write sólo para el dueño).</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="bash codecolorer"><span class="kw2">touch</span> ~<span class="sy0">/</span>.netrc <span class="sy0">&amp;&amp;</span> <span class="kw2">chmod</span> <span class="nu0">600</span> ~<span class="sy0">/</span>.netrc</div></td></tr></tbody></table></div>
<p>Ingresa en .netrc estos datos: sitioftp, usuario, password de la siguiente manera:</p>
<div class="codecolorer-container vim blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/></div></td><td><div class="vim codecolorer"><span class="sy0">$</span> <span class="kw2">vi</span> <span class="sy0">~/.</span>netrc<br/>
machine sitioftp login usuario password password</div></td></tr></tbody></table></div>
<p><a href="img/a1a36ebc35.png"><img alt="" class="aligncenter size-full wp-image-1364" height="279" loading="lazy" src="img/a1a36ebc35.png" title="midnight-commander-ftp4" width="632"/></a></p>
<p>Luego cuando en <em>mc</em> hagas un acceso FTP anónimo (en línea de comando de mc: cd ftp://sitioftp) leerá este archivo para obtener los datos requeridos para la conexión.</p>
<p>En <em>mc</em> haces una conexión anónima diciendo <em>cd</em>, <em>ftp://</em>, <em>nombre del sitio ftp</em>:</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="bash codecolorer"><span class="kw3">cd</span> <span class="kw2">ftp</span>:<span class="sy0">//</span>sitioftp</div></td></tr></tbody></table></div>
<p>Un a ayuda muy buena sobre netrc en <a href="http://www.mavetju.org/unix/netrc.php" target="_blank">How to use ftp in combination with .netrc</a></p>
<hr/>
<p>El uso de .netrc se especifica en el menú de <em>mc</em>: Options &gt; Virtual FS… Aunque debiera estar habilitado por defecto.</p>
<p><a href="img/d76736d8b0.png"><img alt="" class="aligncenter size-full wp-image-1366" height="381" loading="lazy" src="img/d76736d8b0.png" title="midnight-commander-ftp5" width="632"/></a></p>
<p><strong>Depurando conexión</strong></p>
<p>Si hay problemas puedes revisar más fácilmente los pasos que pueden estar fallando realizando una conexión directa con el comando <em>ftp </em>:</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/>12<br/>13<br/>14<br/>15<br/>16<br/>17<br/>18<br/>19<br/>20<br/>21<br/></div></td><td><div class="bash codecolorer">$ <span class="kw2">ftp</span> <span class="re5">-d</span> sitioftp<br/>
Connected to sitioftp<br/>
<span class="nu0">220</span>---------- Welcome to Pure-FTPd <span class="br0">[</span>privsep<span class="br0">]</span> <span class="br0">[</span>TLS<span class="br0">]</span> <span class="re5">----------</span><br/>
<span class="nu0">220</span>-You are user number <span class="nu0">4</span> of <span class="nu0">50</span> allowed.<br/>
<span class="nu0">220</span>-Local <span class="kw1">time</span> is now <span class="nu0">20</span>:<span class="nu0">32</span>. Server port: <span class="nu0">21</span>.<br/>
<span class="nu0">220</span>-IPv6 connections are also welcome on this server.<br/>
<span class="nu0">220</span> You will be disconnected after <span class="nu0">15</span> minutes of inactivity.<br/>
<span class="kw2">ftp</span>: setsockopt: Bad <span class="kw2">file</span> descriptor<br/>
---<span class="sy0">&gt;</span> USER usuario<br/>
<span class="nu0">331</span> User usuario OK. Password required<br/>
---<span class="sy0">&gt;</span> PASS XXXX<br/>
<span class="nu0">230</span>-User usuario has group access to: usuario<br/>
<span class="nu0">230</span> OK. Current restricted directory is <span class="sy0">/</span><br/>
---<span class="sy0">&gt;</span> SYST<br/>
<span class="nu0">215</span> UNIX Type: L8<br/>
Remote system <span class="kw3">type</span> is UNIX.<br/>
Using binary mode to transfer files.<br/>
<span class="kw2">ftp</span><span class="sy0">&gt;</span> bye<br/>
---<span class="sy0">&gt;</span> QUIT<br/>
<span class="nu0">221</span>-Goodbye. You uploaded <span class="nu0">0</span> and downloaded <span class="nu0">0</span> kbytes.<br/>
<span class="nu0">221</span> Logout.</div></td></tr></tbody></table></div>
<hr/><p><h2>Posts relacionados:</h2><ol><li><a href="../2010-06-04-midnight-commander-ftpsecure-ftp/index.html" rel="bookmark" title="Permanent Link: midnight-commander – FTP/Secure FTP">midnight-commander – FTP/Secure FTP</a></li>
<li><a href="../2010-05-25-listando-directorios-con-tree-sin-olvidar-a-midnight-commander-en-la-linea-de-comandos/index.html" rel="bookmark" title="Permanent Link: Listando directorios con tree (sin olvidar a midnight-commander) en la línea de comandos.">Listando directorios con tree (sin olvidar a midnight-commander) en la línea de comandos.</a></li>
<li><a href="../2009-05-30-uso-del-administrador-de-archivos-midnight-commander-y-gnome-commander-en-linux-tutorial/index.html" rel="bookmark" title="Permanent Link: Uso del administrador de archivos “midnight-commander” y “gnome-commander” en linux – Tutorial.">Uso del administrador de archivos “midnight-commander” y “gnome-commander” en linux – Tutorial.</a></li>
</ol></p>
<p class="nk-meta">Publicado en nomikos.info · recuperado de <a href="https://web.archive.org/web/20100610025854/http://nomikos.info/2010/06/05/midnight-commander-%E2%80%93-login-automatico-en-ftp.html">Wayback Machine</a> (página archivada) · <a href="../../2010.html">más posts de 2010</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2010-06-05-sobreescribiendo-archivos-de-solo-lectura-en-vi/index.html">← Sobreescribiendo archivos de sólo lectura en vi.</a><a class="next" href="../2010-06-06-campos-extras-en-buddypress/index.html">Campos extras en buddypress →</a></nav>
</div>
