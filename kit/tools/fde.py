# 4metrics · Carrossel "FDE: Forward Data Engineer" (referência de formato: post da stoiq.ai sobre Forward Deployed Engineer).
# MIV: tema claro, badge quadrado sólido, Plus Jakarta + Inter, verde #92C549. CTA: Agende uma conversa.
import sys
sys.path.insert(0, "/home/claude/social-media/kit/tools")
import ds4m as D
from ds4m import frame, title, btn, ico, ph
D.LUCIDE.update({"x": '<path d="M18 6 6 18"/><path d="m6 6 12 12"/>',
  "trending-down": '<polyline points="22 17 13.5 8.5 8.5 13.5 2 7"/><polyline points="16 17 22 17 22 11"/>',
  "trending-up": '<polyline points="22 7 13.5 15.5 8.5 10.5 2 17"/><polyline points="16 7 22 7 22 13"/>'})

L = "/home/claude/site-4metrics/src/assets/logos"
AI = "/home/claude/site-4metrics/public/brand/ai"
D.CSS += """
.f .badge{border-radius:6px;background:#05131C;color:#fff;border:none;padding:4px 10px;font-weight:500}
.f.dark .badge{background:transparent;color:#fff;border:1px solid rgba(255,255,255,.35);text-transform:uppercase;letter-spacing:.08em;font-size:11px}
.giant{font-family:'Plus Jakarta Sans',sans-serif;font-weight:800;font-size:170px;line-height:150px;letter-spacing:-0.06em;margin:0}
.sel{position:relative;display:inline-block;padding:2px 14px;border:2px solid #92C549;background:rgba(146,197,73,.10)}
.sel i{position:absolute;width:10px;height:10px;background:#fff;border:2px solid #406500}
.word{font-family:'Plus Jakarta Sans',sans-serif;font-weight:800;font-size:64px;line-height:64px;letter-spacing:-0.04em;color:#406500;margin:0}
.lg{width:40px;height:40px;border-radius:999px;border:1px solid var(--border);background:#fff;display:inline-flex;align-items:center;justify-content:center}
.lg img{width:20px;height:20px}
.row{display:flex;align-items:center;gap:10px}
.letter{font-family:'Plus Jakarta Sans',sans-serif;font-weight:800;font-size:52px;line-height:52px;color:#406500;width:44px;flex:none}
.alert{display:flex;align-items:center;gap:10px;border-radius:12px;padding:12px 14px;font-size:15px;font-weight:600}
.alert.r{background:rgba(200,55,45,.06);border:1px solid rgba(200,55,45,.25)} .alert.g{background:rgba(146,197,73,.14);border:1px solid rgba(146,197,73,.55)}
"""
def lg(f): return f'<span class="lg"><img src="file://{L}/{f}"></span>'
def ai(f): return f'<img src="file://{AI}/{f}" style="width:22px;height:22px">'
handles = lambda: '<i style="left:-6px;top:-6px"></i><i style="right:-6px;top:-6px"></i><i style="left:-6px;bottom:-6px"></i><i style="right:-6px;bottom:-6px"></i>'

# Estilos aprovados (nov/2026): foto real em tela cheia com cards retos da plataforma por cima, e editorial claro
# (palavra ou número gigante, bloco lima, card grande da plataforma). Nunca card torto.
D.CSS += """
.lima-block{background:#92C549;color:#05131C;border-radius:14px;padding:16px 18px}
.giant2{font-family:'Plus Jakarta Sans',sans-serif;font-weight:800;font-size:150px;line-height:132px;letter-spacing:-0.06em;margin:0;color:#05131C}
.giant2 .g{color:#92C549}
.giant2.g70{font-size:65px;line-height:67px}
.giant2.g92{font-size:86px;line-height:86px;white-space:nowrap}
.photo .card{background:#FFFFFF;color:#05131C;border-color:#E1E7E4}
.photo .card .muted,.photo .card .label{color:#4F5B63}
.photo .card .strong{color:#406500}
"""
def mk(t): return f'<span class="mark">{t}</span>'

# 1 · Capa · foto + card da plataforma
frame("fde-01", "fe", "photo", f'''<span class="badge">Forward Data Engineer</span>
<div class="card" style="padding:14px 16px;display:grid;gap:8px;width:330px;margin-top:6px">
<div class="row" style="gap:8px"><img src="file:///home/claude/social-media/kit/logos/4metrics-favicon-claro.svg" style="height:16px"><span class="label">FDE · 4metrics</span></div>
<div class="row" style="gap:8px;flex-wrap:wrap"><span class="small" style="font-weight:600">Conecta</span><span class="label">·</span><span class="small" style="font-weight:600">Modela</span><span class="label">·</span><span class="small" style="font-weight:600">Governa</span></div>
</div>
<div class="mid" style="justify-content:flex-end">{title("Quem faz a IA entender o seu negócio? O Forward Data Engineer.", "Forward Data Engineer.", "h1", "photo")}</div>''', photo=("3861969", "center 30%"))

# 2 · Editorial · número gigante + card da plataforma
frame("fde-02", "fe", "light", f'''<div class="mid" style="gap:16px">
<p class="giant2">3<span class="g">.</span></p>
<p class="h2">números diferentes para a mesma receita. E a IA escolhe um.</p>
<div class="card" style="padding:14px 16px;display:grid;gap:10px">
<div class="row" style="justify-content:space-between"><span class="row" style="gap:8px">{lg("hubspot-color.svg")}<span class="small" style="font-weight:600">CRM</span></span><span class="metric">R$ 4,1 mi</span></div>
<div class="row" style="justify-content:space-between"><span class="row" style="gap:8px">{lg("totvs-color.svg")}<span class="small" style="font-weight:600">ERP</span></span><span class="metric">R$ 3,8 mi</span></div>
<div class="row" style="justify-content:space-between"><span class="row" style="gap:8px">{lg("googlesheets.svg")}<span class="small" style="font-weight:600">Planilha</span></span><span class="metric">R$ 4,4 mi</span></div>
</div>
</div>''')

# 3 · Editorial · de onde vem o nome (Forward Deployed Engineer → Forward Data Engineer)
frame("fde-03", "fe", "light", f'''<div class="mid" style="gap:14px">
<span class="badge">De onde vem o FDE</span>
<div class="card" style="padding:14px 16px;display:grid;gap:4px">
<span class="label">No mercado</span>
<p class="h2" style="font-size:22px;line-height:28px">Forward <s style="color:#7F8D88">Deployed</s> Engineer</p>
<p class="small muted">O engenheiro que trabalha dentro da empresa do cliente, não longe dela.</p>
</div>
<div class="card feat" style="padding:14px 16px;display:grid;gap:4px">
<span class="label">Na 4metrics</span>
<p class="h2" style="font-size:22px;line-height:28px">Forward <span class="mark">Data</span> Engineer</p>
<p class="small muted">A gente adaptou para dados: o engenheiro de dados que fica ao lado do seu time.</p>
</div>
<div class="lima-block"><p class="small" style="font-weight:600">Ele não entrega um painel e vai embora. Ele fica até a sua empresa decidir com o número certo.</p></div>
</div>''')

# 4 · Foto + card · a regra do número
frame("fde-04", "fe", "photo", f'''<div class="card feat" style="padding:16px 18px;display:grid;gap:8px">
<div class="row" style="justify-content:space-between"><span class="label">Métrica oficial</span><span class="badge" style="background:#EAF5DD;color:#406500;font-size:12px">v1 · verificada</span></div>
<p class="h2" style="color:#05131C">Receita líquida</p>
<p class="small muted">Valor faturado menos devoluções e impostos. Fonte: ERP.</p>
</div>
<div class="mid" style="justify-content:flex-end">{title("Ele escreve a regra de cada número. Uma vez.", "Uma vez.", "h1", "photo")}
<p class="body" style="color:#C9D2D8">O mesmo número no painel, no alerta e na IA do seu time.</p></div>''', photo=("7213549", "center 40%"))

# 5 · Editorial · contexto do negócio
chips2 = lambda l: '<div style="display:flex;flex-wrap:wrap;gap:8px">' + "".join(f'<span class="card" style="padding:8px 12px;font-size:14px;font-weight:500;border-radius:10px">{x}</span>' for x in l) + '</div>'
frame("fde-05", "fe", "light", f'''<div class="mid" style="gap:16px">
<p class="giant2 g70">Contexto<span class="g">.</span></p>
<p class="h2">Ele ensina a IA a falar a língua da sua empresa.</p>
{chips2(["Meta do trimestre","O que conta como venda","Sazonalidade","Política de desconto","Lead qualificado","Etapas do funil"])}
<div class="lima-block"><p class="small" style="font-weight:600">Contexto do negócio + métricas oficiais. Sem isso, qualquer IA chuta a causa.</p></div>
</div>''')

# 6 · Foto + card · permissões
frame("fde-06", "fe", "photo", f'''<div class="card" style="padding:14px 16px;display:grid;gap:10px">
<div class="row" style="justify-content:space-between"><span class="small" style="font-weight:600">Vendedor · Sul</span><span class="small strong" style="display:flex;gap:6px;align-items:center">{ico("check",16)} Só a própria carteira</span></div>
<div class="row" style="justify-content:space-between"><span class="small" style="font-weight:600">Gerente comercial</span><span class="small strong" style="display:flex;gap:6px;align-items:center">{ico("check",16)} Todas as regiões</span></div>
<div class="row" style="justify-content:space-between"><span class="small" style="font-weight:600">Margem por vendedor</span><span class="small" style="display:flex;gap:6px;align-items:center;color:#C8372D">{ico("x",16)} Só diretoria</span></div>
</div>
<div class="mid" style="justify-content:flex-end">{title("Quem não vê no sistema, também não vê na IA.", "também não vê na IA.", "h1", "photo")}</div>''', photo=("3184339", "center 40%"))

# 7 · Editorial · 14 dias
frame("fde-07", "fe", "light", f'''<div class="mid" style="gap:14px">
<p class="giant2 g92">14 dias<span class="g">.</span></p>
<p class="h2">A implantação termina com {mk("3 oportunidades de receita.")}</p>
<div class="alert r">{ico("trending-down",18,"#C8372D")} Onde a receita trava</div>
<div class="alert g">{ico("trending-up",18,"#406500")} Onde ela pode crescer</div>
<p class="small muted">Cada uma com o número, a causa e o próximo passo. Depois, o FDE continua do seu lado.</p>
</div>''')

# 8 · CTA · lima
frame("fde-08", "fe", "lima", f'''<div class="mid" style="gap:18px">
{title("Quer um Forward Data Engineer na sua empresa?", "", "h1")}
<p class="body" style="color:#1F3A12">Em 14 dias, a 4metrics encontra 3 oportunidades de receita na sua empresa. Ou devolvemos o valor.</p>
<div>{btn()}</div>
</div>''')

if __name__ == "__main__":
    out = "/home/claude/out/fde"
    print(D.render(out))
