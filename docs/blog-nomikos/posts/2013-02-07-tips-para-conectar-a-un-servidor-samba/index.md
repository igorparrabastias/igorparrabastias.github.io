---
title: "Tips para conectar a un servidor samba."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a class="on" href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Feb</span><span class="d">7</span><span class="y">2013</span></div><h1 class="nk-title">Tips para conectar a un servidor samba.<small>7 de febrero de 2013 · nomikos.org</small></h1></div>
<div class="nk-story">
<p>Algunas ideas para tener en cuenta al conectar a un servidor samba para evitar errores de autentificación como:</p>
<div class="codecolorer-container text blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/></div></td><td><div class="text codecolorer">$ smbclient //192.168.1.x/www -U nomikos<br/>
WARNING: The security=share option is deprecated<br/>
Enter nomikos's password: <br/>
Anonymous login successful<br/>
Domain=[WORKGROUP] OS=[Unix] Server=[Samba 3.5.6]<br/>
tree connect failed: NT_STATUS_ACCESS_DENIED</div></td></tr></tbody></table></div>
<h2>En el lado servidor</h2>
<p></p>
<div class="codecolorer-container text blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/>12<br/>13<br/>14<br/>15<br/>16<br/>17<br/>18<br/>19<br/>20<br/>21<br/>22<br/>23<br/>24<br/>25<br/></div></td><td><div class="text codecolorer">// /etc/samba/smb.conf <br/>
####### Authentication #######<br/>
# "security = user" is always a good idea. This will require a Unix account<br/>
# in this server for every user accessing the server. See<br/>
# /usr/share/doc/samba-doc/htmldocs/Samba3-HOWTO/ServerType.html<br/>
# in the samba-doc package for details.<br/>
security = user<br/>
[www]<br/>
  comment = www directory<br/>
  path = /var/www<br/>
  valid users = @nomikos<br/>
  force group = nomikos<br/>
  create mask = 0660<br/>
  directory mask = 0771<br/>
  writable = yes<br/>
<br/>
// dar password al usuario permitido<br/>
# smbpasswd nomikos<br/>
New SMB password:<br/>
Retype new SMB password:<br/>
<br/>
// reiniciar samba<br/>
# /etc/init.d/samba restart<br/>
Stopping Samba daemons: nmbd smbd.<br/>
Starting Samba daemons: nmbd smbd.</div></td></tr></tbody></table></div>
<h2>En el lado cliente</h2>
<p></p>
<div class="codecolorer-container text blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/></div></td><td><div class="text codecolorer">// conectar usando el usuario permitido y su pasword<br/>
$ smbclient //192.168.1.x/www -U nomikos<br/>
WARNING: The security=share option is deprecated<br/>
Enter nomikos's password: <br/>
Domain=[WORKGROUP] OS=[Unix] Server=[Samba 3.5.6]<br/>
smb: &gt;</div></td></tr></tbody></table></div>
<h2>Montar samba en el árbol de archivos</h2>
<p></p>
<div class="codecolorer-container text blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/>12<br/>13<br/>14<br/></div></td><td><div class="text codecolorer">// crear un punto de montaje<br/>
$ sudo mkdir /mnt/smb<br/>
<br/>
// montar<br/>
$ sudo smbmount //192.168.1.x/www /mnt/smb<br/>
Password: <br/>
mount error(13): Permission denied<br/>
Refer to the mount.cifs(8) manual page (e.g. man mount.cifs)<br/>
<br/>
// debes especificar el usuario permitido!<br/>
$ sudo smbmount //192.168.1.x/www /mnt/smb -o user=nomikos<br/>
Password: <br/>
$ ls /mnt/smb/<br/>
mis-archivos</div></td></tr></tbody></table></div>
<p>No related posts.</p>
<p class="nk-meta">Publicado en nomikos.org · recuperado de <a href="https://web.archive.org/web/20140626151253/http://nomikos.org/2013/02/tips-para-conectar-a-un-servidor-samba/">Wayback Machine</a> (página archivada) · <a href="../../2013.html">más posts de 2013</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2013-01-28-checkgmail-error-200-ok-solucion-definitiva/index.html">← CheckGmail Error: 200 OK – Solución definitiva.</a><a class="next" href="../2013-02-09-git-solucionando-conflictos/index.html">Git: Solucionando conflictos. →</a></nav>
</div>
