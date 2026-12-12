---
title: "PHP: La función explode es sensible a mayúsculas y minúsculas!!!"
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a class="on" href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">May</span><span class="d">31</span><span class="y">2010</span></div><h1 class="nk-title">PHP: La función explode es sensible a mayúsculas y minúsculas!!!<small>31 de mayo de 2010 · nomikos.info</small></h1></div>
<div class="nk-story">
<p><em>explode</em> es sensible a mayúsculas y minúsculas…   Y me acabo de dar cuenta! Después de re-tantos años de usarlo. Cierto es que el uso más común de <em>explode</em> es trozar pizzas, como lo ejemplifica el manual de PHP:</p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/></div></td><td><div class="php codecolorer"><span class="co2"># Example 1<br/>
</span><span class="re0">$pizza</span>  <span class="sy0">=</span> <span class="st0">"piece1 piece2 piece3 piece4 piece5 piece6"</span><span class="sy0">;</span><br/>
<span class="re0">$pieces</span> <span class="sy0">=</span> <a href="http://www.php.net/explode"><span class="kw3">explode</span></a><span class="br0">(</span><span class="st0">" "</span><span class="sy0">,</span> <span class="re0">$pizza</span><span class="br0">)</span><span class="sy0">;</span><br/>
<span class="kw1">echo</span> <span class="re0">$pieces</span><span class="br0">[</span><span class="nu0">0</span><span class="br0">]</span><span class="sy0">;</span> <span class="co1">// piece1</span><br/>
<span class="kw1">echo</span> <span class="re0">$pieces</span><span class="br0">[</span><span class="nu0">1</span><span class="br0">]</span><span class="sy0">;</span> <span class="co1">// piece2</span></div></td></tr></tbody></table></div>
<p>Pero no siempre se aplica así. Estaba recién cortando cadenas de texto con la desfachatez que dan años de circo:</p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/></div></td><td><div class="php codecolorer"><span class="re0">$name</span> <span class="sy0">=</span> <span class="st_h">'Audi A4 1.9 TDI 130 Quattro Sport 5dr'</span><span class="sy0">;</span><br/>
<span class="re0">$tok</span> <span class="sy0">=</span> <span class="st_h">'AUDI'</span><span class="sy0">;</span><br/>
<span class="re0">$model</span> <span class="sy0">=</span> <a href="http://www.php.net/explode"><span class="kw3">explode</span></a><span class="br0">(</span><span class="re0">$tok</span><span class="sy0">,</span> <span class="re0">$name</span><span class="br0">)</span><span class="sy0">;</span><br/>
<span class="re0">$model</span> <span class="sy0">=</span> <a href="http://www.php.net/strtok"><span class="kw3">strtok</span></a><span class="br0">(</span><span class="re0">$model</span><span class="br0">[</span><span class="nu0">1</span><span class="br0">]</span><span class="sy0">,</span> <span class="st_h">' '</span><span class="br0">)</span><span class="sy0">;</span></div></td></tr></tbody></table></div>
<p>Lo anterior debe dar el modelo: “A4″. O debiera, si <em>explode</em> no fuera a sensible a mayúsculas y minúsculas. Pero como lo es me quedo sin poder determinar el modelo del autazo. </p>
<p>Tuve que ir al manual de PHP <a href="http://php.net/manual/en/function.explode.php" target="_blank">http://php.net/manual/en/function.explode.php</a> para convencerme. Y sorpresa, no dice nada al respecto! Ya podría echarle la culpa a alguien si se perdía plata  </p>
<p>Hay una página de manual de PHP alternativa en que un usuario lo comenta y propone una función explodei, que es case-insensitive:</p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/>12<br/>13<br/>14<br/>15<br/>16<br/>17<br/>18<br/>19<br/>20<br/>21<br/>22<br/>23<br/>24<br/>25<br/>26<br/>27<br/>28<br/>29<br/>30<br/>31<br/></div></td><td><div class="php codecolorer"><span class="kw2">&lt;?php</span><br/>
<span class="co4">/**<br/>
siavash79_99 at yahoo dot com<br/>
19-Nov-2003 05:24<br/>
here is a tested case-insensitive explode I named it explodei()<br/>
works cool :-)<br/>
**/</span><br/>
<br/>
<span class="kw2">function</span> explodei<span class="br0">(</span><span class="re0">$separator</span><span class="sy0">,</span> <span class="re0">$string</span><span class="sy0">,</span> <span class="re0">$limit</span> <span class="sy0">=</span> <span class="kw4">false</span> <span class="br0">)</span><br/>
<span class="br0">{</span><br/>
   <span class="re0">$len</span> <span class="sy0">=</span> <a href="http://www.php.net/strlen"><span class="kw3">strlen</span></a><span class="br0">(</span><span class="re0">$separator</span><span class="br0">)</span><span class="sy0">;</span><br/>
   <span class="kw1">for</span> <span class="br0">(</span><span class="re0">$i</span> <span class="sy0">=</span> <span class="nu0">0</span><span class="sy0">;</span> <span class="sy0">;</span> <span class="re0">$i</span><span class="sy0">++</span><span class="br0">)</span><br/>
   <span class="br0">{</span><br/>
       <span class="kw1">if</span> <span class="br0">(</span><span class="br0">(</span><span class="re0">$pos</span> <span class="sy0">=</span> <a href="http://www.php.net/stripos"><span class="kw3">stripos</span></a><span class="br0">(</span><span class="re0">$string</span><span class="sy0">,</span> <span class="re0">$separator</span> <span class="br0">)</span><span class="br0">)</span> <span class="sy0">===</span> <span class="kw4">false</span><br/>
          <span class="sy0">||</span><br/>
          <span class="br0">(</span><span class="re0">$limit</span> <span class="sy0">!==</span> <span class="kw4">false</span> <span class="sy0">&amp;&amp;</span> <span class="re0">$i</span> <span class="sy0">&gt;</span> <span class="re0">$limit</span> <span class="sy0">-</span> <span class="nu0">2</span> <span class="br0">)</span><span class="br0">)</span><br/>
       <span class="br0">{</span><br/>
           <span class="re0">$result</span><span class="br0">[</span><span class="re0">$i</span><span class="br0">]</span> <span class="sy0">=</span> <span class="re0">$string</span><span class="sy0">;</span><br/>
           <span class="kw1">break</span><span class="sy0">;</span><br/>
       <span class="br0">}</span><br/>
       <span class="re0">$result</span><span class="br0">[</span><span class="re0">$i</span><span class="br0">]</span> <span class="sy0">=</span> <a href="http://www.php.net/substr"><span class="kw3">substr</span></a><span class="br0">(</span><span class="re0">$string</span><span class="sy0">,</span> <span class="nu0">0</span><span class="sy0">,</span> <span class="re0">$pos</span><span class="br0">)</span><span class="sy0">;</span><br/>
       <span class="re0">$string</span> <span class="sy0">=</span> <a href="http://www.php.net/substr"><span class="kw3">substr</span></a><span class="br0">(</span><span class="re0">$string</span><span class="sy0">,</span> <span class="re0">$pos</span> <span class="sy0">+</span> <span class="re0">$len</span><span class="br0">)</span><span class="sy0">;</span><br/>
   <span class="br0">}</span><br/>
   <span class="kw1">return</span> <span class="re0">$result</span><span class="sy0">;</span><br/>
<span class="br0">}</span><br/>
<br/>
<span class="co4">/**<br/>
If your php version is &lt; 5, you'll need to add stripos() to your script.<br/>
See http://php.net/function.stripos<br/>
**/</span><br/>
<span class="sy1">?&gt;</span></div></td></tr></tbody></table></div>
<p>Fuente: <a href="http://theserverpages.com/php/manual/en/function.explode.php#37563" target="_blank">http://theserverpages.com/php/manual/en/function.explode.php#37563</a></p>
<p>A simple vista parece correcta, pero hay una manera más simple y rápida:</p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/></div></td><td><div class="php codecolorer"><span class="re0">$name</span> <span class="sy0">=</span> <span class="st_h">'Audi A4 1.9 TDI 130 Quattro Sport 5dr'</span><span class="sy0">;</span><br/>
<span class="re0">$tok</span> <span class="sy0">=</span> <span class="st_h">'AUDI'</span><span class="sy0">;</span><br/>
<span class="re0">$model</span> <span class="sy0">=</span> <a href="http://www.php.net/explode"><span class="kw3">explode</span></a><span class="br0">(</span><a href="http://www.php.net/strtoupper"><span class="kw3">strtoupper</span></a><span class="br0">(</span><span class="re0">$tok</span><span class="br0">)</span><span class="sy0">,</span> <a href="http://www.php.net/strtoupper"><span class="kw3">strtoupper</span></a><span class="br0">(</span><span class="re0">$name</span><span class="br0">)</span><span class="br0">)</span><span class="sy0">;</span><br/>
<span class="re0">$model</span> <span class="sy0">=</span> <a href="http://www.php.net/strtok"><span class="kw3">strtok</span></a><span class="br0">(</span><span class="re0">$model</span><span class="br0">[</span><span class="nu0">1</span><span class="br0">]</span><span class="sy0">,</span> <span class="st_h">' '</span><span class="br0">)</span><span class="sy0">;</span></div></td></tr></tbody></table></div>
<p>Sí, usando <em>explode</em> en cadenas con igual <em>case</em> debiera funcionar. Es un truco que se usa bastante en consultas a bases de datos cuando interesa considerar mayúsculas y minúsculas como iguales.</p>
<div class="codecolorer-container sql blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="sql codecolorer"><span class="kw1">SELECT</span> <span class="sy0">*</span> <span class="kw1">FROM</span> tabla <span class="kw1">WHERE</span> UPPER<span class="br0">(</span>esto<span class="br0">)</span> <span class="sy0">=</span> UPPER<span class="br0">(</span><span class="st0">'Esto'</span><span class="br0">)</span>;</div></td></tr></tbody></table></div>
<hr/>
<p>Ja! Lo comenté en php.net y ahora forma parte del manual en línea de PHP. <br/>
clap, clap, clap, gracias, clap, clap, clap,  gracias, gracias.</p>
<p><a href="img/27dde24c17.png"><img alt="" class="aligncenter size-full wp-image-1199" height="507" loading="lazy" src="img/27dde24c17.png" title="Explode is case sensitive" width="627"/></a></p>


<hr/><p><h2>Posts relacionados:</h2><ol><li><a href="../2010-11-10-javascript-definir-una-funcion-similar-a-htmlspecialchars-de-php/index.html" rel="bookmark" title="Permanent Link: Javascript: definir una función similar a htmlspecialchars de PHP.">Javascript: definir una función similar a htmlspecialchars de PHP.</a></li>
<li><a href="../2010-10-26-javascript-definir-una-funcion-similar-a-trim-de-php/index.html" rel="bookmark" title="Permanent Link: Javascript: definir una función similar a trim de PHP.">Javascript: definir una función similar a trim de PHP.</a></li>
<li><a href="../2009-05-16-funcion-php-para-transformar-fechas-formateadas-a-timeunix/index.html" rel="bookmark" title="Permanent Link: Función PHP para transformar fechas formateadas a unixtime.">Función PHP para transformar fechas formateadas a unixtime.</a></li>
<li><a href="../2011-05-13-php-aplicar-correctamente-funcion-file-exists/index.html" rel="bookmark" title="Permanent Link: PHP: Aplicar correctamente función file_exists.">PHP: Aplicar correctamente función file_exists.</a></li>
</ol></p>
<p class="nk-meta">Publicado en nomikos.info · recuperado de <a href="https://web.archive.org/web/20110516082007/http://nomikos.info/2010/05/31/php-la-funcion-explode-es-sensible-a-mayusculas-y-minusculas.html">Wayback Machine</a> (página archivada) · <a href="../../2010.html">más posts de 2010</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2010-05-31-moc-music-on-console-edicion-de-playlist/index.html">← MOC – music on console. Edición de playlist.</a><a class="next" href="../2010-05-31-repositorios-centosplus-y-rpmforgedag-en-centos/index.html">Yum y repositorios centosplus y RPMforge/DAG en Centos. →</a></nav>
</div>
