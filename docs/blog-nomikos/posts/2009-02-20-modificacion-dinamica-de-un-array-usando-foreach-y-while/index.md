---
title: "Modificación dinámica de un array usando foreach y while."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a class="on" href="../../2009.html">2009</a><a href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Feb</span><span class="d">20</span><span class="y">2009</span></div><h1 class="nk-title">Modificación dinámica de un array usando foreach y while.<small>20 de febrero de 2009 · nomikos.info</small></h1></div>
<div class="nk-story">
<p>Se me ocurrió escribir esto cuando me encontraba escribiendo el código que aquí muestro y recordé que hacia mucho tiempo que no usaba foreach y while sobre un mismo array.</p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/></div></td><td><div class="php codecolorer"><span class="kw1">foreach</span> <span class="br0">(</span><span class="re0">$array</span> <span class="kw1">as</span> <span class="re0">$key</span> <span class="sy0">=&gt;</span> <span class="re0">$value</span><span class="br0">)</span><br/>
<span class="br0">{</span><br/>
    <span class="co1">// hacer algo con $value</span><br/>
<span class="br0">}</span></div></td></tr></tbody></table></div>
<p>Sabemos que foreach es la manera más fácil de iterar sobre un array y que es una construcción específica para ellos. En cambio while es una estructura de control general y que usada junto a la función list() también permite iterar sobre un array.</p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="php codecolorer"><span class="kw1">while</span> <span class="br0">(</span><a href="http://www.php.net/list"><span class="kw3">list</span></a> <span class="br0">(</span><span class="re0">$key</span><span class="sy0">,</span> <span class="re0">$value</span><span class="br0">)</span> <span class="sy0">=</span> <a href="http://www.php.net/each"><span class="kw3">each</span></a> <span class="br0">(</span><span class="re0">$array</span><span class="br0">)</span><span class="br0">)</span></div></td></tr></tbody></table></div>
<p>Yo empecé usando esta última forma, pero cuando descubrí foreach quedé encantado! Nunca más volvería a usar while-list. Además de lo engorrosa de la construcción no debes olvidar usar reset() antes, si quieres comenzar operando sobre el primer elemento del array.</p>
<p>O sea algo así:</p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/></div></td><td><div class="php codecolorer"><a href="http://www.php.net/reset"><span class="kw3">reset</span></a><span class="br0">(</span><span class="re0">$array</span><span class="br0">)</span><span class="sy0">;</span><br/>
<span class="kw1">while</span> <span class="br0">(</span><a href="http://www.php.net/list"><span class="kw3">list</span></a> <span class="br0">(</span><span class="re0">$key</span><span class="sy0">,</span> <span class="re0">$value</span><span class="br0">)</span> <span class="sy0">=</span> <a href="http://www.php.net/each"><span class="kw3">each</span></a> <span class="br0">(</span><span class="re0">$array</span><span class="br0">)</span><span class="br0">)</span><br/>
<span class="br0">{</span><br/>
    <span class="co1">// hacer algo con $value</span><br/>
<span class="br0">}</span></div></td></tr></tbody></table></div>
<p>Bueno, tiempo después, ahora no recuerdo que estaba haciendo exactamente, pero me volví a encontrar pensando <em>“vaya, while-list, sí que que son buenos para los arrays, y con el reset, nada mejor”</em>.</p>
<p>Y la razón de todo este tira y encoje se debe a una sencilla propiedad del foreach, y que estoy seguro es bastante desconocida:<span id="more-76"></span></p>
<blockquote><p><strong>“foreach opera sobre una copia del array, NO sobre el array original”</strong></p></blockquote>
<p>Antes de seguir dejemos en claro algo:<br/>
1.- foreach puede trabajar sobre el array original si este pasa sus valores por referencia.</p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/></div></td><td><div class="php codecolorer"><span class="co2"># una variable se pasa por referencia anteponiéndole un ampersand (&amp;)<br/>
</span><span class="kw1">foreach</span> <span class="br0">(</span><span class="re0">$array</span> <span class="kw1">as</span> <span class="re0">$key</span> <span class="sy0">=&gt;</span> <span class="sy0">&amp;</span><span class="re0">$value</span><span class="br0">)</span></div></td></tr></tbody></table></div>
<p>Si no sabes nada de esto de pasar variables por referencia es mejor estudiarlo en la misma fuente: <a href="http://php.net/manual/es/language.references.php" target="_blank">http://php.net/manual/es/language.references.php</a></p>
<p>2.- No es necesario usar reset() con foreach. Siempre empezará operando desde el primer elemento y seguirá en orden hasta el último. Pero no olvides que en general estará moviendose sobre una copia del array por lo que, por ejemplo, si estabas recorriendo el array original mediante una de las otras muchas funciones para arrays como array_keys() o each() su puntero interno seguirá apuntando al mismo elemento.</p>
<div class="makesep2"></div>
<p>La razón de todo este bla-bla es el siguiente código. Lo escribí para dar solución al siguiente problema (seguro que te dará alguna buena idea para tus tareas).</p>
<p><strong>Problema</strong>: Tengo una lista de automóviles cada uno con una o más de tres propiedades:</p>
<li> Transmisión
<li> Combustible
<li> Color
<p>y estas propiedades no están necesariamente ordenadas:</p>
<p>Ej:</p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/></div></td><td><div class="php codecolorer">Nissan V16<span class="sy0">:</span> blanco<span class="sy0">,</span> automático<br/>
Chevrotet Corsa<span class="sy0">:</span> bencina<br/>
Toyota Corolla<span class="sy0">:</span> diesel<span class="sy0">,</span> mecánico<span class="sy0">,</span> rojo<br/>
<span class="sy0">...</span></div></td></tr></tbody></table></div>
<p><strong>Pregunta</strong>: Como reescribo esta lista encasillando correctamente sus propiedades (para ingresarlo a una base de datos relacional),</p>
<p>Ed:</p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/></div></td><td><div class="php codecolorer"><span class="sy0">------------------------------------------------------------</span><br/>
Auto                Color       Combustible     Transmisión<br/>
<span class="sy0">------------------------------------------------------------</span><br/>
Nissan V16<span class="sy0">:</span>         blanco      automático      <span class="sy0">--</span><br/>
Chevrotet Corsa<span class="sy0">:</span>    <span class="sy0">--</span>          bencina         <span class="sy0">--</span><br/>
Toyota Corolla<span class="sy0">:</span>     rojo        diesel          mecánico<br/>
<span class="sy0">------------------------------------------------------------</span></div></td></tr></tbody></table></div>
<p><strong>Solución</strong>:</p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/>12<br/>13<br/>14<br/>15<br/>16<br/>17<br/>18<br/>19<br/>20<br/>21<br/>22<br/>23<br/>24<br/>25<br/>26<br/></div></td><td><div class="php codecolorer"><span class="co2"># $propertyCar contiene una o más propiedades del auto<br/>
</span><span class="co2"># ----------------------------------------------------<br/>
</span><br/>
<span class="re0">$arrayTransmission</span> <span class="sy0">=</span> <a href="http://www.php.net/array"><span class="kw3">array</span></a><span class="br0">(</span><span class="st_h">'manual'</span><span class="sy0">,</span><span class="st_h">'automatic'</span><span class="sy0">,</span><span class="st_h">'tiptronic'</span><span class="sy0">,</span><span class="st_h">'cvt'</span><span class="br0">)</span><span class="sy0">;</span><br/>
<span class="re0">$arrayFuel</span> <span class="sy0">=</span> <a href="http://www.php.net/array"><span class="kw3">array</span></a><span class="br0">(</span><span class="st_h">'petrol'</span><span class="sy0">,</span><span class="st_h">'diesel'</span><span class="sy0">,</span><span class="st_h">'hybrid'</span><span class="sy0">,</span><span class="st_h">'lpg'</span><span class="sy0">,</span><span class="st_h">'electric'</span><span class="br0">)</span><span class="sy0">;</span><br/>
<span class="re0">$arrayColour</span> <span class="sy0">=</span> <a href="http://www.php.net/array"><span class="kw3">array</span></a><span class="br0">(</span><span class="st_h">'silver'</span><span class="sy0">,</span><span class="st_h">'blue'</span><span class="sy0">,</span><span class="st_h">'black'</span><span class="sy0">,</span><span class="st_h">'red'</span><span class="sy0">,</span><span class="st_h">'grey'</span><span class="sy0">,</span><span class="st_h">'green'</span><span class="br0">)</span><span class="sy0">;</span><br/>
<br/>
<span class="re0">$store</span><span class="br0">[</span><span class="st_h">'transmission'</span><span class="br0">]</span> <span class="sy0">=</span> <span class="st_h">''</span><span class="sy0">;</span><br/>
<span class="kw1">foreach</span> <span class="br0">(</span><span class="re0">$arrayTransmission</span> <span class="kw1">as</span> <span class="re0">$val1</span><span class="br0">)</span><br/>
<span class="br0">{</span><br/>
    <a href="http://www.php.net/reset"><span class="kw3">reset</span></a><span class="br0">(</span><span class="re0">$propertyCar</span><span class="br0">)</span><span class="sy0">;</span><br/>
    <span class="kw1">while</span> <span class="br0">(</span><a href="http://www.php.net/list"><span class="kw3">list</span></a> <span class="br0">(</span><span class="re0">$var2</span><span class="sy0">,</span><span class="re0">$val2</span><span class="br0">)</span> <span class="sy0">=</span> <a href="http://www.php.net/each"><span class="kw3">each</span></a> <span class="br0">(</span><span class="re0">$propertyCar</span><span class="br0">)</span><span class="br0">)</span><br/>
    <span class="br0">{</span><br/>
        <span class="kw1">if</span> <span class="br0">(</span><a href="http://www.php.net/stristr"><span class="kw3">stristr</span></a><span class="br0">(</span><span class="re0">$val2</span><span class="br0">[</span><span class="nu0">1</span><span class="br0">]</span><span class="sy0">,</span> <span class="re0">$val1</span><span class="br0">)</span><span class="br0">)</span><br/>
        <span class="br0">{</span><br/>
            <span class="re0">$store</span><span class="br0">[</span><span class="st_h">'transmission'</span><span class="br0">]</span> <span class="sy0">=</span> <a href="http://www.php.net/trim"><span class="kw3">trim</span></a><span class="br0">(</span><span class="re0">$val2</span><span class="br0">[</span><span class="nu0">1</span><span class="br0">]</span><span class="br0">)</span><span class="sy0">;</span><br/>
            <a href="http://www.php.net/unset"><span class="kw3">unset</span></a><span class="br0">(</span><span class="re0">$propertyCar</span><span class="br0">[</span><span class="re0">$var2</span><span class="br0">]</span><span class="br0">)</span><span class="sy0">;</span><br/>
            <span class="kw1">break</span> <span class="nu0">2</span><span class="sy0">;</span><br/>
        <span class="br0">}</span><br/>
    <span class="br0">}</span><br/>
<span class="br0">}</span><br/>
<br/>
<span class="co2"># lo mismo para<br/>
</span><span class="co2"># -------------<br/>
</span><span class="re0">$store</span><span class="br0">[</span><span class="st_h">'fuel'</span><span class="br0">]</span> <span class="sy0">=</span> <span class="st_h">''</span><span class="sy0">;</span><br/>
<span class="re0">$store</span><span class="br0">[</span><span class="st_h">'colour'</span><span class="br0">]</span> <span class="sy0">=</span> <span class="st_h">''</span><span class="sy0">;</span></div></td></tr></tbody></table></div>
<p>Y finalmente, que fue de la “Modificación dinámica de un array…” Si te das cuenta:</p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/></div></td><td><div class="php codecolorer"><span class="co2"># aqui eliminamos un elemento del array original $propertyCar<br/>
</span><span class="co2"># -----------------------------------------------------------<br/>
</span><a href="http://www.php.net/unset"><span class="kw3">unset</span></a><span class="br0">(</span><span class="re0">$propertyCar</span><span class="br0">[</span><span class="re0">$var2</span><span class="br0">]</span><span class="br0">)</span><span class="sy0">;</span><br/>
<br/>
<span class="co2"># y salimos del doble bucle con 2<br/>
</span><span class="co2"># primero del while y luego del foreach<br/>
</span><span class="co2"># -------------------------------------<br/>
</span><span class="kw1">break</span> <span class="nu0">2</span><span class="sy0">;</span></div></td></tr></tbody></table></div>
<p>Es decir, modificamos el array al mismo tiempo que operamos sobre él. En este caso lo vamos acortando para apurar los siguientes procesos que encontrarán los valores de $store['fuel'] y $store['colour'].</p>
<p>Con una lista enorme de automóviles como con la que me tocó trabajar este tipo de atenciones con el servidor se ven recompensadas con un ahorro de tiempo que ahora uso para escribir esto y con más paga que ahora usaré para una o más cervezas.  </p>


<hr/><p><h2>Posts relacionados:</h2><ol><li><a href="../2010-10-16-php-y-javascript-foreach-y-each-son-similares/index.html" rel="bookmark" title="Permanent Link: PHP y javascript: foreach() y $.each() son similares.">PHP y javascript: foreach() y $.each() son similares.</a></li>
<li><a href="../2010-10-28-php-haz-que-tus-funciones-siempre-devuelvan-valores-validos/index.html" rel="bookmark" title="Permanent Link: PHP: haz que tus funciones siempre devuelvan valores válidos.">PHP: haz que tus funciones siempre devuelvan valores válidos.</a></li>
<li><a href="../2010-10-29-php-como-ordenar-array-multidimensionales/index.html" rel="bookmark" title="Permanent Link: PHP: como ordenar array multidimensionales.">PHP: como ordenar array multidimensionales.</a></li>
<li><a href="../2010-05-23-script-para-borrar-una-linea-o-sustituir-texto-en-varios-archivos-usando-sed/index.html" rel="bookmark" title="Permanent Link: Script para borrar una línea o sustituir texto en varios archivos usando sed.">Script para borrar una línea o sustituir texto en varios archivos usando sed.</a></li>
<li><a href="../2009-06-15-modificacion-de-particiones-con-gparted-en-linux-tutorial/index.html" rel="bookmark" title="Permanent Link: Modificación de particiones con GParted en Linux – Tutorial gráfico.">Modificación de particiones con GParted en Linux – Tutorial gráfico.</a></li>
</ol></p> </li></li></li>
<p class="nk-meta">Publicado en nomikos.info · recuperado de <a href="https://web.archive.org/web/20111020045738/http://nomikos.info/2009/02/20/modificacion-dinamica-de-un-array-usando-foreach-y-while.html">Wayback Machine</a> (página archivada) · <a href="../../2009.html">más posts de 2009</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2009-01-23-hello-world-2/index.html">← Hello world!.</a><a class="next" href="../2009-02-20-reutilizacion-de-comandos-en-bash-con-history-y-fc/index.html">Reutilización de comandos en bash con history y fc →</a></nav>
</div>
