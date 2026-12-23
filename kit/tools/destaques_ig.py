"""Stories para os destaques da bio do Instagram (posicionamento do site, dez/2026) + capas dos destaques."""
import sys, json; sys.path.insert(0, "/home/claude/social-media/kit/tools")
from v5 import *

OUT = "/home/claude/social-media/posts/destaques-ig"
LU = json.load(open("/tmp/lucide.json"))
def ic(name, color="currentColor", s=28, w=2):
    inner = "".join(f'<{t} ' + " ".join(f'{k}="{v}"' for k, v in a.items() if k != "key") + '/>' for t, a in LU[name])
    return f'<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round">{inner}</svg>'
D, L = True, False
S = []
def st(dark, b1, title, piece="", extra="", b2=None, b2l=None, **k):
    return frame(dark, badges(dark, b1, b2, b2l), title, piece, extra, story=True, **k)
def rowi(icon, t, d=None, c=GTXT):
    sub = f'<div style="font-size:22px;color:#5F6B72;margin-top:4px">{d}</div>' if d else ""
    return (f'<div style="display:flex;gap:20px;align-items:center;padding:24px 30px;border-bottom:1px solid #E7ECEA">'
            f'<span style="width:60px;height:60px;border-radius:14px;border:1.5px solid #E1E6E3;display:flex;align-items:center;justify-content:center;flex:none">{ic(icon,c,30)}</span>'
            f'<div><div style="font:600 28px Inter;color:#111B21">{t}</div>{sub}</div></div>')
ais = "".join(f'<span style="display:inline-flex;align-items:center;gap:10px;height:56px;padding:0 20px;border-radius:999px;background:#F3F6F4;font:600 24px Inter;color:#111B21">{lg(k,28)}{n}</span>'
              for k, n in (("chatgpt", "ChatGPT"), ("claude", "Claude"), ("gemini", "Gemini"), ("copilot", "Copilot")))

# ---------- 1. Sobre (claro)
trava = (f'<div style="padding:30px"><div style="display:flex;align-items:center;gap:14px;font:600 26px Inter;color:#111B21">{SYM(30,dots=NAVY,accent=LIME)} A IA da 4metrics procura sozinha e mostra</div>'
         f'<div style="margin-top:22px;display:flex;align-items:center;gap:14px;padding:22px 24px;border-radius:16px;background:#FDECEA;border:1.5px solid #F6C9C4;font:600 28px Inter;color:#111B21">{ic("trending-down",RED,30)} Onde a sua receita trava</div>'
         f'<div style="margin-top:14px;display:flex;align-items:center;gap:14px;padding:22px 24px;border-radius:16px;background:#F1F7E8;border:1.5px solid #CFE3B0;font:600 28px Inter;color:#111B21">{ic("trending-up",GTXT,30)} Onde ela pode crescer</div>'
         '<div style="margin-top:22px;font:400 23px/34px Inter;color:#4F5B63">Com contexto, números oficiais e o próximo passo, para os <b style="color:#111B21">seus agentes de IA executarem</b> ou o <b style="color:#111B21">seu time agir</b>.</div></div>')
S.append(("01-sobre-1", st(L, "AI-Native Revenue Intelligence", 'Conhecimento da<br>empresa em <span class=g>ações<br>que geram receita.</span>', pc(trava, 72, 900, 936, z=1.2))))
eras = "".join(
    f'<div style="display:flex;justify-content:space-between;align-items:center;padding:30px 32px;border-radius:20px;margin-bottom:18px;{"background:"+NAVY+";color:#fff" if last else "background:#fff;color:#111B21;box-shadow:0 0 0 1.5px #E1E6E3"}">'
    f'<div><div style="font:500 22px Inter;color:{LIME if last else "#5F6B72"}">{who}</div><div style="font:600 34px Plus Jakarta Sans;margin-top:6px">{q}</div></div>{SYM(40,dots="#FFFFFF",accent=LIME) if last else ""}</div>'
    for who, q, last in (("Dashboard", "O que aconteceu?", False), ("Chat com IA", "Por que aconteceu?", False), ("Com a 4metrics", "O que fazer agora?", True)))
S.append(("01-sobre-2", st(L, "A era da IA", 'Dashboard é meio.<br><span class=g>Não é fim.</span>', f'<div class=pc style="left:72px;top:860px;width:936px">{eras}</div>',
    '<p class=sub>O gestor não precisa de mais gráfico. Precisa do próximo passo.</p>')))
eq = "".join(rowi(i, t, d) for i, t, d in (("plug", "A equipe conecta", "CRM, mídia, ERP e planilhas"), ("layers", "Modela e mantém", "Métricas oficiais e contexto do negócio"), ("zap", "Primeiro insight em 14 dias", "Sem time de dados do seu lado")))
S.append(("01-sobre-3", st(L, "Software com serviço", 'Sem time de dados.<br><span class=g>Primeiro insight<br>em 14 dias.</span>', win("Como a 4metrics entra", eq, 72, 960, 936, z=1.22))))

# ---------- 2. Como funciona (escuro)
src = "".join(f'<span style="width:84px;height:84px;border-radius:50%;background:#fff;display:flex;align-items:center;justify-content:center">{lg(k,40)}</span>' for k in ("googleads", "meta", "hubspot", "salesforce", "excel"))
met = "".join(rowi(i, t, d) for i, t, d in (("plug", "Conecta", "As fontes que o time já usa"), ("layers", "Modela", "Uma regra para cada métrica"), ("lock", "Governa", "Cada pessoa vê só o que pode"), ("sparkles", "Encontra", "Gargalos e oportunidades, todo dia")))
S.append(("02-como-1", st(D, "Como funciona", 'Conecta, modela,<br>governa <span class=g>e encontra.</span>',
    f'<div class=pc style="left:72px;top:720px;width:936px;display:flex;justify-content:space-between">{src}</div>' + win("O método 4metrics", met, 72, 880, 936, z=1.22))))
ctx = "".join(rowi(i, t, d) for i, t, d in (("building-2", "Contexto do negócio", "Metas, unidades, canais e sazonalidade"), ("layers", "Contexto dos dados", "De onde vem cada número"), ("check", "Métricas oficiais", "Nome, fórmula e versão, verificadas")))
S.append(("02-como-2", st(D, "Contexto", 'A IA responde<br>com o contexto<br><span class=g>da sua empresa.</span>', win("O que a IA sabe", ctx, 72, 900, 936, z=1.22),
    '<p class=sub>Por isso ela não chuta.</p>')))
out4 = "".join(rowi(i, t, d) for i, t, d in (("layout-grid", "Visualize", "Painéis com as métricas oficiais"), ("message-square", "Pergunte", "A resposta com o próximo passo"), ("bell", "Automatize", "A leitura do dia no WhatsApp e no e-mail"), ("bot", "Execute · via MCP", "Para os seus agentes de IA executarem")))
S.append(("02-como-3", st(D, "Uma base", 'Quatro saídas.<br><span class=g>O mesmo número.</span>', win("A 4metrics entrega", out4, 72, 900, 936, z=1.22))))

# ---------- 3. Execute (escuro)
gpt = (f'<div style="padding:28px 30px"><div style="margin-left:auto;width:fit-content;max-width:80%;background:#F3F6F4;border-radius:22px;padding:18px 22px;font:500 27px/38px Inter;color:#111B21">O CPL subiu 18%. Pode aplicar o próximo passo?</div>'
       f'<div style="display:flex;align-items:center;gap:10px;margin:24px 0 12px;font:600 21px Inter;color:#5F6B72">{SYM(24,dots=NAVY,accent=LIME)} Consultou a 4metrics · número oficial</div>'
       '<div style="font:500 27px/40px Inter;color:#111B21">Posso aplicar o passo sugerido na ferramenta de mídia, dentro do limite definido. Confirma?</div>'
       f'<div style="display:flex;gap:12px;margin-top:22px"><span style="display:inline-flex;align-items:center;height:60px;padding:0 26px;border-radius:12px;background:{NAVY};color:#fff;font:600 24px Inter">Confirmar</span><span style="display:inline-flex;align-items:center;height:60px;padding:0 26px;border-radius:12px;box-shadow:0 0 0 1.5px #E1E6E3;font:600 24px Inter;color:#111B21">Agora não</span></div></div>')
S.append(("03-execute-1", st(D, "Execute · via MCP", 'Na sua IA,<br><span class=g>com os números<br>oficiais.</span>',
    f'<div class=pc style="left:72px;top:760px;width:936px;display:flex;flex-wrap:wrap;gap:14px">{ais}</div>' + win("ChatGPT · via MCP", gpt, 72, 900, 936, icon=lg("chatgpt",28), z=1.15),
    '<p class=sub>Os seus agentes consultam a 4metrics e executam o próximo passo nas suas ferramentas.</p>')))
fluxo = "".join(rowi(i, t, d) for i, t, d in (("sparkles", "A 4metrics encontra", "O gargalo ou a oportunidade, com o número oficial"), ("arrow-right", "O próximo passo vem pronto", "Onde fazer, o que mudar e o limite"), ("user-check", "Você aprova", "Nada muda sem o seu ok"), ("bot", "O agente executa", "Na ferramenta, via MCP"), ("trending-up", "A 4metrics mede", "O efeito aparece na próxima leitura")))
S.append(("03-execute-2", st(D, "Execute · via MCP", 'Executado<br><span class=g>com a sua aprovação.</span>', win("Do insight à ação", fluxo, 72, 820, 936, z=1.22))))

# ---------- 4. Casos de uso (claro)
areas = [("megaphone", "Marketing"), ("trending-up", "Vendas"), ("headset", "Atendimento"), ("wallet", "Financeiro"), ("building-2", "Corporativo"), ("workflow", "RevOps"), ("heart-handshake", "Customer Success"), ("briefcase", "Agências de Marketing"), ("bot", "Plataformas de IA")]
grid = '<div style="display:grid;grid-template-columns:1fr 1fr;gap:14px;padding:26px">' + "".join(
    f'<div style="display:flex;align-items:center;gap:14px;padding:20px;border-radius:16px;box-shadow:0 0 0 1.5px #E1E6E3;font:600 25px Inter;color:#111B21">{ic(i,GTXT,30)}{t}</div>' for i, t in areas) + \
    f'<div style="display:flex;align-items:center;padding:20px;border-radius:16px;background:{NAVY};color:#fff;font:600 23px Inter">Não achou a sua área?</div></div>'
S.append(("04-casos-1", st(L, "Para quem é", 'Para cada área<br>que <span class=g>decide receita.</span>', win("Casos de uso por área", grid, 72, 820, 936, z=1.22))))
S.append(("04-casos-2", st(L, "Marketing", 'Qual canal traz<br><span class=g>o lead que vira venda?</span>',
    phone(392, 820, me("Qual canal traz o lead que vira venda?", "08:12") + it('<p><b>Google Ads.</b> Traz 40% dos leads e 58% das vendas do mês.</p><p><b>Por quê:</b> 70% dos leads da campanha de cadastro do Meta não passam da primeira etapa.</p><p><b>Próximo passo:</b> mover 15% da verba para a pesquisa de marca no Google Ads por 7 dias e medir o custo por venda.</p><span class="tag tg-warn">Testar antes</span>', "08:12"), w=620, h=900), b2="no WhatsApp", b2l="whatsapp")))

# ---------- 5. Segurança (escuro)
seg = "".join(rowi(i, t) for i, t in (("user-check", "Cada pessoa vê só o que pode"), ("key-round", "Duas etapas para todos"), ("bot", "Sua IA entra só com aprovação"), ("eye-off", "Seus dados não treinam IA"), ("map-pin", "Nuvem no Brasil"), ("file-check", "Cada mudança e consulta registrada")))
S.append(("05-seguranca-1", st(D, "Segurança", 'IA com dados da empresa,<br><span class=g>com segurança.</span>', win("Segurança e governança", seg, 72, 760, 936, z=1.22),
    '<p class=sub>DPA público, conforme a LGPD.</p>')))

# ---------- 6. Diagnóstico (claro)
dg = (f'<div style="padding:34px"><div style="font:600 24px Inter;color:#5F6B72">Nossa proposta para começar</div>'
      '<div style="font:600 40px/50px Plus Jakarta Sans;color:#111B21;margin-top:12px;letter-spacing:-.02em">Um diagnóstico de 14 dias que encontra 3 oportunidades de receita na sua empresa.</div>'
      f'<div style="margin-top:22px;display:flex;align-items:center;gap:12px;font:600 26px Inter;color:{GTXT}">{ok(UP,30)} Se não encontrarmos, devolvemos o valor.</div></div>')
S.append(("06-diagnostico-1", st(L, "Diagnóstico", '3 oportunidades<br>de receita<br><span class=g>em 14 dias.</span>', pc(dg, 72, 960, 936, z=1.2))))
S.append(("06-diagnostico-2", st(L, "Diagnóstico", 'Agende uma<br><span class=g>conversa.</span>', "",
    f'<p class=sub>30 minutos, sem custo. A gente olha os seus dados e mostra por onde começar.</p><span class=cta style="height:100px;font-size:36px;padding:0 44px;margin-top:56px">4metrics.com.br/agendar {arrow(NAVY,34)}</span><p class=sub style="margin-top:28px">Ou toque no link da bio.</p>', mid=True)))

# ---------- capas dos destaques (o Instagram recorta o círculo central)
def capa(icon_html):
    return (f'<div class="s dk st" style="padding:0;display:flex;align-items:center;justify-content:center">'
            f'<div style="width:980px;height:980px;border-radius:50%;background:radial-gradient(circle,rgba(146,197,73,.16),rgba(146,197,73,0) 70%);display:flex;align-items:center;justify-content:center">'
            f'<div style="width:760px;height:760px;border-radius:50%;border:6px solid rgba(146,197,73,.55);display:flex;align-items:center;justify-content:center">{icon_html}</div></div></div>')
C = [("capa-1-sobre", SYM(380, dots="#FFFFFF", accent=LIME)), ("capa-2-como-funciona", ic("workflow", LIME, 360, 1.5)), ("capa-3-execute", ic("bot", LIME, 360, 1.5)),
     ("capa-4-casos-de-uso", ic("layout-grid", LIME, 360, 1.5)), ("capa-5-seguranca", ic("shield-check", LIME, 360, 1.5)), ("capa-6-diagnostico", ic("calendar-check", LIME, 360, 1.5))]

if __name__ == "__main__":
    render(S + [(n, capa(h)) for n, h in C], OUT)
