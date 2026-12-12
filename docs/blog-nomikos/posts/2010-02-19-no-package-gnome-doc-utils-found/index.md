---
title: "No package ‘gnome-doc-utils’ found"
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a class="on" href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Feb</span><span class="d">19</span><span class="y">2010</span></div><h1 class="nk-title">No package ‘gnome-doc-utils’ found<small>19 de febrero de 2010 · nomikos.info</small></h1></div>
<div class="nk-story">
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/>12<br/>13<br/>14<br/>15<br/>16<br/>17<br/>18<br/>19<br/></div></td><td><div class="bash codecolorer"><span class="br0">[</span>~<span class="sy0">/</span>Download<span class="sy0">/</span>gnome-commander-1.2.8.4<span class="br0">]</span><br/>
<span class="br0">[</span><span class="nu0">15</span>:<span class="nu0">10</span>:<span class="nu0">18</span> nomikos<span class="sy0">@</span>zenwalk<span class="br0">]</span>$ .<span class="sy0">/</span>configure<br/>
checking <span class="kw1">for</span> a BSD-compatible install... <span class="sy0">/</span>usr<span class="sy0">/</span>bin<span class="sy0">/</span>ginstall <span class="re5">-c</span><br/>
checking whether build environment is sane... <span class="kw2">yes</span><br/>
checking <span class="kw1">for</span> a thread-safe <span class="kw2">mkdir</span> -p... <span class="sy0">/</span>usr<span class="sy0">/</span>bin<span class="sy0">/</span><span class="kw2">mkdir</span> <span class="re5">-p</span><br/>
checking <span class="kw1">for</span> gawk... <span class="kw2">gawk</span><br/>
checking whether <span class="kw2">make</span> sets $<span class="br0">(</span>MAKE<span class="br0">)</span>... <span class="kw2">yes</span><br/>
checking <span class="kw1">for</span> pkg-config... <span class="sy0">/</span>usr<span class="sy0">/</span>bin<span class="sy0">/</span>pkg-config<br/>
checking pkg-config is at least version 0.9.0... <span class="kw2">yes</span><br/>
checking <span class="kw1">for</span> GDU_MODULE_VERSION_CHECK... configure: error: Package requirements <span class="br0">(</span>gnome-doc-utils <span class="sy0">&gt;</span>= 0.3.2<span class="br0">)</span> were not met:<br/>
<br/>
No package <span class="st_h">'gnome-doc-utils'</span> found<br/>
<br/>
Consider adjusting the PKG_CONFIG_PATH environment variable <span class="kw1">if</span> you<br/>
installed software <span class="kw1">in</span> a non-standard prefix.<br/>
<br/>
Alternatively, you may <span class="kw1">set</span> the environment variables GDU_MODULE_VERSION_CHECK_CFLAGS<br/>
and GDU_MODULE_VERSION_CHECK_LIBS to avoid the need to call pkg-config.<br/>
See the pkg-config <span class="kw2">man</span> page <span class="kw1">for</span> <span class="kw2">more</span> details.</div></td></tr></tbody></table></div>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/></div></td><td><div class="bash codecolorer"><span class="br0">[</span><span class="sy0">/</span>home<span class="sy0">/</span>nomikos<span class="sy0">/</span>Download<span class="sy0">/</span>gnome-commander-1.2.8.4<span class="br0">]</span><br/>
<span class="br0">[</span><span class="nu0">15</span>:<span class="nu0">59</span>:40root<span class="sy0">@</span>zenwalk<span class="br0">]</span>$ <span class="kw2">locate</span> gnome-doc-utils.pc<br/>
<span class="sy0">/</span>usr<span class="sy0">/</span>local<span class="sy0">/</span>share<span class="sy0">/</span>pkgconfig<span class="sy0">/</span>gnome-doc-utils.pc</div></td></tr></tbody></table></div>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/>12<br/>13<br/>14<br/>15<br/>16<br/>17<br/>18<br/>19<br/></div></td><td><div class="bash codecolorer"><span class="br0">[</span><span class="nu0">16</span>:00:09root<span class="sy0">@</span>zenwalk<span class="br0">]</span>$ <span class="kw2">cat</span> <span class="sy0">/</span>usr<span class="sy0">/</span>local<span class="sy0">/</span>share<span class="sy0">/</span>pkgconfig<span class="sy0">/</span>gnome-doc-utils.pc<br/>
<span class="re2">prefix</span>=<span class="sy0">/</span>usr<span class="sy0">/</span><span class="kw3">local</span><br/>
<span class="re2">datarootdir</span>=<span class="co1">${prefix}</span><span class="sy0">/</span>share<br/>
<span class="re2">datadir</span>=<span class="co1">${datarootdir}</span><br/>
<span class="re2">icondir</span>=<span class="co1">${datadir}</span><span class="sy0">/</span>gnome-doc-utils<span class="sy0">/</span>icons<br/>
<span class="re2">xmldir</span>=<span class="co1">${datadir}</span><span class="sy0">/</span>xml<br/>
<span class="re2">xsltdir</span>=<span class="co1">${xmldir}</span><span class="sy0">/</span>gnome<span class="sy0">/</span>xslt<br/>
<span class="re2">gettext</span>=<span class="co1">${xsltdir}</span><span class="sy0">/</span>gettext<span class="sy0">/</span>gettext.xsl<br/>
<span class="re2">db2html</span>=<span class="co1">${xsltdir}</span><span class="sy0">/</span>docbook<span class="sy0">/</span>html<span class="sy0">/</span>db2html.xsl<br/>
<span class="re2">db2xhtml</span>=<span class="co1">${xsltdir}</span><span class="sy0">/</span>docbook<span class="sy0">/</span>html<span class="sy0">/</span>db2xhtml.xsl<br/>
<span class="re2">db2omf</span>=<span class="co1">${xsltdir}</span><span class="sy0">/</span>docbook<span class="sy0">/</span>omf<span class="sy0">/</span>db2omf.xsl<br/>
<span class="re2">mal2html</span>=<span class="co1">${xsltdir}</span><span class="sy0">/</span>mallard<span class="sy0">/</span>html<span class="sy0">/</span>mal2html.xsl<br/>
<span class="re2">mal2xhtml</span>=<span class="co1">${xsltdir}</span><span class="sy0">/</span>mallard<span class="sy0">/</span>html<span class="sy0">/</span>mal2xhtml.xsl<br/>
<span class="re2">malrnc</span>=<span class="co1">${xmldir}</span><span class="sy0">/</span>mallard<span class="sy0">/</span><span class="nu0">1.0</span><span class="sy0">/</span>mallard.rnc<br/>
<span class="re2">malrng</span>=<span class="co1">${xmldir}</span><span class="sy0">/</span>mallard<span class="sy0">/</span><span class="nu0">1.0</span><span class="sy0">/</span>mallard.rng<br/>
<br/>
Name: gnome-doc-utils<br/>
Description: GNOME Documentation Utilities<br/>
Version: 0.18.1</div></td></tr></tbody></table></div>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/>12<br/>13<br/></div></td><td><div class="bash codecolorer"><span class="br0">[</span><span class="sy0">/</span>home<span class="sy0">/</span>nomikos<span class="sy0">/</span>Download<span class="sy0">/</span>gnome-commander-1.2.8.4<span class="br0">]</span><br/>
<span class="br0">[</span><span class="nu0">16</span>:00:21root<span class="sy0">@</span>zenwalk<span class="br0">]</span>$ <span class="kw3">export</span> <span class="re2">PKG_CONFIG_PATH</span>=<span class="sy0">/</span>usr<span class="sy0">/</span>local<span class="sy0">/</span>share<span class="sy0">/</span>pkgconfig<span class="sy0">/</span><br/>
<span class="br0">[</span><span class="sy0">/</span>home<span class="sy0">/</span>nomikos<span class="sy0">/</span>Download<span class="sy0">/</span>gnome-commander-1.2.8.4<span class="br0">]</span><br/>
<span class="br0">[</span><span class="nu0">16</span>:01:56root<span class="sy0">@</span>zenwalk<span class="br0">]</span>$ .<span class="sy0">/</span>configure<br/>
checking <span class="kw1">for</span> a BSD-compatible install... <span class="sy0">/</span>bin<span class="sy0">/</span>ginstall <span class="re5">-c</span><br/>
checking whether build environment is sane... <span class="kw2">yes</span><br/>
checking <span class="kw1">for</span> a thread-safe <span class="kw2">mkdir</span> -p... <span class="sy0">/</span>bin<span class="sy0">/</span><span class="kw2">mkdir</span> <span class="re5">-p</span><br/>
checking <span class="kw1">for</span> gawk... <span class="kw2">gawk</span><br/>
checking whether <span class="kw2">make</span> sets $<span class="br0">(</span>MAKE<span class="br0">)</span>... <span class="kw2">yes</span><br/>
checking <span class="kw1">for</span> pkg-config... <span class="sy0">/</span>usr<span class="sy0">/</span>bin<span class="sy0">/</span>pkg-config<br/>
checking pkg-config is at least version 0.9.0... <span class="kw2">yes</span><br/>
checking <span class="kw1">for</span> GDU_MODULE_VERSION_CHECK... <span class="kw2">yes</span><br/>
...</div></td></tr></tbody></table></div>
<hr/><p><h2>Posts relacionados:</h2><ol><li><a href="../2009-05-30-uso-del-administrador-de-archivos-midnight-commander-y-gnome-commander-en-linux-tutorial/index.html" rel="bookmark" title='Permanent Link: Uso del administrador de archivos "midnight commander" y "gnome-commander" en linux – Tutorial'>Uso del administrador de archivos "midnight commander" y "gnome-commander" en linux – Tutorial</a></li>
</ol></p>
<p class="nk-meta">Publicado en nomikos.info · recuperado de <a href="https://web.archive.org/web/20100601093826/http://nomikos.info/2010/02/19/no-package-%E2%80%98gnome-doc-utils%E2%80%99-found.html">Wayback Machine</a> (página archivada) · <a href="../../2010.html">más posts de 2010</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2010-01-20-modificando-directivas-de-php-mediante-htaccess/index.html">← Modificando directivas de PHP mediante .htaccess</a><a class="next" href="../2010-05-19-instalar-extensiones-de-firefox-incompatibles-con-ultimas-versiones/index.html">Instalar extensiones de firefox incompatibles con últimas versiones. →</a></nav>
</div>
