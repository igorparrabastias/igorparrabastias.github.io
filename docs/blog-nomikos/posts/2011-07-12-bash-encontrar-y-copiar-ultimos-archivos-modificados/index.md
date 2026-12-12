---
title: "Bash: Encontrar y copiar últimos archivos modificados."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a href="../../2010.html">2010</a><a class="on" href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Jul</span><span class="d">12</span><span class="y">2011</span></div><h1 class="nk-title">Bash: Encontrar y copiar últimos archivos modificados.<small>12 de julio de 2011 · nomikos.info</small></h1></div>
<div class="nk-story">
<p>Este tipo de comandos son muy útiles cuando trabajas con muchos archivos:</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="bash codecolorer">$ <span class="kw2">find</span> . <span class="re5">-type</span> f <span class="re5">-mmin</span> <span class="re5">-180</span> <span class="re5">-exec</span> <span class="kw2">cp</span> <span class="re5">--parents</span> <span class="br0">{</span><span class="br0">}</span> <span class="sy0">/</span>home<span class="sy0">/</span>nomikos<span class="sy0">/</span><span class="kw2">dir</span> \; <span class="re5">-print</span></div></td></tr></tbody></table></div>
<p>Explicación:</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/>12<br/>13<br/>14<br/>15<br/>16<br/>17<br/>18<br/>19<br/>20<br/>21<br/>22<br/>23<br/>24<br/>25<br/>26<br/>27<br/>28<br/>29<br/></div></td><td><div class="bash codecolorer"><span class="co0"># comando find. (el alma de la fiesta)</span><br/>
<span class="kw2">find</span><br/>
<br/>
<span class="co0"># directorio actual</span><br/>
.<br/>
<br/>
<span class="co0"># encontrar archivos</span><br/>
<span class="re5">-type</span> f<br/>
<br/>
<span class="co0"># TIP: encontrar directorios</span><br/>
<span class="re5">-type</span> d<br/>
<br/>
<span class="co0"># modificados los ultimos 180 minutos</span><br/>
<span class="re5">-mmin</span> <span class="re5">-180</span><br/>
<br/>
<span class="co0"># TIP: modificados los ultimos 2 dias</span><br/>
<span class="re5">-mtime</span> <span class="re5">-2</span><br/>
<br/>
<span class="co0"># copiar incluyendo toda la ruta de directorios (LA raja)</span><br/>
<span class="kw2">cp</span> <span class="re5">--parents</span><br/>
<br/>
<span class="co0"># directorio de destino</span><br/>
<span class="sy0">/</span>home<span class="sy0">/</span>nomikos<span class="sy0">/</span><span class="kw2">dir</span><br/>
<br/>
<span class="co0"># mostrar salida (archivos copiados). si  no no se muestra nada</span><br/>
<span class="re5">-print</span><br/>
<br/>
<span class="co0"># ejecutar ... sobre el resultado de comando find</span><br/>
<span class="re5">-exec</span> ... \;</div></td></tr></tbody></table></div>


<hr/><p><h2>Posts relacionados:</h2><ol><li><a href="../2010-06-07-script-para-copiar-archivos-modificados-en-un-dia-especifico/index.html" rel="bookmark" title="Permanent Link: Script para copiar archivos modificados en un día específico.">Script para copiar archivos modificados en un día específico.</a></li>
<li><a href="../2009-08-18-chmod-avanzado/index.html" rel="bookmark" title="Permanent Link: Comando chmod -R (recursivo) en directorios y archivos por separado.">Comando chmod -R (recursivo) en directorios y archivos por separado.</a></li>
<li><a href="../2009-02-20-reutilizacion-de-comandos-en-bash-con-history-y-fc/index.html" rel="bookmark" title="Permanent Link: Reutilización de comandos en bash con history y fc.">Reutilización de comandos en bash con history y fc.</a></li>
<li><a href="../2010-05-23-script-para-borrar-una-linea-o-sustituir-texto-en-varios-archivos-usando-sed/index.html" rel="bookmark" title="Permanent Link: Script para borrar una línea o sustituir texto en varios archivos usando sed.">Script para borrar una línea o sustituir texto en varios archivos usando sed.</a></li>
<li><a href="../2009-05-18-encontrar-url-de-radios-dentro-de-paginas-web-usando-wget-y-less/index.html" rel="bookmark" title="Permanent Link: Encontrar URL de radios dentro de páginas web usando wget y less.">Encontrar URL de radios dentro de páginas web usando wget y less.</a></li>
</ol></p>
<p class="nk-meta">Publicado en nomikos.info · recuperado de <a href="https://web.archive.org/web/20111117133710/http://nomikos.info/2011/07/12/bash-encontrar-y-copiar-ultimos-archivos-modificados.html">Wayback Machine</a> (página archivada) · <a href="../../2011.html">más posts de 2011</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2011-07-07-mysql-sumar-el-total-de-varias-columnas/index.html">← MySQL: Sumar el total de varias columnas.</a><a class="next" href="../2011-09-09-php-instalar-curl-en-ubuntu/index.html">PHP: Instalar cURL en Ubuntu. →</a></nav>
</div>
