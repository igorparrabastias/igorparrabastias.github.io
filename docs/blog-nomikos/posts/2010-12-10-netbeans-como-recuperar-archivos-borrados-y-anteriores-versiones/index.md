---
title: "Netbeans: como recuperar archivos borrados y anteriores versiones."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a class="on" href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Dic</span><span class="d">10</span><span class="y">2010</span></div><h1 class="nk-title">Netbeans: como recuperar archivos borrados y anteriores versiones.<small>10 de diciembre de 2010 · nomikos.org</small></h1></div>
<div class="nk-story">
<p>Tranqui, tranqui. Si estabas usando <a href="http://es.wikipedia.org/wiki/NetBeans#NetBeans_IDE">netbeans</a> al momento de acontecer la gata-trosfe podrás recuperarlo.</p>
<h2>Recuperar archivo borrado</h2>
<p>Abre la ventana de proyectos [CTRL][1] y ubica el cursor en el directorio donde debiera estar el finado archivo. Ahora botón secundario para obtener el menú contextual y ahí está: <em>Local History &gt; Revert Deleted</em>.</p>
<p><a href="img/c86a12607d.png"><img alt="" class="aligncenter size-full wp-image-2176" height="383" loading="lazy" src="img/c86a12607d.png" title="netbeans-revert-deleted" width="627"/></a></p>
<h2>Recuperar el contenido de un archivo que ha quedado vacío</h2>
<p>Las razones pueden ser varias. A veces un corte de luz no borra el archivo abierto en que estabas trabajando pero sí lo puede dejar vacío. En el menú superior de netbeans:</p>
<p>Team &gt; Local History &gt; Show Local History</p>
<p><a href="img/eae21532bb.png"><img alt="" class="aligncenter size-630 wp-image-2175" height="379" loading="lazy" src="img/756c43c20b.png" title="netbeans-team-local-history" width="630"/></a></p>
<h2>Recuperar versiones anteriores de un archivo</h2>
<p>Lo mismo sirve para recuperar o revisar versiones anteriores de un archivo. Fantástico, verdad?</p>
<p><a href="img/e4065be156.png"><img alt="" class="aligncenter size-630 wp-image-2177" height="379" loading="lazy" src="img/9b608fc177.png" title="netbeans-revert-from-history" width="630"/></a></p>
<p>El control de este historial es automático y se guarda en tu directorio personal de netbeans (está oculto: .netbeans/{tu_version}/var/filehistory/)</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/>12<br/>13<br/>14<br/>15<br/>16<br/>17<br/>18<br/>19<br/>20<br/>21<br/>22<br/>23<br/>24<br/></div></td><td><div class="bash codecolorer"><span class="co0"># en mi caso:</span><br/>
$ ll ~<span class="sy0">/</span>.netbeans<span class="sy0">/</span>7.0m2<span class="sy0">/</span>var<span class="sy0">/</span>filehistory<span class="sy0">/</span><br/>
total <span class="nu0">84</span><br/>
drwxr-xr-x <span class="nu0">3</span> nomikos nomikos <span class="nu0">4096</span> <span class="nu0">2010</span>-<span class="nu0">12</span>-07 <span class="nu0">18</span>:06 <span class="nu0">121</span><br/>
drwxr-xr-x <span class="nu0">3</span> nomikos nomikos <span class="nu0">4096</span> <span class="nu0">2010</span>-<span class="nu0">12</span>-08 <span class="nu0">19</span>:<span class="nu0">58</span> <span class="nu0">141</span><br/>
drwxr-xr-x <span class="nu0">3</span> nomikos nomikos <span class="nu0">4096</span> <span class="nu0">2010</span>-<span class="nu0">11</span>-<span class="nu0">29</span> <span class="nu0">19</span>:02 <span class="nu0">147</span><br/>
drwxr-xr-x <span class="nu0">3</span> nomikos nomikos <span class="nu0">4096</span> <span class="nu0">2010</span>-<span class="nu0">12</span>-07 <span class="nu0">17</span>:<span class="nu0">44</span> <span class="nu0">152</span><br/>
drwxr-xr-x <span class="nu0">3</span> nomikos nomikos <span class="nu0">4096</span> <span class="nu0">2010</span>-<span class="nu0">12</span>-07 <span class="nu0">18</span>:<span class="nu0">21</span> <span class="nu0">16</span><br/>
drwxr-xr-x <span class="nu0">3</span> nomikos nomikos <span class="nu0">4096</span> <span class="nu0">2010</span>-<span class="nu0">12</span>-08 <span class="nu0">19</span>:<span class="nu0">45</span> <span class="nu0">169</span><br/>
drwxr-xr-x <span class="nu0">3</span> nomikos nomikos <span class="nu0">4096</span> <span class="nu0">2010</span>-<span class="nu0">11</span>-<span class="nu0">26</span> <span class="nu0">16</span>:<span class="nu0">34</span> <span class="nu0">181</span><br/>
drwxr-xr-x <span class="nu0">3</span> nomikos nomikos <span class="nu0">4096</span> <span class="nu0">2010</span>-<span class="nu0">12</span>-08 <span class="nu0">19</span>:<span class="nu0">19</span> <span class="nu0">206</span><br/>
drwxr-xr-x <span class="nu0">4</span> nomikos nomikos <span class="nu0">4096</span> <span class="nu0">2010</span>-<span class="nu0">12</span>-<span class="nu0">10</span> <span class="nu0">15</span>:06 <span class="nu0">22</span><br/>
drwxr-xr-x <span class="nu0">3</span> nomikos nomikos <span class="nu0">4096</span> <span class="nu0">2010</span>-<span class="nu0">12</span>-07 <span class="nu0">18</span>:<span class="nu0">22</span> <span class="nu0">220</span><br/>
drwxr-xr-x <span class="nu0">3</span> nomikos nomikos <span class="nu0">4096</span> <span class="nu0">2010</span>-<span class="nu0">12</span>-07 <span class="nu0">19</span>:05 <span class="nu0">224</span><br/>
drwxr-xr-x <span class="nu0">3</span> nomikos nomikos <span class="nu0">4096</span> <span class="nu0">2010</span>-<span class="nu0">12</span>-07 <span class="nu0">18</span>:08 <span class="nu0">254</span><br/>
drwxr-xr-x <span class="nu0">3</span> nomikos nomikos <span class="nu0">4096</span> <span class="nu0">2010</span>-<span class="nu0">12</span>-01 <span class="nu0">19</span>:<span class="nu0">17</span> <span class="nu0">268</span><br/>
drwxr-xr-x <span class="nu0">4</span> nomikos nomikos <span class="nu0">4096</span> <span class="nu0">2010</span>-<span class="nu0">12</span>-07 <span class="nu0">19</span>:00 <span class="nu0">27</span><br/>
drwxr-xr-x <span class="nu0">3</span> nomikos nomikos <span class="nu0">4096</span> <span class="nu0">2010</span>-<span class="nu0">12</span>-<span class="nu0">10</span> <span class="nu0">14</span>:<span class="nu0">50</span> <span class="nu0">282</span><br/>
drwxr-xr-x <span class="nu0">3</span> nomikos nomikos <span class="nu0">4096</span> <span class="nu0">2010</span>-<span class="nu0">12</span>-<span class="nu0">10</span> <span class="nu0">14</span>:<span class="nu0">15</span> <span class="nu0">292</span><br/>
drwxr-xr-x <span class="nu0">3</span> nomikos nomikos <span class="nu0">4096</span> <span class="nu0">2010</span>-<span class="nu0">12</span>-07 <span class="nu0">19</span>:<span class="nu0">12</span> <span class="nu0">318</span><br/>
drwxr-xr-x <span class="nu0">3</span> nomikos nomikos <span class="nu0">4096</span> <span class="nu0">2010</span>-<span class="nu0">12</span>-08 <span class="nu0">17</span>:<span class="nu0">41</span> <span class="nu0">320</span><br/>
drwxr-xr-x <span class="nu0">3</span> nomikos nomikos <span class="nu0">4096</span> <span class="nu0">2010</span>-<span class="nu0">12</span>-07 <span class="nu0">19</span>:<span class="nu0">52</span> <span class="nu0">328</span><br/>
drwxr-xr-x <span class="nu0">3</span> nomikos nomikos <span class="nu0">4096</span> <span class="nu0">2010</span>-<span class="nu0">12</span>-07 <span class="nu0">17</span>:<span class="nu0">51</span> <span class="nu0">92</span><br/>
<span class="re5">-rw-r--r--</span> <span class="nu0">1</span> nomikos nomikos   <span class="nu0">10</span> <span class="nu0">2010</span>-<span class="nu0">12</span>-<span class="nu0">10</span> <span class="nu0">17</span>:<span class="nu0">56</span> storage</div></td></tr></tbody></table></div>
<p>No related posts.</p>
<p class="nk-meta">Publicado en nomikos.org · recuperado de <a href="https://web.archive.org/web/20140625133358/http://nomikos.org/2010/12/netbeans-como-recuperar-archivos-borrados-y-anteriores-versiones/">Wayback Machine</a> (página archivada) · <a href="../../2010.html">más posts de 2010</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2010-12-07-uso-de-la-opcion-help-para-obtener-ayuda-sobre-comandos-en-linux/index.html">← Uso de la opción --help para obtener ayuda sobre comandos en linux.</a><a class="next" href="../2010-12-11-midnight-commander-historial-de-entradas-por-teclado/index.html">midnight-commander: historial de entradas por teclado. →</a></nav>
</div>
