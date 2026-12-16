# Editoria "4metrics por dentro", lote 1 refeito (28/11/2026) nos estilos aprovados pelo Gabriel:
#   C = foto real em tela cheia + interface flutuante reta (o produto na rotina da pessoa)  [ref. C1]
#   B = editorial claro: tipografia grande, bloco lima, card da plataforma grande          [ref. B1]
# Nunca card torto (pedido do Gabriel). Interface redesenhada em HTML, em tamanho que se lê no celular.
import os
from playwright.sync_api import sync_playwright
FS = "/home/claude/fonts/fs"; LOG = "/home/claude/social-media/kit/logos"; PH = "/home/claude/out/stock/full"
AI = "/home/claude/hub-4metrics/src/assets/ai"
OUT = "/home/claude/out/dez-diario"; os.makedirs(OUT, exist_ok=True)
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
ff += "@font-face{font-family:'Jakarta';src:url('file:///home/claude/fonts/vf/plus-jakarta-sans-latin-wght-normal.woff2') format('woff2');font-weight:200 800;unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD}"  # owner 2026-12-16: peso 550
CSS = ff + """
*{box-sizing:border-box;margin:0} body{background:#777}
.p{position:relative;overflow:hidden;font-family:Inter;margin-bottom:12px;-webkit-font-smoothing:antialiased;color:#05131C}
.fe{width:540px;height:675px} .st{width:540px;height:960px}
.j{font-family:Jakarta;letter-spacing:-0.04em !important;word-spacing:0.04em;font-weight:550 !important}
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
.k{color:#406500;background:none;padding:0} /* owner 2026-12-16: destaque em verde, sem marca-texto */
"""
P = []
import re as _re
def _shrink_j(html):
    # owner 2026-12-16: títulos (.j) 10% menores, junto com o novo peso
    def f(m):
        st = _re.sub(r'font-size:(\d+(?:\.\d+)?)px', lambda n: f"font-size:{round(float(n[1])*0.9)}px", m[2])
        st = _re.sub(r'line-height:(\d+(?:\.\d+)?)px', lambda n: f"line-height:{round(float(n[1])*0.9)}px", st)
        return m[1] + st + m[3]
    return _re.sub(r'(<[^>]*class="j"[^>]*style=")([^"]*)(")', f, html)
def page(name, kind, html): html = _shrink_j(html); P.append(f'<section class="p {kind}" id="{name}">{html}</section>')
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


# owner 2026-12-16: em fundo escuro/foto o destaque usa o verde claro
K_JS = "document.querySelectorAll('.k').forEach(e=>{const c=getComputedStyle(e.parentElement).color.match(/\\d+/g).map(Number);if((c[0]+c[1]+c[2])/3>140)e.style.color='#92C549'})"
