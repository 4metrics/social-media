# Três direções visuais para a editoria "4metrics por dentro" (28/11/2026), mesmo tema (Leitura com IA).
# A interface é redesenhada em HTML (componentes da plataforma em tamanho grande), não print reduzido.
import os
from playwright.sync_api import sync_playwright
FS = "/home/claude/fonts/fs"; LOG = "/home/claude/social-media/kit/logos"; PH = "/home/claude/out/stock/full"
OUT = "/home/claude/out/direcoes"; os.makedirs(OUT, exist_ok=True)
ff = "".join(f"@font-face{{font-family:'{fam}';src:url('file://{FS}/{pkg}/package/files/{pre}-latin-{w}-normal.woff2');font-weight:{w}}}"
             for fam, pkg, pre in [("Inter", "fontsource-inter-5.3.0", "inter"), ("Jakarta", "fontsource-plus-jakarta-sans-5.3.0", "plus-jakarta-sans")] for w in (400, 500, 600, 700, 800))
SPARK = '<svg viewBox="0 0 24 24" width="{s}" height="{s}" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M9.9 2.6 11 6l3.4 1.1L11 8.2 9.9 11.6 8.8 8.2 5.4 7.1 8.8 6z"/><path d="M17 11l.7 2.1 2.1.7-2.1.7L17 16.6l-.7-2.1-2.1-.7 2.1-.7z"/><path d="M6 15l.5 1.5L8 17l-1.5.5L6 19l-.5-1.5L4 17l1.5-.5z"/></svg>'
ARROW = '<svg viewBox="0 0 24 24" width="{s}" height="{s}" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14"/><path d="m12 5 7 7-7 7"/></svg>'
CSS = ff + """
*{box-sizing:border-box;margin:0} body{background:#777}
.p{width:540px;height:675px;position:relative;overflow:hidden;font-family:Inter;margin-bottom:12px;-webkit-font-smoothing:antialiased}
.j{font-family:Jakarta;letter-spacing:-0.035em}
.dots{position:absolute;inset:0;background-image:radial-gradient(rgba(255,255,255,.09) 1px,transparent 1.2px);background-size:20px 20px}
.dotsl{position:absolute;inset:0;background-image:radial-gradient(rgba(5,19,28,.07) 1px,transparent 1.2px);background-size:20px 20px}
.logo{position:absolute;left:36px;bottom:30px;height:20px}
.chip{display:inline-flex;align-items:center;gap:8px;border-radius:999px;font-size:13px;font-weight:500;padding:7px 13px;white-space:nowrap}
.dot{width:8px;height:8px;border-radius:99px;display:inline-block}
.tag{font-size:11.5px;font-weight:600;border-radius:999px;padding:3px 8px}
.ui{background:#fff;color:#05131C;border-radius:18px;border:1px solid #E1E7E4}
"""
def page(name, html): return f'<section class="p" id="{name}">{html}</section>'
P = []

# ---------- A · Produto em close (escuro premium, como o site)
A_bg = 'background:#05131C;background-image:radial-gradient(600px 420px at 85% 8%,rgba(146,197,73,.30),transparent 60%),radial-gradient(500px 380px at 0% 100%,rgba(146,197,73,.16),transparent 60%)'
P.append(page("A1-capa", f'''<div style="position:absolute;inset:0;{A_bg}"></div><div class="dots"></div>
<div style="position:absolute;left:36px;right:36px;top:44px;color:#9AA7B0;font-size:14px;font-weight:500;display:flex;gap:8px;align-items:center"><span style="color:#92C549">{SPARK.format(s=18)}</span>Leitura com IA · segunda, 8h</div>
<h1 class="j" style="position:absolute;left:36px;right:36px;top:92px;color:#fff;font-size:58px;line-height:60px;font-weight:700">Seu painel <span style="color:#92C549">já leu</span> os números por você.</h1>
<div style="position:absolute;left:36px;right:-60px;top:360px;transform:rotate(-2deg)">
 <div class="ui" style="padding:22px 24px;box-shadow:0 0 0 1px rgba(146,197,73,.35),0 30px 80px rgba(146,197,73,.25)">
  <div style="font-size:13px;color:#4F5B63;display:flex;gap:8px;align-items:center"><span style="color:#406500">{SPARK.format(s=16)}</span><b style="color:#05131C">Leitura com IA</b> · 1 a 27/11</div>
  <p style="font-size:19px;line-height:27px;margin-top:12px;font-weight:500">Receita de <b>R$ 4,82 mi</b>, 6,9% acima de outubro. Mas a margem caiu para <b style="color:#A85F05">23,4%</b>.</p>
  <div style="margin-top:14px;background:#EAF5DD;border-radius:12px;padding:12px 14px;font-size:15px;line-height:21px;display:flex;gap:10px"><span style="color:#406500;flex:none;margin-top:2px">{ARROW.format(s=16)}</span><span><b>Próximo passo:</b> limitar a 8% o desconto do Portal B2B no Nordeste.</span></div>
 </div></div>
<img class="logo" src="file://{LOG}/4metrics-logotipo-negativo.svg">'''))
P.append(page("A2-interna", f'''<div style="position:absolute;inset:0;{A_bg}"></div><div class="dots"></div>
<h1 class="j" style="position:absolute;left:36px;right:36px;top:48px;color:#fff;font-size:40px;line-height:44px;font-weight:700">Ela lembra da semana.<br><span style="color:#92C549">E não repete.</span></h1>
<div style="position:absolute;left:36px;right:36px;top:200px;display:flex;flex-direction:column;gap:14px">
 <div class="chip" style="background:#14232C;color:#fff;border:1px solid #2B3640;font-size:17px;padding:12px 18px;align-self:flex-start"><span class="dot" style="background:#E8A33D"></span>Margem do Nordeste em 18,9% <span class="tag" style="background:#2B3640;color:#C9D2D8">há 4 dias</span></div>
 <div class="chip" style="background:#14232C;color:#fff;border:1px solid #2B3640;font-size:17px;padding:12px 18px;align-self:flex-start;margin-left:40px"><span class="dot" style="background:#92C549"></span>Sudeste voltou ao ritmo <span class="tag" style="background:#92C549;color:#05131C">Resolvido</span></div>
 <div class="chip" style="background:#14232C;color:#fff;border:1px solid #92C549;box-shadow:0 0 30px rgba(146,197,73,.35);font-size:17px;padding:12px 18px;align-self:flex-start;margin-left:12px"><span class="dot" style="background:#5B8DEF"></span>Clientes novos sobem 23,2% <span class="tag" style="background:#16301F;color:#92C549">Novo</span></div>
</div>
<p style="position:absolute;left:36px;right:60px;top:450px;color:#9AA7B0;font-size:18px;line-height:27px">Cada destaque mostra há quantos dias aparece. Quando o problema some, vira <b style="color:#fff">resolvido</b>. O espaço vai para o que é novo.</p>
<img class="logo" src="file://{LOG}/4metrics-logotipo-negativo.svg">'''))

# ---------- B · Editorial claro (tipografia grande + bloco lima)
P.append(page("B1-capa", f'''<div style="position:absolute;inset:0;background:#fff"></div><div class="dotsl"></div>
<div style="position:absolute;right:-80px;top:-80px;width:360px;height:360px;border-radius:999px;background:radial-gradient(circle,rgba(146,197,73,.45),transparent 65%)"></div>
<p class="j" style="position:absolute;left:36px;top:46px;font-size:120px;line-height:110px;font-weight:800;color:#05131C">8h<span style="color:#92C549">.</span></p>
<h1 class="j" style="position:absolute;left:36px;right:36px;top:170px;font-size:44px;line-height:48px;font-weight:700;color:#05131C">A reunião começa com a resposta, não com a planilha.</h1>
<div style="position:absolute;left:36px;right:36px;top:390px;background:#92C549;border-radius:20px;padding:22px 24px;color:#05131C">
 <div style="font-size:13px;font-weight:600;display:flex;gap:8px;align-items:center">{SPARK.format(s=16)} O que mudou, por quê e o próximo passo</div>
 <p style="font-size:21px;line-height:28px;font-weight:600;margin-top:10px">“O Nordeste puxou a margem para 18,9%. Limite o desconto do Portal B2B a 8%.”</p>
</div>
<img class="logo" src="file://{LOG}/4metrics-logotipo.svg">'''))
P.append(page("B2-interna", f'''<div style="position:absolute;inset:0;background:#EAF5DD"></div><div class="dotsl"></div>
<h1 class="j" style="position:absolute;left:36px;right:36px;top:46px;font-size:40px;line-height:52px;font-weight:700;color:#05131C">Uma regra por métrica. <span style="background:#92C549;border-radius:8px;padding:0 8px">Verificada.</span></h1>
<div class="ui" style="position:absolute;left:36px;right:36px;top:170px;padding:22px 24px;box-shadow:0 20px 60px rgba(64,101,0,.18)">
 <div style="display:flex;justify-content:space-between;align-items:center"><span style="font-size:16px;font-weight:600">Receita líquida</span><span class="tag" style="background:#EAF5DD;color:#406500;font-size:13px;padding:5px 10px">✓ Verificada · v3</span></div>
 <p class="j" style="font-size:52px;font-weight:700;margin-top:6px">R$ 4,82 mi</p>
 <p style="font-size:15px;color:#3E7D12;font-weight:600">▲ 6,9% <span style="color:#4F5B63;font-weight:400">vs. mês anterior</span></p>
 <div style="margin-top:16px;border-top:1px solid #E1E7E4;padding-top:14px;font-size:15px;line-height:22px;color:#4F5B63"><b style="color:#05131C">Regra:</b> valor faturado − devoluções − impostos. Pedidos cancelados não entram.</div>
 <div style="margin-top:10px;font-size:15px;color:#4F5B63"><b style="color:#05131C">Fonte:</b> ERP · notas fiscais e devoluções</div>
</div>
<p style="position:absolute;left:36px;right:36px;top:520px;font-size:18px;line-height:26px;color:#1F3A12;font-weight:500">O mesmo número no painel, no alerta e na IA do seu time.</p>
<img class="logo" src="file://{LOG}/4metrics-logotipo.svg">'''))

# ---------- C · Foto + interface flutuante (o produto na rotina da pessoa)
P.append(page("C1-capa", f'''<div style="position:absolute;inset:0;background:url(file://{PH}/2182982.jpg) center/cover"></div>
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(5,19,28,.05) 0%,rgba(5,19,28,.35) 45%,rgba(5,19,28,.92) 100%)"></div>
<div style="position:absolute;left:36px;top:150px;width:320px;background:rgba(255,255,255,.92);backdrop-filter:blur(12px);border-radius:18px;padding:16px 18px;box-shadow:0 20px 50px rgba(0,0,0,.25)">
 <div style="font-size:12px;color:#4F5B63;display:flex;gap:6px;align-items:center"><img src="file://{LOG}/4metrics-simbolo.svg" style="height:14px"> 4metrics · agora</div>
 <p style="font-size:15px;line-height:21px;font-weight:600;color:#05131C;margin-top:6px">Margem do Nordeste em 18,9%</p>
 <p style="font-size:13.5px;line-height:19px;color:#4F5B63">Próximo passo: limitar a 8% o desconto do Portal B2B.</p>
</div>
<h1 class="j" style="position:absolute;left:36px;right:36px;bottom:76px;color:#fff;font-size:46px;line-height:50px;font-weight:700">O número chega antes de você <span style="color:#92C549">pedir</span>.</h1>
<img class="logo" src="file://{LOG}/4metrics-logotipo-negativo.svg">'''))
P.append(page("C2-interna", f'''<div style="position:absolute;inset:0;background:#05131C;background-image:radial-gradient(520px 420px at 50% 40%,rgba(146,197,73,.25),transparent 65%)"></div><div class="dots"></div>
<h1 class="j" style="position:absolute;left:36px;right:36px;top:46px;color:#fff;font-size:40px;line-height:44px;font-weight:700">No WhatsApp, no e-mail <span style="color:#92C549">e na sua IA.</span></h1>
<div style="position:absolute;left:60px;right:60px;top:190px;display:flex;flex-direction:column;gap:12px">
 {''.join(f'<div class="ui" style="padding:14px 16px;display:flex;gap:12px;align-items:center;{st}"><span style="width:36px;height:36px;border-radius:10px;background:#EAF5DD;display:flex;align-items:center;justify-content:center;color:#406500;font-weight:700;font-size:13px">{ic}</span><div><p style="font-size:12px;color:#4F5B63">{ap} · agora</p><p style="font-size:15px;font-weight:600">{tx}</p></div></div>' for ic, ap, tx, st in (("W", "WhatsApp", "Alerta: margem do Nordeste em 18,9%", ""), ("@", "E-mail", "Visão comercial · segunda, 8h", "margin-left:24px"), ("#", "Slack", "Clientes novos sobem 23,2%", "margin-left:8px")))}
</div>
<div style="position:absolute;left:36px;right:36px;top:470px;display:flex;gap:8px;flex-wrap:wrap">
 {''.join(f'<span class="chip" style="background:#fff;color:#05131C;font-size:14px"><img src="file:///home/claude/hub-4metrics/src/assets/ai/{f}.svg" style="height:18px;width:18px">{n}</span>' for f, n in (("claude", "Claude"), ("chatgpt", "ChatGPT"), ("gemini", "Gemini"), ("copilot", "Copilot")))}
</div>
<p style="position:absolute;left:36px;right:36px;top:530px;color:#9AA7B0;font-size:16px;line-height:23px">Pelo MCP, a IA do seu time responde com os mesmos números oficiais.</p>
<img class="logo" src="file://{LOG}/4metrics-logotipo-negativo.svg">'''))

html = f"<html><head><meta charset='utf-8'><style>{CSS}</style></head><body>{''.join(P)}</body></html>"
open(f"{OUT}/all.html", "w").write(html)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
    pg = b.new_page(viewport={"width": 540, "height": 700}, device_scale_factor=2)
    pg.goto(f"file://{OUT}/all.html"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(1200)
    for s in pg.query_selector_all("section"):
        s.screenshot(path=f"{OUT}/{s.get_attribute('id')}.png")
    b.close()
print("ok")
