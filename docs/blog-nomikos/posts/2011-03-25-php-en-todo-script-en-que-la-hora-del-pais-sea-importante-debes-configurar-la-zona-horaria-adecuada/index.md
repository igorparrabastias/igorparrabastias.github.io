---
title: "PHP: En todo script en que la hora del país sea importante debes configurar la zona horaria adecuada."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a href="../../2010.html">2010</a><a class="on" href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Mar</span><span class="d">25</span><span class="y">2011</span></div><h1 class="nk-title">PHP: En todo script en que la hora del país sea importante debes configurar la zona horaria adecuada.<small>25 de marzo de 2011 · nomikos.info</small></h1></div>
<div class="nk-story">
<p>En recientes trabajos la hora local ha sido importante para el correcto funcionamiento del programa.</p>
<p>Un aplicación para manejar aparcaderos de autos en un aeropuerto de Frankfurt, Alemania:</p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="php codecolorer"><a href="http://www.php.net/date_default_timezone_set"><span class="kw3">date_default_timezone_set</span></a><span class="br0">(</span><span class="st_h">'Europe/Berlin'</span><span class="br0">)</span><span class="sy0">;</span></div></td></tr></tbody></table></div>
<p>Un expendedor de formularios para solicitudes de trabajo en Estocolmo, Suecia:<span id="more-2284"></span></p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="php codecolorer"><a href="http://www.php.net/date_default_timezone_set"><span class="kw3">date_default_timezone_set</span></a><span class="br0">(</span><span class="st_h">'Europe/Stockholm'</span><span class="br0">)</span><span class="sy0">;</span></div></td></tr></tbody></table></div>
<p>Usando la función <em><a href="http://php.net/manual/es/function.date-default-timezone-set.php">date_default_timezone_set</a></em> al comienzo de tus scripts (o en un archivo de configuración, etc.) te permitirá desentenderte del lugar donde se halle el servidor que hospeda la aplicación. Aquí encontrarás los parámetros adecuados: <a href="http://www.php.net/manual/es/timezones.php">Listado de Timezones soportados</a>.</p>


<hr/><p><h2>Posts relacionados:</h2><ol><li><a href="../2010-10-19-apagar-automaticamente-el-computador-a-una-hora-dada-usando-el-comando-shutdown/index.html" rel="bookmark" title="Permanent Link: Apagar automáticamente el computador a una hora dada usando el comando shutdown.">Apagar automáticamente el computador a una hora dada usando el comando shutdown.</a></li>
<li><a href="../2011-09-20-ubuntu-reajustar-hora-del-computador/index.html" rel="bookmark" title="Permanent Link: Ubuntu: Reajustar hora del computador.">Ubuntu: Reajustar hora del computador.</a></li>
</ol></p>
<p class="nk-meta">Publicado en nomikos.info · recuperado de <a href="https://web.archive.org/web/20111103142525/http://nomikos.info/2011/03/25/php-en-todo-script-en-que-la-hora-del-pais-sea-importante-debes-configurar-la-zona-horaria-adecuada.html">Wayback Machine</a> (página archivada) · <a href="../../2011.html">más posts de 2011</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2011-03-25-netbeans-comparar-archivos/index.html">← Netbeans: Comparar archivos.</a><a class="next" href="../2011-03-26-bash-expansion-de-llaves/index.html">Bash: Expansión de llaves. →</a></nav>
</div>
