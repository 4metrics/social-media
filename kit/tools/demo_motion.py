# Vídeo de demonstração da 4metrics em estilo de marketing (16:9, 1920x1080), com as 12 cenas aprovadas em
# 28/11/2026. Telas reais da plataforma (empresa fictícia, recortes nítidos de e2e close.spec.ts em /tmp/close)
# em cards retos sobre os fundos da MIV, títulos palavra por palavra com o marcador lima e duas cenas com foto.
import sys; sys.path.insert(0, "/home/claude/social-media/kit/tools")
from motion import *
C = "/tmp/close"
def ui(name, w, extra="", cls="card"): return f'<div class="{cls}" style="width:{w}px;{extra}"><img src="file://{C}/{name}.png" style="width:100%;display:block"></div>'
def head(label, text, key, x=140, y=None, w=640, size=80, dark=False, top=None):
    pos = f"left:{x}px;width:{w}px;" + (f"top:{top}px" if top is not None else "top:50%;transform:translateY(-50%)")
    col = "color:#fff;" if dark else ""
    return (f'<div style="position:absolute;{pos};{col}"><span class="pill slide" style="animation-delay:.05s">{SPARK}{label}</span>'
            f'<h1 class="j" style="font-size:{size}px;line-height:{int(size*1.14)}px;margin-top:30px">{words(text, key)}</h1></div>')
def ring(l, t, w, h, d=1.4): return f'<div class="ring" style="left:{l}px;top:{t}px;width:{w}px;height:{h}px;animation-delay:{d}s"></div>'
def notif(icon, app, title, text, delay, top, left, w=560):
    return (f'<div class="glass slide" style="position:absolute;top:{top}px;left:{left}px;width:{w}px;animation-delay:{delay}s">'
            f'<div style="font-size:20px;color:#4F5B63;display:flex;gap:10px;align-items:center">{icon}{app} · agora</div>'
            f'<p style="font-size:26px;line-height:34px;font-weight:600;margin-top:8px">{title}</p><p style="font-size:22px;line-height:30px;color:#4F5B63;margin-top:2px">{text}</p></div>')
def svg(p): return f'<span style="display:flex;color:#406500"><svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{p}</svg></span>'
WA, ML, SL = svg('<path d="M7.9 20A9 9 0 1 0 4 16.1L2 22Z"/>'), svg('<rect width="20" height="16" x="2" y="4" rx="2"/><path d="m22 7-9 5.7a2 2 0 0 1-2 0L2 7"/>'), svg('<path d="M4 9h16M4 15h16M10 3 8 21M16 3l-2 18"/>')
RIGHT = "position:absolute;right:120px;top:50%;transform:translateY(-50%)"

S = []
S.append(("01-intro", 2.0, bg_light("#fff") + f'<div class="full" style="display:flex;align-items:center;justify-content:center"><img class="pop" src="file://{LOG}/4metrics-logo.svg" style="height:120px;animation-delay:.1s"></div>'))
# 1 · Home: título em cima, a Home real sobe e aproxima devagar
S.append(("02-home", 5.0, bg_light() + head("Home", "Sua empresa inteira em uma tela.", "uma tela.", top=70, w=1600, size=72) +
          f'<div class="slide" style="position:absolute;left:210px;top:270px;animation-delay:.45s"><div style="animation:kb 5s linear both;transform-origin:30% 0%">{ui("home-c", 1500)}</div></div>' + logo()))
# 2 · Painéis
S.append(("03-painel", 5.0, bg_light("#EAF5DD") + head("Painéis", "Painéis com os números oficiais, sem montar nada.", "números oficiais,", top=70, w=1640, size=68) +
          f'<div class="slide" style="position:absolute;left:140px;top:270px;animation-delay:.45s"><div style="animation:kb 5s linear both;transform-origin:20% 0%">{ui("painel-c", 1600)}</div></div>' + logo()))
# 3 · Leitura com IA: card à direita, anel no próximo passo
S.append(("04-leitura", 5.2, bg_light() + head("Leitura com IA", "Todo dia: o que mudou, por quê e o próximo passo.", "próximo passo.", top=70, w=1640, size=68) +
          f'<div class="slide" style="position:absolute;left:140px;top:270px;animation-delay:.4s"><div style="position:relative">{ui("leitura", 1640)}{ring(20, int(1640*912/2604*0.765), 1600, int(1640*912/2604*0.2), 1.6)}</div></div>' + logo()))
# 4 · Destaques: o destaque aberto, anel no porquê
S.append(("05-destaques", 5.0, bg_light("#EAF5DD") + head("Destaques", "Cada destaque explica o porquê.", "porquê.", top=70, w=1640, size=72) +
          f'<div class="slide" style="position:absolute;left:140px;top:300px;animation-delay:.4s"><div style="position:relative">{ui("destaque-c", 1640)}{ring(12, 176, 1120, 46, 1.5)}</div></div>' + logo()))
# 5 · Análise profunda: o painel lateral entra pela direita
S.append(("06-profunda", 4.6, bg_light() + head("Análise profunda", "Precisa ir mais fundo? Um clique.", "Um clique.", w=640, size=84) +
          f'<div class="slide" style="position:absolute;right:120px;top:110px;animation-delay:.35s">{ui("profunda-c", 980)}</div>' + logo()))
# 6 · Pergunte: a pergunta aparece, depois a resposta com gráfico
S.append(("07-pergunte", 5.6, bg_light("#EAF5DD") + head("Pergunte", "Pergunte em português. A resposta vem com gráfico.", "com gráfico.", w=620, size=72) +
          f'<div class="pop" style="position:absolute;right:140px;top:70px;animation-delay:.3s;background:#05131C;color:#fff;border-radius:26px 26px 6px 26px;padding:20px 28px;font-size:28px;box-shadow:0 20px 50px rgba(5,19,28,.25)">Qual a margem bruta por região em novembro?</div>'
          f'<div class="slide" style="position:absolute;right:140px;top:190px;animation-delay:1.1s">{ui("pergunte-c", 900)}</div>' + logo()))
# 7 · Métricas oficiais
S.append(("08-metricas", 4.8, bg_light() + head("Métricas oficiais", "Toda métrica com regra e fonte, verificada.", "verificada.", top=70, w=1640, size=68) +
          f'<div class="slide" style="position:absolute;left:260px;top:280px;animation-delay:.4s">{ui("regra-c", 1400)}</div>' + logo()))
# 8 · Envios e alertas: foto + notificações retas
S.append(("09-alertas", 5.0, photo("3761520", "70% center", "linear-gradient(90deg,rgba(5,19,28,.95) 0%,rgba(5,19,28,.78) 42%,rgba(5,19,28,.15) 75%)") +
          head("Envios e alertas", "O número chega no WhatsApp, e-mail, Slack e Teams.", "chega", w=760, size=78, dark=True) +
          notif(WA, "WhatsApp", "Alerta: margem do Nordeste em 18,9%", "Abaixo do limite de 20%. Abrir o painel.", 0.7, 240, 1220) +
          notif(ML, "E-mail", "Visão comercial · segunda, 8h", "Receita de R$ 4,82 mi. Veja o próximo passo.", 1.1, 450, 1270) +
          notif(SL, "Slack", "Clientes novos sobem 23,2%", "186 no mês. O Sul trouxe 71.", 1.5, 660, 1220) + logo(True)))
# 9 · Na sua IA
logos = "".join(f'<span class="pill pop" style="animation-delay:{1.2+i*0.15:.2f}s;color:#05131C;font-size:26px;padding:14px 22px"><img src="file://{AI}/{f}.svg" style="height:30px;width:30px">{n}</span>' for i, (f, n) in enumerate((("claude", "Claude"), ("chatgpt", "ChatGPT"), ("gemini", "Gemini"), ("copilot", "Copilot"))))
S.append(("10-ia", 5.2, bg_light() + head("Na sua IA", "Claude, ChatGPT, Gemini e Copilot com os mesmos números.", "mesmos números.", top=70, w=1640, size=66) +
          f'''<div class="card slide" style="position:absolute;left:160px;top:330px;width:980px;padding:40px 44px;animation-delay:.4s">
<div style="display:flex;justify-content:flex-end"><div style="background:#05131C;color:#fff;border-radius:24px 24px 6px 24px;padding:18px 26px;font-size:28px">Qual foi a margem do Nordeste em novembro?</div></div>
<div class="in" style="display:flex;gap:18px;margin-top:30px;animation-delay:1.0s"><img src="file://{AI}/claude.svg" style="height:44px;width:44px;flex:none">
<div style="font-size:28px;line-height:40px">A margem do Nordeste foi <b>18,9%</b> de 1 a 27/11, 4,5 pontos abaixo da média de 23,4%.
<div style="margin-top:16px;display:inline-flex;gap:10px;align-items:center;background:#EAF5DD;color:#406500;border-radius:999px;padding:8px 18px;font-size:22px;font-weight:600"><img src="file://{LOG}/4metrics-simbolo.svg" style="height:22px">Métrica oficial · 4metrics</div></div></div></div>
<div style="position:absolute;left:1220px;top:360px;width:520px;display:flex;flex-direction:column;gap:18px;align-items:flex-start">{logos}</div>''' + logo()))
# 10 · Acessos: a diretoria vê tudo, o gerente do Sul vê só o Sul
S.append(("11-acessos", 5.6, bg_light("#EAF5DD") + head("Acessos", "Cada gerente vê só a sua região.", "só a sua região.", top=70, w=1640, size=72) +
          f'''<div class="slide" style="position:absolute;left:260px;top:262px;animation-delay:.4s"><p style="font-size:24px;font-weight:600;margin-bottom:12px">Diretoria · todas as regiões</p>{ui("kpis-todos-4", 1400)}</div>
<div class="slide" style="position:absolute;left:260px;top:615px;animation-delay:1.3s"><p style="font-size:24px;font-weight:600;margin-bottom:12px;color:#406500">Gerente do Sul · só o Sul</p>{ui("kpis-sul-4", 1400, "box-shadow:0 0 0 4px #92C549,0 40px 120px rgba(64,101,0,.22)")}</div>''' + logo()))
# 11 · Por trás
steps = "".join(f'<div class="card slide" style="padding:30px 36px;display:flex;gap:28px;align-items:center;box-shadow:0 20px 50px rgba(64,101,0,.12);animation-delay:{0.5+i*0.3:.1f}s"><span class="j" style="font-size:56px;color:#406500;width:44px">{n}</span><span style="font-size:32px;line-height:44px"><b>{a}</b> {b}</span></div>' for i, (n, a, b) in enumerate((("1", "Conecta", "CRM, ERP, mídia e planilhas."), ("2", "Modela", "as regras do negócio com o seu time."), ("3", "Governa", "as métricas oficiais, verificadas."))))
chips = "".join(f'<span class="pill pop" style="color:#05131C;font-weight:500;animation-delay:{1.4+i*0.08:.2f}s">{t}</span>' for i, t in enumerate(("CRM", "ERP", "Meta Ads", "Google Ads", "Planilhas", "E-commerce", "+50 fontes")))
S.append(("12-portras", 5.2, bg_light() + head("Por trás", "Nosso time conecta, modela e governa. Você só acessa.", "Você só acessa.", top=70, w=1640, size=66) +
          f'<div style="position:absolute;left:160px;top:330px;width:900px;display:flex;flex-direction:column;gap:18px">{steps}</div>'
          f'<div style="position:absolute;left:1160px;top:340px;width:600px;display:flex;flex-wrap:wrap;gap:14px">{chips}</div>'
          f'<p class="j in" style="position:absolute;left:1160px;top:620px;width:600px;font-size:44px;line-height:54px;animation-delay:2.2s">Sem montar time de dados. Primeiro insight em até 14 dias.</p>' + logo()))
# 12 · CTA
S.append(("13-cta", 4.6, f'<div class="full" style="background:#92C549"></div><div class="full dots"></div>'
          f'<div style="position:absolute;left:200px;right:200px;top:300px"><h1 class="j" style="font-size:112px;line-height:118px">{words("Dashboard nunca foi a etapa final.", None, 0.1, 0.08)}</h1>'
          f'<p class="in" style="font-size:40px;margin-top:28px;font-weight:500;animation-delay:.9s">Sua empresa precisa de respostas.</p>'
          f'<div class="pop" style="margin-top:44px;animation-delay:1.3s;display:inline-flex;align-items:center;gap:14px;background:#05131C;color:#fff;border-radius:14px;padding:22px 34px;font-weight:600;font-size:32px">Agende um diagnóstico →</div></div>'
          f'<img src="file://{LOG}/4metrics-logo-sobre-lima.svg" style="position:absolute;left:200px;bottom:80px;height:52px">'))

if __name__ == "__main__":
    out = "/home/claude/out/motion/4metrics-demo-16x9-v6.mp4"
    render(S, out, "/home/claude/out/motion/tmp6")
    print(out)
