#!/usr/bin/env node
// DESIGN.md の checks を正本に、指定 URL を各 viewport で描画して
// 横スクロールと文字サイズ下限だけを機械判定する。
// 要素の重なり・テキスト切れは誤検知が多いため意図的に扱わない(design-review の目視側に残す)。

import { createRequire } from 'node:module';
import { execFileSync } from 'node:child_process';
import { readFileSync, existsSync, mkdirSync, writeFileSync } from 'node:fs';
import { resolve, join } from 'node:path';

const USAGE = `ui-check.mjs --url <url> [--design <DESIGN.md>] [--out <dir>] [--wait-ms <n>]

  --url       検査するURL (必須)
  --design    DESIGN.md のパス (既定: <cwd>/DESIGN.md)
  --out       レポートとスクリーンショットの出力先 (既定: .ui-check/)
  --wait-ms   load 後の追加待機ms (既定: 500)

exit 0 = 違反なし / 1 = 違反あり / 2 = 設定・環境の不備`;

function fail(msg) {
  console.error(`ui-check: ${msg}`);
  process.exit(2);
}

function parseArgs(argv) {
  const out = { waitMs: 500 };
  for (let i = 0; i < argv.length; i++) {
    const a = argv[i];
    if (a === '--url') out.url = argv[++i];
    else if (a === '--design') out.design = argv[++i];
    else if (a === '--out') out.out = argv[++i];
    else if (a === '--wait-ms') out.waitMs = Number(argv[++i]);
    else if (a === '-h' || a === '--help') { console.log(USAGE); process.exit(0); }
    else fail(`不明な引数: ${a}\n\n${USAGE}`);
  }
  if (!out.url) fail(`--url は必須\n\n${USAGE}`);
  return out;
}

// DESIGN.md 先頭の YAML から checks ブロックだけを読む。
// 汎用YAMLパーサではない。想定外の形は黙って通さずエラーにする。
function readChecks(path) {
  if (!existsSync(path)) {
    fail(`DESIGN.md が見つからない: ${path}\n` +
         `同梱の templates/DESIGN.md を雛形に作成すること。`);
  }
  const text = readFileSync(path, 'utf8');
  const m = text.match(/^---\r?\n([\s\S]*?)\r?\n---\r?\n/);
  if (!m) fail(`${path} の先頭に YAML frontmatter が無い。templates/DESIGN.md を参照。`);

  const lines = m[1].split(/\r?\n/)
    .map((l) => l.replace(/\s+#.*$/, '').replace(/^#.*$/, ''))
    .filter((l) => l.trim() !== '');

  const start = lines.findIndex((l) => /^checks:\s*$/.test(l));
  if (start === -1) fail(`${path} の frontmatter に checks: ブロックが無い。`);

  const checks = { viewports: [] };
  let inViewports = false;
  for (const line of lines.slice(start + 1)) {
    if (/^\S/.test(line)) break; // checks ブロックの終わり
    const num = line.match(/^\s{2}(min_font_px|body_px|secondary_px):\s*(\d+)\s*$/);
    if (num) { checks[num[1]] = Number(num[2]); inViewports = false; continue; }
    if (/^\s{2}viewports:\s*$/.test(line)) { inViewports = true; continue; }
    const vp = line.match(/^\s{4}-\s*(\d+)x(\d+)\s*$/);
    if (vp && inViewports) { checks.viewports.push({ width: Number(vp[1]), height: Number(vp[2]) }); continue; }
    fail(`${path} の checks ブロックに解釈できない行がある: "${line.trim()}"`);
  }

  if (typeof checks.min_font_px !== 'number') fail(`${path}: checks.min_font_px が無い。`);
  if (checks.viewports.length === 0) fail(`${path}: checks.viewports が空。`);
  return checks;
}

// mac-setup installs playwright with mise; null when mise or the tool is missing, so the cwd candidate still gets a try.
function misePlaywrightModules() {
  try {
    return join(execFileSync('mise', ['where', 'npm:playwright'], { encoding: 'utf8' }).trim(), 'node_modules');
  } catch {
    return null;
  }
}

async function loadPlaywright() {
  const require = createRequire(import.meta.url);
  const candidates = [
    process.cwd(),
    misePlaywrightModules(),
  ];
  for (const base of candidates.filter(Boolean)) {
    try {
      return require(require.resolve('playwright', { paths: [base] }));
    } catch { /* 次の候補へ */ }
  }
  fail('playwright が解決できない。mise の `npm:playwright`（mac-setup の mise 設定）もしくは repo に devDependency として追加し、\n' +
       '`playwright install chromium` でブラウザを入れること。');
}

// ページ内で実行される。DOM から違反を収集する。
function collectViolations(minFontPx) {
  const vw = document.documentElement.clientWidth;
  const TOLERANCE = 1;

  const isVisible = (el) => {
    const s = getComputedStyle(el);
    if (s.display === 'none' || s.visibility === 'hidden' || Number(s.opacity) === 0) return false;
    const r = el.getBoundingClientRect();
    return r.width > 0 && r.height > 0;
  };

  const describe = (el) => {
    const cls = typeof el.className === 'string' ? el.className.trim().split(/\s+/).slice(0, 3).join('.') : '';
    const text = (el.textContent || '').trim().replace(/\s+/g, ' ').slice(0, 40);
    return `${el.tagName.toLowerCase()}${el.id ? '#' + el.id : ''}${cls ? '.' + cls : ''}${text ? ` "${text}"` : ''}`;
  };

  // 意図的な横スクロールコンテナ(table/図/コード用)の中は除外する
  const insideScrollContainer = (el) => {
    for (let p = el.parentElement; p && p !== document.body; p = p.parentElement) {
      const ox = getComputedStyle(p).overflowX;
      if (ox === 'auto' || ox === 'scroll' || ox === 'hidden') return true;
    }
    return false;
  };

  const all = Array.from(document.querySelectorAll('body *'));

  const overflow = [];
  const documentOverflows = document.documentElement.scrollWidth > vw + TOLERANCE;
  if (documentOverflows) {
    for (const el of all) {
      if (!isVisible(el) || insideScrollContainer(el)) continue;
      const r = el.getBoundingClientRect();
      if (r.right > vw + TOLERANCE || r.left < -TOLERANCE) {
        overflow.push({ element: describe(el), right: Math.round(r.right), left: Math.round(r.left) });
      }
    }
    if (overflow.length === 0) {
      overflow.push({
        element: '(原因要素を特定できず: 擬似要素・生成コンテンツ・margin の可能性)',
        right: document.documentElement.scrollWidth,
        left: 0,
      });
    }
  }

  // input/select/textarea は子テキストノードを持たないので、テキストノード判定だけでは漏れる
  const FORM_CONTROLS = new Set(['INPUT', 'TEXTAREA', 'SELECT', 'OPTION', 'BUTTON']);
  const smallFont = [];
  for (const el of all) {
    const hasOwnText = Array.from(el.childNodes)
      .some((n) => n.nodeType === 3 && n.textContent.trim() !== '');
    const isControl = FORM_CONTROLS.has(el.tagName);
    if ((!hasOwnText && !isControl) || !isVisible(el)) continue;
    const px = parseFloat(getComputedStyle(el).fontSize);
    if (px < minFontPx) smallFont.push({ element: describe(el), fontSize: px });
  }

  return {
    documentScrollWidth: document.documentElement.scrollWidth,
    viewportWidth: vw,
    overflow,
    smallFont,
  };
}

const args = parseArgs(process.argv.slice(2));
const designPath = resolve(args.design ?? join(process.cwd(), 'DESIGN.md'));
const outDir = resolve(args.out ?? join(process.cwd(), '.ui-check'));
const checks = readChecks(designPath);
const { chromium } = await loadPlaywright();

mkdirSync(outDir, { recursive: true });

let browser;
try {
  browser = await chromium.launch();
} catch (e) {
  fail(`Chromium を起動できない: ${e.message}\n` +
       '`playwright install chromium` を実行すること。\n' +
       'Codex のサンドボックス下では起動が拒否されるため、制限外での実行許可が要る。');
}
const report = { url: args.url, design: designPath, checks, viewports: [] };
let violationCount = 0;

for (const vp of checks.viewports) {
  const label = `${vp.width}x${vp.height}`;
  const page = await browser.newPage({ viewport: vp });
  try {
    await page.goto(args.url, { waitUntil: 'load', timeout: 30000 });
  } catch (e) {
    await browser.close();
    fail(`${args.url} を開けない (${label}): ${e.message}\n dev server が起動しているか確認すること。`);
  }
  await page.waitForTimeout(args.waitMs);

  const result = await page.evaluate(collectViolations, checks.min_font_px);
  const shot = join(outDir, `${label}.png`);
  await page.screenshot({ path: shot, fullPage: true });
  await page.close();

  const count = result.overflow.length + result.smallFont.length;
  violationCount += count;
  report.viewports.push({ viewport: label, screenshot: shot, ...result });

  const mark = count === 0 ? 'OK  ' : 'FAIL';
  console.log(`${mark} ${label}  overflow=${result.overflow.length} small-font=${result.smallFont.length}  ${shot}`);
  for (const o of result.overflow.slice(0, 5)) {
    console.log(`       overflow: ${o.element}  (right=${o.right}px > ${result.viewportWidth}px)`);
  }
  for (const f of result.smallFont.slice(0, 5)) {
    console.log(`       font ${f.fontSize}px < ${checks.min_font_px}px: ${f.element}`);
  }
  if (result.overflow.length > 5) console.log(`       ...他 ${result.overflow.length - 5} 件の overflow`);
  if (result.smallFont.length > 5) console.log(`       ...他 ${result.smallFont.length - 5} 件の小さい文字`);
}

await browser.close();

const reportPath = join(outDir, 'report.json');
writeFileSync(reportPath, JSON.stringify(report, null, 2));
console.log(`\nreport: ${reportPath}`);

if (violationCount > 0) {
  console.log(`違反 ${violationCount} 件。文字を小さくして解決しないこと(語数を減らす・要素を減らす・段階的開示にする)。`);
  process.exit(1);
}
