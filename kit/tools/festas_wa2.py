import sys, math, random; sys.path.insert(0,'.')
from v5 import *
random.seed(7)
W,H=1080,1350
cx,top,bot=540,600,960
rows=[1,2,3,4,5,6]
nodes=[]
for i,n in enumerate(rows):
    y=top+i*(bot-top)/(len(rows)-1)
    half=(i/(len(rows)-1))*300
    xs=[cx] if n==1 else [cx-half+k*(2*half)/(n-1) for k in range(n)]
    nodes.append([(x,y) for x in xs])
edges=""
for i in range(len(nodes)-1):
    for a,(x1,y1) in enumerate(nodes[i]):
        for b,(x2,y2) in enumerate(nodes[i+1]):
            if b in (a,a+1):
                edges+=f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#92C549" stroke-opacity=".45" stroke-width="2.5"/>'
            elif abs(b-a)<=2 and random.random()<.35:
                edges+=f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#ffffff" stroke-opacity=".12" stroke-width="1.5"/>'
dots=""
for i,row in enumerate(nodes[1:],1):
    for j,(x,y) in enumerate(row):
        lime=(i+j)%3==0
        c="#92C549" if lime else "#ffffff"; r=13 if lime else 10
        dots+=f'<circle cx="{x}" cy="{y}" r="{r*2.6}" fill="{c}" opacity=".16"/><circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>'
# estrela (brilho) no topo
sx,sy=cx,top
star=f'<circle cx="{sx}" cy="{sy}" r="56" fill="#92C549" opacity=".14"/><path transform="translate({sx},{sy}) scale(3.4) translate(-12,-12)" d="M12 2c.6 4.8 2.7 7.2 8 8-5.3.8-7.4 3.2-8 8-.6-4.8-2.7-7.2-8-8 5.3-.8 7.4-3.2 8-8z" fill="#92C549"/>'
trunk=f'<rect x="{cx-22}" y="{bot+30}" width="44" height="30" rx="6" fill="#406500"/>'
# fogos de artifício em pontos
def burst(x,y,R,n,c):
    s=""
    for k in range(n):
        a=2*math.pi*k/n
        for t,rr,op in ((.45,3,.5),(.75,4.5,.8),(1,6,1)):
            s+=f'<circle cx="{x+math.cos(a)*R*t:.1f}" cy="{y+math.sin(a)*R*t:.1f}" r="{rr}" fill="{c}" opacity="{op}"/>'
    return s+f'<circle cx="{x}" cy="{y}" r="7" fill="{c}"/>'
fw=burst(165,650,95,14,"#92C549")+burst(930,620,75,12,"#ffffff")+burst(905,880,55,10,"#92C549")+burst(150,900,50,10,"#ffffff")
# luzinhas soltas
lights="".join(f'<circle cx="{random.randint(80,1000)}" cy="{random.randint(540,1000)}" r="{random.choice([2,3,3,4])}" fill="{random.choice(["#ffffff","#92C549"])}" opacity="{random.choice([.35,.55,.8])}"/>' for _ in range(40))
art=f'<svg class=pc style="left:0;top:0" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{lights}{fw}{edges}{dots}{star}{trunk}</svg>'
recesso=f'''<div style="display:flex;align-items:center;gap:28px;padding:30px 40px">
 <div style="width:84px;height:84px;border-radius:20px;background:#05131C;display:flex;align-items:center;justify-content:center;flex:none">
  <svg width="44" height="44" viewBox="0 0 24 24" fill="none" stroke="#92C549" stroke-width="2" stroke-linecap="round"><rect x="3" y="5" width="18" height="16" rx="3"></rect><path d="M3 10h18M8 3v4M16 3v4M8 15h3"></path></svg></div>
 <div><div style="font:600 34px 'Plus Jakarta Sans';color:#05131C;letter-spacing:-.02em">Recesso de fim de ano</div>
  <div style="font-size:26px;color:#4F5B63;margin-top:6px">Saímos hoje, 24/12, às 12h. Voltamos em <b style="color:#05131C">04/01</b>.</div></div></div>'''
top_=badges(True,"Feliz Natal e Feliz 2027")
sub='<p class=sub>Obrigado por estar com a gente em 2026. Que o novo ano venha com mais dados, mais IA e mais conquistas.</p>'
piece=art+pc(recesso,72,1050,936,None)
html=frame(True,top_,'Em 2027, seguimos <span class=g>juntos e mais fortes.</span>',piece,sub)
render([("boas-festas-whatsapp",html)],"/home/claude/out/festas-wa")
