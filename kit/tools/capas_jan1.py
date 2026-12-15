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



L="/home/claude/site-4metrics/src/assets/logos"
def lgo(p): return f'<span class="lg"><img src="file://{p}"></span>'
# 15/01 · dark
cover("0115-parceiros", "dark", "Parcerias", "Parceiros oficiais de quem faz a IA.", "quem faz a IA.",
      '<div class="card ui">' + "".join(f'<div class="row">{lgo(p)}<span class="small" style="font-weight:600">{n}</span></div>' for p, n in (("/home/claude/social-media/kit/logos/google-azul.svg","Google Cloud"),(AIL+"/gemini.svg","Gemini Enterprise"),(AIL+"/claude.svg","Claude Partner Network"))) + '<p class="small muted">Os seus números oficiais chegam a qualquer IA por uma conexão única (MCP).</p></div>')
# 16/01 · branco
cover("0116-caso-vendas", "light", "Caso de uso · Vendas", "Quais oportunidades estão paradas há mais tempo, e quanto valem?", "quanto valem?",
      '<div class="card feat ui"><div class="between"><span class="label">Oportunidades paradas há +15 dias</span><span class="pill r">+18</span></div><p class="big">63 · R$ 1,2 mi</p><p class="small muted">70% na etapa de negociação, sem próxima atividade no CRM.</p></div>')
# 17/01 · dark
cover("0117-caso-marketing", "dark", "Caso de uso · Marketing", "Por que o CPL subiu 18% este mês?", "subiu 18%",
      '<div class="card ui">' + "".join(f'<div class="between"><span class="small">{a}</span><span class="pill {c}">{b}</span></div>' for a,b,c in (("Investimento","R$ 84 mil · +9%","r"),("Leads","2.020 · −8%","r"),("CPL","R$ 41,60 · +18%","r"))) + '<p class="small muted">A queda está numa campanha: o remarketing perdeu 31% dos cliques depois da troca de criativo.</p></div>')
if __name__ == "__main__":
    print(D.render("/home/claude/social-media/posts/2027-01/capas-tema", "s3.html"))
