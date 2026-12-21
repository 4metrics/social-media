"""4metrics · layout v5 (dez/2026): estrutura do post 'Pergunte no WhatsApp'.
Selos no topo · título 104 px (2ª parte em verde) · peça grande do produto sangrando no canto inferior direito · logo no rodapé.
Feed 1080x1350 e story 1080x1920, claro ou escuro."""
import sys, os
sys.path.insert(0, "/home/claude/social-media/kit/tools")
from festas_base import ff, SYM, WORD, NAVY, LIME, GTXT
from playwright.sync_api import sync_playwright

SI = "/tmp/si/package/icons"
LG = "/home/claude/hub-4metrics/public/logos"
AV = "file:///home/claude/out/wa-icon/4metrics-pergunte-A-navy.png"
RED, UP = "#D92D20", "#2E7D32"

def si(name, color, s=30):
    svg = open(f"{SI}/{name}.svg").read()
    return svg.replace("<svg ", f'<svg fill="{color}" width="{s}" height="{s}" ', 1)
def img(path, s=30): return f'<img src="file://{path}" style="width:{s}px;height:{s}px;object-fit:contain">'
def excel(s=30):
    return (f'<svg width="{s}" height="{s}" viewBox="0 0 32 32"><rect width="32" height="32" rx="7" fill="#107C41"/>'
            '<path d="M10 9l5 7-5 7h3.6l3.2-4.6 3.2 4.6H24l-5-7 5-7h-3.6L17 13.6 13.6 9z" fill="#fff"/></svg>')
LOGOS = {"excel": excel, "whatsapp": lambda s=30: si("whatsapp", "#25D366", s),
         "hubspot": lambda s=30: si("hubspot", "#FF7A59", s), "meta": lambda s=30: si("meta", "#0866FF", s),
         "salesforce": lambda s=30: img("/home/claude/assets/logos-fontes/salesforce.svg", s),
         "claude": lambda s=30: img(f"{LG}/claude.svg", s), "chatgpt": lambda s=30: img(f"{LG}/chatgpt.svg", s),
         "gemini": lambda s=30: img(f"{LG}/gemini.svg", s), "copilot": lambda s=30: img(f"{LG}/copilot.svg", s),
         "googleads": lambda s=30: si("googleads", "#4285F4", s)}
def lg(k, s=30): return LOGOS[k](s)

def chk(c="#53BDEB"):
    return f'<svg width="22" height="14" viewBox="0 0 22 14"><path d="M1 7l4 4 8-9M8 11l1 1 9-10" fill="none" stroke="{c}" stroke-width="2" stroke-linecap="round"/></svg>'
def ok(c=UP, s=26):
    return f'<svg width="{s}" height="{s}" viewBox="0 0 24 24"><circle cx="12" cy="12" r="11" fill="{c}"/><path d="M7 12.5l3.2 3L17 9" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'
def arrow(c="#fff", s=28):
    return f'<svg width="{s}" height="{s}" viewBox="0 0 24 24"><path d="M5 12h14M13 6l6 6-6 6" fill="none" stroke="{c}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
def tri(up, c, s=18):
    d = "M12 5l8 13H4z" if up else "M12 19L4 6h16z"
    return f'<svg width="{s}" height="{s}" viewBox="0 0 24 24"><path d="{d}" fill="{c}"/></svg>'
def spark(c=LIME, s=26):
    return f'<svg width="{s}" height="{s}" viewBox="0 0 24 24"><path d="M12 2c.6 4.8 2.7 7.2 8 8-5.3.8-7.4 3.2-8 8-.6-4.8-2.7-7.2-8-8 5.3-.8 7.4-3.2 8-8z" fill="{c}"/></svg>'

CSS = ff + f"""*{{box-sizing:border-box}}body{{margin:0}}
.s{{width:1080px;height:1350px;position:relative;overflow:hidden;font-family:Inter;padding:72px}}
.s.st{{height:1920px;padding:200px 72px 72px}} .s.st.mid{{padding-top:560px}}
.dk{{background:radial-gradient(rgba(255,255,255,.08) 1px,transparent 1.2px) 0 0/22px 22px,radial-gradient(900px 700px at 100% 100%,rgba(146,197,73,.30),transparent 60%),{NAVY};color:#fff}}
.lt{{background:radial-gradient(rgba(5,19,28,.07) 1px,transparent 1.2px) 0 0/22px 22px,radial-gradient(900px 700px at 100% 0%,rgba(146,197,73,.30),transparent 62%),#fff;color:{NAVY}}}
.row{{display:flex;gap:14px;align-items:center}}
.bdg{{display:inline-flex;align-items:center;gap:12px;height:56px;padding:0 22px;border-radius:12px;font-size:24px;font-weight:600;white-space:nowrap}}
.lt .b1{{background:{NAVY};color:#fff}} .dk .b1{{border:1.5px solid rgba(255,255,255,.35);color:#fff}}
.lt .b2{{border:1.5px solid rgba(5,19,28,.15);background:#fff;color:{NAVY}}} .dk .b2{{border:1.5px solid rgba(255,255,255,.25);color:#fff}}
.prog{{margin-left:auto;display:flex;gap:8px}} .prog i{{width:40px;height:6px;border-radius:9px}}
.lt .prog i{{background:#D5DDD8}} .dk .prog i{{background:#2B3640}} .prog i.on{{background:{LIME}}}
h1{{margin:30px 0 0;font-family:'Plus Jakarta Sans';font-weight:600;font-size:104px;line-height:108px;letter-spacing:-.04em;word-spacing:.04em}}
h1.cv{{font-size:104px}}
.lt h1 .g{{color:{GTXT}}} .dk h1 .g{{color:{LIME}}}
.sub{{margin:26px 0 0;font-size:30px;line-height:44px;max-width:900px}}
.lt .sub{{color:#4F5B63}} .dk .sub{{color:#9AA7B0}}
.src{{margin-top:22px;font-size:22px}} .lt .src{{color:#6B767D}} .dk .src{{color:#8A97A0}}
.pc{{position:absolute}}
.foot{{position:absolute;left:72px;bottom:60px}}
.cta{{display:inline-flex;align-items:center;gap:14px;height:84px;padding:0 36px;border-radius:12px;background:{LIME};color:{NAVY};font:600 32px Inter;margin-top:40px}}
/* peças (UI sempre clara, como a plataforma) */
.ui{{background:#fff;color:#111B21;border-radius:28px;font-family:Inter}}
.lt .ui{{box-shadow:0 40px 90px rgba(5,19,28,.22),0 0 0 1px rgba(5,19,28,.08)}}
.dk .ui{{box-shadow:0 0 0 2px rgba(146,197,73,.55),0 40px 100px rgba(0,0,0,.55)}}
.win .bar{{height:64px;border-bottom:1px solid #E7ECEA;display:flex;align-items:center;gap:12px;padding:0 26px;font:600 22px Inter;color:#33414A}}
.win .bar .d{{width:13px;height:13px;border-radius:50%;background:#E1E6E3}}
.k{{font-size:21px;color:#5F6B72}} .v{{font:700 46px 'Plus Jakarta Sans';letter-spacing:-.02em;color:{NAVY}}}
.tag{{display:inline-flex;align-items:center;gap:8px;height:38px;padding:0 14px;border-radius:999px;font:600 19px Inter}}
.tg-ok{{background:#E8F5E9;color:#1B5E20}} .tg-bad{{background:#FDECEA;color:#B42318}} .tg-lime{{background:#EAF5DD;color:{GTXT}}}
.tg-warn{{background:#FFF4D6;color:#8A5A00}}
.cell{{border:1px solid #E7ECEA;height:52px;font:500 19px Inter;color:#4F5B63;display:flex;align-items:center;padding:0 12px}}
/* celular */
.ph{{background:#0B141A;border-radius:76px;padding:16px}}
.lt .ph{{box-shadow:0 40px 90px rgba(5,19,28,.28),0 0 0 1px rgba(5,19,28,.08)}}
.dk .ph{{box-shadow:0 0 0 2px rgba(146,197,73,.55),0 40px 100px rgba(0,0,0,.55)}}
.scr{{width:100%;height:100%;border-radius:62px;overflow:hidden;background:#EFEAE2;position:relative}}
.sb{{height:54px;background:#F0F2F5;display:flex;justify-content:space-between;align-items:center;padding:0 40px;font:600 21px Inter;color:#111}}
.hd{{height:96px;background:#F0F2F5;display:flex;align-items:center;gap:16px;padding:0 24px;border-bottom:1px solid #E2E2E2}}
.hd img{{width:62px;height:62px;border-radius:50%}}
.hd b{{font:600 27px Inter;color:#111;display:block}} .hd small{{font:400 19px Inter;color:#667781}}
.chat{{padding:26px 22px;display:flex;flex-direction:column;gap:18px;background:radial-gradient(rgba(0,0,0,.035) 1.2px,transparent 1.4px) 0 0/18px 18px}}
.day{{align-self:center;background:#fff;color:#54656F;font:500 18px Inter;padding:6px 14px;border-radius:8px}}
.b{{max-width:470px;padding:14px 18px 10px;border-radius:14px;font-size:23px;line-height:32px;color:#111B21;box-shadow:0 1px 1px rgba(0,0,0,.08)}}
.b p{{margin:0 0 10px}}
.me{{align-self:flex-end;background:#D9FDD3;border-top-right-radius:4px}}
.it{{align-self:flex-start;background:#fff;border-top-left-radius:4px;max-width:500px}}
.t{{display:flex;justify-content:flex-end;align-items:center;gap:6px;font-size:16px;color:#667781;margin-top:2px}}
"""

def badges(dark, b1, b2=None, b2logo=None, prog=None):
    h = f'<span class="bdg b1">{SYM(24,dots="#FFFFFF",accent=LIME)}{b1}</span>'
    if b2: h += f'<span class="bdg b2">{lg(b2logo) if b2logo else ""}{b2}</span>'
    if prog:
        i, n = prog
        h += '<span class="prog">' + "".join(f'<i class="{"on" if k==i else ""}"></i>' for k in range(1, n+1)) + '</span>'
    return f'<div class="row">{h}</div>'

def logo(dark):
    ink = "#fff" if dark else NAVY
    return f'<span style="display:inline-flex;align-items:center;gap:12px">{SYM(38,dots=ink,accent=LIME)}{WORD(30,ink,LIME)}</span>'

def frame(dark, top, title, piece="", extra="", story=False, foot=True, mid=False, photo=None, pos="center"):
    cls = f's {"dk" if dark else "lt"}{" st" if story else ""}{" mid" if mid else ""}'
    bg = ""
    if photo:
        c = "5,19,28" if dark else "255,255,255"
        bg = (f'<div style="position:absolute;inset:0;background:url(file:///home/claude/out/stock/v5/{photo}.jpg) {pos}/cover"></div>'
              f'<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba({c},.97) 0%,rgba({c},.92) 30%,rgba({c},0) 52%,rgba({c},0) 78%,rgba(5,19,28,.6) 100%)"></div>')
        top = f'<div style="position:relative">{top}</div>'
        title_wrap = True
    f = f'<div class=foot style="{"bottom:120px" if story else ""}">{logo(dark)}</div>' if foot else ""
    if photo:
        f = f'<div class=foot style="{"bottom:120px" if story else ""}">{logo(True)}</div>' if foot else ""
        return f'<div class="{cls}">{bg}{top}<h1 style="position:relative">{title}</h1><div style="position:relative">{extra}</div>{piece}{f}</div>'
    return f'<div class="{cls}">{top}<h1>{title}</h1>{extra}{piece}{f}</div>'

def pc(html, l, t, w, h=None, cls="ui", z=1.0):
    hh = f"height:{h/z:.0f}px;" if h else ""
    return f'<div class=pc style="left:{l}px;top:{t}px"><div class="{cls}" style="zoom:{z};width:{w/z:.0f}px;{hh}">{html}</div></div>'

def phone(l, t, msgs, name="4metrics", status="Conta comercial", clock="8:12", w=620, h=900):
    inner = f'<div class=scr><div class=sb><span>{clock}</span><span>5G ▮▮▮</span></div>' \
            f'<div class=hd><img src="{AV}"><div><b>{name}</b><small>{status}</small></div></div><div class=chat><span class=day>HOJE</span>{msgs}</div></div>'
    return pc(inner, l, t, w, h, cls="ph")
def me(text, time): return f'<div class="b me">{text}<div class=t>{time} {chk()}</div></div>'
def it(html, time): return f'<div class="b it">{html}<div class=t>{time}</div></div>'

def win(title, body, l, t, w, h=None, icon=None, z=1.3):
    ic = icon if icon is not None else SYM(26, dots=NAVY, accent=LIME)
    return pc(f'<div class=win><div class=bar><span class=d></span><span class=d></span><span class=d></span><span style="margin-left:10px;display:inline-flex;align-items:center;gap:10px">{ic}{title}</span></div>{body}</div>', l, t, w, h, z=z)

def render(pages, outdir):
    os.makedirs(outdir, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1080, "height": 1920})
        for name, html in pages:
            open("/tmp/v5.html", "w").write(f"<html><head><meta charset=utf-8><style>{CSS}</style></head><body>{html}</body></html>")
            pg.goto("file:///tmp/v5.html"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(250)
            pg.locator(".s").screenshot(path=f"{outdir}/{name}.png")
        b.close()
