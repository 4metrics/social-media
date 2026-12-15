# Post adaptado (owner 2026-12-15) da ideia "o contexto é proprietário" (Strattum), com a solução e o tom da 4metrics:
# seus sistemas -> 4metrics (número oficial + contexto) -> a IA encontra o gargalo (card real) -> na sua IA ou nos seus agentes.
import sys
sys.path.insert(0, "/home/claude/social-media/kit/tools")
exec(open("/home/claude/social-media/kit/tools/capas_v4.py").read().split("def foco(")[0])
D.CSS += """
.flow{position:absolute;left:32px;right:32px;top:236px;bottom:26px;display:flex;flex-direction:column;align-items:center;justify-content:space-between}
.flow .lbl{font-family:'JetBrains Mono',monospace;font-size:10px;letter-spacing:.08em;text-transform:uppercase;color:#4F5B63;margin-bottom:6px;text-align:center}
.dark .flow .lbl{color:#9FB0BA}
.flow .row{display:flex;gap:10px;justify-content:center}
.flow .node{width:44px;height:44px;border-radius:12px}.flow .node img{width:22px;height:22px}
.flow .ln{display:block;width:2px;height:22px;background:repeating-linear-gradient(#92C549 0 5px,transparent 5px 9px)}
"""
BOT = '<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="#406500" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 8V4H8"/><rect width="16" height="12" x="4" y="8" rx="2"/><path d="M2 14h2M20 14h2M15 13v2M9 13v2"/></svg>'

def post(name, th):
    srcs = ["hubspot-color", "meta-color", "googleads-color", "shopify-color", "sap-color", "totvs-color"]
    ais = "".join(f'<span class="node"><img src="file://{AIL}/{a}.svg"></span>' for a in ["claude", "openai", "gemini", "copilot"])
    sym = "4metrics-simbolo.svg" if th == "dark" else "4metrics-simbolo-negativo.svg"
    ln = '<i class="ln"></i>'
    frame(name, "fe", th, f'''{top("Contexto", th)}
<div style="margin-top:22px">{title("A IA é a mesma para todos. O número oficial é só seu.", "O número oficial é só seu.", "h1", th)}</div>
<div class="flow">
<div><p class="lbl">Seus sistemas</p><div class="row">{"".join(f'<span class="node"><img src="file://{LG}/{s}.svg"></span>' for s in srcs)}</div></div>{ln}
<div class="hub"><img src="file://{D.LOGOS}/{sym}" style="height:20px">Número oficial + contexto do negócio</div>{ln}
<div style="width:400px"><p class="lbl">A IA da 4metrics encontra</p>{img("c-gargalo-card-t", 400)}</div>{ln}
<div><p class="lbl">No time ou nos seus agentes, via MCP</p><div class="row">{ais}<span class="node">{BOT}</span></div></div>
</div>''', foot=False)

post("1215-contexto-proprio-light", "light")
post("1215-contexto-proprio-dark", "dark")
print(D.render("/home/claude/social-media/posts/2026-12/adaptacoes", "contexto.html"))
