---
title: "Creación de URLs personalizados para plugins de wordpress."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a class="on" href="../../2009.html">2009</a><a href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Jul</span><span class="d">14</span><span class="y">2009</span></div><h1 class="nk-title">Creación de URLs personalizados para plugins de wordpress.<small>14 de julio de 2009 · nomikos.info</small></h1></div>
<div class="nk-story">
<div class="photodropper"><a href="http://www.flickr.com/photos/76067968@N00/3580181241/" target="_blank" title="Kingkong"><img alt="Kingkong" border="0" loading="lazy" src="img/3dbab53f90.jpg"/></a><br/><small><a href="http://creativecommons.org/licenses/by-nc-sa/2.0/" target="_blank" title="Attribution-NonCommercial-ShareAlike License"></a> <a href="http://www.photodropper.com/photos/" target="_blank">photo</a> credit: <a href="http://www.flickr.com/photos/76067968@N00/3580181241/" target="_blank" title="nxtiak">nxtiak</a></small></div>
<p>Si al escribir un plugin para wordpress debes tratar con hyperlinks porque mejor no hacerlos “pretty”, es decir sin los signos ? &amp; =. WP nos facilita la tarea de hacerle entender que datos le hacemos pasar a través de la URL.</p>
<p><br style="clear:both"/></p>
<p>En suma podemos escribir urls casi con total libertad, siempre y cuando sepamos informar a WP que es lo que le queremos decir.</p>
<p>Por ejemplo, una url como:</p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="php codecolorer">http<span class="sy0">:</span><span class="co1">//nomikos.info/myplugin/compre_unas_palomitas_para_ver_la_pelicula_y_las_tengo_grandes_como_kingkong</span></div></td></tr></tbody></table></div>
<p>podemos muy bien hacer que sea interpretada como:</p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/></div></td><td><div class="php codecolorer"><span class="re0">$palomitas</span> <span class="sy0">=</span> <span class="st_h">'grandes'</span><span class="sy0">;</span><br/>
<span class="re0">$pelicula</span> <span class="sy0">=</span> <span class="st_h">'kingkong'</span><span class="sy0">;</span></div></td></tr></tbody></table></div>
<p>si le decimos que:</p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="php codecolorer"><span class="st_h">'compre_unas_palomitas_para_ver_la_pelicula_y_las_tengo_grandes_como_kingkong'</span></div></td></tr></tbody></table></div>
<p>es igual a:</p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="php codecolorer"><span class="st_h">'compre_unas_VAR1_para_ver_la_VAR2_y_las_tengo_VALOR1_como_VALOR2'</span></div></td></tr></tbody></table></div>
<p><span id="more-605"></span></p>
<p>es igual a:</p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="php codecolorer"><span class="st_h">'compre_unas_(\w)_para_ver_la_(\w)_y_las_tengo_(\w)_como_(\w)'</span></div></td></tr></tbody></table></div>
<p>es igual a:</p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="php codecolorer"><span class="st_h">'$matches[1]=$matches[3]&amp;$matches[2]=$matches[4]'</span></div></td></tr></tbody></table></div>
<p>es igual a:</p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="php codecolorer"><span class="st_h">'index.php?$matches[1]=$matches[3]&amp;$matches[2]=$matches[4]'</span></div></td></tr></tbody></table></div>
<p>De esta manera siempre podemos obtener resultados coherentes usando la misma estructura:</p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/></div></td><td><div class="php codecolorer">http<span class="sy0">:</span><span class="co1">//nomikos.info/myplugin/compre_unas_gafas_para_ver_la_orquesta_y_las_tengo_redondas_como_platillos</span><br/>
<br/>
<span class="re0">$gafas</span>  <span class="sy0">=</span> <span class="st_h">'redondas'</span><span class="sy0">;</span><br/>
<span class="re0">$orquesta</span> <span class="sy0">=</span> <span class="st_h">'platillos'</span><span class="sy0">;</span></div></td></tr></tbody></table></div>
<blockquote><p>
\w es una expresión regular que agarra toda palabra formada por caracteres alfanuméricos (el signo _ también puede estar)</p>
<p>\w = [A-Za-z0-9_]<br/>
\d para dígitos 0 al 9<br/>
\s para espacios</p>
<p>en mayúsculas representan sus conjuntos complementarios.</p>
<p>\W cualquier carácter no alfanumérico ni _<br/>
\D cualquier carácter no digito<br/>
\S cualquier carácter menos el espacio</p>
<p>.  cualquier carácter menos el salto de línea<br/>
\n salto de línea<br/>
\r retorno de carro (como en las máquinas de escribir)<br/>
\r\n salto de línea en MS-Windows</p>
<p>etc…
</p></blockquote>
<p><i>En realidad para hacer estos hackings tú debes manejar un mínimo de <a href="http://es.wikipedia.org/wiki/Expresi%C3%B3n_regular" target="_blank">expresiones regulares</a>. Cuando escriba un post relativo te lo pondré aqui mismo –ya me entiendes…<br/>
</i></p>
<h2>Definición de nuevas reglas de reescritura de URL</h2>
<p>Debido a que la variable superglobal $_GET de PHP se forma en base a la estructura var1=valor1&amp;var2=valor2, deberemos hacer que WP reescriba la url de esa manera.</p>
<p>El anterior ejemplo de las palomitas es un poco extremo, en realidad casi siempre queremos urls que se asemejen a un estructura de directorio para hacerlas más fácilmente indexables por motores de  búsqueda.</p>
<p>Es decir, queremos que urls como:</p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="php codecolorer">http<span class="sy0">:</span><span class="co1">//nomikos.info/myplugin/region/Asia/id_444</span></div></td></tr></tbody></table></div>
<p>sean entendidas como:</p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="php codecolorer">http<span class="sy0">:</span><span class="co1">//nomikos.info/index.php?pagename=myplugin&amp;region=Asia&amp;id=444</span></div></td></tr></tbody></table></div>
<p>Para logralo definimos nuevas reglas con expresiones regulares y las adjuntamos a las predefinidas por WP en el hook (enganche) “rewrite_rules_array”.</p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/>12<br/>13<br/>14<br/>15<br/>16<br/>17<br/>18<br/>19<br/></div></td><td><div class="php codecolorer">add_filter<span class="br0">(</span><span class="st_h">'rewrite_rules_array'</span><span class="sy0">,</span><span class="st_h">'wp_insertMyRewriteRules'</span><span class="br0">)</span><span class="sy0">;</span><br/>
<span class="kw2">function</span> wp_insertMyRewriteRules<span class="br0">(</span><span class="re0">$rules</span><span class="br0">)</span><br/>
<span class="br0">{</span><br/>
    <span class="re0">$newrules</span> <span class="sy0">=</span> <a href="http://www.php.net/array"><span class="kw3">array</span></a><span class="br0">(</span><span class="br0">)</span><span class="sy0">;</span><br/>
<br/>
    <span class="co2"># el orden es muy importante<br/>
</span>    <span class="co2"># esta regla debe definirse primero<br/>
</span>    <span class="co2"># (1)<br/>
</span>    <span class="re0">$newrules</span><span class="br0">[</span><span class="st_h">'([^\/]*)/region/(.+)/id_(\d*)$'</span><span class="br0">]</span> <span class="sy0">=</span> <span class="st_h">'index.php?pagename=$matches[1]&amp;region=$matches[2]&amp;id=$matches[3]'</span><span class="sy0">;</span><br/>
    <span class="co2"># que esta:<br/>
</span>    <span class="co2"># (2)<br/>
</span>    <span class="re0">$newrules</span><span class="br0">[</span><span class="st_h">'([^\/]*)/region/(.+)$'</span><span class="br0">]</span> <span class="sy0">=</span> <span class="st_h">'index.php?pagename=$matches[1]&amp;region=$matches[2]'</span><span class="sy0">;</span><br/>
<br/>
    <span class="co2"># ([^\/]*) agarra todo hasta encontrarse con un caracter /<br/>
</span>    <span class="co2"># (.+) agarra todo caracter<br/>
</span>    <span class="co2"># $ indica que lo agarrado con (.+) debe estar al final<br/>
</span><br/>
    <span class="kw1">return</span> <span class="re0">$newrules</span> <span class="sy0">+</span> <span class="re0">$rules</span><span class="sy0">;</span><br/>
<span class="br0">}</span></div></td></tr></tbody></table></div>
<p>Fíjate en los comentarios respecto al orden de definición de reglas. En un url como:</p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="php codecolorer">http<span class="sy0">:</span><span class="co1">//nomikos.info/myplugin/region/Asia/id_444</span></div></td></tr></tbody></table></div>
<p>queremos:</p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/></div></td><td><div class="php codecolorer"><span class="re0">$region</span> <span class="sy0">=</span> <span class="st_h">'Asia'</span><span class="sy0">;</span><br/>
<span class="re0">$id</span> <span class="sy0">=</span> <span class="nu0">444</span><span class="sy0">;</span></div></td></tr></tbody></table></div>
<p>Si definimos (2) antes que (1) ocurriría esto:</p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="php codecolorer"><span class="re0">$region</span> <span class="sy0">=</span> <span class="st_h">'Asia/id_444'</span><span class="sy0">;</span></div></td></tr></tbody></table></div>
<h2>Anexión de las nuevas variable a la lista de variables públicas de WP</h2>
<p>El segundo paso es hacer que WP reconozca estas nuevas variables ($id, $region). Para esto usamos el hook “query_vars”.</p>
<p>En este enganche se pueden actualizar las variables públicas “query” usadas por WP antes de que se produzcan consultas a la base de datos.</p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/></div></td><td><div class="php codecolorer">add_filter<span class="br0">(</span><span class="st_h">'query_vars'</span><span class="sy0">,</span><span class="st_h">'wp_insertMyRewriteQueryVars'</span><span class="br0">)</span><span class="sy0">;</span><br/>
<span class="kw2">function</span> wp_insertMyRewriteQueryVars<span class="br0">(</span><span class="re0">$vars</span><span class="br0">)</span><br/>
<span class="br0">{</span><br/>
    <a href="http://www.php.net/array_push"><span class="kw3">array_push</span></a><span class="br0">(</span><span class="re0">$vars</span><span class="sy0">,</span> <span class="st_h">'id'</span><span class="sy0">,</span> <span class="st_h">'region'</span><span class="br0">)</span><span class="sy0">;</span><br/>
    <span class="kw1">return</span> <span class="re0">$vars</span><span class="sy0">;</span><br/>
<span class="br0">}</span></div></td></tr></tbody></table></div>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/>12<br/>13<br/>14<br/>15<br/></div></td><td><div class="php codecolorer"><span class="co2"># en WP 2.8 la variable $public_query_vars es:<br/>
</span><span class="kw2">class</span> WP <span class="br0">{</span><br/>
    <span class="co4">/**<br/>
     * Public query variables.<br/>
     *<br/>
     * Long list of public query variables.<br/>
     *<br/>
     * @since 2.0.0<br/>
     * @access public<br/>
     * @var array<br/>
     */</span><br/>
    <span class="kw2">var</span> <span class="re0">$public_query_vars</span> <span class="sy0">=</span> <a href="http://www.php.net/array"><span class="kw3">array</span></a><span class="br0">(</span><span class="st_h">'m'</span><span class="sy0">,</span> <span class="st_h">'p'</span><span class="sy0">,</span> <span class="st_h">'posts'</span><span class="sy0">,</span> <span class="st_h">'w'</span><span class="sy0">,</span> <span class="st_h">'cat'</span><span class="sy0">,</span> <span class="st_h">'withcomments'</span><span class="sy0">,</span> <span class="st_h">'withoutcomments'</span><span class="sy0">,</span> <span class="st_h">'s'</span><span class="sy0">,</span> <span class="st_h">'search'</span><span class="sy0">,</span> <span class="st_h">'exact'</span><span class="sy0">,</span> <span class="st_h">'sentence'</span><span class="sy0">,</span> <span class="st_h">'debug'</span><span class="sy0">,</span> <span class="st_h">'calendar'</span><span class="sy0">,</span> <span class="st_h">'page'</span><span class="sy0">,</span> <span class="st_h">'paged'</span><span class="sy0">,</span> <span class="st_h">'more'</span><span class="sy0">,</span> <span class="st_h">'tb'</span><span class="sy0">,</span> <span class="st_h">'pb'</span><span class="sy0">,</span> <span class="st_h">'author'</span><span class="sy0">,</span> <span class="st_h">'order'</span><span class="sy0">,</span> <span class="st_h">'orderby'</span><span class="sy0">,</span> <span class="st_h">'year'</span><span class="sy0">,</span> <span class="st_h">'monthnum'</span><span class="sy0">,</span> <span class="st_h">'day'</span><span class="sy0">,</span> <span class="st_h">'hour'</span><span class="sy0">,</span> <span class="st_h">'minute'</span><span class="sy0">,</span> <span class="st_h">'second'</span><span class="sy0">,</span> <span class="st_h">'name'</span><span class="sy0">,</span> <span class="st_h">'category_name'</span><span class="sy0">,</span> <span class="st_h">'tag'</span><span class="sy0">,</span> <span class="st_h">'feed'</span><span class="sy0">,</span> <span class="st_h">'author_name'</span><span class="sy0">,</span> <span class="st_h">'static'</span><span class="sy0">,</span> <span class="st_h">'pagename'</span><span class="sy0">,</span> <span class="st_h">'page_id'</span><span class="sy0">,</span> <span class="st_h">'error'</span><span class="sy0">,</span> <span class="st_h">'comments_popup'</span><span class="sy0">,</span> <span class="st_h">'attachment'</span><span class="sy0">,</span> <span class="st_h">'attachment_id'</span><span class="sy0">,</span> <span class="st_h">'subpost'</span><span class="sy0">,</span> <span class="st_h">'subpost_id'</span><span class="sy0">,</span> <span class="st_h">'preview'</span><span class="sy0">,</span> <span class="st_h">'robots'</span><span class="sy0">,</span> <span class="st_h">'taxonomy'</span><span class="sy0">,</span> <span class="st_h">'term'</span><span class="sy0">,</span> <span class="st_h">'cpage'</span><span class="br0">)</span><span class="sy0">;</span><br/>
<br/>
    <span class="sy0">...</span><br/>
<span class="br0">}</span></div></td></tr></tbody></table></div>
<h2>Anexión de las nuevas reglas de reescritura de URL</h2>
<p>El tercer paso y final es hacer que WP reconozca estas nuevas reglas. Para esto usamos el método flush_rules() del objeto $wp_rewrite. En este caso lo hacemos en el hook “init”.</p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/></div></td><td><div class="php codecolorer">add_action<span class="br0">(</span><span class="st_h">'init'</span><span class="sy0">,</span> <span class="st_h">'wp_flushRewriteRules'</span><span class="br0">)</span><span class="sy0">;</span><br/>
<span class="kw2">function</span> wp_flushRewriteRules<span class="br0">(</span><span class="br0">)</span><br/>
<span class="br0">{</span><br/>
   <span class="kw2">global</span> <span class="re0">$wp_rewrite</span><span class="sy0">;</span><br/>
   <span class="re0">$wp_rewrite</span><span class="sy0">-&gt;</span><span class="me1">flush_rules</span><span class="br0">(</span><span class="br0">)</span><span class="sy0">;</span><br/>
<span class="br0">}</span></div></td></tr></tbody></table></div>
<p>En un siguiente post hablaremos de como enviar “pretty” urls desde un formulario con method “get”. Lo haremos con javascript.</p>
<hr/><p><h2>Posts relacionados:</h2><ol><li><a href="../2010-06-09-uso-de-urls-personalizados-para-plugins-de-wordpress/index.html" rel="bookmark" title="Permanent Link: Uso de URLs personalizados para plugins de wordpress.">Uso de URLs personalizados para plugins de wordpress.</a></li>
<li><a href="../2009-07-24-algunas-ideas-para-acceder-a-wp-admin-cuando-tienes-acceso-ftp-al-directorio-de-plugins/index.html" rel="bookmark" title="Permanent Link: Algunas ideas para acceder a wp-admin cuando tienes acceso ftp al directorio de plugins.">Algunas ideas para acceder a wp-admin cuando tienes acceso ftp al directorio de plugins.</a></li>
<li><a href="../2009-10-23-wordpress-escapa-automaticamente-las-comillas-simples/index.html" rel="bookmark" title="Permanent Link: WordPress escapa automáticamente las comillas simples!.">WordPress escapa automáticamente las comillas simples!.</a></li>
</ol></p>
<p class="nk-meta">Publicado en nomikos.info · recuperado de <a href="https://web.archive.org/web/20100908130402/http://nomikos.info/2009/07/14/creacion-de-urls-personalizados-para-plugins-de-wordpress-wp_rewrite.html">Wayback Machine</a> (página archivada) · <a href="../../2009.html">más posts de 2009</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2009-07-01-instalar-windows-xp-vista-despues-de-linux-mbr-boot/index.html">← Instalar Windows XP / Vista después de Linux. MBR</a><a class="next" href="../2009-07-15-premios-20blogs-2009/index.html">Premios 20Blogs 2009 →</a></nav>
</div>
