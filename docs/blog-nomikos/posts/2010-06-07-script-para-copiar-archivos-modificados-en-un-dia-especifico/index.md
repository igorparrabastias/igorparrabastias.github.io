---
title: "Script para copiar archivos modificados en un día específico."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a class="on" href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Jun</span><span class="d">7</span><span class="y">2010</span></div><h1 class="nk-title">Script para copiar archivos modificados en un día específico.<small>7 de junio de 2010 · nomikos.org</small></h1></div>
<div class="nk-story">
<div class="photodropper" style="float:left"><a href="http://www.flickr.com/photos/31703752@N04/4158512588/" target="_blank" title="PyRoom is the text editor for me."><img alt="PyRoom is the text editor for me." border="0" class="nk-subimg small" loading="lazy" src="img/sub-3cc4a2d7a3aa.jpg"/></a><small class="nk-sub">Imagen sustituta (la original se perdió): <a href="https://commons.wikimedia.org/wiki/File:Olympia_Simplex.jpg">Olympia Simplex.jpg</a>, Sammlung der Medien und Wissenschaft, CC BY 4.0</small><br/></div>
<p>Estoy recurriendo mucho a soluciones basadas en <a href="http://es.wikipedia.org/wiki/Bash" target="_blank">bash</a> para cosas que antes prefería hacer en PHP. Y eso sólo por que sé bastante PHP y casi nada de <em>bash</em>. Y sí, con PHP se puede hacer todo lo que con <em>bash</em> –o debiera. Pero <em>bash</em> es lo indicado para el manejo de archivos en la línea de comandos. Así que empezaré a transcribir aquí todo lo que vaya aprendiendo bajo la categoría linux &gt; <a href="https://web.archive.org/web/2014/http://nomikos.org/category/linux/bash-linux">bash</a>.</p>
<p><br style="clear:both"/></p>
<p><strong>Identificar archivos basados en un fecha YYYY-MM-DD</strong></p>
<p>Este script me permite saber que archivos modifiqué hoy y copiarlos a un directorio. Luego son comprimidos a un archivo update.zip y quedan listos para mandarlos al platudo.</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/>12<br/>13<br/>14<br/>15<br/>16<br/>17<br/>18<br/>19<br/>20<br/>21<br/>22<br/>23<br/>24<br/>25<br/>26<br/>27<br/>28<br/>29<br/>30<br/>31<br/>32<br/>33<br/>34<br/>35<br/>36<br/>37<br/>38<br/>39<br/>40<br/>41<br/>42<br/>43<br/>44<br/></div></td><td><div class="bash codecolorer"><span class="co0"># get_files_for_day.sh </span><br/>
<span class="co0">#!/bin/bash</span><br/>
<br/>
<span class="co0"># guardar primer argumento en date</span><br/>
<span class="re2">date</span>=<span class="st0">"$1"</span><br/>
<span class="kw1">if</span> <span class="br0">[</span><span class="re1">$date</span> == <span class="st0">""</span><span class="br0">]</span>; <span class="kw1">then</span><br/>
<span class="co0"># asignar fecha de hoy</span><br/>
<span class="re2">today</span>=$<span class="br0">(</span><span class="kw2">date</span> +<span class="sy0">%</span>Y-<span class="sy0">%</span>m-<span class="sy0">%</span>d<span class="br0">)</span><br/>
<span class="co0"># con echo:</span><br/>
<span class="co0"># today=$(echo `date +%Y-%m-%d`)</span><br/>
<span class="kw3">echo</span> <span class="st0">"Fecha no ingresada usando hoy: <span class="es2">$today</span>"</span><br/>
<span class="re2">date</span>=<span class="re1">$today</span><br/>
<span class="kw1">fi</span><br/>
<br/>
<span class="kw3">echo</span> <span class="st0">"Copiar archivos modificados el <span class="es2">$date</span>"</span><br/>
<span class="kw3">echo</span> <span class="st0">"&gt; desde originales/ a modificados/"</span><br/>
<br/>
<span class="re2">i</span>=<span class="nu0">0</span><br/>
<span class="co0"># -p evita error si directorio existe</span><br/>
<span class="kw2">mkdir</span> <span class="re5">-p</span> modificados<span class="sy0">/</span><br/>
<span class="kw1">for</span> <span class="kw2">file</span> <span class="kw1">in</span> $<span class="br0">(</span><span class="kw2">ls</span> originales<span class="sy0">/*</span>.inc<span class="br0">)</span><br/>
<span class="kw1">do</span><br/>
    <span class="co0"># tomar columna 6 de ls -l</span><br/>
    <span class="co0"># que es la fecha: YYYY-MM-DD</span><br/>
    <span class="re2">getdate</span>=$<span class="br0">(</span><span class="kw2">ls</span> <span class="re5">-l</span> <span class="re1">$file</span> <span class="sy0">|</span> <span class="kw2">awk</span> <span class="st_h">'{ print $6 }'</span><span class="br0">)</span><br/>
    <span class="co0"># si es igual a date</span><br/>
    <span class="kw1">if</span> <span class="br0">[</span> <span class="st0">"<span class="es2">$getdate</span>"</span> == <span class="st0">"<span class="es2">$date</span>"</span> <span class="br0">]</span>; <span class="kw1">then</span><br/>
    <span class="co0"># copiar a modificados/</span><br/>
    <span class="kw2">cp</span> <span class="re1">$file</span> modificados<span class="sy0">/</span><br/>
    <span class="co0"># contando</span><br/>
    <span class="kw3">let</span> i++<br/>
    <span class="co0"># 2 formas de obtener sólo nombre de archivo:</span><br/>
    <span class="co0"># extraer substring enpezando en caracter 11</span><br/>
    <span class="co0"># file2=${file:11}</span><br/>
    <span class="co0"># cortar substring despues de /</span><br/>
    <span class="re2">file2</span>=<span class="sy0">`</span><span class="kw3">echo</span> <span class="re1">$file</span> <span class="sy0">|</span> <span class="kw2">cut</span> <span class="re5">-d</span> <span class="st0">"/"</span> <span class="re5">-f</span> <span class="nu0">2</span><span class="sy0">`</span><br/>
    <span class="kw3">echo</span> <span class="st0">"<span class="es2">$getdate</span> == <span class="es2">$date</span> =&gt; copiar <span class="es2">$file2</span>"</span>    <br/>
    <span class="kw1">fi</span><br/>
<span class="kw1">done</span><br/>
<br/>
<span class="kw3">echo</span> <span class="st0">"<span class="es2">$i</span> archivos copiados."</span><br/>
<span class="kw3">echo</span> <span class="st0">"Comprimir..."</span><br/>
<span class="kw2">zip</span> update.zip modificados<span class="sy0">/*</span><br/>
<span class="kw3">echo</span> <span class="st0">"LISTO"</span></div></td></tr></tbody></table></div>
<p><strong>Ejecución:</strong></p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/>12<br/>13<br/>14<br/>15<br/>16<br/>17<br/>18<br/>19<br/>20<br/>21<br/>22<br/>23<br/>24<br/>25<br/>26<br/>27<br/>28<br/>29<br/>30<br/>31<br/></div></td><td><div class="bash codecolorer">$ <span class="kw2">chmod</span> a+x get_files_for_day.sh<br/>
<br/>
$ ll<br/>
total <span class="nu0">20</span><br/>
<span class="re5">-rwxr-xr-x</span> <span class="nu0">1</span> nomikos nomikos   <span class="nu0">953</span> <span class="nu0">2010</span>-06-07 <span class="nu0">15</span>:<span class="nu0">55</span> get_files_for_day.sh<br/>
drwxr-xr-x <span class="nu0">2</span> nomikos nomikos  <span class="nu0">4096</span> <span class="nu0">2010</span>-06-07 <span class="nu0">15</span>:<span class="nu0">18</span> modificados<br/>
drwxr-xr-x <span class="nu0">2</span> nomikos nomikos <span class="nu0">12288</span> <span class="nu0">2010</span>-06-07 <span class="nu0">14</span>:<span class="nu0">29</span> originales<br/>
<br/>
<span class="co0"># ./get_files_for_day.sh YYYY-MM-DD</span><br/>
$ .<span class="sy0">/</span>get_files_for_day.sh <br/>
Fecha no ingresada usando hoy: <span class="nu0">2010</span>-06-07<br/>
Copiar archivos modificados el <span class="nu0">2010</span>-06-07<br/>
<span class="sy0">&gt;</span> desde originales<span class="sy0">/</span> a modificados<span class="sy0">/</span><br/>
<span class="nu0">2010</span>-06-07 == <span class="nu0">2010</span>-06-07 =<span class="sy0">&gt;</span> copiar growing_tree_toys.inc<br/>
<span class="nu0">2010</span>-06-07 == <span class="nu0">2010</span>-06-07 =<span class="sy0">&gt;</span> copiar hip_green_deals.inc<br/>
<span class="nu0">2010</span>-06-07 == <span class="nu0">2010</span>-06-07 =<span class="sy0">&gt;</span> copiar hobbytron.inc<br/>
...<br/>
<span class="nu0">89</span> archivos copiados.<br/>
Comprimir...<br/>
  adding: modificados<span class="sy0">/</span>growing_tree_toys.inc <span class="br0">(</span>deflated <span class="nu0">44</span><span class="sy0">%</span><span class="br0">)</span><br/>
  adding: modificados<span class="sy0">/</span>hip_green_deals.inc <span class="br0">(</span>deflated <span class="nu0">45</span><span class="sy0">%</span><span class="br0">)</span><br/>
  adding: modificados<span class="sy0">/</span>hobbytron.inc <span class="br0">(</span>deflated <span class="nu0">42</span><span class="sy0">%</span><span class="br0">)</span><br/>
...<br/>
LISTO<br/>
<br/>
$ ll<br/>
total <span class="nu0">68</span><br/>
<span class="re5">-rwxr-xr-x</span> <span class="nu0">1</span> nomikos nomikos  <span class="nu0">1058</span> <span class="nu0">2010</span>-06-07 <span class="nu0">16</span>:<span class="nu0">20</span> get_files_for_day.sh<br/>
drwxr-xr-x <span class="nu0">2</span> nomikos nomikos  <span class="nu0">4096</span> <span class="nu0">2010</span>-06-07 <span class="nu0">15</span>:<span class="nu0">18</span> modificados<br/>
drwxr-xr-x <span class="nu0">2</span> nomikos nomikos <span class="nu0">12288</span> <span class="nu0">2010</span>-06-07 <span class="nu0">14</span>:<span class="nu0">29</span> originales<br/>
<span class="re5">-rw-r--r--</span> <span class="nu0">1</span> nomikos nomikos <span class="nu0">45456</span> <span class="nu0">2010</span>-06-07 <span class="nu0">16</span>:<span class="nu0">19</span> update.zip <span class="co0"># o/ o</span></div></td></tr></tbody></table></div>
<p>Manual en ?inea: <a href="http://tldp.org/LDP/abs/html/" target="_blank">Advanced Bash-Scripting Guide</a></p>
<p>___<br/>
Más sobre codificar bucles sobre un directorio usando bash: <a href="http://www.cyberciti.biz/faq/unix-loop-through-files-in-a-directory/" target="_blank">http://www.cyberciti.biz/faq/unix-loop-through-files-in-a-directory/</a></p>
<p>No related posts.</p>
<p class="nk-meta">Publicado en nomikos.org · recuperado de <a href="https://web.archive.org/web/20140701065305/http://nomikos.org/2010/06/script-para-copiar-archivos-modificados-en-un-dia-especifico/">Wayback Machine</a> (página archivada) · <a href="../../2010.html">más posts de 2010</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2010-06-06-netbeans-no-tiene-word-wrap-what/index.html">← Netbeans no tiene word wrap… What?</a><a class="next" href="../2010-06-08-wordpress-plugin-calculadora-chmod/index.html">Wordpress plugin - calculadora chmod. →</a></nav>
</div>
