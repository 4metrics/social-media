# 4metrics · séries fixas do feed (Gabriel, 12/12/2026)
# Cada série tem moldura própria e o nome da série no topo. Design System à risca:
# fundo claro ou escuro, uma marca por peça (só o nome no rodapé), um display por peça, uma palavra-chave por título.
# Uso: from series import *  ->  pergunta(...), por_dentro(...), como_funciona(...), dados_mercado(...); depois render(OUT)
import sys
sys.path.insert(0, "/home/claude/tools")
from ds4m import *
import ds4m

ds4m.CSS += """
.rule{height:1px;background:var(--border);width:100%}
.sbar{position:absolute;left:32px;right:32px;bottom:32px;display:flex;justify-content:space-between;align-items:center;padding-top:14px;border-top:1px solid var(--border)}
.ans{display:inline-flex;align-items:center;gap:8px;font-size:14px;line-height:20px;font-weight:600}
.ans b{display:inline-flex;width:28px;height:28px;border-radius:999px;background:var(--brand);color:#05131C;align-items:center;justify-content:center}
.uso{display:flex;gap:10px;align-items:center;font-size:14px;line-height:20px}
.uso b{background:var(--brand);color:#05131C;border-radius:999px;padding:2px 10px;font-size:13px;font-weight:600}
.shotcard{background:#fff;border:1px solid #E1E7E4;border-radius:16px;overflow:hidden;box-shadow:var(--sglow)}
.shotcard img{display:block;width:100%}
.lima-rule{width:72px;height:4px;border-radius:999px;background:var(--brand)}
"""

def _bar(theme, left):
    return f'<div class="sbar">{left}{logo(theme)}</div>'

# 1 · Pergunta da semana — editorial, claro (escuro para variar). Pergunta na arte, resposta na legenda.
def pergunta(name, n, q, kw, sub="", theme="light", extra=""):
    ans = f'<span class="ans"><b>{ico("arrow-down", 16, "#05131C")}</b>Resposta na legenda</span>'
    s = f'<p class="body muted" style="max-width:400px">{sub}</p>' if sub else ""
    frame(name, "fe", theme, f'''{badge(f"Pergunta da semana · {n:02d}")}<div class="rule"></div>
<div class="mid" style="gap:20px">{title(q, kw, "display", theme)}{s}{extra}</div>{_bar(theme, ans)}''', None, glow=False, foot=False)

# 2 · 4metrics por dentro — uma funcionalidade, quem usa e quando, tela grande (real ou redesenhada em HTML)
def por_dentro(name, quem, quando, t, kw, tela_html, legenda="", theme="light"):
    lg = f'<p class="small muted">{legenda}</p>' if legenda else ""
    frame(name, "fe", theme, f'''<div style="display:flex;justify-content:space-between;align-items:center">{badge("4metrics por dentro")}<div class="uso"><b>{quem}</b><span class="muted">{quando}</span></div></div>
{title(t, kw, "h1", theme)}<div class="mid">{tela_html}{lg}</div>''', None, glow=(theme == "dark"))

def tela(src):  # recorte real da plataforma, sempre grande e reto
    return f'<div class="shotcard"><img src="file://{src}"></div>'

# 3 · Como funciona — escuro, diagrama ou passos, uma linha de leitura
def como_funciona(name, t, kw, corpo_html, leitura="", theme="dark"):
    lt = f'<p class="body muted">{leitura}</p>' if leitura else ""
    frame(name, "fe", theme, f'''{badge("Como funciona")}{title(t, kw, "h1", theme)}<div class="mid">{corpo_html}</div>{lt}''', None, glow=(theme == "dark"))

# 4 · Dados de mercado — claro, o número como display, a frase, a fonte sempre
def dados_mercado(name, numero, frase, kw, fonte, theme="light"):
    frame(name, "fe", theme, f'''{badge("Dados de mercado")}
<div class="mid" style="gap:16px"><span class="display">{numero}</span>{title(frase, kw, "h1", theme)}<div class="lima-rule"></div>
<p class="small muted">Fonte: {fonte}</p></div>''', None, glow=False)

if __name__ == "__main__":
    OUT = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/out/series"
    PV = "/home/claude/social-media/kit/assets/plataforma-v2"
    pergunta("serie-1-pergunta", 3, "Quem na sua empresa sabe a margem de ontem?", "ontem?",
             "Se a resposta é \"depois do fechamento\", a decisão chega atrasada.")
    por_dentro("serie-2-por-dentro", "Financeiro", "Antes do fechamento", "Toda métrica mostra de onde veio.", "de onde veio",
               tela(f"{PV}/c-regra.png"), "Receita líquida: regra, fontes do ERP e fórmula, no mesmo lugar.")
    passos = steps(["<b>Fundação</b><br><span class='muted'>CRM, ERP, mídias e planilhas em uma base, com métricas oficiais.</span>",
                    "<b>Inteligência</b><br><span class='muted'>A IA lê os números oficiais todo dia e mostra o gargalo.</span>",
                    "<b>Agentes</b><br><span class='muted'>Resposta, alerta e próximo passo na rotina do time.</span>"])
    como_funciona("serie-3-como-funciona", "Do dado espalhado à resposta em até 14 dias.", "14 dias", passos,
                  "Você só acessa. A gente constrói o resto.")
    dados_mercado("serie-4-dados-mercado", "67%", "das organizações não confiam totalmente nos dados que usam para decidir.", "não confiam",
                  "Precisely e Drexel University, 2025 Outlook: Data Integrity Trends and Insights.")
    print(render(OUT))
