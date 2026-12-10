// 문항별 디렉토리 생성 + LaTeX 렌더링 이미지 저장
// usage: node render.js <killers.jsonl> <killer_dir> <out_problems_dir>
const fs = require("fs");
const path = require("path");
const katex = require("katex");
const puppeteer = require("puppeteer-core");

const [, , SRC, KDIR, OUT] = process.argv;
const CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome";
const KATEX_CSS = "file://" + require.resolve("katex/dist/katex.min.css");
const CIRC = ["①", "②", "③", "④", "⑤"];

const esc = (s) => s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");

function renderMath(tex, display, errors) {
  try {
    return katex.renderToString(tex, { displayMode: display, throwOnError: true, strict: "ignore" });
  } catch (e) {
    errors.push(`${e.message}`.slice(0, 200));
    return katex.renderToString(tex, { displayMode: display, throwOnError: false, strict: "ignore", errorColor: "#d00" });
  }
}

// 텍스트 + $..$ / $$..$$ 혼합 문자열 → HTML
function renderInline(text, errors) {
  let out = "", i = 0;
  const re = /\$\$([\s\S]+?)\$\$|\$([^$]+?)\$/g;
  let m;
  while ((m = re.exec(text))) {
    out += esc(text.slice(i, m.index)).replace(/\n/g, "<br>");
    out += m[1] !== undefined ? renderMath(m[1], true, errors) : renderMath(m[2], false, errors);
    i = re.lastIndex;
  }
  return out + esc(text.slice(i)).replace(/\n/g, "<br>");
}

function renderBody(text, errors) {
  const lines = text.split("\n");
  const blocks = [];
  for (const l of lines) {
    const isRow = l.trim().startsWith("|");
    const last = blocks[blocks.length - 1];
    if (last && last.table === isRow) last.lines.push(l);
    else blocks.push({ table: isRow, lines: [l] });
  }
  return blocks.map((b) => {
    if (!b.table) return `<div class="txt">${renderInline(b.lines.join("\n"), errors)}</div>`;
    const rows = b.lines.filter((l) => !/^\s*\|(\s*:?-+:?\s*\|)+\s*$/.test(l))
      .map((l) => l.trim().replace(/^\||\|$/g, "").split("|").map((c) => c.trim()));
    return `<table>${rows.map((r, k) => `<tr>${r.map((c) => `<${k ? "td" : "th"}>${renderInline(c, errors)}</${k ? "td" : "th"}>`).join("")}</tr>`).join("")}</table>`;
  }).join("");
}

function html(r, errors) {
  const body = renderBody(r.problem || "", errors);
  const choices = r.choices
    ? `<div class="choices">${r.choices.map((c, k) => `<span>${CIRC[k]} ${renderInline(c, errors)}</span>`).join("")}</div>` : "";
  const fig = r.has_figure && r.figure_description
    ? `<div class="fig"><b>[그림]</b> ${renderInline(r.figure_description, errors)}</div>` : "";
  const ans = r.type === "choice" ? CIRC[r.answer - 1] : r.answer;
  return `<!DOCTYPE html><html><head><meta charset="utf-8"><link rel="stylesheet" href="${KATEX_CSS}">
<style>
body{margin:0;background:#fff}
#card{width:760px;padding:28px 32px;font-family:"AppleMyungjo","Apple SD Gothic Neo",serif;font-size:19px;line-height:1.9;color:#111}
.meta{font-family:"Apple SD Gothic Neo",sans-serif;font-size:13px;color:#666;border-bottom:1px solid #ddd;padding-bottom:6px;margin-bottom:14px}
.num{font-weight:700;font-size:22px;margin-right:6px}
.txt{margin:4px 0}
.katex{font-size:1.05em}
.choices{display:flex;justify-content:space-between;flex-wrap:wrap;gap:8px 18px;margin-top:18px}
table{border-collapse:collapse;margin:10px 0}td,th{border:1px solid #444;padding:2px 14px;text-align:center;font-weight:400}
.fig{margin-top:16px;padding:10px 12px;background:#f4f4f4;border-left:3px solid #999;font-family:"Apple SD Gothic Neo",sans-serif;font-size:14px;line-height:1.6}
</style></head><body><div id="card">
<div class="meta">${esc(r.id)} · ${esc(r.unit)} · ${r.score}점 · 정답 ${ans} · ${esc((r.topics || []).join(", "))}</div>
<span class="num">${r.number}.</span>${body}${choices}${fig}
</div></body></html>`;
}

(async () => {
  const recs = fs.readFileSync(SRC, "utf8").split("\n").filter(Boolean).map(JSON.parse);
  fs.mkdirSync(OUT, { recursive: true });
  const browser = await puppeteer.launch({ executablePath: CHROME, headless: true });
  const page = await browser.newPage();
  await page.setViewport({ width: 840, height: 800, deviceScaleFactor: 2 });
  const report = [];
  for (const r of recs) {
    const dir = path.join(OUT, r.id.replace(/\s+/g, ""));
    fs.mkdirSync(dir, { recursive: true });
    fs.copyFileSync(path.join(KDIR, r.image), path.join(dir, "original.png"));
    fs.writeFileSync(path.join(dir, "problem.json"), JSON.stringify(r, null, 2));
    const md = `# ${r.id}\n\n- 단원: ${r.unit}\n- 배점: ${r.score}\n- 정답: ${r.answer}\n- 개념: ${(r.topics || []).join(", ")}\n\n## 문제\n\n${r.problem}\n` +
      (r.choices ? `\n${r.choices.map((c, k) => `${CIRC[k]} ${c}`).join("　")}\n` : "") +
      (r.figure_description ? `\n## 그림\n\n${r.figure_description}\n` : "");
    fs.writeFileSync(path.join(dir, "problem.md"), md);
    const errors = [];
    const h = html(r, errors);
    const hp = path.join(dir, "rendered.html");
    fs.writeFileSync(hp, h);
    await page.goto(require("url").pathToFileURL(path.resolve(hp)).href, { waitUntil: "load" });
    await page.evaluate(() => document.fonts.ready);
    const el = await page.$("#card");
    await el.screenshot({ path: path.join(dir, "rendered.png") });
    report.push({ id: r.id, katex_errors: errors });
    if (errors.length) console.log("KATEX ERR", r.id, errors);
  }
  await browser.close();
  fs.writeFileSync(path.join(OUT, "_render_report.json"), JSON.stringify(report, null, 1));
  console.log(`rendered ${report.length}, with katex errors: ${report.filter((x) => x.katex_errors.length).length}`);
})();
