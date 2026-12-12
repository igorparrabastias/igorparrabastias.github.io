---
title: "Modificación de particiones con GParted en Linux – Tutorial gráfico"
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a class="on" href="../../2009.html">2009</a><a href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Jun</span><span class="d">15</span><span class="y">2009</span></div><h1 class="nk-title">Modificación de particiones con GParted en Linux – Tutorial gráfico<small>15 de junio de 2009 · nomikos.info</small></h1></div>
<div class="nk-story">
<div class="photodropper"><a href="http://www.flickr.com/photos/29276244@N03/3200630853/" target="_blank" title=""><img alt="" border="0" loading="lazy" src="img/ext-a109259db2ec.jpg"/></a><br/><small><a href="http://creativecommons.org/licenses/by-nc-sa/2.0/" target="_blank" title="Attribution-NonCommercial-ShareAlike License"></a> <a href="http://www.photodropper.com/photos/" target="_blank">photo</a> credit: <a href="http://www.flickr.com/photos/29276244@N03/3200630853/" target="_blank" title="egaistek">egaistek</a></small></div>
<p><a href="http://gparted.sourceforge.net/" target="_blank">GParted</a> es un frontend para Parted (<a href="http://www.gnu.org/software/parted/index.shtml" target="_blank">GNU Parted</a>). Parted es un particionador de disco para sistemas operativos tipo Unix. Con el podrás crearlas, borrarlas y redimensionarlas.</p>
<p>GParted está basado en las bibliotecas gráficas GTK+. Por lo que si usas KDE debieras usar <a href="http://qtparted.sourceforge.net/" target="_blank">QtParted</a>. Hasta aquí todo GRATUITO incluído el S.O. Si usas MS-Windows entonces seguramente no te importará soltar unos cuantos dólares por una copia de Partition Magic.</p>
<div style="clear:both"></div>
<h2>Respalda tu info!</h2>
<p>Particionar un disco es una tarea muy delicada como podrás imaginar y no debieras confiar en software, no diré ilegal porque no creo en eso, pero sí de origen incierto. Diga el nombre que diga es muy probable que infecte tu disco y justo en el momento más crucial.</p>
<blockquote><p>Bueno, si estás leyendo esto es porque tienes la sana costumbre de usar software de fuente abierta. Así que vamos directamente a solucionar tu problema, el cual es…</p>
<p>      —Particionar mi disco!!!<br/>
     .oO ( se creerá gracioso este csm!? )<br/>
 &gt;:(</p>
<p>       —Ah! sí, el disco…<br/>
     .oO ( a ver si x lo – se deja un comentario este gl )<br/>
 &gt;:)</p></blockquote>
<p>OK. Lo primero que debes saber es que no puedes trabajar sobre una partición montada y menos en la que sustenta el directorio raiz (/). Para este último caso parte de inmediato a buscar tu copia de <a href="http://gparted.sourceforge.net/livecd.php" target="_blank">GParted Live</a>. Con eĺ podrás iniciar linux desde un CD o pendrive y así trabajar sobre tu disco totalmente desmontado.</p>
<p>En mi caso, y para que sirva de ejemplo, quería darle caña a mi directorio /tmp. Verás, no tiene nada de malo tirarse una buena película online,  mientras cenas, verdad? Bueno, por muy online que sea, igual se baja a tu disco duro. Con toda seguridad a tu directorio para archivos temporales (/tmp). Me di cuenta de esto cuando el bueno de mi reproductor de videos simplemente se congeló sin decir ni pío y nunca más pude hacer que funcionara.<br/>
Para un machote como yo no es problema desistir de algo tan banal y decirte que al fin tendrás tiempo para estudiar lo queda de esas fotocopias sobre <a href="http://www.gnu.org/software/bash/" target="_blank">Bash</a>.<br/>
Nada mal hasta que cuando muy orgullosamente vas por la segunda página y no puedes dejar de preguntarte que cresta pasó con el final de la película.</p>
<h2>Dar a /tmp su propia partición</h2>
<p>Básicamente la razón de este post es que quedé tan contento con la facilidad con que GParted realizó sus tareas que rehice los pasos y tome unas buenas fotos.</p>
<div class="wp-caption aligncenter" id="attachment_435" style="width: 635px"><a href="img/091aa01a71.png" rel="attachment wp-att-435"><img alt="gparted" class="aligncenter size-full wp-image-435" height="407" loading="lazy" src="img/091aa01a71.png" title="gparted" width="625"/></a><p class="wp-caption-text"><b>Fig. 1</b> Desmontar una partición</p></div>
<p>Las siguientes fotos dan una idea de lo fácil que es usar GParted. Si has usado Partition Magic antes, encontrarás que es similar. Simplemente usas el botón segundario del mouse para ver las opciones disponibles para cada partición. La info que muestra la ventana principal no hace falta tampoco explicarla más. </p>
<p>En el caso que muestro, tenia una partición con una copia de zenwalk que ya definitivamente no volvería a usar. Esa sí que quedo destrozada.<span id="more-427"></span></p>
<p>De no haber existido esta partición disponible, habría que haber usado un disco de boot como GParted Live o cualquier otro y luego correr una versión de GNU Parted. Y aclaremos, por tratarse de /tmp que estaba en la partición del directorio raiz (/). En cualquier otro caso no sería necesario reiniciar. Por ejemplo para crear o redimensionar otras particiones.</p>
<div class="wp-caption aligncenter" id="attachment_438" style="width: 635px"><a href="img/268240126d.png" rel="attachment wp-att-438"><img alt="gparted" class="aligncenter size-full wp-image-438" height="407" loading="lazy" src="img/268240126d.png" title="gparted" width="625"/></a><p class="wp-caption-text"><b>Fig. 2</b> Redimensionar una partición</p></div>
<div class="wp-caption aligncenter" id="attachment_441" style="width: 572px"><a href="img/775283f65d.png" rel="attachment wp-att-441"><img alt="gparted" class="aligncenter size-full wp-image-441" height="286" loading="lazy" src="img/775283f65d.png" title="gparted" width="562"/></a><p class="wp-caption-text"><b>Fig. 3</b> Asignando un nuevo tamaño</p></div>
<p>Lo que hicimos recién fue achicar la partición que no volvería a usar (/dev/sda8) para dejar espacio libre para una nueva que usaría para /tmp. Tambien podría haberla borrado por entero.</p>
<p>A continuación creamos esa una nueva partición (/dev/sda9) y le asignamos todo el espacio recién liberado.</p>
<div class="wp-caption aligncenter" id="attachment_442" style="width: 635px"><a href="img/26ab9814d1.png" rel="attachment wp-att-442"><img alt="Crear una nueva partición" class="size-full wp-image-442" height="407" loading="lazy" src="img/26ab9814d1.png" title="gparted" width="625"/></a><p class="wp-caption-text"><b>Fig. 4</b> Crear una nueva partición</p></div>
<div class="wp-caption aligncenter" id="attachment_445" style="width: 572px"><a href="img/be3af81733.png" rel="attachment wp-att-445"><img alt="Asignando tamaño a la nueva partición" class="size-full wp-image-445" height="286" loading="lazy" src="img/be3af81733.png" title="gparted" width="562"/></a><p class="wp-caption-text"><b>Fig. 5</b> Asignando tamaño a la nueva partición</p></div>
<p>Hasta ahora sólo hemos indicado a GParted los pasos a seguir pero nada ha sido ejecutado. De esta manera el programa podrá organizar por si mismo la mejor manera de hacer lo que le mandas. Como verás en la parte inferior va tomando nota de estos pasos. Una vez conforme con tu jugada, haz click en el botón con el ícono “check” de la barra superior.</p>
<div class="wp-caption aligncenter" id="attachment_446" style="width: 635px"><a href="img/2edc27de79.png" rel="attachment wp-att-446"><img alt="Iniciar proceso por lotes" class="size-full wp-image-446" height="407" loading="lazy" src="img/2edc27de79.png" title="gparted" width="625"/></a><p class="wp-caption-text"><b>Fig. 6</b> Iniciar proceso por lotes</p></div>
<p>Nos fuimos… Ya mencioné eso de respaldar tu info?</p>
<div class="wp-caption aligncenter" id="attachment_447" style="width: 527px"><a href="img/9df4bfa658.png" rel="attachment wp-att-447"><img alt="gparted procesando... " class="size-full wp-image-447" height="333" loading="lazy" src="img/9df4bfa658.png" title="gparted" width="517"/></a><p class="wp-caption-text"><b>Fig. 7</b> GParted procesando... </p></div>
<h2>Editar /etc/fstab</h2>
<p>Ahora debes editar la tabla del sistema de archivos (mejor entendido como tabla de particiones) para indicar a linux como montar la nueva partición:</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/>12<br/>13<br/>14<br/>15<br/>16<br/>17<br/>18<br/>19<br/>20<br/>21<br/>22<br/>23<br/>24<br/>25<br/>26<br/>27<br/>28<br/>29<br/></div></td><td><div class="bash codecolorer" style="white-space:nowrap"><span class="co0"># asumir superusuario</span><br/>
$ <span class="kw2">su</span> <span class="br0">[</span>ENTER<span class="br0">]</span><br/>
Password: <br/>
<br/>
<span class="co0"># Fíjate en el número 7. Asignamos a /tmp los mismo valores que tenía en </span><br/>
<span class="co0"># el directorio raiz (/) ext2 depende de lo que hayas elegido en gParted.</span><br/>
<span class="co0"># ve la fig. 5 (Asignando tamaño a la nueva partición)</span><br/>
$ <span class="kw2">vi</span> <span class="sy0">/</span>etc<span class="sy0">/</span>fstab<br/>
  1 <span class="sy0">/</span>dev<span class="sy0">/</span>sda2        swap             swap        defaults         0   0<br/>
  2 <span class="sy0">/</span>dev<span class="sy0">/</span>sda4        <span class="sy0">/</span>                xfs         defaults,noatime 1   1<br/>
  3 <span class="sy0">/</span>dev<span class="sy0">/</span>sda5        <span class="sy0">/</span>home            xfs         defaults,noatime 1   2<br/>
  4 <span class="sy0">/</span>dev<span class="sy0">/</span>sda6        <span class="sy0">/</span>var<span class="sy0">/</span>www         xfs         defaults,noatime 1   2<br/>
  5 <span class="sy0">/</span>dev<span class="sy0">/</span>sda7        <span class="sy0">/</span>usr<span class="sy0">/</span><span class="kw3">local</span>       xfs         defaults,noatime 1   2<br/>
  7 <span class="sy0">/</span>dev<span class="sy0">/</span>sda9        <span class="sy0">/</span>tmp             ext2        defaults,noatime 1   1<br/>
  9 devpts           <span class="sy0">/</span>dev<span class="sy0">/</span>pts         devpts      <span class="re2">gid</span>=5,<span class="re2">mode</span>=<span class="nu0">620</span>   <span class="nu0">0</span>   <span class="nu0">0</span><br/>
 <span class="nu0">10</span> proc             <span class="sy0">/</span>proc            proc        defaults         <span class="nu0">0</span>   <span class="nu0">0</span><br/>
<br/>
<span class="co0"># montar todo</span><br/>
$ <span class="kw2">mount</span> <span class="re5">-a</span><br/>
<br/>
<span class="co0"># df: mostrar espacio usado por cada partición</span><br/>
<span class="co0"># opción -h: (human readable: agrupa en Kb, Mb, Gb, ...)</span><br/>
$ <span class="kw2">df</span> <span class="re5">-h</span><br/>
 Filesystem            Size  Used Avail Use<span class="sy0">%</span> Mounted on<br/>
 <span class="sy0">/</span>dev<span class="sy0">/</span>sda4             4.8G  4.4G  397M  92<span class="sy0">%</span> <span class="sy0">/</span><br/>
 <span class="sy0">/</span>dev<span class="sy0">/</span>sda5             4.8G  3.4G  1.4G  71<span class="sy0">%</span> <span class="sy0">/</span>home<br/>
 <span class="sy0">/</span>dev<span class="sy0">/</span>sda6             4.8G  920M  3.9G  19<span class="sy0">%</span> <span class="sy0">/</span>var<span class="sy0">/</span>www<br/>
 <span class="sy0">/</span>dev<span class="sy0">/</span>sda7             9.8G  8.7M  9.8G   1<span class="sy0">%</span> <span class="sy0">/</span>usr<span class="sy0">/</span><span class="kw3">local</span><br/>
 <span class="sy0">/</span>dev<span class="sy0">/</span>sda9             2.7G  215M  2.4G   <span class="nu0">9</span><span class="sy0">%</span> <span class="sy0">/</span>tmp</div></td></tr></tbody></table></div>
<p>Si has seguido los últimos pasos la nueva partición debiera estar ya habilitada y no sería necesario reiniciar.</p>
<p>Supongo que habrás seguido los sabios consejos de tu abuela. No, no es el de: no toques nada!, es el de: respalda tu info! –mejor será que vuelva arriba y lo anote en alguna parte bien a la vista–.</p>
<p class="nk-meta">Publicado en nomikos.info · recuperado de <a href="https://web.archive.org/web/20090907183630/http://nomikos.info/2009/06/15/modificacion-de-particiones-con-gparted-en-linux-tutorial.html">Wayback Machine</a> (página archivada) · <a href="../../2009.html">más posts de 2009</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2009-06-10-redefinicion-de-teclas-en-linux-introduccion-a-xkb/index.html">← Redefinición de teclas en linux – Introducción a XKB</a><a class="next" href="../2009-06-15-perro-chacarron/index.html">Perro chacarrón →</a></nav>
</div>
