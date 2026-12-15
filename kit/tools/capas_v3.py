# Capas v3 (owner 2026-12-15): título curto + tela real da nova versão da plataforma; selo com o símbolo.
import sys; sys.path.insert(0, "/home/claude/social-media/kit/tools")
exec(open("capas_semana.py").read().split("# 16/12 · branco")[0])
from PIL import Image
P = "/home/claude/social-media/kit/assets/plataforma-v3/crops"
D.CSS += """
.shot{border-radius:14px;overflow:hidden;border:1px solid #E1E7E4;box-shadow:0 24px 60px rgba(5,19,28,.16);background:#fff}
.shot img{display:block;width:100%}
.dark .shot{border-color:#1E3440;box-shadow:0 24px 60px rgba(0,0,0,.55)}
.photo .shot{box-shadow:0 24px 60px rgba(0,0,0,.45)}
.toplogo{position:absolute;top:40px;right:40px;z-index:3}
.col{position:absolute;left:40px;top:96px;bottom:0;right:0;display:flex;flex-direction:column}
.src{font-size:12px;line-height:16px;margin-top:10px;opacity:.7}
"""
def shot(f, w):
    return f'<div class="shot" style="width:{w}px"><img src="file://{P}/{f}.png"></div>'

def capa(name, theme, badge, t, kw, crop=None, kind="fe", src="", photo=None):
    th = "photo" if photo else theme
    W, H = (540, 675) if kind == "fe" else (540, 960)
    tit = title(t, kw, "display" if len(t) <= 42 else "h1", th) + (f'<p class="src">{src}</p>' if src else "")
    top = f'<span class="badge">{badge}</span><div class="toplogo">{D.logo(th)}</div>'
    if not crop:
        frame(name, kind, th, f'{top}<div class="mid" style="gap:16px">{title(t, kw, "display", th)}</div>', foot=False, photo=photo)
        return
    iw, ih = Image.open(f"{P}/{crop}.png").size
    if photo:   # foto inteira + tela flutuando reta, sem sangrar
        body = f'{top}<div class="col" style="right:40px;bottom:40px;justify-content:flex-end;gap:16px">{tit}{shot(crop, W-80)}</div>'
    else:
        # a tela ocupa ~55% da altura e sangra pela direita e por baixo; telas largas ficam maiores e cortam à direita
        w = int(min(max(W - 40 + 80, 360 * iw / ih), 1150))
        bottom = "margin-bottom:-30px"
        body = f'{top}<div class="col">{tit}<div style="flex:1"></div><div style="{bottom}">{shot(crop, w)}</div></div>'
    frame(name, kind, th, body, foot=False, photo=photo)

S35 = "Fonte: Salesforce, State of Sales, 6ª edição (2024)."
FGV = "Fonte: Pesquisa Anual do Uso de TI, FGVcia / FGV EAESP, 2025."
capa("1216-ig-5-sinais", "light", "Checklist", "5 sinais de receita perdida sem ver.", "sem ver.", "shopify")
capa("1216-ig-metrica-oficial", "light", "Por trás", "Como nasce uma métrica oficial.", "métrica oficial.", "metricas")
capa("1216-li-dia-2", "light", "Custo da demora", "O problema começou no dia 2.", "no dia 2.", "receita-inv")
capa("1217-reel-segunda-8h", "dark", "Reel", "Segunda, 8h. A análise já chegou.", "já chegou.", "home-resumo", kind="st", photo=("3184339", "center 40%"))
capa("1217-ig-mesmo-numero", "dark", "Carrossel", "Vendas, marketing e CRM no mesmo número.", "no mesmo número.", "fontes")
capa("1218-ig-chatgpt-margem", "light", "IA", "Seu ChatGPT chuta a margem.", "chuta a margem.", "mcp")
capa("1218-meta-2027", "light", "Pergunta da semana", "Sua meta de 2027 nasce de qual número?", "qual número?", "projecao")
capa("1219-mkt-comercial", "dark", "Marketing e comercial", "Cada área com um número. Ninguém decide.", "Ninguém decide.", "home-kpis")
capa("1220-ig-oportunidades", "light", "Produto", "Onde a receita trava. E onde cresce.", "E onde cresce.", "situacao-full")
capa("1220-li-mesmo-numero", "light", "O que muda", "Vendas, marketing e CRM no mesmo número.", "no mesmo número.", "fontes")
capa("1221-autodiagnostico", "dark", "Autodiagnóstico", "Em que nível sua empresa entra em 2027?", "entra em 2027?", "passos")
capa("1222-ig-excel", "light", "Número da semana", "90% do financeiro ainda vive no Excel.", "no Excel.", "home-kpis", src=FGV)
capa("1222-li-chatgpt-margem", "light", "IA", "Seu ChatGPT chuta a margem.", "chuta a margem.", "logmcp")
capa("1223-ig-fechar-dezembro", "dark", "Pergunta da semana", "Quantos dias para fechar dezembro?", "fechar dezembro?", "melhor")
capa("1223-li-excel", "dark", "Número da semana", "90% do financeiro ainda vive no Excel.", "no Excel.", "home-kpis", src=FGV)
capa("1224-ig-papai-noel", "light", "Feliz Natal", "Papai Noel, só quero um número oficial.", "um número oficial.", "home-resumo")
capa("1224-li-fechar-dezembro", "light", "Pergunta da semana", "Quantos dias para fechar dezembro?", "fechar dezembro?", "melhor-chart")
capa("1225-feliz-natal", "dark", "Boas festas", "Feliz Natal.", "Natal.")
capa("1226-ig-painel-avisa", "light", "Produto", "O painel avisa antes da reunião.", "avisa", "visao")
capa("1226-li-planeje-2027", "light", "Planejamento", "Planeje 2027 com um número só.", "um número só.", "projecao")
capa("1227-ig-planeje-2027", "dark", "Planejamento", "Planeje 2027 com um número só.", "um número só.", "projecao")
capa("1227-li-35-confiam", "dark", "Número da semana", "Só 35% confiam nos dados da empresa.", "35%", "saude", src=S35)
capa("1228-ig-confia", "light", "Cultura de dados", "Confia no número? A reunião muda.", "A reunião muda.", "destaques")
capa("1228-li-descobrir", "light", "IA conversacional", "O que você quer descobrir hoje?", "descobrir hoje?", "pergunte90")
capa("1229-ig-35-confiam", "dark", "Número da semana", "Só 35% confiam nos dados da empresa.", "35%", "saude", src=S35)
capa("1229-li-aprendeu-2026", "dark", "Retrospectiva", "O que sua empresa aprendeu em 2026?", "aprendeu em 2026?", "mapa")
print(D.render("/home/claude/social-media/posts/2026-12/capas-tema", "v3.html"))
D.FR.clear()
capa("0116-caso-vendas", "light", "Caso de uso · Vendas", "Negócios parados no funil.", "parados no funil.", "destaques")
capa("0117-caso-marketing", "dark", "Caso de uso · Marketing", "Por que o CPL subiu 18%?", "subiu 18%?", "pergunte90")
capa("0123-cerebro-receita", "dark", "Posicionamento", "A IA que sabe quanto você faturou.", "quanto você faturou.", "melhor")
capa("0130-reuniao-pronta", "light", "Rotina", "Segunda, 8h. A pauta já chegou.", "já chegou.", "envios")
capa("0131-controle-ia", "dark", "Segurança", "Quem perguntou o quê à sua IA?", "o quê", "logmcp")
print(D.render("/tmp/jan-v3", "j.html"))
