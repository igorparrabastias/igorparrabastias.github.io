---
title: "jQuery esencial –Parte 1"
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a class="on" href="../../2009.html">2009</a><a href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Nov</span><span class="d">29</span><span class="y">2009</span></div><h1 class="nk-title">jQuery esencial –Parte 1<small>29 de noviembre de 2009 · nomikos.info</small></h1></div>
<div class="nk-story">
<p><em>(Este posts está basado en )</em></p>
<p>jQuery es una biblioteca javascript diseñada para ocultar los penosos asuntos de incompatibilidades entre navegadores web al tiempo que entrega una solida y reutilizable API (Application Programming Interface).</p>
<p>Nota: Para usar jQuery es necesario saber lo básico de CSS (Cascade Style Sheets)</p>
<h2>Evolución de las principales bibliotecas javascript</h2>
<p><em class="nk-missing">[gráfico de Google Trends de 2009, no archivado: <a href="https://trends.google.com/trends/explore?date=all&amp;q=jquery,prototype%20javascript,mootools,dojo%20toolkit,yui">ver la comparación actualizada</a>]</em></p>
<p><span style="color:skyblue">prototype javascript</span> <span style="color:red">jquery javascript</span> <span style="color:orange">yui javascript</span> <span style="color:green">mootools javascript</span> <span style="color:blue">scriptaculous javascript</span></p>
<p>Fuente: <a href="http://google.com/trends?q=prototype+javascript%2C+jquery+javascript%2C+yui+javascript%2C+mootools+javascript%2C+scriptaculous+javascript%2C+dojo+javascript">http://google.com/trends</a> –compara cantidad de búsquedas en google</p>
<h2>Filosofía tras jQuery</h2>
<p>Simplificar la interacción entre HTML y javascript, es decir:</p>
<p>1.- Encontrar algo en HTML<br/>
2.- Hacer algo con él</p>
<p>Por ejemplo: </p>
<p>1.- Encontrar todos los elementos div<br/>
2.- Agregarles la clase foo</p>
<div class="codecolorer-container javascript blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/></div></td><td><div class="javascript codecolorer" style="white-space:nowrap">La instrucción jQuery<span class="sy0">:</span><br/>
$<span class="br0">(</span><span class="st0">"div"</span><span class="br0">)</span>.<span class="me1">addClass</span><span class="br0">(</span><span class="st0">'foo'</span><span class="br0">)</span><span class="sy0">;</span><br/>
<br/>
resultaría en<span class="sy0">:</span><br/>
<span class="sy0">&lt;</span>html<span class="sy0">&gt;</span><br/>
    <span class="sy0">&lt;</span>body<span class="sy0">&gt;</span><br/>
        <span class="sy0">&lt;</span>div <span class="kw2">class</span><span class="sy0">=</span><span class="st0">"foo"</span><span class="sy0">&gt;</span>Ejemplo<span class="sy0">&lt;/</span>div<span class="sy0">&gt;</span><br/>
        <span class="sy0">&lt;</span>div <span class="kw2">class</span><span class="sy0">=</span><span class="st0">"foo"</span><span class="sy0">&gt;</span>jQuery<span class="sy0">&lt;/</span>div<span class="sy0">&gt;</span><br/>
    <span class="sy0">&lt;/</span>body<span class="sy0">&gt;</span><br/>
<span class="sy0">&lt;/</span>html<span class="sy0">&gt;</span></div></td></tr></tbody></table></div>
<h2>Método Factory de jQuery</h2>
<p>Esencialmente lo que hace jQuery es proveer un objecto llamado jQuery() mediante el cual podemos acceder a todas las funciones que provee la biblioteca. Estas funciones son los <em>métodos</em> del <em>objeto</em> jQuery.</p>
<p>Nota: $() es un alias de jQuery().</p>
<p>Encontramos elementos HTML pasando los selectores CSS apropiados a $()</p>
<div class="codecolorer-container javascript blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/></div></td><td><div class="javascript codecolorer" style="white-space:nowrap">$<span class="br0">(</span><span class="st0">"#myId"</span><span class="br0">)</span><br/>
$<span class="br0">(</span><span class="st0">".myClass"</span><span class="br0">)</span><br/>
$<span class="br0">(</span><span class="st0">"table"</span><span class="br0">)</span></div></td></tr></tbody></table></div>
<p>También podemos encadenar selectores:</p>
<div class="codecolorer-container javascript blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="javascript codecolorer" style="white-space:nowrap">$<span class="br0">(</span><span class="st0">"#myId .myClass, table"</span><span class="br0">)</span></div></td></tr></tbody></table></div>
<p>Aquí estamos llegando a todas las tablas que se encuentran dentro de todos los elementos con clase “myClass”. A su vez estos elementos con clases “myClass” deben estar dentro de un elemento con id “myId”.</p>
<p>Nota: Los identificadores id deben ser únicos en cada documento.</p>
<h2>Ejemplos de selectores</h2>
<p>La gran variedad de selectores con sus modificadores permiten llegar hasta el último rincón de un documento HTML.</p>
<div class="codecolorer-container javascript blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/></div></td><td><div class="javascript codecolorer" style="white-space:nowrap">$<span class="br0">(</span><span class="st0">"#content"</span><span class="br0">)</span> toma el elemento con id <span class="st0">"content"</span><br/>
$<span class="br0">(</span><span class="st0">"li:first"</span><span class="br0">)</span> toma el primer <span class="kw1">item</span> li<br/>
$<span class="br0">(</span><span class="st0">"tr:odd"</span><span class="br0">)</span> toma las filas pares de una tabla<br/>
$<span class="br0">(</span><span class="st0">"a[target=_blank]"</span><span class="br0">)</span> toma todos los links cuyo target es <span class="st0">"_blank"</span><br/>
$<span class="br0">(</span><span class="st0">"form[id=^step]"</span><span class="br0">)</span> toma todos los formularios cuyo id empieza con <span class="st0">"step"</span></div></td></tr></tbody></table></div>
<h2>Ejemplos en vivo de selectores en jQuery</h2>
<p>Visita <a href="http://codylindley.com/jqueryselectors/">http://codylindley.com/jqueryselectors/</a></p>
<h2>Más sobre el método Factory de jQuery</h2>
<p>También podemos pasar a $() una función para ser ejecutada una vez que la página se haya cargado:</p>
<div class="codecolorer-container javascript blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/></div></td><td><div class="javascript codecolorer" style="white-space:nowrap">$<span class="br0">(</span><span class="kw2">function</span><span class="br0">(</span><span class="br0">)</span><span class="br0">{</span><br/>
    <span class="kw3">alert</span><span class="br0">(</span><span class="st0">"La página se ha cargado..."</span><span class="br0">)</span><span class="sy0">;</span><br/>
<span class="br0">}</span><span class="br0">)</span><span class="sy0">;</span></div></td></tr></tbody></table></div>
<p>Nota: Esto es esencialmente lo mismo que:</p>
<div class="codecolorer-container javascript blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/></div></td><td><div class="javascript codecolorer" style="white-space:nowrap">$<span class="br0">(</span>document<span class="br0">)</span>.<span class="me1">ready</span><span class="br0">(</span><span class="kw2">function</span><span class="br0">(</span><span class="br0">)</span><span class="br0">{</span><br/>
    <span class="kw3">alert</span><span class="br0">(</span><span class="st0">"La página se ha cargado..."</span><span class="br0">)</span><span class="sy0">;</span><br/>
<span class="br0">}</span><span class="br0">)</span><span class="sy0">;</span></div></td></tr></tbody></table></div>
<p>Esta útima forma es la más vista en Internet. Quizás porque explícitamente indica que se ejecutará cuando el DOM (Document Object Model) se haya cargado completamente –documento listo: $(document).ready(…)</p>
<p><h2>Posts relacionados:</h2><ol><li><a href="../2009-11-29-jquery-introduccion/index.html" rel="bookmark" title="Permanent Link: jQuery –Introducción">jQuery –Introducción</a></li></ol></p>
<p class="nk-meta">Publicado en nomikos.info · recuperado de <a href="https://web.archive.org/web/20100306015404/http://nomikos.info/2009/11/29/jquery-esencial-parte-1.html">Wayback Machine</a> (página archivada) · <a href="../../2009.html">más posts de 2009</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2009-11-29-tron/index.html">← Tron</a><a class="next" href="../2009-11-29-jquery-introduccion/index.html">jQuery –Introducción →</a></nav>
</div>
