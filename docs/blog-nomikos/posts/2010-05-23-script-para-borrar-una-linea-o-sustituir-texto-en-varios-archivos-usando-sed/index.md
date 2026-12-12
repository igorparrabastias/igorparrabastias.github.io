---
title: "Script para borrar una línea o sustituir texto en varios archivos usando sed."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a class="on" href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">May</span><span class="d">23</span><span class="y">2010</span></div><h1 class="nk-title">Script para borrar una línea o sustituir texto en varios archivos usando sed.<small>23 de mayo de 2010 · nomikos.org</small></h1></div>
<div class="nk-story">
<p>En esta caso quiero borrar completamente una línea en alrededor de 200 archivos. Para ello usamos sed (Stream EDitor), un comando que permite modificar archivos de texto línea a línea.</p>
<p>Los archivos contienen instrucciones PHP, tienen extensión .inc y la línea a eliminar es:</p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="php codecolorer"><span class="re0">$store</span><span class="br0">[</span><span class="st_h">'status'</span><span class="br0">]</span> <span class="sy0">=</span> <span class="st_h">''</span><span class="sy0">;</span></div></td></tr></tbody></table></div>
<p>Es una línea en que hay que escapar varios caracteres para poder usar expresiones regulares.<br/>
Creamos un archivo sed.sh con las siguientes instrucciones:</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/></div></td><td><div class="bash codecolorer"><span class="co0">#!/bin/bash</span><br/>
<br/>
<span class="kw1">for</span> <span class="kw2">file</span> <span class="kw1">in</span> $<span class="br0">(</span><span class="kw2">ls</span> <span class="sy0">*</span>.inc<span class="br0">)</span><br/>
<span class="kw1">do</span><br/>
<span class="kw2">sed</span> <span class="st0">"/<span class="es2">$store</span>['status'] = '';/d"</span> <span class="re1">$file</span> <span class="sy0">&gt;</span> dir<span class="sy0">/</span><span class="re1">$file</span><br/>
<span class="kw1">done</span></div></td></tr></tbody></table></div>
<p>Para sustituir texto:</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/></div></td><td><div class="bash codecolorer"><span class="co0">#!/bin/bash</span><br/>
<br/>
<span class="kw1">for</span> <span class="kw2">file</span> <span class="kw1">in</span> $<span class="br0">(</span><span class="kw2">ls</span> <span class="sy0">*</span>.inc<span class="br0">)</span><br/>
<span class="kw1">do</span><br/>
<span class="kw2">sed</span> <span class="re5">-i</span> <span class="st0">"s/buscar/sustituir/"</span> <span class="re1">$file</span><br/>
<span class="kw1">done</span></div></td></tr></tbody></table></div>
<p>Para el primer caso (borrar) hemos usado el modificador /d y los archivos modificados serán creados en el directorio <em>dir</em>.</p>
<p>Para sustituir: sed -i ‘s/buscar/sustituir/’. La opción -i (in-place) permite hacer los cambios en el mismo archivo, al contrario que en el primer caso. <a href="http://www.gnu.org/software/sed/manual/html_node/Invoking-sed.html" target="_blank">http://www.gnu.org/software/sed/manual/html_node/Invoking-sed.html</a></p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/></div></td><td><div class="bash codecolorer"><span class="co0"># hacer ejecutable</span><br/>
<span class="kw2">chmod</span> a+x sed.sh<br/>
<span class="co0"># correr en el mismo directorio en que están los archivos</span><br/>
.<span class="sy0">/</span>sed.sh</div></td></tr></tbody></table></div>
<p>Estas dos aplicaciones de sed son la más útiles y el mayor problema que puedes tener es escapar correctamente caracteres especiales.</p>
<p>___<br/>
Si no es suficiente y quieres saber más: <a href="http://www.grymoire.com/Unix/Sed.html" target="_blank">Sed – An Introduction and Tutorial por Bruce Barnett</a></p>
<p>___<br/>
Más sobre codificar bucles sobre un directorio usando bash: <a href="http://www.cyberciti.biz/faq/unix-loop-through-files-in-a-directory/" target="_blank">http://www.cyberciti.biz/faq/unix-loop-through-files-in-a-directory/</a></p>
<p>No related posts.</p>
<p class="nk-meta">Publicado en nomikos.org · recuperado de <a href="https://web.archive.org/web/20140702054711/http://nomikos.org/2010/05/script-para-borrar-una-linea-o-sustituir-texto-en-varios-archivos-usando-sed/">Wayback Machine</a> (página archivada) · <a href="../../2010.html">más posts de 2010</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2010-05-23-codificacion-de-caracteres-utf-8-o-iso-8859-1/index.html">← Codificación de caracteres: UTF-8 o ISO-8859-1.</a><a class="next" href="../2010-05-25-como-leermontar-isomdf-en-linux/index.html">Cómo leer/montar ISO/MDF en linux. →</a></nav>
</div>
