# Reels de casos de uso (dados das páginas de casos de uso do site). Formatos aprovados pelo Gabriel em 15/12/2026.
import json, sys
from formatos import *

U = json.load(open("/home/claude/usecases.json"))
OUT = "/home/claude/out/reels-casos"
c = lambda area, i: U[area]["cases"][i]

R = {}

m = c("marketing", 0)
R["marketing"] = historia([
    ("cena", ("Segunda, 9h. A Carla, de marketing, olha o painel: o CPL do Meta está baixo.", desk(mon_kpi("CPL Meta", "R$ 18")))),
    ("cena", ("Mas as vendas não sobem.", desk(mon_kpi("Vendas do mês", "estáveis", NAVY, (40, 41, 40, 42, 41, 40), "#C9D2CD"), "think"))),
    ("pergunta", ("Qual canal traz o lead que vira venda?", desk(mon_chat()))),
    ("resposta", ("Qual canal traz o lead que vira venda?", "Google: 40% dos leads e 58% das vendas. Meta: lead mais barato, mas converte a metade.", m["kpis"])),
    ("fato", ("Por trás do número", "70% dos leads da campanha de cadastro não passam da primeira etapa.")),
    ("passo", ("Mover 15% da verba para a pesquisa de marca por 7 dias.", "médio")),
])

v = c("vendas", 0)
R["vendas"] = conversa(v["q"], v["a"], v["kpis"], "41 propostas estão sem contato há mais de 7 dias. 60% delas com o mesmo vendedor.",
                       "redistribuir as 41 e ligar para as 10 de maior valor até sexta.", "médio")

a = c("atendimento", 0)
R["atendimento"] = numero("R$ ", 210, " mil", "É a receita em risco em 27 clientes com chamado aberto e recompra prevista nos próximos 30 dias.",
                          ["11 desses chamados estão sem resposta há mais de 5 dias.", "Quem é atendido em até 24h recompra 1,6 vez mais."])

f = c("financeiro", 2)
R["financeiro"] = antes_depois("Fim do mês: a margem caiu, e ninguém sabe dizer por quê.",
                               "Os descontos acima de 10% somaram R$ 58 mil e tiraram 2,1 p.p. da margem.",
                               "40% desses descontos passaram do limite da política comercial sem aprovação registrada.",
                               f["next"], f["risk"])

co = c("corporativo", 0)
R["corporativo"] = historia([
    ("cena", ("Sexta, 18h. Três pessoas ainda montam o mesmo relatório, em planilhas diferentes.", desk(mon_kpi("Relatório semanal", "v7_final", NAVY, (20, 30, 25, 35, 28, 33), "#C9D2CD")))),
    ("cena", ("E os números não batem.", desk(mon_kpi("Receita", "3 versões", RED, (40, 52, 36, 48, 44, 50), "#F3B4AE"), "think"))),
    ("pergunta", ("Dá para receber o fechamento da semana sem ninguém montar relatório?", desk(mon_chat()))),
    ("resposta", ("Dá para receber o fechamento da semana sem ninguém montar relatório?", co["a"], co["kpis"])),
    ("passo", (co["next"], co["risk"])),
])

r = c("revops", 0)
R["revops"] = conversa(r["q"], r["a"], r["kpis"], r["behind"], "aplicar a regra oficial no formulário do e-book e revisar com vendas os 120 leads recusados.", r["risk"])

cs = c("customer-success", 0)
R["customer-success"] = numero("R$ ", 312, " mil", "É a receita anual de 14 contas que renovam em 60 dias com sinal de risco.",
                               ["Em 9 delas, o uso caiu depois que o responsável no cliente mudou."], cs["next"], cs["risk"])

ag = c("agencias-de-marketing", 1)
R["agencias"] = antes_depois("O cliente diz que a campanha não vende. A agência mostra cliques.",
                             "Em 2 clientes, o CRM parou de receber os leads da campanha há 3 semanas. As vendas deixaram de ser atribuídas.",
                             "3 clientes renovam em 60 dias com custo por venda acima da meta. Juntos, valem R$ 27 mil de fee por mês.",
                             ag["next"], ag["risk"])

if __name__ == "__main__":
    for k in sys.argv[1:] or list(R):
        out, T = render(k, R[k], OUT)
        print(k, f"{T:.1f}s", out)
