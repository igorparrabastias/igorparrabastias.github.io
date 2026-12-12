---
title: "Función PHP para obtener IP del cliente."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a class="on" href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Jun</span><span class="d">2</span><span class="y">2010</span></div><h1 class="nk-title">Función PHP para obtener IP del cliente.<small>2 de junio de 2010 · nomikos.org</small></h1></div>
<div class="nk-story">
<p>Obtener la dirección IP del cliente sirve para muchas cosas, por ejemplo para guardarla en logs de acceso.</p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/></div></td><td><div class="php codecolorer"><span class="kw2">function</span> getIp<span class="br0">(</span><span class="br0">)</span><br/>
<span class="br0">{</span><br/>
  <span class="re0">$hostip</span> <span class="sy0">=</span> <span class="sy0">@</span><a href="http://www.php.net/gethostbyname"><span class="kw3">gethostbyname</span></a><span class="br0">(</span><span class="re0">$_SERVER</span><span class="br0">[</span><span class="st_h">'REMOTE_ADDR'</span><span class="br0">]</span><span class="br0">)</span><span class="sy0">;</span><br/>
  <span class="kw1">return</span> <a href="http://www.php.net/long2ip"><span class="kw3">long2ip</span></a><span class="br0">(</span><a href="http://www.php.net/ip2long"><span class="kw3">ip2long</span></a><span class="br0">(</span><span class="re0">$hostip</span><span class="br0">)</span><span class="br0">)</span><span class="sy0">;</span><br/>
<span class="br0">}</span></div></td></tr></tbody></table></div>
<p>Pero también es muy útil para realizar depuración remota:</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/>12<br/>13<br/>14<br/></div></td><td><div class="bash codecolorer"><span class="co0"># anotar mi IP</span><br/>
<span class="re1">$ip</span> = <span class="st_h">'xxx.xxx.xxx.xxx'</span>;<br/>
<br/>
<span class="co0"># si no estoy en localhost</span><br/>
<span class="kw1">if</span> <span class="br0">(</span><span class="re1">$_SERVER</span><span class="br0">[</span><span class="st_h">'REMOTE_ADDR'</span><span class="br0">]</span> <span class="sy0">!</span>= <span class="st_h">'127.0.0.1'</span><span class="br0">)</span><br/>
<span class="co0"># comparar con mi IP</span><br/>
<span class="kw1">if</span> <span class="br0">(</span><span class="re1">$this</span>-<span class="sy0">&gt;</span>getIp<span class="br0">(</span><span class="br0">)</span> <span class="sy0">!</span>= <span class="re1">$ip</span><span class="br0">)</span><br/>
<span class="br0">{</span><br/>
    <span class="co0"># si no coincide matar ejecucuón</span><br/>
    die<span class="br0">(</span><span class="st_h">'x_x morí en la línea '</span> . __line__ . <span class="st_h">' del archivo '</span> . __file__<span class="br0">)</span>;<br/>
 <br/>
    <span class="co0"># o más grácilmente</span><br/>
    <span class="kw3">return</span>;<br/>
<span class="br0">}</span></div></td></tr></tbody></table></div>
<p>Como obtener IP propia</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/>12<br/>13<br/>14<br/>15<br/>16<br/>17<br/>18<br/>19<br/>20<br/></div></td><td><div class="bash codecolorer"><span class="co0"># en linux </span><br/>
$ <span class="kw2">ifconfig</span> <br/>
eth1     Link encap:Ethernet  HWaddr e0:cb:4e:d4:e0:<span class="nu0">10</span>  <br/>
          <span class="co0"># aqui está</span><br/>
          inet addr:xxx.xxx.xxx.xxx  Bcast:190.100.123.255  Mask:x.x.x.x<br/>
          inet6 addr: xxxx::xxxx:xxxx:xxxx:xxxx<span class="sy0">/</span>xx Scope:Link<br/>
          UP BROADCAST RUNNING MULTICAST  MTU:<span class="nu0">1500</span>  Metric:<span class="nu0">1</span><br/>
          RX packets:<span class="nu0">809347</span> errors:<span class="nu0">0</span> dropped:<span class="nu0">0</span> overruns:<span class="nu0">0</span> frame:<span class="nu0">0</span><br/>
          TX packets:<span class="nu0">25086</span> errors:<span class="nu0">0</span> dropped:<span class="nu0">0</span> overruns:<span class="nu0">0</span> carrier:<span class="nu0">0</span><br/>
          collisions:<span class="nu0">0</span> txqueuelen:<span class="nu0">1000</span> <br/>
          RX bytes:<span class="nu0">75990540</span> <span class="br0">(</span><span class="nu0">75.9</span> MB<span class="br0">)</span>  TX bytes:<span class="nu0">2637607</span> <span class="br0">(</span><span class="nu0">2.6</span> MB<span class="br0">)</span><br/>
          Interrupt:<span class="nu0">27</span> Base address:0x2000 <br/>
lo        Link encap:Local Loopback  <br/>
          inet addr:127.0.0.1  Mask:255.0.0.0<br/>
          inet6 addr: ::<span class="nu0">1</span><span class="sy0">/</span><span class="nu0">128</span> Scope:Host<br/>
          UP LOOPBACK RUNNING  MTU:<span class="nu0">16436</span>  Metric:<span class="nu0">1</span><br/>
          RX packets:<span class="nu0">25</span> errors:<span class="nu0">0</span> dropped:<span class="nu0">0</span> overruns:<span class="nu0">0</span> frame:<span class="nu0">0</span><br/>
          TX packets:<span class="nu0">25</span> errors:<span class="nu0">0</span> dropped:<span class="nu0">0</span> overruns:<span class="nu0">0</span> carrier:<span class="nu0">0</span><br/>
          collisions:<span class="nu0">0</span> txqueuelen:<span class="nu0">0</span> <br/>
          RX bytes:<span class="nu0">2411</span> <span class="br0">(</span><span class="nu0">2.4</span> KB<span class="br0">)</span>  TX bytes:<span class="nu0">2411</span> <span class="br0">(</span><span class="nu0">2.4</span> KB<span class="br0">)</span></div></td></tr></tbody></table></div>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/></div></td><td><div class="bash codecolorer"><span class="co0"># En MS-Windows usar línea de comando</span><br/>
ipconfig<br/>
<br/>
<span class="co0"># O usar algún sitio web como</span><br/>
http:<span class="sy0">//</span>www.ip-adress.com<span class="sy0">/</span></div></td></tr></tbody></table></div>
<p>No related posts.</p>
<p class="nk-meta">Publicado en nomikos.org · recuperado de <a href="https://web.archive.org/web/20140702101319/http://nomikos.org/2010/06/funcion-php-para-obtener-ip-del-cliente/">Wayback Machine</a> (página archivada) · <a href="../../2010.html">más posts de 2010</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2010-06-00-podcast-indispensables-en-el-botiquin-de-primeros-auxilios-de-todo-programador/index.html">← Podcasts indispensables en el botiquín de primeros auxilios de todo programador.</a><a class="next" href="../2010-06-03-linux-humor-grafico/index.html">Linux - Humor gráfico. →</a></nav>
</div>
