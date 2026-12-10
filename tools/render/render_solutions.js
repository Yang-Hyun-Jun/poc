// 각 문항 디렉토리의 solution.md -> solution.html / solution.png
// usage: node render_solutions.js <problems_dir>
const fs = require("fs"), path = require("path"), url = require("url");
const katex = require("katex"), puppeteer = require("puppeteer-core");
const DIR = process.argv[2];
const CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome";
const CSS = url.pathToFileURL(require.resolve("katex/dist/katex.min.css")).href;
const esc = (s) => s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
function tex(t, d, errs) {
  try { return katex.renderToString(t, { displayMode: d, throwOnError: true, strict: "ignore" }); }
  catch (e) { errs.push(e.message.slice(0, 150)); return katex.renderToString(t, { displayMode: d, throwOnError: false, strict: "ignore" }); }
}
function inline(s, errs) {
  let out = "", i = 0, m; const re = /\$\$([\s\S]+?)\$\$|\$([^$]+?)\$/g;
  while ((m = re.exec(s))) { out += esc(s.slice(i, m.index)); out += m[1] !== undefined ? tex(m[1], true, errs) : tex(m[2], false, errs); i = re.lastIndex; }
  return out + esc(s.slice(i));
}
function body(md, errs) {
  // $$..$$ 가 여러 줄에 걸칠 수 있으므로 먼저 블록으로 묶는다
  const lines = md.replace(/\r/g, "").split("\n"); const blocks = []; let buf = null;
  for (const l of lines) {
    if (buf !== null) { buf.push(l); if (l.includes("$$")) { blocks.push(buf.join("\n")); buf = null; } continue; }
    if ((l.match(/\$\$/g) || []).length === 1) { buf = [l]; continue; }
    blocks.push(l);
  }
  if (buf) blocks.push(buf.join("\n"));
  return blocks.map((l) => {
    if (!l.trim()) return '<div class="gap"></div>';
    const ind = (l.match(/^\s*/)[0].length);
    let cls = "ln";
    if (/^\d{1,2}\. 출제의도/.test(l)) cls += " intent";
    if (/^정답풀이/.test(l)) cls += " head";
    if (/^정답 /.test(l.trim())) cls += " ans";
    if (/^\[그림:/.test(l.trim())) cls += " fig";
    return `<div class="${cls}" style="padding-left:${ind * 0.6}em">${inline(l.trim(), errs)}</div>`;
  }).join("");
}
(async () => {
  const dirs = fs.readdirSync(DIR).filter((d) => fs.existsSync(path.join(DIR, d, "solution.md")));
  const b = await puppeteer.launch({ executablePath: CHROME, headless: true });
  const p = await b.newPage(); await p.setViewport({ width: 840, height: 800, deviceScaleFactor: 2 });
  const report = [];
  for (const d of dirs) {
    const errs = [];
    const md = fs.readFileSync(path.join(DIR, d, "solution.md"), "utf8");
    const html = `<!DOCTYPE html><html><head><meta charset="utf-8"><link rel="stylesheet" href="${CSS}"><style>
body{margin:0;background:#fff}#card{width:760px;padding:28px 32px;font-family:"AppleMyungjo","Apple SD Gothic Neo",serif;font-size:18px;line-height:1.85;color:#111}
.meta{font-family:"Apple SD Gothic Neo",sans-serif;font-size:13px;color:#666;border-bottom:1px solid #ddd;padding-bottom:6px;margin-bottom:12px}
.intent{font-weight:600}.head{font-weight:700;margin-top:6px}.ans{text-align:right;font-weight:700;margin-top:10px}.gap{height:8px}
.fig{margin:6px 0;padding:8px 10px;background:#f4f4f4;border-left:3px solid #999;font-family:"Apple SD Gothic Neo",sans-serif;font-size:14px;line-height:1.6}
.katex-display{margin:4px 0}</style></head><body><div id="card"><div class="meta">${esc(d)} · 해설</div>${body(md, errs)}</div></body></html>`;
    const hp = path.join(DIR, d, "solution.html"); fs.writeFileSync(hp, html);
    await p.goto(url.pathToFileURL(path.resolve(hp)).href, { waitUntil: "load" });
    await p.evaluate(() => document.fonts.ready);
    await (await p.$("#card")).screenshot({ path: path.join(DIR, d, "solution.png") });
    report.push({ dir: d, katex_errors: errs }); if (errs.length) console.log("KATEX ERR", d, errs);
  }
  await b.close();
  fs.writeFileSync(path.join(DIR, "_solution_render_report.json"), JSON.stringify(report, null, 1));
  console.log(`rendered ${report.length}, with katex errors: ${report.filter((r) => r.katex_errors.length).length}`);
})();
