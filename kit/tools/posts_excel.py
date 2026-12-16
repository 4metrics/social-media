"""Carrossel 'Excel não conversa' (7 slides, 1080x1350) — IG + LinkedIn PDF."""
import sys, os
sys.path.insert(0, "/home/claude/tools")
exec(open("/home/claude/tools/posts_mcp.py").read().split("# ======================= CARROSSEL")[0])
OUT = "/home/claude/out/posts-excel"; os.makedirs(OUT, exist_ok=True)
SRC_TXT = "Fonte: Pesquisa Anual do Uso de TI, FGVcia / FGV EAESP, 2025."

def grid(rows=5, cols=4, w=420, hl=None, title="vendas_v7_final.xlsx"):
    cells = ""
    for r in range(rows):
        for c in range(cols):
            bg = "#EAF5DD" if hl == (r, c) else ("#F1F4F2" if r == 0 else "#FFFFFF")
            cells += f'<div style="height:44px;background:{bg};border-right:1px solid #E1E7E4;border-bottom:1px solid #E1E7E4"></div>'
    return (f'<div style="width:{w}px;background:#FFFFFF;border:1px solid #E1E7E4;border-radius:22px;overflow:hidden;box-shadow:0 14px 36px rgba(5,19,28,.08)">'
            f'<div style="padding:16px 22px;font-size:24px;font-weight:600;color:#4F5B63;border-bottom:1px solid #E1E7E4">{title}</div>'
            f'<div style="display:grid;grid-template-columns:repeat({cols},1fr)">{cells}</div></div>')
def island(name, label):
    return (f'<div style="display:flex;flex-direction:column;align-items:center;gap:10px">'
            f'<div style="width:104px;height:104px;border-radius:99px;background:#FFFFFF;border:1px solid #E1E7E4;box-shadow:0 10px 26px rgba(5,19,28,.07);display:flex;align-items:center;justify-content:center">{ico(name, 52)}</div>'
            f'<p style="font-size:26px;font-weight:600;color:#05131C">{label}</p></div>')
def num_card(area, val, sub):
    return (f'<div style="flex:1;background:#FFFFFF;border:1px solid #E1E7E4;border-radius:24px;padding:30px 26px;box-shadow:0 12px 30px rgba(5,19,28,.07)">'
            f'<p style="font-size:26px;font-weight:600;color:#4F5B63">{area}</p>'
            f'<p class="d" style="font-size:52px;line-height:62px;margin-top:10px">{val}</p>'
            f'<p style="font-size:22px;line-height:30px;color:#4F5B63;margin-top:6px">{sub}</p></div>')

def e1(t):
    return (f'<div style="position:absolute;left:0;top:470px;width:1080px;height:880px;background:linear-gradient(180deg,rgba(5,19,28,0) 0%,#05131C 36%)"></div>'
            + box(72, 690, 936, 0, f'<p class="d" style="font-size:190px;line-height:180px;color:{LIME}">90%</p>'
                  f'<h1 style="margin-top:20px;font-size:76px;line-height:84px;color:#FFFFFF">da análise de dados no financeiro das empresas ainda é feita no Excel.</h1>'
                  f'<p style="margin-top:28px;font-size:24px;line-height:32px;color:#9AA7B0">{SRC_TXT}</p>'))
def e2(t):
    row = ('<div style="display:flex;justify-content:space-between;align-items:center;width:936px">'
           + island("siHubspot", "CRM") + island("siMeta", "Mídia paga") + island("salesforce", "Vendas") + '</div>')
    return (box(72, 140, 936, 0, f'<h2 style="font-size:84px;line-height:90px">O problema não é o Excel. {mk(t, "É que ele não conversa")} com o resto.</h2>')
            + box(72, 560, 936, 0, f'<div style="display:flex;flex-direction:column;align-items:center;gap:40px">{grid(w=520)}'
                  '<div style="width:600px;border-top:3px dashed #C9D1CD"></div>' + row + '</div>'))
def e3(t):
    return (box(72, 150, 936, 0, f'<p style="font-size:30px;font-weight:700;color:{t["mut"]}">1 · Retrabalho</p>'
                f'<h2 style="margin-top:20px;font-size:84px;line-height:90px">Alguém sempre {mk(t, "atualizando planilha")} à mão.</h2>')
            + box(72, 620, 936, 0, '<div style="display:flex;gap:26px;align-items:flex-end">'
                  + grid(rows=4, cols=3, w=300, title="vendas_v6.xlsx") + grid(rows=4, cols=3, w=300, title="vendas_v7_final.xlsx")
                  + grid(rows=4, cols=3, w=300, hl=(2, 1), title="vendas_v8_ok.xlsx") + '</div>'))
def e4(t):
    cal = ''.join(f'<div style="height:78px;border-radius:12px;display:flex;align-items:center;justify-content:center;font-size:26px;font-weight:600;'
                  f'background:{"#05131C" if d == 30 else "#F1F4F2"};color:{"#92C549" if d == 30 else "#4F5B63"}">{d}</div>' for d in range(1, 31))
    return (box(72, 150, 936, 0, f'<p style="font-size:30px;font-weight:700;color:{t["mut"]}">2 · Decisão lenta</p>'
                f'<h2 style="margin-top:20px;font-size:84px;line-height:90px">Esperando o {mk(t, "fechamento do mês")} para saber o que aconteceu.</h2>')
            + box(72, 690, 936, 0, f'<div style="background:#FFFFFF;border:1px solid #E1E7E4;border-radius:26px;padding:30px;box-shadow:0 14px 36px rgba(5,19,28,.08)">'
                  f'<div style="display:grid;grid-template-columns:repeat(10,1fr);gap:10px">{cal}</div>'
                  f'<p style="margin-top:22px;font-size:26px;color:#4F5B63">A resposta chega no dia 30. A decisão era para o dia 5.</p></div>'))
def e5(t):
    return (box(72, 150, 936, 0, f'<p style="font-size:30px;font-weight:700;color:{t["mut"]}">3 · Nenhuma visão confiável do funil</p>'
                f'<h2 style="margin-top:20px;font-size:80px;line-height:86px">Cada área com {mk(t, "a sua versão")} dos números.</h2>')
            + box(72, 690, 936, 0, '<p style="font-size:30px;font-weight:600;margin-bottom:24px">Receita de outubro:</p><div style="display:flex;gap:20px">'
                  + num_card("Marketing", "R$ 1,24 mi", "Atribuição da plataforma") + num_card("Vendas", "R$ 1,08 mi", "Planilha do time")
                  + num_card("Financeiro", "R$ 980 mil", "Outro filtro de data") + '</div>'))
def e6(t):
    chips = '<div style="display:flex;gap:14px;flex-wrap:wrap">' + mcpchip("siHubspot", "CRM").replace(">MCP<", "><") + mcpchip("siMeta", "Mídia").replace(">MCP<", "><") + mcpchip("siGooglesheets", "Planilhas").replace(">MCP<", "><") + '</div>'
    return (box(72, 170, 936, 0, f'<h2 style="font-size:80px;line-height:86px;color:#FFFFFF">Não é falta de esforço. {mk(t, "É falta da ferramenta certa.")}</h2>')
            + box(72, 640, 936, 0, chips + f'<p style="margin-top:44px;font-size:40px;line-height:54px;color:#FFFFFF;font-weight:600">A 4metrics conecta CRM, mídia e planilhas, '
                  f'atualiza os dados sozinha e entrega um número só para todas as áreas.</p>'
                  f'<p style="margin-top:26px;font-size:32px;line-height:44px;color:#9AA7B0">Sem ninguém atualizando planilha à mão.</p>'))
def e7(t):
    return box(72, 330, 936, 0, f'<div style="margin-bottom:50px">{logo(t, 80)}</div>'
               f'<h1 style="font-size:92px;line-height:98px">Saia dos 90%.</h1>'
               f'<p style="margin-top:34px;font-size:38px;line-height:52px;color:#1F3A12">Dados de vendas, marketing e CRM conectados, com a decisão do dia e o próximo passo.</p>'
               f'<div style="margin-top:54px">{cta_btn(t, CTA)}</div>')
CAR = [("escuro", e1, ("px-6930432.jpg", 820, "center 40%"), False, None),
       ("claro", e2, None, True, None), ("nevoa", e3, None, False, None), ("claro", e4, None, True, None),
       ("nevoa", e5, None, False, None), ("escuro", e6, None, True, (620, 380, 700)), ("lima", e7, None, True, None)]
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--allow-file-access-from-files"])
    pg = b.new_page(viewport={"width": 1080, "height": 1350})
    html = f"<html><head><meta charset='utf-8'><style>{CSS}</style></head><body>" + "".join(frame(f"s{i+1}", th, fn, ph, ms, gl) for i, (th, fn, ph, ms, gl) in enumerate(CAR)) + "</body></html>"
    open(f"{OUT}/carrossel.html", "w").write(html)
    pg.goto(f"file://{OUT}/carrossel.html"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(1200)
    files = []
    for i in range(len(CAR)):
        f = f"{OUT}/excel-90-v1-{i+1:02d}.png"; pg.locator(f"#s{i+1}").screenshot(path=f); files.append(f)
    ims = [Image.open(f).convert("RGB") for f in files]
    ims[0].save(f"{OUT}/excel-90-linkedin.pdf", save_all=True, append_images=ims[1:])
    sh = Image.new("RGB", (len(ims) * 370 + 10, 470), "#E1E7E4")
    for k, im in enumerate(ims): sh.paste(im.resize((360, 450), Image.LANCZOS), (10 + k * 370, 10))
    sh.save(f"{OUT}/_visao.png"); b.close()
print("ok")
