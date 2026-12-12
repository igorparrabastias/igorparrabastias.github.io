---
title: "Xfce: Solución a \"Barra de títulos desaparecida (title bar mising)\"."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a class="on" href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Dic</span><span class="d">6</span><span class="y">2012</span></div><h1 class="nk-title">Xfce: Solución a &quot;Barra de títulos desaparecida (title bar mising)&quot;.<small>6 de diciembre de 2012 · nomikos.org</small></h1></div>
<div class="nk-story">
<div class="codecolorer-container text blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="text codecolorer">xfwm4 --replace --daemon</div></td></tr></tbody></table></div>
<p>ref: http://ubuntuforums.org/showpost.php?p=8940131&amp;postcount=4</p>
<hr/>
<p>La otra es remover el cache de sesión y reingresar (login/logout) a tu cuenta.</p>
<div class="codecolorer-container text blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/></div></td><td><div class="text codecolorer">rm -r ~/.cache/sessions<br/>
xfce4-session-logout -l</div></td></tr></tbody></table></div>
<p>ref: http://www.techlw.com/2012/07/log-out-in-ubuntu-from-command-line.html</p>
<p>No related posts.</p>
<p class="nk-meta">Publicado en nomikos.org · recuperado de <a href="https://web.archive.org/web/20140702012510/http://nomikos.org/2012/12/xfce-a-barra-de-titulos-desaparecida-title-bar-mising/">Wayback Machine</a> (página archivada) · <a href="../../2012.html">más posts de 2012</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2012-10-14-php5-solucion-a-warning-creating-default-object-from-empty-value-in-y-mensajes-e-strict/index.html">← PHP5: Solución a &quot;Warning: Creating default object from empty value in...&quot; y mensajes E_STRICT.</a><a class="next" href="../2012-12-29-tecnicas-simples-para-reponerse-de-un-hacheo-simple/index.html">Técnicas simples para reponerse de un hackeo simple. →</a></nav>
</div>
