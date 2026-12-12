---
title: "Yum y repositorios centosplus y RPMforge/DAG en Centos."
hide:
  - toc
search:
  boost: 0.5
---

<div class="nk-aeros">
<div class="nk-banner"><a class="nk-blogname" href="../../index.html">Linux &amp;&amp; PHP @ NomikOS – BLOG</a><p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>
<nav class="nk-years"><a href="../../index.html">Inicio</a><a href="../../2009.html">2009</a><a class="on" href="../../2010.html">2010</a><a href="../../2011.html">2011</a><a href="../../2012.html">2012</a><a href="../../2013.html">2013</a><a href="../../2014.html">2014</a></nav>
<div class="nk-head"><div class="nk-date"><span class="m">May</span><span class="d">31</span><span class="y">2010</span></div><h1 class="nk-title">Yum y repositorios centosplus y RPMforge/DAG en Centos.<small>31 de mayo de 2010 · nomikos.org</small></h1></div>
<div class="nk-story">
<p>RHEL (Red Hat Enterprise Linux) es una distribución comercial de linux dirigida a la empresa. CentOS (Community ENTerprise Operating System) también está dirigida a la empresa pero es mantenida por una comunidad de usuarios y es gratuita. Es un clon de RHEL. La principal diferencia entre ambas es que Red Hat brinda soporte a tu instalación de RHEL a cambio de unos buenos dólares. En Centos debes confiar en tus propias habilidades pero también puedes confiar en una vasta comunidad de usuarios de alto nivel en todo el mundo.  La elección es clara. Si de tu negocio depende la vida y la muerte –y puedes pagarlo– usa RHEL. Puedes contratar hasta un especialista certificado por Red Hat. En todo otro caso Centos brindará los mismos servicios y calidad. IMHO of course…</p>
<p>A lo nuestro. Hace poco escribí un post sobre el comando <em>most</em>, que entre otras cosas es necesario para leer las páginas de manual con el comando <em>man</em> en Centos. <em>most</em> al igual que un montón de otras cosas no viene pre-instalado en este S.O. </p>
<p>Instalaremos <em>most</em> y veremos de paso como usar repositorios en Centos. En el directorio /etc/yum.repos.d/ se almacena información sobre los repositorios que estarán disponibles para tu instalación.</p>
<p>Primero demos un vistazo a /etc/yum.repos.d/CentOS-Base.repo.</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/>12<br/>13<br/>14<br/>15<br/>16<br/>17<br/>18<br/>19<br/>20<br/>21<br/>22<br/>23<br/>24<br/>25<br/>26<br/>27<br/>28<br/>29<br/>30<br/>31<br/>32<br/>33<br/>34<br/>35<br/>36<br/>37<br/>38<br/>39<br/>40<br/>41<br/>42<br/>43<br/>44<br/>45<br/>46<br/>47<br/>48<br/>49<br/>50<br/>51<br/>52<br/>53<br/>54<br/>55<br/>56<br/>57<br/>58<br/>59<br/>60<br/>61<br/></div></td><td><div class="bash codecolorer">$ <span class="kw2">cat</span> <span class="sy0">/</span>etc<span class="sy0">/</span>yum.repos.d<span class="sy0">/</span>CentOS-Base.repo <br/>
<span class="co0"># CentOS-Base.repo</span><br/>
<span class="co0">#</span><br/>
<span class="co0"># The mirror system uses the connecting IP address of the client and the</span><br/>
<span class="co0"># update status of each mirror to pick mirrors that are updated to and</span><br/>
<span class="co0"># geographically close to the client.  You should use this for CentOS updates</span><br/>
<span class="co0"># unless you are manually picking other mirrors.</span><br/>
<span class="co0">#</span><br/>
<span class="co0"># If the mirrorlist= does not work for you, as a fall back you can try the </span><br/>
<span class="co0"># remarked out baseurl= line instead.</span><br/>
<span class="co0">#</span><br/>
<span class="co0">#</span><br/>
<br/>
<span class="br0">[</span>base<span class="br0">]</span><br/>
<span class="re2">name</span>=CentOS-<span class="re1">$releasever</span> - Base<br/>
<span class="re2">mirrorlist</span>=http:<span class="sy0">//</span>mirrorlist.centos.org<span class="sy0">/</span>?<span class="re2">release</span>=<span class="re1">$releasever</span><span class="sy0">&amp;</span><span class="re2">arch</span>=<span class="re1">$basearch</span><span class="sy0">&amp;</span><span class="re2">repo</span>=os<br/>
<span class="co0">#baseurl=http://mirror.centos.org/centos/$releasever/os/$basearch/</span><br/>
<span class="re2">gpgcheck</span>=<span class="nu0">1</span><br/>
<span class="re2">gpgkey</span>=<span class="kw2">file</span>:<span class="sy0">///</span>etc<span class="sy0">/</span>pki<span class="sy0">/</span>rpm-gpg<span class="sy0">/</span>RPM-GPG-KEY-CentOS-<span class="nu0">5</span><br/>
<br/>
<span class="co0">#released updates </span><br/>
<span class="br0">[</span>updates<span class="br0">]</span><br/>
<span class="re2">name</span>=CentOS-<span class="re1">$releasever</span> - Updates<br/>
<span class="re2">mirrorlist</span>=http:<span class="sy0">//</span>mirrorlist.centos.org<span class="sy0">/</span>?<span class="re2">release</span>=<span class="re1">$releasever</span><span class="sy0">&amp;</span><span class="re2">arch</span>=<span class="re1">$basearch</span><span class="sy0">&amp;</span><span class="re2">repo</span>=updates<br/>
<span class="co0">#baseurl=http://mirror.centos.org/centos/$releasever/updates/$basearch/</span><br/>
<span class="re2">gpgcheck</span>=<span class="nu0">1</span><br/>
<span class="re2">gpgkey</span>=<span class="kw2">file</span>:<span class="sy0">///</span>etc<span class="sy0">/</span>pki<span class="sy0">/</span>rpm-gpg<span class="sy0">/</span>RPM-GPG-KEY-CentOS-<span class="nu0">5</span><br/>
<br/>
<span class="co0">#packages used/produced in the build but not released</span><br/>
<span class="br0">[</span>addons<span class="br0">]</span><br/>
<span class="re2">name</span>=CentOS-<span class="re1">$releasever</span> - Addons<br/>
<span class="re2">mirrorlist</span>=http:<span class="sy0">//</span>mirrorlist.centos.org<span class="sy0">/</span>?<span class="re2">release</span>=<span class="re1">$releasever</span><span class="sy0">&amp;</span><span class="re2">arch</span>=<span class="re1">$basearch</span><span class="sy0">&amp;</span><span class="re2">repo</span>=addons<br/>
<span class="co0">#baseurl=http://mirror.centos.org/centos/$releasever/addons/$basearch/</span><br/>
<span class="re2">gpgcheck</span>=<span class="nu0">1</span><br/>
<span class="re2">gpgkey</span>=<span class="kw2">file</span>:<span class="sy0">///</span>etc<span class="sy0">/</span>pki<span class="sy0">/</span>rpm-gpg<span class="sy0">/</span>RPM-GPG-KEY-CentOS-<span class="nu0">5</span><br/>
<br/>
<span class="co0">#additional packages that may be useful</span><br/>
<span class="br0">[</span>extras<span class="br0">]</span><br/>
<span class="re2">name</span>=CentOS-<span class="re1">$releasever</span> - Extras<br/>
<span class="re2">mirrorlist</span>=http:<span class="sy0">//</span>mirrorlist.centos.org<span class="sy0">/</span>?<span class="re2">release</span>=<span class="re1">$releasever</span><span class="sy0">&amp;</span><span class="re2">arch</span>=<span class="re1">$basearch</span><span class="sy0">&amp;</span><span class="re2">repo</span>=extras<br/>
<span class="co0">#baseurl=http://mirror.centos.org/centos/$releasever/extras/$basearch/</span><br/>
<span class="re2">gpgcheck</span>=<span class="nu0">1</span><br/>
<span class="re2">gpgkey</span>=<span class="kw2">file</span>:<span class="sy0">///</span>etc<span class="sy0">/</span>pki<span class="sy0">/</span>rpm-gpg<span class="sy0">/</span>RPM-GPG-KEY-CentOS-<span class="nu0">5</span><br/>
<br/>
<span class="co0">#additional packages that extend functionality of existing packages</span><br/>
<span class="br0">[</span>centosplus<span class="br0">]</span><br/>
<span class="re2">name</span>=CentOS-<span class="re1">$releasever</span> - Plus<br/>
<span class="re2">mirrorlist</span>=http:<span class="sy0">//</span>mirrorlist.centos.org<span class="sy0">/</span>?<span class="re2">release</span>=<span class="re1">$releasever</span><span class="sy0">&amp;</span><span class="re2">arch</span>=<span class="re1">$basearch</span><span class="sy0">&amp;</span><span class="re2">repo</span>=centosplus<br/>
<span class="co0">#baseurl=http://mirror.centos.org/centos/$releasever/centosplus/$basearch/</span><br/>
<span class="re2">gpgcheck</span>=<span class="nu0">1</span><br/>
<span class="re2">enabled</span>=<span class="nu0">0</span><br/>
<span class="re2">gpgkey</span>=<span class="kw2">file</span>:<span class="sy0">///</span>etc<span class="sy0">/</span>pki<span class="sy0">/</span>rpm-gpg<span class="sy0">/</span>RPM-GPG-KEY-CentOS-<span class="nu0">5</span><br/>
<br/>
<span class="co0">#contrib - packages by Centos Users</span><br/>
<span class="br0">[</span>contrib<span class="br0">]</span><br/>
<span class="re2">name</span>=CentOS-<span class="re1">$releasever</span> - Contrib<br/>
<span class="re2">mirrorlist</span>=http:<span class="sy0">//</span>mirrorlist.centos.org<span class="sy0">/</span>?<span class="re2">release</span>=<span class="re1">$releasever</span><span class="sy0">&amp;</span><span class="re2">arch</span>=<span class="re1">$basearch</span><span class="sy0">&amp;</span><span class="re2">repo</span>=contrib<br/>
<span class="co0">#baseurl=http://mirror.centos.org/centos/$releasever/contrib/$basearch/</span><br/>
<span class="re2">gpgcheck</span>=<span class="nu0">1</span><br/>
<span class="re2">enabled</span>=<span class="nu0">0</span><br/>
<span class="re2">gpgkey</span>=<span class="kw2">file</span>:<span class="sy0">///</span>etc<span class="sy0">/</span>pki<span class="sy0">/</span>rpm-gpg<span class="sy0">/</span>RPM-GPG-KEY-CentOS-<span class="nu0">5</span></div></td></tr></tbody></table></div>
<p>Fíjate que los dos últimos [centosplus] y [contrib] especifican enabled=0, es decir no están habilitados. En realidad centosplus es bastante fome. Quizás su mayor aplicación es para usuarios de centos 4 que quieren instalar php5 <a href="http://mirror.centos.org/centos/4/centosplus/i386/RPMS/" target="_blank">http://mirror.centos.org/centos/4/centosplus/i386/RPMS/</a> Aquí el dedicado a centos 5 <a href="http://mirror.centos.org/centos/5/centosplus/i386/RPMS/">http://mirror.centos.org/centos/5/centosplus/i386/RPMS/</a>. </p>
<p>Si necesitaras alguno de estos paquetes:</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/></div></td><td><div class="bash codecolorer">$ <span class="kw2">sudo</span> yum <span class="re5">--enablerepo</span>=nombre-repositorio <span class="kw2">install</span> paquete<br/>
<br/>
<span class="co0"># sólo se usa nombre de paquete, sin identificador de versión</span><br/>
<span class="co0"># por ejemplo para php-mbstring-5.1.6-3.el4s1.10.i386.rpm</span><br/>
$ <span class="kw2">sudo</span> yum <span class="re5">--enablerepo</span>=centosplus instal php-mbstring</div></td></tr></tbody></table></div>
<h2>yum-plugin-priorities</h2>
<p>Este plugin es muy importante. Permite asignar prioridades en la instalación/actualización de paquetes con un mínimo de configuración. Yum no es tan inteligente, por lo que si le mandas a que instale algo buscará dependencias (paquetes de los que depende y que son necesarios) y te ofrecerá instalarlas/actualizarlas automáticamente. Esto puede causar daños. Por ejemplo si un paquete-aqui-5.0 necesita un paquete-aca-5.0 para funcionar y yum actualiza paquete-aca-5.0 a paquete-aca-6.0, crash!!! Esto es por que no todos los paquetes/programas ofrecen compatibilidad hacia atrás. El crash!!! puede ocurrir o no, pero es conveniente prevenir. Ahora que ya sabes lo importante de este plugin tendrás más ganas de leer <a href="http://wiki.centos.org/es/PackageManagement/Yum/Priorities" target="_blank">http://wiki.centos.org/es/PackageManagement/Yum/Priorities</a>. Anteriormente se usaba <em>yum-plugin-protectbase</em>. Olvídalo, <em>priorities</em> hace los mismo y es más configurable.</p>
<p>Básicamente:</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/></div></td><td><div class="bash codecolorer"><span class="co0"># en CentOS-4:</span><br/>
$ <span class="kw2">sudo</span> yum <span class="kw2">install</span> yum-plugin-priorities<br/>
<br/>
<span class="co0"># en CentOS-5:</span><br/>
$ <span class="kw2">sudo</span> yum <span class="kw2">install</span> yum-priorities</div></td></tr></tbody></table></div>
<p>y luego asignas prioridades en el mismo archivo visto anteriormente /etc/yum.repos.d/CentOS-Base.repo</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/>7<br/>8<br/>9<br/>10<br/>11<br/>12<br/>13<br/>14<br/>15<br/>16<br/>17<br/>18<br/>19<br/></div></td><td><div class="bash codecolorer"><span class="br0">[</span>base<span class="br0">]</span><br/>
<span class="re2">name</span>=CentOS-<span class="re1">$releasever</span> - Base<br/>
<span class="re2">mirrorlist</span>=http:<span class="sy0">//</span>mirrorlist.centos.org<span class="sy0">/</span>?<span class="re2">release</span>=<span class="re1">$releasever</span><span class="sy0">&amp;</span><span class="re2">arch</span>=<span class="re1">$basearch</span><span class="sy0">&amp;</span><span class="re2">repo</span>=os<br/>
<span class="co0">#baseurl=http://mirror.centos.org/centos/$releasever/os/$basearch/</span><br/>
<span class="re2">gpgcheck</span>=<span class="nu0">1</span><br/>
<span class="re2">gpgkey</span>=http:<span class="sy0">//</span>mirror.centos.org<span class="sy0">/</span>centos<span class="sy0">/</span>RPM-GPG-KEY-centos4<br/>
<span class="re2">priority</span>=<span class="nu0">1</span> <span class="co0"># &lt; --- </span><br/>
<br/>
...etc ...<br/>
<br/>
<span class="co0">#additional packages that extend functionality of existing packages</span><br/>
<span class="br0">[</span>centosplus<span class="br0">]</span><br/>
<span class="re2">name</span>=CentOS-<span class="re1">$releasever</span> - Plus<br/>
<span class="re2">mirrorlist</span>=http:<span class="sy0">//</span>mirrorlist.centos.org<span class="sy0">/</span>?<span class="re2">release</span>=<span class="re1">$releasever</span><span class="sy0">&amp;</span><span class="re2">arch</span>=<span class="re1">$basearch</span><span class="sy0">&amp;</span><span class="re2">repo</span>=centosplus<br/>
<span class="co0">#baseurl=http://mirror.centos.org/centos/$releasever/centosplus/$basearch/</span><br/>
<span class="re2">gpgcheck</span>=<span class="nu0">1</span><br/>
<span class="re2">enabled</span>=<span class="nu0">0</span><br/>
<span class="re2">gpgkey</span>=http:<span class="sy0">//</span>mirror.centos.org<span class="sy0">/</span>centos<span class="sy0">/</span>RPM-GPG-KEY-centos4<br/>
<span class="re2">priority</span>=<span class="nu0">2</span> <span class="co0"># &lt; ---</span></div></td></tr></tbody></table></div>
<h2>Método genérico para instalar paquetes desde RPMforge/DAG</h2>
<p>RPMforge contiene paquetes aportados por 3 repositorios para distros basadas en Red Hat: FreshRPMS, Dries y DAG.</p>
<p>Instalar archivos de configuración y llaves GPG para usar este repositorio en Centos-5.</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="bash codecolorer">$ <span class="kw2">sudo</span> rpm <span class="re5">-Uhv</span> http:<span class="sy0">//</span>apt.sw.be<span class="sy0">/</span>redhat<span class="sy0">/</span>el5<span class="sy0">/</span>en<span class="sy0">/</span>i386<span class="sy0">/</span>rpmforge<span class="sy0">/</span>RPMS<span class="sy0">/</span>rpmforge-release-0.3.6-<span class="nu0">1</span>.el5.rf.i386.rpm</div></td></tr></tbody></table></div>
<p>Ahora si listas /etc/yum.repos.d verás que se han agregado dos archivos más relaticionados a rpmforge:</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/>6<br/></div></td><td><div class="bash codecolorer">$ ll <span class="sy0">/</span>etc<span class="sy0">/</span>yum.repos.d<br/>
total <span class="nu0">16</span><br/>
<span class="re5">-rw-r--r--</span> <span class="nu0">1</span> root root <span class="nu0">2245</span> Apr <span class="nu0">26</span> 00:<span class="nu0">26</span> CentOS-Base.repo<br/>
<span class="re5">-rw-r--r--</span> <span class="nu0">1</span> root root  <span class="nu0">626</span> Apr <span class="nu0">26</span> 00:<span class="nu0">26</span> CentOS-Media.repo<br/>
<span class="re5">-rw-r--r--</span> <span class="nu0">1</span> root root  <span class="nu0">684</span> Mar  <span class="nu0">8</span>  <span class="nu0">2007</span> mirrors-rpmforge<br/>
<span class="re5">-rw-r--r--</span> <span class="nu0">1</span> root root  <span class="nu0">428</span> Mar  <span class="nu0">8</span>  <span class="nu0">2007</span> rpmforge.repo</div></td></tr></tbody></table></div>
<p>Más detalles (por ejemplo para el cercano Centos-6) en <a href="http://dag.wieers.com/rpm/FAQ.php#B2" target="_blank">http://dag.wieers.com/rpm/FAQ.php#B2</a></p>
<p>Ya estamos listos:</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="bash codecolorer">$ <span class="kw2">sudo</span> yum <span class="kw2">install</span> most</div></td></tr></tbody></table></div>
<p>Puedes ver todos los paquetes disponibles en <a href="http://dag.wieers.com/rpm/rpmforge.php" target="_blank">http://dag.wieers.com/rpm/rpmforge.php</a></p>
<h2>Otros repositorios</h2>
<p>Hay infinidad de repositorios más. En muchos de ellos debes bajar determinado paquete manualmente como por ejemplo en <a href="http://sourceforge.net/" target="_blank">http://sourceforge.net/</a>. </p>
<p>En estos casos prefiere los RPM y en especial los con extensión .noarch.rpm que no dependen de ninguna arquitectura. Aunque esto no es muy común. Luego prefiere .i386.rpm si tienes procesador de 32 bits. .x86_64.rpm para procesadores de 64 bits. En todo caso i386 es compatible con 64 bits y es preferible en la indecisión.</p>
<p>Y lo más importante es que sea para tu distro: el5.rf.i386.rpm. Aquí <em>el5</em> significa <em>enterprise linux version 5</em> y es el adecuado para Centos/RHEL-5. <em>el4</em> para Centos/RHEL-4, etc. <em>rh</em> para Red Hat <em>rhfc</em> para Fedora Core, etc.</p>
<p>Si quieres evitarte problemazos respeta lo anterior. Aunque echando a perder se aprende, mejor no jugar con un servidor en línea. Y para escritorio Centos puede ser una experiencia bastante desazonante, simplemente no es para eso.</p>
<p>Dicho esto, si no puedes usar yum con un repositorio amigable y debes instalar un rpm lo mejor es usar <em>yum localinstall</em>. Otra manera de haber instalado <em>most</em> habría sido:</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/>2<br/>3<br/>4<br/>5<br/></div></td><td><div class="bash codecolorer"><span class="co0"># bajar el paquete </span><br/>
<span class="kw2">wget</span> http:<span class="sy0">//</span>dag.wieers.com<span class="sy0">/</span>rpm<span class="sy0">/</span>packages<span class="sy0">/</span>most<span class="sy0">/</span>most-4.10.2-<span class="nu0">1.2</span>.el5.rf.i386.rpm<br/>
<br/>
<span class="co0"># usar yum localinstall</span><br/>
yum localinstall most-4.10.2-<span class="nu0">1.2</span>.el5.rf.i386.rpm</div></td></tr></tbody></table></div>
<h2>Importar llaves GPG</h2>
<p>Si aparece algún error como “… missing GPG keys …” busca la llave pública que debes estar disponible desde donde has bajado el paquete y la importas. Por ejemplo:</p>
<div class="codecolorer-container bash blackboard" style="overflow:auto;white-space:nowrap;width:620px;"><table cellpadding="0" cellspacing="0"><tbody><tr><td class="line-numbers"><div>1<br/></div></td><td><div class="bash codecolorer">rpm <span class="re5">--import</span> http:<span class="sy0">//</span>dag.wieers.com<span class="sy0">/</span>packages<span class="sy0">/</span>RPM-GPG-KEY.dag.txt</div></td></tr></tbody></table></div>
<hr/>
<h2>Tarea &gt;:(</h2>
<p>Hay harto que decir respecto a repositorios. Por ejemplo plugins (vimos yum-plugin-priorities) y configuración separada en distintos archivos. Pero con lo visto aquí te vastará para empezar.</p>
<p>Más información en <a href="http://wiki.centos.org/es/AdditionalResources/Repositories" target="_blank">Repositorios disponibles para CentOS</a> y si tienes un problema específico <ins datetime="2010-05-31T17:33:33+00:00">coméntalo</ins> y podemos verlo. Yum y repositorios en Centos es algo que debe manejarse muy bien.</p>
<p>Centos es un S.O. usualmente usado como servidor web y no es conveniente estarle metiendo mano a cada rato. Lo configuras al principio y luego a lo más haces control de logs y aplicación de parches por motivos de seguridad mediante SSH.</p>
<p><a href="img/c71eaf8285.png"><img alt="" class="aligncenter size-full wp-image-1164" height="330" loading="lazy" src="img/c71eaf8285.png" title="ssh en centos" width="624"/></a></p>
<hr/>
<b>[14/jun/2010]</b><br/>
<br/>
Este post ha recibido muchas visitas pero ningún comentario.<br/>
Tengo bastante experiencia en este asunto. Asi que postea cualquier consulta que tengas y así aprenderemos todos, vale?
<p>English speakers are welcome too. d_(^^)</p>
<p>Que estés bien.</p>
<p>I.-</p>
<p>No related posts.</p>
<p class="nk-meta">Publicado en nomikos.org · recuperado de <a href="https://web.archive.org/web/20140702032129/http://nomikos.org/2010/05/repositorios-centosplus-y-rpmforgedag-en-centos/">Wayback Machine</a> (página archivada) · <a href="../../2010.html">más posts de 2010</a></p>
</div>
<nav class="nk-pager"><a class="prev" href="../2010-05-31-php-la-funcion-explode-es-sensible-a-mayusculas-y-minusculas/index.html">← PHP: La función explode es sensible a mayúsculas y minúsculas!!!</a><a class="next" href="../2010-06-00-funcion-php-para-depurar/index.html">Función PHP para depurar. →</a></nav>
</div>
