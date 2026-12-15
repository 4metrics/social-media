# 4metrics · séries novas (referências: Nekt, Strattum, ROQT, Dataqore), adaptadas ao MIV e aos diferenciais da 4metrics.
# Número da semana (dado real + fonte), O que é… (glossário), Notícia + recado, Quem somos. CTA: Agende uma conversa.
import sys
sys.path.insert(0, "/home/claude/social-media/kit/tools")
import ds4m as D
from ds4m import frame, title, btn, ico

L = "/home/claude/site-4metrics/src/assets/logos"; AI = "/home/claude/site-4metrics/public/brand/ai"
D.LUCIDE.update({
 "x": '<path d="M18 6 6 18"/><path d="m6 6 12 12"/>',
 "trending-down": '<polyline points="22 17 13.5 8.5 8.5 13.5 2 7"/><polyline points="16 17 22 17 22 11"/>',
 "trending-up": '<polyline points="22 7 13.5 15.5 8.5 10.5 2 17"/><polyline points="16 7 22 7 22 13"/>',
})
D.CSS += """
.f .badge{border-radius:6px;background:#05131C;color:#fff;border:none;padding:4px 10px;font-weight:500}
.photo .badge{background:#05131C;color:#fff}
.photo .card{background:#fff;color:#05131C;border-color:#E1E7E4} .photo .card .muted,.photo .card .label{color:#4F5B63} .photo .card .strong{color:#406500}
.lima-block{background:#92C549;color:#05131C;border-radius:14px;padding:16px 18px}
.gnum{font-family:'Plus Jakarta Sans',sans-serif;font-weight:800;font-size:150px;line-height:132px;letter-spacing:-0.06em;margin:0;color:#05131C}
.gnum .g{color:#92C549}
.src{font-size:12px;line-height:16px;color:#4F5B63}
.row{display:flex;align-items:center;gap:10px}
.ai img{width:24px;height:24px}
.ser{display:flex;justify-content:space-between;align-items:center}
.ser .n{font-family:'Plus Jakarta Sans',sans-serif;font-weight:700;font-size:13px;color:#406500}
"""
def ai_row(): return '<div class="row ai" style="gap:10px">' + "".join(f'<img src="file://{AI}/{f}">' for f in ("openai.svg","claude.svg","gemini.svg","copilot.svg")) + '</div>'
def cta(t):
    return f'''<div class="mid" style="gap:18px">{title(t, "", "h1")}
<p class="body" style="color:#1F3A12">Em 14 dias, a 4metrics encontra 3 oportunidades de receita na sua empresa. Ou devolvemos o valor.</p>
<div>{btn()}</div></div>'''

# ---------- Número da semana (layout fixo, um post por semana)
NUM = [
 ("01", "75", "%", "das empresas não bateram a meta de vendas em 2025.", "Panoramas RD Station 2026",
  "Meta perdida raramente é falta de esforço. É descobrir tarde onde o funil travou. A 4metrics avisa no dia em que trava."),
 ("02", "60", "%", "das empresas apontam dados inconsistentes entre marketing e vendas como a maior barreira.", "Pesquisa RevOps Brasil 2026, 8D Hubify e Dialetto",
  "Uma regra por métrica, igual para todas as áreas. É assim que a 4metrics cria o número oficial."),
 ("03", "36", "%", "dos profissionais de Customer Success não acompanham o NRR.", "Customer Report Brasil 2026",
  "Sem NRR, a renovação vira surpresa. A 4metrics mostra as contas em risco e as contas prontas para expandir."),
]
for n, big, suf, txt, src, take in NUM:
    frame(f"numero-{n}", "fe", "light", f'''<div class="ser"><span class="badge">Número da semana</span><span class="n">#{n}</span></div>
<div class="mid" style="gap:14px">
<p class="gnum">{big}<span class="g">{suf}</span></p>
<p class="h2">{txt}</p>
<p class="src">Fonte: {src}</p>
<div class="lima-block"><p class="small" style="font-weight:600">{take}</p></div>
</div>''')

# ---------- O que é… (carrosséis de 4 slides)
def oq(slug, cover_q, photo, s2, s3, cta_t):
    frame(f"oque-{slug}-1", "fe", "photo", f'''<span class="badge">O que é…</span>
<div class="mid" style="justify-content:flex-end">{title(cover_q, cover_q.split()[-1], "display", "photo")}</div>''', photo=photo)
    frame(f"oque-{slug}-2", "fe", "light", s2)
    frame(f"oque-{slug}-3", "fe", "light", s3)
    frame(f"oque-{slug}-4", "fe", "lima", cta(cta_t))

oq("metrica-oficial", "O que é uma métrica oficial?", ("669615", "center 40%"),
 f'''<div class="mid" style="gap:16px">{title("Um número com nome, regra, fonte e versão. Igual para todas as áreas.", "Igual para todas as áreas.", "h1")}
<div class="card feat" style="padding:16px 18px;display:grid;gap:8px">
<div class="ser"><span class="label">Métrica oficial</span><span class="badge" style="background:#EAF5DD;color:#406500">v1 · verificada</span></div>
<p class="h2">Receita líquida</p><p class="small muted">Valor faturado menos devoluções e impostos. Fonte: ERP. Data: faturamento.</p></div></div>''',
 f'''<div class="mid" style="gap:14px">{title("Por que ela importa?", "importa?", "h1")}
<div class="card" style="padding:14px 16px;display:grid;gap:6px;border-color:rgba(200,55,45,.3)"><span class="label" style="color:#C8372D">Sem métrica oficial</span><p class="small">A reunião discute qual número está certo. A IA escolhe um. A decisão fica para depois.</p></div>
<div class="card feat" style="padding:14px 16px;display:grid;gap:6px"><span class="label strong">Com métrica oficial</span><p class="small">O mesmo número no painel, no alerta, no resumo diário e na IA do seu time. A reunião discute a ação.</p></div></div>''',
 "Na 4metrics, o Forward Data Engineer escreve cada regra com o seu time.")

oq("contexto", "O que é contexto do negócio?", ("3184292", "center 40%"),
 f'''<div class="mid" style="gap:16px">{title("Tudo o que a IA precisa saber e que não está na tabela.", "não está na tabela.", "h1")}
<div style="display:flex;flex-wrap:wrap;gap:8px">''' + "".join(f'<span class="card" style="padding:8px 12px;font-size:14px;font-weight:500;border-radius:10px">{x}</span>' for x in ("Meta do trimestre","O que conta como venda","Sazonalidade","Política de desconto","Lead qualificado","Etapas do funil")) + '''</div></div>''',
 f'''<div class="mid" style="gap:12px"><p class="label">Pergunta: “Por que as vendas caíram em dezembro?”</p>
<div class="card" style="padding:14px 16px;display:grid;gap:6px;border-color:rgba(200,55,45,.3)"><span class="label" style="color:#C8372D">IA sem contexto</span><p class="small">“As vendas caíram em dezembro.”</p></div>
<div class="card feat" style="padding:14px 16px;display:grid;gap:6px"><span class="label strong">IA com contexto do negócio</span><p class="small">“Dezembro teve menos dias úteis, e a meta já previa a queda. O que preocupa é a etapa de proposta, que ficou abaixo da meta.”</p></div>
<p class="small muted">Contexto do negócio + métricas oficiais. Sem os dois, qualquer IA chuta a causa.</p></div>''',
 "Na 4metrics, o contexto do seu negócio fica registrado e cada leitura da IA usa ele.")

oq("mcp", "O que é MCP?", ("1181467", "center 40%"),
 f'''<div class="mid" style="gap:16px">{title("Model Context Protocol: o padrão que deixa a sua IA consultar outros sistemas.", "consultar outros sistemas.", "h1")}
{ai_row()}
<p class="body muted">É assim que o ChatGPT, o Claude, o Gemini e o Copilot conversam com as ferramentas da empresa.</p></div>''',
 f'''<div class="mid" style="gap:14px">{title("Com a 4metrics via MCP, a sua IA responde com o número oficial.", "número oficial.", "h1")}
<div class="card" style="padding:14px 16px;display:grid;gap:10px">
<div class="row"><span class="strong" style="display:flex">{ico("check",18)}</span><span class="small" style="font-weight:500">A mesma regra do painel e dos alertas</span></div>
<div class="row"><span class="strong" style="display:flex">{ico("check",18)}</span><span class="small" style="font-weight:500">Só o que cada pessoa pode ver</span></div>
<div class="row"><span class="strong" style="display:flex">{ico("check",18)}</span><span class="small" style="font-weight:500">Com o próximo passo e o risco</span></div>
</div>{ai_row()}</div>''',
 "Quer a IA do seu time respondendo com o número oficial?")

# ---------- Notícia + recado (DXi 2026, Insi e FDC, AI Day no Instituto Caldeira)
frame("noticia-dxi", "fe", "photo", f'''<span class="badge">Notícia + recado</span>
<div class="card" style="padding:14px 16px;display:grid;gap:6px;margin-top:6px">
<span class="label">Recado para a sua empresa</span>
<p class="small" style="font-weight:600">Agente sem número oficial e sem regra de acesso decide no escuro.</p></div>
<div class="mid" style="justify-content:flex-end;gap:10px">{title("67% das empresas já têm agentes de IA. Só 20% têm controle sobre eles.", "Só 20% têm controle", "h1", "photo")}
<p class="src" style="color:#C9D2D8">Fonte: Digital Transformation Index (DXi) 2026, Insi e Fundação Dom Cabral. Dados preliminares, AI Day no Instituto Caldeira, 01/12/2026.</p></div>''', photo=("6804068", "center 40%"))

# ---------- Quem somos (bastidores e prova)
frame("quem-1", "fe", "photo", f'''<span class="badge">Quem somos</span>
<div class="mid" style="justify-content:flex-end">{title("Prazer, somos a 4metrics.", "4metrics.", "display", "photo")}</div>''', photo=("3182812", "center 35%"))
frame("quem-2", "fe", "light", f'''<div class="mid" style="gap:16px">{title("Revenue Intelligence: a IA que mostra onde a sua receita trava e onde ela pode crescer.", "onde ela pode crescer.", "h1")}
<div class="card" style="padding:14px 16px;display:grid;gap:10px;border-color:rgba(200,55,45,.3)"><span class="row small" style="font-weight:600">{ico("trending-down",18,"#C8372D")} Onde a receita trava</span></div>
<div class="card feat" style="padding:14px 16px"><span class="row small" style="font-weight:600">{ico("trending-up",18,"#406500")} Onde ela pode crescer</span></div>
<p class="small muted">Com contexto do negócio, números oficiais e o próximo passo em cada resposta.</p></div>''')
frame("quem-3", "fe", "light", f'''<div class="mid" style="gap:14px">{title("Como a gente trabalha: o método F.I.A.", "F.I.A.", "h1")}
''' + "".join(f'<div class="card" style="padding:14px 16px;display:grid;gap:4px"><p class="h2" style="font-size:20px;line-height:26px"><span class="strong">{l}</span> · {t}</p><p class="small muted">{d}</p></div>' for l, t, d in (("F","Fundação","Conecta os sistemas e cria as métricas oficiais."),("I","Inteligência","Contexto do negócio e leitura com IA todo dia."),("A","Agentes","O próximo passo para o seu time ou os seus agentes de IA."))) + '</div>')
frame("quem-4", "fe", "photo", f'''<div class="card" style="padding:14px 16px;display:grid;gap:6px">
<span class="label">Forward Data Engineers</span><p class="small" style="font-weight:600">Engenheiros de dados ao lado do seu time, do primeiro dia em diante.</p></div>
<div class="mid" style="justify-content:flex-end">{title("Você só acessa. A gente constrói o resto.", "A gente constrói o resto.", "h1", "photo")}</div>''', photo=("7988079", "center 40%"))
frame("quem-5", "fe", "light", f'''<div class="mid" style="gap:14px">{title("De Porto Alegre, no Instituto Caldeira.", "Instituto Caldeira.", "h1")}
<div class="card" style="padding:14px 16px;display:grid;gap:10px">
<div class="row"><span class="strong" style="display:flex">{ico("check",18)}</span><span class="small" style="font-weight:500">Nuvem no Brasil e conformidade com a LGPD</span></div>
<div class="row"><span class="strong" style="display:flex">{ico("check",18)}</span><span class="small" style="font-weight:500">Mais de 50 fontes de dados</span></div>
<div class="row"><span class="strong" style="display:flex">{ico("check",18)}</span><span class="small" style="font-weight:500">Na IA que o seu time já usa, via MCP</span></div>
</div>{ai_row()}</div>''')
frame("quem-6", "fe", "lima", cta("Quer conhecer a 4metrics?"))

# ---------- Capas de destaque do Instagram (1080x1920, ícone no centro do círculo)
D.CSS += ".hl{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:28px} .hl .c{width:300px;height:300px;border-radius:999px;background:#92C549;display:flex;align-items:center;justify-content:center;color:#05131C} .hl .c svg{width:140px;height:140px;stroke-width:1.6}"
D.LUCIDE.update({
 "grid": '<rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><rect x="14" y="14" width="7" height="7" rx="1"/>',
 "workflow": '<rect x="3" y="3" width="8" height="8" rx="2"/><path d="M7 11v4a2 2 0 0 0 2 2h4"/><rect x="13" y="13" width="8" height="8" rx="2"/>',
 "user-cog": '<circle cx="10" cy="7" r="4"/><path d="M10.3 15H7a4 4 0 0 0-4 4v2"/><circle cx="18" cy="18" r="3"/><path d="M18 13.5v1.5M18 21v1.5M22.5 18H21M15 18h-1.5"/>',
 "calendar": '<rect x="3" y="4" width="18" height="18" rx="2"/><path d="M16 2v4M8 2v4M3 10h18"/>',
})
for slug, ic in (("casos-de-uso","grid"),("como-funciona","workflow"),("fde","user-cog"),("eventos","calendar"),("seguranca","shield-check")):
    frame(f"destaque-{slug}", "st", "dark", f'<div class="mid hl"><div class="c">{ico(ic,140)}</div></div>', glow=False, foot=False)

if __name__ == "__main__":
    print(D.render("/home/claude/out/serie-jan"))
