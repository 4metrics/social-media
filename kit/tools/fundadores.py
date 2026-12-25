import sys; sys.path.insert(0,'.')
from v5 import *
DK=False
IMG="file:///home/claude/out/stock/v5/fundadores.jpg"
def ph(y0,y1,s,oy):  # s = scale, oy = crop top in original px
    w=1066*s
    return f'<div style="position:absolute;left:72px;top:{y0}px;width:936px;height:{y1-y0}px;border-radius:28px;background:url({IMG}) {(936-w)/2:.0f}px {-oy*s:.0f}px/{w:.0f}px auto no-repeat"></div>'
t='Startup de<br><span class=g>Revenue Brain.</span>'
sub='<p class=sub>Contexto do negócio, métricas oficiais e IA para encontrar oportunidades de receita na sua empresa.</p>'
sub1='<p class=sub>Contexto, métricas oficiais e IA para encontrar receita.</p>'
feed=frame(DK,badges(DK,"AI-Native Revenue Brain"),t,ph(410,1210,.88,430),"")
st=frame(DK,badges(DK,"AI-Native Revenue Brain"),t,ph(700,1620,1.0,400),sub,story=True)
render([("fundadores-revenue-brain",feed),("fundadores-revenue-brain-story",st)],"/home/claude/out/fundadores")
