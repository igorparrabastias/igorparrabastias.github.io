---
title: "Formatear un pendrive en linux."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a class="on" href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Nov</span><span class="d">5</span><span class="y">2010</span></div><h1 class="nk-title">Formatear un pendrive en linux.<small>5 de noviembre de 2010 · nomikos.org</small></h1></div>
<div class="nk-story">
<p><a href="http://www.flickr.com/photos/24037128@N00/4538364921/" target="_blank" title="Conexões"><img alt="Conexões" border="0" loading="lazy" src="img/ext-9cd64cc19630.jpg"/></a><br/><small><a href="http://creativecommons.org/licenses/by/2.0/" target="_blank" title="Attribution License"></a> <a href="http://www.photodropper.com/photos/" target="_blank">photo</a> credit: <a href="http://www.flickr.com/photos/24037128@N00/4538364921/" target="_blank" title="thiago ogoshi">thiago ogoshi</a></small></p>
<hr/>
<p>Primero averigua si el pendrive está montado:<br/>
</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/>12<br/>13<br/></div></td><td><div class="bash codecolorer">$ <span class="kw2">df</span> <span class="re5">-h</span><br/>
Filesystem            Size  Used Avail Use<span class="sy0">%</span> Mounted on<br/>
<span class="sy0">/</span>dev<span class="sy0">/</span>sda10            8.0G  5.9G  1.7G  <span class="nu0">78</span><span class="sy0">%</span> <span class="sy0">/</span><br/>
none                 1000M  284K 1000M   <span class="nu0">1</span><span class="sy0">%</span> <span class="sy0">/</span>dev<br/>
none                 1007M     <span class="nu0">0</span> 1007M   <span class="nu0">0</span><span class="sy0">%</span> <span class="sy0">/</span>dev<span class="sy0">/</span>shm<br/>
none                 1007M  312K 1007M   <span class="nu0">1</span><span class="sy0">%</span> <span class="sy0">/</span>var<span class="sy0">/</span>run<br/>
none                 1007M     <span class="nu0">0</span> 1007M   <span class="nu0">0</span><span class="sy0">%</span> <span class="sy0">/</span>var<span class="sy0">/</span>lock<br/>
none                 1007M     <span class="nu0">0</span> 1007M   <span class="nu0">0</span><span class="sy0">%</span> <span class="sy0">/</span>lib<span class="sy0">/</span>init<span class="sy0">/</span>rw<br/>
<span class="sy0">/</span>dev<span class="sy0">/</span>sda9             1.9G   36M  1.8G   <span class="nu0">2</span><span class="sy0">%</span> <span class="sy0">/</span>tmp<br/>
<span class="sy0">/</span>dev<span class="sy0">/</span>sda6             8.7G  431M  8.3G   <span class="nu0">5</span><span class="sy0">%</span> <span class="sy0">/</span>var<span class="sy0">/</span>www<br/>
<span class="sy0">/</span>dev<span class="sy0">/</span>sda5              27G   26G  176M <span class="nu0">100</span><span class="sy0">%</span> <span class="sy0">/</span>home<br/>
<span class="sy0">/</span>dev<span class="sy0">/</span>sda8              19G  174M   18G   <span class="nu0">1</span><span class="sy0">%</span> <span class="sy0">/</span>usr<span class="sy0">/</span><span class="kw3">local</span><br/>
<span class="sy0">/</span>dev<span class="sy0">/</span>sdc1             1.9G  701M  1.2G  <span class="nu0">37</span><span class="sy0">%</span> <span class="sy0">/</span>media<span class="sy0">/</span>PENDRIVE</div></td></tr></tbody></table></div>
<p><span id="more-2043"></span></p>
<p>
Aquí se ve que está montado en /media/PENDRIVE. <strong>Para formatearlo debemos desmontarlo</strong>:</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/></div></td><td><div class="bash codecolorer">$ <span class="kw2">sudo</span> <span class="kw2">umount</span> <span class="sy0">/</span>dev<span class="sy0">/</span>sdc1<br/>
<span class="kw2">umount</span>: <span class="sy0">/</span>media<span class="sy0">/</span>PENDRIVE: device is busy.<br/>
        <span class="br0">(</span>In some cases useful info about processes that use<br/>
         the device is found by lsof<span class="br0">(</span><span class="nu0">8</span><span class="br0">)</span> or <span class="kw2">fuser</span><span class="br0">(</span><span class="nu0">1</span><span class="br0">)</span><span class="br0">)</span><br/>
<br/>
<span class="co0"># si tienes este error agrega la opción -l y espera</span><br/>
$ <span class="kw2">sudo</span> <span class="kw2">umount</span> <span class="re5">-l</span> <span class="sy0">/</span>dev<span class="sy0">/</span>sdc1</div></td></tr></tbody></table></div>
<h2>Cuidado!</h2>
<p>Cuidado! Formatea el dispositivo correcto, en este caso /dev/sdc1. Puedes meter la pata hasta el cogote si te equivocas.</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/></div></td><td><div class="bash codecolorer"><span class="co0"># formateo compatible con Windows</span><br/>
$ <span class="kw2">sudo</span> mkfs.vfat <span class="sy0">/</span>dev<span class="sy0">/</span>sdc1<br/>
mkfs.vfat 3.0.7 <span class="br0">(</span><span class="nu0">24</span> Dec <span class="nu0">2009</span><span class="br0">)</span></div></td></tr></tbody></table></div>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/>12<br/>13<br/>14<br/>15<br/>16<br/>17<br/>18<br/>19<br/>20<br/>21<br/>22<br/>23<br/>24<br/></div></td><td><div class="bash codecolorer"><span class="co0"># formateo sólo para linux</span><br/>
$ <span class="kw2">sudo</span> mkfs.ext3 <span class="sy0">/</span>dev<span class="sy0">/</span>sdc1<br/>
mke2fs 1.41.11 <span class="br0">(</span><span class="nu0">14</span>-Mar-<span class="nu0">2010</span><span class="br0">)</span><br/>
Filesystem <span class="re2">label</span>=<br/>
OS <span class="kw3">type</span>: Linux<br/>
Block <span class="re2">size</span>=<span class="nu0">4096</span> <span class="br0">(</span><span class="re2">log</span>=<span class="nu0">2</span><span class="br0">)</span><br/>
Fragment <span class="re2">size</span>=<span class="nu0">4096</span> <span class="br0">(</span><span class="re2">log</span>=<span class="nu0">2</span><span class="br0">)</span><br/>
<span class="re2">Stride</span>=<span class="nu0">0</span> blocks, Stripe <span class="re2">width</span>=<span class="nu0">0</span> blocks<br/>
<span class="nu0">122160</span> inodes, <span class="nu0">487696</span> blocks<br/>
<span class="nu0">24384</span> blocks <span class="br0">(</span><span class="nu0">5.00</span><span class="sy0">%</span><span class="br0">)</span> reserved <span class="kw1">for</span> the super user<br/>
First data <span class="re2">block</span>=<span class="nu0">0</span><br/>
Maximum filesystem <span class="re2">blocks</span>=<span class="nu0">503316480</span><br/>
<span class="nu0">15</span> block <span class="kw2">groups</span><br/>
<span class="nu0">32768</span> blocks per group, <span class="nu0">32768</span> fragments per group<br/>
<span class="nu0">8144</span> inodes per group<br/>
Superblock backups stored on blocks: <br/>
        <span class="nu0">32768</span>, <span class="nu0">98304</span>, <span class="nu0">163840</span>, <span class="nu0">229376</span>, <span class="nu0">294912</span><br/>
<br/>
Writing inode tables: <span class="kw1">done</span>                            <br/>
Creating journal <span class="br0">(</span><span class="nu0">8192</span> blocks<span class="br0">)</span>: <span class="kw1">done</span><br/>
Writing superblocks and filesystem accounting information: <span class="kw1">done</span><br/>
<br/>
This filesystem will be automatically checked every <span class="nu0">33</span> mounts or<br/>
<span class="nu0">180</span> days, whichever comes first.  Use tune2fs <span class="re5">-c</span> or <span class="re5">-i</span> to override.</div></td></tr></tbody></table></div>
<p>Impresionante, verdad?</p>
<hr/>
<p>Si manejas más de una unidad removible en tu linux debieras ponerles nombres para poder identificarlas mejor. Eso lo haces <a href="../2010-11-06-cambiar-puntos-de-montaje-para-pendrives-y-otros-dispositivos-removibles-en-linux/index.html">cambiando sus puntos de montaje</a>.</p>
<p>No related posts.</p>
<p class="nk-meta">Publicado en nomikos.org · recuperado de <a href="https://web.archive.org/web/20140707164333/http://nomikos.org/2010/11/formatear-un-pendrive-en-linux/">Wayback Machine</a> (página archivada) · <a href="../../2010.html">más posts de 2010</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2010-11-00-mysql-hacer-comentarios-dentro-de-las-consultas/index.html">← MySQL: hacer comentarios dentro de las consultas.</a><a class="next" href="../2010-11-05-jquery-test-de-captcha-super-simple-para-formularios-web/index.html">jQuery: test de captcha super simple para formularios web. →</a></nav>
</div>
