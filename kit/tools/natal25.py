import sys, random; sys.path.insert(0,'.')
from v5 import *
L=False
def tree(W, rows=7, bh=40, gap=14):
    # árvore analítica: barras de um gráfico empilhadas em forma de árvore
    random.seed(3)
    base = W*0.86
    bars=""
    for i in range(rows):
        w = base*(i+1)/rows
        c = "#92C549" if i%2==0 else NAVY
        bars += f'<div style="height:{bh}px;width:{w:.0f}px;margin:0 auto {gap}px;border-radius:10px;background:{c};position:relative">'
        # enfeites = pontos de dados
        for k in range(max(1,i)):
            x = (k+1)*w/(max(1,i)+1)
            oc = NAVY if c=="#92C549" else "#92C549"
            bars += f'<span style="position:absolute;left:{x-9:.0f}px;top:{bh-4}px;width:18px;height:18px;border-radius:50%;background:#fff;border:4px solid {oc}"></span>'
        bars += '</div>'
    star = f'<div style="display:flex;justify-content:center;margin-bottom:16px">{spark("#92C549",76)}</div>'
    trunk = f'<div style="width:70px;height:46px;margin:0 auto;border-radius:10px;background:#406500"></div>'
    axis = f'<div style="height:3px;background:#E1E6E3;margin:10px 0 0;border-radius:3px"></div>'
    return star+bars+trunk+axis
def card(W, rows=7, bh=40, gap=14):
    head = f'''<div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:26px">
      <span style="font:600 26px Inter;color:#33414A">Árvore de dados · Natal 2026</span>
      <span class="tag tg-lime" style="font-size:21px;height:42px">{spark("#406500",20)} Boas festas</span></div>'''
    foot = '<div style="display:flex;justify-content:space-between;margin-top:14px;font:500 21px Inter;color:#5F6B72"><span>conversas</span><span>projetos</span><span>perguntas difíceis</span></div>'
    return f'<div style="padding:36px 44px 34px">{head}{tree(W-88,rows,bh,gap)}</div>'
def confetti(x0,y0,x1,y1,n=46,seed=5):
    random.seed(seed); s=""
    for _ in range(n):
        x,y=random.randint(x0,x1),random.randint(y0,y1); c=random.choice(["#92C549","#92C549",NAVY,"#406500"]); r=random.choice([6,8,10])
        s+= (f'<i style="position:absolute;left:{x}px;top:{y}px;width:{r}px;height:{r}px;border-radius:50%;background:{c};opacity:.8"></i>' if random.random()<.6
             else f'<i style="position:absolute;left:{x}px;top:{y}px;width:{r*2.2:.0f}px;height:{r*.7:.0f}px;border-radius:3px;background:{c};transform:rotate({random.randint(0,180)}deg);opacity:.75"></i>')
    return s
title='Feliz Natal.<br><span class=g>Obrigado por 2026.</span>'
feed = frame(L, badges(L,"Boas festas"), title,
             confetti(40,430,110,1150,14,2)+confetti(970,430,1040,1150,14,4)+confetti(120,430,960,480,12,6)+win("Natal 4metrics", card(840,7,32,12), 120, 500, 840, z=1.0))
story = frame(L, badges(L,"Boas festas"), title,
             confetti(80,580,1000,760,30,9)+confetti(30,800,80,1700,14,3)+confetti(1000,800,1050,1700,14,8)+win("Natal 4metrics", card(900,8), 90, 800, 900, z=1.0), story=True)
render([("2026-12-25-feliz-natal",feed),("2026-12-25-story-feliz-natal",story)],"/home/claude/out/natal25")
