import sys, random, math; sys.path.insert(0,'.')
from v5 import *
LT, DK = False, True
def conf(x0,y0,x1,y1,n,seed,dark=False):
    random.seed(seed); s=""
    cols=["#92C549","#92C549","#406500",NAVY] if not dark else ["#92C549","#92C549","#ffffff","#C9E6A0"]
    for _ in range(n):
        x,y=random.randint(x0,x1),random.randint(y0,y1); c=random.choice(cols); r=random.choice([7,9,11])
        if random.random()<.55: s+=f'<i style="position:absolute;left:{x}px;top:{y}px;width:{r}px;height:{r}px;border-radius:50%;background:{c};opacity:.85"></i>'
        else: s+=f'<i style="position:absolute;left:{x}px;top:{y}px;width:{r*2.4:.0f}px;height:{r*.75:.0f}px;border-radius:3px;background:{c};transform:rotate({random.randint(0,180)}deg);opacity:.8"></i>'
    return s
def burst(x,y,R,n,c,rays=3):
    s=""
    for k in range(n):
        a=2*math.pi*k/n
        for j in range(rays):
            t=(j+1)/rays; rr=3+j*2.2
            s+=f'<circle cx="{x+math.cos(a)*R*t:.1f}" cy="{y+math.sin(a)*R*t:.1f}" r="{rr:.1f}" fill="{c}" opacity="{.4+.6*t:.2f}"/>'
    return s+f'<circle cx="{x}" cy="{y}" r="9" fill="{c}"/>'
def svg(inner,W=1080,H=1350): return f'<svg class=pc style="left:0;top:0" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{inner}</svg>'

# ---------- 25/12 árvore analítica (sem card) ----------
def tree(cx, top, rows, bw, bh, gap, dark=False):
    s=""
    star=f'<path transform="translate({cx},{top-50}) scale(4) translate(-12,-12)" d="M12 2c.6 4.8 2.7 7.2 8 8-5.3.8-7.4 3.2-8 8-.6-4.8-2.7-7.2-8-8 5.3-.8 7.4-3.2 8-8z" fill="#92C549"/>'
    s+=f'<circle cx="{cx}" cy="{top-50}" r="70" fill="#92C549" opacity=".16"/>'+star
    for i in range(rows):
        w=bw*(i+1)/rows; y=top+i*(bh+gap); c="#92C549" if i%2==0 else NAVY
        s+=f'<rect x="{cx-w/2:.0f}" y="{y}" width="{w:.0f}" height="{bh}" rx="12" fill="{c}"/>'
        n=max(1,i)
        for k in range(n):
            x=cx-w/2+(k+1)*w/(n+1); oc= NAVY if c=="#92C549" else "#92C549"
            s+=f'<circle cx="{x:.0f}" cy="{y+bh}" r="11" fill="#fff" stroke="{oc}" stroke-width="5"/>'
    yb=top+rows*(bh+gap)
    s+=f'<rect x="{cx-38}" y="{yb}" width="76" height="52" rx="10" fill="#406500"/>'
    # base: eixo de gráfico com presentes
    s+=f'<line x1="{cx-bw/2-180}" y1="{yb+52}" x2="{cx+bw/2+180}" y2="{yb+52}" stroke="#D5DDD8" stroke-width="4" stroke-linecap="round"/>'
    for gx,gw,gh,gc in ((cx-bw/2-150,96,92,NAVY),(cx-bw/2-44,64,58,"#92C549"),(cx+bw/2-20,70,64,"#92C549"),(cx+bw/2+60,96,92,NAVY)):
        y=yb+52-gh; rib="#92C549" if gc==NAVY else NAVY
        s+=f'<rect x="{gx:.0f}" y="{y}" width="{gw}" height="{gh}" rx="8" fill="{gc}"/><rect x="{gx+gw/2-6:.0f}" y="{y}" width="12" height="{gh}" fill="{rib}"/><rect x="{gx:.0f}" y="{y+gh*0.3:.0f}" width="{gw}" height="10" fill="{rib}"/>'
    return s
t25='Feliz Natal.<br><span class=g>Obrigado por 2026.</span>'
s25='<p class=sub>A cada cliente que construiu este ano com a gente: obrigado pela confiança. Boas festas!</p>'
f25=frame(LT,badges(LT,"Boas festas"),t25, conf(60,560,1020,640,22,1)+conf(40,640,180,1150,10,2)+conf(900,640,1040,1150,10,3)+svg(tree(540,690,7,600,40,16)), s25)
st25=frame(LT,badges(LT,"Boas festas"),t25, conf(60,720,1020,820,26,4)+conf(30,820,170,1650,14,5)+conf(910,820,1050,1650,14,6)+svg(tree(540,900,8,680,54,24),1080,1920), s25, story=True)

# ---------- 31/12 linha que vira fogo de artifício ----------
def rocket(x0,y0,x1,y1,dark=False):
    pts=[]; n=9
    for i in range(n+1):
        t=i/n; x=x0+(x1-x0)*t; y=y0+(y1-y0)*(t**1.6)+ (math.sin(i*1.7)*14 if 0<i<n else 0); pts.append((x,y))
    line=NAVY if not dark else "#fff"
    d="M"+" L".join(f"{x:.0f},{y:.0f}" for x,y in pts)
    s=f'<path d="{d}" fill="none" stroke="{line}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="1 0"/>'
    s+="".join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="9" fill="{line}"/>' for x,y in pts[:-1])
    ex,ey=pts[-1]
    s+=f'<circle cx="{ex:.0f}" cy="{ey:.0f}" r="150" fill="#92C549" opacity=".12"/>'+burst(ex,ey,150,18,"#92C549",4)+burst(ex,ey,85,12,NAVY if not dark else "#fff",3)
    return s
t31='Obrigado por 2026.<br><span class=g>Vem aí 2027.</span>'
s31='<p class=sub>A cada cliente e parceiro: obrigado por fechar este ano com a gente. Boa virada!</p>'
ax=lambda y0,y1,x0,x1: f'<line x1="{x0}" y1="{y1}" x2="{x1}" y2="{y1}" stroke="#D5DDD8" stroke-width="4"/><text x="{x0}" y="{y1+44}" font-family="Inter" font-weight="600" font-size="28" fill="#5F6B72">2026</text><text x="{x1}" y="{y1+44}" text-anchor="end" font-family="Inter" font-weight="600" font-size="28" fill="#406500">2027</text>'
f31=frame(LT,badges(LT,"Boa virada"),t31, conf(60,600,700,660,14,7)+svg(rocket(110,1110,800,720)+burst(240,760,60,12,"#406500",3)+burst(940,980,50,10,NAVY,3)+ax(0,1130,90,990)), s31)
st31=frame(LT,badges(LT,"Boa virada"),t31, conf(60,760,1020,840,20,8)+svg(rocket(110,1560,800,1000)+burst(220,1060,70,12,"#406500",3)+burst(940,1400,55,10,NAVY,3)+ax(0,1580,90,990),1080,1920), s31, story=True)

# ---------- 01/01 2027 em matriz de pontos ----------
GL={"2":["01110","10001","00001","00010","00100","01000","11111"],"0":["01110","10001","10001","10001","10001","10001","01110"],"7":["11111","00001","00010","00100","01000","01000","01000"]}
def dots(txt,x0,y0,p,r):
    s=""; x=x0
    for ch in txt:
        g=GL[ch]
        for j,row in enumerate(g):
            for i,b in enumerate(row):
                cx,cy=x+i*p,y0+j*p
                if b=="1": s+=f'<circle cx="{cx}" cy="{cy}" r="{r*1.7:.0f}" fill="#92C549" opacity=".12"/><circle cx="{cx}" cy="{cy}" r="{r}" fill="{"#92C549" if ch=="7" else "#ffffff"}"/>'
                else: s+=f'<circle cx="{cx}" cy="{cy}" r="{r*.35:.1f}" fill="#ffffff" opacity=".16"/>'
        x+=6*p
    return s
t01='Feliz 2027.<br><span class=g>Seguimos juntos.</span>'
s01='<p class=sub>Que o novo ano traga mais dados, mais IA e mais conquistas para o seu time.</p>'
p=36
f01=frame(DK,badges(DK,"Feliz 2027"),t01, conf(260,560,820,700,16,9,True)+svg(burst(150,640,60,12,"#92C549",3)+burst(940,630,55,12,"#ffffff",3)+burst(140,1150,55,10,"#ffffff",3)+burst(950,1150,60,12,"#92C549",3)+dots("2027",540-11*p,790,p,12)), s01)
render([("2026-12-25-feliz-natal",f25),("2026-12-25-story-feliz-natal",st25),("2026-12-31-ano-novo",f31),("2026-12-31-story-ano-novo",st31),("2027-01-01-feliz-2027",f01)],"/home/claude/out/festas-v6")
