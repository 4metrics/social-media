// Vitrine (2026-11-28): telas da plataforma de hoje com uma empresa fictícia, para o conteúdo da 4metrics.
import { installMock, MockDb } from './mockApi';

export const WS = { id: 'w1', name: 'Atlas Distribuidora', slug: 'atlas', organization_id: 'o1' };
export const USER = { id: 'u1', aud: 'authenticated', role: 'authenticated', email: 'marina@atlasdistribuidora.com.br', app_metadata: { provider: 'email' }, user_metadata: { full_name: 'Marina Costa' }, factors: [], created_at: '2025-01-01T00:00:00Z' };
const days = Array.from({ length: 27 }, (_, i) => `2026-11-${String(i + 1).padStart(2, '0')}`);
const wave = (i: number, base: number, amp: number) => Math.round(base * (1 + amp * Math.sin(i / 2.2) + (i % 7 === 0 || i % 7 === 6 ? -0.45 : 0) + i * 0.004));
const receitaDia = days.map((d, i) => ({ date: d, receita_liquida: wave(i, 186000, 0.12) }));
const scale = 4820000 / receitaDia.reduce((s, r) => s + r.receita_liquida, 0);
receitaDia.forEach((r) => (r.receita_liquida = Math.round(r.receita_liquida * scale)));
const pedidosDia = receitaDia.map((r) => ({ date: r.date, pedidos: Math.round(r.receita_liquida / 1500) }));
const spark = (field: string, base: number, amp: number) => days.map((d, i) => ({ date: d, [field]: field === 'margem_bruta' ? +(base + 0.004 - i * 0.00045 + 0.0012 * Math.sin(i / 2)).toFixed(4)
  : field === 'cac' ? Math.round(base * (1.12 - i * 0.008 + 0.03 * Math.sin(i / 2.5))) : +(base * (0.9 + i * 0.008 + amp * 0.35 * Math.sin(i / 2.5))).toFixed(2) }));
const DESC: Record<string, string> = {
  receita: 'Valor das notas faturadas no ERP, menos devoluções e impostos. Pedidos cancelados não entram.',
  margem: 'Receita líquida menos o custo dos produtos vendidos, sobre a receita líquida.',
  cac: 'Investimento em mídia e prospecção dividido pelos clientes com o primeiro pedido no período.',
};
const FONTES: Record<string, string[]> = { receita: ['erp.notas_fiscais', 'erp.devolucoes'], margem: ['erp.notas_fiscais', 'erp.custos'], cac: ['midia.investimento', 'crm.clientes'] };
const CALC: Record<string, Record<string, string>> = {
  receita: { receita_liquida: 'soma de valor faturado − soma de devoluções − soma de impostos' },
  margem: { margem_bruta: '(receita líquida − custo dos produtos) ÷ receita líquida' },
  cac: { cac: 'soma de investimento ÷ contagem de clientes novos' },
};
const kpi = (slug: string, title: string, field: string, fmt: string, good: string, now: number, mom: number, yoy: number, x: number, sp: { base: number; amp: number }) => ({
  slug, title, status: 'verificado', version: 3, verified_at: '2026-11-10T12:00:00Z', w: 1, no_period: false,
  description: DESC[slug] ?? null, fontes_nomes: FONTES[slug] ?? [], calculo: CALC[slug] ?? {},
  chart: { type: 'kpi', y: [field], formats: { [field]: fmt }, labels: { [field]: title }, good, compare: ['mom', 'yoy'], sparkline: true, refs: {} },
  columns: [field], rows: [{ [field]: now }],
  comparisons: [
    { kind: 'mom', label: 'mês anterior', inicio: '2026-10-01', fim: '2026-10-27', rows: [{ [field]: mom }] },
    { kind: 'yoy', label: 'ano anterior', inicio: '2025-11-01', fim: '2025-11-27', rows: [{ [field]: yoy }] },
  ],
  serie: { rows: spark(field, sp.base, sp.amp) },
  grid: { x, y: 0, w: 2, h: 5 },
});
export const REG = [
  { regiao: 'Sul', receita_liquida: 1920000, pedidos: 1240, ticket_medio: 1548.39, margem_bruta: 0.251, novos_clientes: 71 },
  { regiao: 'Sudeste', receita_liquida: 1640000, pedidos: 1105, ticket_medio: 1484.16, margem_bruta: 0.228, novos_clientes: 64 },
  { regiao: 'Centro-Oeste', receita_liquida: 710000, pedidos: 486, ticket_medio: 1460.91, margem_bruta: 0.24, novos_clientes: 29 },
  { regiao: 'Nordeste', receita_liquida: 550000, pedidos: 383, ticket_medio: 1436.03, margem_bruta: 0.189, novos_clientes: 22 },
];
const w = (o: Record<string, unknown>) => ({ status: 'verificado', version: 2, verified_at: '2026-11-10T12:00:00Z', no_period: false, description: null, fontes_nomes: [], calculo: [], comparisons: [], serie: null, ...o });
export const WIDGETS = [
  kpi('receita', 'Receita líquida', 'receita_liquida', 'brl', 'up', 4820000, 4510000, 4100000, 0, { base: 180000, amp: 0.12 }),
  kpi('pedidos', 'Pedidos', 'pedidos', 'int', 'up', 3214, 3060, 2890, 2, { base: 120, amp: 0.12 }),
  kpi('ticket', 'Ticket médio', 'ticket_medio', 'brl', 'up', 1499.69, 1473.86, 1418.69, 4, { base: 1500, amp: 0.03 }),
  kpi('margem', 'Margem bruta', 'margem_bruta', 'pct', 'up', 0.234, 0.246, 0.241, 6, { base: 0.236, amp: 0.006 }),
  kpi('novos', 'Clientes novos', 'novos_clientes', 'int', 'up', 186, 151, 139, 8, { base: 7, amp: 0.3 }),
  kpi('cac', 'CAC', 'cac', 'brl', 'down', 312, 358, 341, 10, { base: 312, amp: 0.08 }),
  w({ slug: 'receita_dia', title: 'Receita e pedidos · Dia', w: 3, grid: { x: 0, y: 5, w: 8, h: 9 },
    chart: { type: 'combo', x: 'date', y: ['receita_liquida', 'pedidos'], kinds: { receita_liquida: 'bar', pedidos: 'line' }, formats: { receita_liquida: 'brl', pedidos: 'int' }, labels: { receita_liquida: 'Receita líquida', pedidos: 'Pedidos' }, good: 'up', refs: {} },
    columns: ['date', 'receita_liquida', 'pedidos'], rows: receitaDia.map((r, i) => ({ ...r, pedidos: pedidosDia[i].pedidos })) }),
  w({ slug: 'canal', title: 'Receita · Canal', w: 1, grid: { x: 8, y: 5, w: 4, h: 9 },
    chart: { type: 'rosca', x: 'canal', y: ['receita_liquida'], formats: { receita_liquida: 'brl' }, labels: { receita_liquida: 'Receita líquida' }, good: 'neutral', refs: {} },
    columns: ['canal', 'receita_liquida'], rows: [{ canal: 'Representantes', receita_liquida: 2610000 }, { canal: 'Portal B2B', receita_liquida: 1380000 }, { canal: 'Televendas', receita_liquida: 830000 }] }),
  w({ slug: 'margem_regiao', title: 'Margem bruta · Região', w: 2, grid: { x: 0, y: 14, w: 6, h: 9 },
    chart: { type: 'barra', x: 'regiao', y: ['margem_bruta'], formats: { margem_bruta: 'pct' }, labels: { margem_bruta: 'Margem bruta', regiao: 'Região' }, good: 'up', order: 'valor_desc', refs: {} },
    columns: ['regiao', 'margem_bruta'], rows: REG.map((r) => ({ regiao: r.regiao, margem_bruta: r.margem_bruta })) }),
  w({ slug: 'novos_regiao', title: 'Clientes novos · Região', w: 2, grid: { x: 6, y: 14, w: 6, h: 9 },
    chart: { type: 'barra', x: 'regiao', y: ['novos_clientes'], formats: { novos_clientes: 'int' }, labels: { novos_clientes: 'Clientes novos', regiao: 'Região' }, good: 'up', order: 'valor_desc', refs: { media: true } },
    columns: ['regiao', 'novos_clientes'], rows: REG.map((r) => ({ regiao: r.regiao, novos_clientes: r.novos_clientes })) }),
  w({ slug: 'regioes', title: 'Desempenho · Região', w: 4, grid: { x: 0, y: 23, w: 12, h: 7 },
    chart: { type: 'tabela', y: ['regiao', 'receita_liquida', 'pedidos', 'ticket_medio', 'margem_bruta', 'novos_clientes'], formats: { receita_liquida: 'brl', pedidos: 'int', ticket_medio: 'brl', margem_bruta: 'pct', novos_clientes: 'int' }, labels: { regiao: 'Região', receita_liquida: 'Receita líquida', pedidos: 'Pedidos', ticket_medio: 'Ticket médio', margem_bruta: 'Margem bruta', novos_clientes: 'Clientes novos' }, calor: true, ajuste: true, total: true, totais: { ticket_medio: 'razao:receita_liquida/pedidos', margem_bruta: 'nenhum' }, good: 'neutral', refs: {} },
    columns: ['regiao', 'receita_liquida', 'pedidos', 'ticket_medio', 'margem_bruta', 'novos_clientes'], rows: REG }),
];
const LAYOUT = WIDGETS.map((x) => ({ widget: x.slug, w: x.w, grid: x.grid, links: {} }));
const FILTERS = [{ key: 'periodo', type: 'periodo', label: 'Período', padrao: 'mes' }, { key: 'regiao', type: 'lista', label: 'Região' }, { key: 'canal', type: 'lista', label: 'Canal' }];
export const LEITURA = {
  scope: 's', at: '2026-11-28T09:20:00Z', deep: null, deep_at: null,
  reading: {
    mudou: 'A receita líquida chegou a R$ 4,82 mi de 1 a 27/11, 6,9% acima do mesmo período de outubro, mas a margem bruta caiu de 24,6% para 23,4%.',
    porque: 'O Nordeste puxou a margem para baixo: 18,9%, 4,5 pontos abaixo da média, com descontos maiores nos pedidos do Portal B2B.',
    acao: 'No ERP, limite a 8% o desconto do Portal B2B nos pedidos do Nordeste acima de R$ 5 mil e confira a margem da região em 7 dias.',
    semana: 'Nesta semana: segue em atenção a margem do Nordeste (há 4 dias); resolvido: ritmo de pedidos do Sudeste; 2 pontos novos hoje.',
    periodo: '01/11/2026 a 27/11/2026',
  },
  pills: [
    { title: 'Margem do Nordeste em 18,9%, a menor das regiões', body: 'A região faturou R$ 550 mil com margem 4,5 pontos abaixo da média de 23,4%.', porque: 'Os pedidos do Portal B2B no Nordeste saíram com desconto acima da tabela.', acao: 'No ERP, limite a 8% o desconto do Portal B2B no Nordeste e confira a margem em 7 dias.', severity: 'warning', suggested_question: 'Quais clientes do Nordeste tiveram mais desconto em novembro?', widget: 'margem_regiao', fp: 'margem|nordeste|atencao', ms: 'painel:p1:*', dias: 4, novo: false },
    { title: 'Clientes novos sobem 23,2% e chegam a 186', body: 'Foram 186 clientes novos de 1 a 27/11, contra 151 no mesmo período de outubro.', porque: 'O Sul trouxe 71 clientes novos, o maior volume entre as regiões.', acao: 'No CRM, crie a cadência de segunda compra para os 186 clientes novos em até 15 dias após o primeiro pedido.', severity: 'info', suggested_question: 'Quais clientes novos ainda não fizeram a segunda compra?', widget: 'novos', fp: 'novos|sul|positivo', ms: 'painel:p1:*', dias: 1, novo: true },
    { title: 'Sudeste voltou ao ritmo e soma R$ 1,64 mi', body: 'A região fechou o período com 1.105 pedidos e ticket médio de R$ 1.484,16.', porque: 'Os pedidos de Televendas voltaram ao volume do início do mês.', acao: 'Mantenha a escala de Televendas do Sudeste até o fim do mês e compare os pedidos semana a semana.', severity: 'info', suggested_question: null, widget: 'regioes', fp: 'regioes|sudeste|positivo', ms: 'painel:p1:*', dias: 1, novo: true, fechou: true },
    { title: 'Portal B2B concentra 28,6% da receita', body: 'O canal somou R$ 1,38 mi, atrás só dos Representantes (R$ 2,61 mi).', porque: 'O canal cresce, mas é onde estão os maiores descontos do mês.', acao: 'No Portal B2B, aplique a regra de desconto por faixa de pedido antes da próxima campanha.', severity: 'warning', suggested_question: 'Como o desconto médio do Portal B2B mudou por semana?', widget: 'canal', fp: 'canal|portal b2b|atencao', ms: 'painel:p1:*', dias: 1, novo: true },
  ],
};

export function db() {
  const d = new MockDb(USER);
  d.tables = {
    workspace_members: [{ user_id: 'u1', workspace_id: 'w1', role: 'admin', workspaces: WS }],
    workspaces: [{ ...WS, metabase_enabled: false, widgets_enabled: true, home_kpis: [], home_layout: null, home_period: null, access_rls: false }],
    profiles: [{ id: 'u1', email: USER.email, full_name: 'Marina Costa', first_name: 'Marina', last_name: 'Costa', avatar_url: null }],
    user_roles: [], report_favorites: [],
    bi_paineis: [{ id: 'p1', slug: 'visao-comercial', title: 'Visão comercial', workspace_id: 'w1', layout: LAYOUT, filters: FILTERS, description: null, updated_at: '2026-11-20T12:00:00Z', created_by: 'u1' }],
    bi_widgets: WIDGETS.map((x) => ({ slug: x.slug, status: 'verificado', workspace_id: 'w1', title: x.title, chart: x.chart })),
    bi_painel_user_views: [], user_favorites: [], workspace_folders: [], smartbooks: [],
    workspace_settings: [{ workspace_id: 'w1', logo_url: null, logo_shape: null }],
    workspace_executive_digests: [], workspace_insights: [], bi_painel_readings: [], reports: [], notify_rules: [],
  };
  d.rpc = {
    am_i_4metrics_staff: () => false, is_4metrics_staff: () => false, rate_limit_take: () => true,
    my_mfa_policy: () => ({ required_from: null, reason: null, notice_days: 30 }),
    get_account_limits: () => ({ plan: 'pro' }), home_painel_highlights: () => [], my_access: () => ({ restrito: false, hash: '*' }),
    my_sessions: () => [], ai_paused: () => false,
  };
  d.fn['widget-run'] = (body) => {
    if (body.action === 'options') return { options: { regiao: REG.map((r) => r.regiao), canal: ['Portal B2B', 'Representantes', 'Televendas'] } };
    if (body.action === 'schema') return { tables: [] };
    return {
      painel: { id: 'p1', title: 'Visão comercial', description: null, filters: FILTERS, layout: LAYOUT, updated_at: '2026-11-20T12:00:00Z', leitura_ia: true },
      leitura: LEITURA, can_edit: false, range: { inicio: '2026-11-01', fim: '2026-11-27' }, data_ate: '2026-11-27',
      freshness: { oldest: '2026-11-28T06:00:00Z', newest: '2026-11-28T06:00:00Z' }, ms_total: 640, carga: '2026-11-28T06:00:00Z',
      widgets: WIDGETS,
    };
  };
  return d;
}


// ---- Vídeo de demonstração: Home, análise profunda, Pergunte, envios e o gerente com acesso só ao Sul.
export const DEEP = {
  headline: 'Receita sobe 6,9%, mas margem cai 1,2 ponto com descontos no Nordeste',
  summary: 'De 1 a 27/11 a Atlas faturou R$ 4,82 mi, 6,9% acima do mesmo período de outubro, com 3.214 pedidos. A margem bruta caiu de 24,6% para 23,4%, puxada pelo Nordeste e pelos descontos do Portal B2B.',
  analysis_period: '01/11/2026 a 27/11/2026', context_used: true, guardrail_dropped: 0, data_gaps: [],
  alert: 'A margem do Nordeste (18,9%) está 4,5 pontos abaixo da média: cerca de R$ 24,7 mil por mês em jogo.',
  historical_comparison: 'Contra 1 a 27/10: receita de R$ 4,51 mi para R$ 4,82 mi (+6,9%); clientes novos de 151 para 186 (+23,2%); margem de 24,6% para 23,4%.',
  leitura: { mudou: 'A receita cresceu 6,9% e chegou a R$ 4,82 mi, com 186 clientes novos.', porque: 'O Sul trouxe 71 clientes novos; o Nordeste perdeu margem com descontos no Portal B2B.', acao: 'No ERP, limite a 8% o desconto do Portal B2B no Nordeste nos pedidos acima de R$ 5 mil e confira a margem em 7 dias.' },
  recommended_action: 'No ERP, limite a 8% o desconto do Portal B2B no Nordeste nos pedidos acima de R$ 5 mil e confira a margem em 7 dias.',
  metrics: [
    { name: 'Receita líquida', value: 'R$ 4,82 mi', trend: 'up', trend_pct: '+6,9%', status: 'good', status_reason: 'Acima dos R$ 4,51 mi do mesmo período de outubro.', is_derived: false },
    { name: 'Margem bruta', value: '23,4%', trend: 'down', trend_pct: '-1,2 p.p.', status: 'bad', status_reason: 'Abaixo dos 24,6% de outubro.', is_derived: false },
    { name: 'Clientes novos', value: '186', trend: 'up', trend_pct: '+23,2%', status: 'good', status_reason: 'Acima dos 151 de outubro.', is_derived: false },
    { name: 'Ticket médio', value: 'R$ 1.499,69', trend: 'up', trend_pct: '+1,8%', status: 'neutral', status_reason: 'Estável frente a outubro.', is_derived: false },
  ],
  insights: [
    { title: 'Nordeste perde margem com descontos do Portal B2B', description: 'A margem da região ficou em 18,9%, contra 23,4% da média, em R$ 550 mil de receita.', business_alignment: 'São cerca de R$ 24,7 mil de margem por mês. Ajustar a regra de desconto devolve a região à média.', priority: 'high', relevance: 30 },
    { title: 'Sul lidera os clientes novos: 71 no mês', description: 'O Sul trouxe 38% dos 186 clientes novos, com a maior margem (25,1%).', business_alignment: 'Uma cadência de segunda compra transforma esse volume em receita recorrente.', priority: 'medium', relevance: 20 },
    { title: 'Portal B2B já é 28,6% da receita', description: 'O canal somou R$ 1,38 mi e cresce mais rápido que Televendas.', business_alignment: 'O canal escala sem custo de equipe, desde que a regra de desconto acompanhe.', priority: 'low', relevance: 10 },
  ],
};

export function demoDb(opts: { sulOnly?: boolean } = {}) {
  const d = db();
  const ws = d.tables.workspaces[0] as Record<string, unknown>;
  ws.home_kpis = [{ slug: 'receita', principal: true, tamanho: 2 }, { slug: 'margem' }, { slug: 'novos' }, { slug: 'pedidos' }];
  const kpis = WIDGETS.filter((w) => ['receita', 'margem', 'novos', 'pedidos'].includes(w.slug));
  d.tables.workspace_executive_digests = [{
    workspace_id: 'w1', escopo_hash: '*', changed_at: '2026-11-28T09:30:00Z', kpi_at: '2026-11-28T09:30:00Z',
    reading: { mudou: 'A Atlas faturou R$ 4,82 mi de 1 a 27/11, 6,9% acima de outubro, com 186 clientes novos.', porque: 'O Sul puxou o crescimento; o Nordeste perdeu margem com descontos no Portal B2B.', acao: 'Limite a 8% o desconto do Portal B2B no Nordeste e acompanhe a margem da região por 7 dias.', periodo: '01/11/2026 a 27/11/2026' },
    sources: [{ kind: 'painel', slug: 'visao-comercial', title: 'Visão comercial' }],
    kpi_notes: {
      receita: { texto: 'O Sul somou R$ 1,92 mi, 40% da receita, e puxou a alta de 6,9%.', periodo: '01/11/2026 a 27/11/2026', origem: 'ia' },
      margem: { texto: 'O Nordeste, com 18,9%, tirou 1,2 ponto da margem da empresa.', periodo: '01/11/2026 a 27/11/2026', origem: 'ia' },
      novos: { texto: 'O Sul trouxe 71 dos 186 clientes novos.', periodo: '01/11/2026 a 27/11/2026', origem: 'ia' },
      pedidos: { texto: 'Televendas voltou ao ritmo no Sudeste: 1.105 pedidos na região.', periodo: '01/11/2026 a 27/11/2026', origem: 'ia' },
    },
  }];
  d.rpc.home_painel_highlights = () => [{ reading_id: 'r1', painel_id: 'p1', painel_slug: 'visao-comercial', painel_title: 'Visão comercial', reading: LEITURA.reading, pills: LEITURA.pills, created_at: '2026-11-28T09:20:00Z', data_ate: '2026-11-27' }];
  const run = d.fn['widget-run'];
  d.fn['widget-run'] = (body, x) => {
    if (body.home) return { widgets: kpis, home_kpis: ws.home_kpis, range: { inicio: '2026-11-01', fim: '2026-11-27' }, data_ate: '2026-11-27', carga: '2026-11-28T06:00:00Z' };
    const out = run(body, x) as Record<string, unknown>;
    if (opts.sulOnly && out && Array.isArray(out.widgets)) return sulView(out);
    return out;
  };
  d.fn['painel-reading'] = () => ({ deep: DEEP, at: '2026-11-28T09:40:00Z' });
  (LEITURA as Record<string, unknown>).deep = DEEP; (LEITURA as Record<string, unknown>).deep_at = '2026-11-28T09:40:00Z';
  d.tables.chat_analytics_conversations = []; d.tables.chat_analytics_messages = [];
  d.fn['chat-analytics'] = async () => {
    await new Promise((r) => setTimeout(r, 1800));
    const values = REG.map((r) => ({ regiao: r.regiao, margem: +(r.margem_bruta * 100).toFixed(1) }));
    return {
      conversationId: 'c1',
      content: 'A margem bruta de novembro (1 a 27/11) por região:\n\n- **Sul:** 25,1%\n- **Centro-Oeste:** 24,0%\n- **Sudeste:** 22,8%\n- **Nordeste:** 18,9%, 4,5 pontos abaixo da média de 23,4%\n\nO Nordeste concentra os pedidos do Portal B2B com desconto acima da tabela. **Próximo passo:** limitar o desconto a 8% nos pedidos acima de R$ 5 mil.',
      charts: [{ $schema: 'https://vega.github.io/schema/vega-lite/v5.json', title: 'Margem bruta por região (%)', data: { values }, mark: { type: 'bar', cornerRadiusEnd: 4 }, encoding: { y: { field: 'regiao', type: 'nominal', sort: '-x', title: null }, x: { field: 'margem', type: 'quantitative', title: 'Margem bruta (%)' } } }],
      tables: [], sqlQueries: [],
    };
  };
  const rule = (o: Record<string, unknown>) => ({ workspace_id: 'w1', painel_id: 'p1', filters: {}, ia_types: [], recipients: ['marina@atlasdistribuidora.com.br'], include_leitura: false, is_enabled: true, email_subject: null, state: 'ok', last_value: null, last_checked_at: '2026-11-28T09:40:00Z', last_sent_at: '2026-11-28T11:00:00Z', last_error: null, created_by: 'u1', created_at: '2026-11-20T12:00:00Z', ...o });
  d.tables.notify_rules = [
    rule({ id: 'n1', kind: 'envio', source: 'painel', name: 'Visão comercial toda segunda, 8h', widget_slug: null, schedule: { freq: 'semanal', hora: 8, minuto: 0, dia_semana: 1 }, condition: null, channels: ['email', 'whatsapp'], include_leitura: true }),
    rule({ id: 'n2', kind: 'alerta', source: 'widget', name: 'Margem do Nordeste abaixo de 20%', widget_slug: 'margem_regiao', schedule: { freq: 'diario', hora: 9 }, condition: { op: 'abaixo', valor: 20, escopo: 'cada', coluna: 'margem_bruta', dim: 'região' }, channels: ['whatsapp', 'slack'], state: 'disparado' }),
    rule({ id: 'n3', kind: 'alerta', source: 'widget', name: 'Receita líquida abaixo da meta', widget_slug: 'receita', schedule: { freq: 'diario', hora: 9 }, condition: { op: 'fora_meta' }, channels: ['email', 'teams'] }),
  ];
  d.rpc.notify_destinations = () => [];
  d.tables.notify_destinations = []; d.tables.notify_log = []; d.tables.workspace_email_settings = [];
  d.tables.access_groups = []; d.tables.access_group_members = [];
  return d;
}

/** The same painel seen by the Sul manager: only Sul rows, numbers of the region. */
function sulView(out: Record<string, unknown>) {
  const sul = REG[0];
  const k: Record<string, number> = { receita_liquida: sul.receita_liquida, pedidos: sul.pedidos, ticket_medio: sul.ticket_medio, margem_bruta: sul.margem_bruta, novos_clientes: sul.novos_clientes, cac: 298 };
  const widgets = (out.widgets as Record<string, unknown>[]).map((w) => {
    const cols = (w.columns as string[]) ?? [];
    if ((w.chart as Record<string, unknown>)?.type === 'kpi') { const f = cols[0]; return { ...w, rows: [{ [f]: k[f] }], comparisons: (w.comparisons as Record<string, unknown>[]).map((c, ci) => ({ ...c, rows: [{ [f]: Math.round(k[f] * ({ receita_liquida: 0.92, pedidos: 0.95, ticket_medio: 0.97, margem_bruta: 0.97, novos_clientes: 0.82, cac: 1.08 }[f] ?? 0.95) * (ci ? 0.96 : 1) * 10000) / 10000 }] })) }; }
    if (cols.includes('regiao')) return { ...w, rows: (w.rows as Record<string, unknown>[]).filter((r) => r.regiao === 'Sul') };
    if (w.slug === 'receita_dia') return { ...w, rows: (w.rows as Record<string, number>[]).map((r) => ({ ...r, receita_liquida: Math.round(r.receita_liquida * 0.4), pedidos: Math.round(r.pedidos * 0.39) })) };
    if (w.slug === 'canal') return { ...w, rows: [{ canal: 'Representantes', receita_liquida: 1150000 }, { canal: 'Portal B2B', receita_liquida: 470000 }, { canal: 'Televendas', receita_liquida: 300000 }] };
    return w;
  });
  return { ...out, widgets, leitura: null, acesso: { restrito: true, hash: 'h-sul' } };
}
