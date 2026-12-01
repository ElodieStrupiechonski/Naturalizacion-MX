#!/usr/bin/env python3
"""Genera el cuadernillo de bolsillo de Naturalización MX a partir de los datos de la app (index.html).

Salidas (en esta carpeta):
  cuadernillo-bolsillo.pdf        para leer en pantalla: índice, referencias cruzadas y glosario enlazados
  cuadernillo-imprimir-carta.pdf  para imprimir en hojas carta, doble cara: dos cuadernillos grapados por juego
  cuadernillo-imprimir-a4.pdf     lo mismo en A4

Requiere: Python 3, playwright (con Chromium), pypdf y opencv-python.
Uso: python3 cuadernillo/generar.py
"""
import html, json, random, re, unicodedata, io, pathlib, datetime
import cv2
from pypdf import PdfReader, PdfWriter, Transformation, PageObject
from playwright.sync_api import sync_playwright

AQUI = pathlib.Path(__file__).resolve().parent
RAIZ = AQUI.parent
URL = "https://elodiestrupiechonski.github.io/Naturalizacion-MX/"
DOI = "10.5281/zenodo.24725721"
VERSION = "1.3.1"
E = html.escape


def slug(s):
    s = unicodedata.normalize("NFD", s).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


def qr_svg(url, color="#13201a"):
    m = cv2.QRCodeEncoder.create().encode(url)
    n = m.shape[0]
    d = "".join(f"M{x} {y}h1v1h-1z" for y in range(n) for x in range(n) if m[y, x] == 0)
    return f'<svg class="qr" viewBox="0 0 {n} {n}" xmlns="http://www.w3.org/2000/svg" shape-rendering="crispEdges"><rect width="{n}" height="{n}" fill="#fff"/><path d="{d}" fill="{color}"/></svg>'


def datos():
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page()
        pg.goto((RAIZ / "index.html").as_uri())
        pg.wait_for_function("window.NMX")
        d = pg.evaluate("()=>{const N=window.NMX;const o={};for(const k in N)if(k!=='mapEstados')o[k]=N[k];o.map=N.mapEstados();return o}")
        b.close()
    src = (RAIZ / "index.html").read_text(encoding="utf-8")
    i = src.index('<svg xmlns="http://www.w3.org/2000/svg" style="position:absolute')
    d["sprite"] = src[i:src.index("</svg>", i) + 6]
    return d


def ic(n, cls=""):
    return f'<svg class="ic {cls}" aria-hidden="true"><use href="#i-{n}"/></svg>' if n else ""


def plate(era, trio):
    a, b, c = trio
    return f'<div class="plate t-{era}">{ic(a, "st-" + era + " ps")}{ic(b, "st-" + era + " pc2")}{ic(c, "st-" + era + " ps")}<i class="gstrip"></i></div>'


def mod_plate(D, mid):
    if mid in D["MODPLATE"]:
        k = D["MODPLATE"][mid]
        return plate(D["PERA"][k], D["PLATES"][k])
    if mid in D["XPL"]:
        return plate(*D["XPL"][mid])
    return ""


def enlazar_glosario(htm, G, usados):
    """Enlaza la primera aparición de cada término del glosario en los textos (no dentro de etiquetas)."""
    terms = sorted(G, key=lambda g: -len(g[0]))
    partes = re.split(r"(<[^>]+>)", htm)
    for t in terms:
        if t[0] in usados:
            continue
        pat = re.compile(r"(?<![\wÁÉÍÓÚáéíóúñÑ])(" + re.escape(t[0]) + r")(?![\wÁÉÍÓÚáéíóúñÑ])", re.I)
        dentro = 0
        for k, x in enumerate(partes):
            if x.startswith("<"):
                if x.startswith("<a"):
                    dentro += 1
                elif x.startswith("</a"):
                    dentro -= 1
                continue
            if dentro:
                continue
            if pat.search(x):
                partes[k] = pat.sub(lambda m: f'<a class="gl" href="#g-{slug(t[0])}">{m.group(1)}</a>', x, count=1)
                usados.add(t[0])
                break
    return "".join(partes)


CSS = r"""
@page{size:4.25in 5.5in;margin:9mm 8mm 12mm 11mm;@bottom-center{content:counter(page);font:600 8pt "Fira Sans",sans-serif;color:#00613f}}
@page :left{margin:9mm 11mm 12mm 8mm}
@page portada{margin:0;@bottom-center{content:none}}
@page blanca{@bottom-center{content:none}}
*{box-sizing:border-box}
html{-webkit-print-color-adjust:exact;print-color-adjust:exact}
body{margin:0;font:10pt/1.34 "Crimson Text",Georgia,serif;color:#1d241f;hyphens:auto;text-align:left}
h1,h2,h3,.sans{font-family:"Fira Sans",sans-serif}
h1{font-size:17pt;line-height:1.08;margin:0 0 2mm;color:#00613f;font-weight:800}
h2{font-size:12pt;line-height:1.15;margin:4mm 0 1.5mm;color:#00613f;font-weight:700;break-after:avoid}
h3{font-size:9.6pt;margin:3mm 0 1mm;color:#13201a;font-weight:700;break-after:avoid}
p{margin:0 0 1.6mm}ul{margin:0 0 2mm;padding-left:4mm}li{margin:.5mm 0}
a{color:inherit;text-decoration:none}
a.gl{border-bottom:.6pt dotted #00613f}
a.gl::after{content:"g";font:600 5pt "Fira Sans",sans-serif;color:#00613f;vertical-align:super;margin-left:.3mm}
.ref{font:600 7.4pt "Fira Sans",sans-serif;color:#d1006f;white-space:nowrap}
.parte{break-before:page}
.opener{display:flex;flex-direction:column;gap:2mm;margin-bottom:3mm}
.kick{font:700 7.4pt "Fira Sans",sans-serif;letter-spacing:.06em;text-transform:uppercase;color:#d1006f}
.small{font-size:8.6pt}.mut{color:#5a6b62}
.ic{width:5mm;height:5mm;fill:none;stroke:currentColor;stroke-width:2.6;stroke-linecap:round;stroke-linejoin:round;vertical-align:middle}
.ic.st-codex{fill:#e2a23b;stroke:#1b1b1b;stroke-width:3.2}.ic.st-grabado{fill:url(#hatch);stroke:#3b2a1a;stroke-width:2.6}
.ic.st-lino{fill:#1b1b1b;stroke:#1b1b1b;stroke-width:3.4}.ic.st-mural{fill:#c1121f;stroke:#1b1b1b;stroke-width:3}.ic.st-linea{fill:none;stroke:#00613f;stroke-width:2.4}
.t-codex{background:#f1dfba}.t-grabado{background:#f4eee2}.t-lino{background:#ebe4d6}.t-mural{background:#f3c766}.t-linea{background:#e7f1ec}
.plate{position:relative;display:flex;align-items:flex-end;justify-content:center;gap:2mm;height:23mm;border-radius:3mm;border:.5mm solid #1b1b1b;padding:2mm 3mm 4.5mm;overflow:hidden}
.plate .ps{width:9mm;height:9mm}.plate .pc2{width:15mm;height:15mm}
.gstrip,.greca{display:block;height:3mm;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='28' height='14' viewBox='0 0 28 14'%3E%3Cpath d='M0 12.5H28M6 12.5V2H22V9.5H14V6' fill='none' stroke='%231b1b1b' stroke-width='2'/%3E%3C/svg%3E") repeat-x;background-size:auto 3mm}
.gstrip{position:absolute;left:0;right:0;bottom:0;opacity:.7}
.greca{margin:2mm 0;opacity:.85}.greca.rosa{background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='28' height='14' viewBox='0 0 28 14'%3E%3Cpath d='M0 12.5H28M6 12.5V2H22V9.5H14V6' fill='none' stroke='%23d1006f' stroke-width='2'/%3E%3C/svg%3E")}
/* portada */
.cover{page:portada;height:5.5in;width:4.25in;background:#004a30;color:#fff;padding:12mm 10mm 9mm;display:flex;flex-direction:column;gap:4mm;position:relative}
.cover h1{color:#fff;font-size:21pt}.cover .sub{font:500 9.2pt/1.3 "Fira Sans",sans-serif;color:#cfe6da}
.cover .plate{height:34mm;border-color:#fff}.cover .plate .ps{width:13mm;height:13mm}.cover .plate .pc2{width:22mm;height:22mm}
.cover .foot{margin-top:auto;font:500 7.6pt/1.35 "Fira Sans",sans-serif;color:#cfe6da}
.cover .greca{position:absolute;left:0;right:0;opacity:1}
.toc a{display:flex;gap:2mm;align-items:baseline;font-family:"Fira Sans",sans-serif;font-size:8.8pt;padding:.7mm 0}
.toc a .dots{flex:1;border-bottom:.5pt dotted #9aa}.toc .lvl2{padding-left:4mm;font-size:8.2pt;color:#3e4c45}
.box{border:.4mm solid #00613f;border-radius:2.5mm;padding:2.5mm 3mm;margin:2.5mm 0;break-inside:avoid}
.box.rosa{border-color:#d1006f}
.qrbox{display:flex;gap:3mm;align-items:center}.qr{width:24mm;height:24mm;flex:none}
.tips li{margin:.8mm 0}
.links{font:7.4pt/1.3 "Fira Sans",sans-serif;color:#3e4c45;word-break:break-all}
.navs{font:600 7.6pt "Fira Sans",sans-serif;display:flex;flex-wrap:wrap;gap:1mm 3mm;margin:1mm 0 2mm}
.navs a{color:#d1006f}
/* línea del tiempo */
.per{border-left:1.2mm solid var(--c);padding-left:2.5mm;margin:2mm 0 3mm;break-inside:auto}
.per h3{color:var(--c);margin-top:0}
.ev{display:grid;grid-template-columns:17mm 1fr;gap:1.5mm;font-size:9.2pt;padding:.6mm 0;border-top:.3pt solid #d9e2dc;break-inside:avoid}
.ev b{font:700 8pt "Fira Sans",sans-serif;color:var(--c)}
/* personajes, cifras, glosario */
.pers{margin:0 0 2mm;break-inside:avoid}.pers b{font-family:"Fira Sans",sans-serif;font-size:9pt}
.cif{display:grid;grid-template-columns:20mm 1fr;gap:2mm;align-items:baseline;padding:1mm 0;border-top:.3pt solid #d9e2dc;break-inside:avoid}
.cif .n{font:800 13pt/1 "Fira Sans",sans-serif;color:#d1006f}
.gls{margin:0 0 2.2mm;break-inside:avoid}.gls b{font-family:"Fira Sans",sans-serif;font-size:9.2pt}.pron{font:7.6pt "Fira Sans",sans-serif;color:#5a6b62}
/* preguntas y respuestas */
.q{margin:0 0 2.6mm;break-inside:avoid}.q .n{font:800 8.4pt "Fira Sans",sans-serif;color:#00613f}
.op{list-style:none;padding:0;margin:.6mm 0 0;display:grid;grid-template-columns:1fr 1fr;gap:.3mm 2.5mm;font-size:9.2pt}
.op.uno{grid-template-columns:1fr}.op li{margin:0}.op i{font:600 7.6pt "Fira Sans",sans-serif;color:#5a6b62;font-style:normal;margin-right:1mm}
.ans{font-size:9pt;margin:0 0 1.5mm;break-inside:avoid}.ans .n{font:800 8pt "Fira Sans",sans-serif;color:#00613f}.ans .l{font:800 8.4pt "Fira Sans",sans-serif;color:#d1006f}
.tb{width:100%;border-collapse:collapse;font-size:8.8pt}.tb td{padding:.6mm 1mm;border-top:.3pt solid #d9e2dc;vertical-align:top}.tb td:first-child{font:600 7.6pt "Fira Sans",sans-serif;color:#5a6b62;width:6mm}
.mapa{break-before:page;position:relative;height:115mm;overflow:hidden}
.mapa svg{position:absolute;width:113mm;height:auto;left:50%;top:50%;transform:translate(-50%,-50%) rotate(-90deg)}
.mapa p{position:absolute;left:0;bottom:0;margin:0;font:7pt "Fira Sans",sans-serif;color:#5a6b62}
.notas{page:blanca;break-before:page;height:116mm}
.notas h2{margin:0 0 1mm}.notas i{display:block;height:6.8mm;border-bottom:.3mm solid #c9d6cf}
.back{break-before:page;page:portada;height:5.5in;width:4.25in;background:#004a30;color:#fff;padding:12mm 10mm;display:flex;flex-direction:column;gap:4mm;position:relative}
.back h2{color:#fff}.back p{font:500 8.4pt/1.4 "Fira Sans",sans-serif;color:#cfe6da}.back .qr{width:40mm;height:40mm;border-radius:2mm}
.back .greca{position:absolute;left:0;right:0;opacity:1}
"""


def construir(D, pg, pad=0, pad1=0):
    """pg: dict ancla -> número de página (vacío en la primera pasada)."""
    P = lambda a: f'<a class="ref" href="#{a}">p. {pg.get(a, "00")}</a>'
    MODS = D["MODS"]
    G = D["GLOS"]
    gmod = {}
    # preguntas por módulo, con opciones barajadas de forma reproducible
    preg, num = {}, 0
    for m in MODS:
        L = []
        for r in D["RAW"][m["id"]]:
            num += 1
            ops = [r[1], r[2], r[3], r[4]]
            random.Random(r[0]).shuffle(ops)
            L.append(dict(n=num, q=r[0], ops=ops, a=r[1], k="abcd"[ops.index(r[1])], e=r[5], tip=D["TIPS"].get(r[0])))
        preg[m["id"]] = L
    h = []
    # ---- portada
    h.append(f'''<section class="cover"><i class="greca rosa" style="top:0"></i>
<p class="kick" style="color:#ff8cc6">Cuadernillo de bolsillo</p>
<h1>Historia y cultura de México</h1>
<p class="sub">Todo para repasar el examen de la carta de naturalización: fichas, línea del tiempo, personajes, cifras, mapa, glosario y {num} preguntas con respuestas.</p>
{plate("codex", ["pyr", "nopal", "serp"])}
<p class="foot">Naturalización MX · versión {VERSION} · de luna apps<br>Herramienta independiente: <b>no es una publicación oficial</b> de la Secretaría de Relaciones Exteriores.</p>
<i class="greca rosa" style="bottom:0"></i></section>''')
    # ---- cómo usar
    h.append(f'''<section class="parte" id="uso"><h1>Cómo usar este cuadernillo</h1>
<ul><li>Lea una <b>ficha</b> y después responda sus <b>preguntas</b> sin mirar; compruebe en <b>Respuestas</b>.</li>
<li>Las palabras con <a class="gl" href="#glosario">subrayado punteado</a> están en el <b>glosario</b>.</li>
<li>Las referencias en rosa ({P("indice")}) llevan a otra página; en el PDF se pueden tocar.</li>
<li>Para practicar con simulacros, mapas interactivos y un plan de estudio, use la versión interactiva (gratuita, sin anuncios).</li></ul>
<div class="box qrbox">{qr_svg(URL)}<div class="small"><b class="sans">Versión interactiva</b><br>Escanee el código o abra:<br><a class="links" href="{E(URL)}">{E(URL)}</a></div></div>
<h2>El examen</h2>
<ul class="small"><li>10 preguntas de opción múltiple; se aprueba con <b>8 aciertos</b>.</li>
<li>Examen de español aparte (lectura y redacción): 5 de 6.</li>
<li>Dos intentos (primera y segunda cita); tras dos fracasos hay que esperar un año.</li>
<li>Mayores de 60 años, menores y personas refugiadas solo presentan el de español.</li></ul>
<p class="small mut">Las preguntas de este cuadernillo son de práctica, no las del examen.</p></section>''')
    # ---- índice
    toc = [("fichas", "Fichas de estudio", 1)] + [(f"f-{m['id']}", f"{i + 1}. {m['t']}", 2) for i, m in enumerate(MODS)] + [
        ("linea", "Línea del tiempo", 1), ("personajes", "Personajes", 1), ("cifras", "Cifras clave", 1), ("estados", "Estados y capitales", 1),
        ("preguntas", "Preguntas de práctica", 1), ("respuestas", "Respuestas", 1), ("glosario", "Glosario", 1)]
    h.append('<section class="parte" id="indice"><h1>Índice</h1><div class="toc">' + "".join(
        f'<a href="#{a}" class="{"lvl2" if l == 2 else ""}"><span>{E(t)}</span><span class="dots"></span><span>{pg.get(a, "00")}</span></a>' for a, t, l in toc) + "</div></section>")
    # ---- fichas
    usados = set()
    h.append(f'<section class="parte" id="fichas"><p class="kick">Parte 1</p><h1>Fichas de estudio</h1><p>Once fichas que cubren los cuatro ejes de la bibliografía oficial. Al final de cada una: trucos para recordar y la página de sus preguntas.</p>{plate("grabado", ["libro", "perg", "pluma"])}</section>')
    for i, m in enumerate(MODS):
        f = enlazar_glosario(m["f"], G, usados)
        tips = [t["tip"] for t in preg[m["id"]] if t["tip"]]
        tips = list(dict.fromkeys(tips))
        links = D["LINKS"].get(m["id"], [])
        h.append(f'''<section class="parte" id="f-{m["id"]}"><p class="kick">Ficha {i + 1} · {E(m["eje"])}</p><h1>{E(m["t"])}</h1>{mod_plate(D, m["id"])}
<div class="navs"><a href="#p-{m["id"]}">Preguntas {P("p-" + m["id"])}</a><a href="#r-{m["id"]}">Respuestas {P("r-" + m["id"])}</a></div>{f}
{'<div class="box rosa"><h3 style="margin-top:0">Trucos para recordar</h3><ul class="tips small">' + "".join(f"<li>{E(t)}</li>" for t in tips) + "</ul></div>" if tips else ""}
{'<p class="links">Para profundizar: ' + " · ".join(f'{E(t)} (<a href="{E(u)}">{E(u)}</a>)' for t, u in links) + "</p>" if links else ""}</section>''')
    # ---- línea del tiempo
    h.append(f'<section class="parte" id="linea"><p class="kick">Parte 2</p><h1>Línea del tiempo</h1><p>Doce periodos, de los olmecas a hoy. Las fechas con «c.» son aproximadas.</p>{plate("codex", ["sol", "pyr", "cal"])}')
    for k, p in enumerate(D["PER"]):
        evs = sorted(p["e"], key=lambda e: e[0])
        h.append(f'<div class="per" style="--c:{p["c"]}"><h3>{E(p["n"])} <span class="pron">· {E(p["r"])}</span></h3><p class="small">{E(p["f"])}</p>' + "".join(f'<div class="ev"><b>{E(e[1])}</b><span>{E(e[2])}</span></div>' for e in evs) + "</div>")
    h.append("</section>")
    # ---- personajes
    h.append(f'<section class="parte" id="personajes"><p class="kick">Parte 3</p><h1>Personajes</h1><p>Sesenta personas que conviene ubicar: quién fue, cuándo vivió y un dato para recordarla.</p>')
    orden = [m["id"] for m in MODS]
    for mid in orden:
        L = [x for x in D["PERS"] if x[2] == mid]
        if not L:
            continue
        h.append(f'<h2>{E(D["MODN"][mid])} <a class="ref" href="#f-{mid}">ficha p. {pg.get("f-" + mid, "00")}</a></h2>')
        for x in L:
            h.append(f'<p class="pers"><b>{E(x[0])}</b> <span class="pron">({E(x[1])})</span><br>{E(x[3])}. <span class="mut">{E(x[4])}</span></p>')
    h.append("</section>")
    # ---- cifras
    h.append('<section class="parte" id="cifras"><p class="kick">Parte 4</p><h1>Cifras clave</h1><p>Los números que más se preguntan, cada uno con su truco.</p>' + "".join(
        f'<div class="cif"><span class="n">{E(c[0])}</span><span><b class="sans" style="font-size:8.8pt">{E(c[1])}</b><br><span class="small">{E(c[2])}</span></span></div>' for c in D["CIF"]) + "</section>")
    # ---- estados
    caps = D["CAPS"]
    h.append(f'<section class="parte" id="estados"><p class="kick">Parte 5</p><h1>Estados y capitales</h1><p>31 estados y la Ciudad de México. El número de cada estado corresponde al del mapa de la página siguiente.</p><table class="tb">' + "".join(
        f'<tr><td>{i + 1}</td><td><b class="sans" style="font-size:8.4pt">{E(e)}</b></td><td>{E(c)}</td></tr>' for i, (e, c) in enumerate(caps)) + '<tr><td>★</td><td><b class="sans" style="font-size:8.4pt">Ciudad de México</b></td><td>capital del país</td></tr></table>')
    h.append(f'<div class="mapa">{D["map"]}<p>Gire el cuadernillo: el norte queda a la izquierda.</p></div></section>')
    # ---- preguntas
    h.append(f'<section class="parte" id="preguntas"><p class="kick">Parte 6</p><h1>Preguntas de práctica</h1><p>{num} preguntas, en el orden de las fichas. Marque su respuesta y compruébela en <a class="ref" href="#respuestas">Respuestas p. {pg.get("respuestas", "00")}</a>. En el examen se aprueba con 8 de 10.</p>{plate("mural", ["medalla", "estrella", "perg"])}</section>')
    h.insert(-1, "".join('<section class="notas"><h2>Notas</h2>' + '<i></i>' * 15 + '</section>' for _ in range(pad1)))
    for i, m in enumerate(MODS):
        h.append(f'<section class="{"parte" if i == 0 else ""}" id="p-{m["id"]}"><h2 style="margin-top:{0 if i == 0 else 4}mm">Preguntas {i + 1} · {E(m["t"])}</h2><div class="navs"><a href="#f-{m["id"]}">Ficha {P("f-" + m["id"])}</a><a href="#r-{m["id"]}">Respuestas {P("r-" + m["id"])}</a></div>')
        for t in preg[m["id"]]:
            uno = any(len(o) > 24 for o in t["ops"])
            h.append(f'<div class="q" id="q{t["n"]}"><span class="n">{t["n"]}.</span> {E(t["q"])}<ol class="op{" uno" if uno else ""}">' + "".join(f"<li><i>{'abcd'[j]})</i>{E(o)}</li>" for j, o in enumerate(t["ops"])) + "</ol></div>")
        h.append("</section>")
    # ---- respuestas
    h.append('<section class="parte" id="respuestas"><p class="kick">Parte 7</p><h1>Respuestas</h1><p>Cada número lleva a su pregunta; la letra es la opción correcta.</p>')
    for i, m in enumerate(MODS):
        h.append(f'<h2 id="r-{m["id"]}">Respuestas {i + 1} · {E(m["t"])} <a class="ref" href="#f-{m["id"]}">ficha p. {pg.get("f-" + m["id"], "00")}</a></h2>')
        for t in preg[m["id"]]:
            h.append(f'<p class="ans"><a class="n" href="#q{t["n"]}">{t["n"]}.</a> <span class="l">{t["k"]})</span> <b>{E(t["a"])}</b>. {E(t["e"])}{(" <i>Truco: " + E(t["tip"]) + "</i>") if t["tip"] else ""}</p>')
    h.append("</section>")
    # ---- glosario
    h.append('<section class="parte" id="glosario"><p class="kick">Parte 8</p><h1>Glosario</h1><p>Palabras en náhuatl y en maya, y términos de historia y civismo. Pronunciación aproximada, con la sílaba tónica en mayúsculas.</p>')
    for g in sorted(G, key=lambda g: slug(g[0])):
        mid = g[5]
        mi = next((i for i, m in enumerate(MODS) if m["id"] == mid), None)
        ref = f' <a class="ref" href="#f-{mid}">ficha {mi + 1} p. {pg.get("f-" + mid, "00")}</a>' if mi is not None else ""
        h.append(f'<p class="gls" id="g-{slug(g[0])}"><b>{E(g[0])}</b>{(" <span class=pron>[" + E(g[1]) + "]</span>") if g[1] else ""} <span class="pron">· {E(g[2])}</span><br>{E(g[3])}{ref}</p>')
    h.append("</section>")
    # ---- notas (para completar un múltiplo de 4 páginas)
    for _ in range(pad):
        h.append('<section class="notas"><h2>Notas</h2>' + '<i></i>' * 15 + '</section>')
    # ---- contraportada
    hoy = datetime.date.today().isoformat()
    h.append(f'''<section class="back"><i class="greca rosa" style="top:0"></i><h2>Practique con la versión interactiva</h2>
{qr_svg(URL)}
<p><a href="{E(URL)}">{E(URL)}</a><br>Gratis, sin anuncios, sin cuentas y sin recopilar datos. Funciona sin internet una vez abierta.</p>
<p>Cítese como: Strupiechonski, E. (2026). <i>Historia y cultura de México: repaso para la naturalización (Naturalización MX)</i>. Zenodo. <a href="https://doi.org/{DOI}">https://doi.org/{DOI}</a></p>
<p>© 2026 Elodie Strupiechonski · de luna apps · Licencia CC BY-NC-SA 4.0 · Elaborado con asistencia de inteligencia artificial y revisado por la autora · Herramienta independiente, no oficial · Generado el {hoy}.</p>
<i class="greca rosa" style="bottom:0"></i></section>''')
    return f'<!DOCTYPE html><html lang="es-MX"><head><meta charset="utf-8"><title>Naturalización MX · cuadernillo de bolsillo</title><style>{CSS}</style></head><body>{D["sprite"]}{"".join(h)}</body></html>'


ANCLAS = None


def paginas(pdf_bytes, D):
    """Encuentra la página de cada ancla buscando el texto de su encabezado."""
    r = PdfReader(io.BytesIO(pdf_bytes))
    norm = lambda x: re.sub(r"\s+", " ", unicodedata.normalize("NFKC", x)).casefold()
    txt = [norm(p.extract_text() or "") for p in r.pages]
    busca = {"uso": "Cómo usar este cuadernillo", "indice": "Índice", "fichas": "Fichas de estudio Once fichas", "linea": "Línea del tiempo Doce periodos",
             "personajes": "Personajes Sesenta", "cifras": "Cifras clave Los números", "estados": "Estados y capitales 31 estados",
             "preguntas": "preguntas, en el orden de las fichas", "respuestas": "Respuestas Cada número", "glosario": "Glosario Palabras"}
    for i, m in enumerate(D["MODS"]):
        busca[f"f-{m['id']}"] = f"Ficha {i + 1} ·"
        busca[f"p-{m['id']}"] = f"Preguntas {i + 1} ·"
        busca[f"r-{m['id']}"] = f"Respuestas {i + 1} ·"
    out = {}
    for a, t in busca.items():
        for k, x in enumerate(txt):
            if norm(t) in x:
                out[a] = k + 1
                break
    faltan = [a for a in busca if a not in out]
    if faltan:
        raise SystemExit(f"No se encontraron en el PDF: {faltan}")
    return out, len(r.pages)


def pdf_de(page, htm):
    page.set_content(htm, wait_until="load")
    page.evaluate("document.fonts.ready")
    return page.pdf(prefer_css_page_size=True, print_background=True, tagged=True, outline=True)


def imponer(src_pdf, papel, rango):
    """Cuadernillo grapado con las páginas de «rango»; cada hoja lleva dos copias idénticas del mismo pliego (arriba y abajo)."""
    r = PdfReader(io.BytesIO(src_pdf))
    n = len(rango)
    assert n % 4 == 0, n
    W, H = (612, 792) if papel == "carta" else (595.28, 841.89)
    pw, ph = float(r.pages[0].mediabox.width), float(r.pages[0].mediabox.height)
    s = min((W / 2) / pw, (H / 2) / ph)
    w = PdfWriter()
    for k in range(n // 4):
        for izq, der in ((n - 2 * k, 2 * k + 1), (2 * k + 2, n - 2 * k - 1)):
            hoja = PageObject.create_blank_page(width=W, height=H)
            for banda in (H / 2, 0):
                oy = banda + (H / 2 - ph * s) / 2
                for j, num in enumerate((izq, der)):
                    x = W / 2 - pw * s if j == 0 else W / 2  # las dos páginas se tocan en el doblez
                    hoja.merge_transformed_page(r.pages[rango[num - 1] - 1], Transformation().scale(s).translate(x, oy))
            w.add_page(hoja)
    b = io.BytesIO()
    w.write(b)
    return b.getvalue(), n // 4


def unir(partes):
    w = PdfWriter()
    for x in partes:
        for pag in PdfReader(io.BytesIO(x)).pages:
            w.add_page(pag)
    b = io.BytesIO()
    w.write(b)
    return b.getvalue()


def guias(papel, etiquetas, page):
    """Página de guías: línea de corte, marcas de doblez y número de hoja, para superponer."""
    W, H = ("8.5in", "11in") if papel == "carta" else ("210mm", "297mm")
    pags = []
    for nombre, k, hojas in etiquetas:
        for lado in ("frente", "reverso"):
            pags.append(f'''<div class="g"><div class="corte"></div><div class="dob t"></div><div class="dob b"></div><div class="dob t2"></div><div class="dob b2"></div>
<span class="lab">{nombre} · hoja {k + 1} de {hojas} · {lado} · cortar por la línea punteada</span></div>''')
    htm = f'''<!DOCTYPE html><html><head><style>@page{{size:{W} {H};margin:0}}body{{margin:0}}
.g{{position:relative;width:{W};height:{H};break-after:page;overflow:hidden}}
.corte{{position:absolute;left:0;right:0;top:50%;border-top:.3mm dashed #999}}
.dob{{position:absolute;left:50%;width:0;height:4mm;border-left:.3mm solid #bbb}}.dob.t{{top:0}}.dob.b{{top:calc(50% - 4mm)}}.dob.t2{{top:50%}}.dob.b2{{bottom:0}}
.lab{{position:absolute;left:3mm;top:calc(50% - 3.6mm);font:6.5pt sans-serif;color:#999}}</style></head><body>{"".join(pags)}</body></html>'''
    page.set_content(htm)
    return page.pdf(prefer_css_page_size=True)


def superponer(base, capa):
    rb, rc = PdfReader(io.BytesIO(base)), PdfReader(io.BytesIO(capa))
    w = PdfWriter()
    for a, c in zip(rb.pages, rc.pages):
        a.merge_page(c)
        w.add_page(a)
    b = io.BytesIO()
    w.write(b)
    return b.getvalue()


def main():
    D = datos()
    with sync_playwright() as p:
        b = p.chromium.launch()
        page = b.new_page()
        pg, pad, pad1 = {}, 0, 0
        for _ in range(6):  # repite hasta que números de página y relleno queden estables
            pdf = pdf_de(page, construir(D, pg, pad, pad1))
            nuevo, n = paginas(pdf, D)
            n1 = nuevo["preguntas"] - 1
            p1 = (pad1 + (4 - n1 % 4) % 4) % 4 if n1 % 4 else pad1
            p2 = (pad + (4 - n % 4) % 4) % 4 if n % 4 else pad
            if nuevo == pg and p1 == pad1 and p2 == pad and n % 4 == 0 and n1 % 4 == 0:
                break
            pg, pad, pad1 = nuevo, p2, p1
        else:
            raise SystemExit("no se estabilizó la paginación")
        (AQUI / "cuadernillo-bolsillo.pdf").write_bytes(pdf)
        (AQUI / "cuadernillo.html").write_text(construir(D, pg, pad, pad1), encoding="utf-8")
        tomos = [("Tomo 1 · Estudio", list(range(1, n1 + 1))), ("Tomo 2 · Práctica", list(range(n1 + 1, n + 1)))]
        for papel in ("carta", "a4"):
            partes, etiquetas = [], []
            for nombre, rango in tomos:
                imp, hojas = imponer(pdf, papel, rango)
                partes.append(imp)
                etiquetas += [(nombre, k, hojas) for k in range(hojas)]
            imp = unir(partes)
            imp = superponer(imp, guias(papel, etiquetas, page))
            (AQUI / f"cuadernillo-imprimir-{papel}.pdf").write_bytes(imp)
        b.close()
    print(f"{n} páginas: tomo 1 = 1–{n1} ({n1 // 4} hojas), tomo 2 = {n1 + 1}–{n} ({(n - n1) // 4} hojas)")
    print(json.dumps(pg, ensure_ascii=False))

if __name__ == "__main__":
    main()
