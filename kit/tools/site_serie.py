"""Série "O site, seção por seção" (owner 2026-12-21): 28 dias, 05/01 a 01/02/2027.
Cada dia desdobra uma seção do site com o print real do elemento (out/sitecaps, capturado do site publicado).
Fundo alterna por dia: dia ímpar escuro, dia par claro (04/01 foi claro). Título 104 px, peso 600, 2ª parte em verde.
"""
import sys, os, json
sys.path.insert(0, "/home/claude/social-media/kit/tools")
from festas_base import ff, SYM, WORD, NAVY, LIME, GTXT
from PIL import Image
from playwright.sync_api import sync_playwright

CAP = "/home/claude/out/sitecaps"
OUT = "/home/claude/social-media/posts/2027-01/serie-site"
CROP = "/home/claude/out/sitecaps/crops"
os.makedirs(OUT, exist_ok=True); os.makedirs(CROP, exist_ok=True)

def crop(name, box=None):
    """box in fractions (x0,y0,x1,y1); returns file path."""
    src = f"{CAP}/{name}.png"
    if not box: return src
    im = Image.open(src); w, h = im.size
    c = im.crop((int(box[0]*w), int(box[1]*h), int(box[2]*w), int(box[3]*h)))
    p = f"{CROP}/{name}_{'_'.join(str(int(b*100)) for b in box)}.png"; c.save(p); return p

def C(n): return f"{CAP}/{n}.png"

def areas_grid(idx):
    return [f"{CAP}/area_{i}.png" for i in idx]

# ---------------- conteúdo ----------------
# slide: dict(badge, t1, t2, lead, img(s), imgh)
DAYS = [
 ("2027-01-05", "ai-native", [
   dict(badge="AI-Native Revenue Intelligence", t1="Conhecimento da empresa", t2="vira ação que gera receita.", img=C("m_hero")),
   dict(t1="Para os seus agentes de IA", t2="ou para o seu time.", img=C("m_out"))],
  "Transforme o conhecimento da empresa em ações que geram receita.\n\nA IA da 4metrics procura sozinha e mostra:\n→ onde a sua receita trava\n→ onde ela pode crescer\n\nCom contexto, números oficiais e o próximo passo, para os seus agentes de IA executarem ou o seu time agir.\n\nA equipe da 4metrics conecta, modela e mantém. Sem time de dados. Primeiro insight em 14 dias.",
  "#revenueintelligence #inteligenciaartificial #dados #agentesdeia #4metrics"),
 ("2027-01-06", "tres-perguntas", [
   dict(badge="A Era da IA chegou", t1="Dashboard nunca foi", t2="a etapa final.", img=C("m_era1")),
   dict(t1="O chat com IA é rápido.", t2="Mas sem contexto.", img=C("m_era2")),
   dict(t1="O que fazer agora?", t2="A resposta vem com a ação.", img=C("m_era3"))],
  "Dashboard nunca foi a etapa final.\n\n→ Dashboard: o que aconteceu? Mostra o mês passado. A causa e a decisão ficam com você.\n→ Chat com IA: por que aconteceu? Responde rápido, mas sem o contexto do negócio e sem o número oficial.\n→ Com a 4metrics: o que fazer agora? A resposta vem com a ação. E a ação vai para o seu agente de IA executar ou o seu time agir.\n\nQual dessas perguntas a sua empresa responde hoje?",
  "#inteligenciaartificial #dashboard #dados #revenueintelligence #4metrics"),
 ("2027-01-07", "o-que-muda", [
   dict(badge="O que muda com a 4metrics", t1="Quatro mudanças.", t2="Uma direção: a ação.", img=C("m_sig")),
   dict(t1="Pergunta é", t2="o novo relatório.", img=C("m_sig2")),
   dict(t1="Agentes de IA", t2="executam.", img=C("m_sig4"))],
  "O que muda com a 4metrics:\n\n01 · Dashboard é meio, não fim. O valor está na decisão que vem depois.\n02 · Pergunta é o novo relatório. Você pergunta, a resposta chega. Sem fila, sem espera.\n03 · Número oficial é a base. Sem ele, cada área decide com o seu número.\n04 · Agentes de IA executam. A decisão vai direto para os agentes que agem nas suas ferramentas.\n\nQual dessas já acontece na sua empresa?",
  "#agentesdeia #inteligenciaartificial #dados #revenueintelligence #4metrics"),
 ("2027-01-08", "conhecimento-espalhado", [
   dict(badge="O problema", t1="Sua empresa tem o conhecimento.", t2="Ele está espalhado.", imgs=[C("m_prob1"),C("m_prob2")], gw=860),
   dict(t1="Quando a resposta chega,", t2="a oportunidade já passou.", imgs=[C("m_prob3"),C("m_prob4")], gw=860)],
  "Sua empresa tem o conhecimento. Ele está espalhado.\n\nAs metas ficam em uma planilha, as regras na cabeça de alguém e os números em cada sistema.\n\n→ Cada área com o seu número\n→ Time de dados virou fila\n→ Resposta que demora\n→ IA sem contexto\n\nSem juntar isso, nem o seu time nem a sua IA sabem em qual resposta confiar.",
  "#dados #gestao #inteligenciaartificial #revenueintelligence #4metrics"),
 ("2027-01-09", "ia-sem-contexto", [
   dict(badge="IA sem contexto", t1="A resposta sai rápida.", t2="E errada.", img=C("m_prob4"), img2=C("generic_ai"))],
  "O time já usa IA. Mas ela não conhece o contexto do negócio nem a fonte da verdade.\n\nCom a IA genérica (ChatGPT, Claude, Gemini, Copilot ou Grok sozinhos): resultado inconsistente, sem rastreio e com dados expostos.\n\nCom a 4metrics, a mesma IA consulta o número oficial, com a regra e o contexto da sua empresa.",
  "#chatgpt #claude #gemini #copilot #inteligenciaartificial #4metrics"),
 ("2027-01-10", "para-quem-e", [
   dict(badge="Para quem é", t1="Para cada área", t2="que decide receita.", imgs=areas_grid([0,1,2])),
   dict(t1="Do financeiro", t2="à diretoria.", imgs=areas_grid([3,4,5])),
   dict(t1="E para quem atende", t2="outras empresas.", imgs=areas_grid([6,7,8]))],
  "Para cada área que decide receita:\n\n→ Marketing: campanhas que vendem, não só leads\n→ Vendas: funil, propostas paradas e meta\n→ Atendimento: clientes em risco e recompra\n→ Financeiro: margem, desconto e faturamento\n→ Corporativo: o número oficial para a diretoria\n→ RevOps, Customer Success, agências de marketing e plataformas de IA\n\nVeja o caso da sua área em 4metrics.com.br/casos-de-uso.",
  "#marketing #vendas #financeiro #revops #customersuccess #4metrics"),
 ("2027-01-11", "diagnostico-14-dias", [
   dict(badge="Diagnóstico inicial", t1="3 oportunidades de receita", t2="em 14 dias.", img=C("m_diag"))],
  "Nossa proposta para começar: um diagnóstico de 14 dias que encontra 3 oportunidades de receita na sua empresa.\n\n01 · Na conversa: onde estão as oportunidades mais prováveis no seu negócio.\n02 · Em 14 dias: 3 oportunidades de receita, com o número, a causa e o próximo passo.\n03 · Se não encontrarmos 3, devolvemos o valor do diagnóstico.",
  "#diagnostico #receita #dados #revenueintelligence #4metrics"),
 ("2027-01-12", "como-funciona", [
   dict(badge="Como funciona", t1="Entre seus sistemas", t2="e quem executa.", img=C("m_how"))],
  "Como a 4metrics funciona:\n\n1. Conecta: CRM, ERP, mídias e planilhas.\n2. Modela: contexto do negócio e métricas oficiais.\n3. Governa: permissões, versões e registro de cada consulta.\n4. Encontra: a IA mostra gargalos e oportunidades de receita no negócio.\n\nOs Forward Data Engineers da 4metrics desenvolvem, implantam e mantêm. Você não precisa de time de dados.",
  "#engenhariadedados #inteligenciaartificial #dados #revenueintelligence #4metrics"),
 ("2027-01-13", "do-gargalo-a-acao", [
   dict(badge="Do gargalo à ação", t1="A IA encontra", t2="o gargalo e a oportunidade.", img=C("m_ns1")),
   dict(t1="E gera", t2="o próximo passo.", lead="Onde fazer, o objeto exato, o limite e o risco.", img=C("m_ns2"))],
  "Do gargalo ao próximo passo.\n\n1. A 4metrics encontra: todo dia, nos números oficiais da empresa, aparece o gargalo e a oportunidade.\n2. Gera o próximo passo: onde fazer, o objeto exato, o limite e o risco.\n\nExemplo: no HubSpot, redistribuir as 41 propostas paradas e ligar para as 10 de maior valor até sexta. Aplicar já.\n\nDepois, o seu agente de IA executa ou o seu time age.",
  "#agentesdeia #inteligenciaartificial #hubspot #revenueintelligence #4metrics"),
 ("2027-01-14", "tres-contextos", [
   dict(badge="Como funciona", t1="O que a IA precisa", t2="para acertar.", img=C("m_ctx1")),
   dict(t1="De onde vem", t2="cada número.", img=C("m_ctx2")),
   dict(t1="A métrica pronta.", t2="Nunca a tabela crua.", img=C("m_ctx3"))],
  "O que a IA precisa para acertar o número da sua empresa:\n\n→ Contexto do negócio: metas, sazonalidade, regras do negócio e o que cada área chama de venda.\n→ Contexto dos dados: de onde vem cada número e até que dia os dados estão atualizados.\n→ Camada semântica: as métricas oficiais com nome, fórmula e versão. A IA consulta a métrica pronta, nunca a tabela crua.\n\nUma regra, um número oficial e a mesma resposta no painel, no alerta e na sua IA.",
  "#camadasemantica #inteligenciaartificial #dados #revenueintelligence #4metrics"),
 ("2027-01-15", "numero-oficial", [
   dict(badge="Número oficial", t1="Número oficial", t2="é a base.", img=C("m_sig3"))],
  "Número oficial é a base. Sem ele, cada área decide com o seu número.\n\nNa 4metrics, cada métrica tem nome, fórmula, fonte e versão, verificada antes de publicar. Marketing, vendas e financeiro olham o mesmo número.\n\nE a IA do seu time também: ela consulta a métrica pronta, nunca a tabela crua.",
  "#metricas #dados #governancadedados #inteligenciaartificial #4metrics"),
 ("2027-01-16", "sem-time-de-dados", [
   dict(badge="Por que 4metrics", t1="Sem time de dados.", t2="Com a resposta.", img=C("m_porque"))],
  "Você não precisa de um time de dados. Você precisa da resposta.\n\nOs Forward Data Engineers da 4metrics organizam o conhecimento da empresa, conectam as fontes e mantêm as métricas oficiais, junto com o seu time.\n\n→ Primeiro insight em até 14 dias\n→ Revisão humana em toda entrega\n→ Manutenção contínua: quando o negócio muda, a regra muda com nova versão",
  "#dados #engenhariadedados #forwarddataengineer #revenueintelligence #4metrics"),
 ("2027-01-17", "consultoria-plataforma", [
   dict(badge="Por que 4metrics", t1="Quem faz o trabalho", t2="faz a diferença.", imgs=[C("m_cmp1"),C("m_cmp2"),C("m_cmp3")], gw=820)],
  "Três jeitos de ter os números da empresa:\n\n→ Consultoria de BI: você contrata um projeto e recebe um dashboard no fim. Primeira resposta em semanas a meses.\n→ Plataforma de dados: o seu time monta, com ferramentas para montar. Depende do seu time.\n→ 4metrics: a 4metrics faz, sempre. Você recebe a resposta com o próximo passo, todo dia. Até 14 dias.",
  "#bi #dados #plataformadedados #revenueintelligence #4metrics"),
 ("2027-01-18", "dois-caminhos", [
   dict(badge="Como a 4metrics entra", t1="Dois caminhos.", t2="A mesma entrega.", imgs=[C("m_cam1"),C("m_cam2")], gw=760),
   dict(t1="O onboarding", t2="já entrega tudo.", img=C("m_onb"))],
  "Dois caminhos. A mesma entrega.\n\n→ 4metrics Hosted: na infraestrutura da 4metrics, pronto para usar. Hospedagem e implementação incluídas, zero custo de infraestrutura, nenhum time técnico necessário.\n→ Bring your own cloud: na conta cloud da sua organização. Os dados ficam no seu ambiente, com a mesma plataforma e a mesma entrega.\n\nNos dois, o onboarding entrega o contexto do negócio, as fontes e métricas oficiais e a conexão MCP pronta.",
  "#cloud #dados #mcp #revenueintelligence #4metrics"),
 ("2027-01-19", "quatro-saidas", [
   dict(badge="AI-Native Revenue Intelligence", t1="Visualize. Pergunte.", t2="Automatize. Execute.", img=C("m_out"))],
  "Quatro formas de usar a 4metrics:\n\n→ Visualize: peça o gráfico. Ele já vem com as métricas oficiais.\n→ Pergunte: receba o número, o porquê e o próximo passo.\n→ Automatize: a leitura do dia chega às 8h, no WhatsApp, no e-mail ou no Slack.\n→ Execute: os seus agentes de IA executam via MCP, com a sua aprovação. Ou o seu time age.",
  "#inteligenciaartificial #mcp #dados #revenueintelligence #4metrics"),
 ("2027-01-20", "pergunte", [
   dict(badge="Pergunte", t1="Pergunte.", t2="Receba o próximo passo.", img=C("ask"))],
  "Pergunte. Receba o próximo passo.\n\n\"Qual canal traz o lead que vira venda?\"\n\nA IA da 4metrics consulta as suas fontes e responde com os números oficiais, o porquê e o próximo passo:\n→ O Google Ads traz 40% dos leads e 58% das vendas.\n→ Por quê: 70% dos leads da campanha de cadastro do Meta não passam da primeira etapa.\n→ Próximo passo: mover 15% da verba para a pesquisa de marca no Google Ads por 7 dias e medir o custo por venda. Testar antes.",
  "#googleads #metaads #marketing #inteligenciaartificial #4metrics"),
 ("2027-01-21", "a-ia-procura-sozinha", [
   dict(badge="A IA procura sozinha", t1="Onde a receita trava.", t2="E onde pode crescer.", img=C("spot"))],
  "Onde a receita trava. E onde ela pode crescer.\n\nTodos os dias, a IA da 4metrics cruza o conhecimento da empresa com os números oficiais e mostra gargalos e oportunidades de receita, com o próximo passo.\n\nExemplo de gargalo: a conversão de proposta para venda caiu de 34% para 21%. 41 propostas estão sem contato há mais de 7 dias.\nPróximo passo: no HubSpot, redistribuir as 41 propostas e ligar para as 10 de maior valor até sexta.",
  "#hubspot #vendas #crm #inteligenciaartificial #4metrics"),
 ("2027-01-22", "visualize", [
   dict(badge="Visualize", t1="Peça o gráfico.", t2="Com o número oficial.", img=C("visualize"))],
  "Menos relatório. Mais próximos passos executados.\n\nVisualize: peça o gráfico em uma frase. Ele já vem com as métricas oficiais da sua empresa, com a regra e a fonte.\n\nSem montar painel. Sem esperar a fila do time de dados.",
  "#dashboard #dados #visualizacaodedados #inteligenciaartificial #4metrics"),
 ("2027-01-23", "automatize", [
   dict(badge="Automatize", t1="A leitura do dia", t2="chega às 8h.", img=C("automatize"))],
  "Automatize: a leitura do dia chega às 8h, no WhatsApp, no e-mail ou no Slack.\n\nNão é um relatório. É o que mudou, por quê e o próximo passo, todo dia, com as métricas oficiais.",
  "#whatsapp #slack #automacao #inteligenciaartificial #4metrics"),
 ("2027-01-24", "na-sua-ia", [
   dict(badge="Execute · via MCP", t1="Na sua IA.", t2="Com a sua aprovação.", img=C("nasuaia"))],
  "Na sua IA, com os números oficiais. Executado com a sua aprovação.\n\nOs seus agentes de IA (ChatGPT, Claude, Gemini, Copilot) consultam a 4metrics e executam o próximo passo nas suas ferramentas, depois do seu ok. Ou o seu time age.\n\nNo onboarding, a conexão MCP já vem pronta.",
  "#mcp #chatgpt #claude #agentesdeia #4metrics"),
 ("2027-01-25", "o-que-acontece-depois", [
   dict(badge="O que acontece depois", t1="A diferença é o que acontece", t2="depois.", img=C("m_ns3")),],
  "A diferença é o que acontece depois.\n\nA IA não espera a pergunta. Ela procura onde a receita trava e onde pode crescer, e entrega o próximo passo de cada um:\n1. A 4metrics encontra o gargalo ou a oportunidade.\n2. Gera o próximo passo: onde fazer, o objeto exato, o limite e o risco.\n3. Quem executa? Um agente de IA, na ferramenta certa, com a sua aprovação. Ou o seu time.\n\nDepois, o placar mede o efeito no número oficial.",
  "#agentesdeia #inteligenciaartificial #gestao #revenueintelligence #4metrics"),
 ("2027-01-26", "sem-e-com", [
   dict(badge="Sem e com a 4metrics", t1="Quanto vendemos", t2="este mês?", img=C("m_sc1")),
   dict(t1="E quando", t2="ninguém pergunta?", img=C("m_sc2"))],
  "As mesmas perguntas, sem e com a 4metrics.\n\n\"Quanto vendemos este mês?\"\nSem: três números (planilha, Power BI e relatório). A reunião discute qual está certo.\nCom: um número oficial, com a regra verificada.\n\n\"E quando ninguém pergunta?\"\nSem: o gargalo aparece no fechamento do mês.\nCom: a IA procura sozinha e avisa na hora, com o próximo passo.",
  "#dados #gestao #bi #revenueintelligence #4metrics"),
 ("2027-01-27", "caso-marketing", [
   dict(badge="Casos de uso · Marketing", t1="Lead barato", t2="que não vira venda.", img=C("m_uc_marketing_t")),
   dict(t1="Onde ela", t2="pode crescer.", img=C("m_uc_marketing_c"))],
  "Caso de uso: Marketing.\n\nA 4metrics liga mídia, CRM e faturamento. A IA separa o lead que não vira venda da campanha que traz receita.\n\nOnde a receita trava: o CPL subiu 18%. Próximo passo: voltar o criativo anterior no remarketing e comparar em 5 dias.\nOnde ela pode crescer: o Google Ads traz 40% dos leads e 58% das vendas. Próximo passo: mover 15% da verba por 7 dias e medir o custo por venda.\n\nVeja o caso completo em 4metrics.com.br/casos-de-uso/marketing.",
  "#marketingdigital #googleads #metaads #cpl #4metrics"),
 ("2027-01-28", "caso-vendas", [
   dict(badge="Casos de uso · Vendas", t1="Onde o funil", t2="travou.", img=C("m_uc_vendas_t")),
   dict(t1="Onde ela", t2="pode crescer.", img=C("m_uc_vendas_c"))],
  "Caso de uso: Vendas.\n\nA 4metrics lê o CRM todos os dias e aponta onde o funil travou, antes de a meta escapar.\n\nVeja os dois lados da resposta, com o número oficial e o próximo passo, em 4metrics.com.br/casos-de-uso/vendas.",
  "#vendas #crm #funildevendas #gestaocomercial #4metrics"),
 ("2027-01-29", "caso-customer-success", [
   dict(badge="Casos de uso · Customer Success", t1="Quem vai cancelar", t2="antes da renovação.", img=C("m_uc_customer-success_t")),
   dict(t1="E quem está pronto", t2="para crescer.", img=C("m_uc_customer-success_c"))],
  "Caso de uso: Customer Success.\n\nSaiba quem vai cancelar antes da renovação. E quem está pronto para crescer.\n\nA 4metrics cruza uso, chamados e contrato, e mostra as contas em risco e as contas prontas para um plano maior, com o próximo passo.\n\nVeja em 4metrics.com.br/casos-de-uso/customer-success.",
  "#customersuccess #churn #saas #receitarecorrente #4metrics"),
 ("2027-01-30", "caso-financeiro", [
   dict(badge="Casos de uso · Financeiro", t1="Para onde foi", t2="a margem.", img=C("m_uc_financeiro_t")),
   dict(t1="Onde ela", t2="pode crescer.", img=C("m_uc_financeiro_c"))],
  "Caso de uso: Financeiro.\n\nFeche o mês sabendo para onde foi a margem. A 4metrics junta ERP, CRM e mídia com a mesma regra de margem e mostra qual desconto e qual canal mexeram no resultado.\n\nVeja em 4metrics.com.br/casos-de-uso/financeiro.",
  "#financeiro #margem #erp #controladoria #4metrics"),
 ("2027-01-31", "seguranca", [
   dict(badge="Segurança e governança", t1="Cada um vê", t2="só o que pode.", img=C("m_sec1")),
   dict(t1="Sua IA entra", t2="só com aprovação.", img=C("m_sec2")),
   dict(t1="Tudo fica", t2="registrado.", img=C("m_sec3"))],
  "Seus dados sob controle. Do conector ao passo executado.\n\n→ Cada um vê só o que pode: papéis e grupos de acesso valem para painéis, chat e MCP.\n→ Sua IA entra só com aprovação: por padrão, ela só lê, e os dados não treinam IA.\n→ Tudo fica registrado: mudanças de acesso e consultas da IA ficam em log, com usuário e horário.\n\nLGPD, DPA público, criptografia, MFA e dados no Brasil. Veja em 4metrics.com.br/seguranca.",
  "#lgpd #segurancadedados #governanca #inteligenciaartificial #4metrics"),
 ("2027-02-01", "comece-pelo-diagnostico", [
   dict(badge="Diagnóstico inicial", t1="Fevereiro começa.", t2="Comece pelo diagnóstico.", img=crop("diagnostic",(0.0,0.0,0.53,1.0)))],
  "Fevereiro começa. Que tal começar pelo diagnóstico?\n\nUma conversa de 30 minutos para ver onde estão as oportunidades no seu negócio. Sem custo e sem compromisso.\n\nEm 14 dias, a 4metrics entrega 3 oportunidades de receita, com o número, a causa e o próximo passo. Se não encontrarmos 3, devolvemos o valor do diagnóstico.",
  "#diagnostico #receita #dados #revenueintelligence #4metrics"),
]

CTA_LI = "Agende uma conversa: 4metrics.com.br/agendar"
CTA_IG = "Agende uma conversa: link na bio."

def badge(txt, dark):
    if dark:
        return f'<span class="bdg" style="border:1.5px solid rgba(255,255,255,.35);color:#fff">{SYM(24,dots="#FFFFFF",accent=LIME)}<span>{txt}</span></span>'
    return f'<span class="bdg" style="background:{NAVY};color:#fff">{SYM(24,dots="#FFFFFF",accent=LIME)}<span>{txt}</span></span>'

def logo(dark):
    ink = "#FFFFFF" if dark else NAVY
    return f'<span style="display:inline-flex;align-items:center;gap:12px">{SYM(38,dots=ink,accent=LIME)}{WORD(30,ink,LIME)}</span>'

CSS = ff + f"""*{{box-sizing:border-box}} body{{margin:0;background:#777}}
.s{{position:relative;overflow:hidden;font-family:'Inter';display:flex;flex-direction:column;align-items:flex-start}}
.fe{{width:1080px;height:1350px;padding:72px 72px 130px;gap:30px}}
.st{{width:1080px;height:1920px;padding:240px 72px 300px;gap:40px}}
.d{{background:radial-gradient(rgba(255,255,255,.08) 1px,transparent 1.2px) 0 0/22px 22px,radial-gradient(1000px 800px at 85% 105%,rgba(146,197,73,.30),transparent 60%),{NAVY};color:#fff}}
.l{{background:radial-gradient(rgba(5,19,28,.07) 1px,transparent 1.2px) 0 0/22px 22px,radial-gradient(900px 700px at 100% 0%,rgba(146,197,73,.30),transparent 62%),#fff;color:{NAVY}}}
h1{{margin:0;font-family:'Plus Jakarta Sans';font-weight:600;letter-spacing:-0.04em;word-spacing:0.04em;font-size:104px;line-height:108px}}
.d h1 .g{{color:{LIME}}} .l h1 .g{{color:{GTXT}}}
.lead{{margin:0;font-size:34px;line-height:46px}} .d .lead{{color:#9AA7B0}} .l .lead{{color:#4F5B63}}
.bdg{{display:inline-flex;align-items:center;gap:12px;height:56px;padding:0 24px;border-radius:12px;font-size:24px;font-weight:600}}
.img{{align-self:center;flex:1;min-height:0;display:flex;flex-direction:column;gap:18px;align-items:center;justify-content:center;width:100%}}
.img img.m{{max-width:936px;min-height:0;max-height:100%;flex:0 1 auto;object-fit:contain;border-radius:22px}}
.l .img img.m{{box-shadow:0 24px 60px rgba(5,19,28,.16),0 0 0 1px rgba(5,19,28,.06)}}
.d .img img.m{{box-shadow:0 0 0 2px rgba(146,197,73,.55),0 30px 80px rgba(0,0,0,.45),0 0 60px rgba(146,197,73,.22)}}
.grid3{{display:flex;flex-direction:column;gap:22px;width:100%;align-items:center}} .grid3 img{{min-height:0;flex:0 1 auto;object-fit:contain;max-width:100%}}
.grid3 img{{width:560px;border-radius:20px}}
.l .grid3 img{{box-shadow:0 16px 40px rgba(5,19,28,.12)}} .d .grid3 img{{box-shadow:0 0 0 2px rgba(146,197,73,.5)}}
.foot{{position:absolute;left:72px;bottom:56px;display:flex;align-items:center}}
.st .foot{{bottom:150px}}
.dots{{position:absolute;right:72px;bottom:66px;display:flex;gap:8px}} .dots i{{width:36px;height:6px;border-radius:9px}}
"""

def slide_html(sd, dark, kind, i, n):
    cls = f"s {kind} {'d' if dark else 'l'}"
    h = []
    if sd.get("badge"): h.append(badge(sd["badge"], dark))
    h.append(f'<h1>{sd["t1"]} <span class="g">{sd["t2"]}</span></h1>')
    if sd.get("lead"): h.append(f'<p class="lead">{sd["lead"]}</p>')
    if sd.get("img"):
        extra = f'<img class="m" src="file://{sd["img2"]}" style="flex:none;width:100%;max-height:none;border-radius:12px">' if sd.get("img2") else ""
        h.append(f'<div class="img"><img class="m" src="file://{sd["img"]}">{extra}</div>')
    if sd.get("imgs"):
        gw = sd.get("gw", 560)
        h.append('<div class="img grid3">' + "".join(f'<img style="width:{gw}px" src="file://{p}">' for p in sd["imgs"]) + '</div>')
    h.append(f'<div class="foot">{logo(dark)}</div>')
    return f'<div class="{cls}">' + "".join(h) + '</div>'

def render(only=None):
    meta = []
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1080, "height": 1920})
        for date, slug, slides, cap, tags in DAYS:
            if only and date not in only: continue
            day = int(date[-2:]); dark = (day % 2 == 1) if date.startswith("2027-01") else False
            files = []
            for i, sd in enumerate(slides):
                open("/tmp/ss.html","w").write(f"<html><head><meta charset='utf-8'><style>{CSS}</style></head><body>{slide_html(sd, dark, 'fe', i, len(slides))}</body></html>"); pg.goto("file:///tmp/ss.html"); pg.evaluate("document.fonts.ready")
                pg.wait_for_timeout(250)
                f = f"{OUT}/{date}-{slug}-{i+1:02d}.png"; pg.locator(".s").screenshot(path=f); files.append(f)
            open("/tmp/ss.html","w").write(f"<html><head><meta charset='utf-8'><style>{CSS}</style></head><body>{slide_html(slides[0], dark, 'st', 0, 1)}</body></html>"); pg.goto("file:///tmp/ss.html"); pg.evaluate("document.fonts.ready")
            pg.wait_for_timeout(250)
            st = f"{OUT}/{date}-{slug}-story.png"; pg.locator(".s").screenshot(path=st)
            meta.append(dict(date=date, slug=slug, dark=dark, files=files, story=st,
                             li=f"{cap}\n\n{CTA_LI}\n\n{tags}", ig=f"{cap}\n\n{CTA_IG}\n\n{tags}"))
            print("ok", date, slug, len(files))
        b.close()
    old = {}
    mp = f"{OUT}/meta.json"
    if os.path.exists(mp): old = {m["date"]: m for m in json.load(open(mp))}
    for m in meta: old[m["date"]] = m
    json.dump(sorted(old.values(), key=lambda m: m["date"]), open(mp, "w"), ensure_ascii=False, indent=1)

if __name__ == "__main__":
    render(sys.argv[1:] or None)
