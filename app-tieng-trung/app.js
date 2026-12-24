'use strict';
const { words: W, dialogs: D, grammar: G, chars: CH } = window.DATA;
const main = document.getElementById('main');
const GAP = [0, 1, 2, 4, 7, 15, 30, 60]; // số ngày chờ theo mức nhớ
const KEY = 'noi-tieng-trung-v1';

/* ---------- Lưu tiến độ ---------- */
const blank = () => ({ srs: {}, days: {}, done: {}, level: 1, perDay: 10, rate: 0.85 });
let S = blank();
try { S = Object.assign(blank(), JSON.parse(localStorage.getItem(KEY))); } catch {}
const save = () => { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch {} };
const day = (offset = 0) => {
  const d = new Date(); d.setDate(d.getDate() + offset);
  return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`;
};
function log(k) { const t = S.days[day()] ||= { review: 0, fresh: 0, talk: 0 }; t[k]++; save(); }
function streak() {
  let n = 0, i = S.days[day()] ? 0 : -1;
  while (S.days[day(i)]) { n++; i--; }
  return n;
}

/* ---------- Tiện ích ---------- */
const esc = s => String(s).replace(/[&<>"']/g, c => `&#${c.charCodeAt(0)};`);
const shuffle = a => { a = [...a]; for (let i = a.length - 1; i > 0; i--) { const j = Math.random() * (i + 1) | 0; [a[i], a[j]] = [a[j], a[i]]; } return a; };
let handlers = [];
/** Tạo nút; hành động được gắn lại mỗi lần vẽ màn hình. */
const btn = (label, fn, cls = '') => `<button class="${cls}" data-h="${handlers.push(fn) - 1}">${label}</button>`;
function draw(build) { stopAll(); handlers = []; main.innerHTML = build(); }
function redraw(build) { handlers = []; main.innerHTML = build(); }
main.addEventListener('click', e => { const b = e.target.closest('[data-h]'); if (b) handlers[b.dataset.h](b); });

/* ---------- Đọc tiếng Trung ---------- */
const tts = window.speechSynthesis;
let voice = null, playToken = 0;
const pickVoice = () => {
  const v = tts?.getVoices().filter(v => /^(zh|cmn)/i.test(v.lang) && !/HK|yue|TW/i.test(v.lang + v.name)) || [];
  voice = v.find(v => /CN/i.test(v.lang)) || v[0] || null;
};
if (tts) { pickVoice(); tts.onvoiceschanged = pickVoice; }
function say(text, rate = S.rate) {
  return new Promise(done => {
    if (!tts) return done();
    tts.cancel();
    const u = new SpeechSynthesisUtterance(text);
    u.lang = 'zh-CN'; u.rate = rate; if (voice) u.voice = voice;
    u.onend = u.onerror = () => done();
    tts.speak(u);
  });
}
const spk = (text, label = '🔊', rate) => btn(label, () => say(text, rate));
const voiceWarn = () => !tts || (tts.getVoices().length && !voice)
  ? `<div class="card bad">Máy này chưa có giọng đọc tiếng Trung. Hãy cài giọng “Chinese (China)” trong phần Đọc văn bản của điện thoại, hoặc mở bằng Chrome/Safari.</div>` : '';

/* ---------- Nghe người học nói ---------- */
const Rec = window.SpeechRecognition || window.webkitSpeechRecognition;
let rec = null, recorder = null, recUrl = null;
function stopAll() {
  playToken++; tts?.cancel();
  if (rec) { rec.onresult = rec.onerror = rec.onend = null; rec.abort(); rec = null; }
  if (recorder?.state === 'recording') recorder.stop();
}
const CN = '零一二三四五六七八九';
function numCn(n) {
  n = +n; if (n < 10) return CN[n];
  if (n > 9999) return [...String(n)].map(d => CN[d]).join('');
  let out = '', zero = false;
  for (const [v, u] of [[1000, '千'], [100, '百'], [10, '十'], [1, '']]) {
    const d = Math.floor(n / v) % 10;
    if (d) { if (zero) out += '零'; out += (d === 2 && v >= 1000 ? '两' : CN[d]) + u; zero = false; } else if (out) zero = true;
  }
  return out.replace(/^一十/, '十');
}
const syllables = s => [...s.replace(/\d+/g, numCn)].filter(c => /\p{Script=Han}/u.test(c)).map(c => CH[c] || c);
/** Độ giống nhau (0–100) giữa câu mẫu và câu nhận được, so theo âm, bỏ qua thanh điệu. */
function score(target, heard) {
  const a = syllables(target), b = syllables(heard);
  const t = Array.from({ length: a.length + 1 }, () => Array(b.length + 1).fill(0));
  for (let i = 1; i <= a.length; i++) for (let j = 1; j <= b.length; j++)
    t[i][j] = a[i - 1] === b[j - 1] ? t[i - 1][j - 1] + 1 : Math.max(t[i - 1][j], t[i][j - 1]);
  return a.length + b.length ? Math.round(200 * t[a.length][b.length] / (a.length + b.length)) : 0;
}
function listen(target, out) {
  if (!Rec) return;
  stopAll();
  rec = new Rec(); rec.lang = 'zh-CN'; rec.maxAlternatives = 3;
  let got = false;
  out.textContent = '🎙️ Đang nghe… hãy nói';
  rec.onresult = e => {
    got = true;
    const best = [...e.results[0]].map(r => [score(target, r.transcript), r.transcript]).sort((x, y) => y[0] - x[0])[0];
    out.innerHTML = `Máy nghe được: <b>${esc(best[1])}</b><br><span class="${best[0] >= 80 ? 'ok' : 'bad'}">Khớp ${best[0]}% ${best[0] >= 80 ? '– tốt!' : '– nghe mẫu rồi thử lại'}</span>`;
  };
  rec.onerror = e => { got = true; out.textContent = e.error === 'not-allowed' ? 'Bạn chưa cho phép dùng micro.' : 'Máy chưa nghe được. Thử lại nhé.'; };
  rec.onend = () => { if (!got) out.textContent = 'Máy chưa nghe được. Thử lại nhé.'; };
  try { rec.start(); } catch { out.textContent = 'Không mở được micro.'; }
}
async function record(button, out) {
  if (recorder?.state === 'recording') { recorder.stop(); return; }
  stopAll();
  try {
    const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
    if (!button.isConnected) { stream.getTracks().forEach(t => t.stop()); return; }
    const parts = []; recorder = new MediaRecorder(stream);
    recorder.ondataavailable = e => parts.push(e.data);
    recorder.onstop = () => {
      stream.getTracks().forEach(t => t.stop());
      button.textContent = '⏺ Ghi âm';
      if (recUrl) URL.revokeObjectURL(recUrl);
      recUrl = URL.createObjectURL(new Blob(parts, { type: recorder.mimeType }));
      out.innerHTML = `<audio controls src="${recUrl}"></audio><div class="mute">Nghe lại mình và so với giọng mẫu.</div>`;
    };
    recorder.start(); button.textContent = '⏹ Dừng';
    setTimeout(((r) => () => r.state === 'recording' && r.stop())(recorder), 15000);
  } catch { out.textContent = 'Không dùng được micro (kiểm tra quyền truy cập).'; }
}
/** Khối luyện nói: chấm bằng nhận giọng nói + tự ghi âm nghe lại. */
function speakBox(target) {
  const id = 'o' + handlers.length;
  const out = () => document.getElementById(id);
  return `<div class="row center">${spk(target, '🔊 Mẫu')}${spk(target, '🐢 Chậm', 0.55)}
    ${Rec ? btn('🎤 Nói', () => listen(target, out()), 'primary') : ''}${btn('⏺ Ghi âm', b => record(b, out()))}</div>
    <div id="${id}" class="center">${Rec ? '' : '<span class="mute">Trình duyệt này không chấm giọng được; hãy ghi âm và tự so.</span>'}</div>`;
}

/* ---------- Ôn từ (lặp lại ngắt quãng) ---------- */
const due = () => Object.keys(S.srs).filter(i => W[i] && S.srs[i].due <= day()).map(Number);
const freshLeft = () => Math.max(0, S.perDay - (S.days[day()]?.fresh || 0));
function freshWords() {
  // Thứ tự xáo cố định để không học dồn các từ cùng vần.
  return W.map((w, i) => i).filter(i => W[i][3] >= S.level && !S.srs[i])
    .sort((a, b) => W[a][3] - W[b][3] || (a * 7919 % 1201) - (b * 7919 % 1201));
}
function session(queue) {
  if (!queue.length) return draw(() => `<div class="card center"><h2>Xong rồi! 🎉</h2>${btn('Về trang chính', tabs.home, 'primary')}</div>`);
  const i = queue[0], [zh, py, vi, lv] = W[i], card = S.srs[i];
  const mode = !card ? 'new' : card.box >= 3 ? 'say' : card.box === 2 ? 'read' : 'hear';
  const front = {
    hear: () => `<p class="center mute">Nghe và nhớ lại nghĩa</p><div class="row center">${spk(zh, '🔊 Nghe lại')}</div>`,
    read: () => `<p class="center mute">Đọc to và nhớ nghĩa</p><div class="zh big">${zh}</div>`,
    say: () => `<p class="center mute">Nói từ này bằng tiếng Trung</p><h2 class="center">${esc(vi)}</h2>`,
  };
  const answer = () => `<div class="zh big">${zh}</div><p class="center py">${py}</p><h3 class="center">${esc(vi)}</h3><p class="center mute">HSK ${lv}</p>${speakBox(zh)}`;
  const grade = ok => {
    if (!card) log('fresh'); else log('review');
    const box = ok ? Math.min((card?.box || 0) + 1, GAP.length - 1) : 0;
    S.srs[i] = { box, due: day(GAP[box]) }; save();
    session(ok ? queue.slice(1) : [...queue.slice(1), i]);
  };
  const show = open => () => `<p class="mute">Còn ${queue.length} thẻ</p><div class="card">${open ? answer() : front[mode]()}</div>
    <div class="row center">${!open ? btn('Xem đáp án', () => redraw(show(true)), 'primary')
      : mode === 'new' ? btn('Đã hiểu, học tiếp', () => grade(true), 'primary')
      : btn('Chưa nhớ', () => grade(false)) + btn('Nhớ rồi', () => grade(true), 'primary')}
    ${btn('Dừng', tabs.home)}</div>`;
  draw(show(mode === 'new'));
  if (mode === 'hear' || mode === 'new') say(zh);
}
function quiz(level, n = 0, right = 0) {
  if (n === 10) return draw(() => `<div class="card center"><h2>Đúng ${right}/10</h2>${btn('Làm lại', () => quiz(level), 'primary')} ${btn('Thoát', tabs.words)}</div>`);
  const pool = W.filter(w => w[3] === level), ans = pool[Math.random() * pool.length | 0];
  const opts = shuffle([ans, ...shuffle(pool.filter(w => w[2] !== ans[2] && w[0] !== ans[0])).slice(0, 3)]);
  const show = picked => () => `<p class="mute">Câu ${n + 1}/10 · đúng ${right}</p><div class="card center"><p>Bạn nghe thấy từ nào?</p>${spk(ans[0], '🔊 Nghe')}
    ${picked ? `<div class="zh big">${ans[0]}</div><p class="py">${ans[1]}</p>` : ''}</div>
    <div class="list">${opts.map(o => btn(`${picked ? (o === ans ? '✅ ' : o === picked ? '❌ ' : '') : ''}${esc(o[2])}`, () => !picked && redraw(show(o)))).join('')}</div>
    ${picked ? btn('Tiếp', () => quiz(level, n + 1, right + (picked === ans)), 'primary') : ''} ${btn('Thoát', tabs.words)}`;
  draw(show(null)); say(ans[0]);
}

/* ---------- Hội thoại ---------- */
let showPy = true, showVi = true;
const lineHtml = ([zh, py, vi], k) => `<div class="card line ${k % 2 ? 'b' : ''}"><div class="mute">${k % 2 ? 'B' : 'A'}</div>
  <div class="zh">${zh}</div>${showPy ? `<div class="py">${py}</div>` : ''}${showVi ? `<div class="mute">${esc(vi)}</div>` : ''}`;
function dialog(n) {
  const d = D[n];
  const show = () => `${btn('← Danh sách', tabs.talk)}<h2>${esc(d.title)} <span class="mute">HSK ${d.level}</span></h2>
    <p class="mute">Bước 1: nghe cả bài. Bước 2: bấm 🗣️ và nhại theo từng câu. Bước 3: đóng vai.</p>
    <div class="row">${btn('▶ Nghe cả bài', async () => { const t = ++playToken; for (const l of d.lines) { if (t !== playToken) return; await say(l[0]); } }, 'primary')}
    ${btn('⏹', stopAll)}${btn('Pinyin', () => { showPy = !showPy; redraw(show); }, showPy ? 'on' : '')}${btn('Nghĩa', () => { showVi = !showVi; redraw(show); }, showVi ? 'on' : '')}</div>
    ${d.lines.map((l, k) => `${lineHtml(l, k)}<div class="row">${spk(l[0])}${btn('🗣️ Nhại theo', b => { b.parentElement.innerHTML = speakBox(l[0]); say(l[0]); })}</div></div>`).join('')}
    <div class="card center"><h3>Đóng vai – bạn muốn là ai?</h3><div class="row center">${btn('Tôi là A', () => role(n, 0), 'primary')}${btn('Tôi là B', () => role(n, 1), 'primary')}</div></div>`;
  draw(show);
}
function role(n, me, k = 0, hint = false) {
  const d = D[n];
  if (k >= d.lines.length) {
    S.done[n] = true; log('talk');
    return draw(() => `<div class="card center"><h2>Hết hội thoại 👏</h2><p>Thử đổi vai để nói được cả hai phía.</p>
      ${btn('Đổi vai', () => role(n, 1 - me), 'primary')} ${btn('Danh sách', tabs.talk)}</div>`);
  }
  const l = d.lines[k], mine = k % 2 === me;
  const show = open => () => `<p class="mute">${esc(d.title)} · câu ${k + 1}/${d.lines.length}</p>
    <div class="card center">${mine ? `<p class="mute">Lượt của bạn. Nói bằng tiếng Trung:</p><h3>${esc(l[2])}</h3>
      ${open ? `<div class="zh">${l[0]}</div><div class="py">${l[1]}</div>` : ''}${speakBoxRole(l[0], open)}`
      : `<p class="mute">Người kia nói:</p>${open ? `<div class="zh">${l[0]}</div><div class="py">${l[1]}</div><div class="mute">${esc(l[2])}</div>` : '<p>👂 Nghe và đoán nghĩa</p>'}<div class="row center">${spk(l[0], '🔊 Nghe lại')}</div>`}</div>
    <div class="row center">${open ? '' : btn(mine ? 'Xem gợi ý' : 'Xem chữ', () => redraw(show(true)))}${btn('Câu tiếp →', () => role(n, me, k + 1), 'primary')}${btn('Thoát', () => dialog(n))}</div>`;
  draw(show(hint));
  if (!mine) say(l[0]);
}
// Khi đóng vai, chỉ phát mẫu sau khi đã xem gợi ý.
function speakBoxRole(target, open) {
  const html = speakBox(target);
  if (open) return html;
  const t = document.createElement('template'); t.innerHTML = html;
  [...t.content.querySelectorAll('button')].filter(b => /^(🔊|🐢)/.test(b.textContent)).forEach(b => b.remove());
  return t.innerHTML;
}

/* ---------- Phát âm ---------- */
const INITIALS = [
  ['b', '爸', 'như “p” trong tiếng Việt (không bật hơi)'], ['p', '怕', '“p” bật hơi mạnh'], ['m', '妈', 'như “m”'], ['f', '发', 'như “ph”'],
  ['d', '大', 'như “t” (không bật hơi)'], ['t', '他', 'như “th”'], ['n', '那', 'như “n”'], ['l', '拉', 'như “l” — đừng lẫn với n'],
  ['g', '哥', 'như “c/k”'], ['k', '可', '“k” bật hơi, gần “kh” nhưng có tắc'], ['h', '喝', 'gần “kh” nhẹ'],
  ['j', '鸡', 'gần “ch”, mặt lưỡi áp ngạc, không bật hơi'], ['q', '七', 'như j nhưng bật hơi'], ['x', '西', 'gần “x”, mặt lưỡi nâng, miệng cười'],
  ['zh', '知', 'uốn lưỡi, gần “tr” (không bật hơi)'], ['ch', '吃', 'như zh nhưng bật hơi'], ['sh', '是', 'uốn lưỡi, gần “s” miền Nam'], ['r', '日', 'uốn lưỡi, gần “r” nhẹ, không rung'],
  ['z', '字', 'gần “ch” đầu lưỡi chạm răng, không bật hơi'], ['c', '次', 'như z nhưng bật hơi mạnh'], ['s', '四', 'đầu lưỡi sau răng, gần “x”']];
const FINALS = [['a', '啊'], ['o', '哦'], ['e', '饿'], ['i', '一'], ['u', '五'], ['ü', '鱼'], ['ai', '爱'], ['ei', '北'], ['ao', '奥'], ['ou', '欧'],
  ['an', '安'], ['en', '恩'], ['ang', '昂'], ['eng', '冷'], ['ong', '红'], ['er', '二'], ['ia', '家'], ['ie', '写'], ['iao', '小'], ['iu', '六'],
  ['ian', '天'], ['in', '新'], ['iang', '想'], ['ing', '听'], ['ua', '花'], ['uo', '多'], ['uai', '快'], ['ui', '水'], ['uan', '关'], ['un', '问'], ['üe', '月'], ['üan', '远']];
const PAIRS = [['四', 'sì', '是', 'shì'], ['字', 'zì', '志', 'zhì'], ['次', 'cì', '赤', 'chì'], ['鸡', 'jī', '知', 'zhī'], ['七', 'qī', '吃', 'chī'], ['西', 'xī', '失', 'shī'],
  ['路', 'lù', '绿', 'lǜ'], ['男', 'nán', '蓝', 'lán'], ['八', 'bā', '趴', 'pā'], ['大', 'dà', '踏', 'tà'], ['山', 'shān', '伤', 'shāng'], ['心', 'xīn', '星', 'xīng'],
  ['妈', 'mā', '麻', 'má'], ['马', 'mǎ', '骂', 'mà'], ['买', 'mǎi', '卖', 'mài'], ['汤', 'tāng', '糖', 'táng'], ['问', 'wèn', '吻', 'wěn']];
const PRACTICE = [['1 + 1', '今天', 'jīn tiān'], ['1 + 4', '高兴', 'gāo xìng'], ['2 + 2', '学习', 'xué xí'], ['2 + 3', '苹果', 'píng guǒ'],
  ['3 + 3 → 2 + 3', '你好', 'ní hǎo'], ['3 + 4', '好看', 'hǎo kàn'], ['4 + 4', '再见', 'zài jiàn'], ['4 + 1', '认真', 'rèn zhēn'], ['不 + 4 → bú', '不是', 'bú shì'], ['一 + 4 → yí', '一样', 'yí yàng']];
function earTest(n = 0, right = 0) {
  if (n === 10) return draw(() => `<div class="card center"><h2>Đúng ${right}/10</h2>${btn('Làm lại', () => earTest(), 'primary')} ${btn('Thoát', tabs.sound)}</div>`);
  const p = PAIRS[Math.random() * PAIRS.length | 0], k = Math.random() < .5 ? 0 : 2;
  const show = picked => () => `<p class="mute">Câu ${n + 1}/10 · đúng ${right}</p><div class="card center">${spk(p[k], '🔊 Nghe', 0.7)}
    <div class="row center">${[0, 2].map(o => btn(`${picked !== null ? (o === k ? '✅ ' : o === picked ? '❌ ' : '') : ''}${p[o + 1]} <span class="zh">${p[o]}</span>`, () => picked === null && redraw(show(o)))).join('')}</div></div>
    ${picked !== null ? btn('Tiếp', () => earTest(n + 1, right + (picked === k)), 'primary') : ''} ${btn('Thoát', tabs.sound)}`;
  draw(show(null)); say(p[k], 0.7);
}

/* ---------- Ngữ pháp ---------- */
function build(g, e, picked = [], order) {
  const x = G[g].examples[e];
  if (!order) { order = shuffle(x.parts.map((_, i) => i)); if (order.join() === x.parts.map((_, i) => i).join()) order.reverse(); }
  const full = picked.length === x.parts.length;
  const ok = full && picked.map(i => x.parts[i]).join('') === x.parts.join('');
  const next = G[g].examples[e + 1] ? () => build(g, e + 1) : tabs.grammar;
  redraw(() => `<h2>${esc(G[g].title)}</h2><div class="card"><p>Xếp thành câu: <b>${esc(x.vi)}</b></p>
    <div class="row slot">${picked.map(i => btn(x.parts[i], () => build(g, e, picked.filter(p => p !== i), order), 'chip')).join('')}</div>
    <div class="row">${order.filter(i => !picked.includes(i)).map(i => btn(x.parts[i], () => build(g, e, [...picked, i], order), 'chip')).join('')}</div>
    ${full ? (ok ? `<p class="ok">Đúng!</p><div class="py">${x.py}</div>${speakBox(x.parts.join(''))}` : '<p class="bad">Chưa đúng. Bấm vào ô phía trên để gỡ ra.</p>') : ''}</div>
    ${ok ? btn('Tiếp →', next, 'primary') : ''} ${btn('Thoát', tabs.grammar)}`);
}

/* ---------- Các màn hình chính ---------- */
let wordLevel = 1, query = '';
const tabs = {
  home() {
    const d = due(), fresh = freshWords().slice(0, freshLeft()), t = S.days[day()] || { talk: 0 };
    const next = D.findIndex((x, i) => x.level >= S.level && !S.done[i]);
    const learned = Object.values(S.srs).filter(c => c.box >= 3).length;
    const opt = (list, cur, f = x => x) => list.map(v => `<option value="${v}" ${v === cur ? 'selected' : ''}>${f(v)}</option>`).join('');
    draw(() => `${voiceWarn()}<div class="card"><h2>🔥 Chuỗi ${streak()} ngày</h2><p class="mute">Đã gặp ${Object.keys(S.srs).length}/${W.length} từ · nhớ chắc ${learned} · xong ${Object.keys(S.done).length}/${D.length} hội thoại</p></div>
      <div class="card"><h3>1. Ôn từ đến hạn (${d.length})</h3>${d.length ? btn('Ôn ngay', () => session(shuffle(d)), 'primary') : '<p class="mute">Không có từ đến hạn.</p>'}</div>
      <div class="card"><h3>2. Học từ mới (${fresh.length})</h3>${fresh.length ? btn('Học', () => session(fresh), 'primary') : '<p class="mute">Đã đủ từ mới hôm nay.</p>'}</div>
      <div class="card"><h3>3. Một hội thoại ${t.talk ? '✅' : ''}</h3>${next >= 0 ? btn(esc(D[next].title), () => dialog(next), 'primary') : btn('Ôn lại hội thoại', tabs.talk)}</div>
      <div class="card"><h3>4. Nói thật với người thật</h3><p class="mute">App giúp bạn nghe, nhớ và phản xạ. Muốn lưu loát, mỗi tuần hãy nói chuyện 2–3 buổi (15–30 phút) với giáo viên hoặc bạn người Trung, và dùng lại câu vừa học.</p></div>
      <div class="card"><h3>Cài đặt</h3>
        <div class="row">Bắt đầu từ <select id="level">${opt([1, 2, 3, 4], S.level, v => 'HSK ' + v)}</select></div>
        <div class="row">Từ mới mỗi ngày <select id="perDay">${opt([5, 10, 15, 20, 30], S.perDay)}</select></div>
        <div class="row">Tốc độ đọc <select id="rate">${opt([0.6, 0.75, 0.85, 1], S.rate, v => v + '×')}</select></div>
        <div class="row">${btn('Sao lưu tiến độ', exportData)}<label class="btn">Khôi phục<input type="file" id="import" accept=".json" hidden></label></div>
        <p class="mute">Tiến độ chỉ lưu trên máy này.</p></div>`);
  },
  talk() {
    draw(() => [1, 2, 3, 4].map(lv => `<h2>HSK ${lv}</h2><div class="list">${D.map((d, i) => d.level === lv ? btn(`${S.done[i] ? '✅' : '💬'} ${esc(d.title)}`, () => dialog(i)) : '').join('')}</div>`).join(''));
  },
  words() {
    const rows = () => {
      const q = query.trim().toLowerCase();
      const plain = s => s.normalize('NFD').replace(/\p{M}/gu, '').replace(/đ/g, 'd').toLowerCase();
      const hit = q
        ? W.filter(w => w[0].includes(q) || plain(w[1]).replace(/ /g, '').includes(plain(q).replace(/ /g, '')) || w[2].toLowerCase().includes(q))
        : W.filter(w => w[3] === wordLevel);
      return `<p class="mute">${hit.length} từ</p><div class="card">${hit.slice(0, 700).map(w => `<div class="item"><div><span class="zh">${w[0]}</span> <span class="py">${w[1]}</span><div class="mute">${esc(w[2])} · HSK ${w[3]}</div></div>${spk(w[0])}</div>`).join('')}</div>`;
    };
    const page = () => `<input type="search" id="q" placeholder="Tìm chữ Hán, pinyin hoặc nghĩa…" value="${esc(query)}">
      <div class="row">${[1, 2, 3, 4].map(l => btn('HSK ' + l, () => { wordLevel = l; query = ''; redraw(page); }, l === wordLevel ? 'on' : '')).join('')}
      ${btn('🎧 Trắc nghiệm nghe', () => quiz(wordLevel), 'primary')}</div><div id="rows">${rows()}</div>`;
    draw(page);
    main.oninput = e => { if (e.target.id !== 'q') return; query = e.target.value; document.getElementById('rows').innerHTML = rows(); };
  },
  sound() {
    draw(() => `${voiceWarn()}<div class="card"><h3>4 thanh điệu</h3><p class="mute">Thanh 1 cao và bằng · thanh 2 đi lên (gần dấu sắc) · thanh 3 xuống thấp (gần dấu hỏi) · thanh 4 rơi mạnh từ cao xuống. Thanh nhẹ đọc ngắn.</p>
        <div class="row">${[['妈', 'mā'], ['麻', 'má'], ['马', 'mǎ'], ['骂', 'mà'], ['吗', 'ma']].map(([z, p]) => spk(z, `${p} ${z}`, 0.6)).join('')}</div></div>
      <div class="card"><h3>Ghép thanh và biến điệu</h3>${PRACTICE.map(([t, z, p]) => `<div class="item"><div><span class="zh">${z}</span> <span class="py">${p}</span><div class="mute">${t}</div></div>${spk(z)}${btn('🗣️', () => pron(z, p))}</div>`).join('')}</div>
      <div class="card"><h3>Luyện tai phân biệt âm giống nhau</h3>${btn('🎧 Kiểm tra 10 câu', () => earTest(), 'primary')}<p class="mute">Giọng máy đọc chữ đơn đôi khi không chuẩn; hãy đối chiếu thêm với người bản xứ.</p></div>
      <div class="card"><h3>Thanh mẫu (phụ âm đầu)</h3>${INITIALS.map(([p, z, tip]) => `<div class="item"><div><b class="py">${p}</b> <span class="zh">${z}</span><div class="mute">${tip}</div></div>${spk(z, '🔊', 0.6)}</div>`).join('')}<p class="mute">So sánh với tiếng Việt chỉ là gần đúng.</p></div>
      <div class="card"><h3>Vận mẫu</h3><div class="row">${FINALS.map(([p, z]) => spk(z, `${p} <span class="zh">${z}</span>`, 0.6)).join('')}</div></div>`);
  },
  grammar() {
    draw(() => G.map((g, i) => `<div class="card"><h3>${esc(g.title)} <span class="mute">HSK ${g.level}</span></h3><p>${esc(g.note)}</p>
      ${g.examples.map(x => `<div class="item"><div><div class="zh">${x.parts.join('')}</div><div class="py">${x.py}</div><div class="mute">${esc(x.vi)}</div></div>${spk(x.parts.join(''))}</div>`).join('')}
      ${btn('Luyện xếp câu', () => build(i, 0))}</div>`).join(''));
  },
};
function pron(z, p) { draw(() => `<div class="card center"><div class="zh big">${z}</div><p class="py">${p}</p>${speakBox(z)}</div>${btn('← Quay lại', tabs.sound)}`); }

function exportData() {
  const a = document.createElement('a');
  a.href = URL.createObjectURL(new Blob([JSON.stringify(S)], { type: 'application/json' }));
  a.download = `tien-do-tieng-trung-${day()}.json`; a.click();
}
main.addEventListener('change', async e => {
  const { id, value } = e.target;
  if (['level', 'perDay', 'rate'].includes(id)) { S[id] = +value; save(); tabs.home(); }
  if (id === 'import') {
    try {
      const data = JSON.parse(await e.target.files[0].text());
      if (typeof data?.srs !== 'object') throw 0;
      S = Object.assign(blank(), data); save(); tabs.home();
    } catch { alert('Tệp không đúng định dạng.'); }
  }
});
document.getElementById('nav').addEventListener('click', e => {
  const b = e.target.closest('[data-tab]'); if (!b) return;
  for (const x of e.currentTarget.children) x.classList.toggle('on', x === b);
  scrollTo(0, 0); tabs[b.dataset.tab]();
});
document.querySelector('[data-tab=home]').click();
if ('serviceWorker' in navigator && location.protocol.startsWith('http')) navigator.serviceWorker.register('sw.js');
