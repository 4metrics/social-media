# Capas no tema do dia (um dia branco, outro dark). Semana 16–22/12/2026.
import sys
sys.path.insert(0, "/home/claude/social-media/kit/tools")
import ds4m as D
from ds4m import frame, title, btn, ico

AIL = "/home/claude/site-4metrics/public/brand/ai"
D.CSS += """
.f .badge{border-radius:6px;padding:4px 10px;font-weight:500}
.light .badge,.lima .badge{background:#05131C;color:#fff;border:none}
.dark .badge,.photo .badge{background:#92C549;color:#05131C;border:none}
.dark .card{background:#0B1F2A;border-color:#1E3440;color:#fff}.dark .card .muted,.dark .card .label{color:#9FB0BA}
.photo .card{background:#fff;color:#05131C;border-color:#E1E7E4}.photo .card .muted,.photo .card .label{color:#4F5B63}
.ui{padding:16px 18px;display:grid;gap:10px}.between{display:flex;justify-content:space-between;align-items:center;gap:8px}
.big{font-family:'Plus Jakarta Sans';font-weight:700;font-size:24px;line-height:30px}
.pill{display:inline-flex;border-radius:6px;padding:3px 9px;font-size:13px;font-weight:600}
.pill.g{background:#EAF5DD;color:#406500}.pill.r{background:rgba(200,55,45,.12);color:#C8372D}
.dark .pill.g{background:#1E3318;color:#92C549}
.row{display:flex;gap:10px;align-items:center}
.lg{width:40px;height:40px;border-radius:999px;background:#fff;border:1px solid #E1E7E4;display:inline-flex;align-items:center;justify-content:center}.lg img{width:20px;height:20px}
.q{border-radius:16px;padding:12px 16px;font-weight:600;font-size:18px;line-height:24px}
.light .q.a{background:#F1F4F2}.dark .q.a{background:#14303D;color:#fff}.q.b{background:#92C549;color:#05131C}
"""


def ai_row():
    return '<div class="row">' + "".join(f'<span class="lg"><img src="file://{AIL}/{a}.svg"></span>' for a in ("openai", "claude", "gemini", "copilot")) + "</div>"


def cover(name, theme, badge, t, kw, extra="", kind="fe", photo=None):
    th = "photo" if photo else theme
    frame(name, kind, th, f'''<span class="badge">{badge}</span>
<div class="mid" style="gap:18px">{title(t, kw, "h1" if len(t) > 60 else "display", th)}{extra}</div>''', photo=photo)



# 23/12 · dark
cover("1223-ig-fechar-dezembro", "dark", "Pergunta da semana", "Quantos dias o seu time vai levar em janeiro para fechar dezembro?", "fechar dezembro?",
      '<div class="card ui"><div class="between"><span class="label">Receita de dezembro · número oficial</span><span class="pill g">pronta</span></div><p class="big">4 de janeiro, 8h</p></div>')
cover("1223-li-excel", "dark", "Número da semana", "90% da análise no financeiro ainda é feita no Excel.", "no Excel.",
      '<p class="small muted">Fonte: Pesquisa Anual do Uso de TI, FGVcia / FGV EAESP, 2025.</p>')
# 24/12 · branco
cover("1224-ig-papai-noel", "light", "Feliz Natal", "Querido Papai Noel: em 2027, só quero um número oficial, todo dia.", "um número oficial,",
      '<div class="card ui"><div class="between"><span class="label">Pedido anotado</span><span class="pill g">14 dias</span></div><p class="small muted">Em 2026, esperei o relatório do mês doze vezes.</p></div>')
cover("1224-li-fechar-dezembro", "light", "Pergunta da semana", "Quantos dias o seu time vai levar em janeiro para fechar dezembro?", "fechar dezembro?",
      '<div class="card ui"><div class="between"><span class="label">Receita de dezembro · número oficial</span><span class="pill g">pronta</span></div><p class="big">4 de janeiro, 8h</p></div>')
# 25/12 · dark
cover("1225-feliz-natal", "dark", "Boas festas", "Feliz Natal.", "Natal.",
      '<p class="body" style="color:#C9D2D8">Obrigado a cada cliente e parceiro que construiu 2026 com a gente. Que as festas tragam descanso e tempo com quem importa.</p><p class="small" style="color:#9FB0BA">Equipe 4metrics · Instituto Caldeira, Porto Alegre</p>')
# 26/12 · branco
cover("1226-ig-painel-avisa", "light", "Produto", "O painel avisa o que piorou. Antes da reunião.", "Antes da reunião.",
      '<div class="card ui"><span class="label">Insights do painel de marketing</span><div class="between"><span class="small">Volume de leads</span><span class="pill r">caiu</span></div><div class="between"><span class="small">CPL</span><span class="pill r">piorou</span></div><div class="between"><span class="small">CPM</span><span class="pill r">piorou</span></div></div>')
cover("1226-li-planeje-2027", "light", "Planejamento", "Planeje 2027 com um número só.", "um número só.",
      '<div class="card ui">' + "".join(f'<div class="row"><span class="pill g">{n}</span><span class="small">{t}</span></div>' for n, t in (("1", "A meta nasce do número oficial"), ("2", "3 métricas que mandam"), ("3", "Acompanhe todo dia"), ("4", "A IA avisa quando sair da rota"))) + '</div>')
# 27/12 · dark
cover("1227-ig-planeje-2027", "dark", "Planejamento", "Planeje 2027 com um número só.", "um número só.",
      '<div class="card ui">' + "".join(f'<div class="row"><span class="pill g">{n}</span><span class="small">{t}</span></div>' for n, t in (("1", "A meta nasce do número oficial"), ("2", "3 métricas que mandam"), ("3", "Acompanhe todo dia"), ("4", "A IA avisa quando sair da rota"))) + '</div>')
cover("1227-li-35-confiam", "dark", "Número da semana", "Só 35% dos profissionais de vendas confiam totalmente nos dados da empresa.", "35%",
      '<p class="small muted">Fonte: Salesforce, State of Sales, 6ª edição (2024), 5.500 profissionais de vendas.</p>')
# 28/12 · branco
cover("1228-ig-confia", "light", "Cultura de dados", "Quando o time confia no número, a reunião muda.", "a reunião muda.",
      '<div class="card ui">' + "".join(f'<div class="row"><span class="pill g">✓</span><span class="small">{t}</span></div>' for t in ("Discute a ação, não o número", "A decisão sai no mesmo dia", "A IA responde com o número oficial")) + '</div>')
cover("1228-li-descobrir", "light", "IA conversacional", "O que você quer descobrir hoje?", "descobrir hoje?",
      '<div class="card ui">' + "".join(f'<div class="q a" style="font-size:16px">{t}</div>' for t in ("Como fechou dezembro?", "Onde o funil travou?", "Qual canal mais vendeu?")) + '</div>')
# 29/12 · dark
cover("1229-ig-35-confiam", "dark", "Número da semana", "Só 35% dos profissionais de vendas confiam totalmente nos dados da empresa.", "35%",
      '<p class="small muted">Fonte: Salesforce, State of Sales, 6ª edição (2024), 5.500 profissionais de vendas.</p>')
cover("1229-li-aprendeu-2026", "dark", "Retrospectiva", "O que a sua empresa aprendeu em 2026? E onde isso está anotado?", "onde isso está anotado?",
      '<div class="card ui"><div class="between"><span class="label">Aprendizado do time</span><span class="pill g">na memória da IA</span></div><p class="small">Desconto acima de 10% derruba a margem da loja Centro.</p></div>')

if __name__ == "__main__":
    print(D.render("/home/claude/social-media/posts/2026-12/capas-tema", "s2.html"))
