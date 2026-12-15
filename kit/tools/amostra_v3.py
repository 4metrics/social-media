import sys; sys.path.insert(0, "/home/claude/social-media/kit/tools")
exec(open("capas_semana.py").read().split("# 16/12 · branco")[0])
P = "/home/claude/social-media/kit/assets/plataforma-v3/crops"
D.CSS += """
.shot{border-radius:14px;overflow:hidden;border:1px solid #E1E7E4;box-shadow:0 24px 60px rgba(5,19,28,.16);background:#fff}
.shot img{display:block;width:100%}
.dark .shot{border-color:#1E3440;box-shadow:0 24px 60px rgba(0,0,0,.55)}
.photo .shot{box-shadow:0 24px 60px rgba(0,0,0,.45)}
.bleed{position:absolute;bottom:-24px}
.toplogo{position:absolute;top:40px;right:40px;z-index:3}
"""
def shot(f, h=None, pos="left top"):
    st = f"height:{h}px;object-fit:cover;object-position:{pos}" if h else ""
    return f'<div class="shot"><img src="file://{P}/{f}" style="{st}"></div>'
def top(badge, th): return f'<span class="badge">{badge}</span><div class="toplogo">{D.logo(th)}</div>'

frame("1218-margem", "fe", "light", f'''{top("IA","light")}
<div style="margin-top:20px">{title("Seu ChatGPT chuta a margem.", "chuta a margem.", "h1", "light")}</div>
<div class="bleed" style="left:40px;right:-70px">{shot("mcp.png", 440)}</div>''', foot=False)

frame("1220-crescer", "fe", "photo", f'''<span class="badge">Produto</span>
<div class="mid" style="gap:16px;justify-content:flex-end;padding-bottom:6px">{title("Onde a receita trava. E onde cresce.", "E onde cresce.", "h1", "photo")}
{shot("situacao.png")}</div>''', photo=("3184465", "center 30%"))

frame("1226-painel", "fe", "dark", f'''{top("Produto","dark")}
<div style="margin-top:20px">{title("O painel avisa antes da reunião.", "avisa", "h1", "dark")}</div>
<div class="bleed" style="left:40px;right:-150px">{shot("visao.png", 430)}</div>''', foot=False)

frame("1216-metrica", "fe", "light", f'''{top("Por trás","light")}
<div style="margin-top:20px">{title("Uma regra. Um número para todos.", "Um número para todos.", "h1", "light")}</div>
<div class="bleed" style="left:40px;right:-120px">{shot("metricas.png", 440)}</div>''', foot=False)
print(D.render("/home/claude/out/amostra-v3", "a.html"))
