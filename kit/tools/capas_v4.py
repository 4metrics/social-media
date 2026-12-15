# Capas v4 (owner 2026-12-15): 4 modelos aprovados, inspirados em Jumpad (foco), Dataqore (vidro sobre foto),
# Strattum (diagrama) e Nekt (card isolado). Um elemento real da plataforma por capa; título curto; selo com o símbolo.
import sys; sys.path.insert(0, "/home/claude/social-media/kit/tools")
exec(open("capas_semana.py").read().split("# 16/12 · branco")[0])
P = "/home/claude/social-media/kit/assets/plataforma-v3/crops"
LG = "/home/claude/site-4metrics/src/assets/logos"
AIL = "/home/claude/site-4metrics/public/brand/ai"
D.CSS += """
.shot{border-radius:16px;overflow:hidden;border:1px solid #E1E7E4;box-shadow:0 30px 70px rgba(5,19,28,.18);background:#fff}
.shot img{display:block;width:100%}
.dark .shot{border-color:#1E3440;box-shadow:0 30px 70px rgba(0,0,0,.55)}
.toplogo{position:absolute;top:40px;right:40px;z-index:3}
.glass{background:rgba(255,255,255,.80);backdrop-filter:blur(14px);border:1px solid rgba(255,255,255,.6);border-radius:18px;padding:22px 24px;color:#05131C}
.node{width:52px;height:52px;border-radius:14px;background:#fff;border:1px solid #E1E7E4;display:flex;align-items:center;justify-content:center;box-shadow:0 6px 18px rgba(5,19,28,.08)}
.node img{width:26px;height:26px}
.hub{background:#05131C;color:#fff;border-radius:16px;padding:14px 16px;display:flex;align-items:center;gap:10px;font-weight:600;font-size:15px}
.dark .hub{background:#92C549;color:#05131C}
.chip{display:inline-flex;align-items:center;gap:6px;border-radius:6px;background:#92C549;color:#05131C;font-weight:600;font-size:13px;padding:4px 10px}
.src{font-size:12px;line-height:16px;margin-top:10px;opacity:.7}
"""
def img(f, w): return f'<div class="shot" style="width:{w}px"><img src="file://{P}/{f}.png"></div>'
def top(b, th): return f'<span class="badge">{b}</span><div class="toplogo">{D.logo(th)}</div>'
def T(t, kw, th): return title(t, kw, "display" if len(t) <= 44 else "h1", th)

def foco(name, th, badge, t, kw, crop, w=470, kind="fe", src=""):
    s = f'<p class="src">{src}</p>' if src else ""
    frame(name, kind, th, f'''{top(badge, th)}
<div style="position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:34px;padding:60px 40px 20px">
<div style="text-align:center">{T(t, kw, th)}{s}</div>{img(crop, w)}</div>''', foot=False)

def vidro(name, badge, t, kw, sub, photo, kind="fe"):
    frame(name, kind, "photo", f'''{top(badge, "photo")}
<div style="position:absolute;left:40px;right:40px;bottom:40px" class="glass">{T(t, kw, "light")}
<div style="margin-top:12px;display:flex;align-items:center;justify-content:space-between;gap:12px"><span class="small" style="color:#4F5B63">{sub}</span>{D.logo("light")}</div></div>''',
          photo=photo, foot=False)

def diagrama(name, th, badge, t, kw):
    srcs = ["hubspot-color", "meta-color", "googleads-color", "shopify-color", "sap-color", "totvs-color"]
    row = lambda items, base: '<div style="display:flex;gap:12px;justify-content:center">' + "".join(f'<span class="node"><img src="file://{base}/{s}.svg"></span>' for s in items) + '</div>'
    line = '<div style="display:flex;justify-content:center"><i style="display:block;width:2px;height:34px;background:repeating-linear-gradient(#92C549 0 6px,transparent 6px 11px)"></i></div>'
    sym = "4metrics-simbolo.svg" if th == "dark" else "4metrics-simbolo-negativo.svg"
    frame(name, "fe", th, f'''{top(badge, th)}
<div style="margin-top:26px">{title(t, kw, "h1", th)}</div>
<div style="position:absolute;left:40px;right:40px;bottom:46px;display:flex;flex-direction:column;gap:6px">
<span class="label" style="text-align:center">Fontes conectadas</span>{row(srcs, LG)}{line}
<div style="display:flex;justify-content:center"><div class="hub"><img src="file://{D.LOGOS}/{sym}" style="height:22px">Métricas oficiais + contexto do negócio</div></div>{line}
{row(["openai", "claude", "gemini", "copilot"], AIL)}<span class="label" style="text-align:center">Via MCP, com o acesso de cada pessoa</span></div>''', foot=False)

def card(name, th, badge, t, kw, crop, w=340, chip=""):
    from PIL import Image as _I
    iw, ih = _I.open(f"{P}/{crop}.png").size
    bottom = "-30px" if ih * w / iw > 300 else "56px"   # card baixo fica inteiro, acima da borda
    c = f'<div style="margin-top:24px"><span class="chip">{chip}</span></div>' if chip else ""
    frame(name, "fe", th, f'''{top(badge, th)}{c}
<div style="margin-top:{14 if chip else 26}px">{T(t, kw, th)}</div>
<div style="position:absolute;left:0;right:0;bottom:{bottom};display:flex;justify-content:center">{img(crop, w)}</div>''', foot=False)

S35 = "Fonte: Salesforce, State of Sales, 6ª edição (2024)."
FGV = "Fonte: Pesquisa Anual do Uso de TI, FGVcia / FGV EAESP, 2025."
# 16/12 · branco
card("1216-ig-5-sinais", "light", "Checklist", "5 sinais de receita perdida sem ver.", "sem ver.", "c-situacao", 470, chip="Sinal 1 de 5")
foco("1216-ig-metrica-oficial", "light", "Por trás", "Como nasce uma métrica oficial.", "métrica oficial.", "c-metricas-rows")
foco("1216-li-dia-2", "light", "Custo da demora", "O problema começou no dia 2.", "no dia 2.", "c-receita-inv", 420)
# 17/12 · escuro
vidro("1217-reel-segunda-8h", "Reel", "Segunda, 8h. A análise já chegou.", "já chegou.", "O que mudou, por quê e o próximo passo.", ("2182982", "center 30%"), kind="st")
diagrama("1217-ig-mesmo-numero", "dark", "Carrossel", "Vendas, marketing e CRM no mesmo número.", "no mesmo número.")
# 18/12 · branco
foco("1218-ig-chatgpt-margem", "light", "IA", "Seu ChatGPT chuta a margem.", "chuta a margem.", "c-mcp")
foco("1218-meta-2027", "light", "Pergunta da semana", "Sua meta de 2027 nasce de qual número?", "qual número?", "c-resumo")
# 19/12 · escuro
vidro("1219-mkt-comercial", "Marketing e comercial", "Cada área com um número. Ninguém decide.", "Ninguém decide.", "Marketing, vendas e CRM com a mesma regra.", ("3184360", "center 40%"))
# 20/12 · branco
card("1220-ig-oportunidades", "light", "Produto", "Onde a receita trava. E onde cresce.", "E onde cresce.", "c-cpa-card", 330)
diagrama("1220-li-mesmo-numero", "light", "O que muda", "Vendas, marketing e CRM no mesmo número.", "no mesmo número.")
# 21/12 · escuro
card("1221-autodiagnostico", "dark", "Autodiagnóstico", "Em que nível sua empresa entra em 2027?", "entra em 2027?", "c-passos", 460, chip="Nível 1 a 4")
# 22/12 · branco
foco("1222-ig-excel", "light", "Número da semana", "90% do financeiro ainda vive no Excel.", "no Excel.", "c-fontes", 420, src=FGV)
diagrama("1222-li-chatgpt-margem", "light", "IA", "Seu ChatGPT chuta a margem.", "chuta a margem.")
# 23/12 · escuro
card("1223-ig-fechar-dezembro", "dark", "Pergunta da semana", "Quantos dias para fechar dezembro?", "fechar dezembro?", "c-melhor-resumo", 440)
vidro("1223-li-excel", "Número da semana", "90% do financeiro ainda vive no Excel.", "no Excel.", FGV, ("669615", "center"))
# 24/12 · branco
foco("1224-ig-papai-noel", "light", "Feliz Natal", "Papai Noel, só quero um número oficial.", "um número oficial.", "c-resumo")
foco("1224-li-fechar-dezembro", "light", "Pergunta da semana", "Quantos dias para fechar dezembro?", "fechar dezembro?", "c-melhor-chart", 420)
# 25/12 · escuro
vidro("1225-feliz-natal", "Boas festas", "Feliz Natal.", "Natal.", "Obrigado a cada cliente e parceiro de 2026.", ("3182812", "center 30%"))
# 26/12 · branco
card("1226-ig-painel-avisa", "light", "Produto", "O painel avisa antes da reunião.", "avisa", "c-visao-gargalo", 470)
foco("1226-li-planeje-2027", "light", "Planejamento", "Planeje 2027 com um número só.", "um número só.", "c-projecao")
# 27/12 · escuro
foco("1227-ig-planeje-2027", "dark", "Planejamento", "Planeje 2027 com um número só.", "um número só.", "c-projecao")
vidro("1227-li-35-confiam", "Número da semana", "Só 35% confiam nos dados da empresa.", "35%", S35, ("8428065", "center 30%"))
# 28/12 · branco
card("1228-ig-confia", "light", "Cultura de dados", "Confia no número? A reunião muda.", "A reunião muda.", "c-destaque-avaliacao", 330)
foco("1228-li-descobrir", "light", "IA conversacional", "O que você quer descobrir hoje?", "descobrir hoje?", "c-pergunte-input")
# 29/12 · escuro
vidro("1229-ig-35-confiam", "Número da semana", "Só 35% confiam nos dados da empresa.", "35%", S35, ("8428065", "center 30%"))
foco("1229-li-aprendeu-2026", "dark", "Retrospectiva", "O que sua empresa aprendeu em 2026?", "aprendeu em 2026?", "c-mapa", 380)
print(D.render("/home/claude/social-media/posts/2026-12/capas-tema", "v4.html"))
D.FR.clear()
card("0116-caso-vendas", "light", "Caso de uso · Vendas", "Negócios parados no funil.", "parados no funil.", "c-destaque-avaliacao", 330)
card("0117-caso-marketing", "dark", "Caso de uso · Marketing", "Por que o CPL subiu 18%?", "subiu 18%?", "c-90d-resumo", 440)
diagrama("0123-cerebro-receita", "dark", "Posicionamento", "A IA que sabe quanto você faturou.", "quanto você faturou.")
foco("0130-reuniao-pronta", "light", "Rotina", "Segunda, 8h. A pauta já chegou.", "já chegou.", "c-envio-row")
foco("0131-controle-ia", "dark", "Segurança", "Quem perguntou o quê à sua IA?", "o quê", "c-logmcp")
print(D.render("/tmp/jan-v4", "j.html"))
