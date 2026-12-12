#!/usr/bin/env python3
"""Genera docs/blog-nomikos/ a partir del archivo recuperado de Wayback.

Fuente: ~/dev/nomikos.info-archive/posts/<dir>/{meta.json,index.html,img/}
(salida de ~/dev/bin/nomikos-wayback.py). Regenerable: borra y recrea la sección.

Uso: python3 _gen_blog_nomikos.py [ruta_archivo]
"""
import json
import re
import shutil
import sys
import unicodedata
from collections import defaultdict
from pathlib import Path
from urllib.parse import unquote, urlparse

from bs4 import BeautifulSoup, Comment, NavigableString

SRC = Path(sys.argv[1] if len(sys.argv) > 1 else Path.home() / "dev/nomikos.info-archive")
OUT = Path(__file__).parent / "docs/blog-nomikos"
OWN = re.compile(r"^https?://(www\.)?nomikos\.(info|org)(:80)?(/|$)", re.I)
TITLE_JUNK = re.compile(r"^Linux && PHP5? @ NomikOS\s*[–-]\s*BLOG|\s*»\s*Linux && PHP5? @ NomikOS\s*[–-]\s*BLOG\s*$")
EXT_DIR = SRC / "external-img"  # caché de imágenes de terceros (flickr, wikimedia…), se descargan una vez
MESES = "enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre".split()


def slugify(s):
    s = unicodedata.normalize("NFKD", unquote(s)).encode("ascii", "ignore").decode().lower()
    return re.sub(r"-{2,}", "-", re.sub(r"[^a-z0-9-]+", "-", s)).strip("-")


def clean_title(t):
    return TITLE_JUNK.sub("", t).strip()


def wayback(url):
    return "https://web.archive.org/web/2014/" + url


def fecha(d):
    y, m, dd = d.split("-")
    if dd == "00":  # solo se conoce el mes (captura RSS/listado)
        return f"{MESES[int(m) - 1]} de {y}"
    return f"{int(dd)} de {MESES[int(m) - 1]} de {y}"


_ext_index = None


def external_image(url):
    """Devuelve el nombre local (ext-<hash>.<ext>) de una imagen externa o None si ya no existe."""
    global _ext_index
    import hashlib
    import urllib.request
    idx_file = EXT_DIR / "index.json"
    if _ext_index is None:
        EXT_DIR.mkdir(exist_ok=True)
        _ext_index = json.loads(idx_file.read_text()) if idx_file.is_file() else {}
    if url not in _ext_index:
        name = None
        try:
            req = urllib.request.Request(url.replace("&amp;", "&"), headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=15) as r:
                ctype = r.headers.get_content_type()
                data = r.read()
            if ctype.startswith("image/") and data:
                ext = {"image/jpeg": ".jpg", "image/png": ".png", "image/gif": ".gif"}.get(ctype, ".img")
                name = "ext-" + hashlib.sha1(url.encode()).hexdigest()[:12] + ext
                (EXT_DIR / name).write_bytes(data)
        except Exception:
            pass
        _ext_index[url] = name
        idx_file.write_text(json.dumps(_ext_index, indent=1))
    return _ext_index[url]


_subs = None
TEXT_SUB = {
    "http://www.buddy-icons.info/img/smile/360.gif": "😄",
    "http://google.com/trends/viz?q=prototype+javascript,+jquery+javascript,+yui+javascript,+mootools+javascript,"
    "+scriptaculous+javascript,+dojo+javascript&graph=weekly_img&sa=N":
        '<em class="nk-missing">[gráfico de Google Trends de 2009, no archivado: '
        '<a href="https://trends.google.com/trends/explore?date=all&amp;q=jquery,prototype%20javascript,'
        'mootools,dojo%20toolkit,yui">ver la comparación actualizada</a>]</em>',
}


def substitute(url):
    """Sustituto de Wikimedia Commons registrado en external-img/substitutes.json (o None)."""
    global _subs
    if _subs is None:
        f = EXT_DIR / "substitutes.json"
        _subs = json.loads(f.read_text()) if f.is_file() else {}
    return _subs.get(url.replace("&amp;", "&")) or _subs.get(url)


def load_posts():
    posts = {}
    for meta_f in sorted((SRC / "posts").glob("*/meta.json")):
        d = meta_f.parent
        m = json.loads(meta_f.read_text())
        m["src_dir"] = d
        m["title"] = clean_title(m["title"])
        m["new_dir"] = f'{m["date"]}-{slugify(m["slug"])}'
        m["size"] = (d / "index.html").stat().st_size
        key = slugify(m["slug"])
        prev = posts.get(key)
        # duplicados (.info/.org, variantes de %-encoding, fecha sin día): se queda el más completo
        rank = lambda x: (x.get("images_ok", 0), x["size"])
        if prev and rank(prev) >= rank(m):
            m, prev = prev, m
        if prev and m["date"].endswith("-00") and not prev["date"].endswith("-00"):
            m["date"] = prev["date"]  # contenido del más completo, fecha exacta del otro
        m["new_dir"] = f'{m["date"]}-{slugify(m["slug"])}'
        m.setdefault("aliases", set()).add(d.name)
        if prev:
            m["aliases"] |= prev.get("aliases", set())
        posts[key] = m
    # mismo post publicado con otro slug (p. ej. título renombrado): mismo mes y mismo arranque de texto
    by_text = {}
    for key, m in list(posts.items()):
        soup = BeautifulSoup((m["src_dir"] / "index.html").read_text(), "html.parser")
        for c in soup.find_all(string=lambda s: isinstance(s, Comment)):
            c.extract()
        meta = soup.body.find("p", class_="meta")
        if meta:  # descartar la cabecera generada (índice, título, captura)
            for el in list(meta.find_previous_siblings()):
                el.extract()
            meta.extract()
        txt = re.sub(r"\W+", "", soup.body.get_text())[:300]
        tkey = (m["date"][:7], txt)
        prev = by_text.get(tkey)
        if prev:
            keep, drop = (prev, m) if (prev.get("images_ok", 0), prev["size"]) >= (m.get("images_ok", 0), m["size"]) else (m, prev)
            keep["aliases"] |= drop["aliases"]
            keep.setdefault("alias_slugs", set()).add(slugify(drop["slug"]))
            posts = {k: v for k, v in posts.items() if v is not drop}
            by_text[tkey] = keep
        else:
            by_text[tkey] = m
    return sorted(posts.values(), key=lambda p: (p["date"], p["title"]))


def build_body(p, by_old_dir, by_slug):
    soup = BeautifulSoup((p["src_dir"] / "index.html").read_text(), "html.parser")
    body = soup.body
    for c in body.find_all(string=lambda s: isinstance(s, Comment)):
        c.extract()  # comentarios HTML de plugins (Facebook Like, etc.)
    # quitar cabecera del index.html generado: enlace al índice, h1 del título y línea meta
    for el in body.find_all(recursive=False):
        if el.name == "p" and el.find("a", href="../../index.html"):
            el.decompose()
        elif el.name == "h1":
            el.decompose()
            break
    meta = body.find("p", class_="meta")
    if meta:
        meta.decompose()

    used_imgs = set()
    for img in body.find_all("img"):
        src = img.get("src", "")
        if src.startswith("img/") and (p["src_dir"] / src).is_file():
            used_imgs.add(src[4:])
            img["loading"] = "lazy"
        elif OWN.match(src):
            em = soup.new_tag("em", attrs={"class": "nk-missing"})
            em.string = f"[imagen no recuperada: {unquote(Path(urlparse(src).path).name)}]"
            img.replace_with(em)
        elif re.match(r"^https?://", src):
            name = external_image(src)
            if name:
                used_imgs.add(name)
                img["src"] = "img/" + name
                img["loading"] = "lazy"
            elif (sub := substitute(src)):
                # imagen original perdida: se usa una equivalente de Wikimedia Commons, con crédito
                used_imgs.add(sub["file"])
                img["src"] = "img/" + sub["file"]
                img["loading"] = "lazy"
                img["class"] = "nk-subimg" + (" small" if "_m." in src else "")
                for k in ("width", "height"):
                    img.attrs.pop(k, None)
                pd = img.find_parent("div", class_="photodropper")
                if pd:  # el crédito de Flickr era de la foto original, ya no aplica
                    for sm in pd.find_all("small"):
                        if "credit" in sm.get_text():
                            sm.decompose()
                a = img.find_parent("a")
                (a or img).insert_after(BeautifulSoup(
                    f'<small class="nk-sub">Imagen sustituta (la original se perdió): '
                    f'<a href="{sub["page"]}">{esc(sub["title"][5:])}</a>, {esc(sub["artist"] or "Wikimedia Commons")}, '
                    f'{esc(sub["license"])}</small>', "html.parser"))
            elif (pa := img.find_parent("a")) and pa.get("href", "").startswith("img/") and (p["src_dir"] / pa["href"]).is_file():
                img["src"] = pa["href"]  # la versión grande sí se recuperó
                used_imgs.add(pa["href"][4:])
                img["loading"] = "lazy"
            elif src.replace("&amp;", "&") in TEXT_SUB:
                img.replace_with(BeautifulSoup(TEXT_SUB[src.replace("&amp;", "&")], "html.parser"))
            else:
                em = soup.new_tag("em", attrs={"class": "nk-missing"})
                em.string = f"[imagen externa ya no disponible: {img.get('alt') or unquote(Path(urlparse(src).path).name)}]"
                img.replace_with(em)

    for a in body.find_all("a"):
        if a.decomposed:
            continue
        href = a.get("href", "")
        if "akst_action=share-this" in href:
            a.decompose()
            continue
        inner_img = a.find("img")
        if OWN.match(href):
            path = urlparse(href).path
            if inner_img is not None and inner_img.get("src", "").startswith("img/"):
                a["href"] = inner_img["src"]  # enlace a la versión grande -> la imagen recuperada
                continue
            parts = [x for x in path.split("/") if x]
            slug = slugify(parts[-1]) if parts else ""
            if slug in by_slug:
                a["href"] = f"../{by_slug[slug]}/index.html"
            else:
                a["href"] = wayback(href)
        elif href.startswith("../") and href.endswith("/index.html"):
            old = href[3:-len("/index.html")]
            if old in by_old_dir:
                a["href"] = f"../{by_old_dir[old]}/index.html"
            else:
                li = a.find_parent("li")
                (li or a).decompose()

    # Flash / vídeo embebido (object/embed): ya no funciona, se deja un enlace
    for obj in body.find_all(["object", "embed"]):
        if obj.decomposed or obj.parent is None or obj.find_parent(["object", "embed"]):
            continue
        src = ""
        e = obj if obj.name == "embed" else obj.find("embed")
        if e is not None:
            src = e.get("src", "")
        if not src:
            prm = obj.find("param", attrs={"name": re.compile("movie|src", re.I)})
            src = prm.get("value", "") if prm else ""
        yt = re.search(r"youtube(?:-nocookie)?\.com/v/([\w-]{11})", src)
        if yt:
            url, txt = f"https://www.youtube.com/watch?v={yt.group(1)}", "Ver vídeo en YouTube"
        elif OWN.match(src):
            url, txt = wayback(src), "archivo original (Wayback)"
        else:
            url, txt = src, "enlace original"
        note = soup.new_tag("span", attrs={"class": "nk-embed"})
        note.append(NavigableString("[contenido embebido (Flash) que ya no funciona] "))
        if url:
            link = soup.new_tag("a", href=url)
            link.string = txt
            note.append(link)
        obj.replace_with(note)

    # el título va como # del .md: bajar un nivel los encabezados del cuerpo
    for h in body.find_all(re.compile(r"^h[1-5]$")):
        h.name = f"h{int(h.name[1]) + 1}"

    # "Posts relacionados" vacío tras limpiar enlaces
    for ol in body.find_all("ol"):
        if not ol.find("li"):
            prev = ol.find_previous_sibling(re.compile(r"^h\d$"))
            if prev and "relacionados" in prev.get_text().lower():
                prev.decompose()
            ol.decompose()

    # enlaces a la versión grande de una imagen ya recuperada (img/...)
    for a in body.find_all("a", href=re.compile(r"^img/")):
        if (p["src_dir"] / a["href"]).is_file():
            used_imgs.add(a["href"][4:])
        else:
            a.unwrap()

    html = "".join(str(c) for c in body.contents).strip()
    return html, used_imgs




MES_CORTO = "Ene Feb Mar Abr May Jun Jul Ago Sep Oct Nov Dic".split()
AEROS = Path(__file__).parent / "_blog_nomikos_aeros"  # CSS + fondo del tema Aeros (versionado)


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def front(title, extra=""):
    return f"---\ntitle: {json.dumps(title, ensure_ascii=False)}\nhide:\n  - toc\n{extra}---\n\n"


def date_badge(d):
    y, m, dd = d.split("-")
    day = "" if dd == "00" else f'<span class="d">{int(dd)}</span>'
    return f'<div class="nk-date"><span class="m">{MES_CORTO[int(m) - 1]}</span>{day}<span class="y">{y}</span></div>'


def year_nav(years, current, prefix):
    items = []
    for y in sorted(years):
        cls = ' class="on"' if y == current else ""
        items.append(f'<a{cls} href="{prefix}{y}.html">{y}</a>')
    banner = (f'<div class="nk-banner"><a class="nk-blogname" href="{prefix}index.html">'
              'Linux &amp;&amp; PHP @ NomikOS – BLOG</a>'
              '<p>Artículos y temas sobre programación web: Linux, PHP, jQuery, CodeIgniter/Kohana y '
              'mis trabajos en línea. Igor Parra Bastias – NomikOS</p></div>\n')
    on = "" if current else ' class="on"'
    return banner + f'<nav class="nk-years"><a{on} href="{prefix}index.html">Inicio</a>{"".join(items)}</nav>'


def main():
    posts = load_posts()
    by_old_dir = {a: p["new_dir"] for p in posts for a in p["aliases"]}
    by_slug = {slugify(p["slug"]): p["new_dir"] for p in posts}
    for p in posts:
        for s in p.get("alias_slugs", ()):
            by_slug.setdefault(s, p["new_dir"])

    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT / "posts").mkdir(parents=True)
    shutil.copytree(AEROS, OUT / "aeros")

    years = defaultdict(list)
    for p in posts:
        years[p["date"][:4]].append(p)

    n_img = 0
    for i, p in enumerate(posts):
        html, imgs = build_body(p, by_old_dir, by_slug)
        dst = OUT / "posts" / p["new_dir"]
        dst.mkdir()
        if imgs:
            (dst / "img").mkdir()
            for f in imgs:
                orig = EXT_DIR / f if f.startswith(("ext-", "sub-")) else p["src_dir"] / "img" / f
                shutil.copy2(orig, dst / "img" / f)
            n_img += len(imgs)
        year = p["date"][:4]
        origen = p["original"].replace(":80/", "/")
        fuente = "feed RSS" if p.get("source") == "rss" else "página archivada"
        wb = f"https://web.archive.org/web/{p.get('snapshot') or '2014'}/{origen}"
        prev_a = next_a = "<span></span>"
        if i > 0:
            q = posts[i - 1]
            prev_a = f'<a class="prev" href="../{q["new_dir"]}/index.html">← {esc(q["title"])}</a>'
        if i < len(posts) - 1:
            q = posts[i + 1]
            next_a = f'<a class="next" href="../{q["new_dir"]}/index.html">{esc(q["title"])} →</a>'
        md = front(p["title"], "search:\n  boost: 0.5\n") + (
            '<div class="nk-aeros">\n'
            f'{year_nav(years, year, "../../")}\n'
            f'<div class="nk-head">{date_badge(p["date"])}<h1 class="nk-title">{esc(p["title"])}'
            f'<small>{fecha(p["date"])} · {urlparse(origen).netloc}</small></h1></div>\n'
            f'<div class="nk-story">\n{html}\n'
            f'<p class="nk-meta">Publicado en {urlparse(origen).netloc} · recuperado de '
            f'<a href="{wb}">Wayback Machine</a> ({fuente}) · '
            f'<a href="../../{year}.html">más posts de {year}</a></p>\n</div>\n'
            f'<nav class="nk-pager">{prev_a}{next_a}</nav>\n</div>\n'
        )
        (dst / "index.md").write_text(md)

    for y, ps in sorted(years.items()):
        out = [front(y), '<div class="nk-aeros">\n', year_nav(years, y, ""), "\n",
               f'<div class="nk-head"><h1 class="nk-title">{y}<small>{len(ps)} posts</small></h1></div>\n',
               '<div class="nk-story">\n']
        by_month = defaultdict(list)
        for p in ps:
            by_month[int(p["date"][5:7])].append(p)
        for m, mps in sorted(by_month.items()):
            out.append(f'<h2>{MESES[m - 1].capitalize()}</h2>\n<ul class="nk-list">\n')
            for p in mps:
                dd = p["date"][8:]
                day = "·" if dd == "00" else str(int(dd))
                out.append(f'<li><span class="nk-day">{day}</span>'
                           f'<a href="posts/{p["new_dir"]}/index.html">{esc(p["title"])}</a></li>\n')
            out.append("</ul>\n")
        out.append("</div>\n</div>\n")
        (OUT / f"{y}.md").write_text("".join(out))

    total = len(posts)
    tiles = "".join(
        f'<a class="nk-tile" href="{y}.html"><b>{y}</b><span>{len(ps)} posts</span>'
        f'<em>{esc(ps[0]["title"])}</em></a>'
        for y, ps in sorted(years.items())
    )
    ultimos = "".join(
        f'<li><span class="nk-day">{p["date"][:7]}</span>'
        f'<a href="posts/{p["new_dir"]}/index.html">{esc(p["title"])}</a></li>'
        for p in posts[-5:][::-1]
    )
    (OUT / "index.md").write_text(front("Blog NomikOS (2009–2014)") + f"""<div class="nk-aeros">
{year_nav(years, None, "")}
<div class="nk-head"><h1 class="nk-title">Portada<small>nomikos.info · nomikos.org · 2009–2014</small></h1></div>
<div class="nk-story">
<p>Archivo del blog que mantuve entre enero de 2009 y abril de 2014: primero en <b>nomikos.info</b>
y desde fines de 2012 en <b>nomikos.org</b>. Un recuerdo de los años previos a la IA: Linux, PHP,
bash, WordPress, herramientas de desarrollo y algo de ocio.</p>
<p>Los dominios originales ya no existen o pertenecen a terceros. Los posts se recuperaron de la
<a href="https://web.archive.org/">Wayback Machine</a> de Internet Archive: <b>{total} posts</b> y
<b>{n_img} imágenes</b>. El aspecto imita el tema <i>Aeros</i> que usaba el blog.</p>
<h2>Por año</h2>
<div class="nk-tiles">{tiles}</div>
<h2>Los últimos</h2>
<ul class="nk-list">{ultimos}</ul>
<h2>Sobre esta recuperación</h2>
<ul>
<li>El texto es el original, sin editar.</li>
<li>Algunas imágenes nunca quedaron archivadas: aparecen como <em class="nk-missing">[imagen no recuperada]</em>.</li>
<li>Las imágenes alojadas en sitios externos conservan su enlace original y pueden no cargar.</li>
<li>Los vídeos y juegos embebidos con Flash ya no funcionan; queda el enlace.</li>
<li>Los comentarios de los lectores no se incluyen.</li>
</ul>
</div>
</div>
""")
    print(f"{total} posts, {n_img} imágenes -> {OUT}")


if __name__ == "__main__":
    main()
