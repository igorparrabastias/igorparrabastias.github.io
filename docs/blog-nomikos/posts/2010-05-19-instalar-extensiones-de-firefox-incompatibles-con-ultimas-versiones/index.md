---
title: "Instalar extensiones de firefox incompatibles con últimas versiones."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a class="on" href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">May</span><span class="d">19</span><span class="y">2010</span></div><h1 class="nk-title">Instalar extensiones de firefox incompatibles con últimas versiones.<small>19 de mayo de 2010 · nomikos.org</small></h1></div>
<div class="nk-story">
<p>La mayoría de las incompatibilidades de algunas extensiones de Firefox se deben a configuración y no a una imposibilidad técnica. Usemos como ejemplo “CodeIgniter UserGuide Firefox Extension”</p>
<p><a href="img/9b5635c00e.png"><img alt="" class="aligncenter size-full wp-image-943" height="132" loading="lazy" src="img/9b5635c00e.png" title="Extension Firefox incompatible " width="423"/></a></p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/>12<br/>13<br/>14<br/>15<br/></div></td><td><div class="bash codecolorer"><span class="co0"># Primero baja el archivo xpi</span><br/>
$ <span class="kw2">wget</span> http:<span class="sy0">//</span>www.kintek.com.au<span class="sy0">/</span>CodeIgniterMenu.xpi<br/>
<span class="co0"># En windows usa "Guardar link como..."</span><br/>
<br/>
<span class="co0"># desempaquetar a un directorio temporal</span><br/>
$ <span class="kw2">unzip</span> <span class="re5">-d</span> tempdir CodeIgniterMenu.xpi <br/>
<span class="co0"># En windows usa winzip...</span><br/>
<br/>
<span class="co0"># cambiar directorio y listar</span><br/>
$ <span class="kw3">cd</span> tempdir<span class="sy0">/</span> <span class="sy0">&amp;&amp;</span> ll<br/>
total <span class="nu0">16</span><br/>
drwxr-xr-x <span class="nu0">3</span> nomikos nomikos <span class="nu0">4096</span> <span class="nu0">2008</span>-<span class="nu0">12</span>-03 <span class="nu0">14</span>:<span class="nu0">52</span> chrome<br/>
<span class="re5">-rw-r--r--</span> <span class="nu0">1</span> nomikos nomikos  <span class="nu0">136</span> <span class="nu0">2008</span>-<span class="nu0">12</span>-03 <span class="nu0">14</span>:<span class="nu0">51</span> chrome.manifest<br/>
drwxr-xr-x <span class="nu0">3</span> nomikos nomikos <span class="nu0">4096</span> <span class="nu0">2008</span>-<span class="nu0">12</span>-03 09:02 defaults<br/>
<span class="re5">-rw-r--r--</span> <span class="nu0">1</span> nomikos nomikos <span class="nu0">1060</span> <span class="nu0">2009</span>-08-04 <span class="nu0">12</span>:07 install.rdf</div></td></tr></tbody></table></div>
<p>Esta es un estrutura básica de una extensión FF. Nos interesa install.rdf.</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/></div></td><td><div class="bash codecolorer"><span class="co0"># editar (con un editor de texto)</span><br/>
$ <span class="kw2">vi</span> install.rdf<br/>
<span class="co0"># En windows usa notepad</span></div></td></tr></tbody></table></div>
<div class="codecolorer-container xml blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/>12<br/>13<br/>14<br/>15<br/>16<br/>17<br/>18<br/>19<br/>20<br/>21<br/>22<br/>23<br/>24<br/>25<br/>26<br/>27<br/>28<br/>29<br/></div></td><td><div class="xml codecolorer"># Contenido:<br/>
<br/>
<span class="sc3"><span class="re1">&lt;?xml</span> <span class="re0">version</span>=<span class="st0">"1.0"</span><span class="re2">?&gt;</span></span><br/>
<span class="sc3"><span class="re1">&lt;RDF</span> <span class="re0">xmlns</span>=<span class="st0">"http://www.w3.org/1999/02/22-rdf-syntax-ns#"</span></span><br/>
<span class="sc3">     <span class="re0">xmlns:em</span>=<span class="st0">"http://www.mozilla.org/2004/em-rdf#"</span><span class="re2">&gt;</span></span><br/>
<br/>
<span class="sc3"><span class="re1">&lt;Description</span> <span class="re0">about</span>=<span class="st0">"urn:mozilla:install-manifest"</span><span class="re2">&gt;</span></span><br/>
  <span class="sc3"><span class="re1">&lt;em:id<span class="re2">&gt;</span></span></span>cimenu@kintek.com.au<span class="sc3"><span class="re1">&lt;/em:id<span class="re2">&gt;</span></span></span><br/>
  <span class="sc3"><span class="re1">&lt;em:version<span class="re2">&gt;</span></span></span>1<span class="sc3"><span class="re1">&lt;/em:version<span class="re2">&gt;</span></span></span><br/>
  <span class="sc3"><span class="re1">&lt;em:type<span class="re2">&gt;</span></span></span>2<span class="sc3"><span class="re1">&lt;/em:type<span class="re2">&gt;</span></span></span><br/>
  <span class="sc3"><span class="re1">&lt;em:iconURL<span class="re2">&gt;</span></span></span>chrome://CodeIgniterMenu/content/images/ci_mres.png<span class="sc3"><span class="re1">&lt;/em:iconURL<span class="re2">&gt;</span></span></span><br/>
<br/>
  <span class="sc-1">&lt;!-- Target Application this extension can install into,</span><br/>
<span class="sc-1">       with minimum and maximum supported versions. --&gt;</span><br/>
  <span class="sc3"><span class="re1">&lt;em:targetApplication<span class="re2">&gt;</span></span></span><br/>
    <span class="sc3"><span class="re1">&lt;Description<span class="re2">&gt;</span></span></span><br/>
      <span class="sc3"><span class="re1">&lt;em:id<span class="re2">&gt;</span></span></span>{ec8030f7-c20a-464f-9b0e-13a3a9e97384}<span class="sc3"><span class="re1">&lt;/em:id<span class="re2">&gt;</span></span></span><br/>
      <span class="sc3"><span class="re1">&lt;em:minVersion<span class="re2">&gt;</span></span></span>3.0<span class="sc3"><span class="re1">&lt;/em:minVersion<span class="re2">&gt;</span></span></span><br/>
      <span class="sc3"><span class="re1">&lt;em:maxVersion<span class="re2">&gt;</span></span></span>3.5.*<span class="sc3"><span class="re1">&lt;/em:maxVersion<span class="re2">&gt;</span></span></span><br/>
    <span class="sc3"><span class="re1">&lt;/Description<span class="re2">&gt;</span></span></span><br/>
  <span class="sc3"><span class="re1">&lt;/em:targetApplication<span class="re2">&gt;</span></span></span><br/>
<br/>
  <span class="sc-1">&lt;!-- Front End MetaData --&gt;</span><br/>
  <span class="sc3"><span class="re1">&lt;em:name<span class="re2">&gt;</span></span></span>Code Igniter Menu<span class="sc3"><span class="re1">&lt;/em:name<span class="re2">&gt;</span></span></span><br/>
  <span class="sc3"><span class="re1">&lt;em:description<span class="re2">&gt;</span></span></span>A simple menu for the Code Igniter PHP Framework documentation.<span class="sc3"><span class="re1">&lt;/em:description<span class="re2">&gt;</span></span></span><br/>
  <span class="sc3"><span class="re1">&lt;em:creator<span class="re2">&gt;</span></span></span>Simon Lang<span class="sc3"><span class="re1">&lt;/em:creator<span class="re2">&gt;</span></span></span><br/>
  <span class="sc3"><span class="re1">&lt;em:homepageURL<span class="re2">&gt;</span></span></span>http://www.kintek.com.au/<span class="sc3"><span class="re1">&lt;/em:homepageURL<span class="re2">&gt;</span></span></span><br/>
<span class="sc3"><span class="re1">&lt;/Description<span class="re2">&gt;</span></span></span><br/>
<span class="sc3"><span class="re1">&lt;/RDF<span class="re2">&gt;</span></span></span></div></td></tr></tbody></table></div>
<p>En la linea 19 se configura la máxima versión para la que la extensión funcionará. Es un dato bastante arbitrario.</p>
<div class="codecolorer-container xml blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="xml codecolorer">      <span class="sc3"><span class="re1">&lt;em:maxVersion<span class="re2">&gt;</span></span><span class="re1">&lt;b<span class="re2">&gt;</span></span></span>3.5.*<span class="sc3"><span class="re1">&lt;/b<span class="re2">&gt;</span></span><span class="re1">&lt;/em:maxVersion<span class="re2">&gt;</span></span></span></div></td></tr></tbody></table></div>
<p>Simplemente hagamosla compatible con todas las versiones 3.*</p>
<div class="codecolorer-container xml blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="xml codecolorer">      <span class="sc3"><span class="re1">&lt;em:maxVersion<span class="re2">&gt;</span></span><span class="re1">&lt;b<span class="re2">&gt;</span></span></span>3.*<span class="sc3"><span class="re1">&lt;/b<span class="re2">&gt;</span></span><span class="re1">&lt;/em:maxVersion<span class="re2">&gt;</span></span></span></div></td></tr></tbody></table></div>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/>12<br/>13<br/>14<br/>15<br/>16<br/>17<br/>18<br/>19<br/>20<br/></div></td><td><div class="bash codecolorer"><span class="co0"># para continuar debemos estar en el mismo directorio</span><br/>
$ ll<br/>
total <span class="nu0">16</span><br/>
drwxr-xr-x <span class="nu0">3</span> nomikos nomikos   <span class="nu0">4096</span> <span class="nu0">2008</span>-<span class="nu0">12</span>-03 <span class="nu0">14</span>:<span class="nu0">52</span> chrome<br/>
<span class="re5">-rw-r--r--</span> <span class="nu0">1</span> nomikos nomikos    <span class="nu0">136</span> <span class="nu0">2008</span>-<span class="nu0">12</span>-03 <span class="nu0">14</span>:<span class="nu0">51</span> chrome.manifest<br/>
drwxr-xr-x <span class="nu0">3</span> nomikos nomikos   <span class="nu0">4096</span> <span class="nu0">2008</span>-<span class="nu0">12</span>-03 09:02 defaults<br/>
<span class="re5">-rw-r--r--</span> <span class="nu0">1</span> nomikos nomikos   <span class="nu0">1060</span> <span class="nu0">2010</span>-05-<span class="nu0">19</span> <span class="nu0">23</span>:<span class="nu0">42</span> install.rdf<br/>
<br/>
<span class="co0"># empaquetar (compresión zip) con una extensión xpi</span><br/>
$ <span class="kw2">zip</span> <span class="re5">-r</span> addon-compatible.xpi <span class="sy0">*</span><br/>
<span class="co0"># En windows usa winzip y luego cambia la extensión zip a xpi</span><br/>
<br/>
<span class="co0"># ahora tendrás la nueva extensión lista opara usar</span><br/>
$ ll<br/>
total <span class="nu0">564</span><br/>
drwxr-xr-x <span class="nu0">3</span> nomikos nomikos   <span class="nu0">4096</span> <span class="nu0">2008</span>-<span class="nu0">12</span>-03 <span class="nu0">14</span>:<span class="nu0">52</span> chrome<br/>
<span class="re5">-rw-r--r--</span> <span class="nu0">1</span> nomikos nomikos    <span class="nu0">136</span> <span class="nu0">2008</span>-<span class="nu0">12</span>-03 <span class="nu0">14</span>:<span class="nu0">51</span> chrome.manifest<br/>
drwxr-xr-x <span class="nu0">3</span> nomikos nomikos   <span class="nu0">4096</span> <span class="nu0">2008</span>-<span class="nu0">12</span>-03 09:02 defaults<br/>
<span class="re5">-rw-r--r--</span> <span class="nu0">1</span> nomikos nomikos <span class="nu0">556853</span> <span class="nu0">2010</span>-05-<span class="nu0">19</span> <span class="nu0">23</span>:<span class="nu0">45</span> addon-compatible.xpi<br/>
<span class="re5">-rw-r--r--</span> <span class="nu0">1</span> nomikos nomikos   <span class="nu0">1060</span> <span class="nu0">2010</span>-05-<span class="nu0">19</span> <span class="nu0">23</span>:<span class="nu0">42</span> install.rdf</div></td></tr></tbody></table></div>
<p>Para instalarla puedes usar “Abrir archivo” del menú de Firefox o arrastrar y soltar dentro de la ventana principal.</p>
<p>Gracias, gracias, sí, lo sé, gracias, gracias.-</p>
<p>No related posts.</p>
<p class="nk-meta">Publicado en nomikos.org · recuperado de <a href="https://web.archive.org/web/20140702045847/http://nomikos.org/2010/05/instalar-extensiones-de-firefox-incompatibles-con-ultimas-versiones/">Wayback Machine</a> (página archivada) · <a href="../../2010.html">más posts de 2010</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2010-02-19-no-package-gnome-doc-utils-found/index.html">← No package ‘gnome-doc-utils’ found</a><a class="next" href="../2010-05-23-codificacion-de-caracteres-utf-8-o-iso-8859-1/index.html">Codificación de caracteres: UTF-8 o ISO-8859-1. →</a></nav>
</div>
