import sys; sys.path.insert(0, "/home/claude/social-media/kit/tools")
from v5 import *
from v5_sem_dez22 import sheet, ais

OUT = "/home/claude/social-media/posts/v5/2026-12-29a0104"
P, S = [], []
D, L = True, False
seeall = lambda dark: f'<p class=sub style="font:600 30px Inter;color:{"#fff" if dark else NAVY}">Confira no perfil →</p>'
def st(dark, b1, title, piece, extra="", b2=None, b2l=None, **k):
    return frame(dark, badges(dark, b1, b2, b2l), title, piece, extra, story=True, **k)
def row(a, b, c="#111B21", pad=28):
    return f'<div style="display:flex;justify-content:space-between;align-items:center;padding:24px {pad}px;border-bottom:1px solid #E7ECEA"><span style="font-size:24px;color:#5F6B72">{a}</span><b style="font:600 26px Inter;color:{c}">{b}</b></div>'

# ---------- 29/12 · claro · 35% confiam (dado de mercado)
def bar(label, pct, color, note):
    return (f'<div style="padding:26px 30px;border-bottom:1px solid #E7ECEA"><div style="display:flex;justify-content:space-between;align-items:baseline">'
            f'<span style="font:600 25px Inter;color:#111B21">{label}</span><span class=v style="font-size:52px;color:{color}">{pct}%</span></div>'
            f'<div style="height:14px;border-radius:9px;background:#EEF2EF;margin:14px 0 10px"><div style="width:{pct}%;height:100%;border-radius:9px;background:{color}"></div></div>'
            f'<div style="font-size:20px;color:#5F6B72">{note}</div></div>')
sf = bar("Confiam totalmente nos dados", 35, "#406500", "Profissionais de vendas") + bar("Do tempo vai para o que não é venda", 70, RED, "Conferir, refazer, montar relatório") + \
     '<div style="padding:20px 30px 26px;font-size:20px;color:#5F6B72">Salesforce, State of Sales, 6ª edição (2024) · 5.500 profissionais</div>'
P.append(("2026-12-29-confianca-35", frame(L, badges(L, "Número da semana", "State of Sales", "salesforce"), 'Só 35% confiam<br><span class=g>nos dados.</span>',
    win("Vendas · pesquisa global", sf, 300, 600, 800), '<p class=sub>É o que dizem os profissionais de vendas. Sem confiança no número, o time confere antes de agir.</p>')))
S.append(("2026-12-29-story-confianca-35", st(L, "Post novo", 'Só 35% confiam<br><span class=g>nos dados.</span>', win("Vendas · pesquisa global", sf, 300, 1000, 800), seeall(L), "State of Sales", "salesforce")))

# ---------- 30/12 · escuro · Pergunte (foto)
perg = ('<div style="padding:30px 30px 10px;text-align:center"><div style="font:600 32px Plus Jakarta Sans;color:#111B21">O que você quer descobrir hoje?</div></div>'
        '<div style="margin:14px 26px;border:2px solid #92C549;border-radius:16px;padding:18px 20px;font-size:22px;color:#8A959C">Pergunte sobre as suas métricas…</div>'
        '<div style="display:flex;flex-direction:column;gap:12px;padding:14px 26px 28px">' +
        "".join(f'<span style="display:inline-flex;align-items:center;gap:10px;font:600 22px Inter;color:#26333B;background:#F3F6F4;border-radius:12px;padding:14px 18px">{spark(LIME,22)}{q}</span>'
                for q in ("Como fechou dezembro?", "Onde o funil travou?", "Qual canal mais vendeu?")) + '</div>')
P.append(("2026-12-30-pergunte", frame(D, badges(D, "Pergunte"), 'A análise começa<br><span class=g>com uma pergunta.</span>',
    win("Pergunte · 4metrics", perg, 470, 780, 640, z=1.0), '<p class=sub>Sem abrir cinco abas. Sem esperar o relatório.</p>', photo="6803546", pos="50% 35%")))
S.append(("2026-12-30-story-pergunte", st(D, "Post novo", 'A análise começa<br><span class=g>com uma<br>pergunta.</span>', win("Pergunte · 4metrics", perg, 300, 1000, 800), seeall(D))))

# ---------- 31/12 · claro · primeiro número certo
chk3 = "".join(f'<div style="display:flex;align-items:center;gap:16px;padding:26px 32px;border-bottom:1px solid #E7ECEA;font:600 30px Inter">{ok(UP,34)}{t}</div>' for t in ("Uma base", "As mesmas regras", "Todo dia"))
chk3 += f'<div style="padding:22px 32px 28px;display:flex;align-items:center;gap:12px;font-size:21px;color:#5F6B72">{SYM(24,dots=NAVY,accent=LIME)} Desejo da equipe 4metrics para 2027</div>'
P.append(("2026-12-31-ano-novo", frame(L, badges(L, "Feliz 2027"), 'Que 2027 comece<br><span class=g>no número certo.</span>', win("Para 2027", chk3, 300, 600, 780), '<p class=sub>Uma base. As mesmas regras. Todo dia.</p>')))
S.append(("2026-12-31-story-ano-novo", st(L, "Feliz 2027", 'Que 2027 comece<br><span class=g>no número certo.</span>', win("Para 2027", chk3, 300, 1000, 780), seeall(L))))

# ---------- 01/01 · escuro · Feliz 2027 no WhatsApp
P.append(("2027-01-01-feliz-2027", frame(D, badges(D, "Feliz 2027", "no WhatsApp", "whatsapp"), 'Feliz 2027.<br><span class=g>Menos achismo.</span>',
    phone(392, 560, it('<p><b>Feliz 2027!</b></p><p>Para este ano, a gente deseja ao seu time:</p><p>→ Número certo desde o dia 1.<br>→ Uma base, as mesmas regras.<br>→ IA com dado confiável.</p><p style="color:#5F6B72">Equipe 4metrics</p>', "00:01"), clock="0:01"))))

# ---------- 02/01 · claro · meta na planilha (foto)
meta = (f'<div style="padding:26px 28px"><div style="display:flex;align-items:center;gap:12px;font:600 26px Inter;color:#111B21">{excel(32)} Meta_2027_FINAL_v3.xlsx</div>'
        '<div style="font-size:21px;color:#5F6B72;margin:14px 0 12px">Última abertura: 02/01/2027</div>'
        '<div style="font:600 22px Inter;color:#B42318">✕ Próxima abertura: ninguém sabe</div></div>')
P.append(("2027-01-02-meta-planilha", frame(L, badges(L, "Planejamento 2027", "Excel", "excel"), 'Sua meta de 2027<br><span class=g>numa planilha?</span>',
    pc(meta, 470, 1000, 600), '<p class=sub>Que ninguém vai abrir em março.</p>', photo="8133856", pos="50% 40%")))

# ---------- 03/01 · escuro · promessa x sistema
env = (f'<div style="padding:26px 30px 8px;display:flex;align-items:center;gap:12px;font:600 21px Inter;color:#5F6B72">{SYM(24,dots=NAVY,accent=LIME)} Envio automático · toda segunda, 8h</div>'
       '<div style="padding:4px 30px 18px;font:600 32px/44px Inter;color:#111B21">Resumo da semana</div>' +
       "".join(f'<div style="display:flex;align-items:center;gap:14px;padding:20px 30px;border-top:1px solid #E7ECEA;font:500 24px Inter;color:#26333B">{ic}{t}</div>'
               for ic, t in ((ok(UP, 28), "Números oficiais da semana"), (tri(1, RED, 26), "3 pontos de atenção"), (arrow(GTXT, 28), "O próximo passo de cada um"))) +
       f'<div style="display:flex;gap:10px;padding:20px 30px 28px">' + "".join(f'<span class="tag tg-lime">{t}</span>' for t in ("E-mail", "WhatsApp", "Slack")) + '</div>')
P.append(("2027-01-03-promessa", frame(D, badges(D, "Ano novo"), '“Este ano a gente<br>vai <span class=g>olhar os dados.”</span>',
    win("Envios", env, 300, 640, 780), '<p class=sub>Troque a promessa por um sistema.</p>')))

# ---------- 04/01 · claro · carrossel fechar 2026
fe = lambda i: badges(L, "Custo da demora", prog=(i, 5))
def tl(d, t, c=RED):
    return f'<div style="display:flex;gap:20px;align-items:center;padding:26px 30px;border-bottom:1px solid #E7ECEA"><span style="font:700 26px Inter;color:{c};width:110px">Dia {d}</span><span style="font:500 25px Inter;color:#26333B">{t}</span></div>'
linha = tl(4, "Alguém exporta CRM, mídia e ERP") + tl(8, "Cada área chega com um número") + tl(15, "A reunião discute o número") + \
        '<div style="padding:22px 30px 28px;font:600 24px Inter;color:#B42318">Metade de janeiro já passou.</div>'
P.append(("2027-01-04-fechar-2026-01", frame(L, fe(1), 'Quanto tempo para<br><span class=g>fechar 2026?</span>', win("Janeiro 2027", linha, 300, 600, 800))))
fl = "".join(f'<div class=ui style="display:flex;align-items:center;gap:14px;height:80px;padding:0 24px;margin-bottom:20px;width:400px;font:600 24px Inter">{excel(30)}{n}</div>' for n in ("crm_2026.csv", "midia_2026.xlsx", "erp_2026.xlsx"))
P.append(("2027-01-04-fechar-2026-02", frame(L, fe(2), 'Dia 4.<br><span class=g>Alguém exporta.</span>',
    f'<div class=pc style="left:240px;top:500px;zoom:1.25">{fl}</div>' + sheet(660, 640, 460, "fechamento_2026_v1.xlsx", [("Área", "Vendas"), ("?", "?"), ("?", "?")], False),
    '<p class=sub>Três sistemas, três arquivos, uma planilha montada à mão.</p>')))
tres = row("Marketing", "3.412 vendas") + row("CRM", "3.187 vendas") + row("Financeiro", "2.965 vendas") + '<div style="padding:22px 28px 28px;font:600 26px Inter;color:#B42318">Qual está certo?</div>'
P.append(("2027-01-04-fechar-2026-03", frame(L, fe(3), 'Dia 8.<br><span class=g>Três números.</span>', win("Vendas em 2026", tres, 300, 640, 780),
    '<p class=sub>Marketing, comercial e financeiro contam de um jeito diferente.</p>')))
jan = ('<div style="padding:28px 30px"><div style="display:flex;justify-content:space-between;align-items:baseline"><span style="font:600 26px Inter">Janeiro</span><span class=v style="color:#B42318;font-size:48px">48%</span></div>'
       '<div style="height:14px;border-radius:9px;background:#EEF2EF;margin:14px 0 12px"><div style="width:48%;height:100%;border-radius:9px;background:#F97066"></div></div>'
       '<div style="font-size:21px;color:#5F6B72">do mês já passou antes da primeira decisão</div></div>')
P.append(("2027-01-04-fechar-2026-04", frame(L, fe(4), 'Dia 15.<br><span class=g>Reunião sem ação.</span>', pc(jan, 470, 1000, 600),
    '<p class=sub>Discute o número, não a ação. E o funil de janeiro anda sem direção.</p>', photo="5439167", pos="50% 45%", ptop=620)))
fech = (f'<div style="padding:28px 30px"><div class=k style="display:flex;align-items:center;gap:10px">Fechamento de 2026 <span class="tag tg-ok">{ok(s=20)} Oficial</span></div>'
        '<div style="font:600 30px Inter;margin-top:12px;color:#111B21">Pronto no 1º dia útil</div>'
        '<div style="display:flex;gap:10px;flex-wrap:wrap;margin-top:18px"><span class="tag tg-lime">Vendas</span><span class="tag tg-lime">Marketing</span><span class="tag tg-lime">CRM</span></div></div>')
P.append(("2027-01-04-fechar-2026-05", frame(L, fe(5), 'Com a 4metrics,<br><span class=g>o ano fecha no dia 1.</span>', win("4metrics · Visão executiva", fech, 300, 800, 780),
    f'<p class=sub>Mesma base, mesmas regras, dado atualizado todo dia.</p><span class=cta>Agende uma conversa {arrow(NAVY)}</span>')))
S.append(("2027-01-04-story-fechar-2026", st(L, "Post novo", 'Quanto tempo<br>para <span class=g>fechar 2026?</span>', win("Janeiro 2027", linha, 300, 1000, 800), seeall(L))))

if __name__ == "__main__":
    render(P + S, OUT)
