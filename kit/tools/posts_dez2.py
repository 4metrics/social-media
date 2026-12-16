# 4metrics · posts novos de dezembro (18 a 31/12), no Design System à risca
# claro principal, escuro para variar; uma marca por peça (só o nome no canto); um display por peça
import sys
sys.path.insert(0, "/home/claude/social-media/kit/tools")
from ds4m import *
import ds4m
OUT = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/out/posts-dez2"
V = "v1"

ds4m.CSS += """
.rule{height:1px;background:var(--border);width:100%}
.bar{position:absolute;left:32px;right:32px;bottom:32px;display:flex;justify-content:space-between;align-items:center;padding-top:14px;border-top:1px solid var(--border)}
.ans{display:inline-flex;align-items:center;gap:8px;font-size:14px;line-height:20px;font-weight:600}
.ans b{display:inline-flex;width:28px;height:28px;border-radius:999px;background:var(--brand);color:#05131C;align-items:center;justify-content:center}
.step{position:absolute;bottom:0;border-radius:16px 16px 6px 6px;background:var(--subtle);border:1px solid var(--border);display:flex;align-items:flex-start;justify-content:center;padding-top:14px;font-family:'Plus Jakarta Sans';font-weight:700;font-size:20px;color:var(--muted)}
.kv{display:grid;gap:2px;padding:12px 0;border-top:1px solid var(--border)}
.kv b{font-size:14px} .kv span{font-size:15px;line-height:22px;color:var(--muted)}
"""
ANS = f'<span class="ans"><b>{ico("arrow-down", 16, "#05131C")}</b>Resposta na legenda</span>'
def bar(theme, left): return f'<div class="bar">{left}{logo(theme)}</div>'

# ---------------- 18/12 · Pergunta da semana 01 · claro
P1 = f"2026-12-18-pergunta-01-{V}"
frame(P1, "fe", "light", f'''{badge("Pergunta da semana · 01")}<div class="rule"></div>
<div class="mid" style="gap:20px">{title("Sua meta de 2027 vai nascer de qual número de 2026?", "qual", "display", "light")}
<p class="body muted" style="max-width:400px">Comercial, financeiro e marketing chegam ao planejamento com uma base cada.</p></div>
{bar("light", ANS)}''', None, glow=False, foot=False)

# ---------------- 21/12 · Autodiagnóstico · carrossel 5 · claro
A = f"2026-12-21-autodiagnostico-{V}"
heights = [60, 100, 140, 180]
stairs = "".join(f'<div class="step" style="left:{i*92}px;width:80px;height:{h}px;{"background:#92C549;border-color:#92C549;color:#05131C" if i==3 else ""}">{i+1}</div>' for i, h in enumerate(heights))
frame(A+"-01", "fe", "light", f'''{badge("Autodiagnóstico · 1 minuto")}
<div style="position:relative;height:180px;width:356px;margin-top:12px">{stairs}</div>
<div class="mid" style="gap:12px">{title("Em que nível sua empresa entra em 2027?", "nível", "display", "light")}
<p class="body muted">Da planilha à resposta pronta. Arraste e veja onde você está.</p></div>''', None, glow=False)
def lvl(n, t, d, feat=False):
    return (f'<div class="card {"feat" if feat else ""}" style="display:grid;grid-template-columns:48px 1fr;gap:16px;align-items:center;padding:20px">'
            f'<span style="width:44px;height:44px;border-radius:999px;display:flex;align-items:center;justify-content:center;font-family:\'Plus Jakarta Sans\';font-weight:700;font-size:20px;'
            f'{"background:#92C549;color:#05131C" if feat else "background:var(--subtle);color:var(--ink);border:1px solid var(--border)"}">{n}</span>'
            f'<div style="display:grid;gap:4px"><span class="h2">{t}</span><span class="body muted">{d}</span></div></div>')
frame(A+"-02", "fe", "light", f'''{title("Níveis 1 e 2: o número chega atrasado.", "atrasado", "h1", "light")}
<div class="mid" style="gap:12px">{lvl(1, "Planilha", "Cada área tem o seu número. A reunião discute qual está certo.")}{lvl(2, "Dashboard", "Você vê o mês passado. A queda aparece quando o mês já fechou.")}</div>''', None, glow=False)
frame(A+"-03", "fe", "dark", f'''{title("Níveis 3 e 4: a resposta chega antes.", "antes", "h1", "dark")}
<div class="mid" style="gap:12px">{lvl(3, "Base única", "Métricas oficiais, com regra e fonte, atualizadas todo dia.")}{lvl(4, "Respostas", "A IA avisa o que mudou, por quê e qual é o próximo passo.", True)}</div>''', None)
frame(A+"-04", "fe", "light", f'''{title("A 4metrics leva a sua empresa do 1 ao 4.", "do 1 ao 4", "h1", "light")}
<div class="mid" style="gap:20px">{progress(2)}
{items(["Fundação: CRM, ERP, mídias e planilhas em uma base", "Inteligência: a IA lê os números oficiais todo dia", "Agentes: resposta, alerta e próximo passo na rotina"])}
{metric("Primeiro insight", "Até 14 dias", feat=True)}</div>''', None, glow=False)
frame(A+"-05", "fe", "dark", f'''<div class="mid" style="gap:20px">{title("Em que nível você está?", "nível", "display", "dark")}
<p class="body muted">Comente o número. Ou agende uma conversa e a gente mostra o caminho até o nível 4.</p>{btn("Agende uma conversa")}</div>''', None)

# ---------------- 23/12 · Pergunta da semana 02 · escuro
P2 = f"2026-12-23-pergunta-02-{V}"
card = f'''<div class="card feat" style="display:grid;gap:10px;padding:18px 20px">
<div style="display:flex;justify-content:space-between;align-items:center"><span class="label">Receita de dezembro · número oficial</span>{state("pos","Pronto")}</div>
<div style="display:flex;align-items:baseline;justify-content:space-between"><span class="metric">R$ 1,12 mi</span><span class="small muted">4 de janeiro, 8h</span></div></div>'''
frame(P2, "fe", "dark", f'''{badge("Pergunta da semana · 02")}<div class="rule"></div>
<div class="mid" style="gap:24px">{title("Quantos dias seu time vai levar em janeiro para fechar dezembro?", "dias", "display", "dark")}{card}</div>
{bar("dark", ANS)}''', None, foot=False)

# ---------------- Gargalos e oportunidades · carrossel 5 · escuro (visual do site)
G = f"2026-12-gargalos-oportunidades-{V}"
mini = "".join(f'<div class="card {"feat" if g else ""}" style="display:flex;align-items:center;gap:12px;padding:14px 16px">{state(k,l)}<span class="body" style="font-weight:500">{t}</span></div>'
               for k, l, t, g in (("pos", "Oportunidade", "Clientes novos sobem 23,2%", True), ("warn", "Gargalo", "Margem do Nordeste em 18,9%", False)))
frame(G+"-01", "fe", "dark", f'''{badge("Inteligência")}
{title("Onde a sua receita pode crescer. E onde ela trava.", "crescer", "display", "dark")}
<p class="body muted">A 4metrics lê os números oficiais todo dia e mostra os dois, com o próximo passo.</p>
<div class="mid" style="gap:10px;justify-content:flex-end">{mini}</div>''', None)
reg = [("Sul", 71), ("Sudeste", 64), ("Centro-Oeste", 29), ("Nordeste", 22)]; mx = 80
bars = "".join(f'''<div style="display:grid;grid-template-columns:110px 1fr 40px;gap:12px;align-items:center"><span class="small muted">{r}</span>
<div style="height:26px;border-radius:6px;background:{"#92C549" if v>47 else "#66757F"};width:{v/mx*100}%"></div><span class="metric" style="font-size:18px">{v}</span></div>''' for r, v in reg)
chart = f'''<div class="card feat" style="display:grid;gap:16px;padding:22px">
<div style="display:flex;justify-content:space-between;align-items:center"><span class="h3">Clientes novos · Região</span><span class="small muted">- - média 47</span></div>
<div style="position:relative;display:grid;gap:14px">{bars}
<div style="position:absolute;top:-6px;bottom:-6px;left:calc(122px + (100% - 174px) * {47/mx});border-left:1.5px dashed #9AA7B0"></div></div></div>'''
frame(G+"-02", "fe", "dark", f'''{badge("Oportunidade")}
{title("Clientes novos sobem 23,2% e chegam a 186.", "23,2%", "h1", "dark")}
<p class="body muted">Sul e Sudeste puxam o mês, acima da média de 47 por região. Dá para ver o que funcionou e repetir.</p>
<div class="mid">{chart}</div>''', None)
frame(G+"-03", "fe", "dark", f'''{badge("Gargalo")}
{title("A margem do Nordeste está em atenção há 4 dias.", "há 4 dias", "h1", "dark")}
<div class="mid"><div class="card" style="display:grid;gap:4px;padding:20px 22px">
<div style="display:flex;gap:8px;align-items:center">{state("warn","Atenção")}<span class="small muted">Margem bruta · Região</span></div>
<span class="h2" style="margin-top:10px">Margem do Nordeste em 18,9%, a menor das regiões</span>
<div class="kv" style="margin-top:8px"><b>O que aconteceu</b><span>A região faturou R$ 550 mil com margem 4,5 pontos abaixo da média de 23,4%.</span></div>
<div class="kv"><b>Por quê</b><span>Os pedidos do Portal B2B no Nordeste saíram com desconto acima da tabela.</span></div>
<div class="card insight" style="display:grid;gap:2px;padding:12px 14px;margin-top:6px"><b class="small strong" style="font-weight:600">Próximo passo</b><span class="small">No ERP, limite a 8% o desconto do Portal B2B no Nordeste e confira a margem em 7 dias.</span></div>
</div></div>''', None)
stp = [("Lê os números oficiais todo dia", "Receita, margem, funil e CAC, com a regra de cada métrica."),
       ("Compara e recorta", "Contra o mês e o ano anterior, por região, canal e vendedor."),
       ("Mostra o que importa", "A oportunidade e o gargalo, com o porquê e o próximo passo.")]
frame(G+"-04", "fe", "dark", f'''{badge("Como funciona")}
{title("Ninguém precisa caçar o problema no gráfico.", "caçar", "h1", "dark")}
<div class="mid">{steps([f"<b>{t}</b><br><span class='muted'>{d}</span>" for t, d in stp])}</div>''', None)
frame(G+"-05", "fe", "dark", f'''<div class="mid" style="gap:22px">
{title("Quais são as oportunidades e os gargalos da sua receita?", "oportunidades", "display", "dark")}
<p class="body muted">Em 14 dias, a IA da 4metrics encontra 3 oportunidades de receita na sua empresa. Ou devolvemos o valor.</p>
{btn("Agende uma conversa")}<p class="small muted">Link na bio.</p></div>''', None)

# ---------------- 24/12 · Natal · claro
N = f"2026-12-24-natal-{V}"
frame(N, "fe", "light", f'''{badge("Feliz Natal")}
<div class="mid"><div class="card feat" style="padding:28px;display:grid;gap:14px">
<span class="h2">Querido Papai Noel,</span>
<p class="body" style="margin:0">Em 2026, esperei o relatório do mês doze vezes. Vi três números para a mesma venda.</p>
<p class="body" style="margin:0">Para 2027, só quero um: <span class="mark">o número oficial</span>, todo dia.</p>
<span class="small muted">Assinado: um gestor comercial</span></div>
<div class="card insight" style="padding:16px 20px"><span class="body" style="font-weight:600">Pedido anotado. Primeiro insight em até 14 dias, sem esperar o próximo Natal.</span></div></div>''', None, glow=False)

# ---------------- 31/12 · Ano Novo · escuro
AN = f"2026-12-31-ano-novo-{V}"
frame(AN, "fe", "dark", f'''{badge("Feliz 2027")}
<div class="mid" style="gap:20px">{title("2027: que o primeiro número do ano seja o certo.", "certo", "display", "dark")}
<p class="body muted">Uma base. As mesmas regras. Todo dia. Obrigado por estar com a gente em 2026.</p></div>''', None)

# ---------------- stories: "Post novo no feed" (30 min depois) + enquetes (adesivo à mão)
def feedstory(name, cover, theme):
    frame(name, "st", theme, f'<div class="mid" style="align-items:center"><img src="file://{OUT}/{cover}.png" style="width:440px;border-radius:16px;border:1px solid var(--border)"><span class="h3" style="display:flex;align-items:center;gap:8px">Post novo no feed {ico("arrow-right",20)}</span></div>', None, foot=False)
STORIES = [("2026-12-18-story-pergunta-01", P1, "dark"), ("2026-12-21-story-autodiagnostico", A+"-01", "dark"),
           ("2026-12-23-story-pergunta-02", P2, "light"), ("2026-12-story-gargalos-oportunidades", G+"-01", "light"),
           ("2026-12-24-story-natal", N, "dark"), ("2026-12-31-story-ano-novo", AN, "light")]
def poll(name, q, theme="light"):
    frame(name, "st", theme, f'''<div class="mid" style="gap:24px">{title(q, None, "display", theme)}
<div style="height:260px"></div></div>''', "Enquete")

if __name__ == "__main__":
    render(OUT)
    for n, c, t in STORIES: feedstory(f"{n}-{V}", c, t)
    poll(f"2026-12-18-story-enquete-versoes-{V}", "Quantas versões do faturamento chegam à sua reunião?")
    poll(f"2026-12-21-story-enquete-nivel-{V}", "Em que nível sua empresa está?", "dark")
    print(render(OUT))
