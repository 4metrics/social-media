import sys; sys.path.insert(0,'.')
from v5 import *
# linha de dados subindo até 2027
pts=[(0,300),(90,270),(180,285),(270,230),(360,245),(450,190),(540,200),(630,140),(720,95),(800,40)]
path="M"+" L".join(f"{x},{y}" for x,y in pts)
area=path+" L800,340 L0,340 Z"
dots="".join(f'<circle cx="{x}" cy="{y}" r="7" fill="#05131C"/>' for x,y in pts[:-1])
chart=f'''<div style="padding:34px 40px 30px">
 <div style="display:flex;justify-content:space-between;align-items:center">
  <span class=k style="font-size:24px">Juntos em 2026 → 2027</span>
  <span class="tag tg-lime" style="font-size:21px;height:42px">{spark("#406500",20)} mais fortes</span></div>
 <svg width="820" height="290" viewBox="-10 0 830 350" style="margin-top:18px;overflow:visible">
  <defs><linearGradient id=a x1=0 y1=0 x2=0 y2=1><stop offset=0 stop-color="#92C549" stop-opacity=".45"/><stop offset=1 stop-color="#92C549" stop-opacity="0"/></linearGradient></defs>
  {"".join(f'<line x1=0 x2=800 y1={y} y2={y} stroke="#E7ECEA" stroke-width=2 stroke-dasharray="6 8"/>' for y in (80,170,260))}
  <path d="{area}" fill="url(#a)"/><path d="{path}" fill="none" stroke="#05131C" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"/>
  {dots}<circle cx=800 cy=40 r=26 fill="#92C549" opacity=".35"/><circle cx=800 cy=40 r=14 fill="#92C549" stroke="#05131C" stroke-width=4/>
 </svg>
 <div style="display:flex;justify-content:space-between;font:600 22px Inter;color:#5F6B72;margin-top:6px"><span>2026</span><span style="color:#406500">2027</span></div>
</div>'''
recesso=f'''<div style="display:flex;align-items:center;gap:28px;padding:30px 40px">
 <div style="width:84px;height:84px;border-radius:20px;background:#05131C;display:flex;align-items:center;justify-content:center;flex:none">
  <svg width=44 height=44 viewBox="0 0 24 24" fill=none stroke="#92C549" stroke-width=2 stroke-linecap=round><rect x="3" y="5" width="18" height="16" rx="3"></rect><path d="M3 10h18M8 3v4M16 3v4M8 15h3"></path></svg></div>
 <div><div style="font:600 34px 'Plus Jakarta Sans';color:#05131C;letter-spacing:-.02em">Recesso de fim de ano</div>
  <div style="font-size:26px;color:#4F5B63;margin-top:6px">Saímos hoje, 24/12, às 12h. Voltamos em <b style="color:#05131C">04/01</b>.</div></div></div>'''
top=badges(True,"Boas festas")
sub='<p class=sub>Feliz Natal e um próspero Ano-Novo. Obrigado por estar com a gente em 2026.</p>'
piece=pc(chart,72,560,936,None)+pc(recesso,72,1034,936,None)
html=frame(True,top,'Em 2027, seguimos <span class=g>juntos e mais fortes.</span>',piece,sub)
html=html.replace('</div>',f'',0)
render([("boas-festas-whatsapp",html)],"/home/claude/out/festas-wa")
