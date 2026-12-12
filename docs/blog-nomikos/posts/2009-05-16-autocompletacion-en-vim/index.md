---
title: "Autocompletación en vim"
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a class="on" href="../../2009.html">2009</a><a href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">May</span><span class="d">16</span><span class="y">2009</span></div><h1 class="nk-title">Autocompletación en vim<small>16 de mayo de 2009 · nomikos.info</small></h1></div>
<div class="nk-story">
<p>Cuando programas en vim puedes usar C-x-o para obtener una lista de las posibles funciones, estructuras o clases que deseas escribir basada en sus primeras letras.</p>
<p>Por ejemplo si estás escribiendo en PHP: in_ [C-x-o] completará a in_array()<br/>
<span id="more-285"></span></p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/>12<br/>13<br/>14<br/>15<br/>16<br/>17<br/>18<br/>19<br/>20<br/>21<br/>22<br/>23<br/>24<br/>25<br/>26<br/>27<br/></div></td><td><div class="bash codecolorer" style="white-space:nowrap">Omni completion                 <span class="sy0">*</span>new-omni-completion<span class="sy0">*</span><br/>
<br/>
This could also be called <span class="st0">"intellisense"</span>, but that is a trademark.  It is a<br/>
smart kind of completion.  The text <span class="kw1">in</span> front of the cursor is inspected to<br/>
figure out what could be following.  This may suggest struct and class<br/>
members, system functions, etc.<br/>
<br/>
Use CTRL-X CTRL-O <span class="kw1">in</span> Insert mode to start the completion.  <span class="sy0">|</span>i_CTRL-X_CTRL-O<span class="sy0">|</span><br/>
<br/>
The <span class="st_h">'omnifunc'</span> option is <span class="kw1">set</span> by filetype plugins to define the <span class="kw1">function</span> that<br/>
figures out the completion.<br/>
<br/>
Currently supported languages:<br/>
    C<br/>
    <span class="br0">(</span>X<span class="br0">)</span>HTML with CSS<br/>
    JavaScript<br/>
    PHP<br/>
    Python<br/>
    Ruby<br/>
    SQL<br/>
    XML<br/>
    any language with syntax highlighting<br/>
<br/>
You can add your own omni completion scripts.<br/>
<br/>
When the <span class="st_h">'completeopt'</span> option contains <span class="st0">"menu"</span> <span class="kw1">then</span> matches <span class="kw1">for</span> Insert mode<br/>
completion are displayed <span class="kw1">in</span> a <span class="br0">(</span>rather primitive<span class="br0">)</span> popup menu.</div></td></tr></tbody></table></div>
<p>Fuente: <a href="http://vimdoc.sourceforge.net/htmldoc/version7.html#new-omni-completion" target="_blank">http://vimdoc.sourceforge.net/htmldoc/version7.html#new-omni-completion</a></p>
<p>
<strong>Configuración:</strong><br/>
En el archivo vimrc debes especificar al menos lo siguiente si te dedicas al desarrollo con PHP</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:630px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/>12<br/>13<br/>14<br/>15<br/></div></td><td><div class="bash codecolorer" style="white-space:nowrap">filetype on<br/>
filetype plugin on<br/>
<br/>
autocmd FileType php <span class="kw1">set</span> <span class="re2">omnifunc</span>=phpcomplete<span class="co0">#CompletePHP</span><br/>
autocmd FileType html <span class="kw1">set</span> <span class="re2">omnifunc</span>=htmlcomplete<span class="co0">#CompleteTags</span><br/>
autocmd FileType javascript <span class="kw1">set</span> <span class="re2">omnifunc</span>=javascriptcomplete<span class="co0">#CompleteJS</span><br/>
autocmd FileType css <span class="kw1">set</span> <span class="re2">omnifunc</span>=csscomplete<span class="co0">#CompleteCSS</span><br/>
autocmd FileType sql <span class="kw1">set</span> <span class="re2">omnifunc</span>=sqlcomplete<span class="co0">#Complete</span><br/>
<br/>
<span class="co0"># los capos pa'l ruby tb quieren su parte</span><br/>
autocmd FileType ruby,eruby <span class="kw1">set</span> <span class="re2">omnifunc</span>=rubycomplete<span class="co0">#Complete</span><br/>
<br/>
<span class="co0"># mostrar posibilidades en un menu</span><br/>
<span class="co0"># e información extra en una ventana</span><br/>
<span class="kw1">set</span> <span class="re2">completeopt</span>=menu,preview</div></td></tr></tbody></table></div>
<p>Puedes agregarlo a tu configuración personal ~/.vimrc o hacerlo global en /etc/skel/.vimrc. Usa “locate .vimrc” si no ubicas .vimrc en tu sistema.</p>
<p>
<strong>Notas</strong>:<br/>
* Requiere vim 7<br/>
* En zenwalk (y seguramente otras distros de 1-CD) instala <a href="http://ctags.sourceforge.net/" target="_blank">Exuberant Ctags</a></p>
<p><a href="img/70554d7593.png" rel="attachment wp-att-287"><img alt="vim auto completacion" class="aligncenter size-full wp-image-287" height="373" loading="lazy" src="img/70554d7593.png" title="vim auto completacion" width="558"/></a></p>
<p class="nk-meta">Publicado en nomikos.info · recuperado de <a href="https://web.archive.org/web/20100206224500/http://nomikos.info/2009/05/16/autocompletacion-en-vim.html">Wayback Machine</a> (página archivada) · <a href="../../2009.html">más posts de 2009</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2009-05-00-uso-de-la-linea-de-comando-para-mysql/index.html">← Uso de la linea de comando para MySQL.</a><a class="next" href="../2009-05-16-funcion-php-para-transformar-fechas-formateadas-a-timeunix/index.html">Función PHP para transformar fechas formateadas a unixtime →</a></nav>
</div>
