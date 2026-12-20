# Série "Cérebro da receita" (owner 2026-12-16): company brain + métricas oficiais + IA especializada em
# gargalos e oportunidades = Revenue Intelligence. Cards reais do site 4metrics (capturados em kit/assets/site-cards),
# layout de referência Jumpad (card flutuante sobre foto), Strattum (diagrama), Nekt (card isolado), DataQore (título + produto).
import sys; sys.path.insert(0, "/home/claude/social-media/kit/tools")
import ds4m as D
from ds4m import frame, title, render
C = "/home/claude/social-media/kit/assets/site-cards"
AIL = "/home/claude/site-4metrics/public/brand/ai"
D.CSS += """
.toplogo{position:absolute;top:34px;right:32px;z-index:3}
.pic{display:block;filter:drop-shadow(0 24px 50px rgba(5,19,28,.16))}
.dark .pic{filter:drop-shadow(0 24px 60px rgba(0,0,0,.5))}
.sub{margin:10px 0 0;font-size:15px;line-height:22px;color:var(--muted)}
.ais{display:flex;align-items:center;gap:10px}
.ais img{width:22px;height:22px}
.dark .ais img.inv{filter:invert(1)}
.num{font-family:'Plus Jakarta Sans';font-weight:600;font-size:13px;color:var(--strong);letter-spacing:.02em}
"""
def top(badge, th): return f'<span class="badge">{badge}</span><div class="toplogo">{D.logo(th)}</div>'
def pic(f, w, extra=""): return f'<img class="pic" src="file://{C}/{f}.png" style="width:{w}px;{extra}">'
def ais():
    L = [("openai", "ChatGPT", True), ("claude", "Claude", False), ("gemini", "Gemini", False), ("copilot", "Copilot", False)]
    return '<div class="ais">' + "".join(f'<img src="file://{AIL}/{f}.svg" title="{n}" class="{"inv" if inv else ""}">' for f, n, inv in L) + '<span class="label">via MCP</span></div>'

def head(t, kw, th, sub="", cls="h1"):
    s = f'<p class="sub">{sub}</p>' if sub else ""
    return f'<div style="margin-top:22px">{title(t, kw, cls, th)}{s}</div>'

def flutua(name, th, badge, t, kw, sub, card, w=330):
    """Jumpad: título em cima, foto com o card flutuante da plataforma embaixo."""
    frame(name, "fe", th, f'''{top(badge, th)}{head(t, kw, th, sub)}
<div style="flex:1;min-height:0;margin:8px -32px -82px;display:flex;justify-content:center;align-items:flex-end">{pic(card, w, "width:auto;max-width:%dpx;max-height:100%%" % w)}</div>''', foot=False)

def isolado(name, th, badge, t, kw, sub, card, w=440, after=""):
    """Nekt: card isolado no centro, título curto."""
    frame(name, "fe", th, f'''{top(badge, th)}{head(t, kw, th, sub)}
<div style="flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:18px">{pic(card, w)}{after}</div>''', foot=False)

# ---------- posts avulsos
isolado("cb-01-cerebro", "light", "Revenue Intelligence", "O cérebro da receita da sua empresa.", "da sua empresa.",
        "Métricas oficiais, contexto do negócio e uma IA especializada em gargalos e oportunidades de receita.", "diagrama-crop", 476)
flutua("cb-02-trava", "dark", "Gargalos", "Onde a receita trava.", "trava.",
       "Todo dia, a IA da 4metrics lê os seus dados e mostra o próximo passo.", "spot-0", 340)
flutua("cb-03-cresce", "light", "Oportunidades", "E onde ela pode crescer.", "pode crescer.",
       "A mesma IA encontra onde vale investir mais, com o limite e o risco.", "spot-1", 340)
isolado("cb-04-numero-oficial", "dark", "Métricas oficiais", "Uma regra. Um número oficial.", "Um número oficial.",
        "Nome, fórmula e versão, verificados antes de publicar. O time e a IA usam a mesma métrica.", "semantica", 440,
        after=ais())
flutua("cb-05-sua-ia", "light", "Na sua IA", "Sua IA, com o número oficial.", "com o número oficial.",
       "O ChatGPT consulta a 4metrics via MCP, com o acesso de cada pessoa.", "ia-0", 340)
flutua("cb-06-pergunte", "dark", "Pergunte", "Pergunte. Receba o próximo passo pronto para executar.", "o próximo passo pronto para executar.",
       "Com a métrica oficial e o porquê, para os seus agentes de IA executarem ou o seu time agir.", "ask-2", 340)

# ---------- carrossel: Revenue Intelligence em 4 partes
frame("cb-c1", "fe", "dark", f'''{top("Revenue Intelligence", "dark")}
<div style="flex:1;display:flex;flex-direction:column;justify-content:center;gap:18px">
{title("O que é Revenue Intelligence?", "Revenue Intelligence?", "display", "dark")}
<p class="sub" style="font-size:17px;line-height:26px">É o cérebro da receita da sua empresa, em 4 partes.</p>
<div style="display:flex;flex-direction:column;gap:8px;margin-top:6px">''' + "".join(
    f'<div class="card" style="padding:12px 16px;display:flex;align-items:center;gap:12px"><span class="num">0{i+1}</span><span class="small" style="font-weight:500">{x}</span></div>'
    for i, x in enumerate(["Métricas oficiais", "Contexto do negócio", "IA especializada em gargalos e oportunidades", "Próximo passo para o time e para os agentes de IA"])) +
'''</div></div>''', foot=False)

def parte(name, n, t, kw, sub, inner):
    frame(name, "fe", "light", f'''{top(f"Parte {n} de 4", "light")}{head(t, kw, "light", sub)}
<div style="flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:12px">{inner}</div>''', foot=False)

parte("cb-c2", 1, "Métricas oficiais.", "oficiais.", "Cada número com nome, fórmula e versão. A IA consulta a métrica pronta, nunca a tabela crua.", pic("semantica", 440))
parte("cb-c3", 2, "Contexto do negócio.", "do negócio.", "O que a tabela não diz: metas, sazonalidade e o que cada área chama de venda.", pic("contexto", 440))
parte("cb-c4", 3, "IA que procura gargalos e oportunidades.", "gargalos e oportunidades.", "Ela não espera a pergunta. Procura sozinha e avisa na hora.",
      pic("com-gargalo", 360) + pic("com-oportunidade", 360))
parte("cb-c5", 4, "O próximo passo, para quem age.", "para quem age.", "No painel, no e-mail, no WhatsApp ou na sua IA, para o time agir ou os agentes executarem.", pic("diagrama-saida", 215))
frame("cb-c6", "fe", "dark", f'''{top("4metrics", "dark")}
<div style="flex:1;display:flex;flex-direction:column;justify-content:center;gap:20px">
{title("Você só acessa.<br>A gente constrói o resto.", "A gente constrói o resto.", "display", "dark")}
<p class="sub" style="font-size:17px;line-height:26px">Em 14 dias, 3 oportunidades de receita na sua empresa. Ou devolvemos o valor.</p>
{D.btn()}<span class="label">Link na bio</span></div>''', foot=False)

print(render("/home/claude/out/np/out", "cb.html"))
