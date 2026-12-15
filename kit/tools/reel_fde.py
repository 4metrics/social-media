# Reel FDE (Forward Data Engineer) · narrado. Antigo cabeçalho: Reel 07/01/2027 · "3 perguntas que o seu time não consegue responder hoje" · só música (texto das telas aprovado pelo Gabriel em 14/12)
import sys, subprocess, shutil, os
sys.path.insert(0,'/home/claude/social-media/kit/tools'); sys.path.insert(0,'/home/claude/ads')
import ds4m as D
exec(open('/home/claude/ads/ads.py').read().split('# ---------- 1.')[0])  # helpers: chip, notif, ailogos
from ds4m import frame, title, btn, ico
D.FR.clear()
def AN(x,cls="a"): return f'<div class="{cls}">{x}</div>'
def q(n,t,hl,sub,theme): return f'''{AN(f'<span class="badge">Pergunta {n}</span>')}{AN(title(t,hl,"display",theme))}{AN(f'<p class="h2 muted">{sub}</p>')}'''

L="/home/claude/site-4metrics/src/assets/logos"; AIL="/home/claude/site-4metrics/public/brand/ai"
def lgo(f): return f'<span style="width:40px;height:40px;border-radius:999px;border:1px solid #E1E7E4;background:#fff;display:inline-flex;align-items:center;justify-content:center"><img src="file://{L}/{f}" style="width:20px;height:20px"></span>'
def AD(x,d,cls="a"): return f'<div class="{cls}" data-d="{d}">{x}</div>'
frame("r1","st","photo",f'''<div class="mid" style="justify-content:flex-end;gap:18px">{AN('<span class="badge">Forward Data Engineer</span>')}{AN(title("Quem faz a IA entender o seu negócio?","entender o seu negócio?","display","photo"))}</div>''',photo=("3861969","center 30%"))
frame("r2","st","light",f'''<div class="mid" style="gap:20px">{AN(title("3 números diferentes para a mesma receita.","3 números","h1","light"))}
{AN('<div class="card" style="padding:16px 18px;display:grid;gap:12px">'+"".join(f'<div style="display:flex;justify-content:space-between;align-items:center"><span style="display:flex;gap:10px;align-items:center">{lgo(f)}<span class="small" style="font-weight:600">{n}</span></span><span class="metric">{v}</span></div>' for f,n,v in (("hubspot-color.svg","CRM","R$ 4,1 mi"),("totvs-color.svg","ERP","R$ 3,8 mi"),("googlesheets.svg","Planilha","R$ 4,4 mi")))+'</div>')}
{AD('<p class="h2">E a IA escolhe um.</p>',3.9)}</div>''')
frame("r3","st","light",f'''<div class="mid" style="gap:18px">
{AD('<div class="card" style="padding:18px;display:grid;gap:6px"><span class="label">No mercado</span><p class="h2" style="position:relative">Forward <span style="position:relative;display:inline-block">Deployed<i class="strike"></i></span> Engineer</p><p class="small muted">O engenheiro que trabalha dentro da empresa do cliente.</p></div>',0.2)}
{AD('<div class="card feat" style="padding:18px;display:grid;gap:6px"><span class="label">Na 4metrics</span><p class="h2">Forward <span class="mark">Data</span> Engineer</p><p class="small muted">A gente adaptou para dados: o engenheiro de dados ao lado do seu time.</p></div>',5.9)}</div>''')
frame("r4","st","photo",f'''<div class="mid" style="justify-content:center;gap:18px">
{AN('<div class="card feat" style="padding:16px 18px;display:grid;gap:8px"><div style="display:flex;justify-content:space-between"><span class="label">Métrica oficial</span><span class="badge" style="background:#EAF5DD;color:#406500">v1 · verificada</span></div><p class="h2" style="color:#05131C">Receita líquida</p><p class="small muted">Valor faturado menos devoluções e impostos. Fonte: ERP.</p></div>')}
{AN(title("Ele escreve a regra de cada número. Uma vez.","Uma vez.","h1","photo"))}</div>''',photo=("7213549","center 40%"))
frame("r5","st","light",f'''<div class="mid" style="gap:18px">{AN(title("Ele ensina a IA a falar a língua da sua empresa.","a língua da sua empresa.","h1","light"))}
{AN('<div style="display:flex;flex-wrap:wrap;gap:8px">'+"".join(f'<span class="card" style="padding:8px 12px;font-size:15px;font-weight:500;border-radius:10px">{x}</span>' for x in ("Meta do trimestre","O que conta como venda","Sazonalidade","Política de desconto","Etapas do funil"))+'</div>')}</div>''')
frame("r6","st","photo",f'''<div class="mid" style="justify-content:center;gap:18px">
{AN('<div class="card" style="padding:16px;display:grid;gap:12px">'+"".join(f'<div style="display:flex;justify-content:space-between"><span class="small" style="font-weight:600">{a}</span><span class="small" style="color:{c};font-weight:600">{b}</span></div>' for a,b,c in (("Vendedor · Sul","✓ Só a própria carteira","#406500"),("Gerente comercial","✓ Todas as regiões","#406500"),("Margem por vendedor","✕ Só diretoria","#C8372D")))+'</div>')}
{AN(title("Quem não vê no sistema, também não vê na IA.","também não vê na IA.","h1","photo"))}</div>''',photo=("3184339","center 40%"))
frame("r7","st","light",f'''<div class="mid" style="gap:16px">{AN('<p class="giant">14 dias<span style="color:#92C549">.</span></p>')}
{AN('<p class="h2">3 oportunidades de receita.</p>')}
{AN('<div style="display:flex;gap:10px;align-items:center;border-radius:12px;padding:12px 14px;font-weight:600;background:rgba(200,55,45,.06);border:1px solid rgba(200,55,45,.25)">↘ Onde a receita trava</div>')}
{AN('<div style="display:flex;gap:10px;align-items:center;border-radius:12px;padding:12px 14px;font-weight:600;background:rgba(146,197,73,.14);border:1px solid rgba(146,197,73,.55)">↗ Onde ela pode crescer</div>')}</div>''')
frame("r8","st","lima",f'''<div class="mid" style="gap:22px">{AN(title("Quer um Forward Data Engineer na sua empresa?","","h1","lima"))}
{AN('<p class="body" style="color:#1F3A12">Em 14 dias, 3 oportunidades de receita. Ou devolvemos o valor.</p>')}
{AN(btn("Agende uma conversa"))}</div>''')

ANIM=""".f .badge{border-radius:6px;background:#05131C;color:#fff;border:none} .photo .badge{background:#05131C;color:#fff} .giant{font-family:'Plus Jakarta Sans';font-weight:800;font-size:96px;line-height:96px;letter-spacing:-0.05em;margin:0} .photo .card{background:#fff;color:#05131C;border-color:#E1E7E4} .photo .card .muted,.photo .card .label{color:#4F5B63} .strike{position:absolute;left:-2px;right:-2px;top:52%;height:3px;background:#C8372D;transform-origin:left;transform:scaleX(0);animation:sx .6s ease forwards;animation-delay:3.3s} @keyframes sx{to{transform:scaleX(1)}} .a{opacity:0;animation:rin .7s cubic-bezier(.2,.7,.2,1) forwards;animation-delay:var(--d,0s)}@keyframes rin{from{opacity:0;transform:translateY(30px)}to{opacity:1;transform:none}}"""
SCN=[("r1",2.5),("r2",5.2),("r3",7.8),("r4",3.4),("r5",2.8),("r6",3.5),("r7",3.4),("r8",5.2)]
FPS=30; R='/home/claude/ads/reelfde'; os.makedirs(R,exist_ok=True)
from playwright.sync_api import sync_playwright
def sh(c): subprocess.run(c,check=True,stdout=subprocess.DEVNULL,stderr=subprocess.PIPE)
enc=["-c:v","libx264","-crf","18","-preset","veryfast","-pix_fmt","yuv420p","-r",str(FPS)]
parts=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome"); pg=b.new_page(viewport={"width":540,"height":960},device_scale_factor=2)
    for (name,_,h),(k,dur) in zip(D.FR,SCN):
        html=f"<html><head><meta charset='utf-8'><style>{D.CSS}{ANIM} body{{background:#fff}} .f{{margin:0}}</style></head><body>{D.ds_scale(h)}</body></html>"
        open(f'{R}/{k}.html','w').write(html); pg.goto(f'file://{R}/{k}.html'); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(400)
        last=pg.evaluate("()=>{let l=0;[...document.querySelectorAll('.a')].forEach((e,i)=>{const d=0.1+i*0.25;const dd=e.dataset.d?parseFloat(e.dataset.d):null;const d2=dd!==null?dd:d;e.style.setProperty('--d',d2+'s');l=Math.max(l,d2)});l=Math.max(l,document.querySelector('.strike')?3.3:0);return l+0.9}")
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
sh(["ffmpeg","-y","-i",f'{R}/v.mp4',"-i","/home/claude/ads/narr-fde.mp3","-stream_loop","-1","-i","/home/claude/reels/A-era-da-ia.music.wav","-filter_complex",
    f"[1:a]aresample=48000,loudnorm=I=-15:TP=-1.5,apad,atrim=0:{T:.3f}[v];[2:a]aresample=48000,volume=0.12,atrim=0:{T:.3f},afade=t=out:st={T-1.5:.3f}:d=1.5[m];[v][m]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.9[a]",
    "-map","0:v","-map","[a]","-c:v","copy","-c:a","aac","-b:a","192k","-movflags","+faststart",f'{R}/reel-fde-narrado.mp4'])
print("ok",T)
