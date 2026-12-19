# Editoria "Ano agêntico" (owner 2026-12-19): do insight à ação. O agente de IA executa via MCP, com aprovação;
# a 4metrics encontra, dá o próximo passo e mede no placar. Nunca dizer que a 4metrics mexe sozinha nas ferramentas.
import sys; sys.path.insert(0, "/home/claude/social-media/kit/tools")
exec(open("/home/claude/social-media/kit/tools/company_brain.py").read().split("# ---------- posts avulsos")[0])
L = "/home/claude/site-4metrics/src/assets/logos/"
AI = "/home/claude/site-4metrics/public/brand/ai/"
D.CSS += """
.w{background:#fff;color:#05131C;border-radius:16px;padding:16px 18px;box-shadow:0 24px 50px rgba(5,19,28,.22)}
.w .k{font-size:12px;font-weight:600;color:#4F5B63;display:flex;align-items:center;gap:8px}
.w .t{font-family:'Plus Jakarta Sans';font-weight:600;font-size:18px;line-height:24px;letter-spacing:-0.02em;margin-top:4px}
.w .s{font-size:13px;line-height:19px;color:#4F5B63;margin-top:4px}
.time{font-family:'Plus Jakarta Sans';font-weight:600;font-size:13px;color:#406500;background:#EAF5DD;border-radius:999px;padding:2px 9px}
.dark .time,.photo .time{color:#05131C;background:#92C549}
.chip{display:inline-flex;align-items:center;gap:6px;border-radius:999px;padding:4px 10px;font-size:12px;font-weight:600}
.c-ok{background:#EAF5DD;color:#406500}.c-7{background:#FFF4D6;color:#7A5200}.c-pt{background:#E8EEF7;color:#24456F}
.arrow{display:flex;align-items:center;gap:10px;font-family:'Plus Jakarta Sans';font-weight:600;font-size:15px}
.arrow i{display:block;height:2px;flex:1;background:#92C549;position:relative}
.arrow i::after{content:"";position:absolute;right:-1px;top:-5px;border:6px solid transparent;border-left:9px solid #92C549;border-right:0}
.lg{width:22px;height:22px}
.big{font-family:'Plus Jakarta Sans';font-weight:600;letter-spacing:-0.05em;line-height:.9}
.yr{font-family:'Plus Jakarta Sans';font-weight:600;font-size:170px;line-height:150px;letter-spacing:-0.06em;color:#92C549}
.num{font-family:'Plus Jakarta Sans';font-weight:600;font-size:14px;color:var(--strong)}
"""
def img(p, cls="lg"): return f'<img class="{cls}" src="file://{p}">'
def ais(dark=False): return "".join(f'<img class="lg" src="file://{AI+f}"{" style=\"filter:invert(1)\"" if (dark and f=="openai.svg") else ""}>' for f in ("openai.svg", "claude.svg", "gemini.svg", "copilot.svg"))
def motif(th, a="insight", b="ação"): return f'<div class="arrow" style="color:var(--fg,inherit)"><span>{a}</span><i></i><span class="strong">{b}</span></div>'
def wcard(k, t, s="", extra=""): return f'<div class="w"><div class="k">{k}</div><div class="t">{t}</div>{f"<div class=s>{s}</div>" if s else ""}{extra}</div>'

# A · 03/01 · foto escura
frame("ea-0103-relatorio", "fe", "photo", f'''{top("Ano agêntico", "photo")}{head("Relatório não aumenta receita. Ação aumenta.", "Ação aumenta.", "dark")}
<div style="position:absolute;left:32px;right:32px;bottom:32px;display:flex;flex-direction:column;gap:10px">
{wcard('<span class="time">Antes</span> Fim do mês', "O relatório mostra a queda.", "E a reunião discute o porquê.")}
{wcard('<span class="time">Agora</span> No dia em que começa', "O próximo passo já está pronto para executar.", "O seu agente aplica, com a sua aprovação.")}
</div>''', photo=("8428065", "center 30%"), foot=False)

# B · 06/01 · claro
frame("ea-0106-numero-oficial", "fe", "light", f'''{top("Ano agêntico", "light")}{head("Agente sem número oficial erra mais rápido.", "erra mais rápido.", "light", "Antes de executar, o agente precisa saber qual número vale.")}
<div style="flex:1;display:flex;flex-direction:column;justify-content:center;gap:12px">
<div class="card" style="padding:18px"><span class="label">Sem número oficial</span><p class="small" style="margin-top:6px">Cada sistema mostra um CAC. O agente escolhe um e move a verba na campanha errada.</p></div>
<div class="card feat" style="padding:18px"><span class="label strong">Com a 4metrics</span><p class="small" style="margin-top:6px">Uma regra para cada métrica. O agente lê o número oficial, propõe o passo com o limite e você aprova.</p>
<div style="display:flex;gap:8px;margin-top:12px;align-items:center">{ais()}<span class="label">via MCP</span></div></div>
</div>''', foot=False)

# C · 09/01 · escuro editorial
frame("ea-0109-ano-do-agente", "fe", "dark", f'''{top("Ano agêntico", "dark")}
<div style="flex:1;display:flex;flex-direction:column;justify-content:center;gap:16px">
<div class="yr">2027</div>
{title("Não é o ano da IA. É o ano do agente.", "É o ano do agente.", "display", "dark")}
<p class="sub" style="font-size:17px;line-height:26px">O cliente não quer mais insight. Quer o resultado. A 4metrics encontra o próximo passo e o seu agente executa.</p>
<div style="display:flex;gap:10px;align-items:center">{ais(True)}<span class="label">via MCP, com a sua aprovação</span></div>
</div>''', foot=False)

# D · 20/01 · foto clara com cards
frame("ea-0120-quem-faz", "fe", "photo", f'''{top("Ano agêntico", "photo")}{head("Seu dashboard mostra. Quem faz?", "Quem faz?", "dark")}
<div style="position:absolute;left:32px;right:32px;bottom:32px;display:flex;flex-direction:column;gap:10px">
{wcard("Segunda, 8h · Painel", "O CPL subiu.", "E ali o painel para.")}
{wcard('Com a 4metrics', "O próximo passo vai para o seu agente.", "Ele aplica na campanha, com a sua aprovação. O placar mede o efeito.", f'<div style="display:flex;gap:8px;margin-top:10px">{img(L+"meta-color.svg")}{img(L+"googleads-color.svg")}{ais()}</div>')}
</div>''', photo=("2182982", "center 35%"), foot=False)

# E · 26/01 · foto escura, cena de vendas
frame("ea-0126-cena-crm", "fe", "photo", f'''{top("Cenas do ano agêntico", "photo")}{head("41 propostas paradas. Às 8h05, as tarefas já estão no CRM.", "as tarefas já estão no CRM.", "dark")}
<div style="position:absolute;left:32px;right:32px;bottom:32px;display:flex;flex-direction:column;gap:8px">
{wcard('<span class="time">8h00</span> A 4metrics encontra', "41 propostas sem contato há mais de 7 dias.")}
{wcard('<span class="time">8h05</span> O agente prepara', "Uma tarefa de follow-up para cada uma, no CRM.", "", f'<div style="display:flex;gap:8px;margin-top:8px">{img(L+"hubspot-color.svg")}{img(L+"rdstation.svg")}</div>')}
{wcard('<span class="time">8h06</span> Você aprova', "E o time liga primeiro para as de maior valor.")}
</div>''', photo=("8867431", "center 30%"), foot=False)

# F · 02/02 · claro, selos de risco
frame("ea-0202-selos", "fe", "light", f'''{top("Ano agêntico", "light")}{head("Seu agente não sai mudando tudo.", "não sai mudando tudo.", "light", "Cada próximo passo da 4metrics vem com o risco e o limite.")}
<div style="flex:1;display:flex;flex-direction:column;justify-content:center;gap:10px">
<div class="card" style="padding:16px 18px"><span class="chip c-ok">Aplicar já</span><p class="small" style="margin-top:8px">Boa prática, risco baixo. O agente aplica depois do seu ok.</p></div>
<div class="card" style="padding:16px 18px"><span class="chip c-7">Testar 7 dias</span><p class="small" style="margin-top:8px">Muda com prazo. Em 7 dias, o placar diz se valeu.</p></div>
<div class="card" style="padding:16px 18px"><span class="chip c-pt">Testar em parte da verba</span><p class="small" style="margin-top:8px">Risco alto: começa em uma campanha ou unidade antes de ampliar.</p></div>
</div>''', foot=False)

# G · 14/02 · carrossel "Do insight à ação"
frame("ea-0214-c1", "fe", "dark", f'''{top("Carrossel", "dark")}
<div style="flex:1;display:flex;flex-direction:column;justify-content:center;gap:18px">
{title("Do insight à ação, em 4 passos.", "em 4 passos.", "display", "dark")}
<p class="sub" style="font-size:17px;line-height:26px">Como a 4metrics leva o próximo passo até a execução.</p>
{motif("dark")}</div><span class="label" style="position:absolute;right:32px;bottom:34px">Arraste para o lado →</span>''', foot=False)
steps = [
 ("Encontra", "A 4metrics encontra.", "encontra.", "Todo dia, a IA lê os números oficiais e acha o gargalo ou a oportunidade de receita.", pic("spot-2", 330)),
 ("Próximo passo", "O próximo passo vem pronto.", "vem pronto.", "Onde fazer, o que mudar, o limite e o risco.", '<div class="card" style="padding:20px;width:430px"><span class="chip c-ok">Aplicar já</span><p class="small" style="margin-top:10px;font-size:15px;line-height:22px"><b>Próximo passo:</b> no RD Station CRM, listar os negócios em Avaliação agendada há mais de 3 dias e criar uma tarefa de confirmação para cada um.</p></div>'),
 ("Executa", "Você aprova. O agente executa.", "O agente executa.", "O seu agente de IA aplica na ferramenta, via MCP. Ou o seu time age, se você preferir.", f'<div class="card feat" style="padding:18px;width:400px;display:flex;flex-direction:column;gap:12px"><div style="display:flex;gap:8px;align-items:center">{ais()}<span class="label">via MCP</span></div><div class="arrow"><span>agente</span><i></i><span class="strong">ferramenta</span></div><div style="display:flex;gap:8px">{img(L+"rdstation.svg")}{img(L+"hubspot-color.svg")}{img(L+"googleads-color.svg")}{img(L+"meta-color.svg")}</div></div>'),
 ("Mede", "O placar mede.", "mede.", "Executado, parcial ou descartado. E o efeito aparece no número oficial, antes e depois.", '<div class="card" style="padding:18px;width:400px;display:flex;flex-direction:column;gap:8px"><div style="display:flex;justify-content:space-between"><span class="small"><b>Placar de decisões</b></span><span class="chip c-ok">Executado</span></div><p class="small" style="color:var(--muted)">Antes e depois na métrica oficial. Com base pequena, o placar avisa que ainda não dá para concluir.</p></div>'),
]
for i, (n, t, kw, sub, inner) in enumerate(steps, 2):
    frame(f"ea-0214-c{i}", "fe", "light", f'''{top(n, "light")}{head(t, kw, "light", sub)}
<div style="flex:1;display:flex;align-items:center;justify-content:center">{inner}</div>''', foot=False)
frame("ea-0214-c6", "fe", "dark", f'''{top("4metrics", "dark")}
<div style="flex:1;display:flex;flex-direction:column;justify-content:center;gap:20px">
{title("No onboarding, a conexão MCP já vem pronta.", "já vem pronta.", "display", "dark")}
<p class="sub" style="font-size:17px;line-height:26px">Contexto do negócio, métricas oficiais e o MCP nas suas ferramentas. Para os seus agentes executarem ou o seu time agir.</p>
{D.btn()}<span class="label">Link na bio</span></div>''', foot=False)

# H · 21/02 · carrossel "Cena: mídia paga"
frame("ea-0221-c1", "fe", "photo", f'''{top("Cenas do ano agêntico", "photo")}
<div style="position:absolute;left:32px;right:32px;bottom:40px;display:flex;flex-direction:column;gap:14px">
{title("Uma terça-feira em 2027, na mídia paga.", "na mídia paga.", "display", "dark")}
<span class="label" style="color:#fff">Arraste para o lado →</span></div>''', photo=("6802042", "center"), foot=False)
scene = [
 ("7h00", "A 4metrics encontra.", "encontra.", "A campanha de Pesquisa está trazendo conversões mais baratas.", pic("spot-1", 330)),
 ("7h05", "O próximo passo chega.", "chega.", "Pelo WhatsApp e na IA que o time usa.", f'<div class="card" style="padding:18px;width:400px"><div style="display:flex;gap:8px;align-items:center;margin-bottom:10px">{img(L+"whatsapp-color.svg")}<span class="label">4metrics</span></div><span class="chip c-7">Testar 7 dias</span><p class="small" style="margin-top:10px">No Google Ads, aumentar em até 20% o orçamento da campanha e conferir no CRM se os agendamentos acompanham.</p></div>'),
 ("7h06", "Você aprova. O agente aplica.", "O agente aplica.", "O agente de IA faz a mudança no Google Ads, via MCP.", f'<div class="card feat" style="padding:18px;width:400px;display:flex;flex-direction:column;gap:12px"><div style="display:flex;gap:8px;align-items:center">{ais()}</div><div class="arrow"><span>aprovado</span><i></i><span class="strong">aplicado</span></div><div style="display:flex;gap:8px;align-items:center">{img(L+"googleads-color.svg")}<span class="small">Orçamento atualizado, dentro do limite.</span></div></div>'),
 ("7 dias depois", "O placar responde.", "responde.", "Valeu ou não valeu, no número oficial. E a próxima leitura já parte disso.", '<div class="card" style="padding:18px;width:400px;display:flex;flex-direction:column;gap:8px"><div style="display:flex;justify-content:space-between"><span class="small"><b>Placar de decisões</b></span><span class="chip c-ok">Executado</span></div><p class="small" style="color:var(--muted)">Custo por conversão e agendamentos, antes e depois.</p></div>'),
]
for i, (h, t, kw, sub, inner) in enumerate(scene, 2):
    frame(f"ea-0221-c{i}", "fe", "light", f'''{top(h, "light")}{head(t, kw, "light", sub)}
<div style="flex:1;display:flex;align-items:center;justify-content:center">{inner}</div>''', foot=False)
frame("ea-0221-c6", "fe", "dark", f'''{top("4metrics", "dark")}
<div style="flex:1;display:flex;flex-direction:column;justify-content:center;gap:20px">
{title("Ninguém montou relatório. A receita andou.", "A receita andou.", "display", "dark")}
<p class="sub" style="font-size:17px;line-height:26px">É isso que a 4metrics entrega em 2027: o próximo passo executado para você.</p>
{D.btn()}<span class="label">Link na bio</span></div>''', foot=False)

# I · 28/02 · carrossel "3 coisas antes de deixar um agente mexer na verba"
frame("ea-0228-c1", "fe", "dark", f'''{top("Carrossel", "dark")}
<div style="flex:1;display:flex;flex-direction:column;justify-content:center;gap:18px">
{title("3 coisas antes de deixar um agente mexer na sua verba.", "mexer na sua verba.", "display", "dark")}
<div style="display:flex;gap:10px;align-items:center">{img(L+"meta-color.svg")}{img(L+"googleads-color.svg")}{ais(True)}</div>
</div><span class="label" style="position:absolute;right:32px;bottom:34px">Arraste para o lado →</span>''', foot=False)
three = [
 ("Número oficial", "Um número oficial.", "oficial.", "CAC, ROAS e custo por conversão com uma regra só. Senão, o agente otimiza o número errado.", pic("semantica", 420)),
 ("Limite", "Um limite claro.", "claro.", "Quanto mudar e por quanto tempo. Até 20% da verba, por 7 dias, por exemplo.", '<div style="display:flex;flex-direction:column;gap:10px;width:400px"><div class="card" style="padding:14px 16px"><span class="chip c-ok">Aplicar já</span></div><div class="card" style="padding:14px 16px"><span class="chip c-7">Testar 7 dias</span></div><div class="card" style="padding:14px 16px"><span class="chip c-pt">Testar em parte da verba</span></div></div>'),
 ("Aprovação", "Aprovação e placar.", "placar.", "Você aprova antes. O placar mede depois. Cada consulta da IA fica registrada.", '<div class="card feat" style="padding:18px;width:400px;display:flex;flex-direction:column;gap:10px"><div class="arrow"><span>você aprova</span><i></i><span class="strong">o placar mede</span></div><p class="small" style="color:var(--muted)">O MCP fica desligado até o administrador ligar.</p></div>'),
]
for i, (n, t, kw, sub, inner) in enumerate(three, 2):
    frame(f"ea-0228-c{i}", "fe", "light", f'''{top(n, "light")}{head(t, kw, "light", sub)}
<div style="flex:1;display:flex;align-items:center;justify-content:center">{inner}</div>''', foot=False)
frame("ea-0228-c5", "fe", "dark", f'''{top("4metrics", "dark")}
<div style="flex:1;display:flex;flex-direction:column;justify-content:center;gap:20px">
{title("A 4metrics entrega os três. Já no onboarding.", "Já no onboarding.", "display", "dark")}
<p class="sub" style="font-size:17px;line-height:26px">Métricas oficiais, limites em cada próximo passo e a conexão MCP pronta nas suas ferramentas.</p>
{D.btn()}<span class="label">Link na bio</span></div>''', foot=False)

print(render("/home/claude/out/editoria", "ea.html"))
