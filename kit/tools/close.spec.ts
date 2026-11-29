// Recortes nítidos (DPR 3) de cada parte da plataforma, para os closes do vídeo de marketing.
import { test, type Page } from '@playwright/test';
import { installMock } from './support/mockApi';
import { demoDb } from './support/vitrineData';
const OUT = '/tmp/close';
test.use({ viewport: { width: 1180, height: 1000 }, deviceScaleFactor: 3, colorScheme: 'light', actionTimeout: 8000 });
test.setTimeout(180_000);
async function cardOf(p: Page, text: string, name: string, pad = 0) {
  const box = await p.evaluate(([t]) => {
    const all = [...document.querySelectorAll('body *')].filter((e) => e.children.length === 0 && (e.textContent || '').includes(t));
    const el = all[0]; if (!el) return null;
    let c: Element | null = el; while (c && !(getComputedStyle(c).borderRadius !== '0px' && getComputedStyle(c).borderTopWidth !== '0px' && (c as HTMLElement).offsetWidth > 300)) c = c.parentElement;
    const r = (c ?? el).getBoundingClientRect(); return { x: r.x, y: r.y, width: r.width, height: r.height };
  }, [text]);
  if (!box) { console.log('sem', name); return; }
  await p.screenshot({ path: `${OUT}/${name}.png`, clip: { x: Math.max(0, box.x - pad), y: Math.max(0, box.y - pad), width: box.width + pad * 2, height: box.height + pad * 2 } });
}
test('closes', async ({ page }) => {
  await page.clock.setFixedTime(new Date('2026-11-30T11:05:00Z'));
  const d = demoDb(); await installMock(page, d);
  await page.addInitScript(() => document.addEventListener('DOMContentLoaded', () => { const s = document.createElement('style'); s.textContent = '.float-safe{display:none!important}'; document.head.appendChild(s); }));
  await page.goto('/w/atlas/home'); await page.getByText('Situação do negócio').first().waitFor(); await page.waitForTimeout(2000);
  await page.screenshot({ path: `${OUT}/home.png` });
  await cardOf(page, 'O que aconteceu', 'situacao');
  await page.goto('/w/atlas/painel/visao-comercial'); await page.getByText('Margem do Nordeste em 18,9%').first().waitFor(); await page.waitForTimeout(2000);
  await page.screenshot({ path: `${OUT}/painel.png` });
  { const k = page.getByText('Ticket médio').first(); await k.scrollIntoViewIfNeeded();
    const b = await page.evaluate(() => { const e = [...document.querySelectorAll('body *')].find((x) => x.children.length === 0 && x.textContent === 'Ticket médio'); let c = e as Element | null; for (let i = 0; i < 6 && c; i++) c = c.parentElement; const r = (c as Element).getBoundingClientRect(); return { x: r.x, y: r.y }; });
    await page.screenshot({ path: `${OUT}/kpis-todos.png`, clip: { x: 260, y: b.y - 10, width: 900, height: 330 } });
    await page.evaluate(() => window.scrollTo(0, 0)); await page.waitForTimeout(300); }
  await cardOf(page, 'Nesta semana:', 'leitura');
  await page.getByRole('button', { name: /Margem do Nordeste em 18,9%/ }).first().click(); await page.waitForTimeout(700);
  await cardOf(page, 'Nesta semana:', 'leitura-destaque');
  await page.getByRole('button', { name: /Margem do Nordeste em 18,9%/ }).first().click(); await page.waitForTimeout(400);
  await page.getByRole('button', { name: 'Análise profunda' }).first().click(); await page.waitForTimeout(1500);
  const sheet = page.locator('[role="dialog"]').last(); await sheet.screenshot({ path: `${OUT}/profunda.png` }).catch(() => {});
  await page.keyboard.press('Escape'); await page.waitForTimeout(500);
  await page.getByRole('button', { name: /Envios e alertas/ }).first().click(); await page.waitForTimeout(1500);
  await page.locator('[role="dialog"]').last().screenshot({ path: `${OUT}/alertas.png` }).catch(() => {});
  await page.keyboard.press('Escape'); await page.waitForTimeout(500);
  const kpi = page.locator('div').filter({ has: page.getByText('Receita líquida', { exact: true }) }).filter({ has: page.getByText('R$ 4,82 mi') }).last();
  await page.getByRole('button', { name: 'Sobre Receita líquida' }).first().scrollIntoViewIfNeeded();
  await page.getByRole('button', { name: 'Sobre Receita líquida' }).first().hover(); await page.waitForTimeout(800);
  const b = await page.getByRole('button', { name: 'Sobre Receita líquida' }).first().boundingBox();
  if (b) await page.screenshot({ path: `${OUT}/regra.png`, clip: { x: Math.max(0, b.x - 360), y: Math.max(0, b.y - 340), width: 760, height: 620 } });
  await page.goto('/w/atlas/pergunte'); await page.locator('textarea').first().waitFor();
  await page.locator('textarea').first().fill('Qual a margem bruta por região em novembro?'); await page.keyboard.press('Enter');
  await page.getByText('Margem bruta por região (%)').first().waitFor({ timeout: 15000 }); await page.waitForTimeout(2500);
  await page.screenshot({ path: `${OUT}/pergunte.png` });
});

test('sul', async ({ page }) => {
  await page.clock.setFixedTime(new Date('2026-11-30T11:05:00Z'));
  const d = demoDb({ sulOnly: true });
  d.rpc.my_access = () => ({ restrito: true, hash: 'h-sul' });
  await installMock(page, d);
  await page.goto('/w/atlas/painel/visao-comercial'); await page.getByText('Clientes novos').first().waitFor(); await page.waitForTimeout(2000);
  const k = page.getByText('Ticket médio').first(); await k.scrollIntoViewIfNeeded();
  const b = await page.evaluate(() => { const e = [...document.querySelectorAll('body *')].find((x) => x.children.length === 0 && x.textContent === 'Ticket médio'); let c = e as Element | null; for (let i = 0; i < 6 && c; i++) c = c.parentElement; const r = (c as Element).getBoundingClientRect(); return { x: r.x, y: r.y, w: r.width, h: r.height }; });
  await page.screenshot({ path: `${OUT}/kpis-sul.png`, clip: { x: 260, y: b.y - 10, width: 900, height: 330 } });
});

test.describe('kpis largos', () => {
  test.use({ viewport: { width: 1600, height: 1000 }, deviceScaleFactor: 2 });
  for (const sul of [false, true]) test(`kpis ${sul ? 'sul' : 'todos'}`, async ({ page }) => {
    await page.clock.setFixedTime(new Date('2026-11-30T11:05:00Z'));
    const d = demoDb({ sulOnly: sul }); if (sul) d.rpc.my_access = () => ({ restrito: true, hash: 'h-sul' });
    await installMock(page, d);
    await page.goto('/w/atlas/painel/visao-comercial'); await page.getByText('Clientes novos').first().waitFor(); await page.waitForTimeout(2000);
    await page.getByText('Ticket médio').first().scrollIntoViewIfNeeded();
    const b = await page.evaluate(() => { const e = [...document.querySelectorAll('body *')].find((x) => x.children.length === 0 && x.textContent === 'Ticket médio'); let c = e as Element | null; for (let i = 0; i < 6 && c; i++) c = c.parentElement; const r = (c as Element).getBoundingClientRect(); return { y: r.y }; });
    await page.screenshot({ path: `${OUT}/kpis-${sul ? 'sul' : 'todos'}.png`, clip: { x: 255, y: b.y - 10, width: 1330, height: 300 } });
    if (!sul) {
      const i = page.getByRole('button', { name: 'Sobre Receita líquida' }).first(); await i.hover(); await page.waitForTimeout(800);
      const ib = await i.boundingBox();
      if (ib) await page.screenshot({ path: `${OUT}/regra2.png`, clip: { x: Math.max(0, ib.x - 380), y: ib.y - 60, width: 1000, height: 400 } });
    }
  });
});
