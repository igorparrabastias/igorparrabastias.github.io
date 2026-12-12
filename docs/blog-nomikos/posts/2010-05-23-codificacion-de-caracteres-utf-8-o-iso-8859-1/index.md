---
title: "Codificación de caracteres: UTF-8 o ISO-8859-1."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a class="on" href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">May</span><span class="d">23</span><span class="y">2010</span></div><h1 class="nk-title">Codificación de caracteres: UTF-8 o ISO-8859-1.<small>23 de mayo de 2010 · nomikos.org</small></h1></div>
<div class="nk-story">
<div class="" photodropper=""><a href="http://www.flickr.com/photos/22809317@N04/4498469322/" target="_blank" title="Gmail can't handle unicode names"><img alt="Gmail can't handle unicode names" border="0" loading="lazy" src="img/ext-81623013d15d.jpg"/></a><br/><small><a href="http://creativecommons.org/licenses/by-sa/2.0/" target="_blank" title="Attribution-ShareAlike License"></a> <a href="http://www.photodropper.com/photos/" target="_blank">photo</a> credit: <a href="http://www.flickr.com/photos/22809317@N04/4498469322/" target="_blank" title="drewgstephens">drewgstephens</a></small></div>
<p>Usar UTF-8 (Unicode) o ISO-8859-1 (Alfabetos usados en occidente) en la codificación de caracteres no es una decisión que deba hacerse a la ligera.</p>
<p><strong>Consideraciones principales:</strong></p>
<p>1.- Bytes requeridos: UTF-8 puede usar hasta 4 bytes para codificar en vez de uno solo (ISO-8859-1). Un byte alcanza para 256 combinaciones con sus ocho bits que son suficientes para todo el alfabeto latino usado en occidente. Con dos bytes abarca el cirílico (ruso) y griego (también usado en matemáticas). Más bytes pueden ser necesarios para alfabetos extremadamente complicados como el chino, árabe o hindi.<br/>
Esto debe ser considerado al definir campos en una base de datos.</p>
<p>2.- Funciones manejadoras: En PHP funciones para tratar cadenas de texto como substr(), strpos(), strlen() no están pensadas para ambientes multibytes. Esto fácilmente puede devenir en variados errores. También la función mail() y las para expresiones regulares pueden verse afectadas. Para estos casos existen funciones dedicadas cuyo sufijo es mb_ (de multibyte).<br/>
No es necesario reescribir el código para adaptar scripts a un ambiente multibyte. PHP puede realizar sobrecarga de funciones (<a href="http://www.php.net/manual/en/mbstring.overload.php" target="_blank">Function Overloading Features</a>) si se lo indicas en su archivo de configuración php.ini, con lo que automáticamente usará las funciones más adecuadas.</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/></div></td><td><div class="bash codecolorer"><span class="co0"># usa 1 para sobrecargar mail()</span><br/>
<span class="co0"># usa 2 para sobrecargar funciones de cadenas</span><br/>
<span class="co0"># usa 4 para sobrecargar expresiones regulares</span><br/>
<span class="co0"># usa la suma para varias opciones</span><br/>
mbstring.func_overload = <span class="nu0">7</span></div></td></tr></tbody></table></div>
<p>Averiguar si tienes la extensión <em>mbstring</em> necesaria para tener estas características:</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/>12<br/>13<br/>14<br/>15<br/>16<br/>17<br/>18<br/>19<br/></div></td><td><div class="bash codecolorer">$ php -i<span class="sy0">|</span><span class="kw2">grep</span> mbstring<br/>
<span class="co0"># si la tienes debe responder algo como esto</span><br/>
mbstring<br/>
mbstring extension makes use of <span class="st0">"streamable kanji code filter and converter"</span>, <span class="kw2">which</span> is distributed under the GNU Lesser General Public License version <span class="nu0">2.1</span>.<br/>
mbstring.detect_order =<span class="sy0">&gt;</span> no value =<span class="sy0">&gt;</span> no value<br/>
mbstring.encoding_translation =<span class="sy0">&gt;</span> Off =<span class="sy0">&gt;</span> Off<br/>
mbstring.func_overload =<span class="sy0">&gt;</span> <span class="nu0">7</span> =<span class="sy0">&gt;</span> <span class="nu0">7</span><br/>
mbstring.http_input =<span class="sy0">&gt;</span> pass =<span class="sy0">&gt;</span> pass<br/>
mbstring.http_output =<span class="sy0">&gt;</span> pass =<span class="sy0">&gt;</span> pass<br/>
mbstring.internal_encoding =<span class="sy0">&gt;</span> no value =<span class="sy0">&gt;</span> no value<br/>
mbstring.language =<span class="sy0">&gt;</span> neutral =<span class="sy0">&gt;</span> neutral<br/>
mbstring.strict_detection =<span class="sy0">&gt;</span> Off =<span class="sy0">&gt;</span> Off<br/>
mbstring.substitute_character =<span class="sy0">&gt;</span> no value =<span class="sy0">&gt;</span> no value<br/>
<br/>
<span class="co0"># puedes ver todos los módulos (extensiones) cargados con la opción -m</span><br/>
$ php <span class="re5">-m</span><br/>
<br/>
$ php -m<span class="sy0">|</span><span class="kw2">grep</span> mbstring<br/>
mbstring</div></td></tr></tbody></table></div>
<p>Si no está puedes instalar esta extensión PHP fácilmente (phpMyAdmin siempre la pide a gritos):</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/></div></td><td><div class="bash codecolorer"><span class="co0"># Ubuntu</span><br/>
<span class="kw2">sudo</span> <span class="kw2">apt-get</span> <span class="kw2">install</span> php5-mbstring<br/>
<span class="co0"># Red Hat y compañia</span><br/>
<span class="kw2">sudo</span> yum <span class="kw2">install</span> php-mbstring</div></td></tr></tbody></table></div>
<p>Si puedes elegir prefiere UTF-8 que es un sobreconjunto de ISO-8859-1. Ambos funcionarán igual de bien para aplicaciones en español o inglés. Pero si se da el caso en que debas considerar idiomas no occidentales, entonces estos consejos te servirán.</p>
<p>Otros comandos útiles pueden ser los siguientes:</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/>12<br/>13<br/>14<br/>15<br/>16<br/>17<br/></div></td><td><div class="bash codecolorer"><span class="co0"># codificación de caracteres interna en PHP</span><br/>
mb_internal_encoding<span class="br0">(</span><span class="st_h">'UTF-8'</span><span class="br0">)</span>;<br/>
<br/>
<span class="co0"># codificación de caracteres en la base de datos</span><br/>
<span class="co0"># al iniciar una conexión con PHP</span><br/>
mysql_query<span class="br0">(</span><span class="st0">"SET NAMES 'utf8';"</span><span class="br0">)</span>;<br/>
mysql_query<span class="br0">(</span><span class="st0">"SET CHARACTER SET 'utf8';"</span><span class="br0">)</span>;<br/>
<br/>
<span class="co0"># codificación de caracteres enviada al cliente o</span><br/>
<span class="co0"># navegador desde PHP</span><br/>
header<span class="br0">(</span><span class="st_h">'Content-type: text/html; charset=UTF-8'</span><span class="br0">)</span>;<br/>
<br/>
<span class="co0"># encabezado en documentos XML</span><br/>
<span class="sy0">&lt;</span>?xml <span class="re2">version</span>=<span class="st0">"1.0"</span> <span class="re2">encoding</span>=<span class="st0">"utf-8"</span> ?<span class="sy0">&gt;</span> <br/>
<br/>
<span class="co0"># META en documentos HTML/XHTML</span><br/>
<span class="sy0">&lt;</span>meta http-equiv=<span class="st0">"Content-Type"</span> <span class="re2">content</span>=<span class="st0">"text/html;charset=utf-8"</span> <span class="sy0">/&gt;</span></div></td></tr></tbody></table></div>
<hr/>
<div class="" photodropper=""><a href="http://www.flickr.com/photos/72645106@N00/4590213645/" target="_blank" title="Unicode poster"><img alt="Unicode poster" border="0" loading="lazy" src="img/ext-38ebeb2d0391.jpg"/></a><br/><small><a href="http://creativecommons.org/licenses/by-sa/2.0/" target="_blank" title="Attribution-ShareAlike License"></a> <a href="http://www.photodropper.com/photos/" target="_blank">photo</a> credit: <a href="http://www.flickr.com/photos/72645106@N00/4590213645/" target="_blank" title="Max Braun">Max Braun</a></small></div>
<p>No related posts.</p>
<p class="nk-meta">Publicado en nomikos.org · recuperado de <a href="https://web.archive.org/web/20140702054742/http://nomikos.org/2010/05/codificacion-de-caracteres-utf-8-o-iso-8859-1/">Wayback Machine</a> (página archivada) · <a href="../../2010.html">más posts de 2010</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2010-05-19-instalar-extensiones-de-firefox-incompatibles-con-ultimas-versiones/index.html">← Instalar extensiones de firefox incompatibles con últimas versiones.</a><a class="next" href="../2010-05-23-script-para-borrar-una-linea-o-sustituir-texto-en-varios-archivos-usando-sed/index.html">Script para borrar una línea o sustituir texto en varios archivos usando sed. →</a></nav>
</div>
