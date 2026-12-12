---
title: "LA ULTIMA PREGUNTA – Isaac Asimov"
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a class="on" href="../../2009.html">2009</a><a href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Mar</span><span class="d">4</span><span class="y">2009</span></div><h1 class="nk-title">LA ULTIMA PREGUNTA – Isaac Asimov<small>4 de marzo de 2009 · nomikos.info</small></h1></div>
<div class="nk-story">
<div class="photodropper"><a href="http://www.flickr.com/photos/74293849@N00/1062840569/" target="_blank"><img border="0" loading="lazy" src="img/ext-1bedcc1123e2.jpg" width="240"/></a><br/><small><a href="http://creativecommons.org/licenses/by-nc-sa/2.0/" target="_blank" title="Attribution-NonCommercial-ShareAlike License"></a> <a href="http://www.photodropper.com/photos/" target="_blank">photo</a> credit: <a href="http://www.flickr.com/photos/74293849@N00/1062840569/" target="_blank" title="Breakfast for Dinner">Breakfast for Dinner</a></small></div>
<p>Título Original: <a href="http://en.wikipedia.org/wiki/The_Last_Question">THE LAST QUESTION</a></p>
<p>por Isaac Asimov © 1956 Columbia Publications, Inc.<br/>
Fuente: <a href="http://www.multivax.com/">multivax</a></p>
<div style="clear:both;height:30px"> </div>
<div class="codecolorer-container php blackboard" style="overflow:auto;white-space:nowrap;width:630px"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/>12<br/>13<br/>14<br/>15<br/>16<br/>17<br/>18<br/>19<br/>20<br/>21<br/>22<br/>23<br/>24<br/>25<br/>26<br/>27<br/>28<br/>29<br/>30<br/>31<br/>32<br/>33<br/>34<br/>35<br/>36<br/>37<br/>38<br/>39<br/>40<br/>41<br/>42<br/>43<br/>44<br/>45<br/>46<br/>47<br/>48<br/>49<br/>50<br/>51<br/>52<br/>53<br/>54<br/>55<br/>56<br/>57<br/>58<br/>59<br/>60<br/>61<br/>62<br/>63<br/>64<br/>65<br/>66<br/>67<br/>68<br/>69<br/>70<br/></div></td><td><div class="php codecolorer" style="font-family:Monaco,Lucida Console,monospace"><span class="co2"># No pienso dar demasiado la lata intentando escribir algo</span><br/>
<span class="co2"># interesante al mismo tiempo que divertido. Para eso está Asimov.</span><br/>
<br/>
<span class="co2"># Entre sus cuentos cortos este, "The last question" era su</span><br/>
<span class="co2"># favorito.</span><br/>
<span class="co2"># Es considerado uno de los mejores entre estos y toca aspectos</span><br/>
<span class="co2"># religiososos y científicos. Esto último, el tocar aspectos</span><br/>
<span class="co2"># científicos, es una característica persistente en toda la obra</span><br/>
<span class="co2"># de Asimov, para quien escribir ciencia ficción era solo un</span><br/>
<span class="co2"># hobbie, su principal actividad era la bioquímica.</span><br/>
<br/>
<span class="co2"># Como divulgador científico abarca casi todas las ramas.</span><br/>
<span class="co2"># E incluso tiene una "Historia de Roma", una "Histora de los</span><br/>
<span class="co2"># números" y para colmo una "Historia de la Biblia". La Historia</span><br/>
<span class="co2"># de Roma la termina con Julio Cesar, justo cuando se pone</span><br/>
<span class="co2"># bueno por que después vendría la época de los emperadores,</span><br/>
<span class="co2"># prometiendo sacar un segundo libro que abarcaría ese</span><br/>
<span class="co2"># período. Lamentablemente no fué así, aunque si ese tiempo le</span><br/>
<span class="co2"># sirvió para terminar la saga "Fundación" con</span><br/>
<span class="co2"># "Fundación y Tierra", entonces no importa nada.</span><br/>
<br/>
<span class="co2"># ¿Podrás crer que en el desarrollo de toda esa saga de 5 libros y</span><br/>
<span class="co2"># que la escribió a lo largo de 50 años y que trata sobre un</span><br/>
<span class="co2"># posible futuro de la humanidad, no sale ningún computador?</span><br/>
<br/>
<span class="co2"># Bueno, eso queda resuelto por lejos en la historia que ahora</span><br/>
<span class="co2"># te aprontas a conocer.</span><br/>
<br/>
<span class="co2"># Si viste la pelicula "Yo, Robot" intenta olvidarla y lee la</span><br/>
<span class="co2"># serie. Esta analiza cual debe ser el comportamiento de un robot</span><br/>
<span class="co2"># frente a un ser humano y propone las "Leyes robóticas":</span><br/>
<br/>
<span class="co2"># 1. Un robot no debe dañar a un ser humano o, por su inacción,</span><br/>
<span class="co2"># dejar que un ser humano sufra daño.</span><br/>
<span class="co2"># 2. Un robot debe obedecer las órdenes que le son dadas por</span><br/>
<span class="co2"># un ser humano, excepto si estas órdenes entran en conflicto</span><br/>
<span class="co2"># con la Primera Ley.</span><br/>
<span class="co2"># 3. Un robot debe proteger su propia existencia, hasta donde</span><br/>
<span class="co2"># esta protección no entre en conflicto con la Primera o la</span><br/>
<span class="co2"># Segunda Ley.</span><br/>
<br/>
<span class="co2"># En la realidad todo esto es letra muerta si consideras que un</span><br/>
<span class="co2"># misíl Tomahawk es un robot :(</span><br/>
<br/>
<span class="co2"># En cambio "El hombre bicentenario" con Robin Williams sí</span><br/>
<span class="co2"># que hace bastante honor al libro "The Bicentennial Man".</span><br/>
<span class="co2"># Este narra la vida de un robot que quería ser humano.</span><br/>
<br/>
<span class="co2"># A lo largo de su vida recibió varios Premios Hugo. Un premio</span><br/>
<span class="co2"># otorgado anualmente a obras relacionadas a la Ciencia Ficción.</span><br/>
<span class="co2"># Yo tenía entendido que el premio se había creado</span><br/>
<span class="co2"># especialmente como reconocimiento al mismo Asimov por</span><br/>
<span class="co2"># "Fundacion e Imperio". Pero ahora revisando Wikipedia sale</span><br/>
<span class="co2"># que el primero se otorgó en 1953 a Alfred Bester por "El hombre</span><br/>
<span class="co2"># demolido", que para ser sincero también es una gozada</span><br/>
<span class="co2"># fantástica en una onda muy parecida a "The Matrix".</span><br/>
<br/>
<span class="co2"># Asimov decía que si todos estos reconocimientos le servían</span><br/>
<span class="co2"># para conseguir el número de teléfono de una chiquilla bonita,</span><br/>
<span class="co2"># entonces valía la pena ir a recibirlos una y otra vez. No estoy</span><br/>
<span class="co2"># diciendo que fuera un hombre liviano, es tan sólo que él era</span><br/>
<span class="co2"># muy buena pa' la talla, incluso escribió una novela en que</span><br/>
<span class="co2"># él mismo es co-protagonista, haciendo el papel de él mismo!</span><br/>
<br/>
<span class="co2"># Respecto a los derechos de autor... estoy seguro que al viejo</span><br/>
<span class="co2"># pícaro no le hubiese importado, siempre y cuando su nombre</span><br/>
<span class="co2"># estuviese bien a la vista.</span><br/>
<br/>
<span class="co2"># Aquí te dejo entonces, amig@ visitante con una verdadera</span><br/>
<span class="co2"># obra magna.</span></div></td></tr></tbody></table></div>
<div style="clear:both;height:30px"></div>
<p><img alt="" class="aligncenter" height="400" loading="lazy" src="img/ext-4c9311f13698.jpg" width="450"/></p>
<div style="clear:both;height:30px"></div>
<p><span id="more-148"></span></p>
<p><center><strong>La Ultima Pregunta </strong><br/>
<em>por Isaac Asimov</em></center></p>
<p> </p>
<p>La última pregunta se formuló por primera vez, medio en broma, el 21 de mayo de 2061, en momentos en que la humanidad (también por primera vez) se bañó en luz. La pregunta llegó como resultado de una apuesta por cinco dólares hecha entre dos hombres que bebían cerveza, y sucedió de esta manera:</p>
<p>Alexander Adell y Bertram Lupov eran dos de los fieles asistentes de Multivac.</p>
<p>Dentro de las dimensiones de lo humano sabían qué era lo que pasaba detrás del rostro frío, parpadeante e intermitentemente luminoso -kilómetros y kilómetros de rostro- de la gigantesca computadora. Al menos tenían una vaga noción del plan general de circuitos y retransmirores que desde hacía mucho tiempo habían superado toda posibilidad de ser dominados por una sola persona.</p>
<p>Multivac se autoajustaba y autocorregía. Así tenía que ser, porque nada que fuera humano podía ajustarla y corregirla con la rapidez suficiente o siquiera con la eficacia suficiente. De manera que Adell y Lupov atendían al monstruoso gigante sólo en forma ligera y superficial, pero lo hacían tan bien como podría hacerlo cualquier otro hombre. La alimentaban con información, adaptaban las preguntas a sus necesidades y traducían las respuestas que aparecían. Por cierto, ellos, y todos los demás asistentes tenían pleno derecho a compartir la gloria de Multivac.</p>
<p>Durante décadas, Multivac ayudó a diseñar naves y a trazar las trayectorias que permitieron al hombre llegar a la Luna, a Marte y a Venus, pero después de eso, los pobres recursos de la Tierra ya no pudieron serles de utilidad a las naves. Se necesitaba demasiada energía para los viajes largos y pese a que la Tierra explotaba su carbón y uranio con creciente eficacia había una cantidad limitada de ambos.</p>
<p>Pero lentamente, Multivac aprendió lo suficiente como para responder a las preguntas más complejas en forma más profunda, y el 14 de mayo de 2061 lo que hasta ese momento era teoría se convirtió en realidad.</p>
<p>La energía del Sol fue almacenada, modificada y utilizada directamente en todo el planeta. Cesó en todas partes el hábito de quemar carbón y fisionar uranio y toda la Tierra se conectó con una pequeña estación -de un kilómetro y medio de diámetro- que circundaba el planeta a mitad de distancia de la Luna, para funcionar con rayos invisibles de energía solar.</p>
<p>Siete días no habían alcanzado para empañar la gloria del acontecimiento, y Adell y Lupov finalmente lograron escapar de la celebración pública, para refugiarse donde nadie pensaría en buscarlos: en las desiertas cámaras subterráneas, donde se veían partes del poderoso cuerpo enterrado de Multivac. Sin asistentes, ociosa, clasificando datos con clicks satisfechos y perezosos, Multivac también se había ganado sus vacaciones y los asistentes la respetaban y originalmente no tenían intención de perturbarla.</p>
<p>Se habían llevado una botella, y su única preocupación en ese momento era relajarse y disfrutar de la bebida.</p>
<p>- Es asombroso, cuando uno lo piensa -dijo Adell. En su rostro ancho se veían huellas de cansancio, y removió lentamente la bebida con una varilla de vidrio,</p>
<p>observando el movimiento de los cubos de hielo en su interior. – Toda la energía que podremos usar de ahora en adelante, gratis. Suficiente energía, si quisiéramos emplearla, como para derretir a toda la Tierra y convertirla en una enorme gota de hierro líquido impuro, y no echar de menos la energía empleada.</p>
<p>Toda la energía que podremos usar por siempre y siempre y siempre.</p>
<p>Lupov ladeó la cabeza. Tenía el hábito de hacerlo cuando quería oponerse a lo que oía, y en ese momento quería oponerse; en parte porque había tenido que llevar el hielo y los vasos.</p>
<p>- No para siempre -dijo.</p>
<p>- Ah, vamos, prácticamente para siempre. Hasta que el Sol se apague, Bert.</p>
<p>- Entonces no es para siempre.</p>
<p>- Muy bien, entonces. Durante miles de millones de años. Veinte mil millones, tal vez. ¿Estás satisfecho?</p>
<p>Lupov se pasó los dedos por los escasos cabellos como para asegurarse de que todavía le quedaban algunos y tomó un pequeño sorbo de su bebida.</p>
<p>- Veinte mil millones de años no es ‘para siempre’.</p>
<p>- Bien, pero superará nuestra época ¿verdad?</p>
<p>- También la superarán el carbón y el uranio.</p>
<p>- De acuerdo, pero ahora podemos conectar cada nave espacial individualmente con la Estación Solar, y hacer que vaya y regrese de Plutón un millón de veces sin que tengamos que preocuparnos por el combustible. No puedes hacer eso con carbón y uranio. Pregúntale a Multivac, si no me crees.</p>
<p>- No necesito preguntarle a Multivac. Lo sé. – Entonces deja de quitarle méritos a lo que Multivac ha hecho por nosotros -dijo Adell, malhumorado-. Se portó muy bien.</p>
<p>- ¿Quién dice que no? Lo que yo sostengo es que el Sol no durará  eternamente. Eso es todo lo que digo. Estamos a salvo por veinte mil millones de años, pero ¿y luego? -Lupov apuntó con un dedo tembloroso al otro. – Y no me digas que nos conectaremos con otro Sol.</p>
<p>Durante un rato hubo silencio. Adell se llevaba la copa a los labios sólo de vez en cuando, y los ojos de Lupov se cerraron lentamente. Descansaron.</p>
<p>De pronto Lupov abrió los ojos.</p>
<p>- Piensas que nos conectaremos con otro Sol cuando el nuestro muera, ¿verdad?</p>
<p>- No estoy pensando nada.</p>
<p>- Seguro que estás pensando. Eres malo en lógica, ése es tu problema. Eres</p>
<p>como ese tipo del cuento a quien lo soprendió un chaparrón, corrió a refugiarse en un monte y se paró bajo un árbol. No se preocupaba porque pensaba que cuando un árbol estuviera totalmente mojado, simplemente iría a guarecerse bajo otro.</p>
<p>- Entiendo -dijo Adell-, no grites. Cuando el Sol muera, las otras estrellas habrán muerto también.</p>
<p>- Por supuesto -murmuró Lupov-. Todo comenzó con la explosión cósmica original, fuera lo que fuese, y todo terminará cuando todas las estrellas se extingan. Algunas se agotan antes que otras. Por Dios, los gigantes no durarán cien millones de años. El Sol durará veinte mil millones de años y tal vez las enanas durarán cien mil millones por mejores que sean. Pero en un trillón de años estaremos a oscuras. La entropía tiene que incrementarse al máximo, eso es todo.</p>
<p>- Sé todo lo que hay que saber sobre la entropía -dijo Adell, tocado en su amor propio.</p>
<p>- ¡Qué vas a saber!</p>
<p>- Sé tanto como tú.</p>
<p>- Entonces sabes que todo se extinguirá algún día.</p>
<p>- Muy bien. ¿Quién dice que no?</p>
<p>- Tú, grandísimo tonto. Dijiste que teníamos toda la energía que necesitábamos, para siempre. Dijiste ‘para siempre’.</p>
<p>Esa vez le tocó a Adell oponerse.</p>
<p>- Tal vez podamos reconstruir las cosas algún día.</p>
<p>- Nunca.</p>
<p>- ¿Por qué no? Algún día.</p>
<p>- Nunca.</p>
<p>- Pregúntale a Multivac.</p>
<p>- Pregúntale tú a Multivac. Te desafío. Te apuesto cinco dólares a que no es posible.</p>
<p>Adell estaba lo suficientemente borracho como para intentarlo y lo suficientemente sobrio como para traducir los símbolos y operaciones necesarias para formular la pregunta que, en palabras, podría haber correspondido a esto: ¿Podrá la humanidad algún día, sin el gasto neto de energía, devolver al Sol toda su juventud aún después que haya muerto de viejo?</p>
<p>O tal vez podría reducirse a una pregunta más simple, como ésta: ¿Cómo puede disminuirse masivamente la cantidad neta de entropía del universo?</p>
<p>Multivac enmudeció. Los lentos resplandores oscuros cesaron, los clicks distantes de los transmisores terminaron.</p>
<p>Entonces, mientras los asustados técnicos sentían que ya no podían contener más el aliento, el teletipo adjunto a la computadora cobró vida repentinamente.</p>
<p>Aparecieron cinco palabras impresas: DATOS INSUFICIENTES PARA RESPUESTA ESCLARECEDORA.</p>
<p>- No hay apuesta -murmuró Lupov. Salieron apresuradamente.</p>
<p> A la mañana siguiente, los dos, con dolor de cabeza y la boca pastosa, habían olvidado el incidente.</p>
<p>—————</p>
<p>Jerrodd, Jerrodine y Jerrodette I y II observaban la imagen estrellada en el</p>
<p>visiplato mientras completaban el pasaje por el hiperespacio en un lapso fuera delas dimensiones del tiempo. Inmediatamente, el uniforme de polvo de estrellas dio paso al predominio de un único disco de mármol, brillante, centrado.</p>
<p>- Es X-23 – dijo Jerrodd con confianza. Sus manos delgadas se entrelazaron con fuerza detrás de su espalda y los nudillos se pusieron blancos.</p>
<p>Las pequeñas Jerrodettes, niñas ambas, habían experimentado el pasaje por el hiperespacio por primera vez en su vida. Contuvieron sus risas y se persiguieron locamente alrededor de la madre, gritando:</p>
<p>- Hemos llegado a X-23… hemos llegado a X-23… hemos llegado a X-23… hemos llegado…</p>
<p>- Tranquilas, niñas -dijo rápidamente Jerrodine-. ¿Estás seguro, Jerrodd?</p>
<p>- ¿De qué hay que estar seguro? -preguntó Jerrodd, echando una mirada al tubo de metal justo debajo del techo, que ocupaba toda la longitud de la habitación y desaparecía a través de la pared en cada extremo. Tenía la misma longitud que la nave.</p>
<p>Jerrodd sabía poquísimo sobre el grueso tubo de metal excepto que se llamaba Microvac, que uno le hacía preguntas si lo deseaba; que aunque uno no se las hiciera de todas maneras cumplía con su tarea de conducir la nave hacia un destino prefijado, de abastecerla de energía desde alguna de las diversas estaciones de Energía Subgaláctica y de computar las ecuaciones para los saltos hiperespaciales.</p>
<p>Jerrodd y su familia no tenían otra cosa que hacer sino esperar y vivir en los cómodos sectores residenciales de la nave.</p>
<p>Cierta vez alguien le había dicho a Jerrodd, que el ‘ac’ al final de ‘Microvac’ quería decir ‘computadora análoga’ en inglés antiguo, pero estaba a punto de olvidar incluso eso.</p>
<p>Los ojos de Jerrodine estaban húmedos cuando miró el visiplato.</p>
<p>- No puedo evitarlo. Me siento extraña al salir de la Tierra.</p>
<p>- ¿Por qué, caramba? -preguntó Jerrodd-. No teníamos nada allí. En X-23 tendremos todo. No estarás sola. No serás una pionera. Ya hay un millón de personas en ese planeta. Por Dios, nuestros bisnietos tendrán que buscar nuevos mundos porque llegará el día en que X-23 estará superpoblado. -Luego agregó, despues de una pausa reflexiva: – Te aseguro que es una suerte que las computadoras hayan desarrollado viajes interestelares, considerando el ritmo al que aumenta la raza.</p>
<p>- Lo sé, lo sé -respondió Jerrodine con tristeza.</p>
<p>Jerrodette Ie dijo de inmediato:</p>
<p>- Nuestra Microvac es la mejor Microvac del mundo.</p>
<p>- Eso creo yo también -repuso Jerrodd, desordenándole el pelo.</p>
<p>Era realmente una sensación muy agradable tener una Microvac propia y Jerrodd estaba contento de ser parte de su generación y no de otra. En la juventud de su padre las únicas computadoras eran unas enormes máquinas que ocupaban un espacio de ciento cincuenta kilómetros cuadrados. Sólo había una por planeta. Se llamaban ACs Planetarias. Durante mil años habían crecido constantemente en tamaño y luego, de pronto, llegó el refinamiento. En lugar de transistores hubo válvulas moleculares, de manera que hasta la AC Planetaria más grande podía colocarse en una nave espacial y ocupar sólo la mitad del espacio disponible.</p>
<p>Jerrodd se sentía eufórico siempre que pensaba que su propia Microvac personal era muchísimo más compleja que la antigua y primitiva Multivac que por primera vez había domado al Sol, y casi tan complicada como una AC Planetaria de la Tierra (la más grande) que por primera vez resolvió el problema del viaje hiperespacial e hizo posibles los viajes a las estrellas. – Tantas estrellas, tantos planetas -suspiró Jerrodine, inmersa en sus propios pensamientos-. Supongo que las familias seguirán emigrando siempre a nuevos planetas, tal como lo hacemos nosotros ahora.</p>
<p>- No siempre -respondió Jerrodd, con una sonrisa-. Todo esto terminará algún día, pero no antes de que pasen billones de años. Muchos billones. Hasta las estrellas se extinguen, ¿sabes? Tendrá que aumentar la entropía.</p>
<p>- ¿Qué es la entropía, papá? -preguntó Jerrodette II con voz aguda.</p>
<p>- Entropía, querida, es sólo una palabra que significa la cantidad de desgaste del universo. Todo se desgasta, como sabrás, por ejemplo tu pequeño robot walkietalkie, ¿recuerdas?</p>
<p>- ¿No puedes ponerle una nueva unidad de energía, como a mi robot?</p>
<p>- Las estrellas son unidades de energía, querida. Una vez que se extinguen, ya no hay más unidades de energía.</p>
<p>Jerrodette Ie lanzó un chillido de inmediato.</p>
<p>- No las dejes, papá. No permitas que las estrellas se extingan.</p>
<p>- Mira lo que has hecho -susurró Jerrodine, exasperada. – ¿Cómo podía saber que iba a asustarla? -respondió Jerrodd también en un susurro.</p>
<p>- Pregúntale a la Microvac -gimió Jerrodette I-. Pregúntale cómo volver a encender las estrellas.</p>
<p>- Vamos -dijo Jerrodine-. Con eso se tranquilizarán. -(Jerrodette II ya se estaba echando a llorar, también).</p>
<p>Jerrodd se encogió de hombros.</p>
<p>- Ya está bien, queridas. Le preguntaré a Microvac. No se preocupen, ella nos lo dirá.</p>
<p>Le preguntó a la Microvac, y agregó rápidamente:</p>
<p>- Imprimir la respuesta.</p>
<p>Jerrodd retiró la delgada cinta de celufilm y dijo alegremente: – Miren, la Microvac dice que se ocupará de todo cuando llegue el momento, y que no se preocupen.</p>
<p>Jerrodine dijo:</p>
<p>- Y ahora, niñas, es hora de acostarse. Pronto estaremos en nuestro nuevo hogar.</p>
<p>Jerrodd leyó las palabras en el celufilm nuevamente antes de destruirlo: DATOS INSUFICIENTES PARA RESPUESTA ESCLARECEDORA.</p>
<p>Se encogió de hombros y miró el visiplato. El X-23 estaba cerca.</p>
<p>—————</p>
<p>VJ-23X de Lameth miró las negras profundidades del mapa tridimensional en pequeña escala de la Galaxia y dijo:</p>
<p>- ¿No será una ridiculez que nos preocupe tanto la cuestión?</p>
<p>MQ-17J de Nicron sacudió la cabeza.</p>
<p>- Creo que no. Sabes que la Galaxia estará llena en cinco años con el actual ritmo de expansión.</p>
<p>Los dos parecían jóvenes de poco más de veinte años. Ambos eran altos y de formas perfectas.</p>
<p>- Sin embargo, dijo VJ-23X- me resisto a presentar un informe pesimista al Consejo Galáctico.</p>
<p>- Yo no pensaría en presentar ningún otro tipo de informe. Tenemos que inquietarlos un poco. No hay otro remedio.</p>
<p>VJ-23X suspiró.</p>
<p>- El espacio es infinito. Hay cien billones de galaxias disponibles.</p>
<p>- Cien billones no es infinito, y cada vez se hace menos infinito. ¡Piénsalo! Hace veinte mil años, la humanidad resolvió por primera vez el problema de utilizar energía estelar, y algunos siglos después se hicieron posibles los viajes interestelares. A la humanidad le llevó un millón de años llenar un pequeño mundo y luego sólo quince mil años llenar el resto de la Galaxia. Ahora la población se duplica cada diez años…</p>
<p>VJ-23X lo interrumpió.</p>
<p>- Eso debemos agradecérselo a la inmnortalidad.</p>
<p>- Muy bien. La inmortalidad existe y debemos considerarla. Admito que esta inmortalidad tiene su lado complicado. La galáctica AC nos ha solucionado muchos problemas, pero al resolver el problema de evitar la vejez y la muerte, anuló todas las otras cuestiones.</p>
<p>- Sin embargo no creo que desees abandonar la vida.</p>
<p>- En absoluto -saltó MQ-17J, y luego se suavizó de inmediato-. No todavía. No soy tan viejo. ¿Cuántos años tienes tú?</p>
<p>- Doscientos veintitrés. ¿Y tú?</p>
<p>- Yo todavía no tengo doscientos. Pero, volvamos a lo que decía. La población se duplica cada diez años. Una vez que se llene esta galaxia, habremos llenado otra en diez años. Diez años más y habremos llenado dos más. Otra década, cuatro más. En cien años, habremos llenado mil galaxias; en mil años, un millón de galaxias. En diez mil años, todo el universo conocido. Y entonces, ¿qué?</p>
<p>VJ-23X dijo:</p>
<p>- Como problema paralelo, está el del transporte. Me pregunto cuántas unidades de energía solar se necesitarán para trasladar galaxias de individuos de una galaxia a la siguiente.</p>
<p>- Muy buena observación. La humanidad ya consume dos unidades de energía solar por año.</p>
<p>- La mayor parte de esta energía se desperdicia. Al fin y al cabo, nuestra propia galaxia sola gasta mil unidades de energía solar por año, y nosotros solamente usamos dos de ellas.</p>
<p>- De acuerdo, pero aún con una eficiencia de un cien por ciento, sólo podemos postergar el final. Nuestras necesidades energéticas crecen en progresión geométrica, y a un ritmo mayor que nuestra población. Nos quedaremos sin energía todavía más rápido que sin galaxias. Muy buena observación. Muy, muy buena observación.</p>
<p>- Simplemente tendremos que construir nuevas estrellas con gas interestelar.</p>
<p>- ¿O con calor disipado? -preguntó MQ-17J, con tono sarcástico.</p>
<p>- Puede haber alguna forma de revertir la entropía. Tenemos que preguntárselo a la Galáctica AC.</p>
<p>VJ-23X no hablaba realmente en serio, pero MQ-17J sacó su contacto AC del bolsillo y lo colocó sobre la mesa frente a él.</p>
<p>- No me faltan ganas -dijo-. Es algo que la raza humana tendrá que enfrentar algún día.</p>
<p>Miró sombríamente su pequeño contacto AC. Era un objeto de apenas cinco centímetros cúbicos, nada en sí mismo, pero estaba conectado a través del hiperespacio con la gran Galáctica AC que servía a toda la humanidad y, a su vez era parte integral suya.</p>
<p>MQ-17J hizo una pausa para preguntarse si algún día, en su vida inmortal, llegaría a ver la Galáctica AC. Era un pequeño mundo propio, una telaraña de rayos de energía que contenía la materia dentro de la cual las oleadas de los planos medios ocupaban el lugar de las antiguas y pesadas válvulas moleculares. Sin embargo, a pesar de esos funcionamientos subetéreos, se sabía que la Galáctica AC tenía mil diez metros de ancho.</p>
<p>Repentinamente, MQ-17J preguntó a su contacto AC:</p>
<p>- ¿Es posible revertir la entropía?</p>
<p>VJ-23X, sobresaltado, dijo de inmediato:</p>
<p>- Ah, mira, realmente yo no quise decir que tenías que preguntar eso.</p>
<p>- ¿Por qué no?</p>
<p>- Los dos sabemos que la entropía no puede revertirse. No puedes volver a convertir el humo y las cenizas en un árbol.</p>
<p>- ¿Hay árboles en tu mundo? -preguntó MQ-17J.</p>
<p>El sonido de la Galáctica AC los sobresaltó y les hizo guardar silencio. Se oyó su voz fina y hermosa en el contacto AC en el escritorio. Dijo: DATOS INSUFICIENTES PARA RESPUESTA ESCLARECEDORA.</p>
<p>VJ-23X dijo:</p>
<p>- ¡Ves!</p>
<p>Entonces los dos hombres volvieron a la pregunta del informe que tenían que hacer para el Consejo Galáctico.</p>
<p> ————</p>
<p>La mente de Zee Prime abarcó la nueva galaxia con un leve interés en los incontables racimos de estrellas que la poblaban. Nunca había visto eso antes.</p>
<p>¿Alguna vez las vería todas? Tantas estrellas, cada una con su carga de</p>
<p>humanidad… una carga que era casi un peso muerto. Cada vez más, la verdadera esencia del hombre había que encontrarla allá afuera, en el espacio.</p>
<p>¡En las mentes, no en los cuerpos! Los cuerpos inmortales permanecían en los planetas, suspendidos sobre los eones. A veces despertaban a una actividad material pero eso era cada vez más raro. Pocos individuos nuevos nacían para unirse a la multitud increíblemente poderosa, pero, ¿qué importaba? Había poco lugar en el universo para nuevos individuos.</p>
<p>Zee Prime despertó de su ensoñación al encontrarse con los sutiles manojos de otra mente.</p>
<p>- Soy Zee Prime. ¿Y tú?</p>
<p>- Soy Dee Sub Wun. ¿Tu galaxia?</p>
<p>- Sólo la llamamos Galaxia. ¿Y tú?</p>
<p>- Llamamos de la misma manera a la nuestra. Todos los hombres llaman Galaxia a su galaxia, y nada más. ¿Por qué será?</p>
<p>- Porque todas las galaxias son iguales.</p>
<p>- No todas. En una galaxia en particular debe de haberse originado la raza humana. Eso la hace diferente.</p>
<p>Zee Prime dijo:</p>
<p>- ¿En cuál?</p>
<p>- No sabría decirte. La Universal AC debe estar enterada.</p>
<p>- ¿Se lo preguntamos? De pronto tengo curiosidad por saberlo.</p>
<p>Las percepciones de Zee Prime se ampliaron hasta que las galaxias mismas se encogieron y se convirtieron en un polvo nuevo, más difuso, sobre un fondo mucho más grande. Tantos cientos de billones de galaxias, cada una con sus seres inmortales, todas llevando su carga de inteligencias, con mentes que vagaban libremente por el espacio. Y sin embargo una de ellas era única entre todas por ser la Galaxia original. Una de ellas tenía en su pasado vago y distante, un período en que había sido la única galaxia poblada por el hombre.</p>
<p>Zee Prime se consumía de curiosidad por ver esa galaxia y gritó:</p>
<p>- ¡Universal AC! ¿En qué galaxia se originó el hombre?</p>
<p>La Universal AC oyó, porque en todos los mundos tenía listos sus receptores, y cada receptor conducía por el hiperespacio a algún punto desconocido donde la Universal AC se mantenía independiente.</p>
<p>Zee Prime sólo sabía de un hombre cuyos pensamientos habían penetrado a distancia sensible de la Universal AC, y sólo informó sobre un globo brillante, de sesenta centímetros de diámetro, difícil de ver.</p>
<p>- ¿Pero cómo puede ser eso toda la Universal AC? -había preguntado Zee Prime.</p>
<p>La mayor parte -fue la respuesta- está en el hiperespacio. No puedo imaginarme en qué forma está allí. Nadie podía imaginarlo, porque hacía mucho que había pasado el día- y eso Zee Prime lo sabía- en que algún hombre tuvo parte en construir la Universal AC. Cada Universal AC diseñaba y construía a su sucesora. Cada una, durante su existencia de un millón de años o más, acumulaba la información necesaria como para construir una sucesora mejor, más intrincada, más capaz en la cual dejar sumergido y almacenado su propio acopio de información e individualidad.</p>
<p>La Universal AC interrumpió los pensamientos erráticos de Zee Prime, no con palabras, sino con directivas. La mentalidad de Zee Prime fue dirigida hacia un difuso mar de Galaxias donde una en particular se agrandaba hasta convertirse en estrellas. Llegó un pensamiento, infinitamente distante, pero infinitamente claro.</p>
<p>ÉSTA ES LA GALAXIA ORIGINAL DEL HOMBRE.</p>
<p>Pero era igual, al fin y al cabo, igual que cualquier otra, y Zee Prime resopló de desilusión.</p>
<p>Dee Sub Wun, cuya mente había acompañado a Zee Prime, dijo de pronto:</p>
<p>- ¿Y una de estas estrellas es la estrella original del hombre?</p>
<p>La Universal AC respondió: LA ESTRELLA ORIGINAL DEL HOMBRE SE HA HECHO NOVA. ES UNA ENANA BLANCA.</p>
<p>- ¿Los hombres que la habitaban murieron? -preguntó Zee Prime, sobresaltado y sin pensar.</p>
<p>La Universal AC respondió: COMO SUCEDE EN ESTOS CASOS UN NUEVO MUNDO PARA SUS CUERPOS FÍSICOS FUE CONSTRUIDO EN EL TIEMPO.</p>
<p>- Sí, por supuesto -dijo Zee Prime, pero aún así lo invadió una sensación de pérdida. Su mente dejó de centrarse en la Galaxia original del hombre, y le permitió volver y perderse en pequeños puntos nebulosos. No quería volver a verla.</p>
<p>Dee Sub Wun dijo:</p>
<p>- ¿Qué sucede?</p>
<p>- Las estrellas están muriendo. La estrella original ha muerto.</p>
<p>- Todas deben morir. ¿Por qué no?</p>
<p>- Pero cuando toda la energía se haya agotado, nuestros cuerpos finalmente morirán, y tú y yo con ellos.</p>
<p>- Llevará billones de años.</p>
<p>- No quiero que suceda, ni siquiera dentro de billones de años. ¡Universal AC!</p>
<p>¿Cómo puede evitarse que las estrellas mueran?</p>
<p>Dee Sub Wun dijo, divertido:</p>
<p>- Estás preguntando cómo podría revertirse la dirección de la entropía.</p>
<p>Y la Universal AC respondió: TODAVÍA HAY DATOS INSUFICIENTES PARA UNA RESPUESTA ESCLARECEDORA.</p>
<p>Los pensamientos de Zee Prime volaron a su propia galaxia. Dejó de pensar en Dee Sub Wun, cuyo cuerpo podría estar esperando en una galaxia a un trillón de años luz de distancia, o en la estrella siguiente a la de Zee Prime. No importaba.</p>
<p>Con aire desdichado, Zee Prime comenzó a recoger hidrógeno interestelar con el cual construir una pequeña estrella propia. Si las estrellas debían morir alguna vez, al menos podrían construirse algunas.</p>
<p>—————</p>
<p>El Hombre, mentalmente, era uno solo, y estaba conformado por un trillón de trillones de cuerpos sin edad, cada uno en su lugar, cada uno descansando, tranquilo e incorruptible, cada uno cuidado por autómatas perfectos, igualmente incorruptibles, mientras las mentes de todos los cuerpos se fusionaban libremente entre sí, sin distinción.</p>
<p>El Hombre dijo:</p>
<p>- El universo está muriendo.</p>
<p>El Hombre miró a su alrededor a las galaxias cada vez más oscuras. Las estrellas gigantes, muy gastadoras, se habían ido hace rato, habían vuelto a lo más oscuro de la oscuridad del pasado distante. Casi todas las estrellas eran enanas blanca, que finalmente se desvanecían.</p>
<p>Se habían creado nuevas estrellas con el polvo que había entre ellas, algunas por procesos naturales, otras por el Hombre mismo, y también se estaban apagando.</p>
<p>Las enanas blancas aún podían chocar entre ellas, y de las poderosas fuerzas así liberadas se construirían nuevas estrellas, pero una sola estrella por cada mil estrellas enanas blancas destruidas, y también éstas llegarían a su fin.</p>
<p>El Hombre dijo:</p>
<p>- Cuidadosamente administrada y bajo la dirección de la Cósmica AC, la energía que todavía queda en todo el universo, puede durar billones de años. Pero aún así eventualmente todo llegará a su fin. Por mejor que se la administre, por más que se la racione, la energía gastada desaparece y no puede ser repuesta. La entropía aumenta continuamente.</p>
<p>El Hombre dijo:</p>
<p>- ¿Es posible no revertir la entropía? Preguntémosle a la Cósmica AC.</p>
<p>La AC los rodeó pero no en el espacio. Ni un solo fragmento de ella estaba en el espacio. Estaba en el hiperespacio y hecha de algo que no era materia ni energía.</p>
<p>La pregunta sobre su tamaño y su naturaleza ya no tenía sentido comprensible para el Hombre.</p>
<p>- Cósmica AC -dijo el Hombre- ¿cómo puede revertirse la entropía?</p>
<p>La Cósmica AC dijo: LOS DATOS SON TODAVÍA INSUFICIENTES PARA UNA RESPUESTA ESCLARECEDORA.</p>
<p>El Hombre ordenó: – Recoge datos adicionales.</p>
<p>La Cósmica AC dijo: LO HARÉ. HACE CIENTOS DE BILLONES DE AÑOS QUE LO HAGO. MIS PREDECESORES Y YO HEMOS ESCUCHADO MUCHAS VECES ESTA PREGUNTA. TODOS LOS DATOS QUE TENGO SIGUEN SIENDO INSUFICIENTES.</p>
<p>- ¿Llegará el momento -preguntó el Hombre- en que los datos sean suficientes o el problema es insoluble en todas las circunstancias concebibles?</p>
<p>La Cósmica AC respondió: NINGÚN PROBLEMA ES INSOLUBLE EN TODAS LAS CIRCUNSTANCIAS CONCEBIBLES.</p>
<p>El Hombre preguntó:</p>
<p>- ¿Cuándo tendrás suficientes datos como para responder a la pregunta?</p>
<p>La Cósmica AC respondió: LOS DATOS SON TODAVÍA INSUFICIENTES PARA UNA RESPUESTA ESCLARECEDORA.</p>
<p>- ¿Seguirás trabajando en eso? -preguntó el Hombre.</p>
<p>La Cósmica AC respondió:</p>
<p>- SÍ. El Hombre dijo:</p>
<p>- Esperaremos.</p>
<p>Las estrellas y las galaxias murieron y se convirtieron en polvo, y el espacio se volvió negro después de tres trillones de años de desgaste.</p>
<p>Uno por uno, el Hombre se fusionó con la AC, cada cuerpo físico perdió su identidad mental en forma tal que no era una pérdida sino una ganancia.</p>
<p>La última mente del Hombre hizo una pausa antes de la fusión, contemplando un espacio que sólo incluía la borra de la última estrella oscura y nada aparte de esa materia increíblemente delgada, agitada al azar por los restos de un calor que se gastaba, asintóticamente, hasta llegar al cero absoluto.</p>
<p>El Hombre dijo:</p>
<p>- AC, ¿es éste el final? ¿Este caos no puede ser revertido al universo una vez más? ¿Esto no puede hacerse?</p>
<p>AC respondió: LOS DATOS SON TODAVÍA INSUFICIENTES PARA UNA RESPUESTA ESCLARECEDORA.</p>
<p>La última mente del Hombre se fusionó y sólo AC existió en el hiperespacio.</p>
<p>—————</p>
<p>La materia y la energía se agotaron y con ellas el espacio y el tiempo. Hasta AC existía solamente para la última pregunta que nunca había sido respondida desde la época en que dos técnicos en computación medio alcoholizados, tres trillones de años antes, formularon la pregunta en la computadora que era para AC mucho menos de lo que para un hombre el Hombre.</p>
<p>Todas las otras preguntas habían sido contestadas, y hasta que esa última pregunta fuera respondida también, AC no podría liberar su conciencia.</p>
<p>Todos los datos recogidos habían llegado al fin. No quedaba nada para recoger.</p>
<p>Pero toda la información reunida todavía tenía que ser completamente correlacionada y unida en todas sus posibles relaciones.</p>
<p>Se dedicó un intervalo sin tiempo a hacer esto.</p>
<p>Y sucedió que AC aprendió cómo revertir la dirección de la entropía.</p>
<p>Pero no había ningún Hombre a quien AC pudiera dar una respuesta a la última pregunta. No había materia. La respuesta -por demostración- se ocuparía de eso también.</p>
<p>Durante otro intervalo sin tiempo, AC pensó en la mejor forma de hacerlo.</p>
<p>Cuidadosamente, AC organizó el programa.</p>
<p>La conciencia de AC abarcó todo lo que alguna vez había sido un universo y pensó en lo que en ese momento era el caos.</p>
<p>Paso a paso, había que hacerlo.</p>
<p>Y AC dijo:</p>
<p>¡HÁGASE LA LUZ!</p>
<p>Y la luz se hizo…</p>
<p>—————</p>
<p><a href="img/b05d197985.jpg"><img alt="Hágase la luz" class="aligncenter size-medium wp-image-191" height="240" loading="lazy" src="img/ba5269a429.jpg" title="Hágase la luz" width="300"/></a></p>
<p class="akst_link">
</p>
<p class="nk-meta">Publicado en nomikos.info · recuperado de <a href="https://web.archive.org/web/20090709133543/http://nomikos.info/2009/03/04/la-ultima-pregunta-isaac-asimov.html">Wayback Machine</a> (página archivada) · <a href="../../2009.html">más posts de 2009</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2009-03-01-recuperacion-de-archivos-borrados-en-linux-y-como-convertir-un-sistema-de-archivos-ufs-de-ext3-a-ext2/index.html">← Recuperación de archivos borrados en linux y cómo convertir un sistema de archivos UFS de ext3 a ext2</a><a class="next" href="../2009-03-09-que-es-el-trackback/index.html">Trackbacks, qué, cómo y porqué →</a></nav>
</div>
