---
title: "Perfiles y múltiples instancias en Firefox."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a class="on" href="../../2009.html">2009</a><a href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Nov</span><span class="d">24</span><span class="y">2009</span></div><h1 class="nk-title">Perfiles y múltiples instancias en Firefox.<small>24 de noviembre de 2009 · nomikos.info</small></h1></div>
<div class="nk-story">
<p>Esto es muy útil si desarrollas extensiones para Firefox.</p>
<p><strong>Perfiles</strong></p>
<p>Para abrir el manejador de perfiles usa uno de los siguientes comandos</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/></div></td><td><div class="bash codecolorer">firefox <span class="re5">-P</span><br/>
firefox <span class="re5">-ProfileManager</span><br/>
<span class="co0"># Para iniciar con algún perfíl determinado –en este caso: dev</span><br/>
firefox <span class="re5">-P</span> dev</div></td></tr></tbody></table></div>
<p><strong>Múltiples instancias</strong></p>
<p>Generalmenet cuando tienes abiertas varias ventanas, estas pertenecen a la misma instancia del navegador. Por eso si una se cuelga y decides matarla, todas las demás son cerradas también.<br/>
Si desarrollas o pruebas extensiones debes reiniciar el navegador a cada rato. Lo mejor es crear una instancia separada para estos trabajos con la opción -no-remote que no afecte a otras ventanas que tengas abiertas.</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="bash codecolorer">firefox <span class="re5">-no-remote</span></div></td></tr></tbody></table></div>
<p><strong>Conclusión</strong></p>
<p>La mejor manera de iniciar una instancia para trabajar es usando un perfíl (-P nombre-perfil) dedicado que use sólo un mínimo de extensiones. Las esenciales como por ejemplo firebug, dafzilla, etc… y que sea autónoma (-no-remote)</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="bash codecolorer">firefox <span class="re5">-P</span> dev <span class="re5">-no-remote</span></div></td></tr></tbody></table></div>
<p>No está de más conocer la opción -safe-mode que deshabilita todas las extensiones y temas en una instancia.</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="bash codecolorer">firefox <span class="re5">-safe-mode</span></div></td></tr></tbody></table></div>
<p>Hay una extensión muy útil para reiniciar rápidamente una instancia de Firefox:<br/>
<a href="https://addons.mozilla.org/en-US/firefox/addon/3559" target="_blank">QuickRestart</a></p>
<p><strong>Agregado</strong>:</p>
<p>A veces puede pasar que abres el manejador de perfiles (firefox -P) y no salen todos los que habías creado! Bueno, a mi me ha pasado varias veces y era simplemente porque estaba lanzando firefox como root :\ Los perfiles se guardan en tu directorio personal de mozilla, en mi caso /home/nomikos/.mozilla/firefox –el punto frente a .mozilla significa que es un directorio oculto.</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/>12<br/>13<br/>14<br/>15<br/>16<br/>17<br/>18<br/>19<br/>20<br/>21<br/>22<br/></div></td><td><div class="bash codecolorer"><span class="br0">[</span>~<span class="sy0">/</span>firefox-extensions-dev<span class="br0">]</span><br/>
<span class="br0">[</span><span class="nu0">16</span>:<span class="nu0">18</span>:<span class="nu0">28</span> nomikos<span class="sy0">@</span>zenwalk<span class="br0">]</span>$ ll ~<span class="sy0">/</span>.mozilla<span class="sy0">/</span>firefox<span class="sy0">/</span><br/>
total <span class="nu0">16</span><br/>
drwx------ <span class="nu0">15</span> nomikos <span class="kw2">users</span> <span class="nu0">4096</span> <span class="nu0">2009</span>-<span class="nu0">11</span>-<span class="nu0">25</span> <span class="nu0">15</span>:<span class="nu0">59</span> 3w8p16at.default<br/>
drwx------  <span class="nu0">9</span> nomikos <span class="kw2">users</span> <span class="nu0">4096</span> <span class="nu0">2009</span>-<span class="nu0">11</span>-<span class="nu0">25</span> <span class="nu0">16</span>:<span class="nu0">17</span> 7qo4m1w2.dev<br/>
drwx------  <span class="nu0">3</span> nomikos <span class="kw2">users</span> <span class="nu0">4096</span> <span class="nu0">2009</span>-<span class="nu0">11</span>-<span class="nu0">23</span> <span class="nu0">12</span>:<span class="nu0">14</span> Crash Reports<br/>
<span class="re5">-rw-r--r--</span>  <span class="nu0">1</span> nomikos <span class="kw2">users</span>  <span class="nu0">156</span> <span class="nu0">2009</span>-<span class="nu0">11</span>-<span class="nu0">25</span> 02:<span class="nu0">11</span> profiles.ini<br/>
<span class="br0">[</span>~<span class="sy0">/</span>firefox-extensions-dev<span class="br0">]</span><br/>
<span class="br0">[</span><span class="nu0">16</span>:<span class="nu0">18</span>:<span class="nu0">32</span> nomikos<span class="sy0">@</span>zenwalk<span class="br0">]</span>$ <span class="kw2">cat</span> ~<span class="sy0">/</span>.mozilla<span class="sy0">/</span>firefox<span class="sy0">/</span>profiles.ini<br/>
<span class="br0">[</span>General<span class="br0">]</span><br/>
<span class="re2">StartWithLastProfile</span>=<span class="nu0">1</span><br/>
<br/>
<span class="br0">[</span>Profile0<span class="br0">]</span><br/>
<span class="re2">Name</span>=default<br/>
<span class="re2">IsRelative</span>=<span class="nu0">1</span><br/>
<span class="re2">Path</span>=3w8p16at.default<br/>
<span class="re2">Default</span>=<span class="nu0">1</span><br/>
<br/>
<span class="br0">[</span>Profile1<span class="br0">]</span><br/>
<span class="re2">Name</span>=dev<br/>
<span class="re2">IsRelative</span>=<span class="nu0">1</span><br/>
<span class="re2">Path</span>=7qo4m1w2.dev</div></td></tr></tbody></table></div>


<hr/><p><h2>Posts relacionados:</h2><ol><li><a href="../2010-05-19-instalar-extensiones-de-firefox-incompatibles-con-ultimas-versiones/index.html" rel="bookmark" title="Permanent Link: Instalar extensiones de firefox incompatibles con últimas versiones.">Instalar extensiones de firefox incompatibles con últimas versiones.</a></li>
</ol></p>
<p class="nk-meta">Publicado en nomikos.info · recuperado de <a href="https://web.archive.org/web/20110513084906/http://nomikos.info/2009/11/24/perfiles-y-multiples-instancias-en-firefox.html">Wayback Machine</a> (página archivada) · <a href="../../2009.html">más posts de 2009</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2009-11-00-jquery-esencial-presentacion-powerpoint/index.html">← jQuery esencial –Presentación PowerPoint.</a><a class="next" href="../2009-11-25-configurar-subdominios-en-localhost/index.html">Configurar subdominios en localhost →</a></nav>
</div>
