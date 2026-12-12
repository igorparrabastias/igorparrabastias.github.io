---
title: "Listando directorios con tree (sin olvidar a midnight-commander) en la línea de comandos."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a class="on" href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">May</span><span class="d">25</span><span class="y">2010</span></div><h1 class="nk-title">Listando directorios con tree (sin olvidar a midnight-commander) en la línea de comandos.<small>25 de mayo de 2010 · nomikos.org</small></h1></div>
<div class="nk-story">
<p>Cuando te encuentras en la linea de comando a menudo necesitas ver la estructura de un directorio.</p>
<p><a href="img/2417dbedbb.png"><img alt="" class="size-medium wp-image-1013" height="253" loading="lazy" src="img/c4939ed4e5.png" title="midnight-commander y comando tree" width="300"/></a></p>
<p><b>Midnight commander</b></p>
<p>Para esto nada mejor que usar <a href="../2009-05-30-uso-del-administrador-de-archivos-midnight-commander-y-gnome-commander-en-linux-tutorial/index.html">midnight commander</a> tipeando <em>mc</em> que te provee un fabuloso navegador de archivos –y que por su velocidad en FTP/SFTP en obligatorio al trabajar sobre cuentas de clientes. </p>
<p><b>Comando tree</b></p>
<p>Aún así si sólo se trata de echar un rápido vistazo el comando tree es el indicado. Ls opciones más importantes son:</p>
<div class="codecolorer-container text blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/></div></td><td><div class="text codecolorer">-L n: muestra hasta el nivel n de profundidad<br/>
-d: sólo muestra directorios<br/>
-a: muestra todos los archivos (incluye ocultos)</div></td></tr></tbody></table></div>
<p><b>Ejemplos:</b>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/>12<br/>13<br/>14<br/>15<br/>16<br/>17<br/>18<br/>19<br/>20<br/>21<br/>22<br/>23<br/>24<br/>25<br/>26<br/>27<br/>28<br/>29<br/>30<br/>31<br/>32<br/>33<br/>34<br/>35<br/>36<br/>37<br/>38<br/>39<br/>40<br/>41<br/>42<br/>43<br/>44<br/>45<br/>46<br/>47<br/>48<br/>49<br/></div></td><td><div class="php codecolorer"><span class="co2"># reenviar a less no es necesario pero ayuda a navegar arriba y abajo<br/>
</span><span class="co2"># en salidas largas. usa q para salir de less.<br/>
</span>$ tree <span class="sy0">-</span>L <span class="nu0">3</span> <span class="sy0">-</span>a <span class="sy0">|</span> less<br/>
<span class="sy0">.</span><br/>
<span class="sy0">|--</span> F<span class="sy0">.</span>E<span class="sy0">.</span>A<span class="sy0">.</span>R ISO<br/>
<span class="sy0">|</span>   <span class="sy0">|--</span> F<span class="sy0">.</span>E<span class="sy0">.</span>A<span class="sy0">.</span>R<span class="sy0">.</span>ALL<span class="sy0">.</span>IND<span class="sy0">.</span>PUBLICSERVERFIX<span class="sy0">.</span>ZIP<br/>
<span class="sy0">|</span>   <span class="sy0">|--</span> F<span class="sy0">.</span>E<span class="sy0">.</span>A<span class="sy0">.</span>R<span class="sy0">.</span>PLUS3TRN<span class="sy0">.</span>DROLLE<span class="sy0">.</span>ZIP<br/>
<span class="sy0">|</span>   <span class="sy0">|--</span> F<span class="sy0">.</span>E<span class="sy0">.</span>A<span class="sy0">.</span>R<span class="sy0">.</span>PLUS3TRN<span class="sy0">.</span>SKOSSINO<span class="sy0">.</span>ZIP<br/>
<span class="sy0">|</span>   <span class="sy0">|--</span> F<span class="sy0">.</span>E<span class="sy0">.</span>A<span class="sy0">.</span>R<span class="sy0">.</span>V1<span class="sy0">.</span>08<span class="sy0">.</span>ENG<span class="sy0">.</span>MACIOZO<span class="sy0">.</span>NOCD<span class="sy0">.</span>ZIP<br/>
<span class="sy0">|</span>   <span class="sy0">|--</span> FEAR<span class="sy0">.</span>mdf<br/>
<span class="sy0">|</span>   <span class="sy0">|--</span> FEAR<span class="sy0">.</span>mds<br/>
<span class="sy0">|</span>   <span class="sy0">|--</span> fear_update_engb_100_107_108<span class="sy0">.</span>exe<br/>
<span class="sy0">|</span>   <span class="sy0">|--</span> fearclone<span class="sy0">.</span>sfv<br/>
<span class="sy0">|</span>   `<span class="sy0">--</span> serial<span class="sy0">.</span>txt<br/>
<span class="sy0">|--</span> Introducing Small Basic<span class="sy0">.</span>pdf<br/>
<span class="sy0">|--</span> less<br/>
<span class="sy0">|--</span> test<br/>
<span class="sy0">|</span>   <span class="sy0">|--</span> <span class="sy0">.</span>htaccess <span class="co1">// archivo oculto</span><br/>
<span class="sy0">|</span>   `<span class="sy0">--</span> tora<br/>
<span class="sy0">|--</span> tmp<br/>
<span class="sy0">|</span>   <span class="sy0">|--</span> bp<span class="sy0">-</span>group<span class="sy0">-</span>management<br/>
<span class="sy0">|</span>   <span class="sy0">|</span>   <span class="sy0">|--</span> bp<span class="sy0">-</span>group<span class="sy0">-</span>management<span class="sy0">-</span>aux<span class="sy0">.</span>php<br/>
<span class="sy0">|</span>   <span class="sy0">|</span>   <span class="sy0">|--</span> bp<span class="sy0">-</span>group<span class="sy0">-</span>management<span class="sy0">-</span>bp<span class="sy0">-</span>functions<span class="sy0">.</span>php<br/>
<span class="sy0">|</span>   <span class="sy0">|</span>   <span class="sy0">|--</span> bp<span class="sy0">-</span>group<span class="sy0">-</span>management<span class="sy0">-</span>css<span class="sy0">.</span>css<br/>
<span class="sy0">|</span>   <span class="sy0">|</span>   <span class="sy0">|--</span> bp<span class="sy0">-</span>group<span class="sy0">-</span>management<span class="sy0">.</span>php<br/>
<span class="sy0">|</span>   <span class="sy0">|</span>   <span class="sy0">|--</span> bp<span class="sy0">-</span>group<span class="sy0">-</span>management<span class="sy0">.</span>pot<br/>
<span class="sy0">|</span>   <span class="sy0">|</span>   <span class="sy0">|--</span> languages<br/>
<span class="sy0">|</span>   <span class="sy0">|</span>   `<span class="sy0">--</span> readme<span class="sy0">.</span>txt<br/>
<span class="sy0">...</span> etc <span class="sy0">...</span><br/>
<span class="nu0">12</span> directories<span class="sy0">,</span> <span class="nu0">40</span> files<br/>
<br/>
<span class="co2"># ahora sólo hasta los directorios hijos<br/>
</span>$ tree <span class="sy0">-</span>L <span class="nu0">2</span> <span class="sy0">-</span>d <span class="sy0">|</span> less<br/>
<span class="sy0">.</span><br/>
<span class="sy0">|--</span> F<span class="sy0">.</span>E<span class="sy0">.</span>A<span class="sy0">.</span>R ISO<br/>
<span class="sy0">|--</span> test<br/>
<span class="sy0">|</span>   `<span class="sy0">--</span> tora<br/>
<span class="sy0">|--</span> tmp<br/>
<span class="sy0">|</span>   <span class="sy0">|--</span> bp<span class="sy0">-</span>group<span class="sy0">-</span>management<br/>
<span class="sy0">|</span>   <span class="sy0">|--</span> buddypress<br/>
<span class="sy0">|</span>   <span class="sy0">|--</span> dream<span class="sy0">.</span>old<span class="sy0">.</span>didxid<br/>
<span class="sy0">|</span>   `<span class="sy0">--</span> wp<span class="sy0">-</span>mui<span class="sy0">-</span>mass<span class="sy0">-</span>user<span class="sy0">-</span>input<br/>
`<span class="sy0">--</span> wpmu<span class="sy0">.</span>old<br/>
    <span class="sy0">|--</span> wp<span class="sy0">-</span>admin<br/>
    <span class="sy0">|--</span> wp<span class="sy0">-</span>content<br/>
    `<span class="sy0">--</span> wp<span class="sy0">-</span>includes<br/>
<br/>
<span class="nu0">12</span> directories<br/>
<span class="br0">(</span><a href="http://www.php.net/end"><span class="kw3">END</span></a><span class="br0">)</span></div></td></tr></tbody></table></div>
<p><b>Más opciones:</b>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/>12<br/>13<br/>14<br/>15<br/>16<br/>17<br/>18<br/>19<br/>20<br/>21<br/>22<br/></div></td><td><div class="php codecolorer"><span class="sy0">-</span>f<span class="sy0">:</span> incluir la ruta de cada archivo<br/>
<span class="sy0">-</span>p<span class="sy0">:</span> incluir permisos <span class="co1">// [drwxr-xr-x]</span><br/>
<span class="sy0">-</span>u<span class="sy0">:</span> incluir nombre de usuario dueño<br/>
<span class="sy0">-</span>h o <span class="sy0">-</span>s<span class="sy0">:</span> incluir tamaño<br/>
<span class="sy0">-</span>D<span class="sy0">:</span> incluir fecha de modificación<br/>
<br/>
$ tree <span class="sy0">-</span>L <span class="nu0">2</span> <span class="sy0">-</span>dfpuDt<br/>
<span class="sy0">.</span><br/>
<span class="sy0">|--</span> <span class="br0">[</span>drwxr<span class="sy0">-</span>xr<span class="sy0">-</span>x nomikos  May <span class="nu0">25</span> <span class="nu0">12</span><span class="sy0">:</span><span class="nu19">08</span><span class="br0">]</span>  <span class="sy0">./</span>test<br/>
<span class="sy0">|</span>   `<span class="sy0">--</span> <span class="br0">[</span>drwxr<span class="sy0">-</span>xr<span class="sy0">-</span>x nomikos  May <span class="nu0">25</span> <span class="nu0">11</span><span class="sy0">:</span><span class="nu0">44</span><span class="br0">]</span>  <span class="sy0">./</span>test<span class="sy0">/</span>tora<br/>
<span class="sy0">|--</span> <span class="br0">[</span>drwxr<span class="sy0">-</span>xr<span class="sy0">-</span>x nomikos  Apr <span class="nu0">21</span> <span class="nu0">14</span><span class="sy0">:</span><span class="nu0">33</span><span class="br0">]</span>  <span class="sy0">./</span>F<span class="sy0">.</span>E<span class="sy0">.</span>A<span class="sy0">.</span>R ISO<br/>
<span class="sy0">|--</span> <span class="br0">[</span>drwxr<span class="sy0">-</span>xr<span class="sy0">-</span>x nomikos  Apr <span class="nu0">15</span> <span class="nu0">16</span><span class="sy0">:</span><span class="nu0">45</span><span class="br0">]</span>  <span class="sy0">./</span>tmp<br/>
<span class="sy0">|</span>   <span class="sy0">|--</span> <span class="br0">[</span>drwxr<span class="sy0">-</span>xr<span class="sy0">-</span>x nomikos  Mar <span class="nu0">26</span> <span class="nu0">14</span><span class="sy0">:</span><span class="nu0">30</span><span class="br0">]</span>  <span class="sy0">./</span>tmp<span class="sy0">/</span>dream<span class="sy0">.</span>old<span class="sy0">.</span>didxid<br/>
<span class="sy0">|</span>   <span class="sy0">|--</span> <span class="br0">[</span>drwxr<span class="sy0">-</span>xr<span class="sy0">-</span>x nomikos  Mar <span class="nu0">26</span>  <span class="nu0">0</span><span class="sy0">:</span><span class="nu0">43</span><span class="br0">]</span>  <span class="sy0">./</span>tmp<span class="sy0">/</span>bp<span class="sy0">-</span>group<span class="sy0">-</span>management<br/>
<span class="sy0">|</span>   <span class="sy0">|--</span> <span class="br0">[</span>drwxr<span class="sy0">-</span>xr<span class="sy0">-</span>x nomikos  Mar <span class="nu0">22</span> <span class="nu0">18</span><span class="sy0">:</span><span class="nu0">37</span><span class="br0">]</span>  <span class="sy0">./</span>tmp<span class="sy0">/</span>buddypress<br/>
<span class="sy0">|</span>   `<span class="sy0">--</span> <span class="br0">[</span>drwxr<span class="sy0">-</span>xr<span class="sy0">-</span>x nomikos  Feb <span class="nu0">19</span> <span class="nu0">12</span><span class="sy0">:</span><span class="nu0">26</span><span class="br0">]</span>  <span class="sy0">./</span>tmp<span class="sy0">/</span>wp<span class="sy0">-</span>mui<span class="sy0">-</span>mass<span class="sy0">-</span>user<span class="sy0">-</span>input<br/>
`<span class="sy0">--</span> <span class="br0">[</span>drwxrwxrwx nomikos  Mar <span class="nu0">21</span> <span class="nu0">23</span><span class="sy0">:</span><span class="nu0">12</span><span class="br0">]</span>  <span class="sy0">./</span>wpmu<span class="sy0">.</span>old<br/>
    <span class="sy0">|--</span> <span class="br0">[</span>drwxrwxrwx nomikos  Mar <span class="nu0">18</span>  <span class="nu0">0</span><span class="sy0">:</span><span class="nu0">40</span><span class="br0">]</span>  <span class="sy0">./</span>wpmu<span class="sy0">.</span>old<span class="sy0">/</span>wp<span class="sy0">-</span>content<br/>
    <span class="sy0">|--</span> <span class="br0">[</span>drwxr<span class="sy0">-</span>xr<span class="sy0">-</span>x nomikos  Mar <span class="nu0">16</span>  <span class="nu0">1</span><span class="sy0">:</span><span class="nu0">21</span><span class="br0">]</span>  <span class="sy0">./</span>wpmu<span class="sy0">.</span>old<span class="sy0">/</span>wp<span class="sy0">-</span>admin<br/>
    `<span class="sy0">--</span> <span class="br0">[</span>drwxr<span class="sy0">-</span>xr<span class="sy0">-</span>x nomikos  Mar <span class="nu0">16</span>  <span class="nu0">1</span><span class="sy0">:</span><span class="nu0">21</span><span class="br0">]</span>  <span class="sy0">./</span>wpmu<span class="sy0">.</span>old<span class="sy0">/</span>wp<span class="sy0">-</span>includes<br/>
<br/>
<span class="nu0">12</span> directories</div></td></tr></tbody></table></div>
<p>Esto resulta muy útil al querer enviar un listado de archivos a otro usuario –o para simplemente guardarlo.</p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/></div></td><td><div class="php codecolorer"><span class="co2"># la opción -o redirije la salida a un archivo<br/>
</span>$ tree <span class="sy0">-</span>o archivos<span class="sy0">.</span>txt<br/>
<br/>
<span class="co2"># más fácil es así, por que crea el archivo si no existe<br/>
</span>$ tree <span class="sy0">&gt;</span> archivos<span class="sy0">.</span>txt<br/>
<br/>
<span class="co2"># y lo mejor es poder ir añadiendo a un mismo archivo<br/>
</span><span class="co2"># ~/ es tu directorio personal<br/>
</span><span class="co2"># esto asegura que siempre se agrega al mismo archivo<br/>
</span>$ tree <span class="sy0">&gt;&gt;</span> ~<span class="sy0">/</span>archivos<span class="sy0">.</span>txt</div></td></tr></tbody></table></div>
<p>No related posts.</p> </p></p>
<p class="nk-meta">Publicado en nomikos.org · recuperado de <a href="https://web.archive.org/web/20140702024029/http://nomikos.org/2010/05/listando-directorios-con-tree-sin-olvidar-a-midnight-commander-en-la-linea-de-comandos/">Wayback Machine</a> (página archivada) · <a href="../../2010.html">más posts de 2010</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2010-05-25-como-leermontar-isomdf-en-linux/index.html">← Cómo leer/montar ISO/MDF en linux.</a><a class="next" href="../2010-05-27-comando-most-en-linux/index.html">Comando most en linux. →</a></nav>
</div>
