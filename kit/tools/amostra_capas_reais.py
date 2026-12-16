# Amostra: capas com tela real da plataforma em destaque, título curto
import sys; sys.path.insert(0, "/home/claude/social-media/kit/tools")
exec(open("capas_semana.py").read().split("# 16/12 · branco")[0])
A = "/home/claude/social-media/kit/assets"
D.CSS += """
.shot{border-radius:14px;overflow:hidden;border:1px solid #E1E7E4;box-shadow:0 24px 60px rgba(5,19,28,.18);background:#fff}
.shot img{display:block;width:100%}
.bar{height:28px;background:#F1F4F2;display:flex;gap:6px;align-items:center;padding:0 12px;border-bottom:1px solid #E1E7E4}.bar i{width:9px;height:9px;border-radius:9px;background:#D5DDD9}
.dark .shot{border-color:#1E3440;box-shadow:0 24px 60px rgba(0,0,0,.5)}.dark .bar{background:#0B1F2A;border-color:#1E3440}.dark .bar i{background:#28404C}
.bleed{position:absolute;left:40px;right:-60px;bottom:-40px}
.crop{overflow:hidden}
.toplogo{position:absolute;top:40px;right:40px;z-index:3}
"""
def shot(src, h=None, pos="top", bar=True):
    st = f"height:{h}px;object-fit:cover;object-position:{pos}" if h else ""
    return f'<div class="shot">{"<div class=bar><i></i><i></i><i></i></div>" if bar else ""}<img src="file://{src}" style="{st}"></div>'

# 1 · claro editorial: título curto + tela real grande
frame("A-1218-margem", "fe", "light", f'''<span class="badge">IA</span><div class="toplogo">{D.logo("light")}</div>
<div style="margin-top:22px">{title("Seu ChatGPT chuta a margem.", "chuta a margem.", "h1", "light")}</div>
<div class="bleed" style="left:40px;right:-90px;bottom:-30px">{shot(A+"/plataforma-v2/c-leitura.png", 470)}</div>''', foot=False)

# 2 · foto real + card real flutuando
frame("B-1220-crescer", "fe", "photo", f'''<span class="badge">Produto</span>
<div class="mid" style="gap:16px;justify-content:flex-end;padding-bottom:10px">{title("Onde a receita pode crescer.", "pode crescer.", "h1", "photo")}
{shot(A+"/plataforma-v2/c-leitura.png", 260, "center 30%", bar=False)}</div>''', photo=("3184465", "center 30%"))

# 3 · escuro com painel real
frame("C-1226-painel", "fe", "dark", f'''<span class="badge">Produto</span><div class="toplogo">{D.logo("dark")}</div>
<div style="margin-top:22px">{title("O painel avisa antes da reunião.", "avisa", "h1", "dark")}</div>
<div class="bleed" style="left:40px;right:-160px;bottom:-20px">{shot(A+"/plataforma/06-dashboard-marketing-escuro.png", 420, "left top")}</div>''', foot=False)
print(D.render("/home/claude/out/amostra", "a.html"))
