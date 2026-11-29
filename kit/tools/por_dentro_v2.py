# Editoria "4metrics por dentro", lote 1 refeito (28/11/2026) nos estilos aprovados pelo Gabriel:
#   C = foto real em tela cheia + interface flutuante reta (o produto na rotina da pessoa)  [ref. C1]
#   B = editorial claro: tipografia grande, bloco lima, card da plataforma grande          [ref. B1]
# Nunca card torto (pedido do Gabriel). Interface redesenhada em HTML, em tamanho que se lê no celular.
import os
from playwright.sync_api import sync_playwright
FS = "/home/claude/fonts/fs"; LOG = "/home/claude/social-media/kit/logos"; PH = "/home/claude/out/stock/full"
AI = "/home/claude/hub-4metrics/src/assets/ai"
V = "v3"; OUT = "/home/claude/out/por-dentro-v3"; os.makedirs(OUT, exist_ok=True)
ff = "".join(f"@font-face{{font-family:'{fam}';src:url('file://{FS}/{pkg}/package/files/{pre}-latin-{w}-normal.woff2');font-weight:{w}}}"
             for fam, pkg, pre in [("Inter", "fontsource-inter-5.3.0", "inter"), ("Jakarta", "fontsource-plus-jakarta-sans-5.3.0", "plus-jakarta-sans")] for w in (400, 500, 600, 700, 800))
I = {
 "spark": '<path d="M9.9 2.6 11 6l3.4 1.1L11 8.2 9.9 11.6 8.8 8.2 5.4 7.1 8.8 6z"/><path d="M17 11l.7 2.1 2.1.7-2.1.7L17 16.6l-.7-2.1-2.1-.7 2.1-.7z"/><path d="M6 15l.5 1.5L8 17l-1.5.5L6 19l-.5-1.5L4 17l1.5-.5z"/>',
 "arrow": '<path d="M5 12h14"/><path d="m12 5 7 7-7 7"/>',
 "x": '<path d="M18 6 6 18"/><path d="m6 6 12 12"/>',
 "check": '<path d="M20 6 9 17l-5-5"/>',
 "msg": '<path d="M7.9 20A9 9 0 1 0 4 16.1L2 22Z"/>',
 "mail": '<rect width="20" height="16" x="2" y="4" rx="2"/><path d="m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7"/>',
 "hash": '<path d="M4 9h16"/><path d="M4 15h16"/><path d="M10 3 8 21"/><path d="M16 3l-2 18"/>',
}
def ic(n, s=18): return f'<svg viewBox="0 0 24 24" width="{s}" height="{s}" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" style="flex:none">{I[n]}</svg>'
CSS = ff + """
*{box-sizing:border-box;margin:0} body{background:#777}
.p{position:relative;overflow:hidden;font-family:Inter;margin-bottom:12px;-webkit-font-smoothing:antialiased;color:#05131C}
.fe{width:540px;height:675px} .st{width:540px;height:960px}
.j{font-family:Jakarta;letter-spacing:-0.035em;font-weight:700}
.dotsl{position:absolute;inset:0;background-image:radial-gradient(rgba(5,19,28,.07) 1px,transparent 1.2px);background-size:20px 20px}
.logo{position:absolute;left:36px;bottom:30px;height:20px}
.st .logo{bottom:150px}
.glass{background:rgba(255,255,255,.94);border-radius:18px;padding:16px 18px;box-shadow:0 20px 50px rgba(5,19,28,.28)}
.ui{background:#fff;border-radius:18px;border:1px solid #E1E7E4;box-shadow:0 20px 60px rgba(64,101,0,.16)}
.chip{display:inline-flex;align-items:center;gap:10px;border-radius:999px;font-size:17px;font-weight:500;padding:12px 18px;white-space:nowrap;background:#fff;border:1px solid #E1E7E4;box-shadow:0 10px 30px rgba(5,19,28,.08)}
.dot{width:9px;height:9px;border-radius:99px;display:inline-block;flex:none}
.tag{font-size:13px;font-weight:600;border-radius:999px;padding:4px 10px}
.lima{background:#92C549;border-radius:20px;padding:22px 24px}
.btn{display:inline-flex;align-items:center;gap:10px;background:#05131C;color:#fff;border-radius:10px;padding:14px 20px;font-weight:600;font-size:16px}
.k{background:#92C549;border-radius:8px;padding:0 8px;-webkit-box-decoration-break:clone;box-decoration-break:clone}
"""
P = []
def page(name, kind, html): P.append(f'<section class="p {kind}" id="{name}">{html}</section>')
def photo(pid, pos="center", fade="linear-gradient(180deg,rgba(5,19,28,.05) 0%,rgba(5,19,28,.35) 45%,rgba(5,19,28,.92) 100%)"):
    return f'<div style="position:absolute;inset:0;background:url(file://{PH}/{pid}.jpg) {pos}/cover"></div><div style="position:absolute;inset:0;background:{fade}"></div>'
def light(bg="#fff", glow=True):
    g = '<div style="position:absolute;right:-90px;top:-90px;width:380px;height:380px;border-radius:999px;background:radial-gradient(circle,rgba(146,197,73,.42),transparent 65%)"></div>' if glow else ""
    return f'<div style="position:absolute;inset:0;background:{bg}"></div><div class="dotsl"></div>{g}'
def notif(title, text, src="4metrics", w=330, style=""):
    head = f'<img src="file://{LOG}/4metrics-simbolo.svg" style="height:14px"> 4metrics · agora' if src == "4metrics" else src
    return (f'<div class="glass" style="width:{w}px;{style}"><div style="font-size:12.5px;color:#4F5B63;display:flex;gap:6px;align-items:center">{head}</div>'
            f'<p style="font-size:16px;line-height:22px;font-weight:600;margin-top:6px">{title}</p><p style="font-size:14px;line-height:20px;color:#4F5B63;margin-top:2px">{text}</p></div>')
def logo(dark=False): return f'<img class="logo" src="file://{LOG}/{"4metrics-logotipo-negativo.svg" if dark else "4metrics-logotipo.svg"}">'
def at(x, y, html, w=None, right=None):
    pos = f"left:{x}px;top:{y}px" + (f";width:{w}px" if w else "") + (f";right:{right}px" if right is not None else "")
    return f'<div style="position:absolute;{pos}">{html}</div>'

READING = ('<div class="lima"><div style="font-size:13px;font-weight:600;display:flex;gap:8px;align-items:center">' + ic("spark", 16) +
           ' Leitura com IA · 1 a 27/11</div><p style="font-size:20px;line-height:28px;font-weight:600;margin-top:10px">Receita de R$ 4,82 mi, 6,9% acima de outubro. Mas a margem caiu para 23,4%.</p>'
           '<div style="margin-top:14px;background:rgba(255,255,255,.55);border-radius:12px;padding:12px 14px;font-size:16px;line-height:22px;display:flex;gap:10px">' + ic("arrow", 18) +
           '<span><b>Próximo passo:</b> limitar a 8% o desconto do Portal B2B no Nordeste.</span></div></div>')
DESTAQUE = ('<div class="ui" style="padding:22px 24px"><div style="display:flex;gap:8px;align-items:center;font-size:13px;color:#4F5B63"><span class="dot" style="background:#E8A33D"></span>Atenção · Margem bruta · Região</div>'
            '<p class="j" style="font-size:24px;line-height:30px;margin-top:10px">Margem do Nordeste em 18,9%, a menor das regiões</p>'
            + "".join(f'<div style="margin-top:14px;font-size:16px;line-height:23px"><b>{a}</b> <span style="color:#4F5B63">{b}</span></div>' for a, b in (
                ("O que aconteceu:", "a região faturou R$ 550 mil com margem 4,5 pontos abaixo da média."),
                ("Por quê:", "os pedidos do Portal B2B no Nordeste saíram com desconto acima da tabela."),
                ("Próximo passo:", "limitar o desconto a 8% e conferir a margem em 7 dias."))) + '</div>')
CHIPS = ('<div style="display:flex;flex-direction:column;gap:14px">'
         '<span class="chip" style="align-self:flex-start"><span class="dot" style="background:#E8A33D"></span>Margem do Nordeste em 18,9% <span class="tag" style="background:#F4F7F5;color:#4F5B63">há 4 dias</span></span>'
         '<span class="chip" style="align-self:flex-start"><span class="dot" style="background:#92C549"></span>Sudeste voltou ao ritmo <span class="tag" style="background:#92C549">Resolvido</span></span>'
         '<span class="chip" style="align-self:flex-start;border-color:#92C549;box-shadow:0 0 0 3px rgba(146,197,73,.25),0 10px 30px rgba(5,19,28,.08)"><span class="dot" style="background:#5B8DEF"></span>Clientes novos sobem 23,2% <span class="tag" style="background:#EAF5DD;color:#406500">Novo</span></span></div>')
METRICA = ('<div class="ui" style="padding:22px 24px"><div style="display:flex;justify-content:space-between;align-items:center"><span style="font-size:16px;font-weight:600">Receita líquida</span>'
           '<span class="tag" style="background:#EAF5DD;color:#406500;display:inline-flex;gap:4px;align-items:center">' + ic("check", 14) + 'Verificada</span></div>'
           '<p class="j" style="font-size:52px;margin-top:6px">R$ 4,82 mi</p><p style="font-size:15px;color:#3E7D12;font-weight:600">▲ 6,9% <span style="color:#4F5B63;font-weight:400">vs. mês anterior</span></p>'
           '<div style="margin-top:16px;border-top:1px solid #E1E7E4;padding-top:14px;font-size:15px;line-height:22px;color:#4F5B63"><b style="color:#05131C">Regra:</b> valor faturado − devoluções − impostos. Pedidos cancelados não entram.</div>'
           '<div style="margin-top:10px;font-size:15px;color:#4F5B63"><b style="color:#05131C">Fonte:</b> ERP · notas fiscais e devoluções</div></div>')
AIROW = '<div style="display:flex;gap:8px;flex-wrap:wrap">' + "".join(
    f'<span class="chip" style="font-size:14px;padding:8px 14px"><img src="file://{AI}/{f}.svg" style="height:18px;width:18px">{n}</span>' for f, n in (("claude", "Claude"), ("chatgpt", "ChatGPT"), ("gemini", "Gemini"), ("copilot", "Copilot"))) + '</div>'
FONTES = '<div style="display:flex;flex-wrap:wrap;gap:10px">' + "".join(f'<span class="chip" style="font-size:15px;padding:9px 14px">{t}</span>' for t in ("CRM", "ERP", "Meta Ads", "Google Ads", "Planilhas", "E-commerce", "+50 fontes")) + '</div>'
STEPS3 = '<div style="display:flex;flex-direction:column;gap:10px">' + "".join(f'<div class="ui" style="padding:14px 18px;display:flex;gap:14px;align-items:center;box-shadow:none"><span class="j" style="font-size:22px;color:#406500;width:22px">{n}</span><span style="font-size:17px;line-height:23px"><b>{a}</b> {b}</span></div>' for n, a, b in (("1", "Conecta", "CRM, ERP, mídia e planilhas."), ("2", "Modela", "as regras do negócio com o seu time."), ("3", "Governa", "as métricas oficiais, verificadas."))) + '</div>'
def numcard(lbl, val, w=220):
    return f'<div class="glass" style="width:{w}px;padding:12px 16px"><p style="font-size:12.5px;color:#4F5B63">{lbl}</p><p class="j" style="font-size:24px;margin-top:2px">{val}</p></div>'

# ============ Carrossel · Segunda, 8h
C = f"por-dentro-segunda-8h-{V}"
page(C+"-01", "fe", photo("8428065", "center 25%") +
     at(36, 70, numcard("Planilha do comercial", "R$ 4,61 mi")) + at(150, 160, numcard("Relatório do ERP", "R$ 4,82 mi")) + at(60, 250, numcard("Dashboard de marketing", "R$ 4,97 mi")) +
     '<h1 class="j" style="position:absolute;left:36px;right:36px;bottom:76px;color:#fff;font-size:46px;line-height:50px">Segunda, 8h. Três números para a <span style="color:#92C549">mesma</span> pergunta.</h1>' + logo(True))
page(C+"-02", "fe", light() + '<p class="j" style="position:absolute;left:36px;top:40px;font-size:120px;line-height:116px;font-weight:800">Quinta<span style="color:#92C549">.</span></p>'
     '<h1 class="j" style="position:absolute;left:36px;right:36px;top:170px;font-size:36px;line-height:42px">E a pergunta de segunda segue sem resposta.</h1>'
     + at(36, 330, '<div style="display:flex;flex-direction:column;gap:16px">' + "".join(f'<div style="display:flex;gap:12px;align-items:center;font-size:21px;font-weight:500"><span style="color:#C8372D">{ic("x", 22)}</span>{t}</div>' for t in ("Exportar o CRM e o ERP", "Juntar tudo na planilha", "Discutir qual número está certo", "Decidir com a semana perdida")) + '</div>', right=36) + logo())
page(C+"-03", "fe", light("#EAF5DD") + '<p class="j" style="position:absolute;left:36px;top:40px;font-size:120px;line-height:116px;font-weight:800">8h<span style="color:#406500">.</span></p>'
     '<h1 class="j" style="position:absolute;left:36px;right:36px;top:170px;font-size:36px;line-height:42px">Com a 4metrics, a resposta chega antes da reunião.</h1>' + at(36, 290, READING, right=36) + logo())
page(C+"-04", "fe", light() + '<h1 class="j" style="position:absolute;left:36px;right:36px;top:44px;font-size:40px;line-height:50px">Cada destaque diz o <span class="k">porquê</span>.</h1>' + at(36, 170, DESTAQUE, right=36) + logo())
page(C+"-05", "fe", light("#EAF5DD") + '<p class="j" style="position:absolute;left:36px;right:36px;top:60px;font-size:84px;line-height:88px;font-weight:800">R$ 24,7 mil<span style="color:#406500">.</span></p>'
     '<h1 class="j" style="position:absolute;left:36px;right:36px;top:170px;font-size:36px;line-height:42px">É a margem em jogo no Nordeste, por mês.</h1>'
     + at(36, 300, '<div class="lima" style="font-size:18px;line-height:26px;font-weight:500">4,5 pontos de margem sobre R$ 550 mil de receita. A 4metrics mostra o tamanho do problema, não só o sintoma.</div>', right=36) + logo())
page(C+"-06", "fe", light() + '<h1 class="j" style="position:absolute;left:36px;right:36px;top:44px;font-size:40px;line-height:50px">Acompanha cada ponto <span class="k">até resolver.</span></h1>'
     + at(36, 210, CHIPS, right=20) + '<p style="position:absolute;left:36px;right:36px;top:450px;font-size:18px;line-height:27px;color:#1F3A12;font-weight:500">Mostra há quantos dias o ponto aparece e avisa quando ele foi resolvido. A semana inteira em uma linha.</p>' + logo())
page(C+"-07", "fe", light("#EAF5DD") + '<h1 class="j" style="position:absolute;left:36px;right:36px;top:44px;font-size:36px;line-height:46px">Por trás, um time de dados que você <span class="k">não precisa montar.</span></h1>'
     + at(36, 200, STEPS3, right=36) + at(36, 440, FONTES, right=36) + '<p style="position:absolute;left:36px;right:36px;top:560px;font-size:17px;line-height:24px;font-weight:600">Você só acessa. Primeiro insight em até 14 dias.</p>' + logo())
page(C+"-08", "fe", photo("2182982", "center") + at(36, 120, notif("Próximo passo de hoje", "Limitar a 8% o desconto do Portal B2B no Nordeste.")) +
     '<div style="position:absolute;left:36px;right:36px;bottom:76px"><h1 class="j" style="color:#fff;font-size:44px;line-height:48px">Dashboard nunca foi a etapa <span style="color:#92C549">final</span>.</h1>'
     '<div style="display:flex;gap:14px;align-items:center;margin-top:18px"><span class="btn" style="background:#92C549;color:#05131C">Agendar diagnóstico ' + ic("arrow", 18) + '</span><span style="color:#C9D2D8;font-size:14px">ou comente DIAGNÓSTICO</span></div></div>' + logo(True))

# ============ Post único · Métricas oficiais
page(f"por-dentro-metricas-oficiais-{V}", "fe", photo("36733403", "center 8%", "linear-gradient(180deg,rgba(5,19,28,.10) 0%,rgba(5,19,28,.40) 45%,rgba(5,19,28,.94) 100%)") +
     at(170, 180, METRICA.replace('class="ui" style="padding:22px 24px"', 'class="ui" style="padding:22px 24px;box-shadow:0 20px 50px rgba(5,19,28,.30)"', 1).replace('font-size:52px', 'font-size:40px').replace('margin-top:16px;border-top', 'margin-top:12px;border-top'), w=334) +
     '<div style="position:absolute;left:36px;right:36px;bottom:76px"><h1 class="j" style="color:#fff;font-size:40px;line-height:46px">Uma regra por métrica. <span style="color:#92C549">Definida com o seu time.</span></h1>'
     '<p style="color:#C9D2D8;font-size:16px;line-height:23px;margin-top:10px">O mesmo número no painel, no alerta e na sua IA.</p></div>' + logo(True))

# ============ Reel 1 · telas paradas (1080x1920)
R = f"por-dentro-reel1-{V}"
page(R+"-01", "st", photo("2182982", "center") + at(36, 190, notif("Leitura de segunda pronta", "Receita de R$ 4,82 mi, 6,9% acima de outubro. Veja o próximo passo.")) +
     '<h1 class="j" style="position:absolute;left:36px;right:36px;bottom:220px;color:#fff;font-size:50px;line-height:54px">Segunda, 8h. A resposta chegou <span style="color:#92C549">antes da reunião</span>.</h1>' + logo(True))
page(R+"-02", "st", light() + '<h1 class="j" style="position:absolute;left:36px;right:36px;top:170px;font-size:44px;line-height:54px">O que mudou, por quê e o próximo passo. <span class="k">Todo dia.</span></h1>' + at(36, 420, READING, right=36) + logo())
page(R+"-03", "st", light("#EAF5DD") + '<p class="j" style="position:absolute;left:36px;right:36px;top:260px;font-size:84px;line-height:88px;font-weight:800">R$ 24,7 mil<span style="color:#406500">.</span></p>'
     '<h1 class="j" style="position:absolute;left:36px;right:36px;top:370px;font-size:40px;line-height:48px">de margem em jogo por mês. O tamanho do problema, <span class="k">não só o sintoma.</span></h1>' + logo())
page(R+"-04", "st", light() + '<h1 class="j" style="position:absolute;left:36px;right:36px;top:170px;font-size:44px;line-height:54px">Números <span class="k">oficiais</span>. A mesma regra para todo o time.</h1>' + at(36, 400, METRICA, right=36) + logo())
page(R+"-05", "st", photo("3761520", "center", "linear-gradient(180deg,rgba(5,19,28,.15) 0%,rgba(5,19,28,.45) 40%,rgba(5,19,28,.92) 100%)") +
     at(36, 150, notif("Alerta: margem do Nordeste em 18,9%", "Abaixo do limite de 20%. Abrir o painel.", '<span style="display:flex;color:#406500">' + ic("msg", 14) + '</span> WhatsApp · agora', 360)) +
     at(110, 290, notif("Visão comercial · segunda, 8h", "Receita de R$ 4,82 mi. Veja o próximo passo.", '<span style="display:flex;color:#406500">' + ic("mail", 14) + '</span> E-mail · agora', 360)) +
     '<div style="position:absolute;left:36px;right:36px;bottom:220px"><h1 class="j" style="color:#fff;font-size:44px;line-height:50px">A resposta chega onde o time está. <span style="color:#92C549">E na sua IA.</span></h1><div style="margin-top:20px">' + AIROW + '</div></div>' + logo(True))
page(R+"-06", "st", light("#EAF5DD") + '<h1 class="j" style="position:absolute;left:36px;right:36px;top:170px;font-size:44px;line-height:54px">Sem montar time de dados. <span class="k">Primeiro insight em até 14 dias.</span></h1>'
     + at(36, 420, STEPS3, right=36) + at(36, 640, FONTES, right=36) + logo())
page(R+"-07", "st", light("#92C549", glow=False) + '<div style="position:absolute;left:36px;right:36px;top:330px"><h1 class="j" style="font-size:58px;line-height:62px">Dashboard nunca foi a etapa final.</h1>'
     '<p style="font-size:20px;line-height:28px;margin-top:16px;font-weight:500">Sua empresa precisa de respostas.</p><div style="margin-top:24px"><span class="btn">Agendar diagnóstico ' + ic("arrow", 18) + '</span></div></div>'
     f'<img class="logo" src="file://{LOG}/4metrics-logo-sobre-lima.svg" style="height:26px">')

html = f"<html><head><meta charset='utf-8'><style>{CSS}</style></head><body>{''.join(P)}</body></html>"
open(f"{OUT}/all.html", "w").write(html)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
    pg = b.new_page(viewport={"width": 540, "height": 980}, device_scale_factor=2)
    pg.goto(f"file://{OUT}/all.html"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(1200)
    for s in pg.query_selector_all("section"):
        s.screenshot(path=f"{OUT}/{s.get_attribute('id')}.png")
    b.close()
print("ok")
