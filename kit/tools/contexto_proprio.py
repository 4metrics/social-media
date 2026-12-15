# Adaptação do post da Strattum (Company Brain) para a 4metrics (owner 2026-12-15): diagrama radial,
# centro 4metrics, anel de contexto, anel externo com as IAs (logos) e os agentes da empresa.
import math, sys
sys.path.insert(0, "/home/claude/social-media/kit/tools")
exec(open("/home/claude/social-media/kit/tools/capas_v4.py").read().split("def foco(")[0])
D.CSS += """
.rad{position:absolute;left:0;right:0;top:240px;height:420px}
.rad .ch{position:absolute;transform:translate(-50%,-50%);background:#fff;border:1px solid #D5E6C0;border-radius:6px;padding:3px 8px;font-size:11px;font-weight:600;color:#05131C;white-space:nowrap}
.rad .nd{position:absolute;transform:translate(-50%,-50%);display:flex;flex-direction:column;align-items:center;gap:5px}
.rad .nd span.b{width:50px;height:50px;border-radius:14px;background:#fff;border:1px solid #E1E7E4;display:flex;align-items:center;justify-content:center;box-shadow:0 8px 20px rgba(5,19,28,.10)}
.rad .nd span.b img{width:24px;height:24px}
.rad .nd i{font-style:normal;font-family:'JetBrains Mono',monospace;font-size:10px;letter-spacing:.06em;text-transform:uppercase;color:#4F5B63}
.rad .core{position:absolute;transform:translate(-50%,-50%);width:112px;height:112px;border-radius:999px;background:#05131C;color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:7px;text-align:center;font-size:11px;font-weight:600;line-height:14px;box-shadow:0 0 0 10px rgba(146,197,73,.18),0 20px 50px rgba(5,19,28,.25)}
.dark .rad .ch{background:#0B1F2A;border-color:#2C4A22;color:#fff}
.dark .rad .nd i{color:#9FB0BA}
.dark .rad .core{background:#92C549;color:#05131C}
"""
BOT = '<svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="#406500" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 8V4H8"/><rect width="16" height="12" x="4" y="8" rx="2"/><path d="M2 14h2M20 14h2M15 13v2M9 13v2"/></svg>'

def radial(th):
    W, H, cx, cy = 540, 420, 270, 194
    a1, b1, a2, b2 = 150, 100, 212, 166
    ctx = ["Métricas oficiais", "Regras do negócio", "Metas", "Permissões", "Fontes conectadas", "Próximos passos"]
    ais = [("claude", "Claude"), ("openai", "ChatGPT"), ("gemini", "Gemini"), ("copilot", "Copilot"), ("grok", "Grok"), (None, "Seus agentes")]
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
    svg += "</svg>"
    sym = "4metrics-simbolo.svg" if th == "dark" else "4metrics-simbolo-negativo.svg"
    html = svg + f'<div class="core" style="left:{cx}px;top:{cy}px"><img src="file://{D.LOGOS}/{sym}" style="height:22px">Contexto do<br>negócio</div>'
    html += "".join(f'<span class="ch" style="left:{x:.0f}px;top:{y:.0f}px">{t}</span>' for t, (x, y) in zip(ctx, pc))
    for (f, name), (x, y) in zip(ais, pn):
        ic = f'<img src="file://{AIL}/{f}.svg">' if f else BOT
        html += f'<div class="nd" style="left:{x:.0f}px;top:{y + 8:.0f}px"><span class="b">{ic}</span><i>{name}</i></div>'
    return f'<div class="rad">{html}</div>'

def post(name, th):
    frame(name, "fe", th, f'''{top("Contexto", th)}
<div style="margin-top:22px">{title("Toda empresa contrata o mesmo modelo de IA. O\u00a0contexto é só seu.", "O\u00a0contexto é só seu.", "h1", th)}</div>
{radial(th)}''', foot=False)

post("1215-contexto-proprio-light", "light")
post("1215-contexto-proprio-dark", "dark")
out = "/home/claude/social-media/posts/2026-12/adaptacoes"
print(D.render(out, "contexto.html"))
