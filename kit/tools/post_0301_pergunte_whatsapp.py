import sys; sys.path.insert(0,"/home/claude/social-media/kit/tools")
from festas_base import ff, SYM, WORD, NAVY, LIME, GTXT
from playwright.sync_api import sync_playwright
WA=open("/tmp/si/package/icons/whatsapp.svg").read().replace("<svg ",'<svg fill="#25D366" width="30" height="30" ')
AV="file:///home/claude/out/wa-icon/4metrics-pergunte-A-navy.png"
def chk(): return '<svg width="22" height="14" viewBox="0 0 22 14"><path d="M1 7l4 4 8-9M8 11l1 1 9-10" fill="none" stroke="#53BDEB" stroke-width="2" stroke-linecap="round"/></svg>'
def html(dark):
    bg = (f"radial-gradient(rgba(255,255,255,.08) 1px,transparent 1.2px) 0 0/22px 22px,radial-gradient(900px 700px at 100% 100%,rgba(146,197,73,.30),transparent 60%),{NAVY}" if dark
          else f"radial-gradient(rgba(5,19,28,.07) 1px,transparent 1.2px) 0 0/22px 22px,radial-gradient(900px 700px at 100% 0%,rgba(146,197,73,.30),transparent 62%),#fff")
    ink = "#fff" if dark else NAVY; g = LIME if dark else GTXT
    badge = (f'<span class=bdg style="{"border:1.5px solid rgba(255,255,255,.35)" if dark else "background:"+NAVY};color:#fff">{SYM(24,dots="#FFFFFF",accent=LIME)}Pergunte</span>'
             f'<span class=bdg2 style="color:{ink};{"border:1.5px solid rgba(255,255,255,.25)" if dark else "border:1.5px solid rgba(5,19,28,.15);background:#fff"}">{WA}no WhatsApp</span>')
    logo = f'<span style="display:inline-flex;align-items:center;gap:12px">{SYM(38,dots=ink,accent=LIME)}{WORD(30,ink,LIME)}</span>'
    shadow = "0 0 0 2px rgba(146,197,73,.55),0 40px 100px rgba(0,0,0,.55)" if dark else "0 40px 90px rgba(5,19,28,.28),0 0 0 1px rgba(5,19,28,.08)"
    return f"""<html><head><meta charset=utf-8><style>{ff}
*{{box-sizing:border-box}}body{{margin:0}}
.s{{width:1080px;height:1350px;position:relative;overflow:hidden;background:{bg};color:{ink};font-family:Inter;padding:72px}}
.row{{display:flex;gap:14px}}
.bdg,.bdg2{{display:inline-flex;align-items:center;gap:12px;height:56px;padding:0 22px;border-radius:12px;font-size:24px;font-weight:600}}
h1{{margin:30px 0 0;font-family:'Plus Jakarta Sans';font-weight:600;font-size:104px;line-height:108px;letter-spacing:-.04em;word-spacing:.04em}}
h1 .g{{color:{g}}}
.ph{{position:absolute;left:392px;top:560px;width:620px;height:900px;background:#0B141A;border-radius:76px;padding:16px;box-shadow:{shadow}}}
.scr{{width:100%;height:100%;border-radius:62px;overflow:hidden;background:#EFEAE2;position:relative;font-family:Inter}}
.sb{{height:54px;background:#F0F2F5;display:flex;justify-content:space-between;align-items:center;padding:0 40px;font:600 21px Inter;color:#111}}
.hd{{height:96px;background:#F0F2F5;display:flex;align-items:center;gap:16px;padding:0 24px;border-bottom:1px solid #E2E2E2}}
.hd img{{width:62px;height:62px;border-radius:50%}}
.hd b{{font:600 27px Inter;color:#111;display:block}} .hd small{{font:400 19px Inter;color:#667781}}
.chat{{padding:26px 22px;display:flex;flex-direction:column;gap:18px;background:radial-gradient(rgba(0,0,0,.035) 1.2px,transparent 1.4px) 0 0/18px 18px}}
.day{{align-self:center;background:#fff;color:#54656F;font:500 18px Inter;padding:6px 14px;border-radius:8px}}
.b{{max-width:470px;padding:14px 18px 10px;border-radius:14px;font-size:23px;line-height:32px;color:#111B21;box-shadow:0 1px 1px rgba(0,0,0,.08)}}
.me{{align-self:flex-end;background:#D9FDD3;border-top-right-radius:4px}}
.it{{align-self:flex-start;background:#fff;border-top-left-radius:4px;max-width:500px}}
.t{{display:flex;justify-content:flex-end;align-items:center;gap:6px;font-size:16px;color:#667781;margin-top:2px}}
.b p{{margin:0 0 10px}}
.chip{{display:inline-block;background:#FFF4D6;color:#8A5A00;font:600 19px Inter;padding:3px 12px;border-radius:999px}}
.foot{{position:absolute;left:72px;bottom:60px}}
</style></head><body><div class=s>
<div class=row>{badge}</div>
<h1>Pergunte.<br><span class=g>A resposta chega<br>no WhatsApp.</span></h1>
<div class=ph><div class=scr>
 <div class=sb><span>8:12</span><span>5G ▮▮▮</span></div>
 <div class=hd><img src="{AV}"><div><b>4metrics</b><small>Conta comercial</small></div></div>
 <div class=chat>
  <span class=day>HOJE</span>
  <div class="b me">Qual canal traz o lead que vira venda?<div class=t>08:12 {chk()}</div></div>
  <div class="b it"><p><b>Google Ads.</b> Traz 40% dos leads e 58% das vendas do mês.</p>
   <p><b>Por quê:</b> 70% dos leads da campanha de cadastro do Meta não passam da primeira etapa.</p>
   <p><b>Próximo passo:</b> mover 15% da verba para a pesquisa de marca no Google Ads por 7 dias e medir o custo por venda.</p>
   <span class=chip>Testar antes</span><div class=t>08:12</div></div>
 </div></div></div>
<div class=foot>{logo}</div></div></body></html>"""
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={"width":1080,"height":1350})
    for dark,n in [(True,"escuro"),(False,"claro")]:
        open("/tmp/wa.html","w").write(html(dark)); pg.goto("file:///tmp/wa.html"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(300)
        pg.locator(".s").screenshot(path=f"/home/claude/out/wa-post/pergunte-whatsapp-{n}.png")
    b.close()
