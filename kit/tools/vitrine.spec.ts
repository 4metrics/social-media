// Vitrine (2026-11-28): telas da plataforma de hoje com uma empresa fictícia, para o conteúdo da 4metrics.
import { test } from '@playwright/test';
import { installMock, MockDb } from './support/mockApi';

const WS = { id: 'w1', name: 'Atlas Distribuidora', slug: 'atlas', organization_id: 'o1' };
const USER = { id: 'u1', aud: 'authenticated', role: 'authenticated', email: 'marina@atlasdistribuidora.com.br', app_metadata: { provider: 'email' }, user_metadata: { full_name: 'Marina Costa' }, factors: [], created_at: '2025-01-01T00:00:00Z' };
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
const REG = [
  { regiao: 'Sul', receita_liquida: 1920000, pedidos: 1240, ticket_medio: 1548.39, margem_bruta: 0.251, novos_clientes: 71 },
  { regiao: 'Sudeste', receita_liquida: 1640000, pedidos: 1105, ticket_medio: 1484.16, margem_bruta: 0.228, novos_clientes: 64 },
  { regiao: 'Centro-Oeste', receita_liquida: 710000, pedidos: 486, ticket_medio: 1460.91, margem_bruta: 0.24, novos_clientes: 29 },
  { regiao: 'Nordeste', receita_liquida: 550000, pedidos: 383, ticket_medio: 1436.03, margem_bruta: 0.189, novos_clientes: 22 },
];
const w = (o: Record<string, unknown>) => ({ status: 'verificado', version: 2, verified_at: '2026-11-10T12:00:00Z', no_period: false, description: null, fontes_nomes: [], calculo: [], comparisons: [], serie: null, ...o });
const WIDGETS = [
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
const LEITURA = {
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

function db() {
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

test.use({ viewport: { width: 1600, height: 1000 }, deviceScaleFactor: 2, colorScheme: 'light' });
test('vitrine: painel', async ({ page }) => {
  const d = db();
  await page.addInitScript(() => { try { localStorage.setItem('4m-theme', 'light'); localStorage.setItem('theme', 'light'); } catch { /* */ } });
  await installMock(page, d);
  await page.goto('/w/atlas/painel/visao-comercial');
  await page.getByText('Margem do Nordeste em 18,9%').first().waitFor();
  await page.waitForTimeout(2500);
  await page.screenshot({ path: '/tmp/vitrine/painel-topo.png' });
  await page.screenshot({ path: '/tmp/vitrine/painel-inteiro.png', fullPage: true });
  // Leitura com IA em destaque, e o detalhe de um destaque aberto.
  const card = page.locator('section, div').filter({ has: page.getByText('Leitura com IA', { exact: true }) }).filter({ has: page.getByText('Próximo passo') }).last();
  await card.screenshot({ path: '/tmp/vitrine/leitura.png' });
  await page.getByRole('button', { name: /Margem do Nordeste em 18,9%/ }).click();
  await page.waitForTimeout(600);
  await card.screenshot({ path: '/tmp/vitrine/destaque-aberto.png' });
  await page.keyboard.press('Escape');
  await page.locator('[data-widget="regioes"], div').filter({ has: page.getByText('Desempenho · Região', { exact: true }) }).last().scrollIntoViewIfNeeded();
  await page.waitForTimeout(800);
  await page.screenshot({ path: '/tmp/vitrine/painel-graficos.png' });
  // Métrica oficial: o "i" do KPI com a regra.
  await page.evaluate(() => window.scrollTo(0, 0));
  await page.waitForTimeout(400);
  const receitaCard = page.locator('div').filter({ has: page.getByText('Receita líquida', { exact: true }) }).filter({ has: page.getByText('R$ 4,82 mi') }).last();
  await receitaCard.getByRole('button').first().hover();
  await page.waitForTimeout(700);
  await page.screenshot({ path: '/tmp/vitrine/metrica-oficial.png' });
  console.log('unknown', [...d.unknown].join(' | '));
});

async function open(page: import('@playwright/test').Page) {
  const d = db();
  await installMock(page, d);
  await page.goto('/w/atlas/painel/visao-comercial');
  await page.getByText('Margem do Nordeste em 18,9%').first().waitFor();
  await page.addStyleTag({ content: '.float-safe{display:none!important}' });
  await page.waitForTimeout(2000);
}
test.describe('estreito', () => {
  test.use({ viewport: { width: 1060, height: 900 }, deviceScaleFactor: 3 });
  test('vitrine: recortes', async ({ page }) => {
    await open(page);
    const card = page.locator('div').filter({ has: page.getByText('Leitura com IA', { exact: true }) }).filter({ has: page.getByText('Próximo passo') }).last();
    await card.screenshot({ path: '/tmp/vitrine/n-leitura.png' });
    await page.getByRole('button', { name: /Margem do Nordeste em 18,9%/ }).click();
    await page.waitForTimeout(600);
    await card.screenshot({ path: '/tmp/vitrine/n-destaque.png' });
    await page.getByRole('button', { name: /Margem do Nordeste em 18,9%/ }).click();
    await page.waitForTimeout(400);
    const kpis = page.locator('div').filter({ has: page.getByText('R$ 4,82 mi') }).filter({ has: page.getByText('R$ 312,00') }).last();
    await kpis.screenshot({ path: '/tmp/vitrine/n-kpis.png' });
    const rc = page.locator('div').filter({ has: page.getByText('Receita líquida', { exact: true }) }).filter({ has: page.getByText('R$ 4,82 mi') }).last();
    await rc.getByRole('button').first().hover();
    await page.waitForTimeout(700);
    await page.screenshot({ path: '/tmp/vitrine/n-regra.png' });
  });
});
test.describe('celular', () => {
  test.use({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 3, isMobile: true, hasTouch: true });
  test('vitrine: celular', async ({ page }) => {
    await open(page);
    await page.screenshot({ path: '/tmp/vitrine/m-topo.png' });
    await page.getByRole('button', { name: /Margem do Nordeste em 18,9%/ }).click();
    await page.waitForTimeout(600);
    await page.screenshot({ path: '/tmp/vitrine/m-destaque.png' });
    await page.getByRole('button', { name: /Margem do Nordeste em 18,9%/ }).click();
    await page.evaluate(() => window.scrollBy(0, 900)); await page.waitForTimeout(800);
    await page.screenshot({ path: '/tmp/vitrine/m-kpis.png' });
    await page.getByRole('button', { name: 'Sobre Receita líquida' }).first().tap();
    await page.waitForTimeout(700);
    await page.screenshot({ path: '/tmp/vitrine/m-regra.png' });
    await page.mouse.click(5, 300); await page.waitForTimeout(300);
    await page.evaluate(() => window.scrollBy(0, 1400)); await page.waitForTimeout(800);
    await page.screenshot({ path: '/tmp/vitrine/m-graficos.png' });
  });
});
