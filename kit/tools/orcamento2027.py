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



D.CSS += ".gnum{font-family:'Plus Jakarta Sans';font-weight:800;font-size:132px;line-height:120px;letter-spacing:-0.06em;margin:0;color:#05131C}.gnum .g{color:#92C549}.lima-block{background:#92C549;color:#05131C;border-radius:14px;padding:14px 16px}"
B = '<span class="badge">Orçamento 2027 · Eficiência e IA</span>'
frame("orc-1", "fe", "light", f'''{B}<div class="mid" style="gap:14px"><p class="gnum">13,75<span class="g">%</span></p>
<p class="small muted">Selic ao ano. O Copom fechou 2026 sem cortar os juros.</p>
{title("Com juro alto, cada real da operação precisa render mais.", "render mais.", "h1")}</div>''')
frame("orc-2", "fe", "photo", f'''{B}<div class="card ui" style="margin-top:8px"><div class="between"><span class="label">Selic projetada para o fim de 2027</span><span class="pill r">13% ao ano</span></div><p class="small muted">Mediana do Boletim Focus de 7/12/2026.</p></div>
<div class="mid" style="justify-content:flex-end">{title("Dinheiro caro muda a pergunta do orçamento.", "muda a pergunta", "h1", "photo")}<p class="body" style="color:#E6ECEF">Não é onde gastar mais. É onde a receita trava.</p></div>''', photo=("3184292", "center 40%"))
frame("orc-3", "fe", "light", f'''{B}<div class="mid" style="gap:12px">{title("3 perguntas para o orçamento de 2027.", "3 perguntas", "h1")}
<div class="card ui"><div class="row"><span class="pill g">1</span><span class="small" style="font-weight:600;font-size:17px">Qual canal traz o cliente que paga?</span></div></div><div class="card ui"><div class="row"><span class="pill g">2</span><span class="small" style="font-weight:600;font-size:17px">Onde o desconto come a margem?</span></div></div><div class="card ui"><div class="row"><span class="pill g">3</span><span class="small" style="font-weight:600;font-size:17px">Quais oportunidades estão paradas no funil?</span></div></div></div>''')
frame("orc-4", "fe", "light", f'''{B}<div class="mid" style="gap:14px">{title("E a IA entra nessa conta.", "a IA entra", "h1")}
<div class="card ui"><div class="row" style="color:#C8372D;font-weight:600">↘ Onde a receita trava</div><p class="small muted">Desconto acima de 10% tirou 2,1 p.p. da margem do mês.</p></div>
<div class="card feat ui"><div class="row" style="color:#406500;font-weight:600">↗ Onde ela pode crescer</div><p class="small muted">22 contas usam mais de 90% do plano há 3 meses.</p></div>
<p class="small muted">Com números oficiais e o contexto do seu negócio, a IA mostra onde cada real rende mais.</p></div>''')
frame("orc-5", "fe", "lima", f'''<div class="mid" style="gap:18px">{title("Antes de fechar o orçamento de 2027, encontre onde a receita trava.", "", "h1", "lima")}
<p class="body" style="color:#1F3A12">Sem depender de time técnico. Em 14 dias, 3 oportunidades de receita. Ou devolvemos o valor.</p>{btn()}</div>''')
if __name__ == "__main__":
    print(D.render("/home/claude/social-media/posts/2027-01/orcamento-2027", "o.html"))
