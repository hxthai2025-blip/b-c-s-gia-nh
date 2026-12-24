// Gộp nội dung trong src/ thành data/data.js.  Chạy: npm i && npm run build
// Thêm --report để xem từ chưa có nghĩa, từ chưa có câu ví dụ và chữ đa âm cần soát.
import fs from 'node:fs';
import { pinyin } from 'pinyin-pro';

const src = new URL('../src/', import.meta.url);
const read = f => fs.readFileSync(new URL(f, src), 'utf8').split('\n').filter(l => l.trim());
const report = process.argv.includes('--report');
const HAN = /\p{Script=Han}/u;

/* ---- pinyin dạng số (ni3) -> dạng dấu (nǐ) ---- */
const MARK = { a: 'āáǎà', e: 'ēéěè', i: 'īíǐì', o: 'ōóǒò', u: 'ūúǔù', ü: 'ǖǘǚǜ' };
function mark(s) {
  const m = s.match(/^([A-Za-zü:]+)([1-5])$/);
  if (!m) return s;
  const b = m[1].replace(/v|u:/g, 'ü'), t = +m[2];
  if (t === 5) return b;
  const l = b.toLowerCase();
  const v = l.includes('a') ? 'a' : l.includes('e') ? 'e' : l.includes('ou') ? 'o' : [...l].reverse().find(c => c in MARK);
  return b.replace(new RegExp(v, 'i'), c => (c === c.toLowerCase() ? MARK[v][t - 1] : MARK[v][t - 1].toUpperCase()));
}
const markAll = s => s.split(' ').map(mark);
const chars = s => [...s];
const proArr = z => pinyin(z, { type: 'array' });

/* ---- Từ điển ---- */
const dict = new Map(); // chữ -> [âm tiết, ...]
const words = [];
const meanings = ['nghia-1-2.txt', 'nghia-3.txt', 'nghia-4.txt'].flatMap(read).flatMap(l => l.split('|')).filter(Boolean).map(x => x.split('='));
function sandhi(zh, syl) { // 一 và 不 biến điệu theo âm sau
  const pro = proArr(zh);
  return syl.map((s, i) => ('一不'.includes(chars(zh)[i]) && zh.length > 1 && pro[i] ? pro[i] : s));
}
function addWord(zh, num, vi, level) {
  const syl = sandhi(zh, markAll(num));
  words.push([zh, syl.join(' '), vi, level]);
  (dict.get(zh) || dict.set(zh, []).get(zh)).push(syl);
}
read('hsk-words.tsv').forEach((l, i) => {
  const [level, zh0, p] = l.split('\t'); const zh = zh0.trim();
  if (meanings[i]?.[0] !== zh) throw new Error(`Lệch nghĩa ở dòng ${i + 1}: ${zh} / ${meanings[i]?.[0]}`);
  addWord(zh, p, meanings[i][1], +level);
});
const HSK = words.length;
for (const l of read('tu-them.txt')) { const [zh, p, vi] = l.split('|'); addWord(zh, p, vi, 0); }

/* ---- Tách từ: ít mảnh nhất; dấu cách trong nguồn là ranh giới bắt buộc ---- */
const unknown = new Map(), diff = new Set(), ambiguous = [];
function cut(s) {
  const c = chars(s), n = c.length, best = Array(n + 1).fill(null); best[0] = [0, null];
  for (let i = 0; i < n; i++) if (best[i]) for (let k = 1; k <= Math.min(6, n - i); k++) {
    const w = c.slice(i, i + k).join('');
    const cost = dict.has(w) ? 1 : k === 1 ? (HAN.test(w) ? 5 : 1) : 0;
    if (!cost) continue;
    if (!best[i + k] || best[i][0] + cost <= best[i + k][0]) best[i + k] = [best[i][0] + cost, i];
  }
  if (report) { // đếm số cách tách cùng chi phí
    const ways = Array(n + 1).fill(0); ways[0] = 1;
    for (let i = 0; i < n; i++) for (let k = 1; k <= Math.min(6, n - i); k++) {
      const w = c.slice(i, i + k).join(''), cost = dict.has(w) ? 1 : k === 1 ? (HAN.test(w) ? 5 : 1) : 0;
      if (cost && best[i] && best[i][0] + cost === best[i + k]?.[0]) ways[i + k] += ways[i];
    }
    if (ways[n] > 1) ambiguous.push(s);
  }
  const out = []; for (let e = n; e > 0; e = best[e][1]) out.unshift(c.slice(best[e][1], e).join(''));
  return out;
}
const sents = [];
/** Trả về chỉ số câu; mỗi câu = [[từ, pinyin]..., nghĩa]. */
function sentence(raw, vi) {
  const toks = raw.split(' ').filter(Boolean).flatMap(cut);
  const plain = toks.join(''), pro = proArr(plain);
  if (pro.length !== chars(plain).length) throw new Error('Lệch pinyin: ' + plain);
  let at = 0;
  const out = toks.map(w => {
    const from = at; at += chars(w).length;
    if (!HAN.test(w)) return [w];
    const d = dict.get(w), len = chars(w).length;
    if (!d) unknown.set(w, plain);
    let syl;
    if (d && len > 1) syl = d[0].map((s, i) => ('一不'.includes(chars(w)[i]) ? pro[from + i] : s));
    else if (OVER[w]) syl = [OVER[w](plain, from)];
    else if (d && !'一不'.includes(w)) { syl = d[0]; if (syl[0].toLowerCase() !== pro[from]) diff.add(`${w} dùng ${syl[0]}, thư viện ${pro[from]}: ${plain}`); }
    else syl = [w === '一' && plain[from + 1] === '斤' ? 'yì' : pro[from]];
    if ('一不'.includes(w)) diff.add(`${w} ${syl[0]}: ${plain.slice(from, from + 3)}`);
    return [w, syl.join(' ')];
  });
  sents.push([out, vi]);
  return sents.length - 1;
}
// Chữ đơn mà thư viện hay đọc sai: quyết định theo ngữ cảnh.
const after = (s, i) => s.slice(i), before = (s, i) => s.slice(0, i);
const OVER = {
  得: (s, i) => /^得过/.test(after(s, i)) ? 'dé' : /^得(走|请|有|修|去)/.test(after(s, i)) || /都$/.test(before(s, i)) ? 'děi' : 'de',
  地: (s, i) => (/在$/.test(before(s, i)) || /^地里/.test(after(s, i)) ? 'dì' : 'de'),
  只: (s, i) => (/[一两三几这那]$/.test(before(s, i)) ? 'zhī' : 'zhǐ'),
  假: (s, i) => (/天$/.test(before(s, i)) ? 'jià' : 'jiǎ'),
  长: (s, i) => (/^长满/.test(after(s, i)) ? 'zhǎng' : 'cháng'),
  还: (s, i) => (/^还你钱/.test(after(s, i)) ? 'huán' : 'hái'),
  过: (s, i) => (/^过(马|得)/.test(after(s, i)) ? 'guò' : 'guo'),
  个: (s, i) => (i ? 'ge' : 'gè'), 重: () => 'zhòng',
};

/* ---- Bài học ---- */
const talks = {}; let cur;
for (const l of read('hoi-thoai.txt')) {
  if (l.startsWith('#')) { const [lv, title] = l.slice(2).split('|'); cur = talks[title] = { level: +lv, title, lines: [] }; }
  else { const [zh, vi] = l.split('|'); cur.lines.push(sentence(zh, vi)); }
}
const grammar = read('ngu-phap.txt').map(l => {
  const [id, lv, title, note, ex] = l.split('|');
  return { id, level: +lv, title, note, ex: ex.split(';').map(e => { const [zh, vi] = e.split('='); return sentence(zh, vi); }) };
});
const gi = id => { const i = grammar.findIndex(g => g.id === id); if (i < 0) throw new Error('Không có ngữ pháp ' + id); return i; };
const slug = s => s.normalize('NFD').replace(/\p{M}/gu, '').replace(/đ/gi, 'd').toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
const lessons = read('lo-trinh.txt').map(l => {
  const [lv, title, g] = l.split('|'), t = talks[title];
  if (!t || t.level !== +lv) throw new Error('Lộ trình sai: ' + l);
  t.used = true;
  return { id: slug(title), level: +lv, title, lines: t.lines, grammar: (g || '').split(',').filter(Boolean).map(gi) };
});
for (const t of Object.values(talks)) if (!t.used) throw new Error('Bài chưa có trong lộ trình: ' + t.title);
for (const [i, g] of grammar.entries()) if (!lessons.some(l => l.grammar.includes(i))) throw new Error('Ngữ pháp chưa gắn bài: ' + g.id);

/* ---- Từ trọng tâm của mỗi bài: ưu tiên từ chưa dạy, đúng cấp ---- */
const wordAt = (zh, py) => { // chọn đúng mục từ khi một chữ có nhiều nghĩa
  const c = words.map((w, i) => i).filter(i => words[i][0] === zh);
  return c.find(i => words[i][1] === py) ?? c[0];
};
const taught = new Set();
for (const l of lessons) {
  const ids = [...new Set(l.lines.flatMap(s => sents[s][0]).filter(t => t[1]).map(t => wordAt(t[0], t[1])))].filter(i => i < HSK && !taught.has(i));
  l.words = ids.sort((a, b) => (words[b][3] === l.level) - (words[a][3] === l.level) || words[a][3] - words[b][3]).slice(0, 10);
  l.words.forEach(i => taught.add(i));
}

/* ---- Truyện đọc, phản xạ ---- */
const stories = [];
for (const l of read('truyen.txt')) {
  const st = stories.at(-1);
  if (l.startsWith('#')) { const [lv, zh, vi] = l.slice(2).split('|'); stories.push({ id: slug(vi), level: +lv, zh, vi, lines: [], ask: [] }); }
  else if (l.startsWith('?')) st.ask.push(l.slice(2).split('|'));
  else { const [zh, vi] = l.split('|'); st.lines.push(sentence(zh, vi)); }
}
const reflex = read('phan-xa.txt').map(l => { const [lv, q, qv, a, av] = l.split('|'); return [+lv, sentence(q, qv), sentence(a, av)]; });

/* ---- Câu ví dụ cho từng từ: câu soạn riêng, nếu không thì câu ngắn nhất có chứa từ ---- */
const forced = new Map(); // "对:2" ở cột 3 = gắn câu cho mục 对 thứ hai
for (const l of read('vi-du.txt')) {
  const [zh, vi, to] = l.split('|'), s = sentence(zh, vi);
  if (to) { const [w, n] = to.split(':'); forced.set(words.map((x, i) => i).filter(i => words[i][0] === w)[n - 1], s); }
}
const noEx = [];
const firstByWord = new Map();
sents.forEach(([toks], s) => toks.forEach(t => {
  if (!t[1]) return;
  const w = wordAt(t[0], t[1]), len = toks.length, lv = Math.max(...toks.filter(x => x[1]).map(x => words[wordAt(x[0], x[1])]?.[3] || 0));
  const rank = (len < 4 ? 30 : len) + Math.max(0, lv - (words[w]?.[3] || 0)) * 6, old = firstByWord.get(w);
  if (!old || rank < old[1]) firstByWord.set(w, [s, rank]);
}));
words.forEach((w, i) => { const e = forced.has(i) ? [forced.get(i)] : firstByWord.get(i); if (e) w.push(e[0]); else if (i < HSK) noEx.push(w[0]); });

/* ---- Cặp thanh điệu lấy từ từ vựng hai âm tiết ---- */
const toneOf = s => { for (const v of Object.values(MARK)) for (let t = 0; t < 4; t++) if (s.toLowerCase().includes(v[t])) return t + 1; return 5; };
const pairs = {};
words.slice(0, HSK).forEach((w, i) => {
  const s = w[1].split(' ');
  if (s.length !== 2 || w[0].length !== 2 || w[3] > 3 || /[一不]/.test(w[0])) return;
  const k = `${toneOf(s[0])}${toneOf(s[1])}`; (pairs[k] ||= []).length < 6 && pairs[k].push(i);
});

/* ---- Bảng chữ -> âm không dấu để so giọng nói ---- */
const syl = {};
for (const c of new Set(words.map(w => w[0]).join('') + sents.flatMap(s => s[0].map(t => t[0])).join(''))) if (HAN.test(c)) syl[c] = pinyin(c, { toneType: 'none' });

const data = { hsk: HSK, words, sents, lessons, grammar, stories, reflex, pairs, syl };
fs.mkdirSync(new URL('../data/', import.meta.url), { recursive: true });
fs.writeFileSync(new URL('../data/data.js', import.meta.url), 'window.DATA=' + JSON.stringify(data) + ';\n');
console.log(`${HSK} từ HSK, ${words.length - HSK} từ thêm, ${lessons.length} bài, ${grammar.length} ngữ pháp, ${stories.length} truyện, ${reflex.length} phản xạ, ${sents.length} câu; dạy trong bài: ${taught.size} từ; thiếu ví dụ: ${noEx.length}`);
if (unknown.size) console.log('CHƯA CÓ NGHĨA:', unknown.size);
if (report) {
  console.log([...unknown].map(([w, s]) => `${w} ← ${s}`).join('\n'));
  console.log('\nTHIẾU VÍ DỤ:', noEx.join(' '));
  fs.writeFileSync(new URL('../node_modules/.amb.txt', import.meta.url), ambiguous.map(s => cut(s).join(' ')).join('\n'));
  fs.writeFileSync(new URL('../node_modules/.diff.txt', import.meta.url), [...diff].sort().join('\n'));
  fs.writeFileSync(new URL('../node_modules/.cut.txt', import.meta.url), sents.map(s => s[0].map(t => t[1] ? `${t[0]}(${t[1].replace(/ /g, '')})` : t[0]).join(' ')).join('\n'));
}
