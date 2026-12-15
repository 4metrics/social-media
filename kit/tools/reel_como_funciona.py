# Reel "Como funciona a 4metrics" (owner 2026-12-15): o diagrama do post "Menos dashboard. Mais respostas." se monta tela a tela.
# Texto das telas aprovado pelo Gabriel em 15/12/2026 (tela 8 organizada por Claude, a pedido dele).
import math, json, sys
sys.path.insert(0, "/home/claude/social-media/kit/tools")
from reelkit import *
import ds4m as D

LU = json.load(open("/home/claude/social-media/kit/tools/lucide_extra.json"))
CROPS = "/home/claude/social-media/kit/assets/plataforma-v3/crops"
KOMMO = "/home/claude/social-media/kit/assets/logos-extra/kommo.svg"
def lu(n, c, s=22): return f'<svg viewBox="0 0 24 24" width="{s}" height="{s}" fill="none" stroke="{c}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{LU[n]}</svg>'

D.CSS += """
.pp{opacity:0;animation:pin .55s cubic-bezier(.2,.8,.2,1.2) forwards}
@keyframes pin{from{opacity:0;transform:scale(.6)}to{opacity:1;transform:none}}
.fa{opacity:0;animation:fin .6s ease forwards}@keyframes fin{to{opacity:1}}
.cv{opacity:0;animation:pin .45s cubic-bezier(.2,.8,.2,1.2) forwards,conv .7s cubic-bezier(.6,0,.4,1) forwards}
@keyframes conv{from{opacity:1;transform:none}to{opacity:0;transform:translate(var(--dx),var(--dy)) scale(.2)}}
.dia{position:absolute;left:0;right:0;top:318px;height:452px;transform:scale(.88);transform-origin:50% 0}
.dia .pos{position:absolute}
.dia .ch{background:#fff;border:1px solid #D5E6C0;border-radius:6px;padding:3px 8px;font-family:Inter,sans-serif;font-size:11px;line-height:15px;font-weight:600;color:#05131C;white-space:nowrap}
.dia .nd{display:flex;flex-direction:column;align-items:center;gap:5px;width:150px}
.dia .nd .b{width:52px;height:52px;border-radius:14px;display:flex;align-items:center;justify-content:center;box-shadow:0 10px 24px rgba(5,19,28,.12)}
.dia .nd .b.w{background:#fff;border:1px solid #E1E7E4}
.dia .nd .b.n{background:#92C549;box-shadow:0 0 0 6px rgba(146,197,73,.22),0 12px 28px rgba(64,101,0,.25)}
.dia .nd p{margin:0;font-family:Inter,sans-serif;font-size:12px;line-height:15px;font-weight:600;color:#05131C;text-align:center;background:#fff;border-radius:4px;padding:1px 5px}
.dia .nd .sub{white-space:nowrap;font-family:Inter,sans-serif;font-size:11px;line-height:14px;font-weight:500;color:#4F5B63;background:#fff;border-radius:4px;padding:0 5px}
.dia .core{width:118px;height:118px;border-radius:999px;background:#fff;color:#05131C;border:1px solid #D5E6C0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:7px;text-align:center;font-family:Inter,sans-serif;font-size:12px;font-weight:600;line-height:15px;box-shadow:0 0 0 10px rgba(146,197,73,.18),0 20px 50px rgba(5,19,28,.18)}
.dia .q{display:flex;gap:6px;align-items:flex-start;background:#fff;border:1px solid #92C549;border-radius:12px 12px 12px 2px;padding:6px 10px;font-family:Inter,sans-serif;font-size:11px;line-height:15px;font-weight:600;color:#05131C;box-shadow:0 8px 20px rgba(5,19,28,.10);white-space:nowrap}
.dia .lgr{width:58px;height:58px;border-radius:999px;background:#fff;border:1px solid #E1E7E4;display:flex;align-items:center;justify-content:center;box-shadow:0 6px 18px rgba(5,19,28,.10);font-family:Inter,sans-serif;font-size:12px;font-weight:700;color:#406500}
.dia .lgr img{width:30px;height:30px}
.below{position:absolute;left:32px;right:32px;top:728px;display:flex;flex-direction:column;align-items:center;gap:10px}
.shot{border-radius:14px;overflow:hidden;border:1px solid #E1E7E4;box-shadow:0 20px 50px rgba(5,19,28,.16);background:#fff}.shot img{display:block;width:100%}
.top{position:absolute;left:32px;right:32px;top:120px;display:flex;flex-direction:column;gap:14px}
.ui2{display:flex!important;flex-direction:column;gap:8px;align-items:stretch;height:auto!important}.ui2>*{margin:0!important;flex:none}.ui2>span{align-self:flex-start}
.chipx{display:inline-flex;align-items:center;gap:6px;background:#fff;border:1px solid #D5E6C0;border-radius:6px;padding:5px 10px;font-size:13px;font-weight:600;color:#05131C}
"""

W_, H_, CX, CY = 540, 452, 270, 206
A1, B1, A2, B2 = 148, 96, 206, 164
LN = "#92C549"
CTX = ["Contexto do negócio", "Regras do negócio", "Metas", "Permissões", "Fontes conectadas", "Aprendizados"]
FEATS = [("sparkles", "Pergunte"), ("trending-up", "Gargalos e<br>oportunidades"), ("list-checks", "Próximos passos"),
         ("bot", "Na sua IA, via MCP"), ("bell-ring", "Envios e alertas"), ("layout-dashboard", "Painéis oficiais")]
P = lambda a, b, k, off: (CX + a * math.cos(2 * math.pi * k / 6 + off), CY + b * math.sin(2 * math.pi * k / 6 + off))
PC = [P(A1, B1, k, -math.pi / 2 + math.pi / 6) for k in range(6)]
PN = [P(A2, B2, k, -math.pi / 2) for k in range(6)]


def dia(show, new=None, ghost=False):
    """show: set of parts; new: {part: delay} parts that animate in. Parts: ring, core, f0..f5, p01, p12, p23, q, sub."""
    new = new or {}
    allp = set(show) | set(new)
    def wrap_svg(part, inner):
        if part in new: return f'<g class="fa" style="animation-delay:{new[part]}s">{inner}</g>'
        return inner if part in allp else ""
    def wrap(part, left, top, tf, inner):
        if part not in allp: return ""
        c = f'<div class="pp" style="animation-delay:{new[part]}s">{inner}</div>' if part in new else inner
        return f'<div class="pos" style="left:{left:.0f}px;top:{top:.0f}px;transform:{tf}">{c}</div>'
    svg = f'<svg width="{W_}" height="{H_}" style="position:absolute;left:0;top:0">'
    ring = (f'<ellipse cx="{CX}" cy="{CY}" rx="{A1}" ry="{B1}" fill="rgba(146,197,73,.07)" stroke="{LN}" stroke-opacity=".45"/>'
            f'<ellipse cx="{CX}" cy="{CY}" rx="{A2}" ry="{B2}" fill="none" stroke="{LN}" stroke-opacity=".35" stroke-dasharray="3 6"/>'
            + "".join(f'<line x1="{CX}" y1="{CY}" x2="{a:.1f}" y2="{b:.1f}" stroke="{LN}" stroke-opacity=".55" stroke-width="1.2"/><circle cx="{a:.1f}" cy="{b:.1f}" r="3" fill="{LN}"/>' for a, b in PC))
    svg += wrap_svg("ring", ring)
    for k, (x, y) in enumerate(PN):
        sp = "".join(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{PC[j][0]:.1f}" y2="{PC[j][1]:.1f}" stroke="{LN}" stroke-opacity=".55" stroke-width="1.2"/>' for j in (k, (k - 1) % 6))
        svg += wrap_svg(f"f{k}", sp)
    for k in (0, 1, 2):
        (x0, y0), (x1, y1) = PN[k], PN[k + 1]
        svg += wrap_svg(f"p{k}{k+1}", f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="{LN}" stroke-opacity=".9" stroke-width="1.6"/>')
    svg += "</svg>"
    h = svg
    h += wrap("core", CX, CY, "translate(-50%,-50%)", f'<div class="core"><img src="file://{D.LOGOS}/4metrics-simbolo.svg" style="height:22px">Métricas<br>oficiais</div>')
    if "ring" in allp:
        for i, (t, (x, y)) in enumerate(zip(CTX, PC)):
            d = new.get("ring")
            inner = f'<span class="ch">{t}</span>'
            c = f'<div class="pp" style="animation-delay:{d + 0.25 + i * 0.18:.2f}s">{inner}</div>' if d is not None else inner
            h += f'<div class="pos" style="left:{x:.0f}px;top:{y:.0f}px;transform:translate(-50%,-50%)">{c}</div>'
    for k, ((ic, name), (x, y)) in enumerate(zip(FEATS, PN)):
        hl = k in (0, 1, 2, 3)
        sub = '<span class="sub">Seu time age ou seus agentes executam</span>' if (k == 3 and "sub" in allp) else ""
        inner = f'<div class="nd"><span class="b {"n" if hl else "w"}">{lu(ic, "#05131C" if hl else "#406500")}</span><p>{name}</p>{sub}</div>'
        h += wrap(f"f{k}", x, y, "translate(-50%,-26px)", inner)
    x0, y0 = PN[0]
    h += wrap("q", x0 + 40, y0 - 40, "none", f'<div class="q">{lu("sparkles", "#406500", 13)}<span>Onde a receita trava?<br>E onde pode crescer?</span></div>')
    op = "opacity:.14;" if ghost else ""
    return f'<div class="dia" style="{op}">{h}</div>'


def top(t, kw, d=0.0, badge=None):
    b = AN(f'<span class="badge">{badge}</span>', d) if badge else ""
    return f'<div class="top">{b}{AN(title(t, kw, "h1", "light"), d + (0.25 if badge else 0))}</div>'


def below(inner, d):
    return f'<div class="below">{AN(inner, d)}</div>'


def shot(f, w): return f'<div class="shot" style="width:{w}px"><img src="file://{CROPS}/{f}.png"></div>'


TD = '<svg viewBox="0 0 24 24" width="13" height="13" fill="none" stroke="#B42318" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><polyline points="22 17 13.5 8.5 8.5 13.5 2 7"/><polyline points="16 17 22 17 22 11"/></svg>'
CK = '<svg viewBox="0 0 24 24" width="12" height="12" fill="none" stroke="#05131C" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M20 6 9 17l-5-5"/></svg>'
AR = '<svg viewBox="0 0 24 24" width="12" height="12" fill="none" stroke="#fff" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14"/><path d="m12 5 7 7-7 7"/></svg>'
CL = '<svg viewBox="0 0 24 24" width="12" height="12" fill="none" stroke="#4F5B63" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><path d="m9 12 2 2 4-4"/></svg>'
# Cards da plataforma recriados em HTML (mesmo texto e estilo dos prints reais), para ficarem nítidos no vídeo
GARGALO = (f'<div class="ui2" style="width:430px;padding:14px 16px;border-radius:14px;background:#fff;border:1px solid #E1E7E4;box-shadow:0 20px 50px rgba(5,19,28,.16)">'
           f'<div class="row" style="gap:8px"><span style="display:inline-flex;align-items:center;gap:4px;border:1px solid #F3C9C4;background:#FDF0EE;color:#05131C;border-radius:999px;padding:2px 9px;font-size:12px;font-weight:600">{TD}Gargalo</span>'
           f'<span style="display:inline-flex;align-items:center;gap:5px;font-size:12px;color:#4F5B63"><i style="width:6px;height:6px;border-radius:9px;background:#C8372D;display:block"></i>Crítico</span></div>'
           f'<p style="font-size:15px;line-height:20px;font-weight:600;color:#05131C">Queda de 31,3% na receita de origem Orgânica</p>'
           f'<p style="font-size:13px;line-height:18px;color:#4F5B63">→ No Shopify, cadastrar novas palavras-chave de busca orgânica…</p></div>')
PASSO = (f'<div class="ui2" style="width:300px;background:#F1F8E8;border:1px solid #B9DC8E;border-radius:14px;padding:14px 16px;box-shadow:0 20px 50px rgba(5,19,28,.16)">'
         f'<div class="row" style="gap:8px"><span style="width:20px;height:20px;border-radius:999px;background:#5E8E2A;display:inline-flex;align-items:center;justify-content:center">{AR}</span>'
         f'<span style="font-size:12px;font-weight:700;letter-spacing:.04em;color:#406500">PRÓXIMO PASSO</span></div>'
         f'<span style="justify-self:start;display:inline-flex;align-items:center;gap:5px;background:#fff;border:1px solid #D5E6C0;border-radius:999px;padding:3px 10px;font-size:12px;font-weight:500;color:#05131C">{CK}Aplicar já</span>'
         f'<p style="font-size:14px;line-height:20px;font-weight:500;color:#05131C">No RD Station CRM, extrair a lista de negócios que estão parados na etapa de Avaliação agendada há mais de 3 dias para que as consultoras façam contato ativo de confirmação e medir a taxa de comparecimento em 7 dias.</p>'
         f'<p style="font-size:12px;color:#4F5B63">4.833 negócios em Avaliação feita</p>'
         f'<span style="display:inline-flex;align-items:center;gap:5px;font-size:12px;color:#4F5B63">{CL}Fiz este passo</span></div>')

def end(t): return f'<i data-end="{t}"></i>'


ALL = {"ring", "core", "f0", "f1", "f2", "f3", "f4", "f5", "p01", "p12", "p23", "q", "sub"}
S = []
# 1 · Gancho
S.append(("light", f'''<div class="top" style="top:300px;gap:18px">{AN('<span class="badge" style="align-self:flex-start">A nova forma de trabalhar com dados</span>', 0.1)}
{AN('<h1 class="display">Menos dashboard.</h1>', 0.5)}{AN(title("Mais respostas.", "Mais respostas.", "display", "light"), 1.3)}</div>{end(2.2)}''', None))

# 2 · Fontes, conectadas -> convergem para o centro
# owner 2026-12-15: sem SAP e TOTVS; entram RD Station, Omie e Sankhya (sem arquivo de logo do Sankhya: vai o nome)
logos = [f"{L}/hubspot-color.svg", "/home/claude/social-media/kit/assets/logos-extra/rd-station.svg", f"{L}/meta-color.svg", f"{L}/googleads-color.svg", f"{L}/shopify-color.svg", KOMMO, "/home/claude/social-media/kit/assets/logos-extra/omie.svg", "TXT:Sankhya", None]
lg = ""
for i, f in enumerate(logos):
    ang = -math.pi / 2 + 2 * math.pi * i / len(logos)
    x, y = CX + 200 * math.cos(ang), CY + 160 * math.sin(ang)
    inner = ('<span style="font-size:10px;font-weight:700;color:#05131C">Sankhya</span>' if f == "TXT:Sankhya" else f'<img src="file://{f}">') if f else "+50"
    lg += (f'<div class="pos" style="left:{x:.0f}px;top:{y:.0f}px;transform:translate(-50%,-50%)">'
           f'<div class="lgr cv" style="--dx:{CX - x:.0f}px;--dy:{CY - y:.0f}px;animation-delay:{2.7 + i * 1.12:.2f}s,13.6s">{inner}</div></div>')
S.append(("light", f'''{top("Seus sistemas, conectados.", "conectados.")}
<div class="dia">{lg}<div class="pos" style="left:{CX}px;top:{CY}px;transform:translate(-50%,-50%)"><div class="pp" style="animation-delay:14.0s"><div class="core"><img src="file://{D.LOGOS}/4metrics-simbolo.svg" style="height:22px">Métricas<br>oficiais</div></div></div></div>
{below('<p class="body" style="text-align:center;color:#4F5B63">E mais de 50 fontes de dados.</p>', 11.9)}{end(14.4)}''', None))

# 3 · Centro
S.append(("light", f'''{top("A 4metrics transforma tudo em métricas oficiais.", "métricas oficiais.")}
{dia({"core"}, {"ring": 0.4})}{end(2.4)}''', None))

# 4 · Pergunta
S.append(("light", f'''{top("Você pergunta.", "pergunta.")}
{dia({"core", "ring"}, {"f0": 0.5, "q": 1.1})}{end(1.8)}''', None))

# 5 · Resposta
S.append(("light", f'''{top("A IA encontra gargalos e oportunidades.", "gargalos e oportunidades.")}
{dia({"core", "ring", "f0", "q"}, {"p01": 0.5, "f1": 0.8})}
{below(GARGALO, 1.4)}''', None))

# 6 · Ação
S.append(("light", f'''{top("E entrega o próximo passo.", "o próximo passo.")}
{dia({"core", "ring", "f0", "q", "p01", "f1"}, {"p12": 0.5, "f2": 0.8})}
<div style="position:absolute;left:20px;top:575px">{AN(PASSO, 1.4)}</div>''', None))

# 7 · Execução
ais = '<div class="row" style="gap:10px;justify-content:center">' + "".join(f'<span class="lg"><img src="file://{AIL}/{a}.svg"></span>' for a in ("claude", "openai", "gemini", "copilot")) + "</div>"
S.append(("light", f'''{top("Na sua IA, via MCP. Seu time age ou seus agentes executam.", "Seu time age ou seus agentes executam.")}
{dia({"core", "ring", "f0", "q", "p01", "f1", "p12", "f2"}, {"p23": 0.6, "f3": 0.9, "sub": 0.9})}
{below(ais, 1.5)}''', None))

# 8 · Visão geral
chips = '<div class="row" style="gap:8px;flex-wrap:wrap;justify-content:center">' + "".join(f'<span class="chipx">{lu(i, "#406500", 15)}{t}</span>' for i, t in (("layout-dashboard", "Na plataforma"), ("bot", "Na sua IA, via MCP"), ("users", "Nos seus agentes"))) + "</div>"
S.append(("light", f'''{top("Tudo no mesmo número oficial.", "número oficial.")}
{dia(ALL - {"f4", "f5"}, {"f4": 0.5, "f5": 0.7})}
<div class="below" style="gap:12px">{AN('<p class="body" style="text-align:center;font-weight:600">Os especialistas da 4metrics constroem.<br><span style="color:#406500">Você só usa.</span></p>', 1.3)}{AN(chips, 1.8)}</div>''', None))

# 9 · CTA
S.append(("lima", f'''<div class="top" style="top:330px;gap:22px;align-items:flex-start">{AN(title("Agende uma conversa.", "", "display", "lima"), 0.5)}{AN('<p class="h2" style="color:#1F3A12">Link na bio.</p>', 1.0)}</div>{end(1.8)}''', None))

import reelkit, re, subprocess
NARR = "/home/claude/out/reels-como-funciona/narr2.mp3"  # narração inteira regravada mais devagar (speed 0.88)
SEG = [(0.03, 5.68), (7.23, 20.92), (22.79, 26.73), (28.45, 32.57), (34.33, 37.99), (39.68, 41.55), (43.16, 51.03), (53.00, 59.34), (61.13, 63.79)]
LEAD = 0.3
# tela 2 regravada (owner 2026-12-15): "SAP" se fala "sapi" e "TOTVS" se fala "tótus"
# telas 5 e 7 regravadas: "IA" se fala "iá"
IA = "/home/claude/out/reels-como-funciona/narr-ia.mp3"
SRC = {}

def anim_of(h):
    v = [float(x) for x in re.findall(r'data-d="([\d.]+)"', h)] + [float(x) for x in re.findall(r'data-end="([\d.]+)"', h)]
    return (max(v) if v else 0) + 0.8

# cada cena dura o suficiente para a narração dela (fala começa LEAD s após o corte)
READS, STARTS, t0 = [], [], 0.0
for k, (th, body, ph) in enumerate(S):
    need = LEAD + (SEG[k][1] - SEG[k][0]) + 0.6
    a = anim_of(body)
    if need - a > 4.2:
        body += f'<i data-end="{need - 4.2 - 0.8:.2f}"></i>'; S[k] = (th, body, ph); a = anim_of(body)
    r = min(max(need - a, 1.6), 4.2)
    READS.append(r)
    n = int(round(a * 30)); dur = a + r
    STARTS.append(t0); t0 += n / 30 + round((dur - n / 30) * 30) / 30
_it = iter(READS)
reelkit.visible_words = lambda h: int(round(next(_it) * 3 * 1000)) / 1000 * 1  # read = words/3

def build_narr(out):
    ins, fl = [], []
    for k, (a, b) in enumerate(SEG):
        src = SRC.get(k, NARR)
        ins += ["-ss", f"{max(a - 0.05, 0):.2f}", "-to", f"{b + 0.15:.2f}", "-i", src]
        d = int((STARTS[k] + LEAD) * 1000)
        fl.append(f"[{k}:a]aresample=48000,adelay={d}|{d}[n{k}]")
    fl.append("".join(f"[n{k}]" for k in range(len(SEG))) + f"amix=inputs={len(SEG)}:normalize=0[a]")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *ins, "-filter_complex", ";".join(fl), "-map", "[a]", "-ac", "2", out], check=True)
    return out

_mix = reelkit.trilha4m.mix
reelkit.trilha4m.mix = lambda v, out, cortes=(), pops=(): _mix(v, out, cortes=cortes, pops=pops, narracao=build_narr("/home/claude/out/reels-como-funciona/narr-sync.wav"))

if __name__ == "__main__":
    out, t = render("como-funciona-4metrics", S, "/home/claude/out/reels-como-funciona")
    print(out, round(t, 1))
