"""Mises en page alternatives pour render.py (champ "layout" du JSON).
Toutes gardent le même pied de page : lion fleuri juste à gauche de @leotime.fr, en bas à droite."""
import base64

BASE_CSS = """
*{margin:0;box-sizing:border-box}
body{width:1080px;height:1350px;background:#F8F4EA;font-family:Nunito;color:#1F3B2D;position:relative;overflow:hidden}
.wrap{position:absolute;inset:96px;display:flex;flex-direction:column;z-index:2}
.tag{display:inline-block;align-self:flex-start;background:#1F3B2D;color:#F8F4EA;font-weight:800;font-size:26px;letter-spacing:.08em;text-transform:uppercase;padding:14px 26px;border-radius:40px}
h1{font-family:Fraunces;font-weight:600;font-size:86px;line-height:1.05;letter-spacing:-.01em}
h1 em{font-style:normal;color:#E0864F}
.lead{font-size:36px;line-height:1.4;color:#3F5A4B;max-width:860px}
.foot{margin-top:auto;display:flex;justify-content:space-between;align-items:center;font-size:30px;font-weight:800}
.foot .handle{display:flex;align-items:center;gap:18px;color:#E0864F}.foot .handle svg{width:92px;height:92px}
.deco{position:absolute;border-radius:50%;z-index:1}
body.dark{background:#1F3B2D;color:#F8F4EA}
body.dark .tag{background:#F8F4EA;color:#1F3B2D}
body.dark .lead{color:#C9D6CB}
"""

HEAD = """<!doctype html><html><head><meta charset=utf-8>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,500;9..144,600&family=Nunito:wght@500;700;800&display=swap" rel=stylesheet>
<style>{css}</style></head>"""

CHECK = '<svg viewBox="0 0 24 24" width="30" height="30"><path d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke="#F8F4EA" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>'


def _icon(dl, name):
    return "data:image/svg+xml;base64," + base64.b64encode((dl / 'lion' / f"{name}.svg").read_bytes()).decode()


def _page(css, body_cls, deco, inner, logo):
    foot = f'<div class=foot><span>LeoTime</span><span class=handle>{logo}@leotime.fr</span></div>'
    return HEAD.replace("{css}", BASE_CSS + css) + f'<body class="{body_cls}">{deco}<div class=wrap>{inner}{foot}</div></body></html>'


def notif(po, dl, logo):
    css = """
.cards{display:flex;flex-direction:column;gap:22px;margin-top:56px}
.card{display:flex;align-items:center;gap:26px;background:#fff;border-radius:32px;padding:26px 34px;box-shadow:0 14px 34px rgba(31,59,45,.09);width:760px;font-size:32px}
.card:nth-child(2){margin-left:70px}.card:nth-child(3){margin-left:140px}
.av{flex:none;width:88px;height:88px;border-radius:50%;background:#FBE3CF;display:flex;align-items:center;justify-content:center}
.av img{width:72px;height:72px}
.card b{font-weight:800}.card small{display:block;font-size:24px;color:#8A9B90;font-weight:700;margin-top:4px}
"""
    deco = '<div class=deco style="right:-180px;top:-140px;width:560px;height:560px;background:#FBE3CF"></div>'
    cards = "".join(
        f'<div class=card><div class=av><img src="{_icon(dl, c["icon"])}"></div><div><b>{c["who"]}</b> {c["what"]}<small>{c["time"]}</small></div></div>'
        for c in po["items"])
    inner = f'<span class=tag>{po["tag"]}</span><div class=cards>{cards}</div><h1 style="margin-top:64px">{po["title"]}</h1><p class=lead style="margin-top:28px">{po["text"]}</p>'
    return _page(css, "", deco, inner, logo)


def score(po, dl, logo):
    css = """
body{background:#FBE3CF}
.board{background:#F8F4EA;border-radius:40px;padding:12px 52px;margin-top:56px}
.row{display:flex;justify-content:space-between;align-items:center;padding:34px 0;border-bottom:3px dashed #EBCDB3}
.row:last-child{border-bottom:none}
.row span{font-size:38px;font-weight:800}
.row b{font-family:Fraunces;font-weight:600;font-size:76px;color:#E0864F;line-height:1}
"""
    deco = '<div class=deco style="right:-120px;top:-160px;width:480px;height:480px;background:#F8F4EA;opacity:.55"></div>'
    rows = "".join(f'<div class=row><span>{a}</span><b>{b}</b></div>' for a, b in po["rows"])
    inner = f'<span class=tag>{po["tag"]}</span><h1 style="margin-top:56px">{po["title"]}</h1><div class=board>{rows}</div><p class=lead style="margin-top:44px">{po["text"]}</p>'
    return _page(css, "", deco, inner, logo)


def phone(po, dl, logo):
    css = """
.stage{flex:1;display:flex;align-items:center;justify-content:center}
.phone{width:360px;height:540px;border:14px solid #1F3B2D;border-radius:60px;background:#FFF8EE;position:relative;padding:66px 34px 0;box-shadow:0 24px 50px rgba(31,59,45,.18)}
.phone:before{content:"";position:absolute;top:18px;left:50%;transform:translateX(-50%);width:96px;height:22px;border-radius:12px;background:#1F3B2D}
.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:26px 22px}
.app{display:flex;flex-direction:column;align-items:center;gap:8px}
.app i{display:block;width:78px;height:78px;border-radius:24px}
.app u{display:block;width:50px;height:8px;border-radius:4px;background:#E3DDD0}
.app.leo i{background:#fff;border:4px solid #E0864F;display:flex;align-items:center;justify-content:center;box-shadow:0 10px 24px rgba(224,134,79,.35)}
.app.leo i svg{width:62px;height:62px}
.app.leo s{text-decoration:none;font-size:18px;font-weight:800;color:#1F3B2D}
.pill{position:absolute;left:50%;bottom:44px;transform:translateX(-50%);white-space:nowrap;background:#1F3B2D;color:#F8F4EA;font-weight:800;font-size:20px;padding:12px 22px;border-radius:30px}
"""
    deco = ('<div class=deco style="left:50%;top:640px;transform:translateX(-50%);width:600px;height:600px;background:#FBE3CF"></div>')
    cols = ["#E6EDE3", "#F3D9C4", "#E2E6EC", "#EDE3D3", None, "#E6EDE3", "#F3D9C4", "#EDE3D3", "#E2E6EC"]
    apps = "".join(
        (f'<div class="app leo"><i>{logo}</i><s>LeoTime</s></div>' if c is None else f'<div class=app><i style="background:{c}"></i><u></u></div>')
        for c in cols)
    inner = (f'<span class=tag>{po["tag"]}</span><h1 style="margin-top:48px">{po["title"]}</h1><p class=lead style="margin-top:22px">{po["text"]}</p>'
             f'<div class=stage><div class=phone><div class=grid>{apps}</div><div class=pill>+ Écran d\'accueil</div></div></div>')
    return _page(css, "", deco, inner, logo)


def clock(po, dl, logo):
    css = """
.big{font-family:Fraunces;font-weight:600;font-size:270px;line-height:1;color:#E0864F;margin-top:70px;letter-spacing:-.02em}
.moon{position:absolute;right:0;top:-10px;width:190px;height:190px}
.star{position:absolute;border-radius:50%;background:#F8F4EA}
"""
    stars = "".join(f'<div class="deco star" style="left:{x}px;top:{y}px;width:{s}px;height:{s}px;opacity:{o}"></div>'
                    for x, y, s, o in [(820, 340, 8, .7), (930, 520, 5, .5), (700, 240, 6, .45), (980, 760, 7, .6), (640, 600, 4, .4), (150, 1010, 6, .35), (880, 960, 5, .4)])
    deco = '<div class=deco style="right:-200px;bottom:-260px;width:640px;height:640px;background:#284A39"></div>' + stars
    inner = (f'<span class=tag>{po["tag"]}</span><img class=moon src="{_icon(dl, po["icon"])}">'
             f'<div class=big>{po["big"]}</div><h1 style="margin-top:40px">{po["title"]}</h1><p class=lead style="margin-top:30px">{po["text"]}</p>')
    return _page(css + ".wrap{position:absolute}", "dark", deco, inner, logo)


def bubbles(po, dl, logo):
    css = """
.chat{display:flex;flex-direction:column;gap:22px;margin-top:60px}
.b{align-self:flex-start;background:#fff;font-size:36px;font-weight:700;padding:26px 40px;border-radius:44px 44px 44px 12px;box-shadow:0 12px 28px rgba(31,59,45,.07)}
.b:nth-child(even){align-self:flex-end;background:#E0864F;color:#fff;border-radius:44px 44px 12px 44px}
.b.last{background:#1F3B2D;color:#F8F4EA}
"""
    deco = '<div class=deco style="left:-160px;top:420px;width:520px;height:520px;background:#E6EDE3"></div><div class=deco style="right:-140px;top:-170px;width:460px;height:460px;background:#FBE3CF"></div>'
    items = po["items"]
    bub = "".join(f'<div class="b{" last" if i == len(items) - 1 else ""}">{t}</div>' for i, t in enumerate(items))
    inner = f'<span class=tag>{po["tag"]}</span><h1 style="margin-top:56px">{po["title"]}</h1><div class=chat>{bub}</div><p class=lead style="margin-top:44px">{po["text"]}</p>'
    return _page(css, "", deco, inner, logo)


def checklist(po, dl, logo):
    css = """
body{background:#E6EDE3}
.list{background:#fff;border-radius:40px;padding:14px 48px;margin-top:52px}
.it{display:flex;align-items:center;gap:28px;padding:26px 0;border-bottom:2px solid #EEF2EC;font-size:38px;font-weight:800}
.it:last-child{border-bottom:none}
.ck{flex:none;width:58px;height:58px;border-radius:50%;background:#1F3B2D;display:flex;align-items:center;justify-content:center}
.it.todo .ck{background:#fff;border:4px solid #E0864F}
.it.todo{color:#E0864F}
"""
    deco = '<div class=deco style="right:-170px;top:-170px;width:520px;height:520px;background:#FBE3CF"></div>'
    items = "".join(
        (f'<div class="it todo"><span class=ck></span>{t[1:]}</div>' if t.startswith("~") else f'<div class=it><span class=ck>{CHECK}</span>{t}</div>')
        for t in po["items"])
    inner = f'<span class=tag>{po["tag"]}</span><h1 style="margin-top:56px">{po["title"]}</h1><div class=list>{items}</div><p class=lead style="margin-top:40px">{po["text"]}</p>'
    return _page(css, "", deco, inner, logo)


def manifesto(po, dl, logo):
    css = """
.panel{background:#1F3B2D;color:#F8F4EA;border-radius:44px;padding:30px 56px;margin-top:56px}
.no{display:flex;justify-content:space-between;align-items:center;padding:26px 0;border-bottom:2px solid #2F5240;font-family:Fraunces;font-weight:500;font-size:58px}
.no span{text-decoration:line-through;text-decoration-color:#E0864F;text-decoration-thickness:6px;color:#C9D6CB}
.no b{font-family:Nunito;font-weight:800;font-size:44px;color:#E0864F}
.yes{display:flex;justify-content:space-between;align-items:center;padding:30px 0 18px;font-size:36px;font-weight:800}
.yes b{background:#E0864F;color:#fff;padding:12px 28px;border-radius:30px;font-size:32px}
"""
    deco = '<div class=deco style="right:-160px;top:-160px;width:560px;height:560px;background:#FBE3CF"></div>'
    nos = "".join(f'<div class=no><span>{t}</span><b>✕</b></div>' for t in po["no"])
    inner = (f'<span class=tag>{po["tag"]}</span><h1 style="margin-top:56px">{po["title"]}</h1>'
             f'<div class=panel>{nos}<div class=yes><span>{po["yes"][0]}</span><b>{po["yes"][1]}</b></div></div>'
             f'<p class=lead style="margin-top:40px">{po["text"]}</p>')
    return _page(css, "", deco, inner, logo)


LAYOUTS = {"notif": notif, "score": score, "phone": phone, "clock": clock,
           "bubbles": bubbles, "checklist": checklist, "manifesto": manifesto}


def celebrate(po, dl, logo):
    css = """
.year{font-family:Fraunces;font-weight:600;font-size:300px;line-height:.95;color:#E0864F;margin-top:60px;letter-spacing:-.03em}
.conf{position:absolute;z-index:1}
"""
    import random
    rnd = random.Random(2027)
    cols = ["#E0864F", "#FBE3CF", "#F8F4EA", "#9DBBA6"]
    conf = ""
    n = 0
    while n < 34:
        x, y = rnd.randint(0, 1060), rnd.randint(0, 560)
        if not (y < 90 or (x > 790 and y < 560) or (x > 420 and y < 210)):
            continue
        n += 1
        w, h = rnd.choice([(14, 14), (10, 26), (24, 8), (12, 12)])
        r = "50%" if w == h else "4px"
        conf += f'<div class=conf style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;border-radius:{r};background:{rnd.choice(cols)};transform:rotate({rnd.randint(0,180)}deg);opacity:{rnd.choice([.9,.7,.5])}"></div>'
    deco = '<div class=deco style="left:-220px;bottom:-280px;width:700px;height:700px;background:#284A39"></div>' + conf
    inner = (f'<span class=tag>{po["tag"]}</span><div class=year>{po["big"]}</div>'
             f'<h1 style="margin-top:40px">{po["title"]}</h1><p class=lead style="margin-top:30px">{po["text"]}</p>')
    return _page(css, "dark", deco, inner, logo)


def name(po, dl, logo):
    css = """
body{background:#FBE3CF}
.hero{display:flex;align-items:center;gap:36px;margin-top:50px}
.hero b{font-family:Fraunces;font-weight:600;font-size:280px;line-height:.9;color:#1F3B2D;letter-spacing:-.03em}
.hero .lion{width:230px;height:230px;background:#F8F4EA;border-radius:50%;display:flex;align-items:center;justify-content:center;box-shadow:0 18px 40px rgba(224,134,79,.25)}
.hero .lion svg{width:190px;height:190px}
.chip{align-self:flex-start;margin-top:28px;background:#F8F4EA;color:#E0864F;font-weight:800;font-size:28px;padding:12px 26px;border-radius:30px}
"""
    deco = '<div class=deco style="right:-160px;top:-180px;width:560px;height:560px;background:#F8F4EA;opacity:.5"></div>'
    inner = (f'<span class=tag>{po["tag"]}</span><div class=hero><b>{po["big"]}</b><div class=lion>{logo}</div></div>'
             f'<span class=chip>{po["chip"]}</span>'
             f'<h1 style="margin-top:44px">{po["title"]}</h1><p class=lead style="margin-top:28px">{po["text"]}</p>')
    return _page(css, "", deco, inner, logo)


LAYOUTS.update({"celebrate": celebrate, "name": name})
