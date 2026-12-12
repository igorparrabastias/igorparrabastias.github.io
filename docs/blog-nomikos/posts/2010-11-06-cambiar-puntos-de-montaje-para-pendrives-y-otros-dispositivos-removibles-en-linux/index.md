---
title: "Cambiar puntos de montaje para pendrives y otros dispositivos removibles en linux."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a class="on" href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Nov</span><span class="d">6</span><span class="y">2010</span></div><h1 class="nk-title">Cambiar puntos de montaje para pendrives y otros dispositivos removibles en linux.<small>6 de noviembre de 2010 · nomikos.org</small></h1></div>
<div class="nk-story">
<p><a href="http://www.flickr.com/photos/44526250@N00/97944138/" target="_blank" title="Pendrive"><img alt="Pendrive" border="0" loading="lazy" src="img/ext-38f831932df8.jpg"/></a><br/><small><a href="http://creativecommons.org/licenses/by/2.0/" target="_blank" title="Attribution License"></a> <a href="http://www.photodropper.com/photos/" target="_blank">photo</a> credit: <a href="http://www.flickr.com/photos/44526250@N00/97944138/" target="_blank" title="juzsan">juzsan</a></small></p>
<hr/>
<p>Después de aprender a <a href="../2010-11-05-formatear-un-pendrive-en-linux/index.html">formatear un pendrive en linux</a> nos puede interesar cambiar su punto de montaje. </p>
<blockquote><p>Lo que sigue es para ubuntu, en otras distros pueden cambiar los nombres de directorios pero es igualmente aplicable:</p></blockquote>
<h2>Puntos de montaje</h2>
<p>Un principio básico de unix es que todo es un archivo. Un disco duro es un archivo, tu directorio personal es un archivo y tu pendrive y tu cámara web son archivos también. Luego para conectar estos archivos al a?bol principal de directorios y archivos que comienza en la raíz <strong>/</strong> debes crear y asignarles un punto de montaje.<span id="more-2048"></span></p>
<p>Asignar puntos de montaje se hace generalmente usando /etc/fstab pero eso es para dispositivos interno no removibles como discos duros. Los dispositivos removibles como pendrives y otros USB se montan automáticamente en el directorio /media.<br/>
Otro directorio para montajes es /mnt que particularmente uso para particiones windows u otras linux que no pertenecen al sistema que se está corriendo, por ejemplo otra distribución alojada en el mismo equipo como puede ser <em>centos</em>.</p>
<h2>El problema</h2>
<p>Como decíamos todo dispositivo será montado automáticamente bajo el directorio /media, esto es, como /media/disk-1, /media/disk-2, etc… El problema nace cuando, debido a que estos dispositivos son removibles no mantienen un punto de montaje permanente por lo que no se puede tener la seguridad de como acceder a ellos en cada momento.<br/>
Por ejemplo un pendrive puede estar en /media/disk-1 y una cámara web en /media/disk-2 o al revés dependiendo del orden en que los hayas enchufado. Tenemos un problema, verdad?</p>
<h2>La solución</h2>
<p>Vamos a  ponerle nombres a estos dispositivos. Esto se puede hacer más fácilmente usando el excelente gparted. Tengo un <a href="../2009-06-15-modificacion-de-particiones-con-gparted-en-linux-tutorial/index.html">tutorial para gparted aquí</a>. La primera imagen te muestra como desmontar y en la segunda se ve la opción <em>label</em> para renombrar. Pero a mano es más rápido, así:</p>
<p><b>Preliminares: Identificar dispositivo y desmontar</b></p>
<li>Identifica que dispositivo manejar. Busca subdirectorios de /media:</li>
<p></p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/>12<br/>13<br/>14<br/></div></td><td><div class="bash codecolorer">$ <span class="kw2">df</span><br/>
Filesystem           1K-blocks      Used Available Use<span class="sy0">%</span> Mounted on<br/>
<span class="sy0">/</span>dev<span class="sy0">/</span>sda10             <span class="nu0">8300228</span>   <span class="nu0">6147788</span>   <span class="nu0">1730808</span>  <span class="nu0">79</span><span class="sy0">%</span> <span class="sy0">/</span><br/>
none                   <span class="nu0">1023548</span>       <span class="nu0">292</span>   <span class="nu0">1023256</span>   <span class="nu0">1</span><span class="sy0">%</span> <span class="sy0">/</span>dev<br/>
none                   <span class="nu0">1030568</span>         <span class="nu0">0</span>   <span class="nu0">1030568</span>   <span class="nu0">0</span><span class="sy0">%</span> <span class="sy0">/</span>dev<span class="sy0">/</span>shm<br/>
none                   <span class="nu0">1030568</span>       <span class="nu0">296</span>   <span class="nu0">1030272</span>   <span class="nu0">1</span><span class="sy0">%</span> <span class="sy0">/</span>var<span class="sy0">/</span>run<br/>
none                   <span class="nu0">1030568</span>         <span class="nu0">0</span>   <span class="nu0">1030568</span>   <span class="nu0">0</span><span class="sy0">%</span> <span class="sy0">/</span>var<span class="sy0">/</span>lock<br/>
none                   <span class="nu0">1030568</span>         <span class="nu0">0</span>   <span class="nu0">1030568</span>   <span class="nu0">0</span><span class="sy0">%</span> <span class="sy0">/</span>lib<span class="sy0">/</span>init<span class="sy0">/</span>rw<br/>
<span class="sy0">/</span>dev<span class="sy0">/</span>sda9              <span class="nu0">1967440</span>     <span class="nu0">35876</span>   <span class="nu0">1831624</span>   <span class="nu0">2</span><span class="sy0">%</span> <span class="sy0">/</span>tmp<br/>
<span class="sy0">/</span>dev<span class="sy0">/</span>sda6              <span class="nu0">9090548</span>    <span class="nu0">440368</span>   <span class="nu0">8650180</span>   <span class="nu0">5</span><span class="sy0">%</span> <span class="sy0">/</span>var<span class="sy0">/</span>www<br/>
<span class="sy0">/</span>dev<span class="sy0">/</span>sda5             <span class="nu0">28146148</span>  <span class="nu0">24256732</span>   <span class="nu0">2459636</span>  <span class="nu0">91</span><span class="sy0">%</span> <span class="sy0">/</span>home<br/>
<span class="sy0">/</span>dev<span class="sy0">/</span>sda8             <span class="nu0">19223252</span>    <span class="nu0">177376</span>  <span class="nu0">18069392</span>   <span class="nu0">1</span><span class="sy0">%</span> <span class="sy0">/</span>usr<span class="sy0">/</span><span class="kw3">local</span><br/>
<span class="sy0">/</span>dev<span class="sy0">/</span>sda1              <span class="nu0">8514112</span>   <span class="nu0">8126688</span>    <span class="nu0">387424</span>  <span class="nu0">96</span><span class="sy0">%</span> <span class="sy0">/</span>mnt<span class="sy0">/</span>windows<br/>
<span class="sy0">/</span>dev<span class="sy0">/</span>sdb1              <span class="nu0">1946964</span>    <span class="nu0">716744</span>   <span class="nu0">1230220</span>  <span class="nu0">37</span><span class="sy0">%</span> <span class="sy0">/</span>media<span class="sy0">/</span>disk</div></td></tr></tbody></table></div>
<p>En este caso es /dev/sdb1 que se ha montado automáticamente en /media/disk.</p>
<li>Desmontar dispositivo:</li>
<p></p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/></div></td><td><div class="bash codecolorer">$ <span class="kw2">sudo</span> <span class="kw2">umount</span> <span class="sy0">/</span>dev<span class="sy0">/</span>sdb1<br/>
<span class="kw2">umount</span>: <span class="sy0">/</span>media<span class="sy0">/</span>PENDRIVE: device is busy.<br/>
        <span class="br0">(</span>In some cases useful info about processes that use<br/>
         the device is found by lsof<span class="br0">(</span><span class="nu0">8</span><span class="br0">)</span> or <span class="kw2">fuser</span><span class="br0">(</span><span class="nu0">1</span><span class="br0">)</span><span class="br0">)</span><br/>
<br/>
<span class="co0"># si tienes este error agrega la opción -l y espera</span><br/>
$ <span class="kw2">sudo</span> <span class="kw2">umount</span> <span class="re5">-l</span> <span class="sy0">/</span>dev<span class="sy0">/</span>sdb1</div></td></tr></tbody></table></div>
<p><b>vfat:</b></p>
<p>Si has formateado con mkfs.vfat para tener un dispositivo totalmente compatible con MS-Windows, lo que en la vida real es muy útil ya que la mayoría de los computadores lo tienen, lo hacemos así:</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/>12<br/>13<br/>14<br/>15<br/>16<br/>17<br/>18<br/>19<br/>20<br/>21<br/></div></td><td><div class="bash codecolorer"><span class="co0"># averigueamos si ya tiene un nombre (opción -s)</span><br/>
$ <span class="kw2">sudo</span> mlabel <span class="re5">-i</span> <span class="sy0">/</span>dev<span class="sy0">/</span>sdb1 <span class="re5">-s</span> ::<br/>
Total number of sectors <span class="br0">(</span><span class="nu0">3901568</span><span class="br0">)</span> not a multiple of sectors per track <span class="br0">(</span><span class="nu0">62</span><span class="br0">)</span><span class="sy0">!</span><br/>
Add <span class="re2">mtools_skip_check</span>=<span class="nu0">1</span> to your .mtoolsrc <span class="kw2">file</span> to skip this <span class="kw3">test</span><br/>
<br/>
<span class="co0"># esto ha sido un error. hacemos caso a la ultima linea para evitar el test</span><br/>
$ <span class="kw3">echo</span> <span class="re2">mtools_skip_check</span>=<span class="nu0">1</span> <span class="sy0">&gt;&gt;</span> ~<span class="sy0">/</span>.mtoolsrc<br/>
<br/>
<span class="co0"># y ahora...</span><br/>
$ <span class="kw2">sudo</span> mlabel <span class="re5">-i</span> <span class="sy0">/</span>dev<span class="sy0">/</span>sdb1 <span class="re5">-s</span> ::<br/>
 Volume has no label<br/>
<br/>
<span class="co0"># demos un nombre a la unidad (en este caso kingston2)</span><br/>
$ <span class="kw2">sudo</span> mlabel <span class="re5">-i</span> <span class="sy0">/</span>dev<span class="sy0">/</span>sdb1 ::kingston2<br/>
<br/>
<span class="co0"># comprobemos</span><br/>
$ <span class="kw2">df</span>$ <span class="kw2">df</span> <span class="re5">-h</span><br/>
Filesystem            Size  Used Avail Use<span class="sy0">%</span> Mounted on<br/>
<span class="sy0">/</span>dev<span class="sy0">/</span>sda10            8.0G  5.9G  1.7G  <span class="nu0">79</span><span class="sy0">%</span> <span class="sy0">/</span><br/>
 ... etc ...<br/>
<span class="sy0">/</span>dev<span class="sy0">/</span>sdb1             1.9G  561M  1.4G  <span class="nu0">30</span><span class="sy0">%</span> <span class="sy0">/</span>media<span class="sy0">/</span>KINGSTON2</div></td></tr></tbody></table></div>
<p><b>ext3/ext4:</b></p>
<p>Si has formateado con mkfs.ext3 para tener un dispositivo sólo para unix/linux, lo hacemos así:</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/></div></td><td><div class="bash codecolorer"><span class="co0"># averigueamos si ya tiene un nombre:</span><br/>
$ <span class="kw2">sudo</span> e2label <span class="sy0">/</span>dev<span class="sy0">/</span>sdb1<br/>
 <span class="br0">(</span>vacio =<span class="sy0">&gt;</span> sin nombre<span class="br0">)</span><br/>
<br/>
<span class="co0"># demos un nombre a la unidad (en este caso kingston2)</span><br/>
$ <span class="kw2">sudo</span> e2label <span class="sy0">/</span>dev<span class="sy0">/</span>sdb1 kingston2</div></td></tr></tbody></table></div>
<hr/>
Debes repetir estos pasos para cada dispositivo removible que quieras usar en tu linux.
<p>+info: <a href="https://help.ubuntu.com/community/RenameUSBDrive">https://help.ubuntu.com/community/RenameUSBDrive</a></p>
<p>No related posts.</p>
<p class="nk-meta">Publicado en nomikos.org · recuperado de <a href="https://web.archive.org/web/20140702030716/http://nomikos.org/2010/11/cambiar-puntos-de-montaje-para-pendrives-y-otros-dispositivos-removibles-en-linux/">Wayback Machine</a> (página archivada) · <a href="../../2010.html">más posts de 2010</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2010-11-05-vim-realizar-busquedas-simples-y-con-comodines/index.html">← vim: realizar búsquedas simples y con comodines.</a><a class="next" href="../2010-11-08-video-crawler-test-2/index.html">Video crawler test 2 →</a></nav>
</div>
