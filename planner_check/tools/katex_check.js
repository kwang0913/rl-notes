// usage: node katex_check.js file.md  -> prints math spans that fail to parse (KaTeX, throwOnError)
const katex = require('katex');
const fs = require('fs');
const src = fs.readFileSync(process.argv[2], 'utf8');
let text = src.replace(/```[\s\S]*?```/g, m => m.replace(/[^\n]/g, ' '));
let bad = 0, n = 0;
const lineOf = idx => src.slice(0, idx).split('\n').length;
const tryRender = (tex, display, idx) => {
  n++;
  const t = tex.replace(/\\tag\{NEW\}/g, '\\tag{0}');
  try { katex.renderToString(t, { displayMode: display, throwOnError: true, strict: 'ignore', trust: false }); }
  catch (e) { bad++; console.log(`L${lineOf(idx)}: ${e.message.split('\n')[0].slice(0, 160)} :: ${tex.slice(0, 120).replace(/\n/g, ' ')}`); }
};
const disp = /\\\[([\s\S]*?)\\\]/g; let m;
while ((m = disp.exec(text))) tryRender(m[1], true, m.index);
const textNoDisp = text.replace(/\\\[[\s\S]*?\\\]/g, s => s.replace(/[^\n]/g, ' '));
const inl = /\\\(([\s\S]*?)\\\)/g;
while ((m = inl.exec(textNoDisp))) tryRender(m[1], false, m.index);
console.log(`spans=${n} errors=${bad}`);
