---
title: "GnuCash: Cambiar el mensaje \"Thank you for your patronage\"en tus facturas."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a class="on" href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Oct</span><span class="d">2</span><span class="y">2012</span></div><h1 class="nk-title">GnuCash: Cambiar el mensaje &quot;Thank you for your patronage&quot;en tus facturas.<small>2 de octubre de 2012 · nomikos.org</small></h1></div>
<div class="nk-story">
<p>Al imprimir facturas (invoices) en GnuCash se agrega automáticamente a la esquina izquierda de abajo el mensaje “Thank you for your patronage”. Seguro que quieres cambiarlo.</p>
<p><a href="img/f2e8c09e95.png"><img alt="" class="aligncenter size-full wp-image-2306" height="235" loading="lazy" src="img/f2e8c09e95.png" title="finance2" width="517"/></a></p>
<hr/>
<h2>Opción para cambio temporal</h2>
<p>Esta acción permite cambiar el mensaje para la factura <u>que está siendo vista</u>.<br/>
En el menu superior abre “Printable Invoice” (Edit &gt; Report Option) y elige “Display” e ingresa el mensaje deseado en “Extra Notes”:</p>
<p><a href="img/8a94aec0d3.png"><img alt="" class="aligncenter size-full wp-image-2307" height="461" loading="lazy" src="img/8a94aec0d3.png" title="finance3" width="400"/></a></p>
<hr/>
<h2>Opción para cambio estable</h2>
<p>Edita el archivo de configuración <em>invoice.scm</em>. En mi caso sería (puedes usar gedit en vez de vi):</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="bash codecolorer"><span class="kw2">sudo</span> <span class="kw2">vi</span> <span class="sy0">/</span>usr<span class="sy0">/</span>share<span class="sy0">/</span>gnucash<span class="sy0">/</span>guile-modules<span class="sy0">/</span>gnucash<span class="sy0">/</span>report<span class="sy0">/</span>invoice.scm</div></td></tr></tbody></table></div>
<p>Busca la línea que dice “Thank you for your patronage” (en mi caso la 333):</p>
<div class="codecolorer-container vim blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/></div></td><td><div class="vim codecolorer">    <span class="nu0">329</span>   <span class="br0">(</span>gnc<span class="sy0">:</span>register<span class="sy0">-</span>inv<span class="sy0">-</span>option<br/>
    <span class="nu0">330</span>    <span class="br0">(</span>gnc<span class="sy0">:</span>make<span class="sy0">-</span>text<span class="sy0">-</span>option<br/>
    <span class="nu0">331</span>     <span class="br0">(</span>N_ <span class="st0">"Display"</span><span class="br0">)</span> <span class="br0">(</span>N_ <span class="st0">"Extra Notes"</span><span class="br0">)</span><br/>
    <span class="nu0">332</span>      <span class="st0">"u"</span> <span class="br0">(</span>N_ <span class="st0">"Extra notes to put on the invoice"</span><span class="br0">)</span><br/>
    <span class="nu0">333</span>      <span class="br0">(</span>_ <span class="st0">"Thank you for your patronage"</span><span class="br0">)</span><span class="br0">)</span><span class="br0">)</span><br/>
    <span class="nu0">334</span></div></td></tr></tbody></table></div>
<p>y cámbiala como quieras:</p>
<div class="codecolorer-container vim blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="vim codecolorer">    <span class="nu0">333</span>      <span class="br0">(</span>_ <span class="st0">"Thank you for your trust.nhttp://nomikos.org"</span><span class="br0">)</span><span class="br0">)</span><span class="br0">)</span></div></td></tr></tbody></table></div>
<p>Luego guarda y reinicia GnuCash:</p>
<p><a href="img/2af3e7086d.png"><img alt="" class="aligncenter size-full wp-image-2305" height="249" loading="lazy" src="img/2af3e7086d.png" title="finance1" width="512"/></a></p>
<p>No related posts.</p>
<p class="nk-meta">Publicado en nomikos.org · recuperado de <a href="https://web.archive.org/web/20140701065011/http://nomikos.org/2012/10/gnucash-cambiar-el-mensaje-thank-you-for-your-patronageen-tus-facturas/">Wayback Machine</a> (página archivada) · <a href="../../2012.html">más posts de 2012</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2012-09-30-gnucash-solucion-a-unable-to-retrieve-quotes-for-these-items/index.html">← GnuCash: Solución a &quot;Unable to retrieve quotes for these items...&quot;</a><a class="next" href="../2012-10-03-encuentro-linux-2012-curico/index.html">Encuentro Linux 2012 →</a></nav>
</div>
