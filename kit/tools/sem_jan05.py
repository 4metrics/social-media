import sys; sys.path.insert(0,'.')
from v5 import *
from mocks import *
OUT="/home/claude/out/sem-jan05"
X='<svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="#B42318" stroke-width="2.6" stroke-linecap="round"><path d="M18 6 6 18M6 6l12 12"/></svg>'
pages=[]
# 05 escuro · foto real + card flutuante
med='<div style="padding:28px 32px"><div style="display:flex;justify-content:space-between;align-items:center"><span style="font:600 30px \'Plus Jakarta Sans\';color:#05131C">Como vamos medir?</span><span class="tag tg-bad">Ninguém definiu</span></div>'+"".join(f'<div style="display:flex;gap:14px;align-items:center;padding:14px 0;border-top:1px solid #E7ECEA;font:500 24px Inter;color:#33414A;margin-top:{10 if i==0 else 0}px">{X}{t}</div>' for i,t in enumerate(["Regra de cada métrica","Fonte do número","Quem recebe o aviso"]))+'</div>'
pages.append(("2027-01-05-planeja-mede",frame(True,badges(True,"Planejamento 2027"),'Todos planejam. <span class=g>Ninguém mede.</span>',pc(med,430,860,560),'',photo="7654408",pos="center 40%",ptop=440)))
# 06 claro · carrossel: dashboard → ChatGPT sem contexto → ChatGPT com 4metrics
N=4; BB=lambda i: badges(False,"Revenue Brain em 1 minuto",prog=(i,N))
rows="".join(f'<div style="display:flex;align-items:center;gap:20px"><span style="width:64px;height:64px;border-radius:16px;background:{c};display:flex;align-items:center;justify-content:center;font:600 28px Inter;color:{tc}">{n}</span><span style="font:600 34px \'Plus Jakarta Sans\';color:{NAVY}">{t}</span></div>' for n,t,c,tc in (("1","O que aconteceu?","#EEF1EF","#5F6B72"),("2","Por que aconteceu?","#EEF1EF","#5F6B72"),("3","O que fazer agora?",LIME,NAVY)))
pages.append(("2027-01-06-dashboard-1",frame(False,BB(1),'Dashboard nunca foi <span class=g>a etapa final.</span>',pc('<div style="padding:40px 44px;display:grid;gap:22px">'+rows+'</div>',72,620,936),'<p class=sub>Três perguntas. Só uma leva à decisão.</p>')))
DASH='<div style="padding:34px 38px"><div class=k>Vendas · dezembro</div><div class=v style="margin-top:6px">R$ 1,24 mi</div><div style="display:flex;gap:12px;align-items:flex-end;height:180px;margin-top:22px">'+"".join(f'<i style="display:block;flex:1;height:{h}px;border-radius:10px;background:{"#D5DDD8" if k<5 else "#B9C4BE"}"></i>' for k,h in enumerate((90,120,100,150,130,160)))+'</div><div style="margin-top:20px;font-size:23px;color:#6B767D">Mostra o mês passado. A causa e a decisão ficam com você.</div></div>'
pages.append(("2027-01-06-dashboard-2",frame(False,BB(2),'Dashboard: <span class=g>o que aconteceu?</span>',pc(DASH,72,480,936,z=1.25))))
Q="Por que as vendas caíram este mês?"
pages.append(("2027-01-06-dashboard-3",frame(False,BB(3),'IA sem contexto: <span class=g>um palpite.</span>',pc(gpt(Q,"Pode ser sazonalidade, mudança de preço ou menos tráfego no site. Para ter certeza, compare com o mesmo período do ano passado."),72,480,936,z=1.3),'')))
pages.append(("2027-01-06-dashboard-4",frame(False,BB(4),'Com a 4metrics: <span class=g>o que fazer agora.</span>',pc(gpt(Q,"A conversão de proposta para fechamento caiu de 34% para 21%, pela métrica oficial. <b>Próximo passo:</b> reativar as 63 oportunidades paradas há mais de 15 dias, no CRM.",[("4metrics","query_metric · Conversão"),("4metrics","get_highlights")]),72,480,936,z=1.25),'')))
# 09 escuro · Claude executando via MCP
cl=claude("Execute o próximo passo da 4metrics.",[("4metrics","list_next_steps"),("Meta Ads","pausar 2 campanhas"),("4metrics","record_next_step · executado")],"Pronto. Pausei as 2 campanhas que somavam 18% do gasto e 4% das vendas. O placar da 4metrics vai medir o efeito.")
pages.append(("2027-01-09-ano-do-agente",frame(True,badges(True,"2027"),'Não é o ano da IA. <span class=g>É o ano do agente.</span>',pc(cl,72,470,936,z=1.22),'')))
# 10 claro · foto real + notificação de WhatsApp
nt=wa_notif("Aviso: a conversão de proposta para fechamento caiu de 34% para 21%. Próximo passo: reativar 63 oportunidades paradas.")
pages.append(("2027-01-10-10-dias",frame(False,badges(False,"10 dias de 2027"),'Já sabe onde a receita <span class=g>travou?</span>',raw(nt,120,900,840),'',photo="7964385",pos="center 22%",ptop=400)))
render(pages,OUT)
