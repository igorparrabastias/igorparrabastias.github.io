---
title: "Comandos linux - calc: calculadora."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a class="on" href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Ago</span><span class="d">13</span><span class="y">2010</span></div><h1 class="nk-title">Comandos linux - calc: calculadora.<small>13 de agosto de 2010 · nomikos.org</small></h1></div>
<div class="nk-story">
<p>He notado que un rasgo distintivo de much@s programador@s y usuarios avanzados de computadores es su simpatía por los gatos. Es muy común encontrar fotos de ellos en sus blogs o ser presentados como “gato oficial” de un proyecto. Cuando a eso agregas una sana antipatía por el mouse, es que has encontrado un tipo de cuidado. &gt;_&gt;</p>
<hr/>
<h2>calc</h2>
<p>Una completa calculadora con tan sólo 4 teclazos.<br/>
Primero vemos su página de manual.</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/></div></td><td><div class="bash codecolorer">$ <span class="kw2">man</span> calc<br/>
NAME<br/>
       calc - arbitrary precision calculator<br/>
<br/>
SYNOPSIS<br/>
       calc <span class="br0">[</span>-c<span class="br0">]</span> <span class="br0">[</span>-C<span class="br0">]</span> <span class="br0">[</span>-d<span class="br0">]</span><br/>
            <span class="br0">[</span>-D calc_debug<span class="br0">[</span>:resource_debug<span class="br0">[</span>:user_debug<span class="br0">]</span><span class="br0">]</span><span class="br0">]</span><br/>
            <span class="br0">[</span>-e<span class="br0">]</span> <span class="br0">[</span>-h<span class="br0">]</span> <span class="br0">[</span>-i<span class="br0">]</span> <span class="br0">[</span>-m mode<span class="br0">]</span> <span class="br0">[</span>-O<span class="br0">]</span><br/>
            <span class="br0">[</span>-p<span class="br0">]</span> <span class="br0">[</span>-q<span class="br0">]</span> <span class="br0">[</span>-s<span class="br0">]</span> <span class="br0">[</span>-u<span class="br0">]</span> <span class="br0">[</span>-v<span class="br0">]</span> <span class="br0">[</span><span class="br0">[</span>--<span class="br0">]</span> calc_cmd ...<span class="br0">]</span><br/>
<br/>
... etc ...</div></td></tr></tbody></table></div>
<p><span id="more-1817"></span></p>
<p>Ejemplos:</p>
<p>Hay dos modos de usar la calculadora.<br/>
La más rápida es como un comando seguido de un argumento que es la expresión a calcular:</p>
<div class="codecolorer-container fortran blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/></div></td><td><div class="fortran codecolorer">$ calc <span class="nu0">9</span><span class="sy0">*</span><span class="nu0">9</span><span class="sy0">+</span><span class="nu0">9</span><br/>
    <span class="nu0">90</span></div></td></tr></tbody></table></div>
<p>Y la otra es ejecutarla como programa. Veremos que el prompt de calc es el punto y coma (;) y que punto (.) representa el último resultado, muy útil para los flojos como somos todos los que usamos el teclado hasta para clavar.</p>
<div class="codecolorer-container fortran blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/>12<br/>13<br/>14<br/>15<br/>16<br/>17<br/>18<br/>19<br/>20<br/>21<br/>22<br/>23<br/>24<br/>25<br/>26<br/>27<br/>28<br/>29<br/>30<br/>31<br/>32<br/>33<br/>34<br/>35<br/>36<br/>37<br/>38<br/>39<br/>40<br/>41<br/></div></td><td><div class="fortran codecolorer">$ calc<br/>
<span class="co1">! C-style arbitrary precision calculator (version 2.12.3.3)</span><br/>
<span class="co1">! Calc is open software. For license details type:  help copyright</span><br/>
<span class="co1">! [Type "exit" to exit, or "help" for help.]</span><br/>
<br/>
; <span class="br0">(</span><span class="nu0">9</span><span class="sy0">*</span><span class="nu0">9</span><span class="sy0">+</span><span class="nu0">9</span><span class="br0">)</span><span class="sy0">/</span><span class="nu0">10</span><br/>
    <span class="nu0">9</span><br/>
; <span class="kw4">cos</span><span class="br0">(</span><span class="nu0">0</span><span class="br0">)</span><br/>
    <span class="nu0">1</span><br/>
; <span class="kw4">log</span><span class="br0">(</span><span class="nu0">2</span><span class="br0">)</span><br/>
    ~<span class="nu0">0.30102999566398119521</span><br/>
; <span class="kw4">sqrt</span><span class="br0">(</span><span class="nu0">2</span><span class="br0">)</span><br/>
    <span class="nu0">1.4142135623730950488</span><br/>
; pi<span class="br0">(</span><span class="br0">)</span><br/>
    <span class="nu0">3.14159265358979323846</span><br/>
; 2i <span class="sy0">+</span> 3i<br/>
    5i<br/>
<br/>
<span class="co1">! usando punto como último resultado</span><br/>
<br/>
; .<span class="sy0">*</span><span class="nu0">1</span><br/>
    5i<br/>
; .<span class="sy0">^</span><span class="nu0">2</span><br/>
    <span class="sy0">-</span><span class="nu0">25</span><br/>
<br/>
<span class="co1">! resultados como fracciones</span><br/>
<br/>
; config<span class="br0">(</span><span class="st0">"mode"</span>, <span class="st0">"fraction"</span><span class="br0">)</span>,<br/>
; <span class="nu0">10</span><span class="sy0">/</span><span class="nu0">30</span><br/>
    <span class="nu0">1</span><span class="sy0">/</span><span class="nu0">3</span><br/>
; <span class="br0">(</span><span class="nu0">5</span><span class="sy0">+</span><span class="nu0">5</span><span class="br0">)</span><span class="sy0">/</span><span class="br0">(</span><span class="nu0">5</span><span class="sy0">*</span><span class="nu0">6</span><span class="br0">)</span><br/>
    <span class="nu0">1</span><span class="sy0">/</span><span class="nu0">3</span><br/>
<br/>
<span class="co1">! precedencia de operadores: () + - * /</span><br/>
<br/>
; <span class="br0">(</span><span class="nu0">5</span><span class="sy0">+</span><span class="nu0">5</span><span class="br0">)</span><span class="sy0">/</span><span class="nu0">5</span><span class="sy0">*</span><span class="nu0">6</span><br/>
    <span class="nu0">12</span><br/>
<br/>
<span class="co1">! salir</span><br/>
<br/>
; <span class="kw1">exit</span></div></td></tr></tbody></table></div>
<p>más info en: <a href="http://isthe.com/chongo/tech/comp/calc/calc-whatis.html" target="_blank">http://isthe.com/chongo/tech/comp/calc/calc-whatis.html</a></p>
<hr/>
<h2>Ingenieros entran gratis</h2>
<p>Creo que la mayor ventaja de esta calculadora es que cuentas con todo el poder del procesador de tu pececito. Es decir, anda a poner esto en tu calculadorcita de bolsillo: 2^1000000. Sí, 2 elevado a un millón. El resultado puede tardar uno o dos segundos pero lo obtienes dígito a dígito y no en notación científica, No lo transcribo aquí pa’ no gastarte la pantalla.<br/>
Lo que quiero decir es que para un profesional de los números puede resultar fascinante investigar este comando. Para ello usa:</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="bash codecolorer">$ info calc</div></td></tr></tbody></table></div>
<p>Para los que aprendieron a usar calculadoras HP-48 para algo más que determinar <em>límites</em> visualmente mediante gráficos, les encantará saber que puede usar notación <a href="http://es.wikipedia.org/wiki/Notaci%C3%B3n_polaca_inversa" target="_blank">RPN</a>. Sí, eso de poner los números primero y después el operador ( 2 3 + ).</p>
<p><br style="clear:both"/></p>
<hr/>
<p><center></center></p>
<p><a href="img/80a9612fa5.jpg"><img alt="" class="aligncenter size-medium wp-image-1784" height="300" loading="lazy" src="img/ccfab547a0.jpg" title="HP48-GX" width="166"/></a></p>
<p><strong>Calculadora científica HP 48GX</strong> – Es lo que por estos lados llamamos: la raja. No gastes esfuerzos buscando la tecla <em>es igual</em> [=] Eso queda para quienes recién vienen saliendo de contar con los dedos.</p>
<p><br style="clear:both"/><br/>
<a href="img/38219c01cb.png"><img alt="" class="aligncenter size-medium wp-image-1809" height="300" loading="lazy" src="img/fa91bca199.png" title="xcalc" width="217"/></a></p>
<p><strong>xcalc</strong> Versión X de calc: Más apropiada para el uso cotidiano puedes ejecutar una emulación gráfica de la TI-30 (Texas Instruments).</p>
<p><br style="clear:both"/></p>
<p><a href="img/2c8540d403.png"><img alt="" class="aligncenter size-full wp-image-1811" height="215" loading="lazy" src="img/2c8540d403.png" title="xcalc-hp10c" width="452"/></a></p>
<p><strong>xcalc -rpn</strong> Y aquí emulando la HP-10C (Hewllet Packard) en que puedes usar notación RPN.</p>
<p></p>
<p><br style="clear:both"/></p>
<hr/>
<h2> 	Π para siempre</h2>
<p>Finalmente, una entretención para los adeptos del número PI (π).  La versión calc-2.12.4 introduce una nueva función llamada piforever() que imprime tantos dígitos de PI como lo permita tu CPU y memoria. La última vez que la vi andaba por aquí: <a href="http://www.isthe.com/chongo/src/calc/calc-2.12.4.0.tar.bz2">http://www.isthe.com/chongo/src/calc/calc-2.12.4.0.tar.bz2</a> (debes compilarlo manualmente, <a href="http://www.isthe.com/chongo/src/calc/HOWTO.INSTALL" target="_blank">http://www.isthe.com/chongo/src/calc/HOWTO.INSTALL</a>) A continuación una muestra de la salida:</p>
<hr/>
<div class="codecolorer-container text blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/>12<br/>13<br/>14<br/>15<br/>16<br/>17<br/>18<br/>19<br/>20<br/>21<br/>22<br/>23<br/>24<br/>25<br/>26<br/>27<br/>28<br/>29<br/>30<br/>31<br/>32<br/>33<br/>34<br/>35<br/>36<br/>37<br/>38<br/>39<br/>40<br/>41<br/>42<br/>43<br/>44<br/>45<br/>46<br/>47<br/>48<br/>49<br/>50<br/>51<br/>52<br/>53<br/>54<br/>55<br/>56<br/>57<br/>58<br/>59<br/>60<br/>61<br/>62<br/>63<br/>64<br/>65<br/>66<br/>67<br/>68<br/>69<br/>70<br/>71<br/>72<br/>73<br/>74<br/>75<br/>76<br/>77<br/>78<br/>79<br/>80<br/>81<br/>82<br/>83<br/>84<br/>85<br/>86<br/>87<br/>88<br/>89<br/>90<br/></div></td><td><div class="text codecolorer">$ /usr/share/doc/apcalc-common/examples/piforever<br/>
qpi(epsilon) defined<br/>
piforever() defined<br/>
pi ~= 3.<br/>
<br/>
1415926535 8979323846 2643383279 5028841971 6939937510 <br/>
5820974944 5923078164 0628620899 8628034825 3421170679 <br/>
8214808651 3282306647 0938446095 5058223172 5359408128 <br/>
4811174502 8410270193 8521105559 6446229489 5493038196 <br/>
4428810975 6659334461 2847564823 3786783165 2712019091 <br/>
4564856692 3460348610 4543266482 1339360726 0249141273 <br/>
7245870066 0631558817 4881520920 9628292540 9171536436 <br/>
7892590360 0113305305 4882046652 1384146951 9415116094 <br/>
3305727036 5759591953 0921861173 8193261179 3105118548 <br/>
0744623799 6274956735 1885752724 8912279381 8301194912 <br/>
9833673362 4406566430 8602139494 6395224737 1907021798 <br/>
6094370277 0539217176 2931767523 8467481846 7669405132 <br/>
0005681271 4526356082 7785771342 7577896091 7363717872 <br/>
1468440901 2249534301 4654958537 1050792279 6892589235 <br/>
4201995611 2129021960 8640344181 5981362977 4771309960 <br/>
5187072113 4999999837 2978049951 0597317328 1609631859 <br/>
5024459455 3469083026 4252230825 3344685035 2619311881 <br/>
7101000313 7838752886 5875332083 8142061717 7669147303 <br/>
5982534904 2875546873 1159562863 8823537875 9375195778 <br/>
1857780532 1712268066 1300192787 6611195909 2164201989 <br/>
<br/>
3809525720 1065485863 2788659361 5338182796 8230301952 <br/>
0353018529 6899577362 2599413891 2497217752 8347913151 <br/>
5574857242 4541506959 5082953311 6861727855 8890750983 <br/>
8175463746 4939319255 0604009277 0167113900 9848824012 <br/>
8583616035 6370766010 4710181942 9555961989 4676783744 <br/>
9448255379 7747268471 0404753464 6208046684 2590694912 <br/>
9331367702 8989152104 7521620569 6602405803 8150193511 <br/>
2533824300 3558764024 7496473263 9141992726 0426992279 <br/>
6782354781 6360093417 2164121992 4586315030 2861829745 <br/>
5570674983 8505494588 5869269956 9092721079 7509302955 <br/>
3211653449 8720275596 0236480665 4991198818 3479775356 <br/>
6369807426 5425278625 5181841757 4672890977 7727938000 <br/>
8164706001 6145249192 1732172147 7235014144 1973568548 <br/>
1613611573 5255213347 5741849468 4385233239 0739414333 <br/>
4547762416 8625189835 6948556209 9219222184 2725502542 <br/>
5688767179 0494601653 4668049886 2723279178 6085784383 <br/>
8279679766 8145410095 3883786360 9506800642 2512520511 <br/>
7392984896 0841284886 2694560424 1965285022 2106611863 <br/>
0674427862 2039194945 0471237137 8696095636 4371917287 <br/>
4677646575 7396241389 0865832645 9958133904 7802759009 <br/>
<br/>
9465764078 9512694683 9835259570 9825822620 5224894077 <br/>
2671947826 8482601476 9909026401 3639443745 5305068203 <br/>
4962524517 4939965143 1429809190 6592509372 2169646151 <br/>
5709858387 4105978859 5977297549 8930161753 9284681382 <br/>
6868386894 2774155991 8559252459 5395943104 9972524680 <br/>
8459872736 4469584865 3836736222 6260991246 0805124388 <br/>
4390451244 1365497627 8079771569 1435997700 1296160894 <br/>
4169486855 5848406353 4220722258 2848864815 8456028506 <br/>
0168427394 5226746767 8895252138 5225499546 6672782398 <br/>
6456596116 3548862305 7745649803 5593634568 1743241125 <br/>
1507606947 9451096596 0940252288 7971089314 5669136867 <br/>
2287489405 6010150330 8617928680 9208747609 1782493858 <br/>
9009714909 6759852613 6554978189 3129784821 6829989487 <br/>
2265880485 7564014270 4775551323 7964145152 3746234364 <br/>
5428584447 9526586782 1051141354 7357395231 1342716610 <br/>
2135969536 2314429524 8493718711 0145765403 5902799344 <br/>
0374200731 0578539062 1983874478 0847848968 3321445713 <br/>
8687519435 0643021845 3191048481 0053706146 8067491927 <br/>
8191197939 9520614196 6342875444 0643745123 7181921799 <br/>
9839101591 9561814675 1426912397 4894090718 6494231961 <br/>
<br/>
5679452080 9514655022 5231603881 9301420937 6213785595 <br/>
6638937787 0830390697 9207734672 2182562599 6615014215 <br/>
0306803844 7734549202 6054146659 2520149744 2850732518 <br/>
6660021324 3408819071 0486331734 6496514539 0579626856 <br/>
1005508106 6587969981 6357473638 4052571459 1028970641 <br/>
4011097120 6280439039 7595156771 5770042033 7869936007 <br/>
2305587631 7635942187 3125147120 5329281918 2618612586 <br/>
7321579198 4148488291 6447060957 5270695722 0917567116 <br/>
7229109816 9091528017 3506712748 5832228718 3520935396 <br/>
5725121083 5791513698 8209144421 0067510334 6711031412 <br/>
6711136990 8658516398 3150197016 5151168517 1437657618 <br/>
3515565088 4909989859 9823873455 2833163550 7647918535 <br/>
8932261854 8963213293 3089857064 2046752590 7091548141 <br/>
6549859461 6371802709 8199430992 4488957571 2828905923 <br/>
2332609729 9712084433 5732654893 8239119325 9746366730 <br/>
5836041428 1388303203 8249037589 8524374417 0291327656 <br/>
1809377344 4030707469 2112019130 2033038019 7621101100 <br/>
4492932151 6084244485 9637669838 9522868478 3123552658 <br/>
2131449576 8572624334 4189303968 6426243410 7732269780 <br/>
2807318915 4411010446 8232527162 0105265227 2111660396 <br/>
<br/>
... etc ... forever! ...</div></td></tr></tbody></table></div>
<p><a href="img/a9a008376d.gif"><img alt="" class="alignleft size-full wp-image-1758" height="319" loading="lazy" src="img/a9a008376d.gif" title="cat so high" width="350"/></a></p>
<p><br style="clear:both"/></p>
<hr/>
<p>A esto súmale el uso de <a href="../2009-04-29-uso-de-comando-mail-en-linux/index.html">mail</a> y <a href="../2010-08-12-comandos-linux-cal-calendario/index.html">cal</a> y ya puedes ir entrenando tu mejor gesto de desprecio cuando te pregunten que si es mejor KDE o Gnome… Ja! o/o</p>
<p>No related posts.</p>
<p class="nk-meta">Publicado en nomikos.org · recuperado de <a href="https://web.archive.org/web/20140702054823/http://nomikos.org/2010/08/comandos-linux-calc-calculadora/">Wayback Machine</a> (página archivada) · <a href="../../2010.html">más posts de 2010</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2010-08-12-comandos-linux-cal-calendario/index.html">← Comandos linux - cal: calendario.</a><a class="next" href="../2010-08-15-debugbar-extension-tipo-firebug-para-internet-explorer/index.html">Debugbar - Extensión tipo Firebug para Internet Explorer. →</a></nav>
</div>
