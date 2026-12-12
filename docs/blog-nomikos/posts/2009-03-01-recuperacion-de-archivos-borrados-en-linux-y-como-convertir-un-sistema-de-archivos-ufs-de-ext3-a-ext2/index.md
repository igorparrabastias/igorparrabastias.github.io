---
title: "Recuperación de archivos borrados en linux y cómo convertir un sistema de archivos UFS de ext3 a ext2"
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a class="on" href="../../2009.html">2009</a><a href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Mar</span><span class="d">1</span><span class="y">2009</span></div><h1 class="nk-title">Recuperación de archivos borrados en linux y cómo convertir un sistema de archivos UFS de ext3 a ext2<small>1 de marzo de 2009 · nomikos.info</small></h1></div>
<div class="nk-story">
<div class="photodropper"><a href="http://www.flickr.com/photos/10729228@N07/3383316089/" target="_blank" title="Centos"><img alt="IMG_5181" border="0" loading="lazy" src="img/7edeb43e0e.jpg"/></a><br/><small><a href="http://creativecommons.org/licenses/by-nc-nd/2.0/" target="_blank" title="Attribution-NonCommercial-NoDerivs License"></a> <a href="http://www.photodropper.com/photos/" target="_blank">photo</a> credit: <a href="http://www.flickr.com/photos/10729228@N07/3383316089/" target="_blank" title="simonbouchard">simonbouchard</a></small></div>
<h2>Introducción</h2>
<p>Asi que lo borraste y ahora lo quieres de vuelta? Seguro que no. Debe haber sido un error. Echarse para atrás no lo hacemos los machotes ni las mujeres güenonas.</p>
<p>Pasa que cuando te estas toda una tarde robándole a alguien su discografia completa de Groove Armada y pasas a llevar F7 en el  y que de puro capo no + tienes desconectado el “confirm before delete”, claro te dices: “cáspita, p q soy g”.</p>
<div style="clear:both"></div>
<p>No era la primera vez que asi me reprendía.<br/>
Lo bueno de linux es que siempre puedes tener la seguridad de que algo se puede hacer, incluso con metidas de pata gloriosas.<span id="more-116"></span></p>
<p>Primero ve al sitio de estos cabros buenos pa’ la pega <a href="http://www.cgsecurity.org/wiki/TestDisk">http://www.cgsecurity.org/wiki/TestDisk</a> y obtén tu copia GRATUITA de “TestDisk &amp; PhotoRec 6.10 (17 July 2008), Data Recovery”.</p>
<p>A la fecha de este artículo bajé la versión beta o sea: “TestDisk &amp; PhotoRec 6.11-WIP, Data Recovery”. En la versión 6.10 no encontré la opción “undelete”. Ya te está gustando Ah?</p>
<p>Para hacerla corta aqui está el link del programa que usaremos <a href="http://www.cgsecurity.org/testdisk-6.11-WIP.linux26.tar.bz2">http://www.cgsecurity.org/testdisk-6.11-WIP.linux26.tar.bz2</a>. También hay una copia para un kernel 2.4.</p>
<p>Dentro de otras particularidades de este software está la que nos interesa:</p>
<p><em>#  Undelete files from FAT, NTFS and ext2 filesystem</em></p>
<p>Asi es, “ext2 filesystem” y yo que tengo?</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/></div></td><td><div class="bash codecolorer"><span class="kw2">cat</span> <span class="sy0">/</span>etc<span class="sy0">/</span>fstab<br/>
<span class="sy0">/</span>dev<span class="sy0">/</span>hda10   <span class="sy0">/</span>   ext3    etc...</div></td></tr></tbody></table></div>
<p>Claro, cuando instalé el sistema, astutamente pensé “3 es más que 2″ asi que usé ext3.</p>
<p>Aquí hay una buena explicación de por que no se pueden recucuperar archivos en ext3 <a href="http://lindesk.com/2009/01/recovering-deleted-data-linux-ext3-filesystem-use-trash-can/">http://lindesk.com/2009/01/recovering-deleted-data-linux-ext3-filesystem-use-trash-can/</a>.</p>
<p>Al parecer es un sistema de archivos más apropiado para servidores en los cuales se quiere evitar al máximo la fragmentación de sus archivos. Cuando queda un espacio libre es inmediatamente ocupado por otros datos impidiendo así la recuperación de los anteriores que son sobrescritos.  Por otro lado ext3 es más seguro en cuanto a la integridad de los datos, salvaguardándolos muy bien , por ejemplo, en un corte de energía. (En este caso siempre puedes usar e2fsck para chequear un sistema ext2 (desmontado)). Esta integridad la logra mediane un sistema de transacciones llamado “journaling”</p>
<p>Cuando transformas ext 2 a ext3 dices:</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/></div></td><td><div class="bash codecolorer"><span class="co0"># afina mi file system 2 agregándole journaling</span><br/>
tune2fs <span class="re5">-O</span> +has_journal <span class="sy0">/</span>dev<span class="sy0">/</span>hda10</div></td></tr></tbody></table></div>
<p>Eso es un sistema ext3, ext2 más transacciones (<a href="http://es.wikipedia.org/wiki/Journaling">journaling</a>.). Las transacciones son muy fáciles de entender y ya las conocerás si has usado tablas innodb en MySQL:</p>
<p>Por ejemplo, este blog no usa transacciones por que la importancia de su contenido no lo amerita, Un post se graba o no se graba. Si no se graba debido a alguna falla, puedes intentarlo mas tarde. En cambio cuando sacas plata de un cajero, estarias muy molesto si el banco registra el retiro, luego el sistema falla y tu no alcanzas ni a ver los billetes. Eso no ocurre bajo una transacción. Si el proceso falla en alguna parte, la base de datos mantiene el estado anterior a ella. El costo de esta seguridad es velocidad y espacio.</p>
<p>Así que teniendo claro esto del <i>journaling</i> es un muy buen comienzo para entender la diferencia entre ambos sistemas de archivos.</p>
<blockquote><p>Todos estos trajines con el sistema de archivos son muy delicados. Hay que tener varias cosas en cuenta y atender todas las advertencias que el mismo sistema dá. Estudiar los comandos ante de usarlos con <i>man command</i> y leer buenas fuentes: <a href="http://es.wikipedia.org/wiki/Ext2">ext2</a>, <a href="http://es.wikipedia.org/wiki/Ext3">ext3</a>.</p></blockquote>
<p>So, teniendo dos pegas atrasadas y una sed no menor (entiéndase sed de sábado por la tarde) me dispuse a cambiar de file system. Aunque no tenía mucha idea de que es eso definitivamente me tiraría a huelga si no podía escuchar a los morrocotudos GA. De puro porfiado no +.</p>
<p>Mientras le metia mano a las entrañas del SO me decia “la voy a c, la voy a c”. En alguna parte había leído clarito: “Use This Software At Your Own Risk”, que según traduce la experiencia significa “si Ud. mete la pata seguro que será hasta el cogote”.</p>
<p>Ya basta de plática. A lo nuestro:</p>
<h2>Cómo convertir un sistema de archivos Unix (UFS) de ext3 a ext2</h2>
<p>Antes de proceder infórmate más de como funcionan estos comandos en tu propio sistema.</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/></div></td><td><div class="bash codecolorer"><span class="kw2">man</span> tune2fs<br/>
<span class="kw2">man</span> e2fsck</div></td></tr></tbody></table></div>
<p>Según estos muchachos <a href="http://www.troubleshooters.com/linux/ext2toext3.htm#_three2two">http://www.troubleshooters.com/linux/ext2toext3.htm#_three2two</a> los pasos a seguir son:</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/></div></td><td><div class="bash codecolorer"><span class="kw2">umount</span> <span class="sy0">/</span>dev<span class="sy0">/</span>hda10<br/>
tune2fs <span class="re5">-O</span> ^has_journal <span class="sy0">/</span>dev<span class="sy0">/</span>hda10<br/>
e2fsck <span class="sy0">/</span>dev<span class="sy0">/</span>hda10<br/>
Edit <span class="sy0">/</span>etc<span class="sy0">/</span>fstab to change <span class="sy0">/</span>dev<span class="sy0">/</span>hda10 to <span class="kw2">mount</span> <span class="kw3">type</span> ext2<br/>
<span class="kw2">mount</span> <span class="sy0">/</span>dev<span class="sy0">/</span>hda10</div></td></tr></tbody></table></div>
<p>Excelente, también lo dicen los chicos de Red Hat (En todo caso estos pasos son genéricos).<br/>
No está de más agregar que como no puedes seguir parado si te sacas el piso a ti mismo, esto debes hacerlo desde otro dispositivo /dev que no sea el que vas a desmontar, obviamente.</p>
<p>Es decir:</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/></div></td><td><div class="bash codecolorer"><span class="kw2">sudo</span> <span class="kw2">umount</span> <span class="sy0">/</span>dev<span class="sy0">/</span>hda10<br/>
<span class="kw2">umount</span>: <span class="sy0">/</span>: device is busy</div></td></tr></tbody></table></div>
<p>O sea, el sistema te dice: estoy ocupado ejecutando linux! dummy…</p>
<p>En cambio si tienes tus archivos en otra partición, esa sí la puedes desmontar sin nigún problema, como lo harías con tu pendrive, por ejemplo.</p>
<p>Quieres hacer algo emocionante!</p>
<h2>Cambiar a nivel de ejecución 1: init1</h2>
<p>Esto es como ir al superconciente de tu sistema operativo. En el nivel 1 sólo operan los sistemas básicos de linux y sólo atiende a un usuario y en forma aislada de otros computadores. Por esto no hay servicios de red ni se ejecutan programas en segundo plano (demonios). Puedes interactuar con él a través de la linea de comandos y sólo habiendo asumido previamente privilegios de root.</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/></div></td><td><div class="bash codecolorer"><span class="co0"># asumir privilegios de root en forma persistente (-i).</span><br/>
<span class="co0"># abandonas estos privilegios usando el comando exit</span><br/>
<span class="kw2">sudo</span> <span class="re5">-i</span><br/>
<br/>
<span class="co0"># antes de ejecutar init 1 ten presente que serán terminados todos</span><br/>
<span class="co0"># los procesos en niveles superiores a 1 como servidores y escritorio</span><br/>
init <span class="nu0">1</span></div></td></tr></tbody></table></div>
<p>Entonces, ahora díle que desmonte su sistema de almacenamiento principal que en este caso nombramos como /dev/hda10.</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/>12<br/>13<br/>14<br/>15<br/>16<br/></div></td><td><div class="bash codecolorer"><span class="kw2">umount</span> <span class="sy0">/</span>dev<span class="sy0">/</span>hda10<br/>
<span class="co0"># lo hará limpiamente.</span><br/>
<br/>
<span class="co0"># retirar journal (ext3)</span><br/>
tune2fs <span class="re5">-O</span> ^has_journal <span class="sy0">/</span>dev<span class="sy0">/</span>hda10<br/>
<br/>
<span class="co0"># chequear file system</span><br/>
<span class="co0"># si todo va bien debe responder con "clean"</span><br/>
e2fsck <span class="sy0">/</span>dev<span class="sy0">/</span>hda10<br/>
<br/>
<span class="co0"># edita /etc/fstab y cambia ext3 por ext2 para /dev/hda10</span><br/>
<span class="kw2">vi</span> <span class="sy0">/</span>etc<span class="sy0">/</span>fstab<br/>
<br/>
<span class="co0"># como estamos suponiendo que /dev/hda10 es tu partición</span><br/>
<span class="co0"># principal lo mejor será reiniciar</span><br/>
<span class="sy0">/</span>sbin<span class="sy0">/</span>shutdown <span class="re5">-r</span> now</div></td></tr></tbody></table></div>
<p>En el código anterior cambia hda10 por tu dispositivo. Podrás identificarlo con <i>cat /etc/fstab</i> y no olvides editar /etc/fstab y cambiar ext3 por ext2. Y muy, muy importante, no olvides ejecutar también <i>e2fsck /dev/hda10</i>.</p>
<p>(luego continuamos, tengo que hacerle cariño al gato)</p>
<hr/><p><h2>Posts relacionados:</h2><ol><li><a href="../2010-05-25-como-leermontar-isomdf-en-linux/index.html" rel="bookmark" title="Permanent Link: Cómo leer/montar ISO/MDF en linux">Cómo leer/montar ISO/MDF en linux</a></li>
<li><a href="../2009-05-30-uso-del-administrador-de-archivos-midnight-commander-y-gnome-commander-en-linux-tutorial/index.html" rel="bookmark" title='Permanent Link: Uso del administrador de archivos "midnight commander" y "gnome-commander" en linux – Tutorial'>Uso del administrador de archivos "midnight commander" y "gnome-commander" en linux – Tutorial</a></li>
</ol></p>
<p class="nk-meta">Publicado en nomikos.info · recuperado de <a href="https://web.archive.org/web/20100603044248/http://nomikos.info/2009/03/01/recuperacion-de-archivos-borrados-en-linux-y-como-convertir-un-sistema-de-archivos-ufs-de-ext3-a-ext2.html">Wayback Machine</a> (página archivada) · <a href="../../2009.html">más posts de 2009</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2009-02-20-reutilizacion-de-comandos-en-bash-con-history-y-fc/index.html">← Reutilización de comandos en bash con history y fc</a><a class="next" href="../2009-03-04-la-ultima-pregunta-isaac-asimov/index.html">LA ULTIMA PREGUNTA – Isaac Asimov →</a></nav>
</div>
