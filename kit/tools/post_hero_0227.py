# Post 27/02 (owner 2026-12-20): a frase nova do hero do site + o card real do hero (Junta, Encontra, Entrega).
import sys; sys.path.insert(0, "/home/claude/social-media/kit/tools")
import ds4m as D
from ds4m import frame, title, render
C = "/home/claude/social-media/kit/assets/site-cards"
D.CSS += """
.toplogo{position:absolute;top:34px;right:32px;z-index:3}
.pic{display:block;filter:drop-shadow(0 24px 50px rgba(5,19,28,.16))}
.sub{margin:10px 0 0;font-size:15px;line-height:22px;color:var(--muted)}
"""
frame("hero-0227", "fe", "light", f'''<span class="badge">AI-Native Revenue Intelligence</span><div class="toplogo">{D.logo("light")}</div>
<div style="margin-top:22px">{title("Conhecimento que vira receita.", "vira receita.", "h1", "light")}
<p class="sub">Transforme o conhecimento da empresa e as métricas oficiais em ações que geram receita.</p></div>
<div style="flex:1;display:flex;align-items:center;justify-content:center"><img class="pic" src="file://{C}/hero-card.png" style="width:476px;border-radius:14px"></div>''', foot=False)
print(render("/home/claude/out/hero0227", "hero.html"))
