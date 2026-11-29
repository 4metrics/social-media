# Vídeo de benefícios da 4metrics (texto das 12 telas aprovado em 29/11/2026 (v2)), formatos Instagram e LinkedIn:
# 9:16 (1080x1920: Reels, Stories, LinkedIn no celular) e 4:5 (1080x1350: feed). Estilos B e C da MIV.
import sys; sys.path.insert(0, "/home/claude/social-media/kit/tools")
import motion
from motion import SPARK, words, LOG, PH, AI
FMT = sys.argv[1] if len(sys.argv) > 1 else "9x16"
W, H = 1080, (1920 if FMT == "9x16" else 1350)
motion.W, motion.H = W, H
motion.CSS = motion.CSS.replace("width:1920px;height:1080px", f"width:{W}px;height:{H}px")
TALL = H > 1500
TOP = 300 if TALL else 110          # zona segura: o Instagram cobre o topo e a base do Reels
HS = 82 if TALL else 70             # tamanho do título
GIANT = 230 if TALL else 180

def bg(color="#F4F7F5"):
    return (f'<div class="full" style="background:{color}"></div><div class="full dots"></div>'
            f'<div style="position:absolute;right:-300px;top:-300px;width:900px;height:900px;border-radius:999px;background:radial-gradient(circle,rgba(146,197,73,.42),transparent 65%);animation:drift 6s linear both"></div>')
def photo(pid, pos="center"):
    return (f'<div class="full" style="background:url(file://{PH}/{pid}.jpg) {pos}/cover;animation:kb 6s linear both"></div>'
            '<div class="full" style="background:linear-gradient(180deg,rgba(5,19,28,.15) 0%,rgba(5,19,28,.35) 40%,rgba(5,19,28,.94) 100%)"></div><div class="full dotsd"></div>')
def logo(dark=False, lima=False):
    f = "4metrics-logo-sobre-lima.svg" if lima else ("4metrics-logotipo-negativo.svg" if dark else "4metrics-logotipo.svg")
    return f'<img src="file://{LOG}/{f}" style="position:absolute;left:90px;bottom:{(300 if TALL else 70)}px;height:{40 if lima else 32}px">'
def col(inner, top=None, gap=40):
    if top is None:  # centraliza o bloco entre as zonas seguras de cima e de baixo
        return (f'<div style="position:absolute;left:90px;right:90px;top:{TOP}px;bottom:{420 if TALL else 140}px;display:flex;flex-direction:column;justify-content:center;gap:{gap}px">'
                f'<div style="display:flex;flex-direction:column;gap:{gap}px">{inner}</div></div>')
    return f'<div style="position:absolute;left:90px;right:90px;top:{top}px;display:flex;flex-direction:column;gap:{gap}px">{inner}</div>'
def title(text, key, size=HS, dark=False, delay=0.15):
    c = "color:#fff;" if dark else ""
    return f'<h1 class="j" style="font-size:{size}px;line-height:{int(size*1.12)}px;{c}">{words(text, key, delay)}</h1>'
def giant(t, delay=0.05, color="#05131C", dot="#92C549"):
    return f'<p class="j pop" style="font-size:{GIANT}px;line-height:{int(GIANT*0.95)}px;font-weight:800;color:{color};animation-delay:{delay}s">{t}<span style="color:{dot}">.</span></p>'
def card(inner, delay=0.6, pad="34px 38px", extra=""): return f'<div class="card slide" style="padding:{pad};animation-delay:{delay}s;{extra}">{inner}</div>'
def glass(head, t1, t2, delay, extra=""):
    return (f'<div class="glass slide" style="animation-delay:{delay}s;{extra}"><div style="font-size:22px;color:#4F5B63;display:flex;gap:10px;align-items:center">{head}</div>'
            f'<p style="font-size:30px;line-height:40px;font-weight:600;margin-top:8px">{t1}</p><p style="font-size:25px;line-height:34px;color:#4F5B63;margin-top:2px">{t2}</p></div>')
def svg(p, s=22, c="#406500"): return f'<span style="display:flex;color:{c}"><svg viewBox="0 0 24 24" width="{s}" height="{s}" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{p}</svg></span>'
ARROW = '<path d="M5 12h14"/><path d="m12 5 7 7-7 7"/>'; CHECK = '<path d="M20 6 9 17l-5-5"/>'; SHIELD = '<path d="M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"/>'
SYM = f'<img src="file://{LOG}/4metrics-simbolo.svg" style="height:22px">'
def chip(t, tag=None, tagc=("#F4F7F5", "#4F5B63"), dot="#E8A33D", delay=0.6, extra=""):
    tg = f'<span style="font-size:20px;font-weight:600;border-radius:999px;padding:5px 12px;background:{tagc[0]};color:{tagc[1]}">{tag}</span>' if tag else ""
    return (f'<span class="pop" style="align-self:flex-start;display:inline-flex;align-items:center;gap:14px;background:#fff;border:1px solid #E1E7E4;border-radius:999px;padding:16px 24px;font-size:28px;font-weight:500;box-shadow:0 12px 30px rgba(5,19,28,.08);animation-delay:{delay}s;{extra}">'
            f'<span style="width:12px;height:12px;border-radius:9px;background:{dot}"></span>{t}{tg}</span>')

S = []
# 1 · Gancho (C)
nums = "".join(f'<div class="glass pop" style="width:{420 if TALL else 380}px;padding:18px 24px;margin-left:{ml}px;animation-delay:{d}s"><p style="font-size:22px;color:#4F5B63">{a}</p><p class="j" style="font-size:44px;margin-top:2px">{b}</p></div>'
               for a, b, ml, d in (("Planilha do comercial", "R$ 4,61 mi", 0, 0.2), ("Relatório do ERP", "R$ 4,82 mi", 220, 0.5), ("Dashboard de marketing", "R$ 4,97 mi", 60, 0.8)))
S.append(("01-gancho", 3.6, photo("8428065", "center 25%") + f'<div style="position:absolute;left:90px;top:{TOP}px;display:flex;flex-direction:column;gap:22px">{nums}</div>'
          + f'<div style="position:absolute;left:90px;right:90px;bottom:{520 if TALL else 170}px">{title("Três relatórios. Três números. Qual vai para a diretoria?", "Qual vai para a diretoria?", HS, True, 1.1)}</div>' + logo(True)))
# 2 · Número oficial
METRICA = (f'<div style="display:flex;justify-content:space-between;align-items:center"><span style="font-size:28px;font-weight:600">Receita líquida</span>'
           f'<span style="display:inline-flex;gap:6px;align-items:center;background:#EAF5DD;color:#406500;font-size:22px;font-weight:600;border-radius:999px;padding:6px 14px">{svg(CHECK,18)}Verificada</span></div>'
           f'<p class="j" style="font-size:88px;margin-top:8px">R$ 4,82 mi</p><p style="font-size:26px;color:#3E7D12;font-weight:600">▲ 6,9% <span style="color:#4F5B63;font-weight:400">vs. mês anterior</span></p>'
           f'<div style="margin-top:22px;border-top:1px solid #E1E7E4;padding-top:20px;font-size:26px;line-height:37px;color:#4F5B63"><b style="color:#05131C">Regra:</b> valor faturado − devoluções − impostos.</div>'
           f'<div style="margin-top:10px;font-size:26px;color:#4F5B63"><b style="color:#05131C">Fonte:</b> ERP</div>')
S.append(("02-oficial", 3.2, bg() + col(title("Uma só versão da verdade. Com regra e fonte em cada número.", "Uma só versão da verdade.") + card(METRICA, 0.9)) + logo()))
# 3 · Velocidade
READING = (f'<div class="slide" style="background:#92C549;border-radius:26px;padding:32px 36px;animation-delay:1.0s"><div style="font-size:22px;font-weight:600;display:flex;gap:10px;align-items:center">{SPARK} WhatsApp · Leitura com IA</div>'
           f'<p style="font-size:32px;line-height:44px;font-weight:600;margin-top:14px">Receita de R$ 4,82 mi, 6,9% acima de outubro. A margem caiu para 23,4%.</p></div>')
S.append(("03-8h", 3.4, bg("#EAF5DD") + col(f'<p class="j pop" style="font-size:{int(GIANT*0.62)}px;line-height:{int(GIANT*0.66)}px;font-weight:800;animation-delay:.05s">Segunda, 8h<span style="color:#406500">.</span></p>' + title("A análise da semana já está no seu WhatsApp.", "no seu WhatsApp.", HS, False, 0.45) + READING, gap=30) + logo()))
# 4 · Dinheiro visível
S.append(("04-dinheiro", 3.4, bg() + col(f'<p class="j pop" style="font-size:{int(GIANT*0.62)}px;line-height:{int(GIANT*0.66)}px;font-weight:800;animation-delay:.05s">R$ 24,7 mil<span style="color:#92C549">.</span></p>'
          + title("de margem vazando. Você vê hoje, não no fechamento do mês.", "Você vê hoje,", HS, False, 0.4)
          + chip("Margem do Nordeste em 18,9%", "média 23,4%", delay=1.3), gap=34) + logo()))
# 5 · Ação
PASSO = (f'<div style="display:flex;gap:18px">{svg(ARROW,34)}<div><p style="font-size:24px;font-weight:600;color:#406500">Próximo passo</p>'
         f'<p style="font-size:34px;line-height:46px;font-weight:600;margin-top:8px">No ERP, limite a 8% o desconto do Portal B2B no Nordeste e confira a margem em 7 dias.</p></div></div>')
S.append(("05-acao", 3.4, bg("#EAF5DD") + col(title("Não é só um alerta. É o próximo passo.", "É o próximo passo.") + card(PASSO, 1.0, extra="box-shadow:0 0 0 4px #92C549,0 40px 120px rgba(64,101,0,.22)")) + logo()))
# 6 · Acompanhamento
CH = (chip("Margem do Nordeste em 18,9%", "há 4 dias", delay=0.9) + chip("Sudeste voltou ao ritmo", "Resolvido", ("#92C549", "#05131C"), "#92C549", 1.2) + chip("Clientes novos sobem 23,2%", "Novo", ("#EAF5DD", "#406500"), "#5B8DEF", 1.5))
S.append(("06-acompanha", 3.4, bg() + col(title("A IA lembra o que disse ontem. E acompanha até resolver.", "E acompanha até resolver.") + f'<div style="display:flex;flex-direction:column;gap:20px">{CH}</div>') + logo()))
# 7 · Onde o time está (C)
logos = "".join(f'<span class="pop" style="display:inline-flex;align-items:center;gap:10px;background:#fff;border-radius:999px;padding:12px 20px;font-size:26px;font-weight:500;animation-delay:{1.5+i*0.12:.2f}s"><img src="file://{AI}/{f}.svg" style="height:30px;width:30px">{n}</span>'
                for i, (f, n) in enumerate((("claude", "Claude"), ("chatgpt", "ChatGPT"), ("gemini", "Gemini"), ("copilot", "Copilot"))))
S.append(("07-onde", 3.8, photo("3761520", "65% center") + col(
          glass(svg('<path d="M7.9 20A9 9 0 1 0 4 16.1L2 22Z"/>') + "WhatsApp · agora", "Alerta: margem do Nordeste em 18,9%", "Abaixo do limite de 20%.", 0.2, f"width:{760 if TALL else 700}px")
          + glass(svg('<rect width="20" height="16" x="2" y="4" rx="2"/><path d="m22 7-9 5.7a2 2 0 0 1-2 0L2 7"/>') + "E-mail · agora", "Visão comercial · segunda, 8h", "Veja o próximo passo.", 0.5, f"width:{760 if TALL else 700}px;margin-left:120px"), top=TOP, gap=22)
          + f'<div style="position:absolute;left:90px;right:90px;bottom:{500 if TALL else 160}px;display:flex;flex-direction:column;gap:26px">{title("Sem abrir dashboard. Chega no WhatsApp, no e-mail e na IA que você já usa.", "Sem abrir dashboard.", int(HS*0.85), True, 0.8)}<div style="display:flex;gap:12px;flex-wrap:wrap">{logos}</div></div>' + logo(True)))
# 8 · Controle
def mini(lbl, val, sub, d, ring=False):
    r = "box-shadow:0 0 0 4px #92C549,0 30px 80px rgba(64,101,0,.2);" if ring else ""
    return f'<div class="card slide" style="padding:26px 30px;animation-delay:{d}s;{r}"><p style="font-size:22px;font-weight:600;color:{"#406500" if ring else "#4F5B63"}">{lbl}</p><p class="j" style="font-size:56px;margin-top:4px">{val}</p><p style="font-size:22px;color:#4F5B63">{sub}</p></div>'
seals = "".join(f'<span class="pop" style="display:inline-flex;align-items:center;gap:8px;background:#fff;border:1px solid #E1E7E4;border-radius:999px;padding:10px 18px;font-size:22px;font-weight:600;animation-delay:{1.7+i*0.12:.2f}s">{svg(SHIELD,20)}{t}</span>' for i, t in enumerate(("LGPD", "Acesso auditável", "Duas etapas")))
S.append(("08-controle", 3.6, bg("#EAF5DD") + col(title("Cada gerente vê só a região dele.", "só a região dele.") +
          f'<p class="in" style="font-size:34px;font-weight:500;animation-delay:.7s">Com LGPD e acesso auditável.</p>' +
          f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:18px">{mini("Diretoria · todas as regiões", "R$ 4,82 mi", "receita no mês", 0.9)}{mini("Gerente do Sul · só o Sul", "R$ 1,92 mi", "receita no mês", 1.2, True)}</div>'
          f'<div style="display:flex;gap:10px;flex-wrap:wrap">{seals}</div>', gap=30) + logo()))
# 9 · Sem time de dados
S.append(("09-semtime", 2.8, '<div class="full" style="background:#92C549"></div><div class="full dots"></div>' +
          col(f'<h1 class="j" style="font-size:{int(GIANT*0.5)}px;line-height:{int(GIANT*0.54)}px;font-weight:800">{words("Sem contratar um time de dados.", None, 0.1, 0.09)}</h1>', top=(720 if TALL else 470)) + logo(lima=True)))
# 10 · Prazo
steps = "".join(f'<div class="slide" style="flex:1;animation-delay:{0.9+i*0.35:.2f}s"><div style="height:12px;border-radius:99px;background:#92C549"></div><p style="font-size:24px;font-weight:600;margin-top:12px">{t}</p></div>' for i, t in enumerate(("Fundação", "Inteligência", "Agentes de IA")))
S.append(("10-prazo", 3.2, bg() + col(giant("14 dias", 0.05) + title("Primeiro insight em até 14 dias.", "até 14 dias.", HS, False, 0.4) + f'<div style="display:flex;gap:16px">{steps}</div>', gap=34) + logo()))
# 11 · Parceria
st = "".join(f'<div class="card slide" style="padding:24px 30px;display:flex;gap:24px;align-items:center;animation-delay:{0.9+i*0.3:.1f}s"><span class="j" style="font-size:48px;color:#406500;width:36px">{n}</span><span style="font-size:30px;line-height:40px"><b>{a}</b> {b}</span></div>'
             for i, (n, a, b) in enumerate((("1", "Conecta", "CRM, ERP, mídia e planilhas."), ("2", "Modela", "as regras do seu negócio."), ("3", "Governa", "as métricas oficiais."))))
S.append(("11-parceria", 3.6, bg("#EAF5DD") + col(title("A 4metrics conecta, modela e governa. Você decide.", "Você decide.") + f'<div style="display:flex;flex-direction:column;gap:16px">{st}</div>') + logo()))
# 12 · CTA
S.append(("12-cta", 3.8, '<div class="full" style="background:#92C549"></div><div class="full dots"></div>' +
          col(f'<h1 class="j" style="font-size:{108 if TALL else 92}px;line-height:{116 if TALL else 98}px">{words("Pare de olhar números. Decida com eles.", None, 0.1, 0.08)}</h1>'
              f'<div class="pop" style="align-self:flex-start;animation-delay:1.0s;display:inline-flex;align-items:center;gap:14px;background:#05131C;color:#fff;border-radius:16px;padding:26px 36px;font-weight:600;font-size:36px">Agende um diagnóstico {svg(ARROW,30,"#fff")}</div>', top=(620 if TALL else 380), gap=50)
          + logo(lima=True)))

if __name__ == "__main__":
    out = f"/home/claude/out/beneficios/4metrics-beneficios-{FMT}.mp4"
    import os; os.makedirs("/home/claude/out/beneficios", exist_ok=True)
    motion.render(S, out, f"/home/claude/out/beneficios/tmp-{FMT}")
    print(out)
