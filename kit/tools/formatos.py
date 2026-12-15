# 4 formatos de Reel da 4metrics (além de foto + cards):
# A História (ilustração no MIV), B Conversa no celular, C Antes × Depois, D Número que conta.
from reelkit import *

NAVY, GREEN, STRONG, LIGHT, RED = "#05131C", "#92C549", "#406500", "#EAF5DD", "#B42318"
D.CSS += """
.w{opacity:0;animation:rin .35s ease forwards}
@property --n{syntax:'<integer>';inherits:false;initial-value:0}
.cnt{--n:0;counter-reset:n var(--n);animation:cnt 1.6s cubic-bezier(.2,.7,.2,1) forwards;animation-delay:var(--cd,.2s)}
.cnt::after{content:counter(n)}
.giant{font-family:'Plus Jakarta Sans',sans-serif;font-weight:800;font-size:112px;line-height:112px;letter-spacing:-0.05em;margin:0;color:#05131C}
.giant .g{color:#92C549}
.phone{width:330px;margin:0 auto;border-radius:38px;background:#05131C;padding:12px;box-shadow:0 20px 50px rgba(5,19,28,.25)}
.screen{background:#F6F8F7;border-radius:28px;padding:18px 14px;min-height:470px;display:flex;flex-direction:column;gap:12px}
.bot{background:#fff;border:1px solid #E1E7E4;border-radius:16px 16px 16px 4px;padding:12px 14px;font-size:15px;line-height:21px;color:#05131C}
.kpi3{display:grid;grid-template-columns:1fr 1fr 1fr;gap:6px}.kpi3>div{background:#fff;border:1px solid #E1E7E4;border-radius:10px;padding:8px}
.kpi3 .v{font-family:'Plus Jakarta Sans';font-weight:700;font-size:16px;line-height:20px}.kpi3 .l{font-size:10.5px;line-height:13px;color:#4F5B63}
.split{display:grid;gap:12px}.side{border-radius:16px;padding:16px 18px;display:grid;gap:8px}
.side.sem{background:#F1F4F2;border:1px dashed #C9D2CD}.side.com{background:#fff;border:1.5px solid #92C549;box-shadow:0 0 24px rgba(146,197,73,.25)}
.illu{border-radius:18px;overflow:hidden;background:#EEF3EF}
.story{font-family:'Plus Jakarta Sans';font-weight:600;font-size:30px;line-height:39px;letter-spacing:-0.03em;color:#05131C}
.fact{border-left:6px solid #92C549;padding-left:18px}
"""
D.LUCIDE.update({"message": '<path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/>'})


def words(text, start=0.3, step=0.07, cls=""):
    out, t = [], start
    for w in text.split(" "):
        out.append(f'<span class="w" style="animation-delay:{t:.2f}s">{w}</span>')
        t += step
    return f'<span class="{cls}" data-end="{t + 0.4:.2f}">' + " ".join(out) + "</span>"


def counter(n, d=0.2):
    return f'<span class="cnt" style="--cd:{d}s;animation-name:cnt{n}"></span><style>@keyframes cnt{n}{{to{{--n:{n}}}}}</style>'


# ---------- ilustração (personagem no MIV, formas simples)
def person(x, y, s=1.0, shirt=NAVY, skin="#C98E6B", hair="#2B1D16", pose="sit"):
    arm = (f'<path d="M{x - 26*s} {y + 70*s} q-10 40 30 52" stroke="{shirt}" stroke-width="{14*s}" stroke-linecap="round" fill="none"/>' if pose == "type"
           else f'<path d="M{x + 26*s} {y + 66*s} q24 6 34 -24" stroke="{shirt}" stroke-width="{14*s}" stroke-linecap="round" fill="none"/>' if pose == "think"
           else "")
    return (f'<g><rect x="{x - 34*s}" y="{y + 44*s}" width="{68*s}" height="{90*s}" rx="{30*s}" fill="{shirt}"/>'
            f'<circle cx="{x}" cy="{y + 18*s}" r="{24*s}" fill="{skin}"/>'
            f'<path d="M{x - 25*s} {y + 14*s} a25 25 0 0 1 50 0 q-12 -10 -25 -8 q-14 -2 -25 8z" fill="{hair}"/>{arm}</g>')


def desk(content="", mood=""):
    """A desk scene: person on the left, a big monitor with `content` (svg inside 200x130 at 300,60)."""
    p = person(120, 70, 1.15, pose=("think" if mood == "think" else "type"))
    q = ('<g style="opacity:0;animation:rin .5s ease forwards;animation-delay:.9s"><circle cx="180" cy="52" r="18" fill="#fff" stroke="#D5DBD7"/>'
         f'<text x="180" y="60" font-size="22" font-family="Plus Jakarta Sans" font-weight="800" text-anchor="middle" fill="{STRONG}">?</text></g>') if mood == "think" else ""
    return f'''<div class="illu"><svg viewBox="0 0 500 270" width="100%">
<rect width="500" height="270" fill="#EEF3EF"/><circle cx="430" cy="40" r="70" fill="{LIGHT}"/>
<rect x="0" y="214" width="500" height="56" fill="#DDE6E0"/><rect x="40" y="206" width="440" height="12" rx="6" fill="#C9D2CD"/>
<rect x="280" y="44" width="210" height="146" rx="12" fill="{NAVY}"/><rect x="288" y="52" width="194" height="126" rx="7" fill="#fff"/>
<g transform="translate(296,60)">{content}</g><rect x="372" y="190" width="26" height="18" fill="{NAVY}"/>
{p}{q}</svg></div>'''


def mon_kpi(label, value, color=STRONG, bars=(30, 44, 38, 52, 60, 58), bar=GREEN):
    bs = "".join(f'<rect x="{8 + i * 28}" y="{106 - h}" width="18" height="{h}" rx="3" fill="{bar}" style="opacity:0;animation:rin .4s ease forwards;animation-delay:{0.4 + i * 0.12:.2f}s"/>' for i, h in enumerate(bars))
    return f'<text x="6" y="14" font-size="10" font-family="Inter" fill="#4F5B63">{label}</text><text x="6" y="38" font-size="22" font-family="Plus Jakarta Sans" font-weight="700" fill="{color}">{value}</text>{bs}'


def mon_chat():
    return (f'<rect x="70" y="8" width="104" height="24" rx="10" fill="{NAVY}"/><rect x="78" y="16" width="70" height="4" rx="2" fill="#fff" opacity=".8"/><rect x="78" y="23" width="50" height="4" rx="2" fill="#fff" opacity=".5"/>'
            f'<g style="opacity:0;animation:rin .4s ease forwards;animation-delay:1s"><rect x="4" y="40" width="140" height="56" rx="10" fill="#fff" stroke="#D5DBD7"/><rect x="14" y="52" width="100" height="5" rx="2" fill="{GREEN}"/><rect x="14" y="64" width="120" height="4" rx="2" fill="#C9D2CD"/><rect x="14" y="74" width="90" height="4" rx="2" fill="#C9D2CD"/></g>')


# ---------- A. História
def historia(sc):
    """sc: list of (kind, data). kinds: ('cena', (text, illu_html)), ('resposta', (q, a, kpis)), ('fato', (label, text)), ('passo', (text, risk))."""
    out = []
    for kind, v in sc:
        if kind == "cena":
            text, il = v
            out.append(("light", f'<div class="mid" style="gap:22px">{AN(il)}{AN(f"<p class=\"story\">{text}</p>")}</div>', None))
        elif kind == "pergunta":
            text, il = v
            out.append(("light", f'<div class="mid" style="gap:22px">{AN(il)}<div class="bubble" style="justify-self:start;font-size:19px;line-height:26px">{words(text, 0.9)}</div></div>', None))
        elif kind == "resposta":
            out.append(("light", resposta_card(*v), None))
        elif kind == "fato":
            label, text = v
            out.append(("light", f'<div class="mid" style="gap:16px">{AN(f"<span class=\"badge\">{label}</span>")}{AN(f"<p class=\"story\">{text}</p>")}</div>', None))
        elif kind == "passo":
            out.append(("light", passo_card(*v), None))
    out.append(cta())
    return out


def kpis_html(kpis):
    return '<div class="kpi3">' + "".join(
        f'<div><p class="v" style="color:{RED if k.get("direction") == "down" else NAVY}">{k["value"]}</p><p class="l">{k["label"]}</p></div>' for k in kpis[:3]) + "</div>"


def resposta_card(q, a, kpis):
    return f'''<div class="mid" style="gap:14px">{AN(f'<div class="bubble">{q}</div>')}
{AN(f'<div class="card ui"><div class="row">{mark(18)}<span class="label">4metrics</span></div><p class="t15" style="font-size:18px;line-height:26px">{a}</p></div>')}
{AN(kpis_html(kpis))}</div>'''


RISK = {"baixo": ("Risco baixo · aplicar já", "g"), "médio": ("Risco médio · testar 7 dias", "s"), "alto": ("Risco alto · testar em parte", "r")}


def passo_card(text, risk):
    lab, c = RISK[risk]
    return f'''<div class="mid" style="gap:16px">{AN(title("O próximo passo.", "próximo passo.", "h1"))}
{AN(f'<div class="card feat ui"><span class="label">Próximo passo</span><p class="t15" style="font-size:19px;line-height:27px">{text}</p><div><span class="pill {c}">{lab}</span></div></div>')}
{AN('<p class="t13">Para o seu time agir ou para o seu agente de IA executar, com a sua aprovação.</p>')}</div>'''


# ---------- B. Conversa no celular
def conversa(q, a, kpis, behind, nxt, risk):
    lab, c = RISK[risk]
    tq = 0.3 + 0.07 * len(q.split()) + 0.4
    s1 = ("light", f'''<div class="mid" style="gap:16px">{AN('<span class="badge">Pergunte à 4metrics</span>')}
<div class="phone"><div class="screen"><div class="row">{mark(18)}<span class="label">Pergunte</span></div>
<div class="bubble" style="font-size:16px">{words(q, 0.5)}</div>
<div class="bot" style="opacity:0;animation:rin .5s ease forwards;animation-delay:{tq + 0.5:.2f}s">{a}</div>
<div style="opacity:0;animation:rin .5s ease forwards;animation-delay:{tq + 1.3:.2f}s" data-end="{tq + 2.2:.2f}">{kpis_html(kpis)}</div></div></div></div>''', None)
    s2 = ("light", f'''<div class="mid" style="gap:16px">
<div class="phone"><div class="screen"><div class="row">{mark(18)}<span class="label">Pergunte</span></div>
<div class="bubble" style="font-size:14px;opacity:.6">{q}</div>
{AN(f'<div class="bot"><b>Por trás do número:</b> {behind}</div>', 0.3)}
{AN(f'<div class="bot" style="border-color:#92C549;box-shadow:0 0 18px rgba(146,197,73,.3)"><b>Próximo passo:</b> {nxt}<div style="margin-top:8px"><span class="pill {c}">{lab}</span></div></div>', 1.6)}</div></div></div>''', None)
    return [s1, s2, cta()]


# ---------- C. Antes × Depois
def antes_depois(sem, com, extra, nxt, risk):
    lab, c = RISK[risk]
    s1 = ("light", f'''<div class="mid" style="gap:14px">{AN(title("Antes e depois da 4metrics.", "depois", "h1"))}
{AN(f'<div class="side sem"><div class="row" style="color:{RED}">{ico("x", 18)}<span class="label" style="color:{RED}">Sem a 4metrics</span></div><p class="t15" style="font-size:18px;line-height:26px">{sem}</p></div>')}
{AN(f'<div class="side com"><div class="row" style="color:{STRONG}">{ico("check", 18)}<span class="label" style="color:{STRONG}">Com a 4metrics</span></div><p class="t15" style="font-size:18px;line-height:26px">{com}</p></div>', 2.2)}</div>''', None)
    s2 = ("light", f'''<div class="mid" style="gap:16px">{AN('<span class="badge">Por trás do número</span>')}{AN(f'<p class="story">{extra}</p>')}</div>''', None)
    return [s1, s2, ("light", passo_card(nxt, risk), None), cta()]


# ---------- D. Número que conta
def numero(prefix, n, suffix, sub, fatos, nxt=None, risk=None):
    s1 = ("light", f'''<div class="mid" style="gap:18px" data-end="2.2"><p class="giant">{prefix}{counter(n)}<span class="g">{suffix}</span></p>
{AN(f'<p class="story">{sub}</p>', 1.9)}</div>''', None)
    out = [s1]
    for f in fatos:
        out.append(("light", f'<div class="mid" style="gap:16px">{AN("<span class=\"badge\">Por trás do número</span>")}{AN(f"<p class=\"story fact\">{f}</p>")}</div>', None))
    if nxt:
        out.append(("light", passo_card(nxt, risk), None))
    out.append(cta())
    return out
