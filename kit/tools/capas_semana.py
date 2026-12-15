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


# 16/12 · branco
cover("1216-ig-5-sinais", "light", "Checklist", "5 sinais de que a sua empresa perde receita sem ver.", "sem ver.",
      '<div class="card ui"><div class="between"><span class="label">Arraste para ver os 5</span><span class="pill r">receita parada</span></div></div>')
cover("1216-ig-metrica-oficial", "light", "Por trás", "Como nasce uma métrica oficial.", "métrica oficial.",
      '<div class="card feat ui"><div class="between"><span class="label">Métrica oficial</span><span class="pill g">v1 · verificada</span></div><p class="big">Receita líquida</p><p class="small muted">Valor faturado menos devoluções e impostos. Fonte: ERP.</p></div>')
cover("1216-li-dia-2", "light", "Custo da demora", "O relatório do mês chegou. O problema começou no dia 2.", "no dia 2.",
      '<div class="card ui"><div class="between"><span class="label">Funil de R$ 500 mil/mês</span><span class="pill r">−10% no dia 2</span></div><p class="big">R$ 50 mil para trás até o dia 30</p></div>')
# 17/12 · dark
cover("1217-reel-segunda-8h", "dark", "Reel", "Segunda, 8h. O relatório da semana ainda não ficou pronto.", "ainda não ficou pronto.", kind="st", photo=("3184339", "center 40%"))
cover("1217-ig-mesmo-numero", "dark", "Carrossel", "Vendas, marketing e CRM no mesmo número. Todo dia.", "no mesmo número.",
      '<div class="card ui">' + "".join(f'<div class="between"><span class="small">{a}</span><span class="big" style="font-size:20px">{b}</span></div>' for a, b in (("CRM", "142 vendas"), ("Mídia paga", "168 conversões"), ("Financeiro", "131 pedidos"))) + '</div>')
# 18/12 · branco
cover("1218-ig-chatgpt-margem", "light", "IA", "O seu ChatGPT não sabe a sua margem.", "não sabe a sua margem.",
      f'<div class="card ui"><p class="small muted">Sem contexto do negócio e sem número oficial, toda resposta é achismo bem escrito.</p>{ai_row()}</div>')
cover("1218-meta-2027", "light", "Pergunta da semana", "Sua meta de 2027 vai nascer de qual número de 2026?", "qual número",
      '<div class="card ui">' + "".join(f'<div class="between"><span class="small">{a}</span><span class="small muted">{b}</span></div>' for a, b in (("Comercial", "número do CRM"), ("Financeiro", "número do ERP"), ("Marketing", "número da mídia"))) + '</div>')
# 19/12 · dark
cover("1219-mkt-comercial", "dark", "Diálogo de toda segunda", "Quando cada área tem um número, ninguém decide.", "ninguém decide.",
      '<div style="display:grid;gap:10px"><div class="q a">Marketing: “Batemos a meta de leads.”</div><div class="q b" style="justify-self:end">Comercial: “Faltou lead bom para vender.”</div></div>')
# 20/12 · branco
cover("1220-ig-oportunidades", "light", "Produto", "Onde a sua receita pode crescer. E onde ela trava.", "pode crescer.",
      '<div class="card ui"><div class="between"><span class="label">Oportunidade</span><span class="pill g">+23,2%</span></div><p class="big">Clientes novos: 186</p><div class="between" style="border-top:1px solid #EEF1EF;padding-top:10px"><span class="label">Gargalo</span><span class="pill r">margem Nordeste 18,9%</span></div></div>')
cover("1220-li-mesmo-numero", "light", "O que muda", "Vendas, marketing e CRM no mesmo número. Todo dia.", "no mesmo número.",
      '<div class="card ui">' + "".join(f'<div class="between"><span class="small">{a}</span><span class="big" style="font-size:20px">{b}</span></div>' for a, b in (("CRM", "142 vendas"), ("Mídia paga", "168 conversões"), ("Financeiro", "131 pedidos"))) + '</div>')
# 21/12 · dark
cover("1221-autodiagnostico", "dark", "Autodiagnóstico", "Em que nível sua empresa entra em 2027?", "entra em 2027?",
      '<div class="card ui">' + "".join(f'<div class="row"><span class="pill g">{n}</span><span class="small">{t}</span></div>' for n, t in (("1", "Planilha"), ("2", "Dashboard"), ("3", "Base única"), ("4", "Respostas com IA"))) + '</div>')
# 22/12 · branco
cover("1222-ig-excel", "light", "Número da semana", "90% da análise no financeiro ainda é feita no Excel.", "no Excel.",
      '<p class="small muted">Fonte: Pesquisa Anual do Uso de TI, FGVcia / FGV EAESP, 2025.</p>')
cover("1222-li-chatgpt-margem", "light", "IA", "O seu ChatGPT não sabe a sua margem.", "não sabe a sua margem.",
      f'<div class="card ui"><p class="small muted">Sem contexto do negócio e sem número oficial, toda resposta é achismo bem escrito.</p>{ai_row()}</div>')

if __name__ == "__main__":
    print(D.render("/home/claude/social-media/posts/2026-12/capas-tema"))
