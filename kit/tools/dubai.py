# Carrossel Dubai AI Festival (18/12) refeito no kit: título peso 550, 10% menor, destaque verde.
# Fotos: recortes das artes originais (outra sessão), em /home/claude/out/stock/full/dubai-*.jpg
import sys, os
sys.path.insert(0, "/home/claude/social-media/kit/tools")
import ds4m as D
from ds4m import frame, title, btn, ico
OUT = "/home/claude/out/dubai"; os.makedirs(OUT, exist_ok=True)
PH = D.PH
def lay(t, d, feat=False, chip=None, items=None):
    c = f'<span class="badge" style="align-self:center;background:var(--brand);color:#05131C;border-color:transparent">{chip}</span>' if chip else ""
    it = "".join(f'<div class="small" style="display:flex;gap:8px;align-items:center;margin-top:6px"><span class="dot" style="color:#92C549"></span>{x}</div>' for x in (items or []))
    return (f'<div class="card {"feat" if feat else ""}" style="padding:12px 16px;{"background:#F1F8E8" if feat else ""}"><div style="display:flex;justify-content:space-between;align-items:center">'
            f'<span class="h3" style="font-weight:500">{t}</span>{c}</div>{f"<p class=small muted style=margin-top:4px>{d}</p>" if d else ""}{it}</div>')
# 1 · capa com foto
frame("dubai-ai-festival-v1-01", "fe", "photo", f'''<div style="flex:1"></div>
<div style="display:flex;flex-direction:column;gap:14px">{title("Fomos a Dubai ver o futuro da IA.", "o futuro da IA.", "display", "photo")}
<p class="body muted">Governança, contexto e agentes de IA: o que vimos lá e onde a 4metrics entra.</p></div>
<span class="small" style="position:absolute;right:32px;bottom:34px;color:#92C549;display:flex;align-items:center;gap:6px">Arraste para o lado {ico("arrow-right",16)}</span>''',
      badge="Dubai AI Festival 2026", photo=("dubai-sign", "center 40%"))
# 2 · palco
frame("dubai-ai-festival-v1-02", "fe", "dark", f'''{title("Agente de IA não escala sem uma base.", "sem uma base.", "display", "dark")}
<p class="body muted">Na palestra, a arquitetura tinha três camadas: agentes, contexto e governança. Os agentes só escalam com as duas de baixo.</p>
<div class="ph" style="flex:1;min-height:0;border:1px solid rgba(146,197,73,.6);box-shadow:0 0 28px rgba(146,197,73,.25);background-image:url(file://{PH}/dubai-palco.jpg)"></div>''',
      badge="O recado do palco")
# 3 · onde a 4metrics atua
frame("dubai-ai-festival-v1-03", "fe", "light", f'''{title("Governança, contexto e agentes de IA. É aqui que a 4metrics atua.", "É aqui que a 4metrics atua.", "display", "light")}
<div style="display:flex;flex-direction:column;gap:8px;margin-top:0">
{lay("Agentes de IA", "O seu time e os seus agentes perguntam e executam", chip="MCP")}
{lay("Contexto", None, feat=True, chip="Conecta · Modela · Governa", items=["Venda: pedido com pagamento aprovado", "Lead qualificado: a regra oficial do seu time"])}
{lay("Governança", "Métricas oficiais, acesso e histórico de cada regra")}</div>''',
      badge="Onde a 4metrics atua")
# 4 · o agente e o número
frame("dubai-ai-festival-v1-04", "fe", "photo", f'''{title("O agente é tão bom quanto o número que ele usa.", "o número que ele usa.", "display", "photo")}
<p class="body muted">Se cada IA calcula a venda de um jeito, cada uma dá uma resposta. Com a 4metrics, toda pergunta usa a mesma regra oficial.</p>
<div style="flex:1"></div>
<div style="align-self:flex-end;background:#92C549;color:#05131C;border-radius:999px;padding:8px 16px;font-size:14px;font-weight:500">Quanto vendemos em novembro?</div>
<div class="card feat" style="background:rgba(10,27,38,.92);padding:18px 22px">
<div style="display:flex;justify-content:space-between;align-items:center"><span class="small muted">Receita · novembro</span><span class="badge" style="align-self:center">Número oficial</span></div>
<div style="display:flex;align-items:baseline;gap:10px;margin-top:6px"><span class="mxl" style="font-size:38px">R$ 1,24 mi</span>{D.delta("+12,4%", "vs. mês anterior")}</div>
<div class="small" style="display:flex;gap:8px;align-items:center;margin-top:10px;padding-top:10px;border-top:1px solid var(--border)"><span class="dot" style="color:#92C549"></span>Regra: venda é pedido com pagamento aprovado</div></div>''',
      photo=("dubai-plateia", "center 70%"))
# 5 · CTA
frame("dubai-ai-festival-v1-05", "fe", "dark", f'''<div class="mid">{title("A sua empresa está pronta para os agentes de IA?", "agentes de IA?", "display", "dark")}
<p class="body muted">A 4metrics conecta, modela e governa os seus dados, com regras e métricas oficiais, para o seu time agir e os seus agentes de IA executarem.</p>{btn()}</div>
<span class="small muted" style="position:absolute;right:32px;bottom:34px">Link na bio</span>''', badge="Diagnóstico 4metrics")
# 5 · CTA LinkedIn
frame("dubai-ai-festival-v1-05-li", "fe", "dark", f'''<div class="mid">{title("A sua empresa está pronta para os agentes de IA?", "agentes de IA?", "display", "dark")}
<p class="body muted">A 4metrics conecta, modela e governa os seus dados, com regras e métricas oficiais, para o seu time agir e os seus agentes de IA executarem.</p>{btn()}</div>
<span class="small muted" style="position:absolute;right:32px;bottom:34px">4metrics.com.br/agendar</span>''', badge="Diagnóstico 4metrics")
print(D.render(OUT, "dubai.html"))
