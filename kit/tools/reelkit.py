# Motor de Reels animados da 4metrics (MIV + padrão sonoro).
# Cada cena é um frame "st" do ds4m. Elementos com class "a" entram em sequência (ou no tempo de data-d).
# A duração da cena = fim da animação + tempo de leitura. Depois: concat + trilha4m (trilha, whooshes, pops, assinatura).
import os, re, shutil, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ds4m as D
from ds4m import frame, title, btn, ico
import trilha4m

L = "/home/claude/site-4metrics/src/assets/logos"
AIL = "/home/claude/site-4metrics/public/brand/ai"
MARK = "/home/claude/site-4metrics/public/brand/4metrics-favicon-claro.svg"
FPS = 30

D.LUCIDE.update({
 "x": '<path d="M18 6 6 18"/><path d="m6 6 12 12"/>',
 "trending-down": '<polyline points="22 17 13.5 8.5 8.5 13.5 2 7"/><polyline points="16 17 22 17 22 11"/>',
 "trending-up": '<polyline points="22 7 13.5 15.5 8.5 10.5 2 17"/><polyline points="16 7 22 7 22 13"/>',
 "user": '<path d="M19 21v-2a4 4 0 0 0-4-4H9a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/>',
 "file": '<path d="M15 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7Z"/><path d="M14 2v4a2 2 0 0 0 2 2h4"/>',
 "lock": '<rect x="3" y="11" width="18" height="11" rx="2"/><path d="M7 11V7a5 5 0 0 1 10 0v4"/>',
 "lightbulb": '<path d="M9 18h6M10 22h4"/><path d="M12 2a7 7 0 0 0-4 12.7V17h8v-2.3A7 7 0 0 0 12 2Z"/>',
 "brain": '<path d="M12 5a3 3 0 1 0-5.997.125 4 4 0 0 0-2.526 5.77 4 4 0 0 0 .556 6.588A4 4 0 1 0 12 18Z"/><path d="M12 5a3 3 0 1 1 5.997.125 4 4 0 0 1 2.526 5.77 4 4 0 0 1-.556 6.588A4 4 0 1 1 12 18Z"/><path d="M12 5v13"/>',
 "map-pin": '<path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0Z"/><circle cx="12" cy="10" r="3"/>',
 "eye": '<path d="M2 12s3-7 10-7 10 7 10 7-3 7-10 7-10-7-10-7Z"/><circle cx="12" cy="12" r="3"/>',
 "sparkles": '<path d="m12 3-1.9 5.8a2 2 0 0 1-1.3 1.3L3 12l5.8 1.9a2 2 0 0 1 1.3 1.3L12 21l1.9-5.8a2 2 0 0 1 1.3-1.3L21 12l-5.8-1.9a2 2 0 0 1-1.3-1.3Z"/>',
 "info": '<circle cx="12" cy="12" r="10"/><path d="M12 16v-4M12 8h.01"/>',
 "bell": '<path d="M6 8a6 6 0 0 1 12 0c0 7 3 9 3 9H3s3-2 3-9"/><path d="M10.3 21a1.94 1.94 0 0 0 3.4 0"/>',
})

ANIM = """
.f .badge{border-radius:6px;background:#05131C;color:#fff;border:none;padding:4px 10px;font-weight:500}
.photo .card{background:#fff;color:#05131C;border-color:#E1E7E4}.photo .card .muted,.photo .card .label{color:#4F5B63}
.a{opacity:0;animation:rin .7s cubic-bezier(.2,.7,.2,1) forwards;animation-delay:var(--d,0s)}
@keyframes rin{from{opacity:0;transform:translateY(30px)}to{opacity:1;transform:none}}
.lg{width:44px;height:44px;border-radius:999px;border:1px solid #E1E7E4;background:#fff;display:inline-flex;align-items:center;justify-content:center;box-shadow:0 4px 14px rgba(5,19,28,.08)}
.lg img{width:22px;height:22px}
.row{display:flex;align-items:center;gap:10px}.between{display:flex;justify-content:space-between;align-items:center;gap:10px}
.ui{padding:16px 18px;display:grid;gap:10px}
.pill{display:inline-flex;align-items:center;gap:6px;border-radius:6px;padding:3px 9px;font-size:13px;font-weight:600;line-height:18px}
.pill.g{background:#EAF5DD;color:#406500}.pill.r{background:rgba(200,55,45,.08);color:#B42318}.pill.n{background:#05131C;color:#fff}.pill.s{background:#F1F4F2;color:#4F5B63}
.li{display:flex;gap:10px;align-items:flex-start;padding:10px 0;border-top:1px solid #EEF1EF}.li:first-child{border-top:none;padding-top:0}
.t15{font-size:15px;line-height:21px;font-weight:600}.t13{font-size:13px;line-height:18px;color:#4F5B63}
.sw{width:40px;height:22px;border-radius:999px;background:#D5DBD7;position:relative;flex:none;animation:swon .01s linear forwards;animation-delay:var(--sw,99s)}
.sw:after{content:"";position:absolute;top:3px;left:3px;width:16px;height:16px;border-radius:999px;background:#fff;transition:none;animation:knob .35s ease forwards;animation-delay:var(--sw,99s)}
@keyframes swon{to{background:#92C549}}@keyframes knob{to{transform:translateX(18px)}}
.hl{box-shadow:0 0 0 2px #92C549,0 0 24px rgba(146,197,73,.45)}
.lima-block{background:#92C549;color:#05131C;border-radius:14px;padding:14px 16px}
.av{width:28px;height:28px;border-radius:999px;background:#05131C;color:#fff;display:inline-flex;align-items:center;justify-content:center;font-size:12px;font-weight:600;margin-left:-6px;border:2px solid #fff}
.flow{display:grid;gap:8px}.flow .n{display:flex;align-items:center;gap:10px;background:#fff;border:1px solid #E1E7E4;border-radius:12px;padding:10px 14px;font-weight:600;font-size:16px}
.flow .k{width:26px;height:26px;border-radius:6px;background:#EAF5DD;color:#406500;display:inline-flex;align-items:center;justify-content:center;font-size:13px;font-weight:700}
.arrow{color:#92C549;text-align:center;font-size:16px;line-height:10px}
.bubble{background:#05131C;color:#fff;border-radius:16px 16px 4px 16px;padding:12px 14px;font-size:16px;line-height:22px;justify-self:end;max-width:85%}
"""


def AN(x, d=None, cls="a"):
    return f'<div class="{cls}"' + (f' data-d="{d}"' if d is not None else "") + f'>{x}</div>'


def lgo(f):
    return f'<span class="lg"><img src="file://{L}/{f}"></span>'


def ai_logos(s=26):
    return '<span class="row" style="gap:12px">' + "".join(f'<span class="lg"><img src="file://{AIL}/{a}.svg" style="width:{s - 4}px;height:{s - 4}px"></span>' for a in ("openai", "claude", "gemini", "copilot")) + "</span>"


def mark(s=18):
    return f'<img src="file://{MARK}" style="width:{s}px;height:{s}px">'


def cta(selo=None):
    s = f'<span class="badge">{selo}</span>' if selo else ""
    return ("lima", f'''<div class="mid" style="gap:20px">{AN(s) if s else ""}{AN(title("Encontre onde a receita trava e onde ela pode crescer.", "", "h1", "lima"))}
{AN('<p class="body" style="color:#1F3A12">Sem depender de time técnico. Em 14 dias, 3 oportunidades de receita. Ou devolvemos o valor.</p>')}
{AN(btn("Agende uma conversa"))}</div>''', None)


def visible_words(h):
    t = re.sub(r"<[^>]+>", " ", h)
    return len([w for w in t.split() if any(c.isalpha() for c in w)])


def render(slug, scenes, outdir, final=None):
    """scenes: list of (theme, body, photo). Writes outdir/<slug>.mp4 with the 4metrics sound pattern."""
    os.makedirs(outdir, exist_ok=True)
    W = f"{outdir}/_{slug}"
    shutil.rmtree(W, ignore_errors=True); os.makedirs(W)
    D.FR.clear()
    for i, (theme, body, photo) in enumerate(scenes):
        frame(f"s{i}", "st", theme, body, photo=photo)
    from playwright.sync_api import sync_playwright
    enc = ["-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-r", str(FPS)]
    sh = lambda c: subprocess.run(c, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
    parts, cuts, pops, t0 = [], [], [], 0.0
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = b.new_page(viewport={"width": 540, "height": 960}, device_scale_factor=2)
        for k, (name, _, h) in enumerate(D.FR):
            html = f"<html><head><meta charset='utf-8'><style>{D.CSS}{ANIM} body{{background:#fff;margin:0}} .f{{margin:0}}</style></head><body>{D.ds_scale(h)}</body></html>"
            open(f"{W}/{name}.html", "w").write(html)
            pg.goto(f"file://{W}/{name}.html"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(350)
            info = pg.evaluate("""()=>{let l=0,c=[];[...document.querySelectorAll('.a')].forEach((e,i)=>{const d=e.dataset.d?parseFloat(e.dataset.d):0.15+i*0.35;e.style.setProperty('--d',d+'s');l=Math.max(l,d);if(e.querySelector('.card,.lg,.pill,.n,.bubble')||e.classList.contains('card'))c.push(d+0.15)});
              document.querySelectorAll('[data-end]').forEach(e=>{l=Math.max(l,parseFloat(e.dataset.end))});document.querySelectorAll('[data-sw]').forEach(e=>{const s=parseFloat(e.dataset.sw);e.style.setProperty('--sw',s+'s');l=Math.max(l,s)});return {last:l+0.8,cards:c}}""")
            anim = info["last"]
            dur = anim + min(max(visible_words(h) / 3.0, 1.6), 4.2)
            fr = f"{W}/fr"; shutil.rmtree(fr, ignore_errors=True); os.makedirs(fr)
            n = int(round(anim * FPS))
            for i in range(n):
                pg.evaluate(f"()=>document.getAnimations().forEach(a=>{{a.pause();a.currentTime={i * 1000 / FPS}}})")
                pg.screenshot(path=f"{fr}/{i:04d}.jpg", type="jpeg", quality=92)
            pg.evaluate("()=>document.getAnimations().forEach(a=>{a.pause();a.currentTime=99999})")
            pg.screenshot(path=f"{W}/{name}-last.png")
            a = f"{W}/{name}.a.mp4"; sh(["ffmpeg", "-y", "-framerate", str(FPS), "-i", f"{fr}/%04d.jpg", "-vf", "format=yuv420p", *enc, a])
            bb = f"{W}/{name}.b.mp4"; sh(["ffmpeg", "-y", "-framerate", str(FPS), "-i", f"{W}/{name}-last.png", "-vf", f"format=yuv420p,loop=-1:1,trim=duration={dur - n / FPS:.3f}", *enc, bb])
            parts += [a, bb]
            if k: cuts.append(t0)
            pops += [t0 + c for c in info["cards"]]
            t0 += n / FPS + round((dur - n / FPS) * FPS) / FPS
        b.close()
    open(f"{W}/list.txt", "w").write("".join(f"file '{x}'\n" for x in parts))
    sh(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", f"{W}/list.txt", "-c", "copy", f"{W}/v.mp4"])
    out = f"{outdir}/{slug}.mp4"
    trilha4m.mix(f"{W}/v.mp4", out, cortes=cuts, pops=pops[:14])
    # sheet of the last frames
    from PIL import Image
    ims = [Image.open(f"{W}/s{i}-last.png").convert("RGB").resize((216, 384)) for i in range(len(scenes))]
    sh_ = Image.new("RGB", (216 * len(ims), 384), "white")
    for i, im in enumerate(ims): sh_.paste(im, (i * 216, 0))
    sh_.save(f"{outdir}/{slug}-sheet.jpg", quality=80)
    return out, t0
