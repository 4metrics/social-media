# Reel 07/01/2027 · "3 perguntas que o seu time não consegue responder hoje" · só música (texto das telas aprovado pelo Gabriel em 14/12)
import sys, subprocess, shutil, os
sys.path.insert(0,'/home/claude/social-media/kit/tools'); sys.path.insert(0,'/home/claude/ads')
import ds4m as D
exec(open('/home/claude/ads/ads.py').read().split('# ---------- 1.')[0])  # helpers: chip, notif, ailogos
from ds4m import frame, title, btn, ico
D.FR.clear()
def AN(x,cls="a"): return f'<div class="{cls}">{x}</div>'
def q(n,t,hl,sub,theme): return f'''{AN(f'<span class="badge">Pergunta {n}</span>')}{AN(title(t,hl,"display",theme))}{AN(f'<p class="h2 muted">{sub}</p>')}'''

frame("r1","st","photo",f'''<div class="mid" style="justify-content:flex-end;gap:18px">{AN(title("3 perguntas que o seu time não consegue responder hoje.","3 perguntas","display","photo"))}</div>''',photo=("8428065","center 30%"))
frame("r2","st","light",f'''<div class="mid" style="gap:22px">{q(1,"Como fechou dezembro?","dezembro?","Sem abrir planilha.","light")}
{AN('<div class="card" style="padding:14px 16px;display:flex;flex-direction:column;gap:8px">'+"".join(f'<div class="small" style="display:flex;justify-content:space-between"><span>{a}</span><b>{b}</b></div>' for a,b in (("CRM","R$ 4,1 mi"),("Financeiro","R$ 3,8 mi"),("Planilha do comercial","R$ 4,4 mi")))+'<div class="small" style="color:#C8372D;font-weight:600">3 números para a mesma receita</div></div>')}</div>''')
frame("r3","st","dark",f'''<div class="mid" style="gap:22px">{q(2,"Onde o funil travou?","travou?","No dia em que travou.","dark")}
{AN('<div class="card" style="padding:14px 16px;display:flex;flex-direction:column;gap:10px">'+"".join(f'<div><div class="small" style="display:flex;justify-content:space-between"><span>{a}</span><span>{c}</span></div><div style="height:8px;border-radius:999px;background:#2B3640;margin-top:6px"><div style="width:{w}%;height:8px;border-radius:999px;background:{col}"></div></div></div>' for a,c,w,col in (("Leads","100%",100,"#92C549"),("Reuniões","38%",38,"#92C549"),("Propostas","9%",9,"#C8372D")))+'</div>')}</div>''')
frame("r4","st","photo",f'''<div class="mid" style="justify-content:flex-end;gap:18px"><span class="a"><span class="badge">Pergunta 3</span></span>{AN(title("Qual canal traz o cliente que paga?","cliente que paga?","display","photo"))}</div>''',photo=("3184292","center 40%"))
frame("r5","st","light",f'''<div class="mid" style="gap:22px">{AN(title("A IA da 4metrics responde as 3. Com número oficial.","número oficial.","h1","light"))}
{AN(notif("Dezembro fechou em R$ 4,1 mi (número oficial)","O funil travou em proposta no dia 9. O Google Ads traz o cliente de maior ticket."))}
{AN('<div style="display:flex;flex-direction:column;gap:12px;align-items:flex-start">'+chip("down","Gargalo: proposta",20)+chip("up","Oportunidade: <img src='file:///home/claude/ads/googleads-color.svg' style='width:18px;height:18px;vertical-align:-3px'> Google Ads",20)+'</div>')}</div>''')
frame("r6","st","light",f'''<div class="mid" style="gap:22px">{AN(title("Em 14 dias, 3 oportunidades de receita.","3 oportunidades","h1","light"))}
{AN('<div class="card feat" style="padding:14px 16px;display:flex;gap:10px;align-items:center"><span class="strong" style="display:flex">'+ico("shield-check",24)+'</span><span class="small" style="font-weight:600">Ou devolvemos o valor.</span></div>')}
{AN(btn("Agende uma conversa"))}</div>''')

ANIM=""".a{opacity:0;animation:rin .7s cubic-bezier(.2,.7,.2,1) forwards;animation-delay:var(--d,0s)}@keyframes rin{from{opacity:0;transform:translateY(30px)}to{opacity:1;transform:none}}"""
SCN=[("r1",3.5),("r2",3.5),("r3",3.9),("r4",3.2),("r5",4.5),("r6",7.4)]
FPS=30; R='/home/claude/ads/reel3'; os.makedirs(R,exist_ok=True)
from playwright.sync_api import sync_playwright
def sh(c): subprocess.run(c,check=True,stdout=subprocess.DEVNULL,stderr=subprocess.PIPE)
enc=["-c:v","libx264","-crf","18","-preset","veryfast","-pix_fmt","yuv420p","-r",str(FPS)]
parts=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome"); pg=b.new_page(viewport={"width":540,"height":960},device_scale_factor=2)
    for (name,_,h),(k,dur) in zip(D.FR,SCN):
        html=f"<html><head><meta charset='utf-8'><style>{D.CSS}{ANIM} body{{background:#fff}} .f{{margin:0}}</style></head><body>{D.ds_scale(h)}</body></html>"
        open(f'{R}/{k}.html','w').write(html); pg.goto(f'file://{R}/{k}.html'); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(400)
        last=pg.evaluate("()=>{let l=0;[...document.querySelectorAll('.a')].forEach((e,i)=>{const d=0.1+i*0.25;e.style.setProperty('--d',d+'s');l=d});return l+0.8}")
        fr=f'{R}/fr'; shutil.rmtree(fr,ignore_errors=True); os.makedirs(fr)
        n=int(round(min(last,dur)*FPS))
        for i in range(n):
            pg.evaluate(f"()=>document.getAnimations().forEach(a=>{{a.pause();a.currentTime={i*1000/FPS}}})")
            pg.screenshot(path=f'{fr}/{i:04d}.jpg',type='jpeg',quality=92)
        pg.evaluate("()=>document.getAnimations().forEach(a=>{a.pause();a.currentTime=99999})"); pg.screenshot(path=f'{R}/{k}-last.png')
        a=f'{R}/{k}.a.mp4'; sh(["ffmpeg","-y","-framerate",str(FPS),"-i",f'{fr}/%04d.jpg',"-vf","format=yuv420p",*enc,a]); parts.append(a)
        hold=dur-n/FPS
        bb=f'{R}/{k}.b.mp4'; sh(["ffmpeg","-y","-framerate",str(FPS),"-i",f'{R}/{k}-last.png',"-vf",f"format=yuv420p,loop=-1:1,trim=duration={hold:.3f}",*enc,bb]); parts.append(bb)
    b.close()
open(f'{R}/list.txt','w').write("".join(f"file '{x}'\n" for x in parts))
sh(["ffmpeg","-y","-f","concat","-safe","0","-i",f'{R}/list.txt',"-c","copy",f'{R}/v.mp4'])
T=sum(d for _,d in SCN)
sh(["ffmpeg","-y","-i",f'{R}/v.mp4',"-i","/home/claude/ads/narr3.mp3","-stream_loop","-1","-i","/home/claude/reels/A-era-da-ia.music.wav","-filter_complex",
    f"[1:a]aresample=48000,loudnorm=I=-15:TP=-1.5,apad,atrim=0:{T:.3f}[v];[2:a]aresample=48000,volume=0.12,atrim=0:{T:.3f},afade=t=out:st={T-1.5:.3f}:d=1.5[m];[v][m]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.9[a]",
    "-map","0:v","-map","[a]","-c:v","copy","-c:a","aac","-b:a","192k","-movflags","+faststart",f'{R}/2027-01-07-reel-3-perguntas-narrado.mp4'])
print("ok",T)
