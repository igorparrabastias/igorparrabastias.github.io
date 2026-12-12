---
title: "jQuery: test de captcha super simple para formularios web."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a class="on" href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">Nov</span><span class="d">5</span><span class="y">2010</span></div><h1 class="nk-title">jQuery: test de captcha super simple para formularios web.<small>5 de noviembre de 2010 · nomikos.org</small></h1></div>
<div class="nk-story">
<p><a href="img/e611311d94.png"><img alt="" class="alignleft size-full wp-image-2096" height="260" loading="lazy" src="img/e611311d94.png" title="jquery-captcha" width="336"/></a></p>
<p>Los test de <a href="http://es.wikipedia.org/wiki/Captcha">captcha</a> diferencian entre humanos y máquinas. Particularmente en programación web nos ayudarán a diferenciar entre humanos y spambots y en alguna medida entre humanos sobrios y humanos borrachos.</p>
<p><br style="clear:both"/></p>
<p>Los spambots son programas autónomos que rastrean páginas web en busca de formularios, rellenan etiquetas de tipo <em>textarea</em> con su bazofia y los envían.</p>
<p>Luego, implementar un test de captcha aun uno tan simple como este, minimizará o anulará el spam dirigido a tus formularios web. </p>
<p>NOTA: Esta implementación no es segura en modo alguno, más aun mostrando como se realiza. Pero esto no debe desanimarte para usarlo. Los spambots así como la mayoría de los virus son hechos bajo presunciones generales y su efectividad está basada en la densidad de ataques. Te aseguro este que tendrá un buen desempeño. Y si no lo mejoramos.<br/>
<span id="more-2004"></span></p>
<h2>Formulario</h2>
<p>Aquí lo importante son los 3 identificadores id=”NOMIKOS_…” que por supuesto puedes cambiar (en el formulario y en el script que viene a continuación deben corresponderse)</p>
<div class="codecolorer-container html4strict blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/></div></td><td><div class="html4strict codecolorer"><span class="sc2">&lt;<a href="http://december.com/html/4/element/form.html"><span class="kw2">form</span></a> <span class="kw3">id</span><span class="sy0">=</span><span class="st0">"NOMIKOS_FORM_COMMENT"</span> <span class="kw3">method</span><span class="sy0">=</span><span class="st0">"post"</span> <span class="kw3">action</span><span class="sy0">=</span><span class="st0">""</span>&gt;</span><br/>
    <span class="sc2">&lt;<a href="http://december.com/html/4/element/textarea.html"><span class="kw2">textarea</span></a> <span class="kw3">name</span><span class="sy0">=</span><span class="st0">"comment_body"</span>&gt;&lt;<span class="sy0">/</span><a href="http://december.com/html/4/element/textarea.html"><span class="kw2">textarea</span></a>&gt;</span><br/>
    <span class="sc2">&lt;<a href="http://december.com/html/4/element/p.html"><span class="kw2">p</span></a>&gt;</span><br/>
        Test captcha:<br/>
        <span class="sc2">&lt;<a href="http://december.com/html/4/element/br.html"><span class="kw2">br</span></a> <span class="sy0">/</span>&gt;</span><br/>
        <span class="sc2">&lt;<a href="http://december.com/html/4/element/span.html"><span class="kw2">span</span></a> <span class="kw3">id</span><span class="sy0">=</span><span class="st0">"NOMIKOS_CAPTCHA_TEXT"</span>&gt;</span>1 + 1<span class="sc2">&lt;<span class="sy0">/</span><a href="http://december.com/html/4/element/span.html"><span class="kw2">span</span></a>&gt;</span> = <br/>
        <span class="sc2">&lt;<a href="http://december.com/html/4/element/input.html"><span class="kw2">input</span></a> <span class="kw3">type</span><span class="sy0">=</span><span class="st0">"text"</span> <span class="kw3">id</span><span class="sy0">=</span><span class="st0">"NOMIKOS_CAPTCHA_TEST"</span>&gt;</span><br/>
    <span class="sc2">&lt;<span class="sy0">/</span><a href="http://december.com/html/4/element/p.html"><span class="kw2">p</span></a>&gt;</span><br/>
    <span class="sc2">&lt;<a href="http://december.com/html/4/element/input.html"><span class="kw2">input</span></a> <span class="kw3">name</span><span class="sy0">=</span><span class="st0">"submit"</span> <span class="kw3">type</span><span class="sy0">=</span><span class="st0">"submit"</span> <span class="kw3">value</span><span class="sy0">=</span><span class="st0">"Enviar"</span> <span class="sy0">/</span>&gt;</span><br/>
<span class="sc2">&lt;<span class="sy0">/</span><a href="http://december.com/html/4/element/form.html"><span class="kw2">form</span></a>&gt;</span></div></td></tr></tbody></table></div>
<h2>Código jQuery</h2>
<p>Sencillamente generamos dos números aleatorios que mostramos al usuario para que introduzca su suma en el formulario.</p>
<p>Pon especial atención en la variable <em>nmax</em>. Un valor de 5 asegurará no ofrecer sumas mayores a 10.<br/>
Una regla básica en programación es esperar usuarios con condiciones mínimas en todos los aspectos. Por ejemplo en test captcha basados en imagenes los usuarios deben poder re-generarlo hasta que puedan interpretar correctamente la imagen. Los más completos dan más alternativas como test captcha auditivos.</p>
<p>En nuestro caso no esperamos que nuestros usuarios puedan sumar con números mayores a 5.</p>
<div class="codecolorer-container javascript blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/>12<br/>13<br/>14<br/>15<br/>16<br/>17<br/>18<br/>19<br/>20<br/></div></td><td><div class="javascript codecolorer">jQuery<span class="br0">(</span>document<span class="br0">)</span>.<span class="me1">ready</span><span class="br0">(</span><span class="kw2">function</span><span class="br0">(</span>$<span class="br0">)</span> <span class="br0">{</span><br/>
    <span class="kw2">var</span> text <span class="sy0">=</span> <span class="st0">'1 + 1'</span><span class="sy0">;</span><br/>
    <span class="kw2">var</span> test <span class="sy0">=</span> <span class="nu0">2</span><span class="sy0">;</span><br/>
    <span class="kw2">var</span> nmax <span class="sy0">=</span> <span class="nu0">5</span><span class="sy0">;</span> <span class="co1">// número máximo</span><br/>
    <span class="kw2">var</span> n1 <span class="sy0">=</span> Math.<span class="me1">floor</span> <span class="br0">(</span>Math.<span class="me1">random</span><span class="br0">(</span><span class="br0">)</span> <span class="sy0">*</span> nmax <span class="sy0">+</span> <span class="nu0">1</span><span class="br0">)</span><span class="sy0">;</span><br/>
    <span class="kw2">var</span> n2 <span class="sy0">=</span> Math.<span class="me1">floor</span> <span class="br0">(</span>Math.<span class="me1">random</span><span class="br0">(</span><span class="br0">)</span> <span class="sy0">*</span> nmax <span class="sy0">+</span> <span class="nu0">1</span><span class="br0">)</span><span class="sy0">;</span><br/>
    text <span class="sy0">=</span> n1 <span class="sy0">+</span> <span class="st0">' + '</span> <span class="sy0">+</span> n2<span class="sy0">;</span><br/>
    test <span class="sy0">=</span> n1 <span class="sy0">+</span> n2<span class="sy0">;</span><br/>
    $<span class="br0">(</span><span class="st0">'#NOMIKOS_CAPTCHA_TEXT'</span><span class="br0">)</span>.<span class="me1">html</span><span class="br0">(</span>text<span class="br0">)</span><span class="sy0">;</span><br/>
    <br/>
    $<span class="br0">(</span><span class="st0">"#NOMIKOS_FORM_COMMENT"</span><span class="br0">)</span>.<span class="me1">submit</span><span class="br0">(</span><span class="kw2">function</span><span class="br0">(</span><span class="br0">)</span> <span class="br0">{</span><br/>
        <span class="kw1">if</span> <span class="br0">(</span>$<span class="br0">(</span><span class="st0">'#NOMIKOS_CAPTCHA_TEST'</span><span class="br0">)</span>.<span class="me1">val</span><span class="br0">(</span><span class="br0">)</span> <span class="sy0">!=</span> test<span class="br0">)</span><br/>
        <span class="br0">{</span><br/>
            <span class="kw3">alert</span><span class="br0">(</span><span class="st0">'Por favor resuelva el test captcha.'</span><span class="br0">)</span><span class="sy0">;</span><br/>
<br/>
            <span class="co1">// bloquear el envío retornando falso</span><br/>
            <span class="kw1">return</span> <span class="kw2">false</span><span class="sy0">;</span><br/>
        <span class="br0">}</span><br/>
    <span class="br0">}</span><span class="br0">)</span><span class="sy0">;</span>    <br/>
<span class="br0">}</span><span class="br0">)</span><span class="sy0">;</span></div></td></tr></tbody></table></div>
<h2>Explicación</h2>
<p>Este script bloquea el envío del formulario mientras el usuario no lo rellene con la suma correcta de los dos números aleatoriamente generados.<br/>
Como un spambot no sabe que esperamos esta operación y menos aún, ni siquiera interpreta la suma de números como una operación matemática sino tan sólo como texto, no logrará enviar el formulario. QED.</p>
<h2>Mi primer script con jQuery</h2>
<p>Claro que sí. Me ha parecido que este es un buen ejemplo de una implementación sencilla usando jQuery. Copia y pega y empieza a experimentar.</p>
<div class="codecolorer-container html4strict blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/>12<br/>13<br/>14<br/>15<br/>16<br/>17<br/>18<br/>19<br/>20<br/>21<br/>22<br/>23<br/>24<br/>25<br/>26<br/>27<br/>28<br/>29<br/>30<br/>31<br/>32<br/>33<br/>34<br/>35<br/>36<br/>37<br/>38<br/>39<br/>40<br/>41<br/>42<br/>43<br/>44<br/>45<br/>46<br/>47<br/>48<br/>49<br/>50<br/>51<br/>52<br/>53<br/></div></td><td><div class="html4strict codecolorer"><span class="sc2">&lt;<a href="http://december.com/html/4/element/html.html"><span class="kw2">html</span></a>&gt;</span><br/>
    <span class="sc2">&lt;<a href="http://december.com/html/4/element/head.html"><span class="kw2">head</span></a>&gt;</span><br/>
        <span class="sc2">&lt;<a href="http://december.com/html/4/element/meta.html"><span class="kw2">meta</span></a> <span class="kw3">http-equiv</span><span class="sy0">=</span><span class="st0">"content-type"</span> <span class="kw3">content</span><span class="sy0">=</span><span class="st0">"text/html; charset=utf-8"</span>&gt;</span><br/>
        <span class="sc2">&lt;<a href="http://december.com/html/4/element/script.html"><span class="kw2">script</span></a> <span class="kw3">type</span><span class="sy0">=</span><span class="st0">"text/javascript"</span> <span class="kw3">src</span><span class="sy0">=</span><span class="st0">"jquery.js"</span>&gt;&lt;<span class="sy0">/</span><a href="http://december.com/html/4/element/script.html"><span class="kw2">script</span></a>&gt;</span><br/>
        <span class="sc2">&lt;<a href="http://december.com/html/4/element/script.html"><span class="kw2">script</span></a> <span class="kw3">type</span><span class="sy0">=</span><span class="st0">"text/javascript"</span>&gt;</span><br/>
            if (typeof jQuery == 'undefined') {  <br/>
                var msg = '';<br/>
                msg += 'jQuery no se ha cargado. Bájalo desdenn';<br/>
                msg += 'http://docs.jquery.com/Downloading_jQuerynn';<br/>
                msg += 'y guardalo en este mismo directorio como jquery.js';<br/>
                alert(msg);<br/>
            }<br/>
            jQuery(document).ready(function($) {<br/>
                var text = '1 + 1';<br/>
                var test = 2;<br/>
                var nmax = 5;<br/>
                var n1 = Math.floor (Math.random() * nmax + 1);<br/>
                var n2 = Math.floor (Math.random() * nmax + 1);<br/>
                text = n1 + ' + ' + n2;<br/>
                test = n1 + n2;<br/>
                $('#NOMIKOS_CAPTCHA_TEXT').html(text);<br/>
    <br/>
                $("#NOMIKOS_FORM_COMMENT").submit(function() {<br/>
                    if ($('#NOMIKOS_CAPTCHA_TEST').val() != test)<br/>
                    {<br/>
                        alert('Por favor resuelva el test captcha.');<br/>
                        return false;<br/>
                    }<br/>
                });    <br/>
            });<br/>
        <span class="sc2">&lt;<span class="sy0">/</span><a href="http://december.com/html/4/element/script.html"><span class="kw2">script</span></a>&gt;</span><br/>
    <span class="sc2">&lt;<span class="sy0">/</span><a href="http://december.com/html/4/element/head.html"><span class="kw2">head</span></a>&gt;</span><br/>
    <span class="sc2">&lt;<a href="http://december.com/html/4/element/body.html"><span class="kw2">body</span></a>&gt;</span><br/>
        <span class="sc2">&lt;?php</span><br/>
<span class="sc2">        if <span class="br0">(</span>$_POST<span class="br0">)</span> <span class="br0">{</span></span><br/>
<span class="sc2">            echo <span class="st0">'&lt;hr /&gt;</span></span>';<br/>
            echo 'Comentario enviado:';<br/>
            echo "<span class="sc2">&lt;<a href="http://december.com/html/4/element/p.html"><span class="kw2">p</span></a>&gt;</span>{$_POST['comment_body']}<span class="sc2">&lt;<span class="sy0">/</span><a href="http://december.com/html/4/element/p.html"><span class="kw2">p</span></a>&gt;</span>";<br/>
            echo '<span class="sc2">&lt;<a href="http://december.com/html/4/element/hr.html"><span class="kw2">hr</span></a> <span class="sy0">/</span>&gt;</span>';<br/>
        }<br/>
        ?&gt;        <br/>
        <span class="sc2">&lt;<a href="http://december.com/html/4/element/form.html"><span class="kw2">form</span></a> <span class="kw3">id</span><span class="sy0">=</span><span class="st0">"NOMIKOS_FORM_COMMENT"</span> <span class="kw3">method</span><span class="sy0">=</span><span class="st0">"post"</span> <span class="kw3">action</span><span class="sy0">=</span><span class="st0">""</span>&gt;</span><br/>
            <span class="sc2">&lt;<a href="http://december.com/html/4/element/textarea.html"><span class="kw2">textarea</span></a> <span class="kw3">name</span><span class="sy0">=</span><span class="st0">"comment_body"</span>&gt;&lt;<span class="sy0">/</span><a href="http://december.com/html/4/element/textarea.html"><span class="kw2">textarea</span></a>&gt;</span><br/>
            <span class="sc2">&lt;<a href="http://december.com/html/4/element/p.html"><span class="kw2">p</span></a>&gt;</span><br/>
                Test captcha:<br/>
                <span class="sc2">&lt;<a href="http://december.com/html/4/element/br.html"><span class="kw2">br</span></a> <span class="sy0">/</span>&gt;</span><br/>
                <span class="sc2">&lt;<a href="http://december.com/html/4/element/span.html"><span class="kw2">span</span></a> <span class="kw3">id</span><span class="sy0">=</span><span class="st0">"NOMIKOS_CAPTCHA_TEXT"</span>&gt;</span>1 + 1<span class="sc2">&lt;<span class="sy0">/</span><a href="http://december.com/html/4/element/span.html"><span class="kw2">span</span></a>&gt;</span> = <br/>
                <span class="sc2">&lt;<a href="http://december.com/html/4/element/input.html"><span class="kw2">input</span></a> <span class="kw3">type</span><span class="sy0">=</span><span class="st0">"text"</span> <span class="kw3">id</span><span class="sy0">=</span><span class="st0">"NOMIKOS_CAPTCHA_TEST"</span>&gt;</span><br/>
            <span class="sc2">&lt;<span class="sy0">/</span><a href="http://december.com/html/4/element/p.html"><span class="kw2">p</span></a>&gt;</span><br/>
            <span class="sc2">&lt;<a href="http://december.com/html/4/element/input.html"><span class="kw2">input</span></a> <span class="kw3">name</span><span class="sy0">=</span><span class="st0">"submit"</span> <span class="kw3">type</span><span class="sy0">=</span><span class="st0">"submit"</span> <span class="kw3">value</span><span class="sy0">=</span><span class="st0">"Enviar"</span> <span class="sy0">/</span>&gt;</span><br/>
        <span class="sc2">&lt;<span class="sy0">/</span><a href="http://december.com/html/4/element/form.html"><span class="kw2">form</span></a>&gt;</span><br/>
    <span class="sc2">&lt;<span class="sy0">/</span><a href="http://december.com/html/4/element/body.html"><span class="kw2">body</span></a>&gt;</span><br/>
<span class="sc2">&lt;<span class="sy0">/</span><a href="http://december.com/html/4/element/html.html"><span class="kw2">html</span></a>&gt;</span></div></td></tr></tbody></table></div>
<p>No related posts.</p>
<p class="nk-meta">Publicado en nomikos.org · recuperado de <a href="https://web.archive.org/web/20140625070226/http://nomikos.org/2010/11/jquery-test-de-captcha-super-simple-para-formularios-web/">Wayback Machine</a> (página archivada) · <a href="../../2010.html">más posts de 2010</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2010-11-05-formatear-un-pendrive-en-linux/index.html">← Formatear un pendrive en linux.</a><a class="next" href="../2010-11-05-phpmyadmin-como-incrementar-el-tamano-de-archivos-para-importar/index.html">phpMyAdmin: como incrementar el tamaño de archivos para importar. →</a></nav>
</div>
