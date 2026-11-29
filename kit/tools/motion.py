# Vídeo de marca da 4metrics no estilo de marketing (MIV): cenas em HTML com animações CSS,
# renderizadas quadro a quadro (tempo controlado pela Web Animations API), sempre nítidas a 1920x1080.
# Estilos aprovados: B (editorial claro, palavra grande, bloco lima, card grande) e C (foto + interface reta por cima).
import os, subprocess, sys
from playwright.sync_api import sync_playwright
FS = "/home/claude/fonts/fs"; LOG = "/home/claude/social-media/kit/logos"; PH = "/home/claude/out/stock/full"
AI = "/home/claude/hub-4metrics/src/assets/ai"; UI = "/tmp/vitrine"
FPS = 30; W, H = 1920, 1080
ff = "".join(f"@font-face{{font-family:'{fam}';src:url('file://{FS}/{pkg}/package/files/{pre}-latin-{w}-normal.woff2');font-weight:{w}}}"
             for fam, pkg, pre in [("Inter", "fontsource-inter-5.3.0", "inter"), ("Jakarta", "fontsource-plus-jakarta-sans-5.3.0", "plus-jakarta-sans")] for w in (400, 500, 600, 700, 800))
CSS = ff + """*{box-sizing:border-box;margin:0} body{width:1920px;height:1080px;overflow:hidden;font-family:Inter;color:#05131C;-webkit-font-smoothing:antialiased;background:#fff}
.full{position:absolute;inset:0} .dots{background-image:radial-gradient(rgba(5,19,28,.07) 1.5px,transparent 1.7px);background-size:30px 30px}
.dotsd{background-image:radial-gradient(rgba(255,255,255,.08) 1.5px,transparent 1.7px);background-size:30px 30px}
.j{font-family:Jakarta;letter-spacing:-0.035em;font-weight:700}
.w{display:inline-block;opacity:0;transform:translateY(40px);animation:up .6s cubic-bezier(.2,.8,.2,1) forwards}
.k{position:relative;display:inline-block;z-index:0} .k::before{content:'';position:absolute;left:-10px;right:-10px;top:8%;bottom:4%;background:#92C549;border-radius:12px;z-index:-1;transform:scaleX(0);transform-origin:left;animation:sweep .5s cubic-bezier(.2,.8,.2,1) forwards;animation-delay:var(--kd,0s)}
.pill{display:inline-flex;align-items:center;gap:12px;background:#fff;border:1px solid #E1E7E4;border-radius:999px;padding:10px 20px;font-size:24px;font-weight:600;color:#406500;box-shadow:0 8px 24px rgba(5,19,28,.06)}
.card{border-radius:24px;background:#fff;border:1px solid #E1E7E4;box-shadow:0 40px 120px rgba(64,101,0,.22);overflow:hidden}
.glass{background:rgba(255,255,255,.95);border-radius:22px;padding:22px 26px;box-shadow:0 30px 80px rgba(5,19,28,.30)}
.in{opacity:0;animation:fadein .5s ease forwards} .pop{opacity:0;transform:scale(.85);animation:pop .55s cubic-bezier(.2,1.3,.4,1) forwards}
.slide{opacity:0;transform:translateX(80px);animation:slide .6s cubic-bezier(.2,.8,.2,1) forwards}
.ring{position:absolute;border:4px solid #92C549;border-radius:14px;box-shadow:0 0 0 8px rgba(146,197,73,.25);opacity:0;transform:scale(1.15);animation:ring .6s cubic-bezier(.2,.8,.2,1) forwards}
@keyframes up{to{opacity:1;transform:none}} @keyframes sweep{to{transform:scaleX(1)}} @keyframes fadein{to{opacity:1}}
@keyframes pop{to{opacity:1;transform:none}} @keyframes slide{to{opacity:1;transform:none}} @keyframes ring{to{opacity:1;transform:none}}
@keyframes kb{from{transform:scale(1)}to{transform:scale(1.08)}} @keyframes drift{from{transform:translateY(30px)}to{transform:translateY(-30px)}}
@keyframes zoomto{from{transform:scale(1) translate(0,0)}to{transform:scale(var(--z)) translate(var(--tx),var(--ty))}}
@keyframes out{to{opacity:0;transform:translateY(-30px)}}
"""
SPARK = '<svg viewBox="0 0 24 24" width="26" height="26" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M9.9 2.6 11 6l3.4 1.1L11 8.2 9.9 11.6 8.8 8.2 5.4 7.1 8.8 6z"/><path d="M17 11l.7 2.1 2.1.7-2.1.7L17 16.6l-.7-2.1-2.1-.7 2.1-.7z"/></svg>'

def words(text, key=None, d0=0.15, step=0.07, kd_extra=0.15):
    """Headline word by word; the key phrase gets the lime sweep after it lands."""
    out, i = [], 0
    parts = text.split(key) if key else [text]
    seq = []
    for n, p in enumerate(parts):
        seq += [(w, False) for w in p.split()]
        if key and n < len(parts) - 1: seq.append((key, True))
    for w, isk in seq:
        d = d0 + i * step; i += 1
        if isk:
            out.append(f'<span class="w" style="animation-delay:{d:.2f}s"><span class="k" style="--kd:{d + 0.35 + kd_extra:.2f}s">{w}</span></span>')
        else:
            out.append(f'<span class="w" style="animation-delay:{d:.2f}s">{w}</span>')
    return " ".join(out)

def logo(dark=False, style="position:absolute;right:80px;bottom:56px;height:34px"):
    return f'<img src="file://{LOG}/{"4metrics-logotipo-negativo.svg" if dark else "4metrics-logotipo.svg"}" style="{style}">'

def bg_light(color="#F4F7F5"):
    return (f'<div class="full" style="background:{color}"></div><div class="full dots"></div>'
            '<div style="position:absolute;right:-260px;top:-300px;width:1000px;height:1000px;border-radius:999px;background:radial-gradient(circle,rgba(146,197,73,.42),transparent 65%);animation:drift 6s linear both"></div>')

def photo(pid, pos="center", fade="linear-gradient(90deg,rgba(5,19,28,.92) 0%,rgba(5,19,28,.55) 45%,rgba(5,19,28,.10) 100%)"):
    return (f'<div class="full" style="background:url(file://{PH}/{pid}.jpg) {pos}/cover;animation:kb 6s linear both"></div>'
            f'<div class="full" style="background:{fade}"></div><div class="full dotsd"></div>')

def render(scenes, out_mp4, tmp):
    os.makedirs(tmp, exist_ok=True)
    clips = []
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = b.new_page(viewport={"width": W, "height": H})
        for n, (name, dur, body) in enumerate(scenes):
            html = f"{tmp}/{name}.html"
            open(html, "w").write(f"<html><head><meta charset='utf-8'><style>{CSS}</style></head><body>{body}</body></html>")
            pg.goto(f"file://{html}"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(300)
            pg.evaluate("document.getAnimations().forEach(a => a.pause())")
            fd = f"{tmp}/{name}"; os.makedirs(fd, exist_ok=True)
            for i in range(int(dur * FPS)):
                t = i * 1000 / FPS
                pg.evaluate(f"document.getAnimations().forEach(a => a.currentTime = {t})")
                pg.screenshot(path=f"{fd}/{i:05d}.jpg", type="jpeg", quality=92)
            clip = f"{tmp}/{name}.mp4"; part = f"{tmp}/{name}.part.mp4"
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-framerate", str(FPS), "-i", f"{fd}/%05d.jpg", "-c:v", "libx264", "-crf", "17", "-preset", "veryfast", "-pix_fmt", "yuv420p", part], check=True)
            os.replace(part, clip); clips.append(clip)
        b.close()
    lst = f"{tmp}/list.txt"; open(lst, "w").writelines(f"file '{c}'\n" for c in clips)
    part = out_mp4.replace(".mp4", ".part.mp4")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", "-movflags", "+faststart", part], check=True)
    os.replace(part, out_mp4)
