---
title: "phpMyAdmin: autentificación en localhost y en sevidores en línea."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a class="on" href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Jul</span><span class="d">20</span><span class="y">2010</span></div><h1 class="nk-title">phpMyAdmin: autentificación en localhost y en sevidores en línea.<small>20 de julio de 2010 · nomikos.org</small></h1></div>
<div class="nk-story">
<p>Hay 4 tipos de autentificación en PMA de las cuales 2 son las más importantes: <em>config</em> y <em>cookie</em>:</p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/></div></td><td><div class="php codecolorer"><span class="co2"># en config.inc.php: valores posibles:<br/>
</span><span class="co2"># config, cookie, http, sigon<br/>
</span><span class="re0">$cfg</span><span class="br0">[</span><span class="st_h">'Servers'</span><span class="br0">]</span><span class="br0">[</span><span class="re0">$i</span><span class="br0">]</span><span class="br0">[</span><span class="st_h">'auth_type'</span><span class="br0">]</span> <span class="sy0">=</span> <span class="st_h">''</span><span class="sy0">;</span></div></td></tr></tbody></table></div>
<h2>config</h2>
<p>Es el más básico y sencillo. Ingresas los datos del usuario que puede acceder a la base de datos y su password, y te olvidas.</p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/></div></td><td><div class="php codecolorer"><span class="co2"># en config.inc.php<br/>
</span><span class="re0">$cfg</span><span class="br0">[</span><span class="st_h">'Servers'</span><span class="br0">]</span><span class="br0">[</span><span class="re0">$i</span><span class="br0">]</span><span class="br0">[</span><span class="st_h">'auth_type'</span><span class="br0">]</span> <span class="sy0">=</span> <span class="st_h">'config'</span><span class="sy0">;</span><br/>
<span class="re0">$cfg</span><span class="br0">[</span><span class="st_h">'Servers'</span><span class="br0">]</span><span class="br0">[</span><span class="re0">$i</span><span class="br0">]</span><span class="br0">[</span><span class="st_h">'user'</span><span class="br0">]</span> <span class="sy0">=</span> <span class="st_h">'usuario'</span><span class="sy0">;</span><br/>
<span class="re0">$cfg</span><span class="br0">[</span><span class="st_h">'Servers'</span><span class="br0">]</span><span class="br0">[</span><span class="re0">$i</span><span class="br0">]</span><span class="br0">[</span><span class="st_h">'pass'</span><span class="br0">]</span> <span class="sy0">=</span> <span class="st_h">'password_de_usuario'</span><span class="sy0">;</span></div></td></tr></tbody></table></div>
<p>En esta forma puedes acceder a PMA, y por consiguiente a las bases de datos configuradas en él, directamente, sin tener que dar datos de usuario y password cada vez. Este usuario debiera tener suficientes privilegios como para poder crear bases de datos y manipular sus tablas: crear, borrar, etc.</p>
<p>Si te complicas demasiado ponle el usuario <em>root</em> y su password (me refiero al root de mysql, no de tu sistema operativo). Obviamente este consejo es para un ambiente de desarrollo en localhost y en que no manejas cuentas bancarias. Si metes la pata argüiré demencia temporal.</p>
<blockquote><p>Fíjate que PMA puede usarse con varios servidores y que los enumera usando el array $cfg['Servers'].</p></blockquote>
<p>Este método puede usarse sin problemas en localhost, aunque se recomienda que tu computador este tras una firewall. Lo cual es una práctica recomendable en general.</p>
<h2>cookie</h2>
<p>Este es el método más usado, especialmente en servidores en línea porque permite ingresar a varios usuarios remotos y provee seguridad a través de un desafío de autentificación vía password. Debes ingresar los siguientes datos:</p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/></div></td><td><div class="php codecolorer"><span class="co2"># en config.inc.php<br/>
</span><span class="re0">$cfg</span><span class="br0">[</span><span class="st_h">'Servers'</span><span class="br0">]</span><span class="br0">[</span><span class="re0">$i</span><span class="br0">]</span><span class="br0">[</span><span class="st_h">'auth_type'</span><span class="br0">]</span> <span class="sy0">=</span> <span class="st_h">'cookie'</span><span class="sy0">;</span><br/>
<span class="re0">$cfg</span><span class="br0">[</span><span class="st_h">'Servers'</span><span class="br0">]</span><span class="br0">[</span><span class="re0">$i</span><span class="br0">]</span><span class="br0">[</span><span class="st_h">'user'</span><span class="br0">]</span> <span class="sy0">=</span> <span class="st_h">''</span><span class="sy0">;</span> <span class="co1">// deja vacío</span><br/>
<span class="re0">$cfg</span><span class="br0">[</span><span class="st_h">'Servers'</span><span class="br0">]</span><span class="br0">[</span><span class="re0">$i</span><span class="br0">]</span><span class="br0">[</span><span class="st_h">'pass'</span><span class="br0">]</span> <span class="sy0">=</span> <span class="st_h">''</span><span class="sy0">;</span> <span class="co1">// deja vacío</span><br/>
<br/>
<span class="co2"># ingresa una frase secreta para poder encriptar passwords<br/>
</span><span class="re0">$cfg</span><span class="br0">[</span><span class="st_h">'blowfish_secret'</span><span class="br0">]</span> <span class="sy0">=</span> <span class="st_h">'parle ocaso detum cko ares tobo'</span><span class="sy0">;</span><br/>
<br/>
<span class="co2"># duración de la cookie<br/>
</span><span class="re0">$cfg</span><span class="br0">[</span><span class="st_h">'LoginCookieValidity'</span><span class="br0">]</span> <span class="sy0">=</span> <span class="nu0">1800</span><span class="sy0">;</span></div></td></tr></tbody></table></div>
<li>blowfish_secret: Cualquier frase, con o sin sentido sirve, no es necesario recordarla, solo se usa internamente.</li>
<p>Ahora se te pedirá identificarte cada vez que quieras usar PMA:</p>
<p><a href="img/df5c7f6ef0.png"><img alt="" class="aligncenter size-full wp-image-1697" height="364" loading="lazy" src="img/df5c7f6ef0.png" title="phpmyadmin-login" width="404"/></a></p>
<h2>LoginCookieValidity</h2>
<p>Este dato es importante. Generalmente cuando se esta desarrollando localmente sólo se usa PMA de vez en cuando, por lo que pasados 1800 segundos (media hora) sin usar te vuelve a pedir autentificación.<br/>
Una putada si me permites la expresión. Bueno, este valor puedes ampliarlo cuanto quieras. Pero ten en cuenta que no puede superar al valor <em>session.gc_maxlifetime</em> definido en <em>php.ini</em> o no logrará el efecto esperado.</p>
<p>Luego, debes editar estos dos valores al unisono.</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/></div></td><td><div class="bash codecolorer"><span class="co0"># en config.inc.php</span><br/>
<span class="re1">$cfg</span><span class="br0">[</span><span class="st_h">'LoginCookieValidity'</span><span class="br0">]</span> = <span class="nu0">36000</span>; <span class="sy0">//</span> <span class="nu0">10</span> horas<br/>
<br/>
<span class="co0"># en php.ini</span><br/>
; After this number of seconds, stored data will be seen <span class="kw2">as</span> <span class="st_h">'garbage'</span> and<br/>
; cleaned up by the garbage collection process.<br/>
session.gc_maxlifetime = <span class="nu0">36000</span> <span class="sy0">//</span> <span class="nu0">10</span> horas</div></td></tr></tbody></table></div>
<p>PMA muy servicialmente te advierte de esto:</p>
<blockquote><p>Your PHP parameter session.gc_maxlifetime is lower that cookie validity configured in phpMyAdmin, because of this, your login will expire sooner than configured in phpMyAdmin.</p></blockquote>
<p>Esta de moda no hacerme ningún comentario así que sin más que añadir, chaolin no +.</p>
<p>No related posts.</p>
<p class="nk-meta">Publicado en nomikos.org · recuperado de <a href="https://web.archive.org/web/20140701233836/http://nomikos.org/2010/07/phpmyadmin-autentificacion-en-localhost-y-en-sevidores-en-linea/">Wayback Machine</a> (página archivada) · <a href="../../2010.html">más posts de 2010</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2010-07-12-codeigniter-como-acceder-a-valores-en-el-archivo-de-configuracion/index.html">← Codeigniter - Cómo acceder a valores en el archivo de configuración.</a><a class="next" href="../2010-07-27-permiso-aqui-viene-yoshinori-sunahara/index.html">…permiso… aqui viene Yoshinori Sunahara… →</a></nav>
</div>
