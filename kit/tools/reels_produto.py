# 6 Reels de produto da 4metrics (texto das telas aprovado pelo Gabriel em 15/12/2026).
# Dados das telas: a empresa da demo do site (Aurora Casa & Decor), os mesmos números do tour.
import sys
from reelkit import *

OUT = "/home/claude/out/reels-produto"
G = lambda t, kw, theme="light", cls="h1": AN(title(t, kw, cls, theme))
END = lambda: '<div class="mid" style="gap:18px">'


def li(icon, t, sub=None, right=""):
    s = f'<p class="t13">{sub}</p>' if sub else ""
    return f'<div class="li"><span style="color:#406500;display:flex;margin-top:2px">{ico(icon, 18)}</span><div style="flex:1"><p class="t15">{t}</p>{s}</div>{right}</div>'


BADGE = lambda t: f'<span class="badge">{t}</span>'
R = {}

# ---------- 1. Company brain
R["company-brain"] = [
 ("photo", f'<div class="mid" style="justify-content:flex-end;gap:16px">{AN(BADGE("Company brain"))}{G("A sua empresa tem um cérebro?", "cérebro?", "photo", "display")}</div>', ("3183150", "center 40%")),
 ("light", f'''{END()}{G("Hoje ele está espalhado: CRM, ERP, mídia, planilhas e a cabeça de quem saiu.", "espalhado", )}
<div class="row" style="gap:14px;flex-wrap:wrap">{AN(lgo("hubspot-color.svg"))}{AN(lgo("totvs-color.svg"))}{AN(lgo("meta-color.svg"))}{AN(lgo("googleads-color.svg"))}{AN(lgo("googlesheets.svg"))}{AN('<span class="lg" style="color:#4F5B63">' + ico("user", 20) + '</span>')}</div></div>''', None),
 ("light", f'''{END()}{G("A 4metrics junta tudo.", "junta tudo.")}
{AN('<div class="row" style="gap:10px;justify-content:center">' + "".join(lgo(f) for f in ("hubspot-color.svg", "totvs-color.svg", "meta-color.svg", "googlesheets.svg")) + '</div>')}
{AN('<div class="arrow" style="font-size:28px;line-height:28px">↓</div>')}
{AN(f'<div class="card feat ui" style="justify-items:center;text-align:center"><span class="row">{mark(26)}<span class="h2">4metrics</span></span><p class="t13">Conecta, modela e governa os seus dados</p></div>')}</div>''', None),
 ("photo", f'''<div class="mid" style="justify-content:center;gap:12px">
{AN('<div class="card ui"><div class="between"><span class="label">Receita · últimos 30 dias</span><span class="pill g">verificada</span></div><p class="h2">R$ 1.284.530</p></div>')}
{AN('<div class="card ui"><span class="label">Contexto do negócio</span><p class="t15">Meta do mês: R$ 1,25 mi · pico em novembro e dezembro</p></div>')}
{AN(f'<div class="card ui"><div class="between"><span class="label">Aprendizado do time</span><span class="pill g">na memória da IA</span></div><p class="t15">Desconto acima de 10% derruba a margem da Loja Centro.</p></div>')}
{G("Números oficiais, contexto do negócio e o que o time aprendeu, em um só lugar.", "em um só lugar.", "photo")}</div>''', ("3184339", "center 40%")),
 ("light", f'''{END()}{G("Para o seu time agir ou para os seus agentes de IA executarem.", "agentes de IA executarem.")}
{AN(f'<div class="card ui"><div class="row">{lgo("whatsapp-color.svg")}<div><p class="t15">Próximo passo para o time</p><p class="t13">Ligar para os 22 orçamentos parados da Loja Centro</p></div></div></div>')}
{AN(f'<div class="card ui"><p class="t15">Ou para o agente de IA executar</p>{ai_logos()}</div>')}</div>''', None),
 cta(),
]

# ---------- 2. Memória da IA
R["memoria-ia"] = [
 ("photo", f'<div class="mid" style="justify-content:flex-end;gap:16px">{AN(BADGE("Memória da IA"))}{G("A sua IA esquece tudo a cada conversa?", "esquece tudo", "photo", "display")}</div>', ("8428065", "center 35%")),
 ("light", f'''{END()}{G("A da 4metrics lembra.", "lembra.")}
{AN('<div class="card ui"><div class="row" style="color:#406500">' + ico("lightbulb", 18) + '<span class="label" style="color:#05131C">Aprendizados</span></div>'
  + li("check", "Desconto acima de 10% derruba a margem da Loja Centro.", "Do painel Receita e margem", '<span class="pill g">na memória</span>')
  + li("check", "Orçamento sem retorno em 7 dias raramente fecha.", "Da reunião comercial", '<span class="pill g">na memória</span>')
  + li("check", "Novembro e dezembro concentram o pico de vendas.", "Da Ficha da empresa", '<span class="pill g">na memória</span>') + '</div>')}</div>''', None),
 ("light", f'''{END()}{G("Cada aprendizado do time entra na memória da IA.", "na memória da IA.")}
{AN('<div class="card ui"><p class="t15">O e-commerce converte 31%. As lojas, 19%.</p><p class="t13">Aprendizado salvo por você, hoje</p><div class="between" style="border-top:1px solid #EEF1EF;padding-top:10px"><span class="t15">Usar na memória da IA</span><span class="sw" data-sw="1.6"></span></div></div>')}</div>''', None),
 ("light", f'''{END()}{G("A Ficha da empresa guarda metas, unidades, canais e sazonalidade.", "Ficha da empresa")}
{AN('<div class="card ui"><span class="label">Ficha da empresa · Aurora Casa &amp; Decor</span>'
  + li("check", "Metas", "Receita de R$ 1,25 mi por mês") + li("check", "Unidades", "Loja Centro, Shopping Sul, Norte, e-commerce e marketplace")
  + li("check", "Canais", "Lojas, site e marketplace") + li("check", "Sazonalidade e calendário", "Pico em novembro e dezembro") + '</div>')}</div>''', None),
 ("light", f'''{END()}{G("Documentos viram fatos, cada um com a prova.", "cada um com a prova.")}
{AN('<div class="card ui"><div class="row"><span style="color:#B42318;display:flex">' + ico("file", 22) + '</span><div><p class="t15">Planejamento-2027.pdf</p><p class="t13">Documento enviado</p></div></div></div>')}
{AN('<div class="arrow" style="font-size:28px;line-height:28px">↓</div>')}
{AN('<div class="card feat ui"><div class="between"><span class="label">Fato da ficha</span><span class="pill g">com prova</span></div><p class="h2">Meta de margem bruta: 40%</p><p class="t13">Prova: Planejamento-2027.pdf, página 3</p></div>')}</div>''', None),
 cta(),
]

# ---------- 3. Ontologia: o mapa do contexto
COLS = [("Fontes", ["CRM", "ERP", "Meta Ads"]), ("Tabelas", ["pedidos", "orcamentos"]), ("Métricas", ["Receita", "Margem", "Conversão"]),
        ("Painéis", ["Receita e margem"]), ("Memória", ["Aprendizado", "Fato"]), ("Regras", ["Regra da IA"])]


def graph():
    w, h, x0, dx = 470, 300, 10, 78
    nodes, pos, out = [], {}, []
    for c, (head, items) in enumerate(COLS):
        x = x0 + c * dx
        for i, it in enumerate(items):
            y = 40 + i * 70 + (3 - len(items)) * 35
            pos[(c, i)] = (x, y)
            nodes.append((c, x, y, it))
    for c in range(len(COLS) - 1):
        for i in range(len(COLS[c][1])):
            for j in range(len(COLS[c + 1][1])):
                (xa, ya), (xb, yb) = pos[(c, i)], pos[(c + 1, j)]
                out.append(f'<path d="M{xa + 64} {ya + 14} C{xa + 74} {ya + 14},{xb - 10} {yb + 14},{xb} {yb + 14}" stroke="#92C549" stroke-opacity=".55" fill="none" stroke-width="1.4" style="opacity:0;animation:rin .5s ease forwards;animation-delay:{0.5 + c * 0.35:.2f}s"/>')
    for c, x, y, it in nodes:
        fill = "#EAF5DD" if c == 2 else "#fff"
        out.append(f'<g style="opacity:0;animation:rin .5s ease forwards;animation-delay:{0.3 + c * 0.35:.2f}s"><rect x="{x}" y="{y}" width="64" height="28" rx="7" fill="{fill}" stroke="#D5DBD7"/><text x="{x + 32}" y="{y + 18}" font-size="9.5" font-family="Inter" font-weight="600" text-anchor="middle" fill="#05131C">{it}</text></g>')
    heads = "".join(f'<text x="{x0 + c * dx + 32}" y="16" font-size="9" font-family="Inter" text-anchor="middle" fill="#4F5B63">{hd}</text>' for c, (hd, _) in enumerate(COLS))
    return f'<div class="card" style="padding:10px"><svg viewBox="0 0 {w} {h}" width="100%">{heads}{"".join(out)}</svg></div>'


R["ontologia"] = [
 ("photo", f'<div class="mid" style="justify-content:flex-end;gap:16px">{AN(BADGE("Ontologia"))}{G("Como a IA sabe o que é uma “venda” na sua empresa?", "“venda”", "photo", "display")}</div>', ("669615", "center 40%")),
 ("light", f'''{END()}{G("Pelo mapa do contexto.", "mapa do contexto.")}{AN(graph(), 0.1)}</div>''', None),
 ("light", f'''{END()}{G("Fontes → Tabelas → Métricas → Painéis → Memória → Regras.", "Memória → Regras.")}
<div class="flow">''' + "".join(AN(f'<div class="n"><span class="k">{i + 1}</span>{t}</div>') for i, t in enumerate(["Fontes", "Tabelas", "Métricas", "Painéis", "Memória", "Regras"])) + '</div></div>', None),
 ("light", f'''{END()}{G("Cada métrica tem regra, fonte, versão e sinônimos.", "regra, fonte, versão e sinônimos.")}
{AN('<div class="card feat ui"><div class="between"><span class="label">Métrica oficial</span><span class="pill g">v1 · verificada</span></div><p class="h2">Receita líquida</p>'
  + '<p class="t13"><b style="color:#05131C">Regra:</b> valor faturado menos devoluções e impostos</p><p class="t13"><b style="color:#05131C">Fonte:</b> ERP · data do faturamento</p>'
  + '<div class="row" style="flex-wrap:wrap;gap:6px"><span class="t13">Sinônimos:</span><span class="pill s">faturamento</span><span class="pill s">vendas</span><span class="pill s">receita</span></div></div>')}</div>''', None),
 ("light", f'''{END()}{G("Assim “faturamento da loja Sul” tem um único significado.", "um único significado.")}
<div style="display:grid;gap:12px">{AN('<div class="bubble">Qual o faturamento da loja Shopping Sul?</div>')}
{AN('<div class="card ui"><div class="row">' + mark(18) + '<span class="label">4metrics</span></div><p class="t15">Receita líquida da Loja Shopping Sul: <b>R$ 241.900</b> nos últimos 30 dias.</p><p class="t13">Métrica oficial Receita líquida · fonte ERP</p></div>')}</div></div>''', None),
 cta(),
]

# ---------- 4. Acessos e grupos
R["acessos"] = [
 ("photo", f'<div class="mid" style="justify-content:flex-end;gap:16px">{AN(BADGE("Acessos"))}{G("O vendedor do Sul pode ver a margem do Norte?", "a margem do Norte?", "photo", "display")}</div>', ("7651922", "center 40%")),
 ("light", f'''{END()}{G("Não. Cada grupo vê só as linhas dele.", "só as linhas dele.")}
{AN('<div class="card feat ui"><div class="between"><span class="h2">Regional Sul</span><span class="pill n">Grupo</span></div>'
  + '<p class="t13"><b style="color:#05131C">Unidade:</b> Loja Shopping Sul</p><div class="between"><span class="t13">3 pessoas</span><span style="display:flex;padding-left:6px"><span class="av">AN</span><span class="av">BR</span><span class="av">CL</span></span></div></div>')}</div>''', None),
 ("light", f'''{END()}{G("Por unidade, regional, loja, vendedor ou canal.", "unidade, regional, loja, vendedor ou canal.")}
<div class="row" style="flex-wrap:wrap;gap:8px">''' + "".join(AN(f'<span class="card" style="padding:9px 14px;font-size:16px;font-weight:600;border-radius:10px;display:inline-block">{x}</span>') for x in ("Unidade", "Regional", "Loja", "Vendedor", "Canal")) + '</div></div>', None),
 ("light", f'''{END()}{G("Vale nos painéis, na Home, no Pergunte, nas leituras da IA e nos alertas.", "Vale")}
{AN('<div class="card ui">' + "".join(li("check", x) for x in ("Painéis", "Home", "Pergunte", "Leituras da IA", "Envios e alertas")) + '</div>')}</div>''', None),
 ("light", f'''{END()}{G("Com o “Ver como”, você confere o que cada pessoa vê.", "“Ver como”")}
{AN('<div class="card ui"><div class="row" style="background:#05131C;color:#fff;border-radius:10px;padding:8px 12px">' + ico("eye", 16) + '<span class="t15" style="color:#fff">Vendo como: Ana · Regional Sul</span></div>'
  + '<div class="between"><span class="t15">Loja Shopping Sul</span><span class="t15">R$ 241.900</span></div>'
  + "".join(f'<div class="between" style="color:#9AA5AD"><span class="t15" style="color:#9AA5AD">{u}</span><span style="display:flex">{ico("lock", 16)}</span></div>' for u in ("Loja Centro", "Loja Norte", "E-commerce")) + '</div>')}</div>''', None),
 cta(),
]

# ---------- 5. Segurança e DPA
R["seguranca"] = [
 ("photo", f'<div class="mid" style="justify-content:flex-end;gap:16px">{AN(BADGE("Segurança"))}{G("Os seus dados estão seguros com IA?", "seguros com IA?", "photo", "display")}</div>', ("5673488", "center 40%")),
 ("light", f'''{END()}{G("Seus dados ficam no Brasil.", "no Brasil.")}
{AN('<div class="card feat ui"><div class="row"><span style="color:#406500;display:flex">' + ico("map-pin", 24) + '</span><div><p class="h2">São Paulo, Brasil</p><p class="t13">Região onde a estrutura de dados do cliente fica</p></div></div></div>')}</div>''', None),
 ("light", f'''{END()}{G("Nenhum modelo de IA é treinado com os seus dados.", "Nenhum modelo")}
{AN('<div class="card ui" style="border-color:rgba(200,55,45,.3)"><div class="row"><span style="color:#B42318;display:flex">' + ico("x", 22) + '</span><p class="t15">Treinar modelos com os dados do cliente</p></div></div>')}
{AN('<div class="card feat ui"><div class="row"><span style="color:#406500;display:flex">' + ico("check", 22) + '</span><p class="t15">Regras e aprendizados ficam só no seu workspace</p></div></div>')}</div>''', None),
 ("light", f'''{END()}{G("MFA para todos e acesso por papel e por grupo.", "MFA para todos")}
{AN('<div class="card ui"><div class="between"><span class="t15">Autenticação em dois fatores</span><span class="pill g">ativa</span></div></div>')}
{AN('<div class="card ui">' + "".join(f'<div class="between"><span class="t15">{a}</span><span class="t13">{b}</span></div>' for a, b in (("Dono", "tudo"), ("Administrador", "tudo"), ("Editor", "edita painéis e alertas"), ("Usuário", "vê o que o grupo dele vê"))) + '</div>')}</div>''', None),
 ("light", f'''{END()}{G("O MCP fica desligado até o seu administrador ligar. E ele só lê os dados.", "só lê os dados.")}
{AN('<div class="card ui"><div class="between"><span class="t15">MCP da 4metrics</span><span class="sw" data-sw="2.2"></span></div><div class="row"><span class="pill g">somente leitura</span><span class="pill s">consultas registradas</span></div></div>')}
{AN(ai_logos())}</div>''', None),
 cta("DPA público · LGPD"),
]

# ---------- 6. Da leitura à ação
R["leitura-acao"] = [
 ("photo", f'<div class="mid" style="justify-content:flex-end;gap:16px">{AN(BADGE("Leitura com IA"))}{G("A IA lê os seus painéis toda manhã.", "toda manhã.", "photo", "display")}</div>', ("7213549", "center 40%")),
 ("light", f'''{END()}{G("Ela aponta o que mudou. A análise profunda traz 3 achados e 1 próximo passo.", "3 achados e 1 próximo passo.")}
{AN('<div class="card ui"><div class="between"><span class="label">Margem bruta</span><span class="pill r">−2,1 p.p.</span></div><p class="h2">38,2%</p><div class="row hl" style="border-radius:10px;padding:8px 10px"><span style="color:#406500;display:flex">' + ico("sparkles", 16) + '</span><span class="t15">Caiu com o desconto de 14% na Loja Centro.</span></div></div>')}
{AN('<div class="card feat ui"><span class="label">Análise profunda</span><p class="t13">3 achados</p><div class="lima-block t15">Próximo passo: limitar o desconto da Loja Centro a 10% por 7 dias. Risco médio.</div></div>')}</div>''', None),
 ("light", f'''{END()}{G("Cada número mostra de onde vem e como é calculado.", "de onde vem")}
{AN('<div class="card ui"><div class="row"><span style="color:#406500;display:flex">' + ico("info", 18) + '</span><span class="t15">Margem bruta</span><span class="pill g">verificada</span></div>'
  + '<p class="t13"><b style="color:#05131C">Cálculo:</b> receita menos custo, sobre a receita</p><p class="t13"><b style="color:#05131C">Fonte:</b> ERP</p><p class="t13"><b style="color:#05131C">Atualizado:</b> hoje, 06:00</p></div>')}</div>''', None),
 ("photo", f'''<div class="mid" style="justify-content:center;gap:12px">
{AN('<div class="card ui"><div class="row">' + lgo("whatsapp-color.svg") + '<div><p class="t13">4metrics · 07:00</p><p class="t15">Orçamentos parados: R$ 412.000</p><p class="t13">22 estão na Loja Centro, sem retorno há mais de 7 dias.</p></div></div></div>')}
{AN('<div class="card ui"><div class="row"><span class="lg" style="color:#406500">' + ico("mail", 20) + '</span><div><p class="t13">E-mail · Resumo da manhã</p><p class="t15">Receita 12,4% acima do mês anterior</p></div></div></div>')}
{G("Os envios e alertas chegam por WhatsApp e e-mail.", "WhatsApp e e-mail.", "photo")}</div>''', ("3184287", "center 40%")),
 ("light", f'''{END()}{G("Ou pergunte no Claude, ChatGPT, Copilot ou Gemini.", "Claude, ChatGPT, Copilot ou Gemini.")}
{AN(ai_logos(30))}
{AN('<div class="bubble">Onde a receita travou esta semana?</div>')}
{AN('<div class="card ui"><p class="t15">Nos orçamentos parados da Loja Centro: 22 sem retorno há mais de 7 dias.</p><p class="t13">Números oficiais da 4metrics</p></div>')}</div>''', None),
 ("light", f'''{END()}{G("O seu agente executa, com a sua aprovação.", "com a sua aprovação.")}
{AN('<div class="card ui"><p class="t15">Criar tarefa de retorno para os 22 orçamentos da Loja Centro no CRM</p><div class="row">' + lgo("hubspot-color.svg") + '<span class="t13">HubSpot</span></div></div>')}
{AN('<div class="card feat ui"><div class="row" style="color:#406500">' + ico("check", 18) + '<span class="t15">Aprovado por você · executado no CRM</span></div></div>', 1.6)}</div>''', None),
 cta(),
]

if __name__ == "__main__":
    which = sys.argv[1:] or list(R)
    for k in which:
        out, T = render(k, R[k], OUT)
        print(k, f"{T:.1f}s", out)
