import sys; sys.path.insert(0,'.')
from v5 import *
from mocks import *
L=True; N=8
def S(i,title,piece,extra=""): return frame(L,badges(L,"AI-Native Revenue Brain",prog=(i,N)),title,piece,extra)
def ic(path,s=34): return f'<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="{GTXT}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{path}</svg>'
BOOK='<path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20V3H6.5A2.5 2.5 0 0 0 4 5.5z"/>'
CHK='<path d="M20 6 9 17l-5-5"/>'
LOCK='<rect x="4" y="11" width="16" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/>'
BOLT='<path d="M13 2 3 14h9l-1 8 10-12h-9z"/>'
def li(icon,t,d,tag=None,tc="tg-ok"):
    tg=f'<span class="tag {tc}" style="margin-left:auto">{tag}</span>' if tag else ""
    return f'<div style="display:flex;align-items:center;gap:20px;padding:24px 30px;border-top:1px solid #E7ECEA"><span style="width:60px;height:60px;border-radius:14px;background:#EAF5DD;display:flex;align-items:center;justify-content:center;flex:none">{ic(icon)}</span><div><div style="font:600 26px Inter;color:{NAVY}">{t}</div><div style="font-size:21px;color:#5F6B72;margin-top:4px">{d}</div></div>{tg}</div>'
def body(*rows): return '<div>'+"".join(rows)+'</div>'
AIS="".join(img(f"/home/claude/hub-4metrics/public/logos/{n}.svg",44) for n in ("chatgpt","claude","gemini","copilot"))
pages=[]
# 1 capa
pages.append(S(1,'Já pensou em ter um <span class=g>cérebro vivo</span> para a sua empresa?',
  win("Cérebro da empresa",body(li(BOOK,"Conhecimento do negócio","Metas, regras e playbooks"),li(CHK,"Métricas oficiais","Mesma regra para todas as áreas"),li(BOLT,"IA de receita","Encontra onde trava e onde cresce")),120,690,840,z=1.0)))
# 2 conhecimento
pages.append(S(2,'O seu negócio <span class=g>em um lugar só.</span>',
  win("Contexto do negócio",body(li(BOOK,"Metas 2027","Por área e por unidade","Aprovado"),li(BOOK,"Política comercial","Descontos e alçadas","Aprovado"),li(BOOK,"Playbook de vendas","Como cada etapa funciona","Aprovado"),li(BOOK,"Regras do negócio","O que conta como venda","Aprovado")),120,600,840,z=1.0),
  '<p class=sub>Metas, regras, playbooks e o contexto de cada área.</p>'))
# 3 métricas
met=f'''<div style="padding:34px 38px"><div style="display:flex;justify-content:space-between;align-items:center"><span style="font:600 34px 'Plus Jakarta Sans';color:{NAVY}">CAC por unidade</span><span class="tag tg-ok">{ok("#1B5E20",20)} Verificada · v1</span></div>
<div class=k style="margin-top:26px">Fórmula</div><div style="font:500 26px Inter;color:#33414A;margin-top:8px">Investimento em mídia da unidade ÷ clientes novos da unidade</div>
<div style="display:flex;gap:40px;margin-top:28px"><div><div class=k>Fonte</div><div style="font:600 24px Inter;margin-top:6px">Meta Ads + ERP</div></div><div><div class=k>Dono</div><div style="font:600 24px Inter;margin-top:6px">Marketing</div></div><div><div class=k>Vale para</div><div style="font:600 24px Inter;margin-top:6px">Todas as áreas</div></div></div></div>'''
pages.append(S(3,'Métricas oficiais, <span class=g>com dados consistentes.</span>',win("Métricas oficiais",met,120,620,840,z=1.0),
  '<p class=sub>A mesma regra para todas as áreas, com fonte e versão.</p>'))
# 4 IA
def card(tc,tag,t,v,d):
    return f'<div style="padding:30px 36px;border-top:1px solid #E7ECEA"><span class="tag {tc}">{tag}</span><div style="font:600 27px Inter;color:{NAVY};margin-top:16px">{t}</div><div class=v style="margin-top:6px">{v}</div><div style="font-size:21px;color:#5F6B72;margin-top:6px">{d}</div></div>'
pages.append(S(4,'IA que encontra <span class=g>onde trava e onde cresce.</span>',
  win("Destaques da IA",card("tg-bad","Onde trava","Rio de Janeiro · Botafogo","CAC R$ 320,55","Subiu de R$ 254,07 no mês anterior")+card("tg-lime","Onde pode crescer","Campinas","Conversão 9,99%","Perto da meta de 10%. O playbook vai para a rede."),120,600,840,z=1.0)))
# 5 velocidade
vel=f'''<div style="padding:30px 36px;display:grid;gap:20px">
<div style="align-self:end;justify-self:end;background:{NAVY};color:#fff;font-size:25px;padding:18px 24px;border-radius:20px 20px 4px 20px;max-width:620px">Qual unidade tem o maior CAC este mês?</div>
<div style="background:#F3F6F4;font-size:25px;line-height:36px;padding:20px 24px;border-radius:20px 20px 20px 4px;max-width:700px;color:#111B21">Rio de Janeiro · Botafogo, com R$ 320,55, pela métrica oficial. <b>Próximo passo:</b> testar novos criativos de vídeo por 7 dias.</div>
<div style="display:flex;gap:12px;margin-top:6px"><span class="tag tg-lime">{spark(GTXT,18)} Resposta na hora</span><span class="tag tg-ok">Sem fila</span><span class="tag tg-ok">Sem retrabalho</span></div></div>'''
msgs=me("Qual unidade tem o maior CAC este mês?","9:41")+it("<p>Rio de Janeiro · Botafogo, com <b>R$ 320,55</b>, pela métrica oficial.</p><p><b>Próximo passo:</b> testar novos criativos de vídeo por 7 dias.</p>","9:41")
pages.append(S(5,'A resposta <span class=g>na hora.</span> Sem fila, sem retrabalho.',phone(390,660,msgs,name="4metrics",status="Pergunte",clock="9:41",w=620,h=760),
  '<p class=sub>Até no WhatsApp. Sem esperar o relatório do mês e sem discutir qual número está certo.</p>'))
# 6 na sua IA
perm=f'''<div style="padding:30px 36px"><div style="display:flex;gap:26px;align-items:center">{AIS}<span class="tag tg-lime" style="margin-left:auto">via MCP</span></div></div>'''+li(LOCK,"Comercial","Vê vendas e CRM da sua área","Permissão")+li(LOCK,"Financeiro","Vê faturamento e margem","Permissão")+li(CHK,"Rastreamento","Cada consulta fica registrada","Ativo")
pages.append(S(6,'Direto na sua IA, <span class=g>para todo o seu time.</span>',win("Acesso e segurança",perm,120,640,840,z=1.0),
  '<p class=sub>Controle de acesso, permissões, rastreamento e segurança.</p>'))
# 7 resultado
em=email("4metrics","Resumo da semana · placar de decisões",[("Testar criativos de vídeo em Botafogo","Executado"),("Levar o playbook de Campinas para Porto Alegre","Parcial"),("Política de desconto de Ribeirão Preto","Medindo efeito")])
pages.append(S(7,'Sem desenvolver. <span class=g>Com resultado medido.</span>',pc(em,72,660,936,z=1.15),'<p class=sub>E sem trocar de ferramenta. Toda segunda, o placar chega sozinho.</p>'))
# 8 CTA
pages.append(S(8,'A sua empresa pronta para a <span class=g>era agêntica.</span>',
  '<div class=pc style="left:72px;top:720px"><div class=cta>Agende uma conversa '+arrow(NAVY,30)+'</div><p class=sub style="margin-top:34px">4metrics.com.br/agendar</p></div>',
  '<p class=sub>O cérebro vivo da sua empresa, para os seus agentes de IA executarem ou o seu time agir.</p>'))
render([(f"{i+1:02d}-ja-pensou",h) for i,h in enumerate(pages)],"/home/claude/out/ja-pensou-escuro")
