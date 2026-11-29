# Editoria "4metrics por dentro" (28/11/2026): telas reais da plataforma (versão de hoje, empresa fictícia
# Atlas Distribuidora, capturadas pelo e2e "vitrine") em cartões retos, com a MIV do Design System.
# Lote 1: carrossel "Segunda, 8h", post único "Métricas oficiais" e as telas paradas do Reel 1.
import sys
sys.path.insert(0, "/home/claude/tools")
from ds4m import *
import ds4m
V = "v1"
OUT = "/home/claude/out/por-dentro"
SHOTS = "/home/claude/out/vitrine"
AI = "/home/claude/hub-4metrics/src/assets/ai"
ds4m.LUCIDE["x"] = '<path d="M18 6 6 18"/><path d="m6 6 12 12"/>'
ds4m.LUCIDE["bell"] = '<path d="M6 8a6 6 0 0 1 12 0c0 7 3 9 3 9H3s3-2 3-9"/><path d="M10.3 21a1.94 1.94 0 0 0 3.4 0"/>'

def shot(name, extra=""):
    return (f'<div class="card" style="padding:0;overflow:hidden;border-radius:16px;box-shadow:var(--sglow);background:#F4F7F5;{extra}">'
            f'<img src="file://{SHOTS}/{name}.png" style="width:100%;display:block"></div>')

def no_items(lst):
    return '<div style="display:flex;flex-direction:column;gap:8px">' + "".join(
        f'<div class="card" style="padding:12px 16px;display:flex;align-items:center;gap:12px"><span style="display:flex;color:var(--crit)">{ico("x")}</span><span class="small" style="font-weight:500">{x}</span></div>' for x in lst) + '</div>'

def notif(app, icon, title_, text):
    return (f'<div class="card" style="padding:14px 16px;display:grid;gap:4px;background:#fff;color:#05131C">'
            f'<div style="display:flex;align-items:center;gap:8px"><span style="display:flex;color:#406500">{ico(icon,16)}</span><span class="label" style="color:#4F5B63">{app} · agora</span></div>'
            f'<span class="small" style="font-weight:600">{title_}</span><span class="small" style="color:#4F5B63">{text}</span></div>')

def ai_row():
    logos = [("claude", "Claude"), ("chatgpt", "ChatGPT"), ("gemini", "Gemini"), ("copilot", "Copilot")]
    return '<div style="display:flex;gap:8px;flex-wrap:wrap">' + "".join(
        f'<span class="badge" style="align-self:center;gap:8px;background:#fff;color:#05131C;padding:6px 12px"><img src="file://{AI}/{f}.svg" style="height:16px;width:16px{";filter:none" if f != "chatgpt" else ""}">{n}</span>' for f, n in logos) + '</div>'

# ============ Carrossel · Segunda, 8h (antes × depois)
C = f"por-dentro-segunda-8h-{V}"
frame(C+"-01", "fe", "photo", f'<div class="mid" style="justify-content:flex-end">{title("Segunda, 8h. Quanto vendemos na semana?", "Segunda, 8h.", "display", "photo")}</div>', "4metrics por dentro", photo=("8428065", "center 30%"))
frame(C+"-02", "fe", "dark", f'{title("Sem a 4metrics, a semana começa montando relatório.", "montando relatório", "h1", "dark")}<div class="mid">{no_items(["Exporta o CRM e o ERP", "Junta tudo na planilha", "Discute qual número está certo", "Decide só na quinta-feira"])}</div>')
frame(C+"-03", "fe", "light", f'{title("Com a 4metrics, a leitura já está pronta às 8h.", "pronta", "h1", "light")}<div class="mid">{shot("c-semana")}</div>')
frame(C+"-04", "fe", "nevoa", f'{title("Cada destaque diz o porquê e o próximo passo.", "porquê", "h1", "nevoa")}<div class="mid">{shot("c-destaque")}</div>')
frame(C+"-05", "fe", "light", f'{title("E ela lembra da semana.", "lembra", "h1", "light")}<p class="body muted">Mostra há quantos dias um ponto aparece e quando ele foi resolvido.</p><div class="mid">{shot("c-pills")}</div>')
frame(C+"-06", "fe", "lima", f'<div class="mid">{title("Dashboard nunca foi a etapa final.", None, "display", "lima")}<p class="body">Sua empresa precisa de respostas. Com o próximo passo, todo dia.</p>{btn()}<p class="small">Ou comente DIAGNÓSTICO.</p></div>')

# ============ Post único · Métricas oficiais
P = f"por-dentro-metricas-oficiais-{V}"
frame(P, "fe", "nevoa", f'''<div style="display:flex;gap:16px;align-items:center">{title("Toda métrica com regra, fonte e selo de verificada.", "verificada", "h1", "nevoa", "flex:1")}<div style="width:120px;flex:none">{ph("36733403", 120, "center 25%", "999px")}</div></div>
<div class="mid">{shot("c-regra")}</div>''', "4metrics por dentro")

# ============ Reel 1 · telas paradas para aprovação (1080x1920)
R = f"por-dentro-reel1-{V}"
frame(R+"-01", "st", "photo", f'<div class="mid">{title("Segunda, 8h. Seu painel já leu os números por você.", "já leu", "display", "photo")}</div>', None, photo=("2182982", "center"))
frame(R+"-02", "st", "light", f'{title("O que mudou, por quê e o próximo passo. Todo dia.", "Todo dia.", "h1", "light")}<div class="mid">{shot("c-semana")}</div>')
frame(R+"-03", "st", "nevoa", f'{title("Ela lembra da semana. Mostra a evolução, não repete.", "lembra", "h1", "nevoa")}<div class="mid">{shot("c-pills")}</div>')
frame(R+"-04", "st", "light", f'{title("Números oficiais. A mesma regra para todo o time.", "oficiais", "h1", "light")}<div class="mid">{shot("c-regra")}</div>')
frame(R+"-05", "st", "dark", f'''{title("A resposta chega onde o time está. E na sua IA.", "onde o time está", "h1", "dark")}<div class="mid">
{notif("WhatsApp", "message", "Alerta: margem do Nordeste em 18,9%", "Abaixo do limite de 20%. Abrir o painel Visão comercial.")}
{notif("E-mail", "mail", "Visão comercial · segunda, 8h", "Receita de R$ 4,82 mi, 6,9% acima de outubro. Veja o próximo passo.")}
<p class="small muted" style="margin-top:8px">E a sua IA usa os mesmos números oficiais:</p>{ai_row()}</div>''')
frame(R+"-06", "st", "lima", f'<div class="mid">{title("Dashboard nunca foi a etapa final.", None, "display", "lima")}<p class="body">Sua empresa precisa de respostas.</p>{btn()}</div>')

if __name__ == "__main__":
    print(render(OUT))
