// Vídeo de demonstração da 4metrics (28/11/2026): grava a plataforma de hoje com a empresa fictícia.
// Cada cena vira uma pasta de quadros (CDP screencast, nítido) com o tempo de cada quadro.
import { test, type Page } from '@playwright/test';
import fs from 'node:fs';
import { installMock } from './support/mockApi';
import { demoDb, USER } from './support/vitrineData';

const OUT = process.env.DEMO_OUT ?? '/tmp/demo';
const SHOTS = process.env.DEMO_SHOTS === '1';
test.use({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 1, colorScheme: 'light', actionTimeout: 8000 });
test.setTimeout(240_000);

const CURSOR = `(() => { const z = () => {}; const c = document.createElement('div'); c.id='demo-cursor';
  c.style.cssText='position:fixed;z-index:2147483647;left:-40px;top:-40px;width:22px;height:22px;pointer-events:none;transition:transform .12s';
  c.innerHTML='<svg viewBox="0 0 24 24" width="22" height="22"><path d="M4 2l15 11-7 1-4 7z" fill="#05131C" stroke="#fff" stroke-width="1.5" stroke-linejoin="round"/></svg>';
  const add = () => document.body && !document.getElementById('demo-cursor') && document.body.appendChild(c);
  document.addEventListener('mousemove', (e) => { add(); c.style.left = e.clientX - 3 + 'px'; c.style.top = e.clientY - 2 + 'px'; }, true);
  document.addEventListener('mousedown', () => { c.style.transform = 'scale(.8)'; }, true);
  document.addEventListener('mouseup', () => { c.style.transform = 'scale(1)'; }, true);
  const st = document.createElement('style'); st.textContent = '.float-safe{display:none!important} *{scrollbar-width:none} ::-webkit-scrollbar{display:none}';
  document.addEventListener('DOMContentLoaded', () => { z(); document.head.appendChild(st); }); })()`;

class Rec {
  frames: { t: number; file: string }[] = []; n = 0; scene = ''; marks: { scene: string; t: number }[] = [];
  constructor(public page: Page, public out = OUT) {}
  async start() {
    fs.rmSync(this.out, { recursive: true, force: true }); fs.mkdirSync(`${this.out}/f`, { recursive: true });
    if (SHOTS) return;
    const cdp = await this.page.context().newCDPSession(this.page);
    cdp.on('Page.screencastFrame', async (f: { data: string; sessionId: number; metadata: { timestamp: number } }) => {
      const file = `f/${String(this.n++).padStart(5, '0')}.jpg`;
      fs.writeFileSync(`${this.out}/${file}`, Buffer.from(f.data, 'base64'));
      this.frames.push({ t: f.metadata.timestamp, file });
      await cdp.send('Page.screencastFrameAck', { sessionId: f.sessionId }).catch(() => {});
    });
    await cdp.send('Page.startScreencast', { format: 'jpeg', quality: 88, maxWidth: 1920, maxHeight: 1080, everyNthFrame: 1 });
  }
  async mark(scene: string) {
    SC = scene; this.scene = scene; this.marks.push({ scene, t: Date.now() / 1000 });
  }
  async end() { await this.mark('fim'); fs.writeFileSync(`${this.out}/index.json`, JSON.stringify({ frames: this.frames, marks: this.marks })); }
}

let SC = ''; const r0 = () => SC;
const snap = async (p: Page, n: string) => { if (SHOTS) await p.screenshot({ path: `${OUT}/${n}.png` }); };
const wait = (p: Page, ms: number) => p.waitForTimeout(ms);
async function moveTo(p: Page, sel: ReturnType<Page['locator']>, steps = 30) {
  await sel.scrollIntoViewIfNeeded().catch((e) => console.log('nao achei', String(e).slice(0, 160)));
  const b = await sel.boundingBox(); if (!b) return;
  await p.mouse.move(b.x + b.width / 2, b.y + b.height / 2, { steps });
}
async function click(p: Page, sel: ReturnType<Page['locator']>) { console.log('clique', r0()); await moveTo(p, sel); await wait(p, 250); const b = await sel.boundingBox(); if (b) { await p.mouse.down(); await p.mouse.up(); } else await sel.click({ force: true }).catch(() => {}); }
async function smoothScroll(p: Page, dy: number, ms = 2500) {
  const steps = Math.round(ms / 40);
  for (let i = 0; i < steps; i++) { await p.mouse.wheel(0, dy / steps); await wait(p, 40); }
}

test('demo', async ({ page }) => {
  await page.clock.setFixedTime(new Date('2026-11-30T11:05:00Z'));
  await page.addInitScript(CURSOR);
  const d = demoDb();
  await installMock(page, d);
  const r = new Rec(page);
  await page.goto('/w/atlas/home');
  await page.getByText('Situação do negócio').first().waitFor();
  await wait(page, 2500);
  await page.mouse.move(960, 540);
  await r.start();
  // 1 · Home
  await r.mark('home'); await snap(page, 'home'); await wait(page, 1200);
  await page.mouse.move(640, 380, { steps: 40 }); await wait(page, 1500);
  await smoothScroll(page, 520, 2600); await wait(page, 1500);
  // 2 · Painel
  await click(page, page.getByRole('link', { name: /Painéis/ }).first()).catch(() => {});
  await page.goto('/w/atlas/painel/visao-comercial'); await page.getByText('Margem do Nordeste em 18,9%').first().waitFor(); await wait(page, 1200);
  await r.mark('painel'); await smoothScroll(page, 1500, 4200); await wait(page, 900); await snap(page, 'painel'); await smoothScroll(page, -1500, 1500); await wait(page, 600);
  // 3 · Leitura com IA
  await r.mark('leitura'); await moveTo(page, page.getByText('Próximo passo:').first(), 40); await wait(page, 3500);
  // 4 · Destaques
  await r.mark('destaques'); await click(page, page.getByRole('button', { name: /Margem do Nordeste em 18,9%/ }).first()); await wait(page, 3800); await snap(page, 'destaques');
  await click(page, page.getByRole('button', { name: /Margem do Nordeste em 18,9%/ }).first()); await wait(page, 500);
  // 5 · Análise profunda
  await r.mark('profunda'); await click(page, page.getByRole('button', { name: 'Análise profunda' }).first()); await wait(page, 2000); await snap(page, 'profunda');
  await smoothScroll(page, 500, 2000); await wait(page, 1200); await page.keyboard.press('Escape'); await wait(page, 600);
  // 7 · Métricas oficiais (antes do Pergunte, no mesmo painel)
  await r.mark('metricas'); await moveTo(page, page.getByRole('button', { name: 'Sobre Receita líquida' }).first(), 40); await wait(page, 3800); await snap(page, 'metricas');
  await page.mouse.move(1800, 150, { steps: 15 });
  // 8 · Envios e alertas
  await r.mark('alertas'); await click(page, page.getByRole('button', { name: /Envios e alertas/ }).first()); await wait(page, 3200); await snap(page, 'alertas'); await page.keyboard.press('Escape'); await wait(page, 500);
  // 6 · Pergunte
  await page.goto('/w/atlas/pergunte'); await page.locator('textarea').first().waitFor(); await wait(page, 800);
  await r.mark('pergunte'); const ta = page.locator('textarea').first(); await click(page, ta);
  await page.keyboard.type('Qual a margem bruta por região em novembro?', { delay: 45 }); await wait(page, 400); await page.keyboard.press('Enter');
  await page.getByText('Margem bruta por região (%)').first().waitFor({ timeout: 15000 }).catch(() => {}); await wait(page, 4200); await snap(page, 'pergunte');
  await r.end();
  console.log('unknown', [...d.unknown].join(' | '));
});

test('demo-sul', async ({ page }) => {
  await page.clock.setFixedTime(new Date('2026-11-30T11:05:00Z'));
  await page.addInitScript(CURSOR);
  const d = demoDb({ sulOnly: true });
  d.user = { ...USER, id: 'u2', email: 'rafael@atlasdistribuidora.com.br', user_metadata: { full_name: 'Rafael Souza' } };
  (d.tables.workspace_members[0] as Record<string, unknown>).user_id = 'u2';
  (d.tables.workspace_members[0] as Record<string, unknown>).role = 'viewer';
  d.tables.profiles = [{ id: 'u2', email: 'rafael@atlasdistribuidora.com.br', full_name: 'Rafael Souza', first_name: 'Rafael', last_name: 'Souza', avatar_url: null }];
  d.rpc.my_access = () => ({ restrito: true, hash: 'h-sul' });
  await installMock(page, d);
  await page.goto('/w/atlas/painel/visao-comercial');
  await page.getByText('Clientes novos').first().waitFor(); await wait(page, 2500);
  await page.mouse.move(960, 540);
  const r = new Rec(page, OUT + '-sul');
  await r.start();
  await r.mark('acessos'); await wait(page, 1000); await smoothScroll(page, 900, 3000); await wait(page, 1500);
  await r.end();
});
