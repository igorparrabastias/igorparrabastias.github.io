---
title: "Ejemplos de expresiones regulares en PHP"
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a class="on" href="../../2009.html">2009</a><a href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Dic</span><span class="d">1</span><span class="y">2009</span></div><h1 class="nk-title">Ejemplos de expresiones regulares en PHP<small>1 de diciembre de 2009 · nomikos.info</small></h1></div>
<div class="nk-story">
<blockquote><p>“Algunas personas cuando se enfrentan a un problema, piensan “Ya sé, voy a usar expresiones regulares”. Ahora tienen dos problemas.” –Jamie Zawinski.</p></blockquote>
<p>Hace tiempo que quiero llevar un recordatorio útil de expresiones regulares. Para poder hacerlo finalmente no me complicaré demasiado. Asi que escribiré duplas <em>comentario</em> seguido de la <em>instrucción PHP</em>. Sin importar el nombre de la variable ni el comando usado: preg_replace, preg_match, etc.</p>
<p>Por ejemplo en las dos primeras reemplazamos guiones (-), tú debes darte cuenta que podría ser cualquier otro caractér. También ten en cuenta que el backslash (\) usado es para asegurar que nos referimos al guión como caractér y no al guión que define rangos (por ej: a-z).</p>
<p>Y por supuesto que son bienvenidas todos los aportes y correcciones. Las iré agregando de a poco.</p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/></div></td><td><div class="php codecolorer" style="white-space:nowrap"><span class="co2"># reemplazar por un guión (-) todo lo que no sea letra o número.<br/>
</span><span class="re0">$titlePlus</span> <span class="sy0">=</span> <a href="http://www.php.net/preg_replace"><span class="kw3">preg_replace</span></a><span class="br0">(</span><span class="st0">"/[^a-zA-Z0-9]/i"</span><span class="sy0">,</span> <span class="st_h">'-'</span><span class="sy0">,</span> <span class="re0">$titlePlus</span><span class="br0">)</span><span class="sy0">;</span><br/>
<br/>
<span class="co2"># eliminar guiones (-) seguidos (2 ó más)<br/>
</span><span class="re0">$titlePlus</span> <span class="sy0">=</span> <a href="http://www.php.net/preg_replace"><span class="kw3">preg_replace</span></a><span class="br0">(</span><span class="st0">"/\-{2,}/"</span><span class="sy0">,</span> <span class="st_h">''</span><span class="sy0">,</span> <span class="re0">$titlePlus</span><span class="br0">)</span><span class="sy0">;</span><br/>
<br/>
<span class="co2"># eliminar puntos (uno ó más) al final del string<br/>
</span><span class="re0">$titlePlus</span> <span class="sy0">=</span> <a href="http://www.php.net/preg_replace"><span class="kw3">preg_replace</span></a><span class="br0">(</span><span class="st0">"/\.+$/"</span><span class="sy0">,</span> <span class="st_h">''</span><span class="sy0">,</span> <span class="re0">$titlePlus</span><span class="br0">)</span><span class="sy0">;</span></div></td></tr></tbody></table></div>
<p class="nk-meta">Publicado en nomikos.info · recuperado de <a href="https://web.archive.org/web/20100223223152/http://nomikos.info/2009/12/01/ejemplos-de-expresiones-regulares-en-php.html">Wayback Machine</a> (página archivada) · <a href="../../2009.html">más posts de 2009</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2009-11-29-jquery-introduccion/index.html">← jQuery –Introducción</a><a class="next" href="../2009-12-01-shebang-sharp-bang/index.html">SheBang (sharp bang) #!. →</a></nav>
</div>
