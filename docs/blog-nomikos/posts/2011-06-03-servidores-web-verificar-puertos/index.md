---
title: "Servidores web : Verificar puertos."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a href="../../2010.html">2010</a><a class="on" href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Jun</span><span class="d">3</span><span class="y">2011</span></div><h1 class="nk-title">Servidores web : Verificar puertos.<small>3 de junio de 2011 · nomikos.info</small></h1></div>
<div class="nk-story">
<p>nmap es un programa para escanear puertos. Ya sabes, (generalmente) http usa el 80, ftp el 21, ssh el 22, https el 443.<br/>
A menudo necesitas saber si un puerto esta abierto a conecciones y/o que servicios está usándolos. Incluso en localhost:</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/>12<br/>13<br/>14<br/>15<br/>16<br/></div></td><td><div class="bash codecolorer">$ <span class="kw2">nmap</span> localhost<br/>
<br/>
Starting Nmap <span class="nu0">5.21</span> <span class="br0">(</span> http:<span class="sy0">//</span>nmap.org <span class="br0">)</span> at <span class="nu0">2011</span>-06-03 <span class="nu0">11</span>:<span class="nu0">48</span> CLT<br/>
Nmap scan report <span class="kw1">for</span> localhost <span class="br0">(</span>127.0.0.1<span class="br0">)</span><br/>
Host is up <span class="br0">(</span>0.00034s latency<span class="br0">)</span>.<br/>
Hostname localhost resolves to <span class="nu0">2</span> IPs. Only scanned 127.0.0.1<br/>
rDNS record <span class="kw1">for</span> 127.0.0.1: localhost.localdomain<br/>
Not shown: <span class="nu0">990</span> closed ports<br/>
PORT     STATE SERVICE<br/>
<span class="nu0">22</span><span class="sy0">/</span>tcp   open  <span class="kw2">ssh</span><br/>
<span class="nu0">25</span><span class="sy0">/</span>tcp   open  smtp<br/>
<span class="nu0">80</span><span class="sy0">/</span>tcp   open  http<br/>
... etc ...<br/>
<span class="nu0">3306</span><span class="sy0">/</span>tcp open  mysql<br/>
<span class="nu0">9000</span><span class="sy0">/</span>tcp open  cslistener<br/>
<span class="nu0">9900</span><span class="sy0">/</span>tcp open  iua</div></td></tr></tbody></table></div>
<p>Suficiente, verdad? </p>
<h2>No escanear lo que se te ocurra</h2>
<p>nmap tiene un montón de opciones y está hecho para administradores de redes. A nadie le gusta que le anden revisando si han dejado una puerta abierta de su casa y por supuesto que puede ser tomado como una actitud agresiva. Y no olvides que generalmente estás mostrando, y dejando registrada, tu IP. Asi que sólo usa nmap para tus propio sitios.</p>


<hr/><p><h2>Posts relacionados:</h2><ol><li><a href="../2010-05-30-link-simbolicos-en-servidores-web/index.html" rel="bookmark" title="Permanent Link: Link simbólicos en servidores web.">Link simbólicos en servidores web.</a></li>
</ol></p>
<p class="nk-meta">Publicado en nomikos.info · recuperado de <a href="https://web.archive.org/web/20110822221404/http://nomikos.info/2011/06/03/servidores-web-verificar-puertos.html">Wayback Machine</a> (página archivada) · <a href="../../2011.html">más posts de 2011</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2011-05-20-nomikos-la-ayudante-de-programacion-chitita/index.html">← NomikOS: La ayudante de programación: Chitita.</a><a class="next" href="../2011-06-08-web-developer-extension-para-firefox-permite-ver-detalles-de-formularios/index.html">Web developer: Extensión para firefox permite ver detalles de formularios. →</a></nav>
</div>
