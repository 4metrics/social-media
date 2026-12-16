# CTA final dos carrosséis (lima): "Você só acessa. A gente constrói o resto."
import sys
sys.path.insert(0, "/home/claude/social-media/kit/tools")
import ds4m as D
from ds4m import frame, title, btn
def cta(name, extra="link na bio"):
    frame(name, "fe", "lima", f'''<div class="mid">{title("Você só acessa.<br>A gente constrói<br>o resto.", None, "display", "lima", "")}
<p class="body">Em 14 dias, a IA da 4metrics encontra 3 oportunidades de receita na sua empresa. Ou devolvemos o valor.</p>
<div style="display:flex;align-items:center;gap:14px">{btn()}<span class="body">{extra}</span></div></div>''', glow=False)
for n in sys.argv[1:] or ["2026-12-16-metrica-oficial-06"]: cta(n)

# outros CTAs finais dos carrosséis
P14 = "Em 14 dias, a IA da 4metrics encontra 3 oportunidades de receita na sua empresa. Ou devolvemos o valor."
def cta2(name, theme, t, kw, body=P14, badge=None, tail="Link na bio."):
    frame(name, "fe", theme, f'''<div class="mid">{title(t, kw, "display", theme)}
<p class="body muted">{body}</p>{btn()}<p class="small muted">{tail}</p></div>''', badge=badge)
if not sys.argv[1:]:
    cta2("2026-12-17-mesmo-numero-07", "light", "Quer ver isso com os seus dados?", "os seus dados?", badge="Benefícios")
    cta2("2026-12-20-oportunidades-gargalos-05", "dark", "Quais são as oportunidades e os gargalos da sua receita?", "oportunidades")
    cta2("2026-12-21-autodiagnostico-05", "dark", "Em que nível você está?", "nível", body="Comente o número. Ou agende uma conversa e a gente mostra o caminho até o nível 4.", tail="")
    frame("2026-12-27-planeje-2027-06", "fe", "lima", f'''<div class="mid">{title("Comece 2027 com a base pronta.", None, "display", "lima")}
<p class="body">{P14}</p><div style="display:flex;align-items:center;gap:14px">{btn()}<span class="body">link na bio</span></div></div>''', glow=False)
    print(D.render("/home/claude/out/cta-600", "cta.html"))
