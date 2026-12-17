# owner 2026-12-16: refazer capas de 19/12 (escuro) e 20/12 (claro), com cards do site. Duas opções de cada.
import sys; sys.path.insert(0, "/home/claude/social-media/kit/tools")
exec(open("/home/claude/social-media/kit/tools/company_brain.py").read().split("# ---------- posts avulsos")[0])
D.CSS += """
.q{display:flex;flex-direction:column;gap:6px;background:var(--raised);border:1px solid var(--border);border-radius:16px;padding:16px 18px}
.q .who{font-size:12px;font-weight:600;letter-spacing:.06em;text-transform:none;color:var(--muted)}
.q .say{font-family:'Plus Jakarta Sans';font-weight:600;font-size:20px;line-height:26px;letter-spacing:-0.02em}
.vs{align-self:center;font-family:'Plus Jakarta Sans';font-weight:600;font-size:26px;line-height:22px;color:var(--ddown)}
.of{background:#EAF5DD;border:1px solid #B9DC8E;border-radius:16px;padding:16px 18px;color:#05131C;display:flex;flex-direction:column;gap:4px}
.of b{font-family:'Plus Jakarta Sans';font-weight:600;font-size:18px}
.of span{font-size:13px;line-height:19px;color:#3C4A40}
.glassq{background:rgba(255,255,255,.92);border:none;color:#05131C}
.glassq .who{color:#4F5B63}
"""
def quotes(cls=""):
    return f'''<div class="q {cls}"><span class="who">Marketing</span><span class="say">“Batemos a meta de leads.”</span></div>
<span class="vs">≠</span>
<div class="q {cls}"><span class="who">Vendas</span><span class="say">“Faltou lead bom para vender.”</span></div>
<div class="of" style="margin-top:6px"><b>Lead qualificado: uma regra oficial.</b><span>A mesma métrica para marketing, vendas e a IA.</span></div>'''

# 19/12 · A: escuro, conversa em cards
frame("1219-A", "fe", "dark", f'''{top("Marketing e comercial", "dark")}{head("Cada área com um número. Ninguém decide.", "Ninguém decide.", "dark")}
<div style="flex:1;display:flex;flex-direction:column;justify-content:center;gap:8px;padding:0 18px">{quotes()}</div>''', foot=False)
# 19/12 · B: foto real, cards retos flutuando
frame("1219-B", "fe", "photo", f'''{top("Marketing e comercial", "photo")}{head("Cada área com um número. Ninguém decide.", "Ninguém decide.", "dark")}
<div style="position:absolute;left:32px;right:32px;bottom:32px;display:flex;flex-direction:column;gap:8px">{quotes("glassq")}</div>''',
      photo=("3184360", "center 30%"), foot=False)

# 20/12 · A: claro, gargalo e oportunidade isolados (Nekt)
isolado("1220-A", "light", "Produto", "Onde a receita trava. E onde cresce.", "E onde cresce.",
        "Todo dia, a IA da 4metrics mostra os dois, com o próximo passo.", "com-gargalo", 400,
        after=pic("com-oportunidade", 400))
# 20/12 · B: claro, foto com o card flutuante (Jumpad)
flutua("1220-B", "light", "Produto", "Onde a receita trava. E onde cresce.", "E onde cresce.",
       "Todo dia, a IA da 4metrics mostra os dois, com o próximo passo.", "spot-2", 340)
print(render("/home/claude/out/np/v1920", "v.html"))
