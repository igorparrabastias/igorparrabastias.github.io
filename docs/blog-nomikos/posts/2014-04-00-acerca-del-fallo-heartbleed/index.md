---
title: "Acerca del fallo Heartbleed."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a class="on" href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Abr</span><span class="y">2014</span></div><h1 class="nk-title">Acerca del fallo Heartbleed.<small>abril de 2014 · nomikos.org</small></h1></div>
<div class="nk-story">
<p><a href="img/752c1f57ff.png"><img alt="heartbleed" class="alignleft size-medium wp-image-2613" height="300" loading="lazy" src="img/e59fa6a2ee.png" width="247"/></a></p>
<h2>Nota preliminar:</h2>
<p>Este es post es para programadores o administradores de sitios.</p>
<p>Para usuarios te puedo decir que ya hoy los mayores servicios que usas como gmail, yahoo, facebook, etc, ya deben haber resuelto este problema en sus servidores. Pero que aún así <strong>tu debieras cambiar tus password en cada uno de ellos</strong>.</p>
<p>Yo creo que esto es especialmente grave en cuentas de banco más que en redes sociales. Pero eso depende de tí. </p>
<p>Ya que si cualquiera de esos sitios fue atacado mientras efectivamente eran vulnerables a este fallo (cosa que no es segura pero que como usuarios no podemos saber) entonces tus passwords y otra información sensible podrían haber sido robadas por delincuentes.</p>
<p>Porque desde ya y entérate de una vez por todas, nada hay que introduzcas en un computador que sea privado para las grandes corporaciones o gobiernos). </p>
<hr/>
<h2>Que cómo se todo esto? Qué si me creo Bruce Lee o algo así?:</h2>
<p>No soy especialista en seguridad ni de lejos. Lo que pasa es que en “StackOverflow” me han estado dando como bombo en fiesta por preguntón (Así que he tenido que averiguar bastante por mi mismo):</p>
<p><a href="http://stackoverflow.com/questions/22974150/a-quick-fix-to-deal-with-openssl-heartbleed-bug" title="http://stackoverflow.com/questions/22974150/a-quick-fix-to-deal-with-openssl-heartbleed-bug">http://stackoverflow.com/questions/22974150/a-quick-fix-to-deal-with-openssl-heartbleed-bug</a></p>
<hr/>
<h2>Qué es:</h2>
<p>Para simplificar, es un fallo alojado en <strong>algunos</strong> servidores web que sirven páginas seguras (https://) que permite a delincuentes informáticos robar información personal supuestamente segura: passwords, números de tarjetas de crédito, etc.</p>
<p>Este fallo <a href="http://en.wikipedia.org/wiki/Heartbleed" title="Heartbleed bug">Heartbleed bug</a>, se introdujo accidentalmente en OpenSSL versión 1.0.1, que fue lanzado el 14 de marzo 2012. Permaneció presente a través de la versión 1.0.1f (inclusive) y se arregló en 1.0.1g, lanzado el 07 de abril 2014.</p>
<p>Cualquier sitio que esté usando esas versiones, es <strong>factible</strong> de ser atacado. Lo que no necesariamente significa que lo haya sido. Aunque sobre esto no hay forma de saber si se produjeron o no robos.</p>
<h2>Es cierto que ha afectado a casi 2/3 te Internet?:</h2>
<p>NO. OpenSSL es usado en 2/3 partes de los sitios web actualmente, pero como vimos sólo algunas versiones fueron afectadas.</p>
<h2>Test:</h2>
<p>En línea: Puedes testear un sitio (tuyo o cualquiera) en <a href="http://filippo.io/Heartbleed/" title="http://filippo.io/Heartbleed/">http://filippo.io/Heartbleed/</a></p>
<p>Via SSH asegúrate que tu versión no está entre las afectadas:</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/></div></td><td><div class="bash codecolorer">$ openssl version<br/>
OpenSSL 0.9.8e-fips-rhel5 01 Jul <span class="nu0">2008</span></div></td></tr></tbody></table></div>
<p>Versiones afectadas son 1.0.1 y 1.0.2-beta incluyendo 1.0.1f y 1.0.2-beta1.</p>
<p>Si estas entre los afectados puedes usar esta herramienta para asegurarte de ello <a href="https://github.com/FiloSottile/Heartbleed" title="https://github.com/FiloSottile/Heartbleed">https://github.com/FiloSottile/Heartbleed</a></p>
<h2>Solución:</h2>
<p>Si tu servidor ha sido afectado, tienes harta pega por delante. En todo caso esto no significa que hayas sido atacado, pero obviamente estás en riesgo. Al menos deberás:</p>
<p>1) Actualizar a la última versión de openssl:</p>
<p>En Debian/Ubuntu:</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/></div></td><td><div class="bash codecolorer"><span class="kw2">sudo</span> <span class="kw2">apt-get</span> update<br/>
<span class="kw2">sudo</span> <span class="kw2">apt-get</span> upgrade openssl</div></td></tr></tbody></table></div>
<p>En Centos:</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="bash codecolorer">yum clean all <span class="sy0">&amp;&amp;</span> yum update <span class="st0">"openssl*"</span></div></td></tr></tbody></table></div>
<p>Asegúrate de que instalarás  <em>openssl-1.0.1e-16.el6_5.7 o posterior o openssl-1.0.1g</em></p>
<p>2) Revocar y rehacer certificados SSL.<br/>
3) Pedir a tus usuarios que reseteen sus passwords (permisito dijo monchito).</p>
<hr/>
<h2>Más info:</h2>
<li><a href="http://www.troyhunt.com/2014/04/everything-you-need-to-know-about.html" title="http://www.troyhunt.com/2014/04/everything-you-need-to-know-about.html">http://www.troyhunt.com/2014/04/everything-you-need-to-know-about.html</a></li>
<li><a href="https://www.openssl.org/news/secadv_20140407.txt" title="https://www.openssl.org/news/secadv_20140407.txt">OpenSSL Security Advisory [07 Apr 2014]</a></li>
<li><a href="http://security.stackexchange.com/questions/55217/which-services-are-affected-by-heartbleed" title="http://security.stackexchange.com/questions/55217/which-services-are-affected-by-heartbleed">http://security.stackexchange.com/questions/55217/which-services-are-affected-by-heartbleed</a></li>
<p>No related posts.</p>
<p class="nk-meta">Publicado en nomikos.org · recuperado de <a href="https://web.archive.org/web/20140628121839/http://nomikos.org/2014/04/acerca-del-fallo-heartbleed/">Wayback Machine</a> (página archivada) · <a href="../../2014.html">más posts de 2014</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2014-03-00-ssh-autologin-en-servidores-1and1-3/index.html">← SSH autologin en servidores 1and1</a><span></span></nav>
</div>
