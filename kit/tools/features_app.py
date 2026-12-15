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


L = "/home/claude/site-4metrics/src/assets/logos"
def lg(p): return f'<span class="lg"><img src="file://{p}"></span>'
D.CSS += ".colx{display:grid;grid-template-columns:1fr 1fr;gap:10px}"

# 23/01 · dark · cérebro da receita
frame("0123-cerebro-receita", "fe", "dark", '<span class="badge">Posicionamento</span><div class="mid" style="gap:16px">'
      + title("Outras IAs sabem o que a sua empresa disse. A 4metrics sabe quanto ela faturou.", "quanto ela faturou.", "h1", "dark")
      + '<div class="colx"><div class="card ui"><span class="label">IA sobre documentos</span><p class="small">Resume reuniões e textos.</p><p class="small" style="color:#F97066">Sem número oficial.</p></div>'
      + '<div class="card ui" style="border-color:#92C549"><span class="label" style="color:#92C549">4metrics</span><p class="small">Métricas oficiais, contexto e permissões.</p><p class="small" style="color:#92C549">Onde a receita trava.</p></div></div></div>')

B = '<span class="badge">Placar de decisões</span>'
frame("0124-placar-1", "fe", "light", B + '<div class="mid" style="gap:16px">' + title("A IA sugeriu. O time fez. A receita mudou?", "A receita mudou?", "display")
      + '<p class="body muted">Na 4metrics, cada próximo passo tem placar.</p></div>')
rows = "".join(f'<div class="card ui"><div class="between"><span class="small" style="font-weight:600">{t}</span><span class="pill {c}">{s}</span></div></div>'
               for t, s, c in (("Limitar o desconto da Loja Centro a 10%", "executado", "g"), ("Ligar para os 22 orçamentos parados", "parcial", "g"), ("Pausar a campanha de cadastro", "descartado", "r")))
frame("0124-placar-2", "fe", "light", B + '<div class="mid" style="gap:12px">' + title("Cada passo fica registrado.", "registrado.", "h1") + rows + '</div>')
frame("0124-placar-3", "fe", "light", B + '<div class="mid" style="gap:12px">' + title("E o efeito aparece no número oficial.", "no número oficial.", "h1")
      + '<div class="card feat ui"><span class="label">Margem bruta · Loja Centro</span><div class="between"><span class="small muted">Antes</span><span class="big">31,9%</span></div>'
      + '<div class="between"><span class="small muted">Depois</span><span class="big" style="color:#406500">35,2%</span></div><div><span class="pill g">melhorou</span></div></div>'
      + '<p class="small muted">Com base pequena, o placar avisa que ainda não dá para concluir.</p></div>')
frame("0124-placar-4", "fe", "lima", '<div class="mid" style="gap:18px">' + title("IA que não só sugere. Mostra se valeu.", "", "h1", "lima")
      + '<p class="body" style="color:#1F3A12">Em 14 dias, 3 oportunidades de receita. Ou devolvemos o valor.</p>' + btn() + '</div>')

# 30/01 · branco · reunião pronta
frame("0130-reuniao-pronta", "fe", "light", '<span class="badge">Rotina</span><div class="mid" style="gap:14px">'
      + title("Segunda, 8h. A pauta da reunião de resultado já chegou.", "já chegou.", "h1")
      + '<div class="card ui"><div class="row">' + lg(L + "/whatsapp-color.svg") + '<div><p class="small muted">4metrics · segunda, 8h</p><p class="small" style="font-weight:600">Pauta da semana</p></div></div>'
      + '<p class="small">1. O que mudou: receita +12,4%, margem −2,1 p.p.</p><p class="small">2. Por quê: desconto de 14% na Loja Centro.</p><p class="small">3. Próximos passos: 3, cada um com o risco.</p></div>'
      + '<p class="small muted">Montada com as leituras salvas e os números oficiais.</p></div>')

# 31/01 · dark · controle de uso da IA
uso = "".join(f'<div class="between"><span class="small">{a}</span><span class="small muted">{b}</span></div>'
              for a, b in (("Ana · Claude", "Receita por loja · 09:12"), ("Bruno · ChatGPT", "CAC por canal · 10:40"), ("Carla · Gemini", "Margem bruta · 11:05")))
frame("0131-controle-ia", "fe", "dark", '<span class="badge">Segurança</span><div class="mid" style="gap:14px">'
      + title("Você sabe quem perguntou o quê para a sua IA?", "quem perguntou o quê", "h1", "dark")
      + '<div class="card ui"><div class="between"><span class="label">Uso de IA hoje</span><span class="pill g">62% do limite</span></div>' + uso
      + '<div class="row">' + "".join(lg(f"{AIL}/{a}.svg") for a in ("openai", "claude", "gemini", "copilot")) + '</div></div></div>')

if __name__ == "__main__":
    print(D.render("/home/claude/social-media/posts/2027-01/features-app", "f.html"))
