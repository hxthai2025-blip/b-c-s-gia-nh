// Bộ máy bài tập: trộn nhiều dạng câu, làm sai thì gặp lại ở cuối.
import { W, SENT, HSK, S, L, btn, ico, screen, topbar, esc, shuffle, sample, line, text, vi, say, wordSay, joinPy, tint, find, toneOf, speakBox, gain, Rec, spk } from './core.js';

const han = si => SENT[si][0].filter(t => t[1]);
const near = (i, key) => { // phương án nhiễu cùng cấp, khác chữ, khác nghĩa, khác âm
  const pool = W.map((w, j) => j).filter(j => j < HSK && j !== i && Math.abs(W[j][3] - W[i][3]) <= 1 && W[j][0] !== W[i][0] && W[j][2] !== W[i][2] && W[j][1] !== W[i][1]
    && (key !== 'len' || Math.abs(W[j][0].length - W[i][0].length) <= 1));
  return sample(pool, 3);
};
const MARKS = 'āáǎà ēéěè īíǐì ōóǒò ūúǔù ǖǘǚǜ'.split(' ').map(g => [...g]);
function retone(py) { // đổi thanh của một âm tiết để tạo phương án sai
  const syl = py.split(' '), at = syl.map((s, i) => i).filter(i => toneOf(syl[i]) < 5);
  const out = new Set();
  for (let n = 0; n < 60 && out.size < 3; n++) {
    const i = at[Math.random() * at.length | 0], c = [...syl];
    c[i] = [...c[i]].map(ch => { const g = MARKS.find(m => m.includes(ch)); return g ? g[(g.indexOf(ch) + 1 + (Math.random() * 3 | 0)) % 4] : ch; }).join('');
    if (c.join(' ') !== py) out.add(c.join(' '));
  }
  return [...out];
}
export const canOrder = si => { const n = han(si).length; return n >= 3 && n <= 10; };

/* ---------- Các dạng câu. ok(x) trả lời đúng/sai; mỗi dạng tự vẽ phần thân ---------- */
const choice = (ask, opts, good, fmt, after, play) => ({ ask, opts, good, fmt, after, play });
const wordCard = i => `<div class="ans"><div class="zh lg" lang="zh-CN">${tint(W[i][0], W[i][1])}</div><div class="py">${joinPy(W[i][1])}</div><div>${esc(W[i][2])}</div></div>`;
const make = {
  hear: i => choice(`<p class="ask">Bạn nghe thấy từ nào?</p>${spk(wordSay(i), undefined, 'Nghe lại')}`, shuffle([i, ...near(i)]), i, j => esc(W[j][2]), () => wordCard(i), () => say(wordSay(i))),
  mean: i => choice(`<p class="ask">Chọn từ có nghĩa là</p><h3 class="prompt">${esc(W[i][2])}</h3>`, shuffle([i, ...near(i, 'len')]), i, j => `<span class="zh" lang="zh-CN">${W[j][0]}</span> <span class="py">${joinPy(W[j][1])}</span>`, () => wordCard(i)),
  read: i => choice(`<p class="ask">Từ này nghĩa là gì?</p><div class="zh xl" lang="zh-CN">${W[i][0]}</div>`, shuffle([i, ...near(i)]), i, j => esc(W[j][2]), () => wordCard(i)),
  tone: i => { const o = shuffle([W[i][1], ...retone(W[i][1])]); return choice(`<p class="ask">Nghe và chọn thanh điệu đúng</p><div class="zh lg" lang="zh-CN">${W[i][0]}</div>${spk(wordSay(i), 0.7, 'Nghe lại')}`, o, W[i][1], p => `<span class="py big">${joinPy(p)}</span>`, () => wordCard(i), () => say(wordSay(i), 0.7)); },
  sent: si => { const lv = L.find(l => l.lines.includes(si))?.level, pool = lv ? L.filter(l => l.level === lv).flatMap(l => l.lines) : SENT.map((s, k) => k); const o = shuffle([si, ...sample(pool.filter(k => k !== si && Math.abs(vi(k).length - vi(si).length) < 14 && vi(k) !== vi(si)), 2)]); return choice(`<p class="ask">Nghe câu và chọn nghĩa đúng</p><div class="row mid">${spk(text(si), undefined, 'Nghe lại')}${spk(text(si), 0.55, 'Chậm')}</div>`, o, si, k => esc(vi(k)), () => `<div class="ans">${line(si, { py: true })}</div>`, () => say(text(si))); },
  gap: ([si, k]) => { const [zh, py] = SENT[si][0][k], i = find(zh, py); return choice(`<p class="ask">Chọn từ còn thiếu</p>${line(si, { py: false, hide: k })}<p class="mute">${esc(vi(si))}</p>`, shuffle([i, ...near(i, 'len')]), i, j => `<span class="zh" lang="zh-CN">${W[j][0]}</span> <span class="py">${joinPy(W[j][1])}</span>`, () => `<div class="ans">${line(si, { py: true })}</div>`); },
  ask: ([q, a, b, c]) => choice(`<p class="ask">Theo truyện vừa đọc</p><h3 class="prompt">${esc(q)}</h3>`, shuffle([a, b, c]), a, x => esc(x), () => ''),
};

/** items: [dạng, dữ liệu]. exam = không báo đúng sai tới cuối. */
export function runQuiz(items, { back, title = 'Luyện tập', exam = false, onEnd }) {
  const queue = items.map(([t, d]) => ({ t, d })), total = queue.length, log = [];
  let at = 0, right = 0;
  const next = () => { at++; step(); };
  const mark = (q, ok) => {
    if (!q.again) { log.push([q, ok]); if (ok) right++; }
    if (ok && !q.again) gain(2);
    if (!ok && !q.again && !exam) queue.push({ ...q, again: true });
  };
  const foot = (ok, html) => `<div class="feedback ${ok ? 'good' : 'bad'}" role="status"><div><b>${ok ? 'Đúng rồi!' : 'Chưa đúng'}</b>${html}</div>${btn('Tiếp tục', next, 'primary wide', 'id="next"')}</div>`;
  function step() {
    const q = queue[at];
    if (!q) return onEnd({ right, total, pct: Math.round(100 * right / (total || 1)), wrong: log.filter(x => !x[1]).map(x => x[0]) });
    const head = topbar(title, back, at / queue.length) + (q.again ? '<p class="tag">Làm lại câu sai</p>' : exam ? `<p class="tag">Câu ${at + 1}/${total}</p>` : '');
    if (q.t === 'order') return order(q, head);
    if (q.t === 'say') {
      screen(`${head}<div class="card mid"><p class="ask">Nói câu này bằng tiếng Trung</p>${line(q.d, { py: true })}<p class="mute">${esc(vi(q.d))}</p>${speakBox(text(q.d), { onOk: () => { q.ok = true; } })}</div>
        <div class="dock">${btn('Tiếp tục', () => { log.push([q, true]); right++; next(); }, 'primary wide', 'id="next"')}</div>`);
      return;
    }
    const c = make[q.t](q.d);
    const draw = pick => {
      const done = pick !== undefined;
      screen(`${head}<div class="card mid">${c.ask}</div><div class="opts">${c.opts.map((o, n) => btn(`<span class="key">${n + 1}</span><span>${c.fmt(o)}</span>`, () => {
        const ok = o === c.good; mark(q, ok); if (exam) return next(); draw(o); if (c.play && !ok) c.play();
      }, `opt ${done ? (o === c.good ? 'good' : o === pick ? 'bad' : 'off') : ''}`, done ? 'disabled' : '')).join('')}</div>${done ? foot(pick === c.good, c.after()) : ''}`, { keep: done });
      if (done) document.getElementById('next')?.focus();
    };
    draw(); c.play?.();
  }
  function order(q, head) {
    const parts = han(q.d).map(t => [t[0], t[1]]), good = parts.map(p => p[0]).join('');
    let mix = shuffle(parts.map((_, i) => i)); if (mix.map(i => parts[i][0]).join('') === good) mix.reverse();
    const chip = (i, fn) => btn(`<span class="py">${S.py ? joinPy(parts[i][1]) : ''}</span><span class="zh" lang="zh-CN">${parts[i][0]}</span>`, fn, 'chip');
    const draw = (pick, res) => screen(`${head}<div class="card"><p class="ask">Xếp thành câu</p><h3 class="prompt">${esc(vi(q.d))}</h3>
        <div class="slot">${pick.map(i => chip(i, () => res === undefined && draw(pick.filter(p => p !== i)))).join('')}</div></div>
        <div class="bank">${mix.map(i => pick.includes(i) ? `<span class="chip ghost">${parts[i][0]}</span>` : chip(i, () => draw([...pick, i]))).join('')}</div>
        ${res === undefined ? `<div class="dock">${btn('Kiểm tra', () => { const ok = pick.map(i => parts[i][0]).join('') === good; mark(q, ok); if (exam) return next(); draw(pick, ok); say(text(q.d)); }, 'primary wide', pick.length === parts.length ? '' : 'disabled')}</div>`
          : foot(res, `<div class="ans">${line(q.d, { py: true })}</div>`)}`, { keep: pick.length > 0 || res !== undefined });
    draw([]);
  }
  step();
}
document.addEventListener('keydown', e => { // phím 1–4 và Enter trên máy tính
  if (/^[1-4]$/.test(e.key) && !/INPUT|SELECT/.test(e.target.tagName)) document.querySelectorAll('.opt:not([disabled])')[e.key - 1]?.click();
});

const gapFrom = (si, only) => { const k = SENT[si][0].findIndex(([zh, py]) => py && only.includes(find(zh, py))); return k < 0 ? null : ['gap', [si, k]]; };
export function lessonQuiz(l) {
  const w = shuffle(l.words), lines = shuffle(l.lines), ord = lines.filter(canOrder), gr = l.grammar.flatMap(g => shuffle(GR(g)).slice(0, 1));
  const items = [
    ...w.slice(0, 3).map(i => ['hear', i]), ...w.slice(3, 5).map(i => ['mean', i]), ...w.slice(5, 6).map(i => ['read', i]),
    ...w.filter(i => W[i][1].split(' ').length > 1).slice(0, 1).map(i => ['tone', i]),
    ...lines.slice(0, 2).map(s => ['sent', s]), ...ord.slice(0, 2).map(s => ['order', s]), ...gr.filter(canOrder).map(s => ['order', s]),
    ...lines.map(s => gapFrom(s, l.words)).filter(Boolean).slice(0, 2),
  ];
  const speak = Rec ? lines.filter(s => text(s).length <= 16).slice(0, 1).map(s => ['say', s]) : [];
  return [...shuffle(items), ...speak];
}
let GR = () => []; export const setGrammar = f => { GR = f; };
export function examQuiz(level, n = 20) {
  const ids = W.map((w, i) => i).filter(i => i < HSK && W[i][3] === level), ls = L.filter(l => l.level === level).flatMap(l => l.lines);
  const w = sample(ids, 20), s = shuffle(ls), k = n / 20;
  const take = (a, m) => a.splice(0, Math.max(1, Math.round(m * k)));
  const gaps = shuffle(SENT.map((x, i) => i).filter(i => SENT[i][0].length >= 5)).map(i => gapFrom(i, w.slice(-8))).filter(Boolean);
  return [...take(w, 5).map(i => ['hear', i]), ...take(s, 4).map(x => ['sent', x]), ...take(w, 4).map(i => ['read', i]), ...take(gaps, 4), ...take(s.filter(canOrder), 3).map(x => ['order', x])];
}
export const wordQuiz = ids => shuffle(sample(ids, 12).map((i, n) => [['hear', 'mean', 'read', W[i][1].includes(' ') ? 'tone' : 'hear'][n % 4], i]));
