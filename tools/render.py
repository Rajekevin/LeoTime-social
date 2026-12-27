import sys, json, pathlib, asyncio
from playwright.async_api import async_playwright
dl = pathlib.Path(sys.argv[1]); out = pathlib.Path(sys.argv[2]); out.mkdir(exist_ok=True)
posts = json.load(open(sys.argv[3]))
TPL = """<!doctype html><html><head><meta charset=utf-8>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,500;9..144,600&family=Nunito:wght@500;700;800&display=swap" rel=stylesheet>
<style>
*{margin:0;box-sizing:border-box}
body{width:1080px;height:1350px;background:#F8F4EA;font-family:Nunito;color:#1F3B2D;position:relative;overflow:hidden}
.blob{position:absolute;right:-160px;top:-160px;width:620px;height:620px;border-radius:50%;background:#FBE3CF}
.blob2{position:absolute;left:-120px;bottom:-200px;width:460px;height:460px;border-radius:50%;background:#E6EDE3}
.wrap{position:absolute;inset:96px 96px 96px 96px;display:flex;flex-direction:column}
.tag{display:inline-block;align-self:flex-start;background:#1F3B2D;color:#F8F4EA;font-weight:800;font-size:26px;letter-spacing:.08em;text-transform:uppercase;padding:14px 26px;border-radius:40px}
.icon{width:300px;height:300px;margin:56px 0 40px}
h1{font-family:Fraunces;font-weight:600;font-size:86px;line-height:1.05;letter-spacing:-.01em}
h1 em{font-style:normal;color:#E0864F}
p{font-size:38px;line-height:1.4;margin-top:34px;color:#3F5A4B;max-width:820px}
.foot{margin-top:auto;display:flex;justify-content:space-between;align-items:center;font-size:30px;font-weight:800}
.foot .handle{display:flex;align-items:center;gap:18px;color:#E0864F}.foot .handle svg{width:92px;height:92px}
</style></head><body><div class=blob></div><div class=blob2></div>
<div class=wrap><span class=tag>{tag}</span><img class=icon src="data:image/svg+xml;base64,{svg}">
<h1>{title}</h1><p>{text}</p>
<div class=foot><span>LeoTime</span><span class=handle>{logo}@leotime.fr</span></div></div></body></html>"""
import base64
sys.path.insert(0, str(pathlib.Path(__file__).parent)); import layouts
LOGO=(dl/'leo-logo.svg').read_text()
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={"width":1080,"height":1350})
        for i,po in enumerate(posts,1):
            if po.get("layout","classic")!="classic":
                html = layouts.LAYOUTS[po["layout"]](po, dl, LOGO)
                await pg.set_content(html, wait_until="networkidle"); await pg.evaluate("document.fonts.ready")
                await pg.screenshot(path=str(out/po["file"])); continue
            svg = base64.b64encode((dl/'lion'/f"{po['icon']}.svg").read_bytes()).decode()
            html = TPL.replace("{tag}",po["tag"]).replace("{svg}",svg).replace("{title}",po["title"]).replace("{text}",po["text"]).replace("{logo}",LOGO)
            await pg.set_content(html, wait_until="networkidle"); await pg.evaluate("document.fonts.ready")
            await pg.screenshot(path=str(out/po["file"]))
        await b.close()
asyncio.run(main())
