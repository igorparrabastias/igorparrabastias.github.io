---
title: "GnuCash: Solución a \"Unable to retrieve quotes for these items...\""
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a class="on" href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Sep</span><span class="d">30</span><span class="y">2012</span></div><h1 class="nk-title">GnuCash: Solución a &quot;Unable to retrieve quotes for these items...&quot;<small>30 de septiembre de 2012 · nomikos.org</small></h1></div>
<div class="nk-story">
<p>Al parecer desde principios de 2012 este error está siendo muy común. Esta funcionalidad es muy apetecible ya que permite la conversión automática de moneda en todas las transferencias. Por ejemplo recibir pagos en dólares y ver todos los balances en tu moneda nacional.</p>
<p>Revisé un montón de soluciones. Las más idóneas estan en el sitio de Gnucash: <a href="http://code.gnucash.org/docs/guide/invest-stockprice1.html#invest-stockprice-auto2">8.6.3. Configuring for Automatic Retrieval of Quotes</a>. Pero a mi no me anduvo nada de nada.</p>
<hr/>
<p><strong>Problema</strong></p>
<p>Al abrir “Price Editor” (Tools &gt; Price Editor) y pulsar el botón <kbd>Get quotes</kbd> obtenemos este error:</p>
<p><a href="img/75c4e56c25.png"><img alt="" class="aligncenter size-full wp-image-2290" height="400" loading="lazy" src="img/75c4e56c25.png" title="finance3" width="557"/></a></p>
<hr/>
<p><strong>Solución editando el archivo de configuración de GnuCash.</strong></p>
<p>Ubica este archivo (en mi caso nomikos.gnucash), su nombre aparece en la ventana de la aplicación.</p>
<p><a href="img/0c75138507.png"><img alt="" class="aligncenter size-full wp-image-2288" height="81" loading="lazy" src="img/0c75138507.png" title="finance5" width="338"/></a></p>
<p>Abrelo y ubica las lineas que contengan algo como esto:</p>
<div class="codecolorer-container xml blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="xml codecolorer"><span class="sc3"><span class="re1">&lt;cmdty:quote_source<span class="re2">&gt;</span></span></span>currency<span class="sc3"><span class="re1">&lt;/cmdty:quote_source<span class="re2">&gt;</span></span></span></div></td></tr></tbody></table></div>
<p><a href="img/8383735e4e.png"><img alt="" class="aligncenter size-full wp-image-2292" height="380" loading="lazy" src="img/8383735e4e.png" title="finance1" width="548"/></a></p>
<p>Y cambia <em>currency</em> por <em>yahoo</em>:</p>
<div class="codecolorer-container xml blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="xml codecolorer"><span class="sc3"><span class="re1">&lt;cmdty:quote_source<span class="re2">&gt;</span></span></span>yahoo<span class="sc3"><span class="re1">&lt;/cmdty:quote_source<span class="re2">&gt;</span></span></span></div></td></tr></tbody></table></div>
<p><a href="img/d7c8870e8d.png"><img alt="" class="aligncenter size-full wp-image-2291" height="380" loading="lazy" src="img/d7c8870e8d.png" title="finance2" width="548"/></a></p>
<p>Guarda los cambios y reinicia GnuCash. E intenta de nuevo a pulsar <kbd>Get quotes</kbd>, debieras obtener algo como esto.</p>
<p><a href="img/a4f81fb1f5.png"><img alt="" class="aligncenter size-full wp-image-2289" height="309" loading="lazy" src="img/a4f81fb1f5.png" title="finance4" width="523"/></a></p>
<p>Eso es todo, espero te sirva… a mí me tomo varias horas llegar a intentar esto.</p>
<p>No related posts.</p>
<p class="nk-meta">Publicado en nomikos.org · recuperado de <a href="https://web.archive.org/web/20140702041159/http://nomikos.org/2012/09/gnucash-solucion-a-unable-to-retrieve-quotes-for-these-items/">Wayback Machine</a> (página archivada) · <a href="../../2012.html">más posts de 2012</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2012-09-14-wordpress-actualizar-version-o-plugins-sin-datos-ftp-ni-cambiar-permisos-de-archivos/index.html">← Wordpress: Actualizar versión o plugins sin datos ftp ni cambiar permisos de archivos.</a><a class="next" href="../2012-10-02-gnucash-cambiar-el-mensaje-thank-you-for-your-patronageen-tus-facturas/index.html">GnuCash: Cambiar el mensaje &quot;Thank you for your patronage&quot;en tus facturas. →</a></nav>
</div>
