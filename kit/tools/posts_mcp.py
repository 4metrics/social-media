"""Carrossel 'MCP solto acelera o erro' (7 slides, 1080x1350) + Stories (5 telas, 1080x1920)."""
import sys, os
sys.path.insert(0, "/home/claude/tools")
src = open("/home/claude/tools/posts_deck2.py").read()
exec(src[:src.index("# ===================== CARROSSEL 1")])
OUT = "/home/claude/out/posts-mcp"; os.makedirs(OUT, exist_ok=True)
IMG = OUT + "/img"
SI = "/home/claude/hero/node_modules/simple-icons/icons"
FL = "/home/claude/assets/logos-fontes"
def ico(name, s=44):
    p = f"{FL}/{name}.svg" if os.path.exists(f"{FL}/{name}.svg") else None
    if p: return open(p).read().replace("<svg ", f'<svg width="{s}" height="{s}" ', 1)
    import json
    d = json.load(open("/home/claude/hero/icons.json"))[name]
    return f'<svg width="{s}" height="{s}" viewBox="0 0 24 24"><path d="{d["path"]}" fill="#{d["hex"]}"/></svg>'
NE = ('<span style="display:inline-flex;width:44px;height:44px;border-radius:99px;background:#FFFFFF;border:2px solid #C9D1CD;align-items:center;justify-content:center">'
      '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#4F5B63" stroke-width="2.4" stroke-linecap="round"><path d="M6 9h12M6 15h12M16 4 8 20"/></svg></span>')
def tool(name, label, key, w=280):
    return (f'<div style="width:{w}px;background:#FFFFFF;border:1px solid #E1E7E4;border-radius:26px;padding:26px;box-shadow:0 14px 36px rgba(5,19,28,.08);display:flex;flex-direction:column;gap:14px;align-items:center">'
            f'<div style="width:84px;height:84px;border-radius:99px;border:1px solid #E1E7E4;display:flex;align-items:center;justify-content:center">{ico(name, 46)}</div>'
            f'<p class="d" style="font-size:32px">{label}</p>'
            f'<p style="font-size:24px;font-weight:600;color:#4F5B63;background:#F1F4F2;border-radius:12px;padding:8px 16px">{key}</p></div>')
def mcpchip(name, label):
    return (f'<span style="display:inline-flex;align-items:center;gap:12px;height:68px;padding:0 26px 0 12px;border-radius:99px;background:#FFFFFF;border:1px solid #E1E7E4;box-shadow:0 8px 22px rgba(5,19,28,.06)">'
            f'<span style="width:46px;height:46px;border-radius:99px;border:1px solid #E1E7E4;display:flex;align-items:center;justify-content:center">{ico(name, 28)}</span>'
            f'<span style="font-size:28px;font-weight:600;color:#05131C">{label}</span><span style="font-size:22px;font-weight:700;color:#4F5B63">MCP</span></span>')
CTA = "Agende um diagnóstico"

# ======================= CARROSSEL =======================
def k1(t):
    return (f'<div style="position:absolute;left:0;top:520px;width:1080px;height:830px;background:linear-gradient(180deg,rgba(5,19,28,0) 0%,#05131C 34%)"></div>'
            + box(72, 330, 936, 0, '<div style="display:flex;gap:14px;flex-wrap:wrap">' + mcpchip("siHubspot", "CRM") + mcpchip("siMeta", "Meta Ads") + mcpchip("bling", "ERP") + '</div>')
            + box(72, 760, 936, 0, f'<h1 style="font-size:116px;line-height:116px;color:#FFFFFF">MCP solto<br>{mk(t, "acelera o erro.")}</h1>'
                  f'<p style="margin-top:34px;font-size:36px;line-height:48px;color:#B8C2C8">Por que ligar o MCP de cada ferramenta na sua IA não resolve.</p>'))
def k2(t):
    ia = ('<div style="display:inline-flex;align-items:center;gap:18px;height:96px;padding:0 36px;border-radius:28px;background:#FFFFFF;border:1px solid #E1E7E4;box-shadow:0 14px 36px rgba(5,19,28,.08)">'
          '<span style="width:56px;height:56px;border-radius:99px;background:#F1F4F2;display:flex;align-items:center;justify-content:center;font-size:24px;font-weight:700;color:#4F5B63">IA</span>'
          '<span class="d" style="font-size:36px">Sua IA genérica</span></div>')
    chips = '<div style="display:grid;grid-template-columns:1fr 1fr;gap:18px 18px;justify-items:start">' + "".join(
        mcpchip(n, l) for n, l in [("siHubspot", "CRM"), ("siMeta", "Meta Ads"), ("google-ads", "Google Ads"), ("bling", "ERP")]) + '</div>'
    return (box(72, 140, 936, 0, f'<h2 style="font-size:80px;line-height:86px">Ligar o MCP de cada ferramenta na IA {mk(t, "parece a solução.")}</h2>'
                f'<p style="margin-top:28px;font-size:34px;line-height:46px;color:{t["mut"]}">Agora a IA abre o CRM, a mídia e o ERP. Uma fonte de cada vez.</p>')
            + box(72, 690, 936, 0, f'<div style="display:flex;flex-direction:column;gap:40px;align-items:flex-start">{ia}{chips}</div>'))
def k3(t):
    row = ('<div style="display:flex;align-items:center;gap:14px">' + tool("siHubspot", "CRM", "contato_id") + NE
           + tool("bling", "ERP", "CPF") + NE + tool("siMeta", "Mídia", "campaign_id") + '</div>')
    return (box(72, 140, 936, 0, f'<h2 style="font-size:84px;line-height:90px">Mas cada fonte tem {mk(t, "a sua chave.")}</h2>'
                f'<p style="margin-top:28px;font-size:34px;line-height:46px;color:{t["mut"]}">O cliente do CRM, o pedido do ERP e a campanha não se reconhecem. Nenhum MCP faz essa ligação.</p>')
            + box(36, 700, 1008, 0, row))
def k4(t):
    return (box(72, 150, 936, 0, f'<h2 style="font-size:84px;line-height:90px;color:#FFFFFF">A IA junta o que não se relaciona.</h2>')
            + box(72, 470, 936, 0,
                  '<div style="display:flex;gap:28px">'
                  '<div style="flex:1;background:#14232C;border:1px solid #2B3640;border-radius:28px;padding:40px">'
                  '<p style="font-size:28px;color:#9AA7B0;font-weight:600">IA com MCP solto</p>'
                  '<p class="d" style="font-size:110px;line-height:120px;color:#FFFFFF;margin-top:10px;text-decoration:line-through;text-decoration-color:#9AA7B0;text-decoration-thickness:6px">R$ 61</p>'
                  '<p style="font-size:28px;line-height:38px;color:#9AA7B0;margin-top:12px">Somou leads do CRM e pedidos do ERP.</p></div>'
                  f'<div style="flex:1;background:#14232C;border:2px solid {LIME};border-radius:28px;padding:40px;box-shadow:0 0 60px rgba(146,197,73,.25)">'
                  f'<p style="font-size:28px;color:{LIME};font-weight:600">CAC real de outubro</p>'
                  f'<p class="d" style="font-size:110px;line-height:120px;color:{LIME};margin-top:10px">R$ 94</p>'
                  '<p style="font-size:28px;line-height:38px;color:#B8C2C8;margin-top:12px">Cliente ligado ao pedido e à campanha.</p></div></div>')
            + box(72, 1000, 936, 0, f'<p style="font-size:38px;line-height:50px;color:#FFFFFF;font-weight:600">Errar 35% no CAC muda o orçamento do mês inteiro.</p>'))
def k5(t):
    return (box(72, 120, 936, 0, f'<h2 style="font-size:76px;line-height:82px">A 4metrics entrega {mk(t, "um MCP único.")}</h2>'
                f'<p style="margin-top:24px;font-size:32px;line-height:44px;color:{t["mut"]}">Todas as fontes modeladas, relacionadas e governadas numa camada só.</p>')
            + box(90, 480, 900, 0, f'<img class="shot" src="{u(IMG+"/mcp-unico.png")}" style="width:900px;background:#FFFFFF">'))
def k6(t):
    return (box(72, 140, 936, 0, f'<h2 style="font-size:80px;line-height:86px">Pergunte uma vez. Receba {mk(t, "o número da empresa.")}</h2>'
                f'<p style="margin-top:26px;font-size:34px;line-height:46px;color:{t["mut"]}">Na IA que o seu time já usa, com a fonte e a regra de cada métrica.</p>')
            + box(40, 640, 1000, 0, f'<img class="shot" src="{u(IMG+"/na-sua-ia.png")}" style="width:1000px">'))
def k7(t):
    return (box(72, 300, 936, 0, f'<h1 style="font-size:96px;line-height:100px">MCP solto acelera o erro.</h1>'
                f'<h2 style="margin-top:30px;font-size:96px;line-height:100px;color:#FFFFFF">MCP governado acelera a decisão.</h2>'
                f'<p style="margin-top:44px;font-size:34px;line-height:46px;color:#1F3A12">A 4metrics conecta, modela e governa os seus dados. A sua IA responde em cima dessa camada.</p>'
                f'<div style="margin-top:50px">{cta_btn(t, CTA)}</div>'))
CAR = [("escuro", k1, ("px-4963010.jpg", 900, "center 35%"), False, None),
       ("claro", k2, None, True, None),
       ("nevoa", k3, None, False, None),
       ("escuro", k4, None, True, (620, 380, 700)),
       ("claro", k5, None, True, None),
       ("nevoa", k6, None, False, None),
       ("lima", k7, None, True, None)]

# ======================= STORIES (1080x1920) =======================
SCSS = CSS + ".st{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:'Inter',sans-serif;background-size:22px 22px;margin-bottom:20px}"
def sframe(sid, th, inner):
    t = TH[th]
    m = f'background-image:radial-gradient({t["mesh"]} 1px,transparent 1.2px);'
    return (f'<section class="st" id="{sid}" style="background-color:{t["bg"]};{m}color:{t["txt"]}">{inner(t)}'
            f'<div style="position:absolute;left:72px;bottom:120px">{logo(t, 44)}</div></section>')
def s1(t):
    return (f'<div style="position:absolute;left:640px;top:200px;width:700px;height:700px;border-radius:999px;background:radial-gradient(closest-side,rgba(146,197,73,.3),rgba(146,197,73,0))"></div>'
            + box(72, 330, 936, 0, '<div style="display:flex;gap:14px;flex-wrap:wrap">' + mcpchip("siHubspot", "CRM") + mcpchip("siMeta", "Meta Ads") + mcpchip("bling", "ERP") + '</div>')
            + box(72, 560, 936, 0, f'<h1 style="font-size:100px;line-height:108px;color:#FFFFFF">Você já ligou o MCP de alguma ferramenta {mk(t, "na sua IA?")}</h1>'))
def s2(t):
    col = ('<div style="display:flex;flex-direction:column;gap:22px;align-items:center">' + tool("siHubspot", "CRM", "contato_id", 520) + NE
           + tool("bling", "ERP", "CPF", 520) + NE + tool("siMeta", "Mídia", "campaign_id", 520) + '</div>')
    return (box(72, 200, 936, 0, f'<h2 style="font-size:84px;line-height:90px">Cada MCP {mk(t, "abre uma fonte.")}</h2>'
                f'<p style="margin-top:28px;font-size:38px;line-height:52px;color:{t["mut"]}">Mas o cliente do CRM, o pedido do ERP e a campanha têm chaves diferentes.</p>')
            + box(72, 720, 936, 0, col))
def s3(t):
    return (box(72, 220, 936, 0, f'<h2 style="font-size:92px;line-height:98px">A IA cruza o que não se relaciona. {mk(t, "E erra mais rápido.")}</h2>')
            + box(40, 800, 1000, 0, f'<img class="shot" src="{u(IMG+"/ia-generica.png")}" style="width:1000px">'))
def s4(t):
    return (box(72, 220, 936, 0, f'<h2 style="font-size:80px;line-height:86px">A 4metrics entrega {mk(t, "um MCP único.")}</h2>'
                f'<p style="margin-top:30px;font-size:40px;line-height:54px;color:{t["mut"]}">Todas as fontes modeladas, relacionadas e governadas.</p>')
            + box(40, 820, 1000, 0, f'<img class="shot" src="{u(IMG+"/na-sua-ia.png")}" style="width:1000px">'))
def s5(t):
    return box(72, 520, 936, 0, f'<div style="margin-bottom:60px">{logo(t, 80)}</div>'
               f'<h1 style="font-size:96px;line-height:102px">Um número só. Decisão na hora.</h1>'
               f'<p style="margin-top:36px;font-size:40px;line-height:54px;color:#1F3A12">Veja a sua empresa com dados prontos para a IA.</p>'
               f'<div style="margin-top:60px">{cta_btn(t, CTA)}</div>')
ST = [("escuro", s1), ("claro", s2), ("nevoa", s3), ("claro", s4), ("lima", s5)]

from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--allow-file-access-from-files"])
    pg = b.new_page(viewport={"width": 1080, "height": 1350})
    html = f"<html><head><meta charset='utf-8'><style>{CSS}</style></head><body>" + "".join(frame(f"s{i+1}", th, fn, ph, ms, gl) for i, (th, fn, ph, ms, gl) in enumerate(CAR)) + "</body></html>"
    open(f"{OUT}/carrossel.html", "w").write(html)
    pg.goto(f"file://{OUT}/carrossel.html"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(1200)
    files = []
    for i in range(len(CAR)):
        f = f"{OUT}/2026-12-10-mcp-solto-v1-{i+1:02d}.png"; pg.locator(f"#s{i+1}").screenshot(path=f); files.append(f)
    ims = [Image.open(f).convert("RGB") for f in files]
    ims[0].save(f"{OUT}/2026-12-10-mcp-solto-linkedin.pdf", save_all=True, append_images=ims[1:])
    sh = Image.new("RGB", (len(ims) * 370 + 10, 470), "#E1E7E4")
    for k, im in enumerate(ims): sh.paste(im.resize((360, 450), Image.LANCZOS), (10 + k * 370, 10))
    sh.save(f"{OUT}/_carrossel-visao.png")
    pg2 = b.new_page(viewport={"width": 1080, "height": 1920})
    html = f"<html><head><meta charset='utf-8'><style>{SCSS}</style></head><body>" + "".join(sframe(f"t{i+1}", th, fn) for i, (th, fn) in enumerate(ST)) + "</body></html>"
    open(f"{OUT}/stories.html", "w").write(html)
    pg2.goto(f"file://{OUT}/stories.html"); pg2.evaluate("document.fonts.ready"); pg2.wait_for_timeout(1200)
    sf = []
    for i in range(len(ST)):
        f = f"{OUT}/2026-12-15-story-mcp-{i+1:02d}.png"; pg2.locator(f"#t{i+1}").screenshot(path=f); sf.append(f)
    ims = [Image.open(f) for f in sf]
    sh = Image.new("RGB", (len(ims) * 290 + 10, 530), "#E1E7E4")
    for k, im in enumerate(ims): sh.paste(im.resize((280, 498), Image.LANCZOS), (10 + k * 290, 16))
    sh.save(f"{OUT}/_stories-visao.png")
    b.close()
print("ok")
