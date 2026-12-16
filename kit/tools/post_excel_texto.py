"""Post 'Excel 90%' no layout Post-texto: frase curta + ilustração em cada slide."""
import sys, os
sys.path.insert(0, "/home/claude/tools")
from layout_post_texto import render
from layout_post_texto import hl, u
_ex = open("/home/claude/tools/posts_excel.py").read()
exec(open("/home/claude/tools/posts_mcp.py").read().split("# ======================= CARROSSEL")[0])
exec(_ex[_ex.index("def grid("):_ex.index("def e1(")])
OUT = "/home/claude/out/posts-excel/texto"; os.makedirs(OUT, exist_ok=True)
FOTO = u("/home/claude/assets/fotos/px-6930432.jpg")

def cal():
    c = ''.join(f'<div style="height:56px;border-radius:10px;display:flex;align-items:center;justify-content:center;font-size:22px;font-weight:600;'
                f'background:{"#05131C" if d == 30 else "#F1F4F2"};color:{"#92C549" if d == 30 else "#4F5B63"}">{d}</div>' for d in range(1, 31))
    return f'<div style="width:788px;display:grid;grid-template-columns:repeat(10,1fr);gap:8px">{c}</div>'
def desconectado():
    row = ('<div style="display:flex;justify-content:space-between;width:640px">' + island("siHubspot", "CRM") + island("siMeta", "Mídia")
           + island("salesforce", "Vendas") + '</div>')
    return (f'<div style="display:flex;flex-direction:column;align-items:center;gap:26px">{grid(rows=3, cols=4, w=420)}'
            f'<div style="width:520px;border-top:3px dashed #C9D1CD"></div>{row}</div>')
def tres():
    return ('<div style="display:flex;gap:16px;width:788px">' + num_card("Marketing", '<span style="white-space:nowrap;font-size:0.82em">R$ 1,24 mi</span>', "") + num_card("Vendas", '<span style="white-space:nowrap;font-size:0.82em">R$ 1,08 mi</span>', "")
            + num_card("Financeiro", '<span style="white-space:nowrap;font-size:0.82em">R$ 980 mil</span>', "") + '</div>')
def planilhas():
    return ('<div style="display:flex;gap:16px">' + grid(rows=5, cols=3, w=250, title="v6.xlsx") + grid(rows=5, cols=3, w=250, title="v7_final.xlsx")
            + grid(rows=5, cols=3, w=250, hl=(2, 1), title="v8_ok.xlsx") + '</div>')

S = [
    {"txt": f"90% da análise no financeiro {hl('ainda é Excel.')}", "size": 76,
     "media": f'<div style="width:788px;height:420px;border-radius:24px;background:url({FOTO}) center 40%/cover"></div>',
     "fonte": "Pesquisa Anual do Uso de TI, FGVcia / FGV EAESP, 2025"},
    {"txt": f"O problema não é o Excel. {hl('Ele não conversa.')}", "size": 72, "media": desconectado()},
    {"txt": f"{hl('Retrabalho')} toda semana.", "media": planilhas()},
    {"txt": f"A resposta chega {hl('no dia 30.')}", "media": cal()},
    {"txt": f"3 áreas, {hl('3 números.')}", "media": tres()},
    {"txt": f"Com a 4metrics: {hl('um número só.')}", "size": 72,
     "media": f'<img src="{u(OUT + "/../viral/camada.png")}" style="width:640px;border-radius:20px">'},
    {"txt": f"Saia dos {hl('90%.')}", "size": 110, "cta": True},
]
fs = render(S, OUT + "/excel-90-texto", ["claro", "nevoa", "claro", "nevoa", "claro", "nevoa", "claro"])
print("ok", len(fs))
