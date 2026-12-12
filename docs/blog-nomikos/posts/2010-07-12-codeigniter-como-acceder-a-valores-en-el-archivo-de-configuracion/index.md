---
title: "Codeigniter - Cómo acceder a valores en el archivo de configuración."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a class="on" href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Jul</span><span class="d">12</span><span class="y">2010</span></div><h1 class="nk-title">Codeigniter - Cómo acceder a valores en el archivo de configuración.<small>12 de julio de 2010 · nomikos.org</small></h1></div>
<div class="nk-story">
<p>Puedes acceder a todos los valores definidos en archivos de configuración con el siguiente estamento:</p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="php codecolorer"><span class="re0">$this</span><span class="sy0">-&gt;</span><span class="me1">config</span><span class="sy0">-&gt;</span><span class="me1">item</span><span class="br0">(</span><span class="st_h">'valor'</span><span class="br0">)</span></div></td></tr></tbody></table></div>
<p>Generalmente se encuentran en archivos en <em>system/application/config/</em> de la forma:</p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="php codecolorer"><span class="re0">$config</span><span class="br0">[</span><span class="st_h">'nombre_valor'</span><span class="br0">]</span> <span class="sy0">=</span> <span class="st_h">'valor'</span><span class="sy0">;</span></div></td></tr></tbody></table></div>
<p>Y no sólo de config.php si no de cualquier otro archivo ubicado en este directorio con definiciones:</p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="php codecolorer"><span class="re0">$config</span><span class="br0">[</span><span class="st_h">'nombre_valor'</span><span class="br0">]</span><span class="sy0">.</span></div></td></tr></tbody></table></div>
<p>Por ejemplo, en la libreria DX_auth:</p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="php codecolorer"><span class="re0">$config</span><span class="br0">[</span><span class="st_h">'DX_users_table'</span><span class="br0">]</span> <span class="sy0">=</span> <span class="st_h">'users'</span><span class="sy0">;</span></div></td></tr></tbody></table></div>
<p>Luego, en general:</p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/></div></td><td><div class="php codecolorer"><span class="co2"># desde dentro de un controlador<br/>
</span><span class="re0">$language</span> <span class="sy0">=</span> <span class="re0">$this</span><span class="sy0">-&gt;</span><span class="me1">config</span><span class="sy0">-&gt;</span><span class="me1">item</span><span class="br0">(</span><span class="st_h">'language'</span><span class="br0">)</span><br/>
<br/>
<span class="co2"># desde dentro de una librería<br/>
</span><span class="co2"># si has definido $CI =&amp; get_instance(); como es usual<br/>
</span><span class="re0">$language</span> <span class="sy0">=</span> <span class="re0">$CI</span><span class="sy0">-&gt;</span><span class="me1">config</span><span class="sy0">-&gt;</span><span class="me1">item</span><span class="br0">(</span><span class="st_h">'language'</span><span class="br0">)</span></div></td></tr></tbody></table></div>
<p>Hay dos funciones especiales para obtener las dos siguientes importantes direcciones.</p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/></div></td><td><div class="php codecolorer"><span class="re0">$this</span><span class="sy0">-&gt;</span><span class="me1">config</span><span class="sy0">-&gt;</span><span class="me1">site_url</span><span class="br0">(</span><span class="br0">)</span><span class="sy0">;</span><br/>
<span class="re0">$this</span><span class="sy0">-&gt;</span><span class="me1">config</span><span class="sy0">-&gt;</span><span class="me1">system_url</span><span class="br0">(</span><span class="br0">)</span><span class="sy0">;</span></div></td></tr></tbody></table></div>
<p>No related posts.</p>
<p class="nk-meta">Publicado en nomikos.org · recuperado de <a href="https://web.archive.org/web/20140702010144/http://nomikos.org/2010/07/codeigniter-como-acceder-a-valores-en-el-archivo-de-configuracion/">Wayback Machine</a> (página archivada) · <a href="../../2010.html">más posts de 2010</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2010-07-00-un-punto-azul-palido-por-carl-sagan/index.html">← Un punto azul pálido - por Carl Sagan.</a><a class="next" href="../2010-07-20-phpmyadmin-autentificacion-en-localhost-y-en-sevidores-en-linea/index.html">phpMyAdmin: autentificación en localhost y en sevidores en línea. →</a></nav>
</div>
