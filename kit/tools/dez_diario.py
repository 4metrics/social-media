# Conteúdo diário de dezembro/2026 da 4metrics (plano aprovado pelo Gabriel em 29/11/2026).
# Só estilos B (editorial claro) e C (foto em tela cheia + interface reta). Nunca card torto. Empresas fictícias.
import sys; sys.path.insert(0, "/home/claude/social-media/kit/tools")
from pd_base import *  # CSS, page, photo, light, notif, logo, at, ic, READING, CHIPS, METRICA, AIROW, FONTES, STEPS3, numcard, P

def ttl(t, size=40, color="#05131C", top=None, bottom=None, left=36, right=36, lh=None):
    pos = (f"top:{top}px" if top is not None else f"bottom:{bottom}px")
    return f'<h1 class="j" style="position:absolute;left:{left}px;right:{right}px;{pos};font-size:{size}px;line-height:{lh or int(size*1.14)}px;color:{color}">{t}</h1>'
def txt(t, top, size=18, color="#4F5B63", weight=400, left=36, right=36):
    return f'<p style="position:absolute;left:{left}px;right:{right}px;top:{top}px;font-size:{size}px;line-height:{int(size*1.45)}px;color:{color};font-weight:{weight}">{t}</p>'
def big(t, top, size=120, dot="#92C549"):
    return f'<p class="j" style="position:absolute;left:36px;right:36px;top:{top}px;font-size:{size}px;line-height:{int(size*0.96)}px;font-weight:800">{t}<span style="color:{dot}">.</span></p>'
def g(t): return f'<span style="color:#92C549">{t}</span>'   # destaque em fundo escuro/foto
def k(t): return f'<span class="k">{t}</span>'              # destaque em fundo claro
def btn(t="Agende uma conversa", dark=True):
    st = "" if dark else "background:#92C549;color:#05131C"
    return f'<span class="btn" style="{st}">{t} {ic("arrow", 18)}</span>'
def lima(): return light("#92C549", glow=False)
def logo_lima(story=False): return f'<img class="logo" src="file://{LOG}/4metrics-logo-sobre-lima.svg" style="height:24px">'
def chip(t, dot="#E8A33D", tag=None, tagc=("#F4F7F5", "#4F5B63"), extra=""):
    tg = f' <span class="tag" style="background:{tagc[0]};color:{tagc[1]}">{tag}</span>' if tag else ""
    return f'<span class="chip" style="align-self:flex-start;{extra}"><span class="dot" style="background:{dot}"></span>{t}{tg}</span>'
def body_col(art, body):
    b = f'<p style="font-size:20px;line-height:29px;color:#1F3A12;font-weight:500">{body}</p>' if body else ""
    return f'<div style="display:flex;flex-direction:column;gap:28px">{art}{b}</div>'
def col(items, gap=12): return f'<div style="display:flex;flex-direction:column;gap:{gap}px">{"".join(items)}</div>'
def ui(inner, pad="20px 22px", extra=""): return f'<div class="ui" style="padding:{pad};{extra}">{inner}</div>'
def badge(t, dark=False):
    c = "background:rgba(255,255,255,.16);color:#fff;border:1px solid rgba(255,255,255,.3)" if dark else "background:#EAF5DD;color:#406500"
    return f'<span style="display:inline-flex;align-items:center;gap:8px;border-radius:999px;padding:7px 14px;font-size:14px;font-weight:600;{c}"><img src="file://{LOG}/4metrics-simbolo{"-negativo" if dark else ""}.svg" style="height:13px" onerror="this.style.display=\'none\'">{t}</span>'
def tagpos(html, top=40): return at(36, top, html)
CTA_FEED = lambda title, sub: (lima() + f'<div style="position:absolute;left:36px;right:36px;top:200px"><h1 class="j" style="font-size:44px;line-height:50px">{title}</h1>'
                               f'<p style="font-size:19px;line-height:28px;margin-top:16px;font-weight:500">{sub}</p><div style="margin-top:26px;display:flex;gap:14px;align-items:center">{btn()}'
                               '<span style="font-size:14px;font-weight:500">link na bio</span></div></div>' + logo_lima())


# ---- stories em fluxo: bloco centralizado entre as zonas seguras (topo 120, base 230)
def stc(items, gap=24, top=130, bottom=240, just="center"):
    return f'<div style="position:absolute;left:36px;right:36px;top:{top}px;bottom:{bottom}px;display:flex;flex-direction:column;justify-content:{just};gap:{gap}px">{"".join(items)}</div>'
def fh(t, size=42, color="#05131C"): return f'<h1 class="j" style="font-size:{size}px;line-height:{int(size*1.14)}px;color:{color}">{t}</h1>'
def fp(t, size=20, color="#05131C", w=500): return f'<p style="font-size:{size}px;line-height:{int(size*1.45)}px;color:{color};font-weight:{w}">{t}</p>'
def fbig(t, size=120, dot="#92C549"): return f'<p class="j" style="font-size:{size}px;line-height:{int(size*0.96)}px;font-weight:800">{t}<span style="color:{dot}">.</span></p>'
def fdiv(html): return f'<div style="align-self:flex-start">{html}</div>'
FADE = "linear-gradient(180deg,rgba(5,19,28,.2) 0%,rgba(5,19,28,.5) 40%,rgba(5,19,28,.95) 100%)"
def st_cta(title, sub=""):
    return lima() + stc([fh(title, 46), fp(sub) if sub else "", fdiv(btn())], 26) + logo_lima()

# ===== 05/12 · stories · enquete (o adesivo de enquete entra à mão no app)
S = "dez05-enquete"
page(S+"-1", "st", photo("3184635", "center", FADE) + stc([fh(f"Quantos números diferentes a sua empresa tem para a {g('mesma métrica?')}", 44, "#fff"), fp("Vote na enquete.", 18, "#C9D2D8")], 18, top=420) + logo(True))
nc = lambda a, v: numcard(a, v, 330).replace('class="glass"', 'class="ui"')
page(S+"-2", "st", light() + stc([fbig("3", 150), fh(f"Três versões da receita do mês. {k('Uma reunião inteira')} para escolher qual vale.", 36), col([nc("Planilha do comercial", "R$ 1,08 mi"), nc("Power BI", "R$ 1,24 mi"), nc("Relatório do ERP", "R$ 980 mil")], 12)]) + logo())
page(S+"-3", "st", st_cta("Na 4metrics, é um número só. Com regra e fonte.", "O mesmo número no painel, no alerta e na sua IA."))

# ===== 06/12 · carrossel · 5 sinais de dado atrasado
C = "dez06-5-sinais"
page(C+"-1", "fe", photo("7433881", "center 30%") + ttl(f"5 sinais de que a sua empresa decide com {g('dado atrasado.')}", 44, "#fff", bottom=76) + logo(True))
def sinal(n, title, body, art, bg="#fff"):
    page(f"{C}-{n+1}", "fe", light(bg) + f'<p class="j" style="position:absolute;left:36px;top:40px;font-size:22px;color:#406500">Sinal {n}</p>' +
         ttl(title, 38, top=80) + at(36, 250, body_col(art, body), right=36) + logo())
cal = ('<div class="ui" style="padding:18px 20px"><p style="font-size:15px;font-weight:600;margin-bottom:12px">Dezembro</p><div style="display:grid;grid-template-columns:repeat(7,1fr);gap:8px">' +
       "".join(f'<div style="height:34px;border-radius:8px;display:flex;align-items:center;justify-content:center;font-size:14px;{"background:#05131C;color:#fff;font-weight:700" if d == 10 else ("background:#F4F7F5;color:#4F5B63" if d < 10 else "color:#9AA4AA")}">{d}</div>' for d in range(1, 22)) +
       '</div><p style="font-size:15px;margin-top:12px;color:#4F5B63">Dia 10: o relatório de novembro fica pronto.</p></div>')
sinal(1, f"O número do mês chega {k('no dia 10.')}", "Até lá, o time decide no escuro. Um terço do mês já passou.", cal)
sinal(2, f"Cada área leva {k('um número')} para a reunião.", "E a reunião discute o número, não a decisão.",
      col([chip("Comercial · R$ 1,08 mi", "#5B8DEF"), chip("Marketing · R$ 1,24 mi", "#E8A33D"), chip("Financeiro · R$ 980 mil", "#C8372D")], 14), "#EAF5DD")
sinal(3, f"Alguém {k('atualiza planilha')} à mão toda segunda.", "Horas de um analista que poderiam ir para a análise.",
      col([f'<div style="display:flex;gap:12px;align-items:center;font-size:20px;font-weight:500"><span style="color:#C8372D">{ic("x", 22)}</span>{t}</div>' for t in
           ("Exportar o CRM", "Baixar a mídia paga", "Colar o ERP na planilha", "Conferir fórmula por fórmula")], 16))
sinal(4, f"O dashboard mostra o que aconteceu. {k('Não diz o que fazer.')}", "",
      ui('<p style="font-size:15px;color:#4F5B63">Receita · novembro</p><p class="j" style="font-size:42px;margin-top:4px">R$ 4,82 mi</p>'
         '<p style="font-size:15px;color:#C8372D;font-weight:600">▼ 3,1% vs. outubro</p><div style="margin-top:16px;border-top:1px dashed #C9D2D8;padding-top:14px;font-size:17px;color:#4F5B63">E agora? Por quê? O que fazer?</div>'), "#EAF5DD")
sinal(5, f"A pergunta nova {k('vira chamado')} na fila.", "Quando a resposta chega, a decisão já passou.",
      ui(f'<div style="display:flex;justify-content:space-between;align-items:center"><span style="font-size:15px;color:#4F5B63">Chamado #214</span><span class="tag" style="background:#FFF3DF;color:#8A5A00">Aguardando · 6 dias</span></div>'
         '<p style="font-size:20px;line-height:28px;font-weight:600;margin-top:10px">"Qual canal trouxe os clientes que mais compram?"</p>'))
page(C+"-7", "fe", CTA_FEED("Com a 4metrics, a resposta chega antes da reunião.", "Número oficial, atualizado todo dia, com o próximo passo."))

# ===== 09/12 · stories · por dentro: a IA lembra
S = "dez09-memoria"
page(S+"-1", "st", photo("3183131", "center", FADE) + stc([fdiv(badge("4metrics por dentro", True)), notif("Margem do Nordeste em 18,9%", "Este ponto aparece há 4 dias. Veja o próximo passo.", w=400)], 16, just="flex-start") +
     stc([fh(f"A IA lembra o que disse ontem. {g('E acompanha até resolver.')}", 44, "#fff")], top=520) + logo(True))
page(S+"-2", "st", light() + stc([fh(f"Mostra {k('há quantos dias')} o ponto aparece.", 42), CHIPS, fp("Se nada mudou, a IA não repete o mesmo alerta. Ela mostra o que é novo.")], 30) + logo())
page(S+"-3", "st", light("#EAF5DD") + stc([fbig("Resolvido", 92, "#406500"), fh("A 4metrics avisa quando o problema some.", 40), fdiv(chip("Sudeste voltou ao ritmo", "#92C549", "Resolvido", ("#92C549", "#05131C")))], 28) + logo())
page(S+"-4", "st", st_cta("Quer ver isso com os dados da sua empresa?"))

# ===== 12/12 · stories · quiz do CAC (o adesivo de quiz entra à mão no app)
S = "dez12-quiz-cac"
opt = lambda l, v, s: ui(f'<div style="display:flex;gap:16px;align-items:center"><span class="j" style="width:48px;height:48px;border-radius:12px;background:#EAF5DD;color:#406500;display:flex;align-items:center;justify-content:center;font-size:24px">{l}</span>'
                         f'<div><p class="j" style="font-size:34px">{v}</p><p style="font-size:16px;color:#4F5B63">{s}</p></div></div>', "18px 22px")
page(S+"-1", "st", photo("5862280", "center", FADE) + stc([fh(f"Quiz: qual CAC {g('está certo?')}", 48, "#fff"), opt("A", "R$ 61", "CRM e mídia, cada um com o seu id"), opt("B", "R$ 94", "CRM, ERP e mídia relacionados"), fp("Vote no quiz.", 18, "#C9D2D8")], 18) + logo(True))
page(S+"-2", "st", light() + stc([fbig("R$ 94", 110), fh(f"É o CAC real. O de R$ 61 parece {k('35% menor')}.", 38), fp("Quando CRM, ERP e mídia não se relacionam, a conta soma leads com pedidos. E o canal caro parece barato.")], 26) + logo())
page(S+"-3", "st", st_cta("Na 4metrics, o CAC tem uma regra oficial.", "Definida com o seu time. Igual no painel e na sua IA."))

# ===== 13/12 · post · Segunda, 8h (C)
page("dez13-segunda-8h", "fe", photo("10041278", "center 20%") +
     at(36, 70, notif("Leitura de segunda pronta · 8h", "Receita 6,9% acima de outubro. A margem caiu. Veja o próximo passo.", w=360)) +
     ttl(f"Segunda, 8h. A análise da semana {g('já chegou.')}", 44, "#fff", bottom=76) + logo(True))

# ===== 16/12 · carrossel · Por trás: como nasce uma métrica oficial
C = "dez16-metrica-oficial"
page(C+"-1", "fe", photo("3183145", "center") + tagpos(badge("Por trás", True), 40) + ttl(f"Como nasce uma {g('métrica oficial.')}", 48, "#fff", bottom=76) + logo(True))
def passo(n, title, art, body="", bg="#fff"):
    page(f"{C}-{n+1}", "fe", light(bg) + f'<p class="j" style="position:absolute;left:36px;top:40px;font-size:22px;color:#406500">Passo {n}</p>' + ttl(title, 38, top=80) + at(36, 250, body_col(art, body), right=36) + logo())
passo(1, f"A gente ouve {k('o seu time.')}", col([chip("Comercial: venda é contrato assinado", "#5B8DEF"), chip("Financeiro: venda é nota faturada", "#C8372D"), chip("Marketing: venda é lead convertido", "#E8A33D")], 14),
      "Cada área conta venda de um jeito. A regra oficial nasce dessa conversa.")
passo(2, f"Escreve a regra {k('uma vez.')}", METRICA, "", "#EAF5DD")
passo(3, f"Verifica {k('antes de publicar.')}", ui(f'<div style="display:flex;justify-content:space-between;align-items:center"><span style="font-size:16px;font-weight:600">Receita líquida · versão 3</span>'
      f'<span class="tag" style="background:#FFF3DF;color:#8A5A00">Em revisão</span></div><p style="font-size:16px;line-height:24px;color:#4F5B63;margin-top:12px">A regra mudou: agora as bonificações saem da conta. O número volta para revisão antes de chegar ao painel.</p>'
      f'<div style="margin-top:14px;display:flex;gap:8px;align-items:center;font-size:15px;color:#406500;font-weight:600">{ic("check", 16)} Versão 2 segue valendo até a aprovação</div>'))
passo(4, f"Usa o mesmo número {k('em todo lugar.')}", col(['<div style="display:flex;gap:10px;flex-wrap:wrap">' + "".join(f'<span class="chip">{t}</span>' for t in ("Painel", "Alerta", "Resumo diário", "Agentes de IA")) + '</div>', AIROW], 18),
      "Pergunte na plataforma ou na IA que o time já usa. A resposta é a mesma.", "#EAF5DD")
page(C+"-6", "fe", CTA_FEED("Você só acessa. A gente constrói o resto.", "Em 14 dias, a IA da 4metrics encontra 3 oportunidades de receita na sua empresa. Ou devolvemos o valor."))

# ===== 19/12 · stories · Por trás
S = "dez19-por-tras"
page(S+"-1", "st", photo("6147023", "center", FADE) + stc([fdiv(badge("Por trás", True))], just="flex-start") + stc([fh(f"Um time de dados trabalhando para você. {g('Sem você contratar.')}", 44, "#fff")], top=520) + logo(True))
page(S+"-2", "st", light("#EAF5DD") + stc([fh(f"A 4metrics conecta, modela e governa. {k('Você decide.')}", 40), STEPS3, FONTES], 26) + logo())
page(S+"-3", "st", lima() + stc([fbig("14 dias", 96, "#fff"), fh("Primeiro insight em até 14 dias.", 40), fdiv(btn())], 26) + logo_lima())

# ===== 20/12 · post · Resultado (C)
tl = ui('<div style="display:flex;justify-content:space-between;font-size:14px;color:#4F5B63;margin-bottom:10px"><span>Dia 2</span><span>Dia 3</span><span>Dia 30</span></div>'
        '<div style="position:relative;height:10px;border-radius:99px;background:#E1E7E4"><div style="position:absolute;left:0;width:9%;height:10px;border-radius:99px;background:#92C549"></div>'
        '<span style="position:absolute;left:2%;top:-5px;width:20px;height:20px;border-radius:99px;background:#C8372D;border:3px solid #fff"></span>'
        '<span style="position:absolute;left:8%;top:-5px;width:20px;height:20px;border-radius:99px;background:#406500;border:3px solid #fff"></span>'
        '<span style="position:absolute;right:0;top:-5px;width:20px;height:20px;border-radius:99px;background:#9AA4AA;border:3px solid #fff"></span></div>'
        '<p style="font-size:15px;line-height:22px;margin-top:14px"><b>Com a 4metrics:</b> a queda aparece no dia 2 e a correção sai no dia 3.<br><span style="color:#4F5B63"><b>Sem:</b> você descobre no relatório do dia 30.</span></p>', "18px 20px")
page("dez20-resultado", "fe", photo("8062306", "center 30%") + at(36, 60, tl, right=96) +
     ttl(f"O problema começou no dia 2. {g('A correção, no dia 3.')}", 42, "#fff", bottom=76) + logo(True))

# ===== 23/12 · stories · 3 perguntas para fechar o ano
S = "dez23-fechar-ano"
page(S+"-1", "st", photo("1181406", "center", FADE) + stc([fh(f"3 perguntas para {g('fechar 2026.')}", 52, "#fff")], top=520) + logo(True))
qn = lambda n: f'<p class="j" style="font-size:28px;color:#406500">{n}</p>'
page(S+"-2", "st", light() + stc([qn("1"), fh(f"Quanto tempo o time leva para saber {k('como fechou o mês?')}", 38), '<div style="height:30px"></div>', qn("2"), fh(f"Quantos números diferentes existem {k('para a mesma receita?')}", 38)], 12) + logo())
page(S+"-3", "st", light("#EAF5DD") + stc([qn("3"), fh(f"A sua IA responde com o {k('número oficial')} da empresa?", 40), fp("Se ela soma dados que não se relacionam, ela só erra mais rápido.")], 16) + logo())
page(S+"-4", "st", st_cta("Alguma resposta incomodou? Vamos conversar.", "Diagnóstico de 30 minutos, sem custo."))

# ===== 25/12 · story · Natal
page("dez25-natal", "st", light("#EAF5DD") + stc([f'<img src="file://{LOG}/4metrics-simbolo.svg" style="height:56px;align-self:flex-start">', fh(f"Feliz {k('Natal.')}", 68),
     fp("Obrigado por cada conversa em 2026. Que as festas tragam descanso e tempo com quem importa."), fp("Equipe 4metrics", 18, "#406500", 600)], 22) + logo())

# ===== 26/12 · stories · caixa de perguntas (o adesivo entra à mão no app)
S = "dez26-pergunte"
page(S+"-1", "st", photo("36712982", "center", FADE) + stc([fh(f"Qual pergunta sobre os seus dados você quer {g('responder em 2027?')}", 44, "#fff"), fp("Mande na caixa de perguntas.", 18, "#C9D2D8")], 16, just="flex-start") + logo(True))
page(S+"-2", "st", light() + stc([fh(f"Perguntas que a 4metrics {k('responde todo dia:')}", 40), col([chip("Como fechou dezembro?", "#92C549"), chip("Onde o funil travou?", "#E8A33D"), chip("Qual canal mais vendeu?", "#5B8DEF"), chip("Por que a margem caiu?", "#C8372D")], 16),
     fp("Na plataforma ou na IA que o time já usa."), AIROW], 26) + logo())

# ===== 27/12 · carrossel · Planeje 2027 com um número só
C = "dez27-planeje-2027"
page(C+"-1", "fe", photo("1181622", "center 30%") + ttl(f"Planeje 2027 com {g('um número só.')}", 48, "#fff", bottom=76) + logo(True))
def p27(n, title, art, body="", bg="#fff"):
    page(f"{C}-{n}", "fe", light(bg) + ttl(title, 40, top=56) + at(36, 230, body_col(art, body), right=36) + logo())
p27(2, f"A meta nasce do {k('número oficial.')}", ui('<div style="display:flex;justify-content:space-between;align-items:center"><span style="font-size:16px;font-weight:600">Receita líquida · 2026</span>'
    f'<span class="tag" style="background:#EAF5DD;color:#406500;display:inline-flex;gap:4px;align-items:center">{ic("check", 14)}Verificada</span></div><p class="j" style="font-size:50px;margin-top:6px">R$ 52,4 mi</p>'
    '<p style="font-size:15px;color:#4F5B63;margin-top:6px">Meta 2027: <b style="color:#05131C">R$ 60 mi</b> (+14,5%)</p>'), "Se cada área parte de um número, a meta já nasce em disputa.")
p27(3, f"Escolha {k('3 métricas')} que mandam.", col([chip("Receita líquida", "#92C549"), chip("Margem bruta", "#5B8DEF"), chip("CAC por canal", "#E8A33D")], 14), "Poucas, com regra clara. O resto explica essas três.", "#EAF5DD")
p27(4, f"Acompanhe {k('todo dia,')} não no fechamento.", READING)
p27(5, f"Deixe a IA avisar quando {k('sair da rota.')}", notif("Receita de janeiro 8% abaixo da meta", "O Sul puxou a queda. Veja o próximo passo.", w=420), "No WhatsApp, no e-mail ou na IA que o time já usa.", "#EAF5DD")
page(C+"-6", "fe", CTA_FEED("Comece 2027 com a base pronta.", "Em 14 dias, a IA da 4metrics encontra 3 oportunidades de receita na sua empresa. Ou devolvemos o valor."))

# ===== 28/12 · post · quando o time confia no número (C)
page("dez28-confia", "fe", photo("2182981", "center 30%") +
     at(36, 60, col([f'<div class="glass" style="padding:12px 16px;display:flex;gap:10px;align-items:center;font-size:16px;font-weight:600"><span style="color:#406500;display:flex">{ic("check", 18)}</span>{t}</div>'
                     for t in ("A reunião discute a ação, não o número", "A decisão sai no mesmo dia", "A IA responde com o número oficial")], 10)) +
     ttl(f"Quando o time confia no número, {g('a reunião muda.')}", 42, "#fff", bottom=76) + logo(True))


# ===== Capas variadas (Gabriel, 29/11: "as capas estão sempre no mesmo estilo")
def repage(name, kind, html):
    for i, x in enumerate(P):
        if f'id="{name}"' in x: P[i] = f'<section class="p {kind}" id="{name}">{html}</section>'; return
    raise SystemExit("capa não encontrada: " + name)
def pimg(pid, pos, css): return f'<div style="position:absolute;{css};background:url(file://{PH}/{pid}.jpg) {pos}/cover"></div>'
RING = "box-shadow:0 0 0 4px #92C549,0 24px 60px rgba(5,19,28,.22)"

# Os 4 formatos de capa do Modo Agêntico, adaptados à MIV da 4metrics (Gabriel, 29/11):
#   F1 foto em cima + texto embaixo · F2 foto inteira com tratamento navy · F3 texto em cima + foto embaixo · F4 foto e texto lado a lado
#   Nos formatos claros, a foto vai em preto e branco, com mais contraste e grão leve; a cor entra pelo verde da marca.
GRAIN = "background-image:url(file:///home/claude/social-media/kit/assets/grain.svg);mix-blend-mode:overlay;opacity:.35"
def bw(pid, pos, css):
    return (f'<div style="position:absolute;{css};overflow:hidden"><div style="position:absolute;inset:0;background:url(file://{PH}/{pid}.jpg) {pos}/cover;filter:grayscale(1) contrast(1.18) brightness(1.02)"></div>'
            f'<div style="position:absolute;inset:0;{GRAIN}"></div></div>')
# F3 · 06/12
repage("dez06-5-sinais-1", "fe", light(glow=False) + ttl(f"5 sinais de que a sua empresa decide com {k('dado atrasado.')}", 44, top=44) +
       bw("7433881", "center 25%", "left:24px;right:24px;top:270px;bottom:76px;border-radius:20px") + logo())
# F4 · 16/12
repage("dez16-metrica-oficial-1", "fe", light("#EAF5DD", glow=False) + bw("3183145", "center", "left:0;top:0;bottom:0;width:236px") +
       f'<div style="position:absolute;left:262px;right:30px;top:0;bottom:70px;display:flex;flex-direction:column;justify-content:center;gap:20px">{fdiv(badge("Por trás"))}'
       f'<h1 class="j" style="font-size:40px;line-height:46px">Como nasce uma {k("métrica oficial.")}</h1>'
       f'<p style="font-size:17px;line-height:25px;color:#1F3A12;font-weight:500">Uma regra, definida com o seu time. O mesmo número em todo lugar.</p>'
       f'{fdiv(chip("Receita líquida", "#92C549", "Verificada", ("#EAF5DD", "#406500")).replace("chip", "chip", 1))}</div>' +
       '<img class="logo" src="file://' + LOG + '/4metrics-logotipo.svg" style="left:262px">')
# F1 · 20/12
repage("dez20-resultado", "fe", light(glow=False) + bw("8062306", "center 30%", "left:24px;right:24px;top:24px;height:300px;border-radius:20px") +
       '<p class="j" style="position:absolute;left:36px;top:350px;font-size:110px;line-height:106px;font-weight:800">Dia 3<span style="color:#92C549">.</span></p>' +
       ttl(f"O problema começou no dia 2. {k('A correção, no dia 3.')}", 34, top=470) + logo())
# F3 · 27/12
repage("dez27-planeje-2027-1", "fe", light("#EAF5DD", glow=False) +
       '<p class="j" style="position:absolute;left:36px;top:30px;font-size:120px;line-height:120px;font-weight:800;letter-spacing:-0.05em">2027<span style="color:#406500">.</span></p>' +
       ttl(f"Planeje o ano com {k('um número só.')}", 38, top=160) + bw("1181622", "center 35%", "left:24px;right:24px;top:300px;bottom:76px;border-radius:20px") + logo())
# F4 espelhado · 28/12
repage("dez28-confia", "fe", light(glow=False) + bw("2182981", "70% 30%", "right:0;top:0;bottom:0;width:236px") +
       f'<div style="position:absolute;left:36px;width:240px;top:0;bottom:70px;display:flex;flex-direction:column;justify-content:center;gap:22px">' +
       f'<h1 class="j" style="font-size:36px;line-height:42px">Quando o time confia no número, {k("a reunião muda.")}</h1>' +
       col([f'<div style="display:flex;gap:10px;align-items:flex-start;font-size:16px;line-height:22px;font-weight:500"><span style="color:#406500;display:flex;margin-top:2px">{ic("check", 18)}</span>{t}</div>' for t in ("Discute a ação, não o número", "Decide no mesmo dia", "A IA usa o número oficial")], 10) + '</div>' + logo())

html = f"<html><head><meta charset='utf-8'><style>{CSS}</style></head><body>{''.join(P)}</body></html>"
open(f"{OUT}/all.html", "w").write(html)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
    pg = b.new_page(viewport={"width": 540, "height": 980}, device_scale_factor=2)
    pg.goto(f"file://{OUT}/all.html"); pg.evaluate("document.fonts.ready"); pg.evaluate(__import__("pd_base").K_JS); pg.wait_for_timeout(1200)
    for s in pg.query_selector_all("section"):
        s.screenshot(path=f"{OUT}/{s.get_attribute('id')}.png")
    b.close()
print("ok", len(P))
