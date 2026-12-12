---
title: "Trackbacks, qué, cómo y porqué"
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a class="on" href="../../2009.html">2009</a><a href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Mar</span><span class="d">9</span><span class="y">2009</span></div><h1 class="nk-title">Trackbacks, qué, cómo y porqué<small>9 de marzo de 2009 · nomikos.info</small></h1></div>
<div class="nk-story">
<div class="photodropper"><a href="http://www.flickr.com/photos/35378394@N03/3280622749/" target="_blank" title="Internet's universe..."><img alt="Internet's universe..." border="0" loading="lazy" src="img/f9ab6d085b.jpg"/></a><br/><small><a href="http://creativecommons.org/licenses/by-nc-nd/2.0/" target="_blank" title="Attribution-NonCommercial-NoDerivs License"></a> <a href="http://www.photodropper.com/photos/" target="_blank">photo</a> credit: <a href="http://www.flickr.com/photos/35378394@N03/3280622749/" target="_blank" title="CLUC">CLUC</a></small></div>
<p><strong>1.- Introducción</strong></p>
<p>Aun cuando existen casi desde los inicios de los blogs casi ningún blogger sabe lo que es ni para que sirve ni como se usa. Si buscas información sobre él la mayoría son artículos nebulosos refiriéndose a la definición en wikipedia:</p>
<div style="clear:both"></div>
<blockquote><p>… se trata de un enlace inverso que permite conocer qué enlaces apuntan hacia un determinado post; de ese modo avisa a otro blog que se está citando uno de sus posts …</p></blockquote>
<p>Qué? Recuerdo que cuando leí esa definición no me quedo nada claro el concepto. Quería implementarlo en METASITIO y no encontré ninguna explicación satisfactoria ni siquiera en inglés.</p>
<p>Bueno, ahora lo entiendo muy bien y no sé como puede costar tanto explicarlo. Aunque, logré entenderlo una vez que leí y modífiqué un script en PHP que lo implementaba. Ahora. si me lo preguntaran, diría esto:<span id="more-195"></span></p>
<p><strong>2.- Porqué usar trackbacks: Situación a la que los trackbacks dan solución</strong></p>
<p>Si tienes un blog, seguramente te gusta es escribir en el, ¿verdad? Entonces, que pasa cuando en la blogosfera encuentras un tema interesante al cual quieres adherir tu opinión.</p>
<blockquote><p>i) Puedes hacerlo en tu blog incluyendo un link al artículo o post en cuestión. En este caso el autor referenciado no sabrá nada de los que has dicho sobre su escrito.</p>
<p>ii) También, puedes agregar un comentario en su blog, en cuyo caso nada quedará registrado en el tuyo.
</p></blockquote>
<p>¿Que hacer?¿No sería fantástico aunar ambas posibilidades? es decir, ¿poder registrar tu comentario en ambos blogs a la vez?</p>
<p><strong>3.- Qué es el trackback</strong></p>
<p>El trackback es la implementación computacional en determinado sistema de publicación en línea (como son los blogs) de una sencilla idea que te permite lograr este objetivo. ¿Qué objetivo? Dejar tu comentario en dos partes a la vez. En tu propio blog y en el blog que contiene el artículo que comentas.</p>
<p><strong>4.- Cómo funciona</strong></p>
<p>Simplemente, al momento de grabar el comentario en tu blog, se envía un extracto de él junto con su permalink al otro blog.</p>
<li> En tu blog quedará como un artículo o post normal.
<li> En el otro blog quedará como un comentario.<br/>
<blockquote><p>Se le llama <em>url del trackback</em> a una dirección web especial indicada al pie del post que quieres comentar. El sistema de destino, si ha ofrecido <em>este url de trackback</em>, debe entonces también poder procesar estos datos (extracto y permalink).
</p></blockquote>
<p>Básicamente, los almacenará de alguna forma (en una base de datos, archivo, etc.) junto con el identificador del post comentado. Luego, cuando deba listar o mostrar sus artículos, buscará en la lista de datos de trackbacks recibidos y al igual como lo haría con los comentarios normales, hechos localmente en él, listará también estos extractos junto son sus permalinks apuntando cada uno al blog de quien hizo los comentarios (que ahora, así entendiéndolo, podemos llamar comentarios remotos).</p>
<p><strong>5.- Con dibujos:</strong></p>
<p>Aquí tienes un sencillo diagrama que representa muy bien el proceso explicado anteriormente.</p>
<p><a href="https://web.archive.org/web/2014/http://nomikos.info/wp-content/uploads/2009/03/10025.gif"><em class="nk-missing">[imagen no recuperada: 10025.gif]</em></a></p>
<p>De esta manera todos ganamos. Ambos blogs han sumado nueva información y además se han entrelazado mutuamente con hipervínculos.</p>
<p>Si te gusta este artículo coméntalo en tu blog usando el trackback que aparece al pie de él.</p>
<p><strong>6.- El problema del spam</strong></p>
<p>Si ya es problemático recibir mensajes indeseados por medio de tu dirección de correo electrónico, ¿Vas ahora a aceptar que manchen la cuidada presentación de tu blog con cualquier tipo de comentarios y de quién sabe quién? Por supuesto que no.<br/>
La solución comúnmente establecida para este problema es  usar la misma política que para los comentarios normales (hechos localmente) que seguramente será: mantenerlos ocultos hasta que puedan ser  revisados o usar algún plugin antispam que ofrezca tu sistema.</p>
<p><strong>7.- Especificación oficial</strong></p>
<p>De los autores de la idea <em>Six Apart</em>, y tambien  creadores del sistema de blogs  <em>Movable Type</em> aqui tienes la <a href="http://www.sixapart.com/pronet/docs/trackback_spec">especificación oficial de trackbacks</a>.</p>
<p><strong>8.- Uso del trackback en tu blog</strong></p>
<p>A continuación hay dos screenshots que muestran los dos pasos que debes seguir para usar el trackback de un post determinado. En este caso basados en wordpress pero será similar en cualquier sistema que los haya implementado.</p>
<p><em>i.- Busca y copia el url del trackback que se encuentra al final del post que quieres comentar. Si no aparece en la página principal del blog, haz click sobre el título del post para ir a su página específica. Aquí copiamos con “Copy Link Location” pero este texto puede variar entre distintos navegadores.</em></p>
<p><a href="https://web.archive.org/web/2014/http://nomikos.info/wp-content/uploads/2009/03/screenshot-9.png"><em class="nk-missing">[imagen no recuperada: screenshot-9.png]</em></a></p>
<p><em>ii.- Pega el trackback que haz copiado al comentario que haces en tu blog. En este caso, en la sección “Send Trackbacks” de Add/Edit Post de wordpress 7.1</em></p>
<p><a href="https://web.archive.org/web/2014/http://nomikos.info/wp-content/uploads/2009/03/screenshot-4.png"><em class="nk-missing">[imagen no recuperada: screenshot-4.png]</em></a></p>
<p class="akst_link">
</p>
</li></li>
<p class="nk-meta">Publicado en nomikos.info · recuperado de <a href="https://web.archive.org/web/20090709133548/http://nomikos.info/2009/03/09/que-es-el-trackback.html">Wayback Machine</a> (página archivada) · <a href="../../2009.html">más posts de 2009</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2009-03-04-la-ultima-pregunta-isaac-asimov/index.html">← LA ULTIMA PREGUNTA – Isaac Asimov</a><a class="next" href="../2009-04-28-uso-de-su-y-sudo-para-simular-al-usuario-root/index.html">Uso de su y sudo para simular al usuario root →</a></nav>
</div>
