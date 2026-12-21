import sys; sys.path.insert(0,"/home/claude/social-media/kit/tools")
from festas_base import ff, SYM, WORD, NAVY, LIME
from PIL import Image
from playwright.sync_api import sync_playwright
im=Image.open("/home/claude/out/sitecaps/nasuaia.png"); w,h=im.size
im.crop((int(.14*w),int(.55*h),int(.86*w),int(.98*h))).save("/home/claude/out/sitecaps/crops/nasuaia_chat.png")
logo=f'<span style="display:inline-flex;align-items:center;gap:12px">{SYM(38,dots="#fff",accent=LIME)}{WORD(30,"#fff",LIME)}</span>'
html=f"""<html><head><meta charset=utf-8><style>{ff}
*{{box-sizing:border-box}}body{{margin:0}}
.s{{width:1080px;height:1350px;position:relative;overflow:hidden;background:radial-gradient(rgba(255,255,255,.08) 1px,transparent 1.2px) 0 0/22px 22px,radial-gradient(900px 700px at 100% 100%,rgba(146,197,73,.28),transparent 60%),{NAVY};color:#fff;font-family:Inter;padding:72px}}
.big{{font-family:'Plus Jakarta Sans';font-weight:600;font-size:280px;line-height:250px;letter-spacing:-.06em;margin:0}}
.blk{{display:inline-block;background:{LIME};color:{NAVY};font-family:'Plus Jakarta Sans';font-weight:600;font-size:96px;line-height:104px;letter-spacing:-.04em;padding:6px 26px 14px;border-radius:14px;margin-top:10px}}
.sub{{font-family:'Plus Jakarta Sans';font-weight:600;font-size:48px;line-height:56px;letter-spacing:-.03em;margin:30px 0 0;color:#9AA7B0}}
.card{{position:absolute;right:72px;bottom:120px;width:540px;border-radius:20px;overflow:hidden;border-radius:24px;box-shadow:0 0 0 2px rgba(146,197,73,.55),0 30px 80px rgba(0,0,0,.5)}}
.foot{{position:absolute;left:72px;bottom:60px}}
</style></head><body><div class=s>
<p class=big>2027</p>
<span class=blk>o ano do agente.</span>
<p class=sub>Não é o ano da IA.<br>É o ano de quem executa.</p>
<img class=card src="file:///home/claude/out/sitecaps/crops/chatexec_card.png">
<div class=foot>{logo}</div></div></body></html>"""
open("/tmp/p09.html","w").write(html)
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={"width":1080,"height":1350})
    pg.goto("file:///tmp/p09.html"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(300)
    pg.locator(".s").screenshot(path="/home/claude/social-media/posts/2027-01/2027-01-09-ano-do-agente.png"); b.close()
