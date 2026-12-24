// Trạng thái, tiện ích giao diện, giọng đọc, micro.
export const { hsk: HSK, words: W, sents: SENT, lessons: L, grammar: G, stories: ST, reflex: RX, pairs: TP, syl: SYL } = window.DATA;

/* ---------- Tiến độ ---------- */
const KEY = 'noi-tieng-trung';
export const GAP = [0, 1, 2, 4, 7, 15, 30, 60, 120];
const blank = () => ({ v: 2, srs: {}, days: {}, les: {}, read: {}, best: {}, level: 1, perDay: 10, goal: 40, rate: 0.85, color: true, py: true, vi: true, voice: '' });
const num = (v, d, lo, hi) => (Number.isFinite(+v) && +v >= lo && +v <= hi ? +v : d);
/** Chỉ nhận các trường biết trước, đúng kiểu — tệp sao lưu có thể đã bị sửa. */
function clean(raw) {
  const s = blank(); if (!raw || typeof raw !== 'object') return s;
  const DAY = /^\d{4}-\d\d-\d\d$/;
  for (const [i, c] of Object.entries(raw.srs || {})) if (W[i] && DAY.test(c?.due)) s.srs[i] = { box: num(c.box, 0, 0, GAP.length - 1), due: c.due };
  for (const [d, x] of Object.entries(raw.days || {})) if (DAY.test(d)) s.days[d] = { xp: num(x?.xp, 0, 0, 1e5), fresh: num(x?.fresh, 0, 0, 1e4), review: num(x?.review, 0, 0, 1e4), talk: num(x?.talk, 0, 0, 1e4) };
  for (const l of L) if (raw.les?.[l.id]) s.les[l.id] = Object.fromEntries(STEPS.map(([k]) => [k, num(raw.les[l.id][k], 0, 0, 100)]).filter(e => e[1]));
  for (const t of ST) if (raw.read?.[t.id]) s.read[t.id] = 1;
  for (const l of [1, 2, 3, 4]) if (raw.best?.[l]) s.best[l] = num(raw.best[l], 0, 0, 100);
  s.level = num(raw.level, 1, 1, 4); s.perDay = num(raw.perDay, 10, 0, 50); s.goal = num(raw.goal, 40, 10, 200); s.rate = num(raw.rate, 0.85, 0.4, 1.2);
  for (const k of ['color', 'py', 'vi']) if (typeof raw[k] === 'boolean') s[k] = raw[k];
  if (typeof raw.voice === 'string') s.voice = raw.voice;
  return s;
}
export const STEPS = [['w', 'Từ mới'], ['t', 'Nghe hội thoại'], ['g', 'Ngữ pháp'], ['x', 'Luyện tập'], ['r', 'Đóng vai']];
export let S = blank();
try { S = clean(JSON.parse(localStorage.getItem(KEY))); } catch { /* chế độ riêng tư hoặc dữ liệu hỏng */ }
export const save = () => { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch { /* hết chỗ hoặc bị chặn */ } };
export const replaceState = raw => { S = clean(raw); save(); };
export const day = (offset = 0) => {
  const d = new Date(); d.setDate(d.getDate() + offset);
  return `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`;
};
export const today = () => (S.days[day()] ||= { xp: 0, fresh: 0, review: 0, talk: 0 });
export function gain(xp, kind) { const t = today(); t.xp += xp; if (kind) t[kind]++; save(); }
export const active = o => (S.days[day(o)]?.xp || 0) > 0;
export function streak() { let i = active(0) ? 0 : -1, n = 0; while (active(i)) { n++; i--; } return n; }
export const lessonDone = l => { const p = S.les[l.id]; return !!(p?.x && p?.r); };
export const learn = i => { if (!S.srs[i]) { S.srs[i] = { box: 1, due: day(1) }; today().fresh++; save(); } };

/* ---------- Giao diện ---------- */
export const $ = id => document.getElementById(id);
export const esc = s => String(s).replace(/[&<>"']/g, c => `&#${c.charCodeAt(0)};`);
export const shuffle = a => { a = [...a]; for (let i = a.length - 1; i > 0; i--) { const j = Math.random() * (i + 1) | 0; [a[i], a[j]] = [a[j], a[i]]; } return a; };
export const sample = (a, n) => shuffle(a).slice(0, n);
export const ico = n => `<svg class="ico" aria-hidden="true"><use href="#i-${n}"/></svg>`;

let hid = 0; const handlers = new Map();
export const on = fn => { handlers.set(++hid, fn); return `data-h="${hid}"`; };
export const btn = (label, fn, cls = '', attr = '') => `<button type="button" class="${cls}" ${attr} ${on(fn)}>${label}</button>`;
document.addEventListener('click', e => {
  const b = e.target.closest('[data-h]'); if (b && !b.disabled) handlers.get(+b.dataset.h)?.(b, e);
});
/** Vẽ một màn hình. keep = vẽ lại tại chỗ, giữ vị trí cuộn và âm thanh. */
export function screen(html, { nav = false, keep = false } = {}) {
  if (!keep) { stopAll(); closeSheet(); $('sheet').innerHTML = ''; }
  $('main').innerHTML = html;
  const live = new Set([...document.querySelectorAll('[data-h]')].map(b => +b.dataset.h));
  for (const k of handlers.keys()) if (!live.has(k)) handlers.delete(k); // bỏ hành động của màn hình cũ
  document.body.classList.toggle('focus', !nav);
  if (!keep) scrollTo(0, 0);
}
export const topbar = (title, back, pct) => `<div class="topbar"><a class="iconbtn" href="${back}" aria-label="Quay lại">${ico('back')}</a>
  ${pct === undefined ? `<h2>${title}</h2>` : `<div class="bar" role="progressbar" aria-label="${title}" aria-valuenow="${Math.round(pct * 100)}" aria-valuemin="0" aria-valuemax="100"><i style="width:${pct * 100}%"></i></div>`}</div>`;
export function sheet(html) { const d = $('sheet'); d.innerHTML = `<div class="sheet-in">${html}</div>`; if (!d.open) d.showModal(); }
export function closeSheet() { const d = $('sheet'); if (d.open) d.close(); }
$('sheet').addEventListener('click', e => { if (e.target === $('sheet')) closeSheet(); });
let toastT; export function toast(msg) { const t = $('toast'); t.textContent = msg; t.hidden = false; clearTimeout(toastT); toastT = setTimeout(() => { t.hidden = true; }, 3500); }

/* ---------- Chữ Hán có pinyin ---------- */
const T = { 1: 'āēīōūǖ', 2: 'áéíóúǘ', 3: 'ǎěǐǒǔǚ', 4: 'àèìòùǜ' };
export const toneOf = s => { for (const t in T) for (const c of s.toLowerCase()) if (T[t].includes(c)) return +t; return 5; };
/** Nối âm tiết theo chính tả pinyin: xī + ān -> xī'ān. */
export const joinPy = py => py.split(' ').reduce((a, s) => a + (a && /^[aoeāáǎàōóǒòēéěè]/i.test(s) ? "'" : '') + s, '');
export function tint(zh, py) {
  if (!S.color || !py) return zh;
  const syl = py.split(' '), c = [...zh]; if (syl.length !== c.length) return zh;
  let last = 5; return c.map((ch, i) => { const t = syl[i] === 'r' ? last : toneOf(syl[i]); last = t; return `<span class="t${t}">${ch}</span>`; }).join('');
}
export const find = (zh, py) => { const c = W.map((w, i) => i).filter(i => W[i][0] === zh); return c.find(i => W[i][1] === py) ?? c[0]; };
/** Câu có thể chạm từng từ để tra. */
export function line(si, { py = S.py, tap = true, hide } = {}) {
  const units = []; let open = '';
  SENT[si][0].forEach(([zh, p], k) => { // dấu câu dính vào từ đứng trước, dấu mở ngoặc dính vào từ đứng sau
    if (!p) { for (const c of zh) if ('“（《'.includes(c) || !units.length) open += c; else units[units.length - 1] += `<span class="pt">${c}</span>`; return; }
    const body = `<span class="p">${py ? joinPy(p) : ''}</span><span class="z">${k === hide ? '<u class="blank"></u>' : tint(zh, p)}</span>`;
    units.push((open ? `<span class="pt">${open}</span>` : '') + (tap && k !== hide ? `<button type="button" class="tok" ${on(() => wordSheet(find(zh, p)))}>${body}</button>` : `<span class="tok">${body}</span>`)); open = '';
  });
  return `<div class="zhline ${py ? '' : 'nopy'}" lang="zh-CN">${units.map(u => `<span class="nw">${u}</span>`).join('')}</div>`;
}
export const text = si => SENT[si][0].map(t => t[0]).join('');
export const vi = si => SENT[si][1];

let openWord = () => {};
export const setWordSheet = fn => { openWord = fn; };
const wordSheet = i => { if (i !== undefined) openWord(i); };

/* ---------- Giọng đọc ---------- */
const tts = window.speechSynthesis;
export let voices = [], voice = null;
export function pickVoice() {
  voices = (tts?.getVoices() || []).filter(v => /^(zh|cmn)/i.test(v.lang) && !/HK|yue|Cantonese/i.test(v.lang + v.name));
  const best = v => (/CN|Hans/i.test(v.lang) ? 2 : 0) + (/natural|premium|enhanced|neural|google/i.test(v.name) ? 1 : 0);
  voice = voices.find(v => v.voiceURI === S.voice) || [...voices].sort((a, b) => best(b) - best(a))[0] || null;
}
if (tts) { pickVoice(); tts.addEventListener?.('voiceschanged', pickVoice); }
// Chữ đứng một mình dễ bị máy đọc sai âm: đọc trong cụm.
const SAY = { '长zhǎng': '长大', '得děi': '我得走了', '还huán': '还书', '只zhī': '一只猫', '地de': '慢慢地', '得de': '跑得快', '着zhe': '看着', '了le': '好了', '过guò': '过去', '行xíng': '行', '教jiāo': '教书', '发fā': '发现' };
export const wordSay = i => SAY[W[i][0] + W[i][1]] || W[i][0];
export function say(txt, rate = S.rate) {
  return new Promise(done => {
    if (!tts) return done();
    if (tts.speaking || tts.pending) tts.cancel();
    const u = new SpeechSynthesisUtterance(txt.replace(/[“”]/g, ''));
    u.lang = 'zh-CN'; u.rate = rate; if (voice) u.voice = voice;
    const t = setTimeout(done, txt.length * 700 / rate + 4000); // vài máy Android không báo khi đọc xong
    u.onend = u.onerror = () => { clearTimeout(t); done(); };
    say.now = u; tts.speak(u); // giữ tham chiếu, nếu không Chrome có thể bỏ sự kiện onend
  });
}
export const spk = (txt, rate, label = '') => btn(ico('sound') + label, () => say(txt, rate), label ? 'soft' : 'iconbtn soft', label ? '' : 'aria-label="Nghe"');
let playId = 0;
/** Đọc lần lượt nhiều câu, tô sáng câu đang đọc. */
export async function playAll(list) {
  const id = ++playId;
  for (const [si, el] of list) {
    if (id !== playId) break;
    document.querySelectorAll('.playing').forEach(x => x.classList.remove('playing'));
    $(el)?.classList.add('playing'); $(el)?.scrollIntoView({ block: 'nearest', behavior: 'smooth' });
    await say(text(si)); await new Promise(r => setTimeout(r, 350));
  }
  if (id === playId) document.querySelectorAll('.playing').forEach(x => x.classList.remove('playing'));
}
export const voiceNote = () => {
  if (tts && voices.length) return '';
  const inApp = /FBAN|FBAV|Zalo|Instagram|Line\//i.test(navigator.userAgent), ios = /iPhone|iPad/i.test(navigator.userAgent);
  if (tts && !inApp && !voiceNote.late) return '';
  return `<div class="note warn"><b>Chưa có giọng đọc tiếng Trung.</b> ${inApp ? 'Bạn đang mở trong ứng dụng khác (Zalo, Facebook…). Hãy bấm ⋯ rồi chọn “Mở bằng trình duyệt”.'
    : ios ? 'Vào Cài đặt → Trợ năng → Nội dung được đọc → Giọng nói → Tiếng Trung, tải một giọng rồi mở lại app.'
    : 'Trên Android: Cài đặt → tìm “Chuyển văn bản thành giọng nói” → cài dữ liệu tiếng Trung. Trên máy tính nên dùng Chrome hoặc Edge.'}</div>`;
};

/* ---------- Micro ---------- */
export const Rec = window.SpeechRecognition || window.webkitSpeechRecognition;
let rec = null, recorder = null, recUrl = null;
export function stopAll() {
  playId++; tts?.cancel();
  if (rec) { rec.onresult = rec.onerror = rec.onend = null; rec.abort(); rec = null; }
  if (recorder?.state === 'recording') recorder.stop();
}
const CN = '零一二三四五六七八九';
export function numCn(n) {
  n = +n; if (n < 10) return CN[n];
  if (n > 9999) return [...String(n)].map(d => CN[d]).join('');
  let out = '', zero = false;
  for (const [v, u] of [[1000, '千'], [100, '百'], [10, '十'], [1, '']]) {
    const d = Math.floor(n / v) % 10;
    if (d) { if (zero) out += '零'; out += (d === 2 && v === 1000 ? '两' : CN[d]) + u; zero = false; } else if (out) zero = true;
  }
  return out.replace(/^一十/, '十');
}
const syllables = s => [...s.replace(/(\d+):(\d+)/g, (_, a, b) => numCn(a) + '点' + (+b ? numCn(b) + '分' : '')).replace(/\d+/g, numCn)].filter(c => /\p{Script=Han}/u.test(c)).map(c => SYL[c] || c);
/** Độ giống (0–100) theo âm, bỏ qua thanh điệu; kèm vị trí các chữ nói đúng trong câu mẫu. */
export function compare(target, heard) {
  const a = syllables(target), b = syllables(heard), t = Array.from({ length: a.length + 1 }, () => Array(b.length + 1).fill(0));
  for (let i = 1; i <= a.length; i++) for (let j = 1; j <= b.length; j++) t[i][j] = a[i - 1] === b[j - 1] ? t[i - 1][j - 1] + 1 : Math.max(t[i - 1][j], t[i][j - 1]);
  const hit = new Set(); let i = a.length, j = b.length;
  while (i && j) if (a[i - 1] === b[j - 1]) { hit.add(--i); j--; } else if (t[i - 1][j] >= t[i][j - 1]) i--; else j--;
  return { pct: a.length + b.length ? Math.round(200 * hit.size / (a.length + b.length)) : 0, hit };
}
const RECERR = { 'not-allowed': 'Bạn chưa cho phép dùng micro. Hãy bật quyền micro cho trang này.', 'service-not-allowed': 'Trình duyệt này không cho nhận giọng nói. Hãy dùng nút ghi âm.', network: 'Nhận giọng nói cần có mạng.', 'language-not-supported': 'Máy chưa hỗ trợ nhận tiếng Trung.' };
/** Nghe một câu; gọi done(danh sách phương án) hoặc fail(lời nhắn). */
export function hear(done, fail) {
  stopAll();
  const r = rec = new Rec(); r.lang = 'zh-CN'; r.maxAlternatives = 4; r.interimResults = false;
  let ended = false; const end = f => { if (!ended) { ended = true; f(); } };
  r.onresult = e => end(() => done([...e.results[0]].map(x => x.transcript)));
  r.onerror = e => end(() => fail(RECERR[e.error] || 'Máy chưa nghe rõ. Bấm rồi nói lại nhé.'));
  r.onend = () => end(() => fail('Máy chưa nghe rõ. Bấm rồi nói lại nhé.'));
  try { r.start(); } catch { end(() => fail('Không mở được micro.')); }
}
/** Ghi âm tối đa ms; trả về Blob hoặc null nếu không dùng được micro. */
export async function record(ms, onStart) {
  stopAll();
  let stream; try { stream = await navigator.mediaDevices.getUserMedia({ audio: { echoCancellation: false, noiseSuppression: false } }); } catch { return null; }
  return new Promise(done => {
    const parts = [], r = recorder = new MediaRecorder(stream);
    r.ondataavailable = e => parts.push(e.data);
    r.onstop = () => { stream.getTracks().forEach(t => t.stop()); done(new Blob(parts, { type: r.mimeType })); };
    r.start(); onStart?.(); setTimeout(() => r.state === 'recording' && r.stop(), ms);
  });
}
export const stopRecord = () => { if (recorder?.state === 'recording') { recorder.stop(); return true; } return false; };
/** Khối luyện nói một câu: nghe mẫu, chấm, ghi âm. onOk gọi khi khớp từ 80%. */
export function speakBox(target, { model = true, onOk } = {}) {
  const id = 'sp' + (++hid), out = () => $(id);
  const judge = alts => {
    const best = alts.map(a => [compare(target, a), a]).sort((x, y) => y[0].pct - x[0].pct)[0], ok = best[0].pct >= 80;
    let k = -1; const marked = [...target].map(c => (/\p{Script=Han}/u.test(c) ? `<span class="${best[0].hit.has(++k) ? 'ok' : 'bad'}">${c}</span>` : c)).join('');
    if (!out()) return;
    out().innerHTML = `<div class="result ${ok ? 'good' : 'meh'}"><div lang="zh-CN" class="zh">${marked}</div><div class="mute">Máy nghe được: <span lang="zh-CN">${esc(best[1])}</span></div><b>${ok ? 'Rõ rồi!' : 'Chưa rõ phần gạch chân'} · khớp ${best[0].pct}%</b></div>`;
    if (ok) { gain(2, 'talk'); onOk?.(); }
  };
  return `<div class="speak"><div class="row mid">${model ? spk(target, undefined, 'Mẫu') + spk(target, 0.5, 'Chậm') : ''}
    ${Rec ? btn(ico('mic') + 'Nói', () => { out().innerHTML = '<p class="mute">Đang nghe… hãy nói</p>'; hear(judge, m => { if (out()) out().innerHTML = `<p class="mute">${m}</p>`; }); }, 'primary') : ''}
    ${btn(ico('rec') + 'Ghi âm', async b => {
      if (stopRecord()) return;
      const blob = await record(15000, () => { b.innerHTML = ico('stop') + 'Dừng'; });
      if (!b.isConnected || !out()) return;
      b.innerHTML = ico('rec') + 'Ghi âm';
      if (!blob) { out().innerHTML = '<p class="mute">Không dùng được micro. Hãy kiểm tra quyền micro của trình duyệt.</p>'; return; }
      if (recUrl) URL.revokeObjectURL(recUrl); recUrl = URL.createObjectURL(blob);
      out().innerHTML = `<audio controls src="${recUrl}"></audio><p class="mute">Nghe lại rồi so với giọng mẫu.</p>`;
    }, Rec ? 'soft' : 'primary')}</div><div id="${id}" class="out" aria-live="polite">${Rec ? '' : '<p class="mute">Trình duyệt này không chấm giọng được; hãy ghi âm và tự so.</p>'}</div></div>`;
}
