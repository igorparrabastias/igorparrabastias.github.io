---
title: "PHP5: Solución a \"Warning: Creating default object from empty value in...\" y mensajes E_STRICT."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a class="on" href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Oct</span><span class="d">14</span><span class="y">2012</span></div><h1 class="nk-title">PHP5: Solución a &quot;Warning: Creating default object from empty value in...&quot; y mensajes E_STRICT.<small>14 de octubre de 2012 · nomikos.org</small></h1></div>
<div class="nk-story">
<p>La versión php5.4 empieza a estar de moda! Una de sus características es que el reporte de errores E_ALL ahora incluye los mensajes de tipo E_STRICT.</p>
<blockquote><p>En PHP 5 está disponible el nuevo nivel de error E_STRICT. Antes de PHP 5.4.0, E_STRICT no estaba incluido dentro de E_ALL, por lo que se teniía de habilitar explícitamente este tipo de nivel de error en PHP &lt; 5.4.0. La habilitación de E_STRICT durante el desarrollo tiene algunos beneficios. Los mensajes STRICT proporcionan sugerencias que pueden ayudar a asegurarse de la mejor interoperabilidad y la compatibilidad hacia delante del código. Estos mensajes pueden incluir cosas como llamar a métodos no estáticos de forma estática, definir propiedades en una definición de clase compatible mientras se definió en un trait usado, y antes de PHP 5.3, algunas características obsoletas emitirían errores E_STRICT como asignar objetos por referencias durante la instanciación. </p></blockquote>
<p>Fuente: <a href="http://www.php.net/manual/es/errorfunc.configuration.php">http://www.php.net/manual/es/errorfunc.configuration.php</a></p>
<hr/>
<p>Bueno, el caso es que <em>“Warning: Creating default object from empty value in…”</em> indica que se está asumiendo que una variable dada es un objeto, cuando no lo es.</p>
<p>Esto hasta antes de php5.4 pasaba piola. Pero debido a que php5 se hace más fuertemente tipado debido a su compromiso con el paradigma de lenguaje “Orienta a objetos”, E_STRICT te alerta con un Warning para que mejores tu código (Que como vimos es la tarea principal de E_STRICT: <em>Los mensajes STRICT proporcionan sugerencias que pueden ayudar a asegurarse de la mejor interoperabilidad y la compatibilidad hacia delante del código</em>). </p>
<h2>Solución:</h2>
<p>Sencillamente haz un test de la variable para comprobar si es un objeto y decláralo como tal si no lo es:</p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/></div></td><td><div class="php codecolorer"><span class="kw1">if</span> <span class="br0">(</span> <span class="sy0">!</span> <a href="http://www.php.net/is_object"><span class="kw3">is_object</span></a><span class="br0">(</span><span class="re0">$var</span><span class="br0">)</span><span class="br0">)</span> <span class="br0">{</span><br/>
    <span class="re0">$var</span> <span class="sy0">=</span> <span class="kw2">new</span> stdClass<span class="sy0">;</span><br/>
<span class="br0">}</span></div></td></tr></tbody></table></div>
<p>Una solución más adecuada en declarar <em>variables objetos</em> al principio:</p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/></div></td><td><div class="php codecolorer"><span class="kw2">class</span> my_class <span class="br0">{</span><br/>
<br/>
    <span class="kw2">public</span> <span class="re0">$value</span><span class="sy0">;</span><br/>
    <span class="kw2">public</span> <span class="re0">$type</span><span class="sy0">;</span><br/>
<br/>
    <span class="kw2">function</span> __construct<span class="br0">(</span><span class="br0">)</span><br/>
    <span class="br0">{</span><br/>
        <span class="re0">$this</span><span class="sy0">-&gt;</span><span class="me1">value</span> <span class="sy0">=</span> <span class="kw2">new</span> stdClass<span class="sy0">;</span><br/>
        <span class="re0">$this</span><span class="sy0">-&gt;</span><span class="me1">type</span>  <span class="sy0">=</span> <span class="kw2">new</span> stdClass<span class="sy0">;</span><br/>
    <span class="br0">}</span></div></td></tr></tbody></table></div>
<p>No related posts.</p>
<p class="nk-meta">Publicado en nomikos.org · recuperado de <a href="https://web.archive.org/web/20140625104959/http://nomikos.org/2012/10/php5-solucion-a-warning-creating-default-object-from-empty-value-in-y-mensajes-e_strict/">Wayback Machine</a> (página archivada) · <a href="../../2012.html">más posts de 2012</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2012-10-14-php5-actualizar-a-php5-4-en-ubuntu/index.html">← PHP5: Actualizar a php5.4 en Ubuntu.</a><a class="next" href="../2012-12-06-xfce-a-barra-de-titulos-desaparecida-title-bar-mising/index.html">Xfce: Solución a &quot;Barra de títulos desaparecida (title bar mising)&quot;. →</a></nav>
</div>
