---
title: "MOC – music on console. Edición de playlist."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a class="on" href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">May</span><span class="d">31</span><span class="y">2010</span></div><h1 class="nk-title">MOC – music on console. Edición de playlist.<small>31 de mayo de 2010 · nomikos.org</small></h1></div>
<div class="nk-story">
<p>PHP tiene una sintaxis basada en C. Así que si sabes PHP no debiera costarte mucho leer código C estructurado (C++es orientado a objetos y es muy diferente) Así que estudiando el <a href="http://moc.sourcearchive.com/documentation/2.5.0~alpha4plus-psvn20091009/playlist__file_8c-source.html" target="_blank">playlist_file.c</a> sabemos como <em>moc</em> lee y escribe sus playlists en formato m3u.</p>
<div class="codecolorer-container cpp blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/>12<br/>13<br/>14<br/>15<br/>16<br/>17<br/>18<br/>19<br/>20<br/>21<br/>22<br/>23<br/>24<br/>25<br/>26<br/>27<br/>28<br/>29<br/>30<br/>31<br/>32<br/>33<br/>34<br/>35<br/>36<br/>37<br/>38<br/>39<br/>40<br/>41<br/>42<br/>43<br/>44<br/>45<br/>46<br/>47<br/>48<br/>49<br/>50<br/>51<br/>52<br/>53<br/>54<br/>55<br/>56<br/>57<br/>58<br/>59<br/>60<br/>61<br/>62<br/>63<br/>64<br/>65<br/>66<br/>67<br/>68<br/>69<br/>70<br/>71<br/>72<br/>73<br/>74<br/>75<br/>76<br/>77<br/>78<br/>79<br/></div></td><td><div class="cpp codecolorer">...<br/>
<span class="coMULTI">/* Save plist in m3u format. Strip pathes by strip_path bytes.<br/>
 * If save_serial is not 0, the playlist serial is saved in a<br/>
 * comment. */</span><br/>
<span class="kw4">static</span> <span class="kw4">int</span> plist_save_m3u <span class="br0">(</span><span class="kw4">struct</span> plist <span class="sy2">*</span>plist,<br/>
                           <span class="kw4">const</span> <span class="kw4">char</span> <span class="sy2">*</span>fname,<br/>
                           <span class="kw4">const</span> <span class="kw4">int</span> strip_path,<br/>
                           <span class="kw4">const</span> <span class="kw4">int</span> save_serial<span class="br0">)</span><br/>
<span class="br0">{</span><br/>
   <span class="kw4">FILE</span> <span class="sy2">*</span>file<span class="sy4">;</span><br/>
   <span class="kw4">int</span> i<span class="sy4">;</span><br/>
<br/>
   debug <span class="br0">(</span><span class="st0">"Saving playlist to '%s'"</span>, fname<span class="br0">)</span><span class="sy4">;</span><br/>
<br/>
   <span class="kw1">if</span> <span class="br0">(</span><span class="sy3">!</span><span class="br0">(</span>file <span class="sy1">=</span> <span class="kw3">fopen</span><span class="br0">(</span>fname, <span class="st0">"w"</span><span class="br0">)</span><span class="br0">)</span><span class="br0">)</span> <span class="br0">{</span><br/>
      error <span class="br0">(</span><span class="st0">"Can't save playlist: %s"</span>, <span class="kw3">strerror</span><span class="br0">(</span><span class="kw2">errno</span><span class="br0">)</span><span class="br0">)</span><span class="sy4">;</span><br/>
      <span class="kw1">return</span> <span class="nu0">0</span><span class="sy4">;</span><br/>
   <span class="br0">}</span><br/>
<br/>
   <span class="kw1">if</span> <span class="br0">(</span>flock<span class="br0">(</span>fileno<span class="br0">(</span>file<span class="br0">)</span>, LOCK_EX<span class="br0">)</span> <span class="sy1">==</span> <span class="sy2">-</span><span class="nu0">1</span><span class="br0">)</span><br/>
      logit <span class="br0">(</span><span class="st0">"Can't flock() the playlist file: %s"</span>, <span class="kw3">strerror</span><span class="br0">(</span><span class="kw2">errno</span><span class="br0">)</span><span class="br0">)</span><span class="sy4">;</span><br/>
<br/>
   <span class="kw1">if</span> <span class="br0">(</span><span class="kw3">fprintf</span><span class="br0">(</span>file, <span class="st0">"#EXTM3Urn"</span><span class="br0">)</span> <span class="sy1">&lt;</span> <span class="nu0">0</span><span class="br0">)</span> <span class="br0">{</span><br/>
      error <span class="br0">(</span><span class="st0">"Error writing playlist: %s"</span>, <span class="kw3">strerror</span><span class="br0">(</span><span class="kw2">errno</span><span class="br0">)</span><span class="br0">)</span><span class="sy4">;</span><br/>
      <span class="kw3">fclose</span> <span class="br0">(</span>file<span class="br0">)</span><span class="sy4">;</span><br/>
      <span class="kw1">return</span> <span class="nu0">0</span><span class="sy4">;</span><br/>
   <span class="br0">}</span><br/>
<br/>
   <span class="kw1">if</span> <span class="br0">(</span>save_serial <span class="sy3">&amp;&amp;</span> <span class="kw3">fprintf</span><span class="br0">(</span>file, <span class="st0">"#MOCSERIAL: %drn"</span>,<br/>
            plist_get_serial<span class="br0">(</span>plist<span class="br0">)</span><span class="br0">)</span> <span class="sy1">&lt;</span> <span class="nu0">0</span><span class="br0">)</span> <span class="br0">{</span><br/>
      error <span class="br0">(</span><span class="st0">"Error writing playlist: %s"</span>, <span class="kw3">strerror</span><span class="br0">(</span><span class="kw2">errno</span><span class="br0">)</span><span class="br0">)</span><span class="sy4">;</span><br/>
      <span class="kw3">fclose</span> <span class="br0">(</span>file<span class="br0">)</span><span class="sy4">;</span><br/>
      <span class="kw1">return</span> <span class="nu0">0</span><span class="sy4">;</span><br/>
   <span class="br0">}</span><br/>
<br/>
   <span class="kw1">for</span> <span class="br0">(</span>i <span class="sy1">=</span> <span class="nu0">0</span><span class="sy4">;</span> i <span class="sy1">&lt;</span> plist<span class="sy2">-</span><span class="sy1">&gt;</span>num<span class="sy4">;</span> i<span class="sy2">++</span><span class="br0">)</span><br/>
      <span class="kw1">if</span> <span class="br0">(</span><span class="sy3">!</span>plist_deleted<span class="br0">(</span>plist, i<span class="br0">)</span><span class="br0">)</span> <span class="br0">{</span><br/>
         <span class="kw4">int</span> ret<span class="sy4">;</span><br/>
<br/>
         <span class="coMULTI">/* EXTM3U */</span><br/>
         <span class="kw1">if</span> <span class="br0">(</span>plist<span class="sy2">-</span><span class="sy1">&gt;</span>items<span class="br0">[</span>i<span class="br0">]</span>.<span class="me1">tags</span><span class="br0">)</span><br/>
            ret <span class="sy1">=</span> <span class="kw3">fprintf</span> <span class="br0">(</span>file, <span class="st0">"#EXTINF:%d,%srn"</span>,<br/>
                  plist<span class="sy2">-</span><span class="sy1">&gt;</span>items<span class="br0">[</span>i<span class="br0">]</span>.<span class="me1">tags</span><span class="sy2">-</span><span class="sy1">&gt;</span><span class="kw3">time</span>,<br/>
                  plist<span class="sy2">-</span><span class="sy1">&gt;</span>items<span class="br0">[</span>i<span class="br0">]</span>.<span class="me1">title_tags</span> <span class="sy4">?</span><br/>
                  plist<span class="sy2">-</span><span class="sy1">&gt;</span>items<span class="br0">[</span>i<span class="br0">]</span>.<span class="me1">title_tags</span><br/>
                  <span class="sy4">:</span> plist<span class="sy2">-</span><span class="sy1">&gt;</span>items<span class="br0">[</span>i<span class="br0">]</span>.<span class="me1">title_file</span><span class="br0">)</span><span class="sy4">;</span><br/>
         <span class="kw1">else</span><br/>
            ret <span class="sy1">=</span> <span class="kw3">fprintf</span> <span class="br0">(</span>file, <span class="st0">"#EXTINF:%d,%srn"</span>, <span class="nu0">0</span>,<br/>
                  plist<span class="sy2">-</span><span class="sy1">&gt;</span>items<span class="br0">[</span>i<span class="br0">]</span>.<span class="me1">title_file</span><span class="br0">)</span><span class="sy4">;</span><br/>
<br/>
         <span class="kw1">if</span> <span class="br0">(</span>ret <span class="sy1">&lt;</span> <span class="nu0">0</span><span class="br0">)</span> <span class="br0">{</span><br/>
            error <span class="br0">(</span><span class="st0">"Error writing playlist: %s"</span>,<br/>
                  <span class="kw3">strerror</span><span class="br0">(</span><span class="kw2">errno</span><span class="br0">)</span><span class="br0">)</span><span class="sy4">;</span><br/>
            <span class="kw3">fclose</span> <span class="br0">(</span>file<span class="br0">)</span><span class="sy4">;</span><br/>
            <span class="kw1">return</span> <span class="nu0">0</span><span class="sy4">;</span><br/>
         <span class="br0">}</span><br/>
<br/>
         <span class="coMULTI">/* file */</span><br/>
         <span class="kw1">if</span> <span class="br0">(</span><span class="kw3">fprintf</span><span class="br0">(</span>file, <span class="st0">"%srn"</span>, plist<span class="sy2">-</span><span class="sy1">&gt;</span>items<span class="br0">[</span>i<span class="br0">]</span>.<span class="me1">file</span><br/>
                  <span class="sy2">+</span> strip_path<span class="br0">)</span> <span class="sy1">&lt;</span> <span class="nu0">0</span><span class="br0">)</span> <span class="br0">{</span><br/>
            error <span class="br0">(</span><span class="st0">"Error writing playlist: %s"</span>,<br/>
                  <span class="kw3">strerror</span><span class="br0">(</span><span class="kw2">errno</span><span class="br0">)</span><span class="br0">)</span><span class="sy4">;</span><br/>
            <span class="kw3">fclose</span> <span class="br0">(</span>file<span class="br0">)</span><span class="sy4">;</span><br/>
            <span class="kw1">return</span> <span class="nu0">0</span><span class="sy4">;</span><br/>
         <span class="br0">}</span><br/>
      <span class="br0">}</span><br/>
<br/>
   <span class="kw1">if</span> <span class="br0">(</span>flock<span class="br0">(</span>fileno<span class="br0">(</span>file<span class="br0">)</span>, LOCK_UN<span class="br0">)</span> <span class="sy1">==</span> <span class="sy2">-</span><span class="nu0">1</span><span class="br0">)</span><br/>
      logit <span class="br0">(</span><span class="st0">"Can't flock() (unlock) the playlist file: %s"</span>,<br/>
            <span class="kw3">strerror</span><span class="br0">(</span><span class="kw2">errno</span><span class="br0">)</span><span class="br0">)</span><span class="sy4">;</span><br/>
<br/>
   <span class="kw1">if</span> <span class="br0">(</span><span class="kw3">fclose</span><span class="br0">(</span>file<span class="br0">)</span><span class="br0">)</span> <span class="br0">{</span><br/>
      error <span class="br0">(</span><span class="st0">"Error writing playlist: %s"</span>, <span class="kw3">strerror</span><span class="br0">(</span><span class="kw2">errno</span><span class="br0">)</span><span class="br0">)</span><span class="sy4">;</span><br/>
      <span class="kw1">return</span> <span class="nu0">0</span><span class="sy4">;</span><br/>
   <span class="br0">}</span><br/>
<br/>
   <span class="kw1">return</span> <span class="nu0">1</span><span class="sy4">;</span><br/>
<span class="br0">}</span><br/>
...</div></td></tr></tbody></table></div>
<p>Básicamente:</p>
<div class="codecolorer-container cpp blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/></div></td><td><div class="cpp codecolorer"><span class="co2"># La línea 42 escribe duración (radios online: -1) y título:</span><br/>
<span class="kw3">fprintf</span> <span class="br0">(</span>file, <span class="st0">"#EXTINF: %d, %s"</span>, <span class="kw3">time</span>, tags <span class="sy4">?</span> tags <span class="sy4">:</span> title<span class="br0">)</span><span class="sy4">;</span><br/>
<span class="co2"># La línea 59 escribe nombre archivo</span><br/>
<span class="kw3">fprintf</span> <span class="br0">(</span>file, <span class="st0">"%s"</span>, file<span class="br0">)</span><span class="sy4">;</span></div></td></tr></tbody></table></div>
<p>Ejemplo:<br/>
archivo: ~/.moc/playlist.m3u</p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><div class="php codecolorer"><span class="co4">/**<br/>
<br/>
#EXTM3U<br/>
#MOCSERIAL: 512<br/>
#EXTINF:-1,Groove Salad (Soma FM)<br/>
http://streamer-mtc-aa01.somafm.com:80/stream/1018<br/>
#EXTINF:258,Groove Armada - groove is on (Love Box)<br/>
/home/nomikos/Music/Groove Armada - Love Box/groove_is_on.mp3<br/>
<br/>
**/</span></div></div>
<p><a href="img/dbce5b7e10.png"><img alt="" class="aligncenter size-full wp-image-1193" height="313" loading="lazy" src="img/dbce5b7e10.png" title="moc playlist" width="584"/></a></p>
<p>No related posts.</p>
<p class="nk-meta">Publicado en nomikos.org · recuperado de <a href="https://web.archive.org/web/20140702192742/http://nomikos.org/2010/05/moc-music-on-console-edicion-de-playlist/">Wayback Machine</a> (página archivada) · <a href="../../2010.html">más posts de 2010</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2010-05-31-moc-music-on-console-error-debido-al-volumen-alto/index.html">← MOC - music on console. Error debido al volumen alto.</a><a class="next" href="../2010-05-31-php-la-funcion-explode-es-sensible-a-mayusculas-y-minusculas/index.html">PHP: La función explode es sensible a mayúsculas y minúsculas!!! →</a></nav>
</div>
