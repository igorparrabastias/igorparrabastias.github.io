---
title: "midnight-commander - FTP/Secure FTP"
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a class="on" href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Jun</span><span class="d">4</span><span class="y">2010</span></div><h1 class="nk-title">midnight-commander - FTP/Secure FTP<small>4 de junio de 2010 · nomikos.org</small></h1></div>
<div class="nk-story">
<p>Un post sobre midnight-commander <a href="../2009-05-30-uso-del-administrador-de-archivos-midnight-commander-y-gnome-commander-en-linux-tutorial/index.html">Uso del administrador de archivos “midnight commander” y “gnome-commander” en linux – Tutorial.</a> de hace ya un año atrajo muchos visitantes y nunca pude terminarlo. Asi que ahora voy a escribir varios posts cortos dedicados cada uno a sus principales funcionalidades –que el pingüino nos acompañe.</p>
<hr/>
<p>FTP en <em>mc</em> es super rápido y puedes ejecutar varios comandos remotamente como cambiar permisos. Como <em>mc</em> tiene 2 ventanas puedes copiar archivos fácilmente  hacia y desde el sitio remoto. Para copiar usas [F5], para mover [F6], etc… Fíjate en la última línea de <em>mc</em> para guiarte.</p>
<h2>Login:</h2>
<p><div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/></div></td><td><div class="bash codecolorer"><span class="co0"># ejecutar midnight-commander</span><br/>
$ mc<br/>
<span class="co0"># FTP link</span><br/>
<span class="br0">[</span>F9<span class="br0">]</span> p<br/>
<span class="sy0">&gt;&gt;</span> enter machine name:<br/>
<span class="co0"># cualquiera de los siguientes datos sirve:</span><br/>
usuario<span class="sy0">@</span>sitioftp.com<span class="br0">[</span>ENTER<span class="br0">]</span><br/>
usuario:password<span class="sy0">@</span>sitioftp.com<span class="sy0">/</span>directorio<span class="br0">[</span>ENTER<span class="br0">]</span><br/>
usuario:password<span class="sy0">@</span>sitioftp.com:puerto<span class="sy0">/</span>directorio<span class="br0">[</span>ENTER<span class="br0">]</span></div></td></tr></tbody></table></div>
<p><a href="img/f819f3d2b2.png"><img alt="" class="aligncenter size-full wp-image-1286" height="489" loading="lazy" src="img/f819f3d2b2.png" title="midnight-commander-ftp" width="632"/></a></p>
<h2>Para guardar estos datos de acceso:</h2>
<p><div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/></div></td><td><div class="bash codecolorer"><span class="co0"># directory hotlist </span><br/>
<span class="br0">[</span>CTRL<span class="br0">]</span> <br/>
<span class="co0"># agregar a hotlist</span><br/>
a<br/>
<span class="co0"># salir de hotlist</span><br/>
c</div></td></tr></tbody></table></div>
<p>La próxima vez que quieras usar el mismo sitio FTP vas a hotlist ([CTRL] ) lo seleccionas y [ENTER].</p>
<h2>Para terminar sesión FTP :</h2>
<p><div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="bash codecolorer"><span class="kw3">cd</span></div></td></tr></tbody></table></div>
<h2>Ayuda contextual:</h2>
<p>Estando en el ingreso de datos (como en la imagen anterior) puedes solicitar ayuda con [F1]. Esto funciona sólo si el terminal lo tienes en pantalla completa (si no abrirá la ayuda del terminal y no de mc). Para solucionar esto:</p>
<h2>[F1]:</h2>
<p>Todas las funciones [F número] pueden hacerse con una combinación de [ESC][número]. entonces para ayuda [ESC][1]</p>
<p><a href="img/e26e177208.png"><img alt="" class="aligncenter size-full wp-image-1287" height="489" loading="lazy" src="img/e26e177208.png" title="midnight-commander-ftp2" width="632"/></a></p>
<h2>Cambiar permisos:</h2>
<p><div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/></div></td><td><div class="bash codecolorer"><span class="co0"># seleciona uno o varios archivos (usa [INSERT] para seleccionar)</span><br/>
<span class="br0">[</span>CTRL<span class="br0">]</span> x c</div></td></tr></tbody></table></div>
<p>En general, usa [F9] para acceder al menú superior y luego eliges la opción que quieres.</p>
<h2>Secure FTP (FTP sobre SSH.):</h2>
<p> Si tienes acceso SSH entonces puedes realizar FTP sobre SSH de un modo similar. Esto proveerá más seguridad ya que la conexión se hará sobre un canal seguro mediante encriptación.<br/>
Principalmente esto protege de enviar tu password en texto plano.<br/>
Sólo elige <em>Shell Link</em> en vez de <em>FTP Link</em>. Si no has ingresado la password te la pedirá en la línea de comando de <em>mc</em> (Penúltima línea).</p>
<p><a href="img/00ca8dfd59.png"><img alt="" class="aligncenter size-full wp-image-1290" height="483" loading="lazy" src="img/00ca8dfd59.png" title="midnight-commander-ftp3 SSH" width="632"/></a></p>
<h2>Trancas de mc</h2>
<p>Mejor lo digo al tiro para no desanimar a nadie. <em>mc</em> tiene una tranca que se manifiesta muy seguido. Y no es por culpa del programa si no de que de vez en cuando a uno se le enredan los dedos y pasa a llevar alguna tecla que para <em>mc</em> no tiene sentido. Como es un programa en modo texto  pesca cada teclaso que le envías. </p>
<p><strong>A veces pasará que el programa parece no responder</strong>. Fíjate en la línea de comando de <em>mc</em> y con toda seguridad habrán algunas letras sin sentido. Bórralas con [BACKSPACE] (La tecla que borra hacia atrás) y listo.</p>
<hr/>
<p>Continuaremos con más midnight-commander luego…</p>
<p>No related posts.</p> </p></p></p></p>
<p class="nk-meta">Publicado en nomikos.org · recuperado de <a href="https://web.archive.org/web/20140703120302/http://nomikos.org/2010/06/midnight-commander-ftpsecure-ftp/">Wayback Machine</a> (página archivada) · <a href="../../2010.html">más posts de 2010</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2010-06-03-rescatando-posts-terremoteados/index.html">← Rescatando posts terremoteados &gt; lost+found.</a><a class="next" href="../2010-06-05-herramientas-para-programacion-web-aardvark/index.html">Herramientas para programación web - Aardvark →</a></nav>
</div>
