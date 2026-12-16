# Série "4metrics em uso" (owner 2026-12-16): um carrossel por caso de uso, com os cards reais do site
# (Pergunte e Gargalos e oportunidades), capturados do site em 2x. Dias alternam claro e escuro.
import sys; sys.path.insert(0, "/home/claude/social-media/kit/tools")
import ds4m as D
from ds4m import frame, title, render
C = "/home/claude/social-media/kit/assets/casos-cards"
PH = D.PH
D.CSS += """
.cap{display:block;width:100%;filter:drop-shadow(0 18px 30px rgba(5,19,28,.22))}
.dark .cap{filter:drop-shadow(0 18px 36px rgba(0,0,0,.45))}
.toplogo{position:absolute;top:34px;right:32px;z-index:3}
.panel{position:absolute;left:32px;right:32px;border-radius:24px;overflow:hidden;background-size:cover;background-position:center}
.stack{position:absolute;left:44px;right:44px;display:flex;flex-direction:column;gap:10px}
.kicker{font-size:13px;line-height:18px;font-weight:600;letter-spacing:.12em;text-transform:uppercase;opacity:.75}
"""
def _photo_bg(pid, pos="center"):
    # título legível em qualquer foto: topo escuro, meio mais aberto, base escura
    return (f"background-image:linear-gradient(180deg,rgba(5,19,28,0.88) 0%,rgba(5,19,28,0.55) 38%,rgba(5,19,28,0.55) 60%,rgba(5,19,28,0.9) 100%),url(file://{PH}/{pid}.jpg);"
            f"background-size:cover,cover;background-position:center,{pos}")
D.photo_bg = _photo_bg
def capimg(f, w=None): return f'<img class="cap" src="file://{C}/{f}.png" style="{f"width:{w}px;" if w else ""}">'
def top(badge, th): return f'<span class="badge">{badge}</span><div class="toplogo">{D.logo(th)}</div>'

AREAS = [  # area, rótulo, título, destaque, foto Pergunte, foto Destaques, tema
 ("marketing", "Marketing", "Marketing que sabe onde mover a verba.", "mover a verba.", "3184292", "7213549"),
 ("vendas", "Vendas", "Vendas que sabe onde o funil trava.", "o funil trava.", "5439381", "3184465"),
 ("atendimento", "Atendimento", "Atendimento que vê a receita em jogo.", "a receita em jogo.", "8867431", "6804068"),
 ("financeiro", "Financeiro", "Financeiro com o número oficial, todo dia.", "o número oficial,", "669615", "7567443"),
 ("corporativo", "Corporativo", "A diretoria com respostas, não relatórios.", "respostas,", "3184339", "3183150"),
 ("revops", "RevOps", "RevOps com uma regra só para o funil.", "uma regra só", "7688460", "3184287"),
 ("customer-success", "Customer Success", "CS que vê quem pode sair e quem pode crescer.", "quem pode crescer.", "3182812", "5673488"),
 ("agencias-de-marketing", "Agências de Marketing", "Agências que provam resultado em venda.", "resultado em venda.", "3184360", "7688336"),
 ("plataformas-de-ia", "Plataformas de IA", "O seu agente de IA com o número oficial.", "o número oficial.", "7988079", "1181467"),
]

def carrossel(i, area, label, t, kw, p1, p2, th):
    n = f"{i+1:02d}-{area}"
    b = f"Caso de uso · {label}"
    tt = lambda: title(t, kw, "h1", th)
    if th == "photo":
        frame(f"{n}-1", "fe", "photo", f'''{top(b, "photo")}<div style="margin-top:18px">{tt()}</div>
<div class="stack" style="bottom:34px">{capimg(f"{area}-ask0-q")}{capimg(f"{area}-ask0-a")}</div>''', photo=(p1, "center 30%"), foot=False, glow=False)
    else:
        frame(f"{n}-1", "fe", th, f'''{top(b, th)}<div style="margin-top:18px">{tt()}</div>
<div class="panel" style="top:250px;bottom:32px;background-image:url(file://{PH}/{p1}.jpg)"></div>
<div class="stack" style="bottom:46px">{capimg(f"{area}-ask0-q")}{capimg(f"{area}-ask0-a")}</div>''', foot=False, glow=False)
    for k, (kick, sub, subkw) in enumerate([("Gargalo", "A 4metrics encontra sozinha onde a receita trava.", "onde a receita trava."),
                                             ("Oportunidade", "E mostra onde ela pode crescer.", "onde ela pode crescer.")]):
        body = f'''{top(b, th)}<div style="margin-top:18px">{title(sub, subkw, "h1", th)}</div>
<div class="stack" style="bottom:40px">{capimg(f"{area}-spot{k}")}</div>'''
        if th == "photo": frame(f"{n}-{k+2}", "fe", "photo", body, photo=(p2, "center"), foot=False, glow=False)
        else:
            frame(f"{n}-{k+2}", "fe", th, body.replace('<div class="stack"', f'<div class="panel" style="top:250px;bottom:32px;background-image:url(file://{PH}/{p2}.jpg)"></div><div class="stack"', 1), foot=False, glow=False)
    frame(f"{n}-4", "fe", "dark" if th == "photo" else th, f'''{top(b, "dark" if th == "photo" else th)}
<div style="position:absolute;left:32px;right:32px;top:50%;transform:translateY(-50%);display:flex;flex-direction:column;gap:22px">
{title("A 4metrics funcionando no seu negócio.", "no seu negócio.", "display", "dark" if th == "photo" else th)}
<p class="body muted">Com contexto, números oficiais e o próximo passo, para o seu time agir ou os seus agentes de IA executarem.</p>
{D.btn()}<span class="small muted">4metrics.com.br/casos-de-uso/{area}</span></div>''', foot=False)

ONLY = sys.argv[1:] or [a[0] for a in AREAS]
for i, a in enumerate(AREAS):
    if a[0] in ONLY:
        carrossel(i, *a, "light" if i % 2 == 0 else "photo")
print(render("/home/claude/social-media/posts/2027-01/casos-de-uso"))
