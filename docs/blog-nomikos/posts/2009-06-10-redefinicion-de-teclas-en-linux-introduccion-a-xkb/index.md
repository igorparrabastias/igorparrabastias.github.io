---
title: "Redefinición de teclas en linux – Introducción a XKB"
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a class="on" href="../../2009.html">2009</a><a href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Jun</span><span class="d">10</span><span class="y">2009</span></div><h1 class="nk-title">Redefinición de teclas en linux – Introducción a XKB<small>10 de junio de 2009 · nomikos.info</small></h1></div>
<div class="nk-story">
<div class="photodropper"><a href="http://www.flickr.com/photos/26298752@N04/3516011285/" target="_blank" title="New Dell Studio 1555"><img alt="New Dell Studio 1555" border="0" loading="lazy" src="img/84fe93bac6.jpg"/></a><br/><small><a href="http://creativecommons.org/licenses/by-nc-nd/2.0/" target="_blank" title="Attribution-NonCommercial-NoDerivs License"></a> <a href="http://www.photodropper.com/photos/" target="_blank">photo</a> credit: <a href="http://www.flickr.com/photos/26298752@N04/3516011285/" target="_blank" title="Reigh Sierra">Reigh Sierra</a></small></div>
<p>En un comienzo sólo quería contarles de un hack muy sencillo que encontré en un libro de trucos <a href="http://www.slideshare.net/honeytech/100-linux-tips-tricks" target="_blank">100 Linux tips &amp; Tricks</a> que nos permite darle uso a esas teclas con el símbolo de MS-windows de nuestros teclados y que en linux generalmente no usamos.</p>
<p>También ya alguna vez habia intentado redefinir alguna tecla para acceder más rapidamente al slash (/) pero no entendí nada.</p>
<p>De algo vale la pena resistir la tentación de volver a la facilidad de uso de MS-windows. De tal manera que como en todo con lo que te vas familiarizando, las cosas aparecen más sencillas y claras con creciente celeridad.</p>
<p>Ahora no solo he podido redefinir varias teclas, sino que he aprendido bastante sobre XKB (X KeyBoard), la extensión para manejo de teclados en sistemas con X11 (Interfaz gráfica para Unix) como es el caso de linux.</p>
<p>Además descubrí una nueva (2005) distribución de teclado alternativa a QWERTY/Dvorak llamada <a href="http://colemak.com/" target="_blank">Colemak</a> que, si bien está diseñada para el inglés, sigue siendo muy superior a QWERTY y se aviene muy bien a las tareas de un programador, que esencialmente escribe en inglés, ya sean comandos o comentarios.</p>
<p>Me tiene bastante emocionado darme la opotunidad de aprender algo totalmente nuevo y desde cero que esté  relacionado a mi pega/hobby. En cuanto lo haya practicado un poco me referiré más a él.</p>
<p>Volviendo a XKB, si tú también quieres acceder a información de primera mano:</p>
<li> The X Keyboard Extension: Library Specification (<a href="http://www.xfree86.org/current/XKBlib.pdf" target="_blank">pdf</a>)
<li> The X Keyboard Extension: Protocol Specification (<a href="http://www.xfree86.org/current/XKBproto.pdf" target="_blank">pdf</a>)<br/>
<h2>Redefinición de teclas en linux</h2>
<p>Los archivos involucrados son:</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/></div></td><td><div class="bash codecolorer" style="white-space:nowrap"><span class="sy0">/</span>etc<span class="sy0">/</span>X11<span class="sy0">/</span>xorg.conf<br/>
<span class="sy0">/</span>etc<span class="sy0">/</span>X11<span class="sy0">/</span>xkb<span class="sy0">/</span>geometry<span class="sy0">/</span>pc<br/>
<span class="sy0">/</span>etc<span class="sy0">/</span>X11<span class="sy0">/</span>xkb<span class="sy0">/</span>symbols<span class="sy0">/</span>es<br/>
<span class="sy0">/</span>etc<span class="sy0">/</span>X11<span class="sy0">/</span>xkb<span class="sy0">/</span>rules<span class="sy0">/</span>xorg.lst<br/>
<span class="sy0">/</span>etc<span class="sy0">/</span>X11<span class="sy0">/</span>xkb<span class="sy0">/</span>rules<span class="sy0">/</span>xorg.xml</div></td></tr></tbody></table></div>
<p><span id="more-384"></span></p>
<p>De los cuales sólo modificaremos /etc/X11/xkb/symbols/es para español. Para otros idiomas busca en el mismo directorio /etc/X11/xkb/symbols/.</p>
<p>Esto está basado en slackware/zenwalk. Otra locación común para encontrar estos archivos es /usr/share/X11/xkb. Para encontrarlos en tu sistema puedes hacer:</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/></div></td><td><div class="bash codecolorer" style="white-space:nowrap"><span class="kw2">locate</span> xorg.conf<br/>
<span class="kw2">locate</span> geometry<span class="sy0">/</span>pc<br/>
<span class="kw2">locate</span> symbols<span class="sy0">/</span>es</div></td></tr></tbody></table></div>
<p>En el archivo /etc/X11/xorg.conf se configura tu teclado:</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/>12<br/>13<br/></div></td><td><div class="bash codecolorer" style="white-space:nowrap"><span class="co0"># **********************************************************************</span><br/>
<span class="co0"># Keyboard section</span><br/>
<span class="co0"># **********************************************************************</span><br/>
<br/>
Section <span class="st0">"InputDevice"</span><br/>
  Identifier  <span class="st0">"Keyboard1"</span><br/>
  Driver  <span class="st0">"kbd"</span><br/>
  Option     <span class="st0">"XkbRules"</span>      <span class="st0">"xorg"</span><br/>
  Option     <span class="st0">"XkbModel"</span>      <span class="st0">"pc105"</span><br/>
  Option     <span class="st0">"XkbLayout"</span>     <span class="st0">"es"</span><br/>
<span class="co0"># Option     "XkbVariant"    "us"</span><br/>
  Option     <span class="st0">"XkbOptions"</span>    <span class="st0">""</span><br/>
EndSection</div></td></tr></tbody></table></div>
<p>Es tarea del instalador de tu distribución de linux asignar correctamente esos datos. Para obtenerlos sin buscar en el anterior archivo, puedes ejecutar:</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/></div></td><td><div class="bash codecolorer" style="white-space:nowrap"><span class="co0"># xprop desliega las propiedades de X11</span><br/>
<span class="co0"># queremos las de la ventana raiz (root)</span><br/>
<span class="co0"># filtramos la info específica para el teclado (XKB) con grep</span><br/>
xprop <span class="re5">-root</span> <span class="sy0">|</span> <span class="kw2">grep</span> XKB <span class="br0">[</span>ENTER<span class="br0">]</span><br/>
_XKB_RULES_NAMES<span class="br0">(</span>STRING<span class="br0">)</span> = <span class="st0">"xorg"</span>, <span class="st0">"pc105"</span>, <span class="st0">"es"</span>, <span class="st0">""</span>, <span class="st0">""</span></div></td></tr></tbody></table></div>
<p>En el archivo /etc/X11/xkb/geometry/pc:</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/>12<br/>13<br/>14<br/>15<br/>16<br/>17<br/>18<br/>19<br/>20<br/>21<br/>22<br/>23<br/>24<br/>25<br/>26<br/>27<br/>28<br/>29<br/>30<br/>31<br/>32<br/>33<br/>34<br/>35<br/>36<br/>37<br/>38<br/>39<br/>40<br/>41<br/>42<br/>43<br/>44<br/>45<br/>46<br/>47<br/>48<br/>49<br/>50<br/>51<br/>52<br/>53<br/>54<br/>55<br/>56<br/>57<br/>58<br/>59<br/>60<br/>61<br/>62<br/>63<br/>64<br/>65<br/>66<br/>67<br/>68<br/>69<br/>70<br/>71<br/>72<br/>73<br/>74<br/>75<br/>76<br/>77<br/>78<br/>79<br/>80<br/></div></td><td><div class="bash codecolorer" style="white-space:nowrap">xkb_geometry <span class="st0">"pc105"</span> <span class="br0">{</span><br/>
<br/>
    <span class="re2">description</span>= <span class="st0">"Generic 105"</span>;<br/>
    <span class="re2">width</span>= <span class="nu0">470</span>;<br/>
    <span class="re2">height</span>= <span class="nu0">180</span>;<br/>
<br/>
<span class="co0"># ... etc ...</span><br/>
<br/>
    <span class="br0">}</span>; <span class="sy0">//</span> End of <span class="st0">"Function"</span> section<br/>
<br/>
    section <span class="st0">"Alpha"</span> <span class="br0">{</span><br/>
    <span class="re2">top</span>= <span class="nu0">61</span>;<br/>
<br/>
<span class="co0"># quinta fila de teclas alfanuméricas (AE**)</span><br/>
<span class="co0"># TILDE, 1, 2, ...</span><br/>
<br/>
    row <span class="br0">{</span><br/>
        <span class="re2">top</span>= <span class="nu0">1</span>;<br/>
        keys <span class="br0">{</span> <span class="sy0">&lt;</span>TLDE<span class="sy0">&gt;</span>, <span class="sy0">&lt;</span>AE01<span class="sy0">&gt;</span>, <span class="sy0">&lt;</span>AE02<span class="sy0">&gt;</span>, <span class="sy0">&lt;</span>AE03<span class="sy0">&gt;</span>, <span class="sy0">&lt;</span>AE04<span class="sy0">&gt;</span>,<br/>
           <span class="sy0">&lt;</span>AE05<span class="sy0">&gt;</span>, <span class="sy0">&lt;</span>AE06<span class="sy0">&gt;</span>, <span class="sy0">&lt;</span>AE07<span class="sy0">&gt;</span>, <span class="sy0">&lt;</span>AE08<span class="sy0">&gt;</span>, <span class="sy0">&lt;</span>AE09<span class="sy0">&gt;</span>,<br/>
           <span class="sy0">&lt;</span>AE10<span class="sy0">&gt;</span>, <span class="sy0">&lt;</span>AE11<span class="sy0">&gt;</span>, <span class="sy0">&lt;</span>AE12<span class="sy0">&gt;</span>,<br/>
           <span class="br0">{</span> <span class="sy0">&lt;</span>BKSP<span class="sy0">&gt;</span>, <span class="st0">"BKSP"</span>, <span class="re2">color</span>=<span class="st0">"grey20"</span> <span class="br0">}</span><br/>
        <span class="br0">}</span>;<br/>
    <span class="br0">}</span>;<br/>
<br/>
<span class="co0"># cuarta fila de teclas alfanuméricas (AD**)</span><br/>
<span class="co0"># TAB, Q, W, E...</span><br/>
<br/>
    row <span class="br0">{</span><br/>
        <span class="re2">top</span>= <span class="nu0">20</span>;<br/>
        keys <span class="br0">{</span> <span class="br0">{</span> <span class="sy0">&lt;</span>TAB<span class="sy0">&gt;</span>, <span class="st0">"TABK"</span>, <span class="re2">color</span>=<span class="st0">"grey20"</span> <span class="br0">}</span>,<br/>
           <span class="sy0">&lt;</span>AD01<span class="sy0">&gt;</span>, <span class="sy0">&lt;</span>AD02<span class="sy0">&gt;</span>, <span class="sy0">&lt;</span>AD03<span class="sy0">&gt;</span>, <span class="sy0">&lt;</span>AD04<span class="sy0">&gt;</span>, <span class="sy0">&lt;</span>AD05<span class="sy0">&gt;</span>,<br/>
           <span class="sy0">&lt;</span>AD06<span class="sy0">&gt;</span>, <span class="sy0">&lt;</span>AD07<span class="sy0">&gt;</span>, <span class="sy0">&lt;</span>AD08<span class="sy0">&gt;</span>, <span class="sy0">&lt;</span>AD09<span class="sy0">&gt;</span>, <span class="sy0">&lt;</span>AD10<span class="sy0">&gt;</span>,<br/>
           <span class="sy0">&lt;</span>AD11<span class="sy0">&gt;</span>, <span class="sy0">&lt;</span>AD12<span class="sy0">&gt;</span>, <span class="br0">{</span> <span class="sy0">&lt;</span>BKSL<span class="sy0">&gt;</span>, <span class="st0">"BKSL"</span> <span class="br0">}</span><br/>
        <span class="br0">}</span>;<br/>
    <span class="br0">}</span>;<br/>
<br/>
<span class="co0"># tercera fila de teclas alfanuméricas (AC**)</span><br/>
<span class="co0"># CAPS-LOCK, A, S, D...</span><br/>
<br/>
    row <span class="br0">{</span><br/>
        <span class="re2">top</span>= <span class="nu0">39</span>;<br/>
        keys <span class="br0">{</span> <span class="br0">{</span> <span class="sy0">&lt;</span>CAPS<span class="sy0">&gt;</span>, <span class="st0">"CAPS"</span>, <span class="re2">color</span>=<span class="st0">"grey20"</span> <span class="br0">}</span>,<br/>
           <span class="sy0">&lt;</span>AC01<span class="sy0">&gt;</span>, <span class="sy0">&lt;</span>AC02<span class="sy0">&gt;</span>, <span class="sy0">&lt;</span>AC03<span class="sy0">&gt;</span>, <span class="sy0">&lt;</span>AC04<span class="sy0">&gt;</span>, <span class="sy0">&lt;</span>AC05<span class="sy0">&gt;</span>,<br/>
           <span class="sy0">&lt;</span>AC06<span class="sy0">&gt;</span>, <span class="sy0">&lt;</span>AC07<span class="sy0">&gt;</span>, <span class="sy0">&lt;</span>AC08<span class="sy0">&gt;</span>, <span class="sy0">&lt;</span>AC09<span class="sy0">&gt;</span>, <span class="sy0">&lt;</span>AC10<span class="sy0">&gt;</span>,<br/>
           <span class="sy0">&lt;</span>AC11<span class="sy0">&gt;</span>, <span class="br0">{</span> <span class="sy0">&lt;</span>RTRN<span class="sy0">&gt;</span>, <span class="st0">"RTRN"</span>, <span class="re2">color</span>=<span class="st0">"grey20"</span> <span class="br0">}</span><br/>
        <span class="br0">}</span>;<br/>
    <span class="br0">}</span>;<br/>
<br/>
<span class="co0"># segunda fila de teclas alfanuméricas (AB**)</span><br/>
<span class="co0"># LEFT-SHIFT, &lt; (LEFT GREATER THAN), Z, X, C...</span><br/>
<br/>
    row <span class="br0">{</span><br/>
        <span class="re2">top</span>= <span class="nu0">58</span>;<br/>
        keys <span class="br0">{</span> <span class="br0">{</span> <span class="sy0">&lt;</span>LFSH<span class="sy0">&gt;</span>, <span class="st0">"LFSH"</span>, <span class="re2">color</span>=<span class="st0">"grey20"</span> <span class="br0">}</span>,<br/>
            <span class="sy0">&lt;</span>LSGT<span class="sy0">&gt;</span>, <span class="sy0">&lt;</span>AB01<span class="sy0">&gt;</span>, <span class="sy0">&lt;</span>AB02<span class="sy0">&gt;</span>, <span class="sy0">&lt;</span>AB03<span class="sy0">&gt;</span>, <span class="sy0">&lt;</span>AB04<span class="sy0">&gt;</span>, <span class="sy0">&lt;</span>AB05<span class="sy0">&gt;</span>,<br/>
            <span class="sy0">&lt;</span>AB06<span class="sy0">&gt;</span>, <span class="sy0">&lt;</span>AB07<span class="sy0">&gt;</span>, <span class="sy0">&lt;</span>AB08<span class="sy0">&gt;</span>, <span class="sy0">&lt;</span>AB09<span class="sy0">&gt;</span>, <span class="sy0">&lt;</span>AB10<span class="sy0">&gt;</span>,<br/>
            <span class="br0">{</span> <span class="sy0">&lt;</span>RTSH<span class="sy0">&gt;</span>, <span class="st0">"RTSH"</span>, <span class="re2">color</span>=<span class="st0">"grey20"</span> <span class="br0">}</span><br/>
        <span class="br0">}</span>;<br/>
    <span class="br0">}</span>;<br/>
<br/>
<span class="co0"># primera fila de teclas alfanuméricas</span><br/>
<span class="co0"># LEFT-CONTROL, LEFT-WIN, LEFT-ALT, SPACE, ...</span><br/>
<br/>
    row <span class="br0">{</span><br/>
        <span class="re2">top</span>= <span class="nu0">77</span>;<br/>
        key.shape= <span class="st0">"SMOD"</span>;<br/>
        key.color= <span class="st0">"grey20"</span>;<br/>
        keys <span class="br0">{</span> <span class="br0">{</span> <span class="sy0">&lt;</span>LCTL<span class="sy0">&gt;</span>, <span class="st0">"MODK"</span> <span class="br0">}</span>, <span class="sy0">&lt;</span>LWIN<span class="sy0">&gt;</span>, <span class="sy0">&lt;</span>LALT<span class="sy0">&gt;</span>,<br/>
           <span class="br0">{</span> <span class="sy0">&lt;</span>SPCE<span class="sy0">&gt;</span>, <span class="st0">"SPCE"</span>, <span class="re2">color</span>=<span class="st0">"white"</span> <span class="br0">}</span>,<br/>
           <span class="sy0">&lt;</span>RALT<span class="sy0">&gt;</span>, <span class="sy0">&lt;</span>RWIN<span class="sy0">&gt;</span>, <span class="sy0">&lt;</span>MENU<span class="sy0">&gt;</span>, <span class="sy0">&lt;</span>RCTL<span class="sy0">&gt;</span><br/>
        <span class="br0">}</span>;<br/>
    <span class="br0">}</span>;<br/>
    <span class="br0">}</span>; <span class="sy0">//</span> End of <span class="st0">"Alpha"</span> section<br/>
<br/>
    section <span class="st0">"Editing"</span> <span class="br0">{</span><br/>
<br/>
<span class="co0"># ... etc ...</span><br/>
<br/>
<span class="br0">}</span>; <span class="sy0">//</span> End of <span class="st0">"pc105"</span> geometry</div></td></tr></tbody></table></div>
<p>Como ves describe muy claramente la posición de todas las teclas y su nombre genérico. En la última sección <i>row</i> hay algunas llamadas LWIN, RWIN y MENU. Esas son las que no interesan.</p>
<p>En el archivo /etc/X11/xkb/symbols/es tenemos (fíjate en los comentarios que he hecho):</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/>12<br/>13<br/>14<br/>15<br/>16<br/>17<br/>18<br/>19<br/>20<br/>21<br/>22<br/>23<br/>24<br/>25<br/>26<br/>27<br/>28<br/>29<br/>30<br/>31<br/>32<br/>33<br/>34<br/>35<br/>36<br/>37<br/>38<br/>39<br/>40<br/>41<br/>42<br/>43<br/>44<br/>45<br/>46<br/>47<br/>48<br/>49<br/>50<br/>51<br/>52<br/>53<br/>54<br/>55<br/>56<br/>57<br/>58<br/>59<br/>60<br/></div></td><td><div class="bash codecolorer" style="white-space:nowrap"><span class="sy0">//</span> <span class="re1">$XKeyboardConfig</span>$<br/>
<br/>
<span class="sy0">//</span> based on a keyboard<br/>
<span class="sy0">//</span> Modified <span class="kw1">for</span> a real Spanish Keyboard by Jon Tombs<br/>
<span class="sy0">//</span><br/>
<span class="sy0">//</span> <span class="re1">$XFree86</span>: xc<span class="sy0">/</span>programs<span class="sy0">/</span>xkbcomp<span class="sy0">/</span>symbols<span class="sy0">/</span>es,v <span class="nu0">1.2</span> <span class="nu0">2002</span><span class="sy0">/</span><span class="nu0">11</span><span class="sy0">/</span><span class="nu0">22</span> dawes Exp $<br/>
<br/>
partial default alphanumeric_keys<br/>
xkb_symbols <span class="st0">"basic"</span> <span class="br0">{</span><br/>
<br/>
    include <span class="st0">"latin(type4)"</span><br/>
<br/>
    name<span class="br0">[</span>Group1<span class="br0">]</span>=<span class="st0">"Spain"</span>;<br/>
<br/>
<span class="co0"># En las siguientes lineas se definen todas las combinaciones para cada</span><br/>
<span class="co0"># tecla de la siguiente manera:</span><br/>
<br/>
<span class="co0"># Grupo 1 Nivel 1 : presión directa</span><br/>
<span class="co0"># Grupo 1 Nivel 2 : conbinando con [SHIFT]</span><br/>
<span class="co0"># Grupo 2 Nivel 1 : conbinando con [ALT-GR]</span><br/>
<span class="co0"># Grupo 2 Nivel 2 : conbinando con [SHIFT] y [ALT-GR]</span><br/>
<br/>
<span class="co0"># Lo que en el caso de la tecla 1 es:</span><br/>
<span class="co0">#</span><br/>
<span class="co0"># G-1 N-2     G-2 N-2</span><br/>
<span class="co0">#    !           ¡</span><br/>
<span class="co0">#</span><br/>
<span class="co0">#    1           |</span><br/>
<span class="co0"># G-1 N-1     G-2 N-1</span><br/>
<br/>
<span class="co0"># El modelo de cada tecla es:</span><br/>
<span class="co0">#  key &lt;****&gt;  { [   G-1 N-1,    G-1 N-2,      G-2 N-1,      G-2 N-2 ] };</span><br/>
<br/>
   key <span class="sy0">&lt;</span>AE01<span class="sy0">&gt;</span>  <span class="br0">{</span> <span class="br0">[</span>         1,     exclam,          bar,   exclamdown <span class="br0">]</span> <span class="br0">}</span>;<br/>
   key <span class="sy0">&lt;</span>AE03<span class="sy0">&gt;</span>  <span class="br0">{</span> <span class="br0">[</span>         3, periodcentered, numbersign,   sterling <span class="br0">]</span> <span class="br0">}</span>;<br/>
   key <span class="sy0">&lt;</span>AE04<span class="sy0">&gt;</span>  <span class="br0">{</span> <span class="br0">[</span>         4,     dollar,   asciitilde,       dollar <span class="br0">]</span> <span class="br0">}</span>;<br/>
   key <span class="sy0">&lt;</span>AE06<span class="sy0">&gt;</span>  <span class="br0">{</span> <span class="br0">[</span>         6,  ampersand,      notsign,  fiveeighths <span class="br0">]</span> <span class="br0">}</span>;<br/>
   key <span class="sy0">&lt;</span>AE11<span class="sy0">&gt;</span>  <span class="br0">{</span> <span class="br0">[</span>apostrophe,   question,    backslash, questiondown <span class="br0">]</span> <span class="br0">}</span>;<br/>
   key <span class="sy0">&lt;</span>AE12<span class="sy0">&gt;</span>  <span class="br0">{</span> <span class="br0">[</span>exclamdown, questiondown, asciitilde,   asciitilde <span class="br0">]</span> <span class="br0">}</span>;<br/>
<br/>
   key <span class="sy0">&lt;</span>AD11<span class="sy0">&gt;</span>  <span class="br0">{</span> <span class="br0">[</span>dead_grave, dead_circumflex, bracketleft,  notsign <span class="br0">]</span> <span class="br0">}</span>;<br/>
   key <span class="sy0">&lt;</span>AD12<span class="sy0">&gt;</span>  <span class="br0">{</span> <span class="br0">[</span>      plus,   asterisk, bracketright,  dead_macron <span class="br0">]</span> <span class="br0">}</span>;<br/>
<br/>
<span class="co0"># Por ejemplo AC10 produce ñ, Ñ, ~, ˝</span><br/>
<br/>
   key <span class="sy0">&lt;</span>AC10<span class="sy0">&gt;</span>  <span class="br0">{</span> <span class="br0">[</span>    ntilde, Ntilde,   asciitilde, dead_doubleacute <span class="br0">]</span> <span class="br0">}</span>;<br/>
   key <span class="sy0">&lt;</span>AC11<span class="sy0">&gt;</span>  <span class="br0">{</span> <span class="br0">[</span>dead_acute, dead_diaeresis, braceleft,   braceleft <span class="br0">]</span> <span class="br0">}</span>;<br/>
   key <span class="sy0">&lt;</span>TLDE<span class="sy0">&gt;</span>  <span class="br0">{</span> <span class="br0">[</span> masculine, ordfeminine,    backslash,   backslash <span class="br0">]</span> <span class="br0">}</span>;<br/>
   key <span class="sy0">&lt;</span>BKSL<span class="sy0">&gt;</span>  <span class="br0">{</span> <span class="br0">[</span>  ccedilla,   Ccedilla,   braceright,   dead_breve <span class="br0">]</span> <span class="br0">}</span>;<br/>
<br/>
<span class="co0"># AQUI VIENE LO BUENO. ATENCION:</span><br/>
<span class="co0"># Configuración personal para las teclas de MS-WINDOWS</span><br/>
<span class="co0"># ----------------------------------------------------</span><br/>
key <span class="sy0">&lt;</span>RWIN<span class="sy0">&gt;</span> <span class="br0">{</span> <span class="br0">[</span> asciitilde <span class="br0">]</span> <span class="br0">}</span>;      <span class="sy0">//</span> produce ~<br/>
key <span class="sy0">&lt;</span>LWIN<span class="sy0">&gt;</span> <span class="br0">{</span> <span class="br0">[</span> backslash  <span class="br0">]</span> <span class="br0">}</span>;      <span class="sy0">//</span> produce \<br/>
key <span class="sy0">&lt;</span>MENU<span class="sy0">&gt;</span> <span class="br0">{</span> <span class="br0">[</span> slash <span class="br0">]</span> <span class="br0">}</span>;           <span class="sy0">//</span> produce <span class="sy0">/</span><br/>
<span class="co0"># ----------------------------------------------------</span><br/>
<br/>
    include <span class="st0">"level3(ralt_switch)"</span><br/>
<span class="br0">}</span>;</div></td></tr></tbody></table></div>
<p>Para que los cambios tengan efecto deberás reiniciar tu sistema.</p>
<h2>Definición de cada tecla</h2>
<p>Como hemos visto el modelo para definir cada tecla es:</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="bash codecolorer" style="white-space:nowrap"><span class="co0">#   key &lt;****&gt;  { [   G-1 N-1,    G-1 N-2,      G-2 N-1,      G-2 N-2 ] }</span></div></td></tr></tbody></table></div>
<p>En donde:</p>
<li> G-1 N-1 : Grupo 1 Nivel 1 : presión directa
<li> G-1 N-2 : Grupo 1 Nivel 2 : conbinando con [SHIFT]
<li> G-2 N-1 : Grupo 2 Nivel 1 : conbinando con [ALT-GR]
<li> G-2 N-2 : Grupo 2 Nivel 2 : conbinando con [SHIFT] y [ALT-GR]
<p>y los asteriscos en: key &lt;****&gt; representan:</p>
<p>*1: Grupo de teclas<br/>
Posibilidades:<br/>
A: teclas alfanuméricas<br/>
F: teclas  de funciones<br/>
K: teclado numérico</p>
<p>*2: Fila de teclas empezando desde la inferior<br/>
Posibilidades:<br/>
A. B, C, D, E … </p>
<p>*34: Posición de izquierda a derecha sin contar teclas especiales como [TAB]<br/>
Posibilidades:<br/>
1, 2, 3 …</p>
<h2>Ejemplos de redefinición</h2>
<p>De esta manera puedes redifinir las teclas que tu quieras. Con las que yo te indico puedes, por ejemplo, acceder rápidamente a tu directorio HOME (~):</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="bash codecolorer" style="white-space:nowrap"><span class="kw3">cd</span> ~<span class="sy0">/</span>downloads</div></td></tr></tbody></table></div>
<p>Escapar caracteres especiales dentro de strings:</p>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/></div></td><td><div class="php codecolorer" style="white-space:nowrap"><span class="kw1">echo</span> <span class="st0">"&lt;span class=<span class="es1">\"</span><span class="es4">$highligt</span><span class="es1">\"</span>&gt;PHP expande las variables que se "</span><span class="sy0">;</span><br/>
<span class="kw1">echo</span> <span class="st0">"encuentran entre comillas dobles.&lt;/span&gt;"</span><span class="sy0">;</span></div></td></tr></tbody></table></div>
<h2>Teclas muertas</h2>
<p>Los caracteres cuyo nombre empieza con <i>dead_</i> como <i>dead_acute y dead_diaeresis</i> se obtienen con las teclas muertas. Las teclas muertas son las que permiten modificar caracteres como por ejemplo, para obtener la a con tilde (á) primero apretas (‘) y luego la letra a. Para escribir la <i>ü</i> en desagüe: (“) y luego la letra u.</p>
<blockquote><p>
De la misma manera los teclados sin eñe (ñ) pueden ser configurados para obtenerla apretando tilde (~) y luego <i>n</i>.</p>
<p>&lt;dead_tilde&gt; &lt;N&gt;           : Ntilde<br/>
&lt;dead_tilde&gt; &lt;n&gt;           : ntilde</p></blockquote>
<p>Alguna vez anduve buscando como escribir el tilde circumflejo (^) que se usa mucho en expresiones regulares. Esta tambien es una tecla muerta. En general puedes obtener el caractér de cada tecla muerta apretándola y a continuación la barra espaciadora.</p>
<h2>Conclusión</h2>
<p>Una vez más linux demuestra una de sus características que más nos gustan, su versatilidad. Lo que al final hace que lo sientas más tuyo y que quieras continuar dándole tu tiempo a cambio de estas pequeñas satisfacciones.</p>
</li></li></li></li></li></li>
<p class="nk-meta">Publicado en nomikos.info · recuperado de <a href="https://web.archive.org/web/20100227073727/http://nomikos.info/2009/06/10/redefinicion-de-teclas-en-linux-introduccion-a-xkb.html">Wayback Machine</a> (página archivada) · <a href="../../2009.html">más posts de 2009</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2009-05-30-uso-del-administrador-de-archivos-midnight-commander-y-gnome-commander-en-linux-tutorial/index.html">← Uso del administrador de archivos “midnight-commander” y “gnome-commander” en linux – Tutorial.</a><a class="next" href="../2009-06-15-modificacion-de-particiones-con-gparted-en-linux-tutorial/index.html">Modificación de particiones con GParted en Linux – Tutorial gráfico →</a></nav>
</div>
