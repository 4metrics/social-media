# Post adaptado (owner 2026-12-15): desenho radial como a ontologia da Strattum, mas com as funcionalidades da 4metrics.
# Centro: contexto do negócio. Anel interno: o que a 4metrics modela. Anel externo: o que ela entrega. Textos em Inter (MIV).
import math, sys, json
sys.path.insert(0, "/home/claude/social-media/kit/tools")
exec(open("/home/claude/social-media/kit/tools/capas_v4.py").read().split("def foco(")[0])
LU = json.load(open("/home/claude/social-media/kit/tools/lucide_extra.json"))
def lu(n, c, s=22): return f'<svg viewBox="0 0 24 24" width="{s}" height="{s}" fill="none" stroke="{c}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{LU[n]}</svg>'
D.CSS += """
.rad .q{position:absolute;display:flex;gap:6px;align-items:flex-start;background:#fff;border:1px solid #92C549;border-radius:12px 12px 12px 2px;padding:6px 10px;font-family:Inter,sans-serif;font-size:11px;line-height:15px;font-weight:600;color:#05131C;box-shadow:0 8px 20px rgba(5,19,28,.10)}.rad .q svg{flex-shrink:0;margin-top:1px}
.rad{position:absolute;left:0;right:0;top:228px;height:452px;transform:scale(.9);transform-origin:50% 0}
.rad .ch{position:absolute;transform:translate(-50%,-50%);background:#fff;border:1px solid #D5E6C0;border-radius:6px;padding:3px 8px;font-family:'Inter',sans-serif;font-size:11px;line-height:15px;font-weight:600;color:#05131C;white-space:nowrap}
.rad .nd{position:absolute;transform:translate(-50%,-26px);display:flex;flex-direction:column;align-items:center;gap:5px;width:150px}
.rad .nd .b{width:52px;height:52px;border-radius:14px;display:flex;align-items:center;justify-content:center;box-shadow:0 10px 24px rgba(5,19,28,.12)}
.rad .nd .b.w{background:#fff;border:1px solid #E1E7E4}.rad .nd .b.n{background:#92C549;box-shadow:0 0 0 6px rgba(146,197,73,.22),0 12px 28px rgba(64,101,0,.25)}
.rad .nd p{margin:0;font-family:'Inter',sans-serif;font-size:12px;line-height:15px;font-weight:600;color:#05131C;text-align:center;background:#fff;border-radius:4px;padding:1px 5px}
.rad .nd .sub{white-space:nowrap;font-family:Inter,sans-serif;font-size:11px;line-height:14px;font-weight:500;color:#4F5B63;background:#fff;border-radius:4px;padding:0 5px}.dark .rad .nd .sub{white-space:nowrap;color:#9FB0BA;background:#05131C}.rad .nd .mini2{display:inline-flex;gap:5px;background:#fff;border:1px solid #E1E7E4;border-radius:999px;padding:3px 7px}.rad .nd .mini2 img{width:13px;height:13px}.rad .nd.sm{transform:translate(-50%,-20px)}.rad .nd.sm p{white-space:nowrap}.rad .nd.sm .b{width:40px;height:40px;border-radius:11px}
.rad .nd .mini{display:inline-flex;gap:3px;margin-left:2px}.rad .nd .mini img{width:12px!important;height:12px!important}.rad .nd .acts{display:flex;gap:46px;white-space:nowrap;margin-top:21px}.rad .nd .rays{position:absolute;left:50%;margin-left:-185px;top:52px}.rad .nd.ia p{position:absolute;right:calc(50% + 36px);top:17px;white-space:nowrap}.rad .nd .act svg{flex-shrink:0}.rad .nd .act{box-sizing:border-box;justify-content:center;display:inline-flex;align-items:center;gap:6px;background:#fff;border:1px solid #92C549;border-radius:2px 12px 12px 12px;padding:6px 10px;box-shadow:0 8px 20px rgba(5,19,28,.10);font-family:Inter,sans-serif;font-size:11px;line-height:15px;font-weight:600;color:#05131C}.rad .nd .mini img{width:13px;height:13px}
.rad .core{position:absolute;transform:translate(-50%,-50%);width:118px;height:118px;border-radius:999px;background:#fff;color:#05131C;border:1px solid #D5E6C0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:7px;text-align:center;font-family:'Inter',sans-serif;font-size:12px;font-weight:600;line-height:15px;box-shadow:0 0 0 10px rgba(146,197,73,.18),0 20px 50px rgba(5,19,28,.25)}
.dark .rad .ch{background:#0B1F2A;border-color:#2C4A22;color:#fff}
.dark .rad .nd p{color:#fff;background:#05131C}
.dark .rad .nd .b.n{background:#92C549;box-shadow:0 0 0 6px rgba(146,197,73,.22),0 12px 28px rgba(64,101,0,.25)}
.dark .rad .core{background:#fff;color:#05131C}
"""

VAR = 'rotulo'
def radial(th):
    W, H, cx, cy = 540, 452, 270, 206
    a1, b1, a2, b2 = 148, 96, 206, 164
    ctx = ["Contexto do negócio", "Regras do negócio", "Metas", "Permissões", "Fontes conectadas", "Aprendizados"]
    feats = [("sparkles", "Pergunte"), ("trending-up", "Gargalos e<br>oportunidades"), ("list-checks", "Próximos passos"),
             ("bot", "Na sua IA, via MCP"), ("bell-ring", "Envios e alertas"), ("layout-dashboard", "Painéis oficiais")]
    p = lambda a, b, k, off: (cx + a * math.cos(2 * math.pi * k / 6 + off), cy + b * math.sin(2 * math.pi * k / 6 + off))
    pc = [p(a1, b1, k, -math.pi / 2 + math.pi / 6) for k in range(6)]
    pn = [p(a2, b2, k, -math.pi / 2) for k in range(6)]
    ln = "#92C549"
    svg = f'<svg width="{W}" height="{H}" style="position:absolute;left:0;top:0">'
    svg += f'<ellipse cx="{cx}" cy="{cy}" rx="{a1}" ry="{b1}" fill="rgba(146,197,73,.07)" stroke="{ln}" stroke-opacity=".45"/>'
    svg += f'<ellipse cx="{cx}" cy="{cy}" rx="{a2}" ry="{b2}" fill="none" stroke="{ln}" stroke-opacity=".35" stroke-dasharray="3 6"/>'
    for k, (x, y) in enumerate(pn):
        for j in (k, (k - 1) % 6):
            a, b = pc[j]
            svg += f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{a:.1f}" y2="{b:.1f}" stroke="{ln}" stroke-opacity=".55" stroke-width="1.2"/>'
    for a, b in pc:
        svg += f'<line x1="{cx}" y1="{cy}" x2="{a:.1f}" y2="{b:.1f}" stroke="{ln}" stroke-opacity=".55" stroke-width="1.2"/><circle cx="{a:.1f}" cy="{b:.1f}" r="3" fill="{ln}"/>'
    # caminho em destaque: Gargalos e oportunidades -> Próximos passos -> Na sua IA (owner 2026-12-15)
    for k in (0, 1, 2):
        (x0, y0), (x1, y1) = pn[k], pn[k + 1]
        svg += f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="{ln}" stroke-opacity=".9" stroke-width="1.6"/>'
    svg += "</svg>"
    sym = "4metrics-simbolo.svg"
    html = svg + f'<div class="core" style="left:{cx}px;top:{cy}px"><img src="file://{D.LOGOS}/{sym}" style="height:22px">Métricas<br>oficiais</div>'
    html += "".join(f'<span class="ch" style="left:{x:.0f}px;top:{y:.0f}px">{t}</span>' for t, (x, y) in zip(ctx, pc))
    dark = th == "dark"
    extra = []
    for k, ((ic, name), (x, y)) in enumerate(zip(feats, pn)):
        filled = k in (0, 1, 2, 3)
        col = "#05131C" if filled else "#406500"
        mini = ""
        cls = ""
        if ic == "bot":
            logos = "".join(f'<img src="file://{AIL}/{a}.svg">' for a in ["claude", "openai", "gemini", "copilot"])
            if VAR == "rotulo":
                mini = '<span class="sub">Seu time age ou seus agentes executam</span>'
            else:
                cls = " ia"
                for dx, ico_, t in ((-120, "users", "Seu time age"), (120, "bot", "Seus agentes executam")):
                    nx, ny = x + dx, y + 36
                    extra.append(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{nx:.1f}" y2="{ny:.1f}" stroke="{ln}" stroke-opacity=".55" stroke-width="1.2"/>')
                    html += f'<div class="nd sm" style="left:{nx:.0f}px;top:{ny:.0f}px"><span class="b w">{lu(ico_, "#406500", 18)}</span><p>{t}</p></div>'
        html += f'<div class="nd{cls}" style="left:{x:.0f}px;top:{y:.0f}px"><span class="b {"n" if filled else "w"}">{lu(ic, col)}</span><p>{name}</p>{mini}</div>'
    html = html.replace("</svg>", "".join(extra) + "</svg>", 1)
    x0, y0 = pn[0]
    html += (f'<div class="q" style="left:{x0 + 40:.0f}px;top:{y0 - 40:.0f}px">{lu("sparkles", "#406500", 13)}'
             '<span>Onde a receita trava?<br>E onde pode crescer?</span></div>')
    return f'<div class="rad">{html}</div>'

def post(name, th):
    frame(name, "fe", th, f'''{top("Contexto", th)}
<div style="margin-top:22px">{title("Menos dashboard.<br>Mais respostas.", "Mais respostas.", "h1", th)}</div>
{radial(th)}''', foot=False)

for VAR in ("rotulo",):
    post(f"1215-contexto-{VAR}-light", "light")
    post(f"1215-contexto-{VAR}-dark", "dark")
print(D.render("/home/claude/social-media/posts/2026-12/adaptacoes", "contexto.html"))
