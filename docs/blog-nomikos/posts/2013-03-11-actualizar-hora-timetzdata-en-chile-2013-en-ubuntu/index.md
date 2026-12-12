---
title: "Actualizar hora time/tzdata 2013 en Ubuntu."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a class="on" href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Mar</span><span class="d">11</span><span class="y">2013</span></div><h1 class="nk-title">Actualizar hora time/tzdata 2013 en Ubuntu.<small>11 de marzo de 2013 · nomikos.org</small></h1></div>
<div class="nk-story">
<p>ACTUALIZADO AL 28 DE ABRIL (Tomando en cuenta los miles de comentarios dejados)</p>
<hr/>
<p>Baja los siguientes paquetes:</p>
<p><a href="http://mirrors.us.kernel.org/ubuntu//pool/main/t/tzdata/tzdata_2013b-1ubuntu1_all.deb">http://mirrors.us.kernel.org/ubuntu//pool/main/t/tzdata/tzdata_2013b-1ubuntu1_all.deb</a></p>
<p><a href="http://mirrors.us.kernel.org/ubuntu//pool/main/t/tzdata/tzdata-java_2013b-1ubuntu1_all.deb">http://mirrors.us.kernel.org/ubuntu//pool/main/t/tzdata/tzdata-java_2013b-1ubuntu1_all.deb</a></p>
<p>e instalalalos así:</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="bash codecolorer"><span class="kw2">sudo</span> <span class="kw2">dpkg</span> <span class="re5">-i</span> tzdata_2013b-1ubuntu1_all.deb tzdata-java_2013b-1ubuntu1_all.deb</div></td></tr></tbody></table></div>
<p>No related posts.</p>
<p class="nk-meta">Publicado en nomikos.org · recuperado de <a href="https://web.archive.org/web/20140701193826/http://nomikos.org/2013/03/actualizar-hora-timetzdata-en-chile-2013-en-ubuntu/">Wayback Machine</a> (página archivada) · <a href="../../2013.html">más posts de 2013</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2013-02-09-git-solucionando-conflictos/index.html">← Git: Solucionando conflictos.</a><a class="next" href="../2013-04-08-ahora-puedes-transferir-tus-fondos-de-paypal-a-tu-cuenta-bancaria-chilena-es-un-engano/index.html">Ahora puedes transferir tus fondos de PayPal a tu cuenta bancaria chilena! (ES UN ENGAÑO!) →</a></nav>
</div>
