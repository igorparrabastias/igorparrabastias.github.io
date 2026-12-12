---
title: "$_SERVER['HTTP_REFERER'] null. Solución."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a class="on" href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Jul</span><span class="d">29</span><span class="y">2010</span></div><h1 class="nk-title">$_SERVER['HTTP_REFERER'] null. Solución.<small>29 de julio de 2010 · nomikos.org</small></h1></div>
<div class="nk-story">
<p>Iba a tirar una talla, pero no hay tiempo. Muchos programas basados en web usan HTTP_REFERER que en PHP se encuentra en la variable superglobal $_SERVER['HTTP_REFERER']. Esta variable entrega la dirección de la página inmediatamente anterior a la actual. Se usa principalmente para saber desde donde se ha llegado (obvio, que imbécil   y con este wn tengo quer vivir!)</p>
<p>A veces esta variable es nula, principalmente cuando se escribe directamente la dirección en el navegador o se usa un bookmark, etc. A veces también es nula cuando el navegador la bloquea (o un firewall u otro programa) así que se se sabe que no es confiable. Lo dice el mismo manual de PHP.</p>
<p>Cuando estas modificando un sitio en producción de un cliente y de pronto algún formulario deja de funcionar tu cara puede ponerse blanca y tu monitor cubrirse con un repentino emesis, cachai?.</p>
<p>Asegúrate de que tu navegador está enviando este dato. En el bueno de Firefox lo haces así:</p>
<div class="codecolorer-container text blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/></div></td><td><div class="text codecolorer"># En la entrada de direcciones escribes about:config<br/>
# busca el valor network.http.sendRefererHeader<br/>
# ponlo a su valor por defecto que es 2</div></td></tr></tbody></table></div>
<p><a href="img/ae0c2946fb.png"><img alt="" class="aligncenter size-full wp-image-1727" height="481" loading="lazy" src="img/ae0c2946fb.png" title="http_referrer" width="630"/></a></p>
<p>Este dato se supone disponible siempre que se envía un formulario, ya sea con GET o POST. Pero es mejor prescindir de él si estas codificando tú. Como a veces debes meter mano en programas de terceros puedes encontrártelo. Y si tu navegador estás bloqueando el envío de este dato puedes, ya sabes, terminar limpiando tu monitor con una escobilla. Lo que quiero decir es que este es un efecto local que depende de tu ambiente de desarrollo, el navegador en este caso. No necesariamente va a significar un problema para otros usuarios. Pero sigue siendo un problema en potencia. Si depende de ti no uses esta variable.</p>
<p>No related posts.</p>
<p class="nk-meta">Publicado en nomikos.org · recuperado de <a href="https://web.archive.org/web/20140702014326/http://nomikos.org/2010/07/_serverhttp_referer-null-solucion/">Wayback Machine</a> (página archivada) · <a href="../../2010.html">más posts de 2010</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2010-07-27-permiso-aqui-viene-yoshinori-sunahara/index.html">← …permiso… aqui viene Yoshinori Sunahara…</a><a class="next" href="../2010-07-31-netbeans-ide-actualizacion-remota-de-archivos-via-ftpsftp/index.html">Netbeans IDE - Actualización remota de archivos vía FTP/SFTP. →</a></nav>
</div>
