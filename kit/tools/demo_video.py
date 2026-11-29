# Vídeo de demonstração da 4metrics (16:9, 1920x1080): quadros gravados da plataforma (e2e demo.spec.ts)
# + legenda de cada cena na MIV + cenas da marca (IA, por trás, CTA). Texto das cenas aprovado em 28/11/2026.
import json, os, subprocess, shutil
from playwright.sync_api import sync_playwright
FS = "/home/claude/fonts/fs"; LOG = "/home/claude/social-media/kit/logos"; AI = "/home/claude/hub-4metrics/src/assets/ai"
OUT = "/home/claude/out/demo"; TMP = f"{OUT}/tmp"; os.makedirs(TMP, exist_ok=True)
W, H = 1920, 1080; SX, SY, SW, SH = 240, 246, 1440, 810  # onde a tela gravada entra
ff = "".join(f"@font-face{{font-family:'{fam}';src:url('file://{FS}/{pkg}/package/files/{pre}-latin-{w}-normal.woff2');font-weight:{w}}}"
             for fam, pkg, pre in [("Inter", "fontsource-inter-5.3.0", "inter"), ("Jakarta", "fontsource-plus-jakarta-sans-5.3.0", "plus-jakarta-sans")] for w in (400, 500, 600, 700, 800))
BASE = ff + """*{box-sizing:border-box;margin:0} body{width:1920px;height:1080px;overflow:hidden;font-family:Inter;color:#05131C;-webkit-font-smoothing:antialiased}
.bg{position:absolute;inset:0;background:#F4F7F5} .dots{position:absolute;inset:0;background-image:radial-gradient(rgba(5,19,28,.07) 1.4px,transparent 1.6px);background-size:28px 28px}
.glow{position:absolute;right:-200px;top:-260px;width:800px;height:800px;border-radius:999px;background:radial-gradient(circle,rgba(146,197,73,.40),transparent 65%)}
.j{font-family:Jakarta;letter-spacing:-0.03em;font-weight:700} .k{background:#92C549;border-radius:10px;padding:0 10px;-webkit-box-decoration-break:clone}
.pill{display:inline-flex;align-items:center;gap:10px;background:#fff;border:1px solid #E1E7E4;border-radius:999px;padding:8px 16px;font-size:20px;font-weight:600;color:#406500}
.chip{display:inline-flex;align-items:center;gap:12px;background:#fff;border:1px solid #E1E7E4;border-radius:999px;padding:14px 22px;font-size:26px;font-weight:500;box-shadow:0 10px 30px rgba(5,19,28,.08)}
.ui{background:#fff;border-radius:22px;border:1px solid #E1E7E4;box-shadow:0 30px 80px rgba(64,101,0,.16)}
.btn{display:inline-flex;align-items:center;gap:12px;background:#05131C;color:#fff;border-radius:12px;padding:20px 30px;font-weight:600;font-size:28px}"""
SPARK = '<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M9.9 2.6 11 6l3.4 1.1L11 8.2 9.9 11.6 8.8 8.2 5.4 7.1 8.8 6z"/><path d="M17 11l.7 2.1 2.1.7-2.1.7L17 16.6l-.7-2.1-2.1-.7 2.1-.7z"/></svg>'
ARROW = '<svg viewBox="0 0 24 24" width="26" height="26" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14"/><path d="m12 5 7 7-7 7"/></svg>'

def kw(t, k): return t.replace(k, f'<span class="k">{k}</span>', 1) if k else t
def frame_bg(label, text, k):
    return f'''<div class="bg"></div><div class="dots"></div><div class="glow"></div>
<div style="position:absolute;left:{SX}px;right:{SX}px;top:44px;display:flex;align-items:center;gap:24px"><span class="pill">{SPARK}{label}</span>
<h1 class="j" style="font-size:46px;line-height:60px;flex:1">{kw(text, k)}</h1></div>
<div style="position:absolute;left:{SX}px;top:{SY-36}px;width:{SW}px;height:{SH+36}px;border-radius:18px;background:#fff;border:1px solid #D5DED9;box-shadow:0 30px 90px rgba(5,19,28,.16)"></div>
<div style="position:absolute;left:{SX+18}px;top:{SY-23}px;display:flex;gap:8px">{"".join('<i style="width:11px;height:11px;border-radius:9px;background:#D5DED9;display:block"></i>' for _ in range(3))}</div>
<div style="position:absolute;left:{SX+SW//2-150}px;width:300px;top:{SY-29}px;height:22px;border-radius:7px;background:#F4F7F5;font-size:13px;color:#7F8D88;text-align:center;line-height:22px">hub.4metrics.com.br</div>
<img src="file://{LOG}/4metrics-logotipo.svg" style="position:absolute;right:{SX}px;bottom:-200px;height:28px">'''

# Recorte de cada cena na tela gravada (px de CSS, viewport 1920x1080; 1440 de largura = 1:1, nítido), sempre 16:9: lê melhor que a tela inteira.
CROP = {"leitura": (380, 20, 1440), "destaques": (380, 20, 1440), "profunda": (480, 0, 1440), "pergunte": (380, 60, 1440),
        "metricas": (150, 200, 1440), "alertas": (480, 0, 1440)}
SCENES = [  # (cena da gravação ou da marca, rótulo, texto aprovado, palavra-chave)
 ("home", "Home", "Sua empresa inteira em uma tela.", "uma tela"),
 ("painel", "Painéis", "Painéis com os números oficiais, sem montar nada.", "números oficiais"),
 ("leitura", "Leitura com IA", "Todo dia: o que mudou, por quê e o próximo passo.", "próximo passo"),
 ("destaques", "Destaques", "Cada destaque explica o porquê.", "porquê"),
 ("profunda", "Análise profunda", "Precisa ir mais fundo? Um clique.", "Um clique."),
 ("pergunte", "Pergunte", "Pergunte em português. A resposta vem com gráfico.", "com gráfico"),
 ("metricas", "Métricas oficiais", "Toda métrica com regra e fonte, verificada.", "verificada"),
 ("alertas", "Envios e alertas", "O número chega no WhatsApp, e-mail, Slack e Teams.", "chega"),
 ("ia", "Na sua IA", "Claude, ChatGPT, Gemini e Copilot com os mesmos números.", "mesmos números"),
 ("acessos", "Acessos", "Cada gerente vê só a sua região.", "só a sua região"),
 ("portras", "Por trás", "Nosso time conecta, modela e governa. Você só acessa.", "Você só acessa."),
 ("cta", "", "", ""),
]

def brand_html(name):
    if name == "ia":
        logos = "".join(f'<span class="chip"><img src="file://{AI}/{f}.svg" style="height:30px;width:30px">{n}</span>' for f, n in (("claude", "Claude"), ("chatgpt", "ChatGPT"), ("gemini", "Gemini"), ("copilot", "Copilot")))
        return f'''<div class="bg"></div><div class="dots"></div><div class="glow"></div>
<div style="position:absolute;left:{SX}px;top:44px;display:flex;align-items:center;gap:24px"><span class="pill">{SPARK}Na sua IA</span><h1 class="j" style="font-size:46px;line-height:60px">{kw("Claude, ChatGPT, Gemini e Copilot com os mesmos números.", "mesmos números")}</h1></div>
<div class="ui" style="position:absolute;left:{SX}px;top:220px;width:900px;padding:36px 40px">
 <div style="display:flex;justify-content:flex-end"><div style="background:#05131C;color:#fff;border-radius:22px 22px 6px 22px;padding:18px 24px;font-size:26px;max-width:640px">Qual foi a margem do Nordeste em novembro?</div></div>
 <div style="display:flex;gap:16px;margin-top:28px"><img src="file://{AI}/claude.svg" style="height:40px;width:40px;flex:none">
 <div style="font-size:26px;line-height:38px">A margem do Nordeste foi <b>18,9%</b> de 1 a 27/11, 4,5 pontos abaixo da média de 23,4%.<div style="margin-top:16px;display:inline-flex;gap:10px;align-items:center;background:#EAF5DD;color:#406500;border-radius:999px;padding:8px 16px;font-size:20px;font-weight:600"><img src="file://{LOG}/4metrics-simbolo.svg" style="height:20px">Métrica oficial · 4metrics</div></div></div></div>
<div style="position:absolute;left:1200px;top:260px;width:480px;display:flex;flex-direction:column;gap:18px">{logos}<p style="font-size:24px;line-height:34px;color:#4F5B63;margin-top:12px">Pelo MCP, a IA que o seu time já usa responde com as métricas oficiais da 4metrics.</p></div>
<img src="file://{LOG}/4metrics-logotipo.svg" style="position:absolute;right:{SX}px;bottom:48px;height:30px">'''
    if name == "portras":
        steps = "".join(f'<div class="ui" style="padding:30px 36px;display:flex;gap:28px;align-items:center;box-shadow:none"><span class="j" style="font-size:56px;color:#406500;width:44px">{n}</span><span style="font-size:32px;line-height:44px"><b>{a}</b> {b}</span></div>' for n, a, b in (("1", "Conecta", "CRM, ERP, mídia e planilhas."), ("2", "Modela", "as regras do negócio com o seu time."), ("3", "Governa", "as métricas oficiais, verificadas.")))
        chips = "".join(f'<span class="chip">{t}</span>' for t in ("CRM", "ERP", "Meta Ads", "Google Ads", "Planilhas", "E-commerce", "+50 fontes"))
        return f'''<div class="bg" style="background:#EAF5DD"></div><div class="dots"></div><div class="glow"></div>
<div style="position:absolute;left:{SX}px;top:44px;display:flex;align-items:center;gap:24px"><span class="pill">{SPARK}Por trás</span><h1 class="j" style="font-size:46px;line-height:60px">{kw("Nosso time conecta, modela e governa. Você só acessa.", "Você só acessa.")}</h1></div>
<div style="position:absolute;left:{SX}px;top:230px;width:860px;display:flex;flex-direction:column;gap:18px">{steps}</div>
<div style="position:absolute;left:1180px;top:240px;width:520px;display:flex;flex-wrap:wrap;gap:14px">{chips}</div>
<p class="j" style="position:absolute;left:1180px;top:560px;width:520px;font-size:40px;line-height:50px">Sem montar time de dados. <span class="k">Primeiro insight em até 14 dias.</span></p>
<img src="file://{LOG}/4metrics-logotipo.svg" style="position:absolute;right:{SX}px;bottom:48px;height:30px">'''
    if name == "cta":
        return f'''<div class="bg" style="background:#92C549"></div><div class="dots"></div>
<div style="position:absolute;left:240px;right:240px;top:300px"><h1 class="j" style="font-size:104px;line-height:110px">Dashboard nunca foi a etapa final.</h1>
<p style="font-size:38px;margin-top:28px;font-weight:500">Sua empresa precisa de respostas.</p><div style="margin-top:44px"><span class="btn">Agende um diagnóstico {ARROW}</span></div></div>
<img src="file://{LOG}/4metrics-logo-sobre-lima.svg" style="position:absolute;left:240px;bottom:80px;height:48px">'''

def render_pngs():
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = b.new_page(viewport={"width": W, "height": H})
        for name, label, text, k in SCENES:
            body = brand_html(name) if name in ("ia", "portras", "cta") else frame_bg(label, text, k)
            open(f"{TMP}/{name}.html", "w").write(f"<html><head><meta charset='utf-8'><style>{BASE}</style></head><body>{body}</body></html>")
            pg.goto(f"file://{TMP}/{name}.html"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(300)
            pg.screenshot(path=f"{TMP}/{name}.png")
        b.close()

def sh(cmd): subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)

def scene_clip(name, src, t0, t1, out):
    """Quadros de [t0, t1) da gravação -> 30 fps, encaixados na moldura da cena."""
    idx = json.load(open(f"{src}/index.json")); fr = idx["frames"]
    before = [f for f in fr if f["t"] <= t0]; inside = [f for f in fr if t0 < f["t"] < t1]
    seq = ([{**before[-1], "t": t0}] if before else []) + inside
    lst = f"{TMP}/{name}.txt"
    with open(lst, "w") as fh:
        for i, f in enumerate(seq):
            nxt = seq[i + 1]["t"] if i + 1 < len(seq) else t1
            fh.write(f"file '{src}/{f['file']}'\nduration {max(nxt - f['t'], 0.001):.4f}\n")
        fh.write(f"file '{src}/{seq[-1]['file']}'\n")
    dur = t1 - t0
    cx, cy, cw = CROP.get(name, (0, 0, 1920)); k = 1  # quadros em px de CSS (screencast não usa a densidade de tela)
    crop = f"crop={int(cw*k)}:{int(cw*9/16*k)}:{int(cx*k)}:{int(cy*k)},"
    flt = (f"[0:v]fps=30,{crop}scale={SW}:{SH}:flags=lanczos,format=rgba[s];[1:v]format=rgba[bg];[bg][s]overlay={SX}:{SY},"
           f"fade=t=in:st=0:d=0.35,fade=t=out:st={dur-0.35:.2f}:d=0.35,format=yuv420p[v]")
    tmp = out.replace(".mp4", ".part.mp4")
    sh(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-loop", "1", "-i", f"{TMP}/{name}.png", "-filter_complex", flt, "-map", "[v]",
        "-t", f"{dur:.2f}", "-r", "30", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", tmp])
    os.replace(tmp, out)

def still_clip(name, dur, out):
    tmp = out.replace(".mp4", ".part.mp4")
    sh(["ffmpeg", "-y", "-framerate", "30", "-i", f"{TMP}/{name}.png", "-vf",
        f"format=yuv420p,loop=-1:1,trim=duration={dur},fade=t=in:st=0:d=0.35,fade=t=out:st={dur-0.35:.2f}:d=0.35",
        "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-r", "30", tmp])
    os.replace(tmp, out)

if __name__ == "__main__":
    render_pngs()
    rec = {"": "/tmp/demo", "sul": "/tmp/demo-sul"}
    marks = {}
    for key, src in rec.items():
        m = json.load(open(f"{src}/index.json"))["marks"]
        for i in range(len(m) - 1): marks[m[i]["scene"]] = (src, m[i]["t"], m[i + 1]["t"])
    parts = []
    for name, *_ in SCENES:
        out = f"{TMP}/c-{name}.mp4"
        if name in marks:
            src, t0, t1 = marks[name]
            scene_clip(name, src, t0, min(t1, t0 + 9.5), out)
        else:
            still_clip(name, {"ia": 5.5, "portras": 5.5, "cta": 4.5}[name], out)
        parts.append(out)
    with open(f"{TMP}/all.txt", "w") as fh: fh.writelines(f"file '{p}'\n" for p in parts)
    final = f"{OUT}/4metrics-demo-16x9-v2.mp4"; tmp = final.replace(".mp4", ".part.mp4")
    sh(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", f"{TMP}/all.txt", "-c", "copy", "-movflags", "+faststart", tmp]); os.replace(tmp, final)
    print(final)
