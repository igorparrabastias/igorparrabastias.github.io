---
title: "Instalar Windows XP / Vista después de Linux. MBR"
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a class="on" href="../../2009.html">2009</a><a href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Jul</span><span class="d">1</span><span class="y">2009</span></div><h1 class="nk-title">Instalar Windows XP / Vista después de Linux. MBR<small>1 de julio de 2009 · nomikos.info</small></h1></div>
<div class="nk-story">
<div class="photodropper"><a href="http://www.flickr.com/photos/49503165415@N01/184372/" target="_blank" title="Windows XP SP2"><img alt="Windows XP SP2" border="0" loading="lazy" src="img/2787719ca7.jpg"/></a><br/><small><a href="http://creativecommons.org/licenses/by-nc-sa/2.0/" target="_blank" title="Attribution-NonCommercial-ShareAlike License"></a> <a href="http://www.photodropper.com/photos/" target="_blank">photo</a> credit: <a href="http://www.flickr.com/photos/49503165415@N01/184372/" target="_blank" title="leff">leff</a></small></div>
<p>Hay un problema clásico en el mundo de los usuarios que necesitan tener MS-Windows en un sistema de partida dual (dual boot system) con Linux habiendo sido instalado primero.</p>
<p>Hay muchas razones para instalar XP/Vista después de Linux. Tú ya lo sabrás, por eso está aquí. En mi caso, ya tenía una partición para Windows 98 –así es, el venerable y azulado Win98 en el siglo XXI. En ningún sistema operativo que ese correrás mejor Quake I o Blood I y en general todo lo I. Cresta, ya me estoy sintiendo también I y del siglo pasado…</p>
<div style="clear:both"></div>
<p>Así que, siendo necesario actualizarse en cuanto a juegos, pensé que sería encachado relajarse acechando a un tipo durante media hora –mientras piensas, por supuesto, en como continuar desarrollando ese script de lujo en que trabajas– para luego ponerle un certero tunazo desde 1 km. de distancia y rápidamente darle al botón de reinicio y volver al “real duty”. Si, por supuesto que hablamos de “Tom Clancy’s Ghost Recon” en modo sniper.</p>
<p>A todo esto Tom Clancy es el autor de las novelas cuyo protagonista es el famoso analista de la CIA Jack Ryan. Películas: “A la caza del Octuble rojo –con Sean Connery”, “Juego de patriotas”, “La suma de todos los miedos”, etcetera… a que no lo sabías? Juegos: “Ghost Recon”, “Rainbow Six”, etcetera.</p>
<p>Bueno, si quieres jugar, usas MS-Windows. Si, también sirve para escribir cartas, chatear y ver porno en la web. Pero hasta el más recalcitrante colega anti-MS estará de acuerdo en que es una excelente plataforma para juegos.</p>
<p>Y casi caigo de nuevo en el error de instalar Win olvidando que sobreescribirá el MBR (Master Boot Record: Registro maestro de arranque). Este registro es independiente de las particiones y se encuentra en el principio/centro del disco. <span id="more-596"></span></p>
<h2>Crear y guardar copia del MBR</h2>
<p>Ok, para terminar esto veamos los pasos:</p>
<p>Lo que vamos a hacer es crear y guardar una copia en un lugar seguro del sector de arranque del disco principal o MBR. En mi caso lo guardo en el directorio /root del mismo disco. Tambien puedes guardarlo en un pendrive u otro dispositivo de almacenamiento segundario (o mejor en ambos).</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/>12<br/>13<br/>14<br/>15<br/>16<br/>17<br/>18<br/></div></td><td><div class="bash codecolorer" style="white-space:nowrap"><span class="co0"># aprender sobre comando dd</span><br/>
<span class="br0">[</span>14:48:26 nomikos<span class="sy0">@</span>zenwalk<span class="br0">]</span>$ <span class="kw2">dd</span> <span class="re5">--help</span><br/>
Usage: <span class="kw2">dd</span> <span class="br0">[</span>OPERAND<span class="br0">]</span>...<br/>
  or:  <span class="kw2">dd</span> OPTION<br/>
Copy a <span class="kw2">file</span>, converting and formatting according to the operands.<br/>
<br/>
  <span class="re2">bs</span>=BYTES        force <span class="re2">ibs</span>=BYTES and <span class="re2">obs</span>=BYTES<br/>
  <span class="re2">cbs</span>=BYTES       convert BYTES bytes at a <span class="kw1">time</span><br/>
  <span class="re2">conv</span>=CONVS      convert the <span class="kw2">file</span> <span class="kw2">as</span> per the comma separated symbol list<br/>
  <span class="re2">count</span>=BLOCKS    copy only BLOCKS input blocks<br/>
... etc. ...<br/>
<br/>
<span class="co0"># asumir root</span><br/>
$ <span class="kw2">su</span> <span class="br0">[</span>ENTER<span class="br0">]</span><br/>
password:<br/>
<br/>
<span class="co0"># copiar MBR a /root</span><br/>
$ <span class="kw2">dd</span> <span class="kw1">if</span>=<span class="sy0">/</span>dev<span class="sy0">/</span>sda <span class="re2">of</span>=<span class="sy0">/</span>root<span class="sy0">/</span>MBR-backup.img <span class="re2">bs</span>=512 <span class="re2">count</span>=<span class="nu0">1</span></div></td></tr></tbody></table></div>
<p>Ahora puedes instalar Win. Cuando vuelvas a arrancar, éste habrá sobrescrito tu MBR. Bien, nosotros sobrescribiremos de vuelta nuestra versión guardada.</p>
<p>Necesitaremos arrancar con alguna versión ligera de linux que nos permita ejecutar los siguientes comandos. Yo he usado <a href="http://gparted.sourceforge.net/livecd.php" target="_blank">http://gparted.sourceforge.net/livecd.php</a>. </p>
<p>Tan sólo reinicia y elige boot desde el CD/pendrive/ZIP que contiene gparted live o cualquier linux que permita abrir un terminal sin tener que instalarlo. Sólo es para lo siguiente:</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/>12<br/>13<br/>14<br/>15<br/>16<br/>17<br/>18<br/>19<br/>20<br/>21<br/>22<br/>23<br/>24<br/>25<br/>26<br/>27<br/>28<br/>29<br/>30<br/>31<br/>32<br/>33<br/>34<br/>35<br/>36<br/>37<br/>38<br/>39<br/>40<br/></div></td><td><div class="bash codecolorer" style="white-space:nowrap"><span class="co0"># crea un punto de montaje para tu disco principal</span><br/>
$ <span class="kw2">mkdir</span> <span class="sy0">/</span>mbr<br/>
<br/>
<span class="co0"># monta la partición que contiene /root</span><br/>
$ <span class="kw2">mount</span> <span class="sy0">/</span>dev<span class="sy0">/</span>sda4 <span class="sy0">/</span>mbr<br/>
<br/>
<span class="co0"># si no sabes que particiones tienes ejecuta</span><br/>
<span class="co0"># alguno de los siguientes comandos</span><br/>
<span class="kw2">cat</span> <span class="sy0">/</span>etc<span class="sy0">/</span>fstab<br/>
<span class="kw2">cat</span> <span class="sy0">/</span>proc<span class="sy0">/</span>partitions<br/>
<span class="sy0">/</span>sbin<span class="sy0">/</span>fdisk <span class="re5">-l</span><br/>
<br/>
<span class="co0"># yo prefiero este que muestra el uso de espacio en</span><br/>
<span class="co0"># cada partición y además sus puntos de montaje</span><br/>
<span class="br0">[</span>21:32:02 nomikos<span class="sy0">@</span>zenwalk<span class="br0">]</span>$ <span class="kw2">df</span> <span class="re5">-h</span><br/>
Filesystem            Size  Used Avail Use<span class="sy0">%</span> Mounted on<br/>
<span class="sy0">/</span>dev<span class="sy0">/</span>sda4             4.8G  4.1G  679M  87<span class="sy0">%</span> <span class="sy0">/</span><br/>
<span class="sy0">/</span>dev<span class="sy0">/</span>sda5             4.8G  4.7G   71M  99<span class="sy0">%</span> <span class="sy0">/</span>home<br/>
<span class="sy0">/</span>dev<span class="sy0">/</span>sdb1              75G   39G   37G  52<span class="sy0">%</span> <span class="sy0">/</span>mnt<span class="sy0">/</span>disk2<br/>
<span class="sy0">/</span>dev<span class="sy0">/</span>sda1              20G   11G  9.2G  54<span class="sy0">%</span> <span class="sy0">/</span>mnt<span class="sy0">/</span>win98<br/>
<span class="sy0">/</span>dev<span class="sy0">/</span>sda8             7.6G  7.5G     0 100<span class="sy0">%</span> <span class="sy0">/</span>mnt<span class="sy0">/</span>zen0<br/>
<span class="sy0">/</span>dev<span class="sy0">/</span>sda9             2.7G  671M  1.9G  27<span class="sy0">%</span> <span class="sy0">/</span>tmp<br/>
<span class="sy0">/</span>dev<span class="sy0">/</span>sda7             9.8G   16M  9.8G   1<span class="sy0">%</span> <span class="sy0">/</span>usr<span class="sy0">/</span><span class="kw3">local</span><br/>
<span class="sy0">/</span>dev<span class="sy0">/</span>sda6             4.8G  4.6G  207M  <span class="nu0">96</span><span class="sy0">%</span> <span class="sy0">/</span>var<span class="sy0">/</span>www<br/>
<span class="co0"># en este caso asumo que /root está</span><br/>
<span class="co0"># en el directorio raiz /</span><br/>
<br/>
<span class="co0"># ir a /root</span><br/>
$ <span class="kw3">cd</span> <span class="sy0">/</span>mbr<span class="sy0">/</span>root<br/>
<br/>
<span class="co0"># copiar nuestro backup al MBR </span><br/>
<span class="co0"># no te equivoques en el orden!</span><br/>
<span class="co0"># if = input file, of = output file</span><br/>
$ <span class="kw2">dd</span> <span class="kw1">if</span>=MBR-backup.img <span class="re2">of</span>=<span class="sy0">/</span>dev<span class="sy0">/</span>sda <span class="re2">bs</span>=512 <span class="re2">count</span>=1<br/>
1+0 records <span class="kw1">in</span><br/>
<span class="nu0">1</span>+<span class="nu0">0</span> records out<br/>
<span class="nu0">512</span> bytes <span class="br0">(</span><span class="nu0">512</span> B<span class="br0">)</span> copied, <span class="nu0">0.0115749</span> s, <span class="nu0">44.2</span> kB<span class="sy0">/</span>s<br/>
<br/>
<span class="co0"># reiniciar</span><br/>
$ shutdown <span class="re5">-r</span> now</div></td></tr></tbody></table></div>
<p>Ahora debiera andar todo como antes, presentando el gestor de arranque que tengas instalado lilo/grub. Ahora sería bueno configurar estos gestores para incluir la nueva opción de arranque  para Win. Pero eso merece otro post.</p>
<p class="nk-meta">Publicado en nomikos.info · recuperado de <a href="https://web.archive.org/web/20100312082521/http://nomikos.info/2009/07/01/instalar-windows-xp-vista-despues-de-linux-mbr-boot.html">Wayback Machine</a> (página archivada) · <a href="../../2009.html">más posts de 2009</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2009-06-27-cuanto-puedes-hacer-con-1-kb-de-ram/index.html">← Cuanto puedes hacer con 1 Kb de RAM  en un ZX81 Home computer</a><a class="next" href="../2009-07-14-creacion-de-urls-personalizados-para-plugins-de-wordpress-wp-rewrite/index.html">Creación de URLs personalizados para plugins de wordpress. →</a></nav>
</div>
