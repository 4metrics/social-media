import sys; sys.path.insert(0,'.')
from v5 import *
from mocks import *
OUT="/home/claude/out/sem-mar02"
pages=[]
def chat(name, logo, q, a, tools=None):
    """Janela de chat genérica (Copilot etc.), com o logo da ferramenta."""
    ch="".join(f'<div style="display:inline-flex;align-items:center;gap:10px;justify-self:start;background:#F5F7FA;border:1px solid #E3E7EE;border-radius:12px;padding:10px 16px;font:500 21px Inter;color:#333">{SYM(20,dots=NAVY,accent=LIME)}<b style="font-weight:600">{x}</b> {y}</div>' for x,y in (tools or []))
    return f'''<div style="background:#fff;border-radius:28px;overflow:hidden;font-family:Inter">
<div style="height:70px;display:flex;align-items:center;gap:12px;padding:0 28px;border-bottom:1px solid #ECECEC;font:600 24px Inter;color:#1B1B1B">{img(LG+"/"+logo+".svg",30)} {name}</div>
<div style="padding:30px 32px;display:grid;gap:22px">
<div style="justify-self:end;background:#EEF2FB;border-radius:22px;padding:18px 24px;font-size:25px;color:#1B1B1B;max-width:640px">{q}</div>{ch}
<div style="display:flex;gap:16px;align-items:flex-start"><span style="flex:none;margin-top:4px">{img(LG+"/"+logo+".svg",34)}</span><div style="font-size:25px;line-height:38px;color:#1B1B1B">{a}</div></div>
</div></div>'''
def kpi(title, rows, foot="", tag=None):
    """rows: (rótulo, valor, delta, 'up'/'down', ruim?)"""
    r=""
    for lab,val,d,dr,bad in rows:
        c=RED if bad else UP
        dd=f'<span style="display:inline-flex;align-items:center;gap:6px;font:600 22px Inter;color:{c}">{tri(dr=="up",c)}{d}</span>' if d else ""
        r+=f'<div style="display:flex;justify-content:space-between;align-items:center;padding:18px 0;border-top:1px solid #E7ECEA"><span style="font:500 24px Inter;color:#4F5B63">{lab}</span><span style="display:flex;gap:16px;align-items:center">{dd}<b style="font:700 36px \'Plus Jakarta Sans\';color:{NAVY}">{val}</b></span></div>'
    tg=f'<span class="tag {tag[1]}">{tag[0]}</span>' if tag else ""
    f=f'<div style="margin-top:16px;font-size:23px;line-height:34px;color:#33414A">{foot}</div>' if foot else ""
    return f'<div style="padding:30px 34px"><div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:10px"><span style="font:600 28px \'Plus Jakarta Sans\';color:{NAVY}">{title}</span>{tg}</div>{r}{f}</div>'
def step(txt, risk="Risco baixo"):
    return f'<div style="padding:30px 34px;display:flex;gap:22px;align-items:flex-start"><span style="flex:none;width:60px;height:60px;border-radius:16px;background:{LIME};display:flex;align-items:center;justify-content:center">{arrow(NAVY,30)}</span><div><div style="display:flex;gap:12px;align-items:center"><b style="font:600 26px Inter;color:{NAVY}">Próximo passo</b><span class="tag tg-ok">{risk}</span></div><div style="margin-top:10px;font-size:25px;line-height:37px;color:#33414A">{txt}</div></div></div>'
def ctab(dark): return f'<div class=pc style="left:72px;top:1080px"><span class=cta>Agende uma conversa {arrow(NAVY,28)}</span></div>'
SRC=lambda logos,name,what: f'<div style="display:flex;align-items:center;gap:20px;padding:20px 0;border-top:1px solid #E7ECEA"><span style="display:flex;gap:8px;width:110px">{logos}</span><b style="font:600 28px \'Plus Jakarta Sans\';color:{NAVY};width:130px">{name}</b><span style="font-size:24px;color:#4F5B63">{what}</span></div>'
ERP=f'<span style="height:34px;padding:0 10px;border-radius:8px;background:#EEF1EF;font:700 17px Inter;color:#4F5B63;display:flex;align-items:center">ERP</span>'
CHK=lambda t: f'<div style="display:flex;gap:16px;align-items:center;padding:16px 0;border-top:1px solid #E7ECEA;font:500 24px Inter;color:#33414A">{ok()}{t}</div>'

# ---------- 02/03 claro · carrossel CAC
N=5; B=lambda i: badges(False,"CAC",prog=(i,N))
f1=f'<div style="padding:40px 44px"><div class=k>A conta</div><div style="font:600 46px \'Plus Jakarta Sans\';color:{NAVY};margin-top:10px;letter-spacing:-.02em">CAC = custo comercial ÷ clientes novos</div><div style="display:flex;gap:14px;margin-top:28px;flex-wrap:wrap"><span class="tag tg-warn">Custo na mídia</span><span class="tag tg-warn">Oportunidade no CRM</span><span class="tag tg-warn">Cliente novo no ERP</span></div></div>'
pages.append(("01-0203-cac-1",frame(False,B(1),'CAC certo começa <span class=g>pela regra.</span>',pc(f1,72,640,936,z=1.3),'<p class=sub>Quase nunca o problema é a fórmula.</p>')))
f2='<div style="padding:24px 40px 12px">'+SRC(lg("meta",34)+lg("googleads",34),"Mídia","guarda o investimento")+SRC(lg("hubspot",34)+lg("salesforce",34),"CRM","guarda as oportunidades")+SRC(ERP,"ERP","guarda a venda faturada")+'</div>'
pages.append(("02-0203-cac-2",frame(False,B(2),'Cada parte da conta <span class=g>mora num sistema.</span>',pc(f2,72,560,936,z=1.3))))
f3=f'<div style="padding:30px 34px"><div style="display:flex;justify-content:space-between;align-items:center"><span style="font:600 30px \'Plus Jakarta Sans\';color:{NAVY}">Métrica oficial · CAC</span><span class="tag tg-lime">Versionada</span></div><div style="margin-top:14px">'+CHK("Custo comercial: mídia e time de vendas")+CHK("Cliente novo: primeira venda faturada")+CHK("Período: mês da primeira venda")+'</div></div>'
pages.append(("03-0203-cac-3",frame(False,B(3),'1. Escreva a regra <span class=g>antes da fórmula.</span>',pc(f3,72,560,936,z=1.3))))
card=lambda logos,t,s: f'<div class=ui style="padding:28px 30px;width:290px"><div style="display:flex;gap:8px">{logos}</div><div style="font:600 28px \'Plus Jakarta Sans\';color:{NAVY};margin-top:16px">{t}</div><div style="font-size:22px;color:#5F6B72;margin-top:6px">{s}</div></div>'
f4=f'<div class=pc style="left:72px;top:560px;display:flex;align-items:center;gap:16px;zoom:1.22">{card(lg("hubspot",34)+lg("salesforce",34),"Oportunidade ganha","no CRM")}<div style="display:grid;justify-items:center;gap:10px"><span class="tag tg-lime" style="height:44px;font-size:19px;white-space:nowrap">CNPJ ou e-mail</span>{arrow(NAVY,40)}</div>{card(ERP,"Venda faturada","no ERP")}</div><div class=pc style="left:72px;top:1040px"><span class="tag tg-ok" style="height:60px;font-size:26px;padding:0 20px">{ok(UP,24)} Mesmo cliente nos dois lados</span></div>'
pages.append(("04-0203-cac-4",frame(False,B(4),'2. Ligue as fontes <span class=g>pela mesma chave.</span>',f4)))
f5=f'<div style="padding:34px 38px;display:flex;justify-content:space-between;align-items:center"><div><div class=k>CAC</div><div style="font:600 34px \'Plus Jakarta Sans\';color:{NAVY};margin-top:6px">Atualizado hoje, 06:00</div></div><span class="tag tg-ok">{ok(UP,20)} Regra oficial</span></div>'
pages.append(("05-0203-cac-5",frame(False,B(5),'3. Atualize <span class=g>todo dia.</span>',pc(f5,72,620,936,z=1.3)+ctab(False),'<p class=sub>Não todo mês, numa planilha.</p>')))

# ---------- 03/03 escuro · foto + card (marketing do site)
k3=kpi("Lead × venda, pelo canal",[("CPL Meta","R$ 18","4%","down",False),("CPL Google","R$ 42","6%","up",True),("Custo por venda Meta","R$ 610","22%","up",True)],"O Google traz 40% dos leads e 58% das vendas.")
pages.append(("06-0303-mais-lead",frame(True,badges(True,"Marketing"),'Mais lead. <span class=g>Menos venda.</span>',pc(k3,120,640,888,z=1.2),'',photo="7693733",pos="center 30%",ptop=420)))

# ---------- 04/03 claro · carrossel CRM + ERP
N=4; B=lambda i: badges(False,"CRM + ERP",prog=(i,N))
q=f'<div class=pc style="left:72px;top:620px;display:flex;align-items:center;gap:16px;zoom:1.22">{card(lg("hubspot",34)+lg("salesforce",34),"Vendedor e origem","no CRM")}<span style="width:76px;height:76px;border-radius:50%;border:3px dashed #B9C4BE;display:flex;align-items:center;justify-content:center;font:700 36px Inter;color:#8A97A0">?</span>{card(ERP,"Receita faturada","no ERP")}</div>'
pages.append(("07-0403-crm-erp-1",frame(False,B(1),'CRM e ERP separados <span class=g>escondem a receita.</span>',q,'<p class=sub>Quanto cada vendedor, canal e cliente fatura?</p>')))
e1='<div style="padding:24px 40px 12px">'+SRC(lg("hubspot",34)+lg("salesforce",34),"CRM","vendedor, origem, etapa")+SRC(ERP,"ERP","nota, produto, valor")+SRC(lg("meta",34)+lg("googleads",34),"Mídia","campanha e investimento")+f'<div style="margin-top:8px;padding:18px 0;border-top:1px solid #E7ECEA;display:flex;gap:14px;align-items:center"><span class="tag tg-lime" style="height:46px;font-size:22px">Chave</span><span style="font:500 24px Inter;color:#33414A">CNPJ ou e-mail liga o cliente nos dois lados</span></div></div>'
pages.append(("08-0403-crm-erp-2",frame(False,B(2),'Etapa 1: <span class=g>fundação.</span>',pc(e1,72,480,936,z=1.25))))
e2=f'<div style="padding:30px 34px"><div style="display:flex;justify-content:space-between;align-items:center"><span style="font:600 30px \'Plus Jakarta Sans\';color:{NAVY}">Métricas oficiais</span><span class="tag tg-ok">Todo dia</span></div><div style="margin-top:14px">'+CHK("Receita faturada por vendedor")+CHK("Receita faturada por origem")+CHK("Ticket médio")+CHK("Recompra")+'</div></div>'
pages.append(("09-0403-crm-erp-3",frame(False,B(3),'Etapa 2: <span class=g>inteligência.</span>',pc(e2,72,480,936,z=1.3))))
nt=wa_notif("412 clientes que compravam todo mês não compram há mais de 60 dias. Juntos, valem R$ 96 mil por mês. <b>Próximo passo:</b> campanha de recompra para esse grupo.")
pages.append(("10-0403-crm-erp-4",frame(False,B(4),'Etapa 3: <span class=g>agentes de IA.</span>',pc(nt,72,560,936,cls="",z=1.4)+ctab(False),'')))

# ---------- 05/03 escuro · Claude lendo a métrica oficial
cl=claude("Qual campanha teve o menor custo por venda no mês?",[("4metrics","query_metric · Custo por venda v2")],"Pesquisa de marca no Google, pela métrica oficial “Custo por venda” v2. O mesmo número do painel.")
ais='<div class=pc style="left:72px;top:1130px;right:72px;display:flex;gap:14px;align-items:center">'+"".join(f'<span style="width:64px;height:64px;border-radius:16px;background:#fff;display:flex;align-items:center;justify-content:center">{lg(k,36)}</span>' for k in ("chatgpt","claude","gemini","copilot"))+'<span style="font:500 24px Inter;color:#9AA7B0;margin-left:8px"></span></div>'
pages.append(("11-0503-dados-ia",frame(True,badges(True,"Dados prontos para IA"),'Mesma métrica <span class=g>para pessoas e agentes.</span>',pc(cl,72,580,936,z=1.25)+ais,'')))

# ---------- 06/03 claro · bastidores com os fundadores
IMG="file:///home/claude/out/stock/v5/fundadores.jpg"
ph=f'<div style="position:absolute;left:72px;top:450px;width:600px;height:740px;border-radius:28px;background:url({IMG}) 46% 60%/auto 118% no-repeat"></div>'
quote=f'<div class=pc style="left:620px;top:820px;width:388px"><div style="background:{LIME};border-radius:28px;padding:36px 34px;font:600 34px/46px \'Plus Jakarta Sans\';color:{NAVY};letter-spacing:-.01em">Cada número com uma regra, um dono e um próximo passo.</div></div>'
pages.append(("12-0603-por-que",frame(False,badges(False,"Bastidores"),'Por que criamos <span class=g>um company brain.</span>',ph+quote,'')))

# ---------- 07/03 escuro · Já pensou? financeiro
N=4; B=lambda i: badges(True,"Já pensou?",prog=(i,N))
fl=f'<div style="padding:18px 34px 10px">'+"".join(f'<div style="display:flex;gap:18px;align-items:center;padding:20px 0;{"border-top:1px solid #E7ECEA" if i else ""}">{lg("excel",40)}<span style="font:500 26px Inter;color:#33414A">{n}</span><span style="margin-left:auto;font-size:21px;color:#8A97A0">{d}</span></div>' for i,(n,d) in enumerate((("fechamento_v1.xlsx","dia 2"),("fechamento_final.xlsx","dia 4"),("fechamento_final_v3.xlsx","dia 6"),("fechamento_agora_vai.xlsx","dia 8"))))+'</div>'
pages.append(("13-0703-ja-pensou-1",frame(True,B(1),'Já pensou fechar o mês <span class=g>sem planilha?</span>',pc(fl,72,560,936,z=1.3))))
cp=chat("Copilot","copilot","Qual canal tem a maior margem no trimestre?","Indicação, com 34%. A mídia paga fica em 27%, pela métrica oficial “Margem” v3.",[("4metrics","query_metric · Margem v3")])
pages.append(("14-0703-ja-pensou-2",frame(True,B(2),'Pergunte. <span class=g>Receba a margem.</span>',pc(cp,72,500,936,z=1.35))))
k7=kpi("Receita do mês",[("Previsto","R$ 2,4 mi","","",False),("Faturado","R$ 1,49 mi","","",False),("Pedidos ganhos sem faturar","46","","",True)],"62% do previsto já foi faturado, 8 p.p. abaixo do mês passado.")
pages.append(("15-0703-ja-pensou-3",frame(True,B(3),'Veja o que falta <span class=g>faturar.</span>',pc(k7,72,480,936,z=1.3))))
pages.append(("16-0703-ja-pensou-4",frame(True,B(4),'E o próximo passo, <span class=g>antes do fechamento.</span>',pc(step("Completar o cadastro dos 46 pedidos e criar um alerta para pedido ganho sem nota em 3 dias."),72,620,936,z=1.3)+ctab(True))))

# ---------- 08/03 claro · varejo, foto + card
k8=kpi("Lojas abaixo da meta",[("Meta atingida","78%","","",False),("Fluxo","","14%","down",True),("Ticket médio","R$ 186","9%","down",True)],"Em duas lojas, o fluxo caiu. Na outra, o ticket.")
#k8=k8.replace('<span style="font:500 24px Inter;color:#4F5B63">Fluxo</span><span style="display:flex;gap:16px;align-items:center">','<span style="font:500 24px Inter;color:#4F5B63">Fluxo</span><span style="display:flex;gap:16px;align-items:center"><b style="display:none">',1).replace('<b style="display:none"><b','<b',1)
pages.append(("17-0803-loja-meta",frame(False,badges(False,"Varejo"),'Qual loja está <span class=g>abaixo da meta?</span>',pc(k8,120,700,888,z=1.15),'',photo="36730435",pos="62% 30%",ptop=420)))
render(pages,OUT)
