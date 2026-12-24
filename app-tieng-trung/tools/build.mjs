// Gộp dữ liệu trong src/ thành data/data.js.  Chạy: npm i && node tools/build.mjs
import fs from 'node:fs';
import { pinyin } from 'pinyin-pro';
const src = new URL('../src/', import.meta.url);
const read = f => fs.readFileSync(new URL(f, src), 'utf8').split('\n').filter(l => l.trim());

const marks = { a: 'āáǎà', e: 'ēéěè', i: 'īíǐì', o: 'ōóǒò', u: 'ūúǔù', ü: 'ǖǘǚǜ' };
function syl(s) {
  const m = s.match(/^([A-Za-z:]+)([1-5])$/);
  if (!m) return s;
  let b = m[1].replace(/v|u:/g, 'ü');
  const t = +m[2];
  if (t === 5) return b;
  const l = b.toLowerCase();
  const v = l.includes('a') ? 'a' : l.includes('e') ? 'e' : l.includes('ou') ? 'o'
    : [...l].reverse().find(c => c in marks);
  return b.replace(new RegExp(v, 'i'), c => (c === c.toUpperCase() ? marks[v][t - 1].toUpperCase() : marks[v][t - 1]));
}
const py = s => s.replace(/\br5\b/g, 'r').split(' ').map(syl).join(' ').replace(/ r\b/g, 'r');

const meanings = ['nghia-1-2.txt', 'nghia-3.txt', 'nghia-4.txt']
  .flatMap(read).flatMap(l => l.split('|')).filter(Boolean).map(x => x.split('='));
const words = read('hsk-words.tsv').map((l, i) => {
  const [level, zh0, p] = l.split('\t'); const zh = zh0.trim();
  if (meanings[i]?.[0] !== zh) throw new Error(`Lệch nghĩa ở dòng ${i + 1}: ${zh} / ${meanings[i]?.[0]}`);
  return [zh, py(p), meanings[i][1], +level];
});

// pinyin-pro đọc một số âm nhẹ và chữ đa âm chưa đúng khẩu ngữ: sửa lại theo cụm.
const FIX = [['diǎn ér', 'diǎnr'], ['diǎn er', 'diǎnr'], ['kòng er', 'kòngr'], ['bà ba zuò', 'bà ba zuò'],
  ['dǔ dé', 'dǔ de'], ['dōu dé', 'dōu děi'], ['duō shǎo', 'duō shao'], ['dōng xī', 'dōng xi'], ['yī fu', 'yī fu'],
  ['xiè xiè', 'xiè xie'], ['míng zì', 'míng zi'], ['péng yǒu', 'péng you'], ['shí hòu', 'shí hou'],
  ['gào sù', 'gào su'], ['shū fú', 'shū fu'], ['yì sī', 'yì si'], ['kù zǐ', 'kù zi'], ['jiǎo zǐ', 'jiǎo zi'],
  ['zhè ge', 'zhè ge'], ['gè rén', 'ge rén'], ['yí gè', 'yí ge'], ['dǎ gè', 'dǎ ge']];
const say = z => FIX.reduce((s, [a, b]) => s.replaceAll(a, b),
  pinyin(z, { nonZh: 'consecutive' }).replace(/\s+([，。！？、])/g, '$1'));
const dialogs = [];
for (const l of read('hoi-thoai.txt')) {
  if (l.startsWith('#')) { const [lv, title] = l.slice(2).split('|'); dialogs.push({ level: +lv, title, lines: [] }); }
  else { const [zh, vi] = l.split('|'); dialogs.at(-1).lines.push([zh, say(zh), vi]); }
}
const grammar = read('ngu-phap.txt').map(l => {
  const [lv, title, note, ex] = l.split('|');
  return { level: +lv, title, note, examples: ex.split(';').map(e => {
    const [spaced, vi] = e.split('=');
    return { parts: spaced.split(' '), py: say(spaced.replaceAll(' ', '')), vi };
  }) };
});

// Bảng chữ -> âm tiết (không thanh điệu) để so kết quả nhận giọng nói theo âm.
const chars = {};
const all = words.map(w => w[0]).join('') + dialogs.flatMap(d => d.lines.map(x => x[0])).join('');
for (const c of new Set(all)) if (/\p{Script=Han}/u.test(c)) chars[c] = pinyin(c, { toneType: 'none' });

fs.writeFileSync(new URL('../data/data.js', import.meta.url),
  'window.DATA=' + JSON.stringify({ words, dialogs, grammar, chars }) + ';\n');
console.log(words.length, 'từ,', dialogs.length, 'hội thoại,', grammar.length, 'điểm ngữ pháp');
