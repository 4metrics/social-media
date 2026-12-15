# Amostras de diagramação inspiradas em Jumpad (foco), Dataqore (vidro sobre foto), Strattum (diagrama) e Nekt (série)
import sys; sys.path.insert(0, "/home/claude/social-media/kit/tools")
exec(open("capas_semana.py").read().split("# 16/12 · branco")[0])
P = "/home/claude/social-media/kit/assets/plataforma-v3/crops"
LG = "/home/claude/site-4metrics/src/assets/logos"
D.CSS += """
.shot{border-radius:16px;overflow:hidden;border:1px solid #E1E7E4;box-shadow:0 30px 70px rgba(5,19,28,.18);background:#fff}
.shot img{display:block;width:100%}
.toplogo{position:absolute;top:40px;right:40px;z-index:3}
.glass{background:rgba(255,255,255,.78);backdrop-filter:blur(14px);border:1px solid rgba(255,255,255,.6);border-radius:18px;padding:22px 24px;color:#05131C}
.node{width:52px;height:52px;border-radius:14px;background:#fff;border:1px solid #E1E7E4;display:flex;align-items:center;justify-content:center;box-shadow:0 6px 18px rgba(5,19,28,.08)}
.node img{width:26px;height:26px}
.hub{background:#05131C;color:#fff;border-radius:16px;padding:14px 16px;display:flex;align-items:center;gap:10px;font-weight:600;font-size:15px}
.chip{display:inline-flex;align-items:center;gap:6px;border-radius:6px;background:#92C549;color:#05131C;font-weight:600;font-size:13px;padding:4px 10px}
"""
def img(f, w, extra=""): return f'<div class="shot" style="width:{w}px;{extra}"><img src="file://{P}/{f}.png"></div>'
def top(b, th): return f'<span class="badge">{b}</span><div class="toplogo">{D.logo(th)}</div>'

# T1 · Foco (Jumpad): muito ar, um elemento real só
frame("T1-foco", "fe", "light", f'''{top("IA conversacional","light")}
<div style="position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:34px;padding:0 40px">
<div style="text-align:center">{title("Pergunte. A resposta vem com o número oficial.", "número oficial.", "h1", "light")}</div>
{img("c-pergunte-input", 470)}
</div>''', foot=False)

# T2 · Vidro sobre foto (Dataqore)
frame("T2-vidro", "fe", "photo", f'''{top("Pergunta da semana","photo")}
<div style="position:absolute;left:40px;right:40px;bottom:40px" class="glass">
{title("Quantos sistemas a sua empresa tem?", "a sua empresa tem?", "h1", "light")}
<div style="margin-top:12px;display:flex;align-items:center;justify-content:space-between"><span class="small" style="color:#4F5B63">CRM, ERP, mídia e planilha. Um número só.</span>{D.logo("light")}</div>
</div>''', photo=("3184339", "center 35%"), foot=False)

# T3 · Diagrama (Strattum / Dataqore): fontes reais → 4metrics → IAs
srcs = ["hubspot-color","meta-color","googleads-color","shopify-color","sap-color","totvs-color"]
AIL = "/home/claude/site-4metrics/public/brand/ai"
ais = ["openai","claude","gemini","copilot"]
row = lambda items, base: '<div style="display:flex;gap:12px;justify-content:center">' + "".join(f'<span class="node"><img src="file://{base}/{s}.svg"></span>' for s in items) + '</div>'
line = '<div style="display:flex;justify-content:center"><i style="display:block;width:2px;height:34px;background:repeating-linear-gradient(#92C549 0 6px,transparent 6px 11px)"></i></div>'
frame("T3-diagrama", "fe", "light", f'''{top("Como funciona","light")}
<div style="margin-top:26px">{title("Seus sistemas, um número, qualquer IA.", "qualquer IA.", "h1", "light")}</div>
<div style="position:absolute;left:40px;right:40px;bottom:46px;display:flex;flex-direction:column;gap:6px">
<span class="label" style="text-align:center">Fontes conectadas</span>{row(srcs, LG)}{line}
<div style="display:flex;justify-content:center"><div class="hub"><img src="file://{D.LOGOS}/4metrics-simbolo-negativo.svg" style="height:22px">Métricas oficiais + contexto do negócio</div></div>{line}
{row(ais, AIL)}<span class="label" style="text-align:center">Via MCP, com o acesso de cada pessoa</span></div>''', foot=False)

# T4 · Card isolado + série (Nekt)
frame("T4-card", "fe", "dark", f'''{top("Leitura da 4metrics","dark")}
<div style="margin-top:24px"><span class="chip">Passo 2 de 5</span></div>
<div style="margin-top:14px">{title("Onde a receita trava, com o próximo passo.", "trava,", "h1", "dark")}</div>
<div style="position:absolute;left:0;right:0;bottom:-30px;display:flex;justify-content:center">{img("c-destaque-avaliacao", 330)}</div>''', foot=False)
print(D.render("/home/claude/out/amostra-ref", "r.html"))
