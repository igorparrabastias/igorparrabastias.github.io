---
title: "phpMyAdmin: mostrar todos los registros y otras configuraciones ocultas."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a class="on" href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Jun</span><span class="d">9</span><span class="y">2010</span></div><h1 class="nk-title">phpMyAdmin: mostrar todos los registros y otras configuraciones ocultas.<small>9 de junio de 2010 · nomikos.org</small></h1></div>
<div class="nk-story">
<p>phpmyadmin es muy mezquino al momento de listar registros de tablas, por defecto muestra sólo de a 30. Hay una manera de mostrar todos los registros apretando un botón.</p>
<p>En el archivo de configuración de phpmyadmin <em>config.inc.php</em> puedes agregar este valor:</p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="php codecolorer"><span class="re0">$cfg</span><span class="br0">[</span><span class="st_h">'ShowAll'</span><span class="br0">]</span> <span class="sy0">=</span> <span class="kw4">true</span><span class="sy0">;</span></div></td></tr></tbody></table></div>
<p>Ahora tienes el botón [Show all] o [Mostrar todo]:</p>
<p><a href="img/d3a54b678c.png"><img alt="" class="aligncenter size-full wp-image-1456" height="184" loading="lazy" src="img/d3a54b678c.png" title="phpmyadmin-show-all" width="625"/></a></p>
<p>Puedes usarlo con confianza con hasta 3000 registros (dependiendo de la cantidad de columnas) –con demasiados puedes quedarte esperando eternamente.</p>
<h2>Otros valores interesantes:</h2>
<p></p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/></div></td><td><div class="php codecolorer"><span class="co2"># Máximo de registros al listar tablas<br/>
</span><span class="re0">$cfg</span><span class="br0">[</span><span class="st_h">'MaxRows'</span><span class="br0">]</span> <span class="sy0">=</span> <span class="nu0">300</span><span class="sy0">;</span><br/>
<span class="co2"># Guardar en un log todas las consultas hechas<br/>
</span><span class="re0">$cfg</span><span class="br0">[</span><span class="st_h">'QueryHistoryDB'</span><span class="br0">]</span> <span class="sy0">=</span> <span class="kw4">TRUE</span><span class="sy0">;</span><br/>
<span class="co2"># Si usas lo anterior conviene limitar el largo del log<br/>
</span><span class="re0">$cfg</span><span class="br0">[</span><span class="st_h">'QueryHistoryMax'</span><span class="br0">]</span> <span class="sy0">=</span> <span class="nu0">100</span><span class="sy0">;</span></div></td></tr></tbody></table></div>
<p>Estos y otros valores por defecto están definidos en <em>libraries/config.default.php</em>. Para cambiarlos copialos a <em>config.inc.php</em>.</p>
<h2>Y dónde está config.inc.php?:</h2>
<p></p>
<p>Sí los has instalado automáticamente, como por ejemplo con apt-get:</p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="php codecolorer">$ find <span class="sy0">/</span>etc <span class="sy0">-</span>name config<span class="sy0">.</span>inc<span class="sy0">.</span>php</div></td></tr></tbody></table></div>
<p>Si no, busca donde lo instalaste (¬_¬), debiera estar en el directorio raíz de phpmyadmin. Si sólo encuentras <em>config.sample.inc.php</em>, cópialo a <em>config.inc.php</em> y ponle bueno.</p>
<p>Más info en <a href="http://wiki.phpmyadmin.net/pma/Config" target="_blank">http://wiki.phpmyadmin.net/pma/Config</a></p>
<p>No related posts.</p>
<p class="nk-meta">Publicado en nomikos.org · recuperado de <a href="https://web.archive.org/web/20140701112938/http://nomikos.org/2010/06/phpmyadmin-mostrar-todos-los-registros-y-otras-configuraciones-ocultas/">Wayback Machine</a> (página archivada) · <a href="../../2010.html">más posts de 2010</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2010-06-09-uso-de-urls-personalizados-para-plugins-de-wordpress/index.html">← Uso de URLs personalizados para plugins de wordpress.</a><a class="next" href="../2010-06-10-fifa-world-cup-south-africa-scoreboard-wp-plugin/index.html">FIFA World Cup South Africa Scoreboard - WP plugin. →</a></nav>
</div>
