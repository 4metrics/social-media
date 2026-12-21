import sys; sys.path.insert(0, "/home/claude/social-media/kit/tools")
from v5 import *

OUT = "/home/claude/social-media/posts/v5/2026-12-22a28"
P = []
D, L = True, False

# ---------- 22/12 · escuro · carrossel Excel 90%
def sheet(l, t, w, fname="fechamento_dez_v7_final.xlsx", rows=None, bad=True):
    rows = rows or [("Canal", "Leads", "Vendas", "Receita"), ("Google Ads", "412", "61", "R$ 418 mil"), ("Meta Ads", "655", "38", "R$ 260 mil"),
                    ("Orgânico", "198", "29", "R$ 197 mil"), ("Indicação", "73", "22", "R$ 151 mil"), ("Total", "1.338", "150", "#REF!" if bad else "R$ 1,03 mi")]
    g = "".join('<div style="display:grid;grid-template-columns:1.4fr 1fr 1fr 1.3fr">' + "".join(
        f'<div class=cell style="{"font-weight:600;background:#F5F8F6;" if r==0 else ""}{"color:#B42318;font-weight:700;background:#FDECEA;" if c=="#REF!" else ""}">{c}</div>' for c in row) + '</div>'
        for r, row in enumerate(rows))
    return win(fname, f'<div style="padding:18px 22px 22px">{g}</div>', l, t, w, icon=excel(30))

ex = lambda i, b1="Número da semana": badges(D, b1, "Excel", "excel", (i, 7))
P.append(("2026-12-22-excel-90-01", frame(D, ex(1), '90% da análise<br>financeira <span class=g>ainda<br>é feita no Excel.</span>',
    sheet(300, 660, 840), '<div class=src>Fonte: Pesquisa Anual do Uso de TI, FGVcia / FGV EAESP, 2025.</div>')))
fontes = "".join(f'<div style="display:flex;align-items:center;margin-bottom:22px"><div class=ui style="display:flex;align-items:center;gap:14px;height:86px;padding:0 24px;width:280px;font:600 26px Inter">{lg(k,36)}{n}</div><div style="width:70px;border-top:3px dashed #F97066"></div><div style="width:40px;height:40px;border-radius:50%;background:#F97066;color:#fff;font:700 26px/40px Inter;text-align:center">×</div></div>' for k, n in (("hubspot", "CRM"), ("meta", "Mídia"), ("salesforce", "Vendas")))
P.append(("2026-12-22-excel-90-02", frame(D, ex(2), 'O problema não é<br>o Excel. <span class=g>Ele<br>não conversa.</span>',
    f'<div class=pc style="left:300px;top:660px">{fontes}</div>'
    + sheet(720, 620, 420, "planilha.xlsx", [("Canal", "Leads", "Vendas"), ("Google", "?", "?"), ("Meta", "?", "?"), ("Orgânico", "?", "?")]))))
files = "".join(sheet(300 + 70*i, 560 + 110*i, 760, f, [("Canal", "Leads", "Vendas", "Receita"), ("Google Ads", "412", "61", "R$ 418 mil"), ("Meta Ads", "655", "38", "R$ 260 mil"), ("Orgânico", "198", "29", "R$ 197 mil")], False)
                for i, f in enumerate(("receita_v6.xlsx", "receita_v7_final.xlsx", "receita_v8_ok.xlsx")))
files2 = "".join(sheet(560 + 50*i, 860 + 90*i, 520, f, [("Canal", "Leads", "Vendas"), ("Google", "412", "61"), ("Meta", "655", "38")], False) for i, f in enumerate(("receita_v6.xlsx", "receita_v7_final.xlsx", "receita_v8_ok.xlsx")))
P.append(("2026-12-22-excel-90-03", frame(D, ex(3), 'Retrabalho<br><span class=g>toda semana.</span>', files2,
    '<p class=sub>Alguém sempre atualiza a planilha à mão.</p>', photo="30215684", pos="40% 50%")))
cal = '<div style="display:grid;grid-template-columns:repeat(7,1fr);gap:10px;padding:22px 26px 30px">' + "".join(
    f'<div style="height:62px;border-radius:10px;display:flex;align-items:center;justify-content:center;font:600 22px Inter;{"background:#05131C;color:#fff;box-shadow:0 0 0 4px rgba(146,197,73,.6)" if d==30 else "background:#F3F6F4;color:#9AA4AA"}">{d}</div>' for d in range(1, 32)) + '</div>'
P.append(("2026-12-22-excel-90-04", frame(D, ex(4), 'A resposta chega<br><span class=g>no dia 30.</span>',
    win("Dezembro · fechamento do mês", cal, 300, 590, 800), '<p class=sub>O mês acaba antes da decisão.</p>')))
def kpi(area, val, color="#111"):
    return f'<div style="display:flex;justify-content:space-between;align-items:center;padding:26px 30px;border-bottom:1px solid #E7ECEA"><span class=k style="font-size:24px">{area}</span><span class=v style="font-size:44px;color:{color}">{val}</span></div>'
P.append(("2026-12-22-excel-90-05", frame(D, ex(5), '3 áreas,<br><span class=g>3 números.</span>',
    win("Receita de dezembro", kpi("Marketing", "R$ 1,24 mi") + kpi("Vendas", "R$ 1,08 mi") + kpi("Financeiro", "R$ 980 mil") +
        '<div style="padding:22px 30px;font:600 26px Inter;color:#B42318">Qual está certo?</div>', 300, 590, 780),
    '<p class=sub>Cada área traz a sua versão do funil.</p>')))
um = (f'<div style="padding:28px 30px 10px"><div class=k style="display:flex;align-items:center;gap:10px">Receita do mês <span class="tag tg-ok">{ok(s=20)} Oficial</span></div>'
      f'<div class=v style="font-size:64px;margin-top:8px">R$ 1,12 mi</div><div style="font:600 21px Inter;color:{UP};margin-top:4px">{tri(1,UP)} +8% vs. outubro</div></div>'
      '<div style="display:flex;gap:10px;flex-wrap:wrap;padding:18px 30px">' + "".join(f'<span class="tag tg-lime">{ok(LIME,18)} {m}</span>' for m in ("Receita", "CAC", "ROAS", "LTV", "Conversão")) + '</div>'
      f'<div style="display:flex;align-items:center;gap:16px;padding:18px 30px 30px;color:#5F6B72;font-size:21px">{lg("hubspot",30)}{lg("meta",30)}{lg("salesforce",30)}{excel(28)}<span>Mesmo número em todo lugar</span></div>')
P.append(("2026-12-22-excel-90-06", frame(D, ex(6), 'Com a 4metrics:<br><span class=g>um número só.</span>', win("4metrics · Visão executiva", um, 300, 590, 780),
    '<p class=sub>CRM, mídia e planilhas atualizados todo dia.</p>')))
P.append(("2026-12-22-excel-90-07", frame(D, ex(7), 'Saia<br><span class=g>dos 90%.</span>',
    phone(392, 700, me("Como fechou dezembro?", "08:30") + it('<p><b>R$ 1,12 mi</b> de receita, +8% vs. outubro.</p><p>Número oficial: o mesmo do painel, do alerta e do financeiro.</p>', "08:30")),
    f'<p class=sub style="max-width:560px">A 4metrics conecta CRM, mídia e planilhas e entrega um número só.</p><span class=cta>Agende uma conversa {arrow(NAVY)}</span>')))

# ---------- 23/12 · claro · fechar dezembro
jan = '<div style="display:grid;grid-template-columns:repeat(7,1fr);gap:10px;padding:22px 26px 18px">' + "".join(
    f'<div style="height:62px;border-radius:10px;display:flex;align-items:center;justify-content:center;font:600 22px Inter;' +
    ("background:#E8F5E9;color:#1B5E20;box-shadow:0 0 0 3px #92C549" if d == 4 else "background:#FDECEA;color:#B42318" if 5 <= d <= 15 else "background:#F3F6F4;color:#9AA4AA") +
    f'">{d}</div>' for d in range(1, 32)) + '</div>' + \
    '<div style="display:flex;gap:12px;padding:0 26px 28px;flex-wrap:wrap"><span class="tag tg-bad">Conferindo planilha</span><span class="tag tg-ok">Com a 4metrics: 1º dia útil</span></div>'
P.append(("2026-12-23-fechar-dezembro", frame(L, badges(L, "Pergunta da semana"), 'Quantos dias para<br><span class=g>fechar dezembro?</span>',
    win("Janeiro 2027", jan, 500, 840, 600, z=1.0), '<p class=sub style="max-width:820px">Enquanto o time confere planilha, o funil de janeiro roda sem leitura.</p>', photo="5843343", pos="50% 25%", ptop=600)))

# ---------- 24/12 · escuro · Papai Noel
carta = ('<div style="padding:44px 46px 40px;font:400 28px/42px Inter;color:#26333B"><div style="font:600 30px Plus Jakarta Sans;color:#05131C;margin-bottom:18px">Querido Papai Noel,</div>'
         '<p style="margin:0 0 18px">Em 2026, esperei o relatório do mês doze vezes.</p><p style="margin:0 0 28px">Para 2027, só quero um número oficial, todo dia.</p>'
         f'<span class="tag tg-lime" style="height:50px;font-size:23px;padding:0 20px">{ok(LIME,24)} Pedido anotado</span></div>')
P.append(("2026-12-24-natal", frame(D, badges(D, "Feliz Natal"), 'Papai Noel, só<br>quero <span class=g>um número<br>oficial.</span>',
    pc(carta, 340, 600, 700, z=1.15))))

# ---------- 25/12 · claro · Feliz Natal no WhatsApp
P.append(("2026-12-25-feliz-natal", frame(L, badges(L, "Boas festas", "no WhatsApp", "whatsapp"), 'Feliz Natal.<br><span class=g>Obrigado por 2026.</span>',
    phone(392, 560, it('<p><b>Feliz Natal!</b></p><p>Obrigado por cada conversa, cada projeto e cada pergunta difícil em 2026.</p><p>Que as festas tragam descanso e tempo com quem importa.</p><p style="color:#5F6B72">Equipe 4metrics</p>', "09:00"), clock="9:00"))))

# ---------- 26/12 · escuro · painel avisa
def dest(icon, t, d, tag):
    return (f'<div style="display:flex;gap:18px;padding:24px 28px;border-bottom:1px solid #E7ECEA"><div style="width:52px;height:52px;border-radius:12px;background:#FDECEA;display:flex;align-items:center;justify-content:center">{icon}</div>'
            f'<div style="flex:1"><div style="font:600 25px Inter;color:#111B21">{t}</div><div style="font-size:20px;color:#5F6B72;margin-top:4px">{d}</div></div><span class="tag tg-bad" style="align-self:center">{tag}</span></div>')
painel = ('<div style="padding:22px 28px 6px;font:600 21px Inter;color:#5F6B72">Destaques · o que mudou</div>' +
          dest(tri(0, RED, 24), "Queda no volume de leads", "Marketing · esta semana", "Gargalo") +
          dest(tri(1, RED, 24), "Piora no CPL", "Custo por lead subiu", "Gargalo") +
          dest(tri(1, RED, 24), "Piora no CPM", "Mídia mais cara", "Atenção") +
          f'<div style="padding:24px 28px 30px"><span style="display:inline-flex;align-items:center;gap:12px;height:62px;padding:0 26px;border-radius:12px;background:{NAVY};color:#fff;font:600 23px Inter">{spark(LIME,24)} Análise profunda</span></div>')
P.append(("2026-12-26-painel-avisa", frame(D, badges(D, "4metrics por dentro", "Painel de marketing"), 'O painel avisa<br><span class=g>antes da reunião.</span>',
    win("Painel de marketing", painel, 470, 820, 640, z=1.0), '<p class=sub>Os destaques mostram o que piorou. A IA explica o porquê.</p>', photo="7698825", pos="50% 40%")))

# ---------- 27/12 · claro · carrossel Planeje 2027
pl = lambda i: badges(L, "Planejamento 2027", prog=(i, 6))
meta = (f'<div style="padding:30px 32px"><div class=k style="display:flex;justify-content:space-between;align-items:center">Receita líquida · 2026 <span class="tag tg-ok">{ok(s=20)} Verificada</span></div>'
        '<div class=v style="font-size:68px;margin-top:10px">R$ 52,4 mi</div>'
        '<div style="height:14px;border-radius:9px;background:#EEF2EF;margin:26px 0 12px"><div style="width:87%;height:100%;border-radius:9px;background:#92C549"></div></div>'
        '<div style="display:flex;justify-content:space-between;font:500 22px Inter;color:#5F6B72"><span>Meta 2027: <b style="color:#111">R$ 60 mi</b></span><span style="color:#2E7D32">+14,5%</span></div></div>')
P.append(("2026-12-27-planeje-2027-01", frame(L, pl(1), 'Planeje 2027<br><span class=g>com um número só.</span>', win("Meta 2027", meta, 300, 600, 780))))
regra = (f'<div style="padding:30px 32px"><div style="display:flex;align-items:center;gap:12px;font:600 30px Inter">Receita líquida <span class="tag tg-ok">{ok(s=20)} Oficial</span></div>' +
         "".join(f'<div style="display:flex;justify-content:space-between;padding:20px 0;border-bottom:1px solid #E7ECEA;font-size:23px"><span style="color:#5F6B72">{a}</span><b style="color:#111B21;font-weight:600">{b}</b></div>'
                 for a, b in (("Fonte", "ERP, atualizada todo dia"), ("Regra", "uma só, para todas as áreas"), ("2026", "R$ 52,4 mi"), ("Meta 2027", "R$ 60 mi"))) + '</div>')
P.append(("2026-12-27-planeje-2027-02", frame(L, pl(2), 'A meta nasce<br><span class=g>do número oficial.</span>', win("Métricas oficiais", regra, 300, 600, 780),
    '<p class=sub style="max-width:860px">Se cada área parte de um número, a meta já nasce em disputa.</p>')))
tres = "".join(f'<div style="display:flex;align-items:center;justify-content:space-between;padding:30px 32px;border-bottom:1px solid #E7ECEA"><span style="font:600 30px Inter">{m}</span><span class="tag tg-ok">{ok(s=20)} Oficial</span></div>'
               for m in ("Receita líquida", "Margem bruta", "CAC por canal"))
P.append(("2026-12-27-planeje-2027-03", frame(L, pl(3), 'Escolha 3 métricas<br><span class=g>que mandam.</span>', win("As 3 do ano", tres, 300, 600, 780),
    '<p class=sub>Receita, margem e CAC. Com regra clara.</p>')))
leit = (f'<div style="padding:28px 32px"><div style="display:flex;align-items:center;gap:10px;font:600 21px Inter;color:{GTXT}">{spark(LIME,24)} Leitura com IA · hoje</div>'
        '<div style="font:600 32px/44px Inter;margin:16px 0 22px;color:#111B21">Receita de R$ 4,82 mi, 6,9% acima de outubro. Mas a margem caiu para 23,4%.</div>'
        f'<div style="background:#F4FAEE;border:1.5px solid #CFE3B6;border-radius:18px;padding:22px 24px"><div style="display:flex;align-items:center;gap:10px;font:700 19px Inter;color:{GTXT};letter-spacing:.02em">{arrow(GTXT,22)} PRÓXIMO PASSO</div>'
        '<span class="tag tg-warn" style="margin:14px 0 10px">Testar antes</span><div style="font:500 25px/36px Inter;color:#26333B">Limitar a 8% o desconto do Portal B2B no Nordeste por 7 dias e medir a margem.</div></div></div>')
P.append(("2026-12-27-planeje-2027-04", frame(L, pl(4), 'Acompanhe<br><span class=g>todo dia.</span>', win("Leitura com IA", leit, 300, 570, 780),
    '<p class=sub>Não espere o fechamento do mês.</p>')))
P.append(("2026-12-27-planeje-2027-05", frame(L, pl(5), 'A IA avisa quando<br><span class=g>sai da rota.</span>',
    phone(560, 700, it('<p><b>Alerta 4metrics</b></p><p>Receita de janeiro 8% abaixo da meta. O Sul puxou a queda.</p><p>Próximo passo pronto na plataforma.</p>', "07:05"), clock="7:05", w=480, h=760), '<p class=sub style="max-width:520px">No WhatsApp, no e-mail ou na IA que o time já usa.</p>', photo="39459406", pos="35% 50%")))
P.append(("2026-12-27-planeje-2027-06", frame(L, pl(6), 'Comece 2027<br><span class=g>com a base pronta.</span>', "",
    f'<p class=sub>Em 14 dias, a IA da 4metrics encontra 3 oportunidades de receita na sua empresa. Ou devolvemos o valor.</p><span class=cta>Agende uma conversa {arrow(NAVY)}</span>'
    + win("Situação do negócio", f'<div style="padding:26px 30px;display:flex;gap:14px;flex-wrap:wrap"><span class="tag tg-bad">8 gargalos</span><span class="tag tg-ok">7 oportunidades</span><span class="tag tg-lime">{ok(LIME,18)} Métricas oficiais</span></div>', 300, 900, 800))))

# ---------- 28/12 · escuro · confia no número
ais = "".join(f'<span style="display:inline-flex;align-items:center;gap:8px;height:46px;padding:0 16px;border-radius:999px;background:#F3F6F4;font:600 20px Inter">{lg(k,24)}{n}</span>'
              for k, n in (("claude", "Claude"), ("chatgpt", "ChatGPT"), ("gemini", "Gemini"), ("copilot", "Copilot")))
pauta = ('<div style="padding:26px 32px 8px;font:600 21px Inter;color:#5F6B72">Reunião de segunda · pauta</div>' +
         "".join(f'<div style="display:flex;align-items:center;gap:16px;padding:24px 32px;border-bottom:1px solid #E7ECEA;font:600 27px Inter">{ok(UP,32)}{t}</div>'
                 for t in ("Discutir a ação, não o número", "Decidir no mesmo dia", "IA responde com o número oficial")) +
         f'<div style="display:flex;gap:10px;flex-wrap:wrap;padding:24px 32px 30px">{ais}</div>')
P.append(("2026-12-28-confia-no-numero", frame(D, badges(D, "Benefícios"), 'Confiou no número,<br><span class=g>a reunião muda.</span>',
    win("Pauta", pauta, 470, 840, 640, z=1.0), '<p class=sub>Métricas oficiais iguais no painel, no alerta e na IA.</p>', photo="7698802", pos="50% 40%")))

# ---------- stories (1080x1920)
def st(dark, b1, title, piece, extra="", b2=None, b2l=None, mid=False):
    return frame(dark, badges(dark, b1, b2, b2l), title, piece, extra, story=True, mid=mid)
seeall = lambda dark: f'<p class=sub style="font:600 30px Inter;color:{"#fff" if dark else NAVY}">Confira no perfil →</p>'
S = []
S.append(("2026-12-22-story-excel-90", st(D, "Post novo", '90% da análise<br>financeira <span class=g>ainda<br>é feita no Excel.</span>', sheet(300, 1040, 840), seeall(D), "Excel", "excel")))
S.append(("2026-12-23-story-3-perguntas-1", st(L, "3 perguntas", '3 perguntas para<br><span class=g>fechar 2026.</span>', "", '<p class=sub>Responda de cabeça. A gente espera.</p>', mid=True)))
qn = lambda n, q: f'<div style="margin-top:56px"><div style="font:700 34px Plus Jakarta Sans;color:{GTXT}">0{n}</div><div style="font:600 58px/66px Plus Jakarta Sans;letter-spacing:-.03em;margin-top:8px">{q}</div></div>'
S.append(("2026-12-23-story-3-perguntas-2", frame(L, badges(L, "3 perguntas"), '', qn(1, 'Quanto tempo o time leva para saber <span style="color:#406500">como fechou o mês?</span>') + qn(2, 'Quantos números diferentes existem <span style="color:#406500">para a mesma receita?</span>'), story=True, mid=True)))
S.append(("2026-12-23-story-3-perguntas-3", frame(L, badges(L, "3 perguntas"), '', qn(3, 'A sua IA responde com o <span style="color:#406500">número oficial</span> da empresa?') + '<p class=sub>Sem uma base única, ela só erra mais rápido.</p>', story=True, mid=True)))
S.append(("2026-12-23-story-3-perguntas-4", st(L, "3 perguntas", 'Alguma resposta<br><span class=g>incomodou?</span>', "",
    f'<p class=sub>Diagnóstico de 30 minutos, sem custo.</p><span class=cta>Agende uma conversa {arrow(NAVY)}</span>', mid=True)))
S.append(("2026-12-23-story-fechar-dezembro", st(L, "Post novo", 'Quantos dias<br>para <span class=g>fechar<br>dezembro?</span>', win("Janeiro 2027", jan, 300, 1080, 800), seeall(L))))
S.append(("2026-12-24-story-natal", st(D, "Feliz Natal", 'Papai Noel, só<br>quero <span class=g>um número<br>oficial.</span>', pc(carta, 340, 1000, 700, z=1.15), seeall(D))))
S.append(("2026-12-25-story-feliz-natal", st(L, "Boas festas", 'Feliz Natal.<br><span class=g>Obrigado por 2026.</span>',
    phone(392, 820, it('<p><b>Feliz Natal!</b></p><p>Obrigado por cada conversa, cada projeto e cada pergunta difícil em 2026.</p><p>Que as festas tragam descanso e tempo com quem importa.</p><p style="color:#5F6B72">Equipe 4metrics</p>', "09:00"), clock="9:00"), "", "no WhatsApp", "whatsapp")))
S.append(("2026-12-26-story-pergunta-caixa", st(D, "Caixa de perguntas", 'Que pergunta<br>você quer<br><span class=g>responder<br>em 2027?</span>', "", '<p class=sub>Sobre os seus dados. Mande na caixa de perguntas.</p>')))
perg = "".join(f'<div style="display:flex;align-items:center;gap:14px;padding:24px 30px;border-bottom:1px solid #E7ECEA;font:600 28px Inter">{spark(LIME,26)}{q}</div>'
               for q in ("Como fechou dezembro?", "Onde o funil travou?", "Qual canal mais vendeu?", "Por que a margem caiu?")) + f'<div style="display:flex;gap:10px;flex-wrap:wrap;padding:24px 30px 30px">{ais}</div>'
S.append(("2026-12-26-story-perguntas-ia", st(D, "Pergunte", 'Perguntas que<br>a 4metrics<br><span class=g>responde todo dia.</span>', win("Pergunte", perg, 300, 1000, 800), '<p class=sub>Na plataforma ou na IA que o time já usa.</p>')))
S.append(("2026-12-27-story-planeje-2027", st(L, "Post novo", 'Planeje 2027<br><span class=g>com um número só.</span>', win("Meta 2027", meta, 300, 1000, 780), seeall(L))))
S.append(("2026-12-28-story-confia", st(D, "Post novo", 'Confiou no número,<br><span class=g>a reunião muda.</span>', win("Pauta", pauta, 300, 980, 800), seeall(D))))

if __name__ == "__main__":
    render(P + S, OUT)
