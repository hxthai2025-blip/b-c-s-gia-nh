import { W, HSK, SENT, L, G, ST, RX, TP, S, STEPS, GAP, save, replaceState, day, today, gain, active, streak, lessonDone, learn, $, esc, shuffle, sample, ico, btn, screen, topbar, sheet, closeSheet, toast,
  joinPy, tint, find, line, text, vi, setWordSheet, voices, voice, pickVoice, wordSay, say, spk, playAll, voiceNote, Rec, hear, record, stopRecord, stopAll, compare, speakBox, on } from './core.js';
import { runQuiz, lessonQuiz, examQuiz, wordQuiz, canOrder, setGrammar } from './quiz.js';
import { contour, shape, MODEL } from './tone.js';

setGrammar(i => G[i].ex);
const LV = [1, 2, 3, 4];
const LVNAME = { 1: 'Làm quen', 2: 'Đời sống hằng ngày', 3: 'Tự xoay xở', 4: 'Nói chuyện sâu hơn' };
const go = h => { if (location.hash === h) route(); else location.hash = h; };
const byId = id => L.find(l => l.id === id);
const chips = (list, cur, fn) => `<div class="chips">${list.map(([v, t]) => btn(t, () => fn(v), v === cur ? 'on' : '', `aria-pressed="${v === cur}"`)).join('')}</div>`;
const toggles = re => `<div class="chips">${btn('Pinyin', () => { S.py = !S.py; save(); re(); }, S.py ? 'on' : '', `aria-pressed="${S.py}"`)}${btn('Nghĩa', () => { S.vi = !S.vi; save(); re(); }, S.vi ? 'on' : '', `aria-pressed="${S.vi}"`)}</div>`;
const finish = (title, body, buttons, pct = 100) => screen(`<div class="done"><div class="seal ${pct < 60 ? 'try' : ''}" lang="zh-CN">${pct < 60 ? '加油' : '好'}</div><h2>${title}</h2>${body}<div class="stack">${buttons}</div></div>`);

/* ================= Học: lộ trình ================= */
const due = () => Object.keys(S.srs).filter(i => S.srs[i].due <= day()).map(Number);
const freshLeft = () => Math.max(0, S.perDay - (S.days[day()]?.fresh || 0));
// Thứ tự xáo cố định để không học dồn các từ cùng vần.
const freshWords = () => W.map((w, i) => i).filter(i => i < HSK && W[i][3] >= S.level && !S.srs[i]).sort((a, b) => W[a][3] - W[b][3] || (a * 7919 % 1201) - (b * 7919 % 1201));
const nextLesson = () => L.find(l => l.level >= S.level && !lessonDone(l)) || L.find(l => !lessonDone(l));
let openLevel = 0;
function home() {
  const n = nextLesson(), d = due(), xp = S.days[day()]?.xp || 0, st = streak(), first = !Object.values(S.days).some(x => x.xp);
  const names = ['CN', 'T2', 'T3', 'T4', 'T5', 'T6', 'T7'], open = openLevel || n?.level || 1;
  const started = n && S.les[n.id];
  screen(`<header class="hero"><div class="row between"><h1>Nói Tiếng Trung</h1><a class="iconbtn" href="#cai-dat" aria-label="Cài đặt">${ico('gear')}</a></div>
      <div class="week" aria-label="Bảy ngày gần đây">${[-6, -5, -4, -3, -2, -1, 0].map(o => { const x = new Date(); x.setDate(x.getDate() + o); return `<span class="${active(o) ? 'hit' : ''} ${o ? '' : 'now'}"><i>${active(o) ? ico('check') : ''}</i>${names[x.getDay()]}</span>`; }).join('')}</div>
      <p>${st ? `<b>${st} ngày liên tiếp</b> · ` : ''}Hôm nay ${xp}/${S.goal} điểm${xp >= S.goal ? ' — đạt mục tiêu!' : ''}</p></header>
    ${voiceNote()}
    ${first ? `<div class="note"><b>Mới bắt đầu?</b> Cứ học từ Bài 1. Nếu đã biết một ít, <a href="#xep-lop">làm bài xếp lớp 3 phút</a> để vào đúng cấp.</div>` : ''}
    ${n ? `<a class="next" href="#bai/${n.id}"><span class="mute2">${started ? 'Học tiếp' : 'Bài tiếp theo'} · HSK ${n.level}</span><b>Bài ${L.indexOf(n) + 1}. ${esc(n.title)}</b><span class="go">${started ? 'Tiếp tục' : 'Bắt đầu'} ${ico('next')}</span></a>` : '<div class="note">Bạn đã học hết 60 bài. Giữ nhịp bằng ôn từ, phản xạ và trò chuyện thật.</div>'}
    <div class="duo">
      <a class="mini" href="#on-tu"><b>${d.length}</b><span>từ cần ôn</span></a>
      <a class="mini" href="#tu-moi"><b>${Math.min(freshLeft(), freshWords().length)}</b><span>từ mới hôm nay</span></a>
      <a class="mini" href="#phan-xa"><b>${today().talk}</b><span>câu đã nói hôm nay</span></a>
    </div>
    ${LV.map(lv => { const ls = L.filter(l => l.level === lv), k = ls.filter(lessonDone).length; return `<details class="level" ${lv === open ? 'open' : ''}><summary><span><b>HSK ${lv}</b> ${LVNAME[lv]}</span><span class="mute">${k}/${ls.length}</span></summary>
      <ol class="path">${ls.map(l => { const p = S.les[l.id] || {}, c = STEPS.filter(([s]) => p[s] || (s === 'g' && !l.grammar.length)).length, dn = lessonDone(l); return `<li class="${dn ? 'dn' : ''} ${l === n ? 'cur' : ''}"><a href="#bai/${l.id}"><span class="dot">${dn ? ico('check') : L.indexOf(l) + 1}</span><span><b>${esc(l.title)}</b><small>${dn ? 'Đã xong' + (p.x ? ` · ${p.x}%` : '') : Object.keys(p).length ? `Đang học · ${c}/5 bước` : `${l.words.length} từ mới${l.grammar.length ? ' · ' + esc(G[l.grammar[0]].title.split(' — ')[0]) : ''}`}</small></span></a></li>`; }).join('')}</ol></details>`; }).join('')}`, { nav: true });
  document.querySelectorAll('details.level').forEach((x, i) => x.addEventListener('toggle', () => { if (x.open) openLevel = i + 1; }));
}

/* ---- Một bài học: năm bước ---- */
const stepsOf = l => STEPS.filter(([k]) => k !== 'g' || l.grammar.length);
function mark(l, k, v = 1) { const p = S.les[l.id] ||= {}; if (!p[k]) gain(5); p[k] = Math.max(p[k] || 0, v); save(); }
const after = (l, k) => { const s = stepsOf(l), n = s[s.findIndex(x => x[0] === k) + 1]; go(n ? `#bai/${l.id}/${n[0]}` : `#bai/${l.id}`); };
function lesson(id, step) {
  const l = byId(id); if (!l) return go('#hoc');
  if (step === 'w') return lessonWords(l); if (step === 't') return lessonTalk(l); if (step === 'g' && l.grammar.length) return lessonGrammar(l);
  if (step === 'r') return pickRole(l); if (step === 'x') return runQuiz(lessonQuiz(l), { back: `#bai/${l.id}`, onEnd: r => {
    mark(l, 'x', Math.max(1, r.pct)); l.words.forEach(learn);
    finish(`Đúng ${r.right}/${r.total}`, `<p class="mute">${r.pct >= 80 ? 'Rất chắc! Giờ đóng vai để nói thành câu.' : 'Những câu sai bạn đã làm lại. Nên luyện thêm một lượt nữa.'}</p>`,
      (r.pct >= 80 ? '' : btn('Luyện lại', () => lesson(id, 'x'), 'soft wide')) + btn('Đóng vai hội thoại', () => after(l, 'x'), 'primary wide'), r.pct);
  } });
  const p = S.les[l.id] || {}, st = stepsOf(l), n = st.find(([k]) => !p[k]), i = L.indexOf(l);
  const about = { w: `${l.words.length} từ trong bài`, t: `${l.lines.length} câu, nghe và nhại theo`, g: l.grammar.map(g => G[g].title).join(' · '), x: 'Nghe, chọn, xếp câu, nói', r: 'Nói thay một nhân vật' };
  screen(`${topbar(`Bài ${i + 1}`, '#hoc')}<div class="lead"><h1>${esc(l.title)}</h1><p class="mute">HSK ${l.level} · ${LVNAME[l.level]}</p></div>
    <ol class="steps">${st.map(([k, t]) => `<li class="${p[k] ? 'dn' : n?.[0] === k ? 'cur' : ''}"><a href="#bai/${l.id}/${k}"><span class="dot">${p[k] ? ico('check') : st.findIndex(x => x[0] === k) + 1}</span><span><b>${t}</b><small>${esc(about[k])}</small></span>${ico('next')}</a></li>`).join('')}</ol>
    <div class="dock">${n ? `<a class="button primary wide" href="#bai/${l.id}/${n[0]}">${Object.keys(p).length ? 'Tiếp tục' : 'Bắt đầu'}: ${n[1]}</a>` : L[i + 1] ? `<a class="button primary wide" href="#bai/${L[i + 1].id}">Bài sau: ${esc(L[i + 1].title)}</a>` : ''}</div>`);
}
function wordFace(i, big = 'xl') { return `<div class="zh ${big}" lang="zh-CN">${tint(W[i][0], W[i][1])}</div><div class="py big">${joinPy(W[i][1])}</div>`; }
const example = i => (W[i][4] === undefined ? '' : `<div class="ex">${line(W[i][4], { py: true })}<p class="mute">${esc(vi(W[i][4]))}</p>${spk(text(W[i][4]))}</div>`);
function wordStep(ids, k, { back, end }) {
  const i = ids[k]; if (i === undefined) return end();
  screen(`${topbar('Từ mới', back, k / ids.length)}<div class="card mid">${wordFace(i)}<h3 class="prompt">${esc(W[i][2])}</h3>${speakBox(W[i][0].length > 1 ? W[i][0] : wordSay(i))}${example(i)}</div>
    <div class="dock two">${btn(ico('pen') + 'Viết', () => writeSheet(W[i][0]), 'soft')}${btn('Tiếp', () => wordStep(ids, k + 1, { back, end }), 'primary wide')}</div>`);
  say(wordSay(i));
}
const lessonWords = l => wordStep(l.words, 0, { back: `#bai/${l.id}`, end: () => { mark(l, 'w'); after(l, 'w'); } });
function bubbles(lines, pre = 'ln') {
  return lines.map((s, k) => `<div class="bub ${k % 2 ? 'b' : 'a'}" id="${pre}${k}"><div class="who">${k % 2 ? 'B' : 'A'}</div><div class="say">${line(s)}${S.vi ? `<p class="mute">${esc(vi(s))}</p>` : ''}
    <div class="row">${spk(text(s))}${btn(ico('mic') + 'Nhại', () => { sheet(`<div class="mid">${line(s, { py: true, tap: false })}<p class="mute">${esc(vi(s))}</p>${speakBox(text(s))}</div>`); say(text(s)); }, 'soft')}</div></div></div>`).join('');
}
function lessonTalk(l) {
  const draw = keep => screen(`${topbar('Nghe hội thoại', `#bai/${l.id}`)}<p class="mute">Nghe cả bài một lượt, rồi nhại theo từng câu. Chạm vào từ để tra nghĩa.</p>
    <div class="row between">${toggles(() => draw(true))}<div class="row">${btn(ico('play') + 'Nghe cả bài', () => playAll(l.lines.map((s, k) => [s, 'ln' + k])), 'soft')}${btn(ico('stop'), stopAll, 'iconbtn soft', 'aria-label="Dừng"')}</div></div>
    ${bubbles(l.lines)}<div class="dock">${btn('Đã nghe hiểu, tiếp tục', () => { mark(l, 't'); after(l, 't'); }, 'primary wide')}</div>`, { keep });
  draw(false);
}
const grammarCard = g => `<div class="card"><h3>${esc(g.title)}</h3><p>${esc(g.note)}</p>${g.ex.map(s => `<div class="ex">${line(s, { py: true })}<p class="mute">${esc(vi(s))}</p>${spk(text(s))}</div>`).join('')}</div>`;
function lessonGrammar(l) {
  screen(`${topbar('Ngữ pháp', `#bai/${l.id}`)}${l.grammar.map(g => grammarCard(G[g])).join('')}
    <div class="dock">${btn('Luyện xếp câu', () => runQuiz(l.grammar.flatMap(g => G[g].ex).filter(canOrder).map(s => ['order', s]), { back: `#bai/${l.id}`, title: 'Ngữ pháp', onEnd: () => { mark(l, 'g'); after(l, 'g'); } }), 'primary wide')}</div>`);
}
function pickRole(l) {
  screen(`${topbar('Đóng vai', `#bai/${l.id}`)}<div class="lead"><h1>${esc(l.title)}</h1><p>Máy nói một vai, bạn nói vai còn lại. Cố nói trước khi xem gợi ý.</p></div>
    <div class="stack">${[0, 1].map(r => btn(`<b>Vai ${'AB'[r]}</b><small>${esc(vi(l.lines[r]))}</small>`, () => role(l, r), 'pick')).join('')}</div>`);
}
function role(l, me, k = 0) {
  const s = l.lines[k], mine = k % 2 === me;
  if (s === undefined) {
    const done = lessonDone(l); mark(l, 'r'); gain(3, 'talk'); const nx = L[L.indexOf(l) + 1];
    return finish(done || !lessonDone(l) ? 'Hết hội thoại!' : 'Xong bài học!', `<p class="mute">${lessonDone(l) ? 'Các từ trong bài đã vào lịch ôn. Mai app sẽ nhắc lại.' : 'Còn vài bước nữa là xong bài.'}</p>`,
      btn('Đổi vai, nói lại', () => role(l, 1 - me), 'soft wide') + (lessonDone(l) && nx ? btn(`Bài sau: ${esc(nx.title)}`, () => go(`#bai/${nx.id}`), 'primary wide') : btn('Về bài học', () => go(`#bai/${l.id}`), 'primary wide')));
  }
  const past = l.lines.slice(Math.max(0, k - 2), k).map((x, j, a) => { const n = k - a.length + j; return `<div class="bub ${n % 2 ? 'b' : 'a'} old"><div class="who">${n % 2 === me ? 'Bạn' : 'AB'[n % 2]}</div><div class="say">${line(x, { py: false })}</div></div>`; }).join('');
  const draw = open => screen(`${topbar('Đóng vai', `#bai/${l.id}`, k / l.lines.length)}${past}
    <div class="card mid">${mine ? `<p class="ask">Đến lượt bạn. Hãy nói:</p><h3 class="prompt">${esc(vi(s))}</h3>${open ? line(s, { py: true }) : ''}${speakBox(text(s), { model: open })}`
      : `<p class="ask">${'AB'[k % 2]} nói:</p>${open ? line(s, { py: true }) + `<p class="mute">${esc(vi(s))}</p>` : '<div class="ear">' + ico('sound') + '</div>'}${spk(text(s), undefined, 'Nghe lại')}`}</div>
    <div class="dock two">${open ? '' : btn(mine ? 'Gợi ý' : 'Xem chữ', () => { draw(true); if (mine) say(text(s)); }, 'soft')}${btn('Câu tiếp', () => role(l, me, k + 1), 'primary wide')}</div>`);
  draw(false); if (!mine) say(text(s));
}

/* ================= Từ vựng ================= */
function session(queue, total = queue.length) {
  if (!queue.length) return finish('Xong lượt ôn!', `<p class="mute">Từ nào nhớ chắc sẽ giãn ra, từ nào quên sẽ gặp lại sớm.</p>`, btn('Về trang học', () => go('#hoc'), 'primary wide'));
  const i = queue[0], c = S.srs[i], mode = c.box >= 3 ? 'say' : c.box === 2 ? 'read' : 'hear';
  const front = { hear: `<p class="ask">Nghe và nhớ nghĩa</p>${spk(wordSay(i), undefined, 'Nghe lại')}`, read: `<p class="ask">Đọc to và nhớ nghĩa</p><div class="zh xl" lang="zh-CN">${W[i][0]}</div>`, say: `<p class="ask">Nói từ này bằng tiếng Trung</p><h3 class="prompt">${esc(W[i][2])}</h3>` };
  const grade = g => { // 0 quên · 1 khó · 2 nhớ
    const box = g === 0 ? 0 : g === 1 ? Math.max(1, c.box) : Math.min(c.box + 1, GAP.length - 1);
    S.srs[i] = { box: Math.max(box, g ? 1 : 0), due: day(g ? GAP[Math.max(1, g === 1 ? box - 1 : box)] : 0) }; gain(1, 'review');
    session(g ? queue.slice(1) : [...queue.slice(1), i], total);
  };
  const head = topbar('Ôn từ', '#tu', 1 - queue.length / Math.max(total, queue.length));
  const open = () => { screen(`${head}<div class="card mid">${wordFace(i)}<h3 class="prompt">${esc(W[i][2])}</h3>${speakBox(W[i][0].length > 1 ? W[i][0] : wordSay(i))}${example(i)}</div>
    <div class="dock three">${btn('Quên', () => grade(0), 'bad')}${btn('Khó', () => grade(1), 'soft')}${btn('Nhớ', () => grade(2), 'primary')}</div>`); say(wordSay(i)); };
  screen(`${head}<div class="card mid tall">${front[mode]}</div><div class="dock">${btn('Xem đáp án', open, 'primary wide')}</div>`);
  if (mode === 'hear') say(wordSay(i));
}
const review = () => { const d = due(); if (d.length) session(shuffle(d).slice(0, 60)); else screen(`${topbar('Ôn từ', '#tu')}<div class="empty"><h2>Chưa có từ đến hạn</h2><p class="mute">Từ bạn học hôm nay sẽ đến lịch ôn vào ngày mai.</p><a class="button primary" href="#tu-moi">Học từ mới</a></div>`); };
function fresh(extra) {
  const ids = freshWords().slice(0, extra || Math.min(10, freshLeft()));
  if (!ids.length) return screen(`${topbar('Từ mới', '#tu')}<div class="empty"><h2>Đủ từ mới cho hôm nay</h2><p class="mute">Học dồn dễ quên. Ôn lại hoặc luyện nói sẽ hiệu quả hơn.</p>${btn('Vẫn học thêm 5 từ', () => fresh(5), 'soft')} <a class="button primary" href="#phan-xa">Luyện nói</a></div>`);
  wordStep(ids, 0, { back: '#tu', end: () => runQuiz(shuffle(ids.flatMap((i, n) => [[n % 2 ? 'hear' : 'mean', i]])), { back: '#tu', title: 'Kiểm tra từ mới', onEnd: r => { ids.forEach(learn); finish(`Thêm ${ids.length} từ mới`, `<p class="mute">Đúng ${r.right}/${r.total}. Mai app sẽ nhắc ôn.</p>`, btn('Về trang học', () => go('#hoc'), 'primary wide')); } }) });
}
let wl = 0, q = '', cap = 60;
const plain = s => s.normalize('NFD').replace(/\p{M}/gu, '').replace(/đ/g, 'd').toLowerCase();
function wordRows() {
  const k = q.trim().toLowerCase(), pk = plain(k).replace(/\s/g, ''), accent = k !== plain(k);
  const score = i => { const [zh, py, m] = W[i]; const p = plain(py).replace(/ /g, ''), ml = m.toLowerCase(); return zh === k ? 0 : p === pk ? 1 : ml.split(/[,;(]/).some(x => x.trim() === k) ? 1 : zh.includes(k) ? 2 : !accent && p.startsWith(pk) ? 3 : ml.includes(k) ? 4 : !accent && plain(m).includes(plain(k)) ? 5 : 9; };
  const ids = k ? W.map((w, i) => [score(i), i]).filter(x => x[0] < 9).sort((a, b) => a[0] - b[0]).map(x => x[1]) : W.map((w, i) => i).filter(i => i < HSK && W[i][3] === wl);
  return `<p class="mute">${ids.length} từ</p><div class="list">${ids.slice(0, cap).map(i => `<div class="wrow"><button type="button" class="wmain" ${on(() => openWord(i))}><span class="zh" lang="zh-CN">${tint(W[i][0], W[i][1])}</span><span><span class="py">${joinPy(W[i][1])}</span><small>${esc(W[i][2])}</small></span></button>${S.srs[i] ? `<span class="lvl" title="Mức nhớ">${S.srs[i].box}</span>` : ''}${spk(wordSay(i))}</div>`).join('')}</div>
    ${ids.length > cap ? btn('Xem thêm', () => { cap += 120; $('rows').innerHTML = wordRows(); }, 'soft wide') : ''}`;
}
function wordsTab() {
  wl ||= S.level; const d = due().length;
  screen(`<div class="lead"><h1>Từ vựng</h1><p class="mute">Đã học ${Object.keys(S.srs).length}/${HSK} từ · nhớ chắc ${Object.values(S.srs).filter(c => c.box >= 4).length}</p></div>
    <div class="duo two"><a class="mini" href="#on-tu"><b>${d}</b><span>từ cần ôn</span></a><a class="mini" href="#tu-moi"><b>${Math.min(freshLeft(), freshWords().length)}</b><span>từ mới hôm nay</span></a></div>
    <input type="search" id="q" placeholder="Tra chữ Hán, pinyin hoặc nghĩa Việt" aria-label="Tra từ" value="${esc(q)}" autocomplete="off">
    ${chips(LV.map(l => [l, 'HSK ' + l]), wl, v => { wl = v; q = ''; cap = 60; wordsTab(); })}
    ${btn(ico('check') + `Kiểm tra 12 từ HSK ${wl}`, () => runQuiz(wordQuiz(W.map((w, i) => i).filter(i => i < HSK && W[i][3] === wl)), { back: '#tu', title: 'Kiểm tra từ', onEnd: r => finish(`Đúng ${r.right}/${r.total}`, '', btn('Về từ vựng', () => go('#tu'), 'primary wide')) }), 'soft wide')}
    <div id="rows">${wordRows()}</div>`, { nav: true });
}
document.addEventListener('input', e => { if (e.target.id === 'q') { q = e.target.value; cap = 60; $('rows').innerHTML = wordRows(); } });
function openWord(i) {
  const same = W.map((w, j) => j).filter(j => W[j][0] === W[i][0]);
  sheet(`<div class="mid">${wordFace(i, 'lg')}${same.map(j => `<p class="prompt">${same.length > 1 ? `<span class="py">${joinPy(W[j][1])}</span> ` : ''}${esc(W[j][2])}${W[j][3] ? ` <span class="tag">HSK ${W[j][3]}</span>` : ''}</p>`).join('')}
    <div class="row mid">${spk(wordSay(i), undefined, 'Nghe')}${btn(ico('pen') + 'Viết chữ', () => writeSheet(W[i][0]), 'soft')}${i >= HSK ? '' : S.srs[i] ? '<span class="mute">Đã trong lịch ôn</span>' : btn('Thêm vào lịch ôn', b => { learn(i); b.outerHTML = '<span class="mute">Đã thêm</span>'; }, 'soft')}</div>${example(i)}</div>${btn('Đóng', closeSheet, 'wide')}`);
  say(wordSay(i));
}
setWordSheet(openWord);

/* ---- Viết chữ theo nét ---- */
const packs = {};
const strokes = c => { const n = c.codePointAt(0) % 32; return (packs[n] ||= fetch(`data/net/${n}.json`).then(r => { if (!r.ok) throw 0; return r.json(); }).catch(e => { delete packs[n]; throw e; })).then(p => p[c]); };
const lib = () => (window.HanziWriter ? Promise.resolve() : new Promise((ok, no) => { const s = document.createElement('script'); s.src = 'lib/hanzi-writer.min.js'; s.onload = ok; s.onerror = no; document.head.append(s); }));
async function writeSheet(word, k = 0) {
  const cs = [...word].filter(c => /\p{Script=Han}/u.test(c)), c = cs[k];
  sheet(`<div class="mid"><h3>Viết chữ</h3>${cs.length > 1 ? chips(cs.map((x, n) => [n, `<span class="zh" lang="zh-CN">${x}</span>`]), k, n => writeSheet(word, n)) : ''}<div id="pad" class="pad" aria-label="Khung viết chữ ${c}"></div><p id="padmsg" class="mute" aria-live="polite">Đang tải nét chữ…</p><div id="padbtn" class="row mid"></div></div>${btn('Đóng', closeSheet, 'wide')}`);
  try { await lib(); const data = await strokes(c); if (!data || !$('pad')) throw 0;
    const css = getComputedStyle(document.documentElement), v = n => css.getPropertyValue(n).trim();
    const w = window.HanziWriter.create('pad', c, { width: 240, height: 240, padding: 12, charDataLoader: () => data, strokeColor: v('--ink'), radicalColor: v('--brand'), outlineColor: v('--line'), drawingColor: v('--brand'), highlightColor: v('--brand'), drawingWidth: 22, delayBetweenStrokes: 250, strokeAnimationSpeed: 1.2 });
    const msg = t => { if ($('padmsg')) $('padmsg').textContent = t; };
    const quiz = outline => { w.cancelQuiz(); outline ? w.showOutline() : w.hideOutline(); msg(outline ? `Tô theo ${data.strokes.length} nét, đúng thứ tự` : 'Viết từ trí nhớ'); w.quiz({ showHintAfterMisses: 2, onComplete: r => { msg(r.totalMistakes ? `Xong, lệch ${r.totalMistakes} nét. Thử lại nhé.` : 'Đúng hết các nét!'); gain(1); } }); };
    $('padbtn').innerHTML = btn('Xem mẫu', () => { w.cancelQuiz(); msg(`${data.strokes.length} nét`); w.animateCharacter(); }, 'soft') + btn('Tô theo', () => quiz(true), 'soft') + btn('Tự viết', () => quiz(false), 'primary');
    msg(`${data.strokes.length} nét`); w.animateCharacter();
  } catch { if ($('padmsg')) $('padmsg').textContent = 'Chưa tải được nét chữ. Hãy kiểm tra mạng rồi thử lại.'; }
}

/* ================= Nói ================= */
const tile = (href, icon, t, sub) => `<a class="tile" href="${href}">${ico(icon)}<span><b>${t}</b><small>${sub}</small></span>${ico('next')}</a>`;
function speakTab() {
  screen(`<div class="lead"><h1>Luyện nói</h1><p class="mute">Hôm nay bạn đã nói ${today().talk} câu. Đặt mục tiêu 10 câu mỗi ngày.</p></div>${voiceNote()}
    <div class="tiles">${tile('#phan-xa', 'bolt', 'Phản xạ nhanh', 'Nghe câu hỏi, trả lời ngay trong 7 giây')}${tile('#dong-vai', 'talk', 'Đóng vai', '60 tình huống: mua đồ, khám bệnh, làm ăn…')}${tile('#soi-thanh', 'wave', 'Soi thanh điệu', 'Xem đường giọng của bạn so với mẫu')}${tile('#cap-thanh', 'sound', 'Cặp thanh điệu', '20 kiểu ghép hai âm, nghe và đọc theo')}${tile('#phat-am', 'mouth', 'Bảng âm và luyện tai', 'Thanh mẫu, vận mẫu, âm dễ lẫn')}${tile('#tro-ly', 'people', 'Trò chuyện tự do', 'Lời nhắc cho trợ lý AI hoặc bạn người Trung')}</div>
    <div class="note"><b>Muốn lưu loát thật?</b> App luyện tai, từ và phản xạ. Mỗi tuần hãy nói với người thật 2–3 buổi, 15–30 phút, và dùng lại đúng những câu vừa học.</div>`, { nav: true });
}
let rxLv = 0, rxT;
function reflexRun(list = shuffle(RX.filter(r => r[0] === (rxLv ||= S.level))), k = 0) {
  clearTimeout(rxT); const r = list[k];
  if (!r) return finish('Hết lượt phản xạ!', '<p class="mute">Lượt sau thử trả lời bằng thông tin thật của bạn.</p>', btn('Làm lượt nữa', () => reflexRun(), 'soft wide') + btn('Về luyện nói', () => go('#noi'), 'primary wide'));
  const head = topbar('Phản xạ', '#noi', k / list.length), here = location.hash;
  const open = heard => { clearTimeout(rxT); screen(`${head}<div class="card mid">${line(r[1], { py: true })}<p class="mute">${esc(vi(r[1]))}</p>${spk(text(r[1]))}</div>
      ${heard ? `<div class="card mid"><p class="ask">Bạn đã nói</p><div class="zh md" lang="zh-CN">${esc(heard)}</div></div>` : ''}
      <div class="card mid"><p class="ask">Câu trả lời mẫu</p>${line(r[2], { py: true })}<p class="mute">${esc(vi(r[2]))}</p>${speakBox(text(r[2]))}</div>
      <div class="dock">${btn('Câu tiếp', () => reflexRun(list, k + 1), 'primary wide')}</div>`); };
  screen(`${head}${k ? '' : chips(LV.map(l => [l, 'HSK ' + l]), rxLv, v => { rxLv = v; reflexRun(); })}<div class="card mid tall"><p class="ask">Nghe câu hỏi và trả lời ngay</p><div class="ear">${ico('sound')}</div><div class="count" id="count"></div><p id="rxmsg" class="mute" aria-live="polite"></p></div>
    <div class="dock two">${btn('Nghe lại', () => say(text(r[1])), 'soft')}${Rec ? btn(ico('mic') + 'Trả lời', () => { clearTimeout(rxT); $('count').className = 'count'; $('rxmsg').textContent = 'Đang nghe…'; hear(a => { if (location.hash !== here) return; gain(2, 'talk'); open(a[0]); }, m => { if ($('rxmsg')) $('rxmsg').textContent = m; }); }, 'primary wide') : btn('Tôi đã trả lời', () => { gain(2, 'talk'); open(); }, 'primary wide')}</div><p class="mid">${btn('Xem câu mẫu', () => open(), 'link')}</p>`);
  const el = $('count');
  say(text(r[1])).then(() => { if (!el.isConnected || el.className !== 'count') return; el.className = 'count run'; rxT = setTimeout(() => { if (el.isConnected) $('rxmsg').textContent = 'Hết 7 giây. Cứ trả lời, hoặc xem câu mẫu.'; }, 7000); });
}
const roleList = () => screen(`${topbar('Đóng vai', '#noi')}${LV.map(lv => `<h3 class="sec">HSK ${lv} · ${LVNAME[lv]}</h3><div class="tags">${L.filter(l => l.level === lv).map(l => `<a class="button ${S.les[l.id]?.r ? 'on' : 'soft'}" href="#bai/${l.id}/r">${esc(l.title)}</a>`).join('')}</div>`).join('')}`);

/* ---- Soi thanh điệu ---- */
const TW = { 1: [['妈', 'mā'], ['书', 'shū'], ['吃', 'chī'], ['天', 'tiān']], 2: [['来', 'lái'], ['人', 'rén'], ['茶', 'chá'], ['忙', 'máng']], 3: [['好', 'hǎo'], ['买', 'mǎi'], ['水', 'shuǐ'], ['我', 'wǒ']], 4: [['是', 'shì'], ['去', 'qù'], ['卖', 'mài'], ['大', 'dà']] };
const SHAPE = { 1: 'bằng', 2: 'đi lên', 3: 'xuống rồi lên', 4: 'rơi xuống' };
const HOW = { 1: 'Giữ giọng cao và thật bằng, như ngân một nốt.', 2: 'Bắt đầu ở giữa rồi kéo lên, gần dấu sắc nhưng chậm hơn.', 3: 'Hạ thật thấp, gần dấu hỏi; đọc riêng thì nhấc nhẹ lên ở cuối.', 4: 'Bắt đầu cao rồi rơi nhanh, dứt khoát, như ra lệnh.' };
function plot(t, mine) {
  const X = i => 14 + i * 272 / 23, Y = v => 70 - Math.max(-9, Math.min(9, v)) * 6.4, path = p => p.map((v, i) => `${i ? 'L' : 'M'}${X(i).toFixed(1)} ${Y(v).toFixed(1)}`).join('');
  return `<figure class="plot"><svg viewBox="0 0 300 140" role="img" aria-label="Đường cao độ: mẫu thanh ${t} ${SHAPE[t]}${mine ? `, bạn ${SHAPE[shape(mine)]}` : ''}"><line x1="14" x2="286" y1="70" y2="70" class="axis"/><path d="${path(MODEL[t])}" class="model"/>${mine ? `<path d="${path(mine)}" class="mine"/>` : ''}</svg>
    <figcaption><span class="lg-model">Mẫu thanh ${t}</span>${mine ? '<span class="lg-mine">Giọng bạn</span>' : ''}</figcaption></figure>`;
}
function toneLab(t = 1, k = 0, mine, msg = '') {
  const [zh, py] = TW[t][k];
  screen(`${topbar('Soi thanh điệu', '#noi')}${chips(LV.map(x => [x, 'Thanh ' + x]), t, v => toneLab(v))}
    <div class="card mid"><div class="zh xl" lang="zh-CN">${tint(zh, py)}</div><div class="py big">${py}</div><p class="mute">${HOW[t]}</p>${plot(t, mine)}<div aria-live="polite">${msg}</div>
    <div class="row mid">${spk(zh, 0.6, 'Mẫu')}${btn(ico('mic') + 'Đọc thử', async b => {
      if (stopRecord()) return;
      const blob = await record(2200, () => { b.innerHTML = ico('stop') + 'Đang ghi…'; }); if (!b.isConnected) return;
      if (!blob) return toneLab(t, k, null, '<p>Không dùng được micro. Hãy bật quyền micro cho trang này.</p>');
      let p = null; try { const ac = new (window.AudioContext || window.webkitAudioContext)(), buf = await ac.decodeAudioData(await blob.arrayBuffer()); p = contour(buf.getChannelData(0), buf.sampleRate); ac.close(); } catch { /* âm thanh hỏng */ }
      if (!b.isConnected) return;
      if (!p) return toneLab(t, k, null, '<p>Chưa bắt được giọng. Đọc to, kéo dài một chút, ở nơi yên tĩnh.</p>');
      const s = shape(p), ok = s === t || (t === 3 && s === 4 && Math.max(...p) - Math.min(...p) < 7); if (ok) gain(2, 'talk');
      toneLab(t, k, p, `<p class="result ${ok ? 'good' : 'meh'}"><b>${ok ? 'Đúng dáng thanh ' + t + '!' : `Giọng bạn đang ${SHAPE[s]}, thanh ${t} cần ${SHAPE[t]}.`}</b></p>`);
    }, 'primary')}</div></div>
    <div class="row mid">${TW[t].map(([z, p], n) => btn(`<span class="zh" lang="zh-CN">${z}</span> ${p}`, () => toneLab(t, n), n === k ? 'on' : 'soft')).join('')}</div><p class="mute mid">Biểu đồ so dáng lên xuống, không chấm giọng hay hay dở.</p>`, { keep: mine !== undefined });
}
function pairsPage(a = 1, b = 1) {
  const ids = TP[`${a}${b}`] || [], all = Object.keys(TP);
  screen(`${topbar('Cặp thanh điệu', '#noi')}<p class="mute">Người Trung nói theo cụm hai âm. Luyện từng kiểu ghép sẽ tự nhiên hơn luyện chữ rời.</p>
    ${chips(LV.map(x => [x, `${x} + …`]), a, v => pairsPage(v, b))}${chips([1, 2, 3, 4, 5].map(x => [x, `… + ${x === 5 ? 'nhẹ' : x}`]), b, v => pairsPage(a, v))}
    ${a === 3 && b === 3 ? '<div class="note">Hai thanh 3 đi liền: âm đầu đọc thành thanh 2. 可以 viết kěyǐ, đọc như kéyǐ.</div>' : a === 3 ? '<div class="note">Thanh 3 đứng trước âm khác chỉ hạ thấp, không vòng lên.</div>' : ''}
    <div class="list">${ids.map(i => `<div class="wrow"><button type="button" class="wmain" ${on(() => openWord(i))}><span class="zh" lang="zh-CN">${tint(W[i][0], W[i][1])}</span><span><span class="py">${joinPy(W[i][1])}</span><small>${esc(W[i][2])}</small></span></button>${btn(ico('mic'), () => { sheet(`<div class="mid">${wordFace(i, 'lg')}${speakBox(W[i][0])}</div>`); say(W[i][0]); }, 'iconbtn soft', 'aria-label="Đọc theo"')}${spk(W[i][0], 0.75)}</div>`).join('')}</div>
    <div class="dock">${btn('Kiểm tra tai: 10 từ', () => runQuiz(sample(all.flatMap(x => TP[x]), 10).map(i => ['tone', i]), { back: '#cap-thanh', title: 'Nghe thanh điệu', onEnd: r => finish(`Đúng ${r.right}/${r.total}`, '', btn('Về cặp thanh', () => go('#cap-thanh'), 'primary wide')) }), 'primary wide')}</div>`);
}
const INI = [['b', '爸', 'như “p” trong “pin”, không bật hơi'], ['p', '怕', '“p” bật hơi mạnh'], ['m', '妈', 'như “m”'], ['f', '发', 'như “ph”'], ['d', '大', 'như “t”, không bật hơi'], ['t', '他', 'như “th”'], ['n', '那', 'như “n”'], ['l', '拉', 'như “l”, đừng lẫn với n'],
  ['g', '哥', 'như “c/k”'], ['k', '可', '“k” bật hơi'], ['h', '喝', 'gần “kh” nhẹ'], ['j', '鸡', 'gần “ch”, mặt lưỡi áp ngạc, không bật hơi'], ['q', '七', 'như j nhưng bật hơi mạnh'], ['x', '西', 'gần “x”, mặt lưỡi nâng, miệng như cười'],
  ['zh', '知', 'gần “tr”, uốn lưỡi, không bật hơi'], ['ch', '吃', 'như zh nhưng bật hơi'], ['sh', '是', 'gần “s” uốn lưỡi'], ['r', '日', 'gần “r” uốn lưỡi, không rung'], ['z', '字', 'gần “ts”, đầu lưỡi sau răng, không bật hơi'], ['c', '次', 'như z nhưng bật hơi mạnh'], ['s', '四', 'gần “x”, đầu lưỡi sau răng']];
const FIN = [['a', '啊'], ['e', '饿'], ['i', '一'], ['u', '五'], ['ü', '鱼'], ['ai', '爱'], ['ei', '北'], ['ao', '好'], ['ou', '走'], ['an', '安'], ['en', '很'], ['ang', '忙'], ['eng', '冷'], ['ong', '红'], ['er', '二'], ['ia', '家'], ['ie', '写'], ['iao', '小'], ['iu', '六'], ['ian', '天'], ['in', '新'], ['iang', '想'], ['ing', '听'], ['ua', '花'], ['uo', '多'], ['uai', '快'], ['ui', '水'], ['uan', '关'], ['un', '问'], ['uang', '黄'], ['üe', '月'], ['üan', '远'], ['ün', '云']];
const EAR = [['四', 'sì', '是', 'shì'], ['字', 'zì', '志', 'zhì'], ['次', 'cì', '赤', 'chì'], ['鸡', 'jī', '知', 'zhī'], ['七', 'qī', '吃', 'chī'], ['西', 'xī', '失', 'shī'], ['路', 'lù', '绿', 'lǜ'], ['男', 'nán', '蓝', 'lán'], ['八', 'bā', '趴', 'pā'], ['大', 'dà', '踏', 'tà'], ['山', 'shān', '伤', 'shāng'], ['心', 'xīn', '星', 'xīng'], ['买', 'mǎi', '卖', 'mài'], ['汤', 'tāng', '糖', 'táng'], ['问', 'wèn', '吻', 'wěn'], ['妈', 'mā', '马', 'mǎ']];
function soundPage() {
  screen(`${topbar('Bảng âm', '#noi')}<div class="card"><h3>Thanh mẫu (âm đầu)</h3><p class="mute">So với tiếng Việt chỉ là gần đúng, hãy nghe mẫu là chính.</p><div class="list">${INI.map(([p, z, tip]) => `<div class="wrow"><span class="wmain"><b class="py big">${p}</b><span><span class="zh" lang="zh-CN">${z}</span><small>${tip}</small></span></span>${spk(z, 0.6)}</div>`).join('')}</div></div>
    <div class="card"><h3>Vận mẫu (phần vần)</h3><p class="mute">Chạm để nghe trong một chữ thật.</p><div class="tags">${FIN.map(([p, z]) => btn(`<b class="py">${p}</b> <span class="zh sm" lang="zh-CN">${z}</span>`, () => say(z, 0.6), 'soft')).join('')}</div></div>
    <div class="card"><h3>Hai chữ hay biến âm</h3><p><b>不</b> đọc bú khi trước thanh 4: 不是 búshì, 不会 búhuì.</p><p><b>一</b> đọc yí trước thanh 4 (一样 yíyàng), đọc yì trước thanh 1, 2, 3 (一天 yìtiān). Đứng riêng hoặc đếm số vẫn là yī.</p></div>
    <div class="dock">${btn('Luyện tai: âm dễ lẫn', () => ear(), 'primary wide')}</div>`);
}
function ear(n = 0, right = 0) {
  if (n === 10) return finish(`Đúng ${right}/10`, '<p class="mute">Giọng máy đọc chữ đơn đôi khi chưa chuẩn; nếu nghi ngờ, hãy hỏi người bản xứ.</p>', btn('Làm lại', () => ear(), 'soft wide') + btn('Về bảng âm', () => go('#phat-am'), 'primary wide'));
  const p = sample(EAR, 1)[0], k = Math.random() < .5 ? 0 : 2;
  const draw = pick => screen(`${topbar('Luyện tai', '#phat-am', n / 10)}<div class="card mid"><p class="ask">Bạn nghe thấy âm nào?</p>${spk(p[k], 0.7, 'Nghe lại')}</div><div class="opts">${[0, 2].map(o => btn(`<span class="py big">${p[o + 1]}</span> <span class="zh" lang="zh-CN">${p[o]}</span>`, () => { if (o === k) gain(1); draw(o); }, 'opt ' + (pick === undefined ? '' : o === k ? 'good' : o === pick ? 'bad' : 'off'), pick === undefined ? '' : 'disabled')).join('')}</div>
    ${pick === undefined ? '' : `<div class="card mid"><div class="row mid">${spk(p[0], 0.6, p[1])}${spk(p[2], 0.6, p[3])}</div></div><div class="dock">${btn('Tiếp tục', () => ear(n + 1, right + (pick === k)), 'primary wide')}</div>`}`, { keep: pick !== undefined });
  draw(); say(p[k], 0.7);
}
function assistant() {
  const done = L.filter(lessonDone), lv = Math.max(S.level, ...done.map(l => l.level)), topic = done.slice(-3).map(l => l.title), words = Object.keys(S.srs).slice(-25).map(i => W[i][0]);
  const prompt = `Bạn là người Trung Quốc thân thiện, giúp tôi (người Việt) luyện nói tiếng Trung ở trình độ HSK ${lv}.\n- Chỉ dùng từ vựng khoảng HSK ${lv}, mỗi lượt nói 1–2 câu ngắn rồi hỏi lại tôi một câu.\n- Chủ đề: ${topic.length ? topic.join(', ') : 'chào hỏi, gia đình, mua đồ'}.${words.length ? `\n- Cố dùng lại các từ tôi mới học: ${words.join('、')}.` : ''}\n- Nếu tôi nói sai, đợi tôi nói xong, sửa ngắn gọn bằng tiếng Việt rồi bảo tôi nói lại.\n- Viết chữ Hán kèm pinyin. Sau 10 lượt, tổng kết 3 lỗi cần chú ý.\nBắt đầu bằng cách chào tôi.`;
  const ask = sample(RX.filter(r => r[0] <= lv), 6);
  screen(`${topbar('Trò chuyện tự do', '#noi')}<div class="card"><h3>Với trợ lý AI có chế độ giọng nói</h3><p class="mute">Chép lời nhắc này vào trợ lý AI bạn đang dùng, bật chế độ nói. Lời nhắc tự cập nhật theo bài và từ bạn đã học.</p><textarea id="prompt" readonly rows="9">${esc(prompt)}</textarea>
    ${btn('Sao chép lời nhắc', async () => { try { await navigator.clipboard.writeText(prompt); toast('Đã sao chép'); } catch { $('prompt').select(); toast('Hãy bấm giữ để sao chép'); } }, 'primary wide')}</div>
    <div class="card"><h3>Với bạn người Trung hoặc giáo viên</h3><p class="mute">Sáu câu hỏi để mở chuyện hôm nay:</p>${ask.map(r => `<div class="ex">${line(r[1], { py: true })}<p class="mute">${esc(vi(r[1]))}</p>${spk(text(r[1]))}</div>`).join('')}</div>`);
}

/* ================= Đọc ================= */
const readTab = () => screen(`<div class="lead"><h1>Đọc truyện</h1><p class="mute">Truyện ngắn theo cấp. Chạm vào từ bất kỳ để tra nghĩa.</p></div>${LV.map(lv => `<h3 class="sec">HSK ${lv}</h3><div class="tiles">${ST.filter(s => s.level === lv).map(s => `<a class="tile" href="#truyen/${s.id}"><span class="cover zh" lang="zh-CN" aria-hidden="true">${[...s.zh].find(c => /\p{Script=Han}/u.test(c))}</span><span><b lang="zh-CN">${esc(s.zh)}</b><small>${esc(s.vi)}${S.read[s.id] ? ' · đã đọc' : ''}</small></span>${ico(S.read[s.id] ? 'check' : 'next')}</a>`).join('')}</div>`).join('')}`, { nav: true });
function story(id) {
  const s = ST.find(x => x.id === id); if (!s) return go('#doc');
  const draw = keep => screen(`${topbar('Đọc truyện', '#doc')}<div class="lead"><h1 lang="zh-CN">${esc(s.zh)}</h1><p class="mute">${esc(s.vi)} · HSK ${s.level}</p></div>
    <div class="row between">${toggles(() => draw(true))}<div class="row">${btn(ico('play') + 'Nghe', () => playAll(s.lines.map((x, k) => [x, 'st' + k])), 'soft')}${btn(ico('stop'), stopAll, 'iconbtn soft', 'aria-label="Dừng"')}</div></div>
    <article class="story">${s.lines.map((x, k) => `<div id="st${k}" class="para">${line(x)}${S.vi ? `<p class="mute">${esc(vi(x))}</p>` : ''}</div>`).join('')}</article>
    <div class="dock">${btn('Trả lời câu hỏi', () => runQuiz(s.ask.map(a => ['ask', a]), { back: `#truyen/${s.id}`, title: 'Hiểu truyện', onEnd: r => { if (!S.read[s.id]) { S.read[s.id] = 1; gain(10); } finish(`Đúng ${r.right}/${r.total}`, '<p class="mute">Thử kể lại truyện bằng 2–3 câu tiếng Trung của bạn.</p>', btn('Đọc lại', () => story(id), 'soft wide') + btn('Chọn truyện khác', () => go('#doc'), 'primary wide')); } }), 'primary wide')}</div>`, { keep });
  draw(false);
}

/* ================= Ôn thi ================= */
const examTab = () => screen(`<div class="lead"><h1>Ôn và thi</h1></div><div class="tiles">${tile('#xep-lop', 'target', 'Xếp lớp', 'Tối đa 16 câu, tìm cấp phù hợp để bắt đầu')}${tile('#ngu-phap', 'puzzle', 'Ngữ pháp', `${G.length} điểm, có bài xếp câu`)}</div>
    <h3 class="sec">Thi thử theo cấp</h3><p class="mute">20 câu nghe, đọc, xếp câu. Đạt từ 60%. Đây là bài luyện của app, không phải đề HSK chính thức.</p>
    <div class="tiles">${LV.map(l => `<a class="tile" href="#thi/${l}"><span class="cover">${l}</span><span><b>HSK ${l}</b><small>${S.best[l] ? `Điểm cao nhất ${S.best[l]}%${S.best[l] >= 60 ? ' · đạt' : ''}` : 'Chưa thi'}</small></span>${ico('next')}</a>`).join('')}</div>`, { nav: true });
const wrongList = w => { const seen = w.map(q => (['order', 'sent'].includes(q.t) ? `<div class="ex">${line(q.d, { py: true })}<p class="mute">${esc(vi(q.d))}</p></div>` : q.t === 'gap' ? `<div class="ex">${line(q.d[0], { py: true })}<p class="mute">${esc(vi(q.d[0]))}</p></div>` : `<div class="ex"><span class="zh md" lang="zh-CN">${W[q.d][0]}</span> <span class="py">${joinPy(W[q.d][1])}</span><p class="mute">${esc(W[q.d][2])}</p></div>`)); return seen.length ? `<div class="card left"><h3>Câu cần xem lại</h3>${seen.join('')}</div>` : ''; };
function exam(lv) {
  if (!LV.includes(lv)) return go('#thi');
  runQuiz(examQuiz(lv), { back: '#thi', exam: true, title: `Thi thử HSK ${lv}`, onEnd: r => { S.best[lv] = Math.max(S.best[lv] || 0, r.pct); save(); r.wrong.forEach(q => { if (['hear', 'read'].includes(q.t)) learn(q.d); });
    finish(`${r.pct}% · ${r.pct >= 60 ? 'Đạt' : 'Chưa đạt'}`, `<p class="mute">Đúng ${r.right}/${r.total} câu. Từ sai đã được thêm vào lịch ôn.</p>${wrongList(r.wrong)}`, btn('Thi lại', () => exam(lv), 'soft wide') + btn('Xong', () => go('#thi'), 'primary wide'), r.pct); } });
}
function placement(lv = 1, sum = []) {
  const pool = examQuiz(lv, 20), pick = ['hear', 'read', 'gap', 'sent'].map(t => pool.find(x => x[0] === t)).filter(Boolean);
  runQuiz(pick, { back: '#thi', exam: true, title: `Xếp lớp: HSK ${lv}`, onEnd: r => {
    if (r.right >= 3 && lv < 4) return placement(lv + 1, [...sum, r.right]);
    const at = r.right >= 3 ? 4 : lv; S.level = at; openLevel = at; save();
    finish(`Bắt đầu từ HSK ${at}`, `<p class="mute">${at === 1 ? 'Học từ đầu cho chắc phát âm và câu cơ bản.' : `Bạn đã nắm khá tốt đến HSK ${at - 1}. Các bài trước vẫn mở để ôn lại.`}</p>`, btn('Vào lộ trình', () => go('#hoc'), 'primary wide'));
  } });
}
const grammarList = () => screen(`${topbar('Ngữ pháp', '#thi')}${LV.map(lv => `<h3 class="sec">HSK ${lv}</h3>${G.filter(g => g.level === lv).map(g => `<details class="level"><summary><b>${esc(g.title)}</b></summary><p>${esc(g.note)}</p>${g.ex.map(s => `<div class="ex">${line(s, { py: true })}<p class="mute">${esc(vi(s))}</p>${spk(text(s))}</div>`).join('')}${btn('Luyện xếp câu', () => runQuiz(g.ex.filter(canOrder).map(s => ['order', s]), { back: '#ngu-phap', title: g.title, onEnd: () => go('#ngu-phap') }), 'soft')}</details>`).join('')}`).join('')}`);

/* ================= Cài đặt ================= */
let installEvt = null; addEventListener('beforeinstallprompt', e => { e.preventDefault(); installEvt = e; });
function settings() {
  pickVoice();
  const sel = (id, label, list, cur) => `<label class="set"><span>${label}</span><select id="${id}">${list.map(([v, t]) => `<option value="${esc(v)}" ${String(v) === String(cur) ? 'selected' : ''}>${esc(t)}</option>`).join('')}</select></label>`;
  const chk = (id, label) => `<label class="set"><span>${label}</span><input type="checkbox" id="${id}" ${S[id] ? 'checked' : ''}></label>`;
  const ios = /iPhone|iPad/i.test(navigator.userAgent), alone = matchMedia('(display-mode: standalone)').matches || navigator.standalone;
  screen(`${topbar('Cài đặt', '#hoc')}${voiceNote()}
    <div class="card"><h3>Học</h3>${sel('level', 'Bắt đầu từ', LV.map(l => [l, 'HSK ' + l]), S.level)}${sel('perDay', 'Từ mới mỗi ngày', [0, 5, 10, 15, 20, 30].map(x => [x, x]), S.perDay)}${sel('goal', 'Mục tiêu mỗi ngày', [[20, '20 điểm, nhẹ nhàng'], [40, '40 điểm, đều đặn'], [80, '80 điểm, tăng tốc']], S.goal)}${chk('color', 'Tô màu chữ theo thanh điệu')}<p class="legend">${[['mā', 1], ['má', 2], ['mǎ', 3], ['mà', 4], ['ma', 5]].map(([p, t]) => `<span class="t${t}">${p}</span>`).join('')}</p></div>
    <div class="card"><h3>Giọng đọc</h3>${sel('rate', 'Tốc độ', [[0.6, 'Rất chậm'], [0.75, 'Chậm'], [0.85, 'Vừa'], [1, 'Như người bản xứ']], S.rate)}${voices.length ? sel('voice', 'Giọng', [['', 'Tự chọn giọng tốt nhất'], ...voices.map(v => [v.voiceURI, v.name])], S.voice) : ''}${spk('你好，很高兴认识你！', undefined, 'Nghe thử')}</div>
    <div class="card"><h3>Dùng như một ứng dụng</h3>${alone ? '<p class="mute">Bạn đang dùng bản đã cài.</p>' : installEvt ? btn('Cài lên máy này', async () => { installEvt.prompt(); installEvt = null; }, 'primary') : `<p class="mute">${ios ? 'Trong Safari, bấm nút Chia sẻ rồi chọn “Thêm vào MH chính”.' : 'Trong Chrome, mở menu ⋮ rồi chọn “Cài đặt ứng dụng” hoặc “Thêm vào màn hình chính”.'}</p>`}<p class="mute">Sau lần mở đầu tiên, bài học dùng được khi mất mạng. Chấm giọng nói và nét chữ chưa xem thì cần mạng.</p></div>
    <div class="card"><h3>Tiến độ</h3><p class="mute">Chỉ lưu trên máy này. Hãy sao lưu trước khi đổi máy hoặc xóa dữ liệu trình duyệt.</p><div class="row">${btn('Sao lưu', () => { const a = document.createElement('a'); a.href = URL.createObjectURL(new Blob([JSON.stringify(S)], { type: 'application/json' })); a.download = `noi-tieng-trung-${day()}.json`; a.click(); setTimeout(() => URL.revokeObjectURL(a.href), 1e4); }, 'soft')}<label class="button soft">Khôi phục<input type="file" id="import" accept=".json,application/json" class="vh"></label>${btn('Xóa tiến độ', () => sheet(`<div class="mid"><h3>Xóa toàn bộ tiến độ?</h3><p>Chuỗi ngày, từ đã học và điểm sẽ mất hẳn.</p></div><div class="row mid">${btn('Giữ lại', closeSheet, 'primary')}${btn('Xóa hết', () => { replaceState({}); closeSheet(); go('#hoc'); toast('Đã xóa tiến độ'); }, 'bad')}</div>`), 'link')}</div></div>
    <div class="card"><h3>Riêng tư và nguồn</h3><p class="mute">App không có quảng cáo, không đăng nhập, không gửi tiến độ đi đâu. Khi bấm “Nói”, trình duyệt có thể gửi âm thanh tới máy chủ của hãng (Google, Apple) để nhận chữ. “Ghi âm” và “Soi thanh điệu” chỉ xử lý trên máy.</p>
      <p class="mute">Danh sách từ: hsk-words (MIT), theo HSK 2.0. Nét chữ: <a href="lib/LICENSE-hanzi-writer.txt">Hanzi Writer</a> (MIT) và dữ liệu Arphic, <a href="data/net/ARPHICPL.TXT">giấy phép Arphic</a>. Nghĩa và bài học soạn với trợ giúp của AI; nếu thấy chỗ lạ, hãy hỏi lại giáo viên.</p></div>`);
}
document.addEventListener('change', async e => {
  const { id, value, checked, files } = e.target;
  if (['level', 'perDay', 'goal', 'rate'].includes(id)) { S[id] = +value; if (id === 'level') openLevel = +value; save(); }
  if (id === 'voice') { S.voice = value; pickVoice(); save(); }
  if (id === 'color') { S.color = checked; save(); }
  if (id === 'import' && files[0]) { try { const d = JSON.parse(await files[0].text()); if (typeof d?.srs !== 'object') throw 0; replaceState(d); go('#hoc'); toast('Đã khôi phục tiến độ'); } catch { toast('Tệp này không phải bản sao lưu của app'); } }
});

/* ================= Điều hướng ================= */
const TABS = { hoc: home, noi: speakTab, doc: readTab, tu: wordsTab, thi: examTab };
const PAGES = { 'on-tu': review, 'tu-moi': () => fresh(), 'phan-xa': () => reflexRun(), 'dong-vai': roleList, 'soi-thanh': () => toneLab(), 'cap-thanh': () => pairsPage(), 'phat-am': soundPage, 'tro-ly': assistant, 'xep-lop': () => placement(), 'ngu-phap': grammarList, 'cai-dat': settings };
function route() {
  clearTimeout(rxT); const [p, a, b] = decodeURIComponent(location.hash.slice(1)).split('/');
  if (p === 'bai') lesson(a, b); else if (p === 'truyen') story(a); else if (p === 'thi' && a) exam(+a); else (TABS[p] || PAGES[p] || home)();
  const tab = TABS[p] ? p : 'hoc'; document.querySelectorAll('#nav a').forEach(x => { const c = x.hash === '#' + tab; x.classList.toggle('on', c); c ? x.setAttribute('aria-current', 'page') : x.removeAttribute('aria-current'); });
}
addEventListener('hashchange', route);
route();
setTimeout(() => { pickVoice(); if (!voices.length) { voiceNote.late = true; if (['', '#hoc', '#noi'].includes(location.hash)) route(); } }, 2500);
// iOS chỉ cho phát tiếng sau lần chạm đầu tiên.
addEventListener('pointerdown', () => { if (window.speechSynthesis) speechSynthesis.speak(new SpeechSynthesisUtterance('')); }, { once: true });
if ('serviceWorker' in navigator && location.protocol.startsWith('http')) {
  const had = !!navigator.serviceWorker.controller;
  navigator.serviceWorker.register('sw.js').catch(() => {});
  navigator.serviceWorker.addEventListener('controllerchange', () => { if (had) toast('Đã có bản mới, mở lại app để dùng'); });
}
