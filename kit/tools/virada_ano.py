# 4metrics · virada de ano (29/12/2026 a 10/01/2027): datas comemorativas no fim do ano, provocações no início.
# Estilos aprovados: C (foto real + interface reta) e B (editorial claro). Nunca card torto. CTA: Agende uma conversa.
import sys, os
sys.path.insert(0, "/home/claude/social-media/kit/tools")
import pd_base
pd_base.OUT = OUT = "/home/claude/out/virada-ano"; os.makedirs(OUT, exist_ok=True)
from pd_base import CSS, P, page, photo, light, logo, at, ic, AIROW, LOG, PH, sync_playwright

GRAIN = "background-image:url(file:///home/claude/social-media/kit/assets/grain.svg);mix-blend-mode:overlay;opacity:.35"
def ttl(t, size=40, color="#05131C", top=None, bottom=None, left=36, right=36):
    pos = f"top:{top}px" if top is not None else f"bottom:{bottom}px"
    return f'<h1 class="j" style="position:absolute;left:{left}px;right:{right}px;{pos};font-size:{size}px;line-height:{int(size*1.14)}px;color:{color}">{t}</h1>'
def txt(t, top=None, size=18, color="#4F5B63", w=500, bottom=None):
    pos = f"top:{top}px" if top is not None else f"bottom:{bottom}px"
    return f'<p style="position:absolute;left:36px;right:36px;{pos};font-size:{size}px;line-height:{int(size*1.45)}px;color:{color};font-weight:{w}">{t}</p>'
def g(t): return f'<span style="color:#92C549">{t}</span>'
def k(t): return f'<span class="k">{t}</span>'
def ui(inner, pad="18px 20px"): return f'<div class="ui" style="padding:{pad}">{inner}</div>'
def bw(pid, pos, css):
    return (f'<div style="position:absolute;{css};overflow:hidden"><div style="position:absolute;inset:0;background:url(file://{PH}/{pid}.jpg) {pos}/cover;filter:grayscale(1) contrast(1.18) brightness(1.02)"></div>'
            f'<div style="position:absolute;inset:0;{GRAIN}"></div></div>')
def badge(t, dark=False):
    c = "background:rgba(255,255,255,.16);color:#fff;border:1px solid rgba(255,255,255,.3)" if dark else "background:#EAF5DD;color:#406500"
    return f'<span style="display:inline-flex;align-items:center;gap:8px;border-radius:6px;padding:7px 12px;font-size:14px;font-weight:600;{c}">{t}</span>'
def row(dot, a, b): return f'<div style="display:flex;justify-content:space-between;align-items:center;font-size:15px;padding:8px 0;border-top:1px solid #E1E7E4"><span style="display:flex;gap:8px;align-items:center"><span class="dot" style="background:{dot}"></span>{a}</span><b>{b}</b></div>'

# 29/12 · LI · O que a empresa aprendeu em 2026 (foto + card)
card = ui('<p style="font-size:13px;color:#4F5B63;display:flex;gap:6px;align-items:center">' + ic("spark", 15) + ' O que a 4metrics aprendeu</p>'
          '<p style="font-size:17px;line-height:24px;font-weight:600;margin-top:8px">Campanhas de remarketing trazem clientes com ticket maior no Sul.</p>'
          '<p style="font-size:14px;line-height:20px;color:#4F5B63;margin-top:4px">Registrado em 14/08 · usado em 6 leituras</p>')
page("2026-12-29-aprendeu-2026", "fe", photo("669615", "center 40%") + at(36, 40, badge("Retrospectiva 2026", True)) + at(36, 110, card, right=96) +
     ttl(f"O que a sua empresa aprendeu em 2026? {g('E onde isso está anotado?')}", 38, "#fff", bottom=76) + logo(True))

# 02/01 · LI + IG · A meta na planilha que ninguém abre em março
plan = ui('<div style="display:flex;gap:10px;align-items:center;font-size:15px;font-weight:600"><span style="width:22px;height:22px;border-radius:5px;background:#1E7A45;color:#fff;font-size:12px;display:inline-flex;align-items:center;justify-content:center">X</span>Meta_2027_FINAL_v3.xlsx</div>'
          '<p style="font-size:14px;color:#4F5B63;margin-top:8px">Última abertura: 02/01/2027</p>'
          '<div style="margin-top:12px;font-size:14px;color:#C8372D;font-weight:600;display:flex;gap:6px;align-items:center">' + ic("x", 15) + ' Próxima abertura: ninguém sabe</div>')
page("2027-01-02-meta-planilha", "fe", photo("7213549", "center 35%") + at(36, 40, plan, right=150) +
     ttl(f"A sua meta de 2027 já está numa planilha {g('que ninguém vai abrir em março.')}", 38, "#fff", bottom=76) + logo(True))

# 03/01 · LI · Promessa de ano novo (editorial claro + foto P&B)
page("2027-01-03-promessa", "fe", light(glow=False) + at(36, 40, badge("Promessa de ano novo")) +
     ttl(f"“Este ano a gente vai olhar os dados.”", 40, top=96) +
     txt(f"Você fez essa promessa em 2026.", top=200, size=20, color="#05131C", w=600) +
     bw("8428065", "center 30%", "left:24px;right:24px;top:270px;bottom:76px;border-radius:20px") + logo())

# 05/01 · LI + IG · Janeiro: todo mundo planeja, ninguém mede
page("2027-01-05-planeja-mede", "fe", light("#EAF5DD", glow=False) +
     '<p class="j" style="position:absolute;left:36px;top:34px;font-size:96px;line-height:96px;font-weight:800;letter-spacing:-0.05em">Janeiro<span style="color:#406500">.</span></p>' +
     ttl(f"Todo mundo planeja. {k('Ninguém mede.')}", 36, top=150) +
     bw("3184339", "center 40%", "left:24px;right:24px;top:280px;bottom:76px;border-radius:20px") + logo())

# 06/01 · LI · AI First com número errado (foto escura + IAs)
page("2027-01-06-ai-first", "fe", photo("3861969", "center 30%") + at(36, 40, badge("Provocação 2027", True)) +
     ttl(f"Não existe empresa AI First {g('com número errado.')}", 40, "#fff", bottom=210) +
     txt("A sua IA responde com o número oficial da empresa? Ou com o que achar na tabela?", bottom=136, size=17, color="#C9D2D8") +
     at(36, 560, AIROW) + logo(True).replace('class="logo"', 'class="logo" style="bottom:auto;top:40px;left:auto;right:36px"'))

# 10/01 · LI + IG · 10 dias de 2027
alert = ui('<div style="display:flex;gap:8px;align-items:center;font-size:13px;color:#4F5B63"><img src="file://' + LOG + '/4metrics-simbolo.svg" style="height:13px"> 4metrics · 10/01, 8h</div>'
           '<p style="font-size:17px;line-height:24px;font-weight:600;margin-top:8px">Gargalo: a conversão de proposta para venda caiu em janeiro.</p>'
           '<p style="font-size:14px;line-height:20px;color:#4F5B63;margin-top:4px">Com o porquê e o próximo passo.</p>')
page("2027-01-10-dez-dias", "fe", light(glow=True) +
     '<p class="j" style="position:absolute;left:36px;top:34px;font-size:112px;line-height:108px;font-weight:800;letter-spacing:-0.05em">10 dias<span style="color:#92C549">.</span></p>' +
     ttl(f"Você já sabe onde a sua receita {k('travou em 2027?')}", 34, top=160) + at(36, 300, alert, right=36) +
     txt("Com a 4metrics, o aviso chega no dia em que começa. Não no fechamento do mês.", top=470, size=18) + logo())

html = f"<html><head><meta charset='utf-8'><style>{CSS}</style></head><body>{''.join(P)}</body></html>"
open(f"{OUT}/all.html", "w").write(html)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
    pg = b.new_page(viewport={"width": 540, "height": 980}, device_scale_factor=2)
    pg.goto(f"file://{OUT}/all.html"); pg.evaluate("document.fonts.ready"); pg.evaluate(__import__("pd_base").K_JS); pg.wait_for_timeout(1200)
    for s in pg.query_selector_all("section"):
        s.screenshot(path=f"{OUT}/{s.get_attribute('id')}.png")
    b.close()
print("ok", len(P))
