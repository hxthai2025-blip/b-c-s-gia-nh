// Tính mọi bảng số có đánh dấu trong 08, 09, 10 từ một bộ giả định.
//   node tools/chi-phi.mjs          in các bảng        --write  ghi vào tài liệu        --check  báo lỗi nếu tài liệu lệch
import { readFileSync, writeFileSync } from 'node:fs';

// Giá niêm yết đã tra ngày 24/12/2026 (nguồn ở 09-rui-ro-chi-phi.md). USD.
const LLM = { 'nhỏ': { in: 0.10, cached: 0.01, out: 0.50 }, 'vừa': { in: 1.00, cached: 0.05, out: 5.00 } }; // mỗi 1 triệu token
const STT_MIN = 0.0045, PRON_HOUR = 1, TTS_M = 16;             // Azure tính mỗi chữ Hán là 2 ký tự
const RT = { in: 10, cached: 0.30, out: 20 };                  // hội thoại thời gian thực, loại nhỏ, mỗi 1 triệu token âm thanh

// Một ngày học có dùng AI.
const TURNS = 12;                                              // lượt người học nói hoặc gõ
const CALLS = [                                                // [số lần gọi, token vào đã đệm, token vào mới, token ra]
  [TURNS, 1500, 800, 120],                                     // trả lời hội thoại
  [TURNS, 1200, 400, 250],                                     // soát lỗi, chạy song song
  [1, 0, 3000, 500],                                           // tổng kết buổi
  [1, 800, 1500, 900], [1, 800, 1500, 200],                    // soạn bài tập riêng + kiểm tra lại
  [0.5, 1200, 700, 900],                                       // chấm bài viết, hai ngày một bài
];
const STT = 3, PRON = 2, TTS_CHARS = TURNS * 25;               // phút, phút, chữ Hán mỗi ngày

// Giáo trình: [bậc, từ mới, từ mỗi bài, phút mỗi bài]
export const LEVELS = [['Nhập môn', 0, 0, 20], ['HSK 1', 300, 12, 25], ['HSK 2', 200, 12, 25], ['HSK 3', 500, 12, 30],
  ['HSK 4', 1000, 16, 35], ['HSK 5', 1600, 20, 50], ['HSK 6', 1800, 20, 50], ['HSK 7–9', 5600, 28, 75]];
const EXTRA = 1.5;                                             // mỗi phút học bài kèm 1,5 phút ôn, nói, nghe, đọc
const REVIEW = 1.5;                                            // giáo viên duyệt mất 1,5 lần thời lượng bài
const EVAL = [[200, 1], [40, 3], [50, 2]];                     // bộ câu chuẩn cho AI Tutor: [số mục, phút giáo viên mỗi mục]

const nf = (x, d = 0) => x.toLocaleString('vi-VN', { minimumFractionDigits: d, maximumFractionDigits: d });
const usd = x => '$' + nf(x, x < 10 ? 2 : 0);
const table = (head, rows, left = []) => [head, head.map((_, i) => i && !left.includes(i) ? '--:' : '---'), ...rows].map(r => `| ${r.join(' | ')} |`).join('\n');
const llmDay = m => CALLS.reduce((s, [n, c, f, o]) => s + n * (c * m.cached + f * m.in + o * m.out) / 1e6, 0);
const speechDay = { stt: STT * STT_MIN, pron: PRON / 60 * PRON_HOUR, tts: TTS_CHARS * 2 * TTS_M / 1e6 };
const speech = speechDay.stt + speechDay.pron + speechDay.tts;

const lessons = ([, words, per]) => words ? Math.ceil(words / per) : 12;
let words = 0, minutes = 0, count = 0;
const plan = LEVELS.map(l => {
  const n = lessons(l); count += n; words += l[1]; minutes += n * l[3];
  const sentences = l[1] * 2 + n * 16, len = words <= 2000 ? 10 : 18;
  return { name: l[0], fresh: l[1], words, n, per: l[2], min: l[3], hours: minutes / 60, sentences, chars: l[1] * 2.1 + sentences * len, mb: (l[1] * 5 + sentences * 15) / 1024, review: n * l[3] * REVIEW / 60 };
});
const upto4 = plan.slice(0, 5), sum = (a, k) => a.reduce((s, x) => s + x[k], 0);
const months = (h, perDay) => h * (1 + EXTRA) * 60 / perDay / 30.4;

const blocks = {
  'ai-thang': table(['Một người học mỗi ngày (30 ngày)', 'Mô hình ngôn ngữ nhỏ', 'Mô hình ngôn ngữ vừa'], [
    ['Trò chuyện, soát lỗi, tổng kết, bài tập, bài viết', ...Object.values(LLM).map(m => usd(llmDay(m) * 30))],
    [`Nhận dạng lời nói, ${STT} phút/ngày`, usd(speechDay.stt * 30), usd(speechDay.stt * 30)],
    [`Đánh giá phát âm, ${PRON} phút/ngày`, usd(speechDay.pron * 30), usd(speechDay.pron * 30)],
    [`Giọng đọc câu trả lời, ${TTS_CHARS} chữ/ngày`, usd(speechDay.tts * 30), usd(speechDay.tts * 30)],
    ['**Cộng, theo giá niêm yết**', ...Object.values(LLM).map(m => `**${usd((llmDay(m) + speech) * 30)}**`)],
    ['Cộng, khi nằm trong gói miễn phí giọng nói của Azure', ...Object.values(LLM).map(m => usd((llmDay(m) + speechDay.stt) * 30))],
  ]),
  'quy-mo': table(['Mỗi tháng', 'Cá nhân (1 người, 30 ngày học)', '100 người (12 ngày học)', '1.000 người (12 ngày học)'], [
    ['AI, mô hình nhỏ', ...[30, 1200, 12000].map(d => usd((llmDay(LLM['nhỏ']) + speech) * d))],
    ['AI, mô hình vừa', ...[30, 1200, 12000].map(d => usd((llmDay(LLM['vừa']) + speech) * d))],
    ['Supabase', '$0 (Free)', '$25 (Pro)', '$25 (Pro)'],
    ['Vercel', '$0 (Hobby, chỉ dùng cá nhân)', '$20 (Pro)', '$20 (Pro)'],
    ['Apple Developer ($99/năm)', '$0 nếu dùng bản web', usd(99 / 12), usd(99 / 12)],
    ['**Cộng, mô hình nhỏ**', ...[[30, 0], [1200, 45 + 99 / 12], [12000, 45 + 99 / 12]].map(([d, f]) => `**${usd((llmDay(LLM['nhỏ']) + speech) * d + f)}**`)],
    ['**Cộng, mô hình vừa**', ...[[30, 0], [1200, 45 + 99 / 12], [12000, 45 + 99 / 12]].map(([d, f]) => `**${usd((llmDay(LLM['vừa']) + speech) * d + f)}**`)],
  ]),
  'thoi-gian-thuc': (() => {
    const inn = 5 * 600, out = 5 * 1200, turns = 20, history = turns * (inn + out) / 2;
    const live = (inn * RT.in + out * RT.out + history * RT.cached) / 1e6, m = LLM['nhỏ'];
    const turn = (turns * (1500 * m.cached + 800 * m.in + 120 * m.out + 1200 * m.cached + 400 * m.in + 250 * m.out) + turns * 25 * 2 * TTS_M) / 1e6 + 5 * STT_MIN;
    return table(['10 phút hội thoại, mỗi bên nói một nửa', 'Chi phí', 'Học mỗi ngày, một tháng'], [
      ['Từng lượt: nhận dạng → mô hình nhỏ → giọng đọc', usd(turn), usd(turn * 30)], ['Thời gian thực, loại nhỏ', usd(live), usd(live * 30)]]);
  })(),
  'am-thanh': table(['Tạo sẵn âm thanh (một giọng)', 'Nhập môn và HSK 1–4', 'Toàn bộ'], [
    ['Số câu', nf(sum(upto4, 'sentences')), nf(sum(plan, 'sentences'))],
    ['Ký tự tính tiền (chữ Hán × 2)', nf(sum(upto4, 'chars') * 2), nf(sum(plan, 'chars') * 2)],
    [`Chi phí giọng đọc ($${TTS_M}/1 triệu ký tự)`, usd(sum(upto4, 'chars') * 2 * TTS_M / 1e6), usd(sum(plan, 'chars') * 2 * TTS_M / 1e6)],
    ['Nghe lại bằng nhận dạng để bắt lỗi đọc sai', usd(sum(upto4, 'sentences') * 3 / 60 * STT_MIN), usd(sum(plan, 'sentences') * 3 / 60 * STT_MIN)],
    ['Dung lượng', nf(sum(upto4, 'mb')) + ' MB', nf(sum(plan, 'mb')) + ' MB'],
  ]),
  'giao-trinh': table(['Bậc', 'Từ mới', 'Tổng từ', 'Từ mỗi bài', 'Số bài', 'Phút mỗi bài', 'Cộng dồn giờ học bài'], [
    ...plan.map(p => [p.name, nf(p.fresh), nf(p.words), p.per || '–', p.n, p.min, nf(p.hours)]),
    ['**Cộng**', `**${nf(words)}**`, '', '', `**${count}**`, '', `**${nf(minutes / 60)}**`]]),
  'thoi-gian-hoc': table(['Học xong tới', 'Giờ học bài', 'Giờ kể cả ôn, nói, nghe, đọc', '30 phút/ngày', '45 phút/ngày', '60 phút/ngày'],
    [2, 4, 6, 7].map(i => [plan[i].name, nf(plan[i].hours), nf(plan[i].hours * (1 + EXTRA)), ...[30, 45, 60].map(d => (m => nf(m, m < 10 ? 1 : 0) + ' tháng')(months(plan[i].hours, d)))])),
  'duyet': table(['Giáo viên duyệt nội dung', 'Số bài', 'Giờ duyệt', 'Ví dụ với 200.000 đ/giờ'], [['Nhập môn và HSK 1', plan.slice(0, 2)], ['Nhập môn và HSK 1–4', upto4], ['Toàn bộ', plan]]
    .map(([t, a]) => [t, sum(a, 'n'), sum(a, 'review')]).concat([['Bộ câu chuẩn cho AI Tutor (Mốc 5)', '–', EVAL.reduce((s, [n, m]) => s + n * m, 0) / 60]])
    .map(([t, n, h]) => [t, n, nf(h), nf(h * 0.2, h < 50 ? 1 : 0) + ' triệu đ'])),
  'lo': table(['Lô', 'Nội dung', 'Số bài', 'Soạn cùng lúc với', 'Giờ giáo viên duyệt (ước tính)'], [['A', 'Nhập môn và HSK 1', 'Mốc 4', plan.slice(0, 2)], ['B', 'HSK 2 và HSK 3', 'Mốc 5–6', plan.slice(2, 4)],
    ['C', 'HSK 4', 'Mốc 7–8', plan.slice(4, 5)], ['D', 'HSK 5 và HSK 6', 'Sau Mốc 10', plan.slice(5, 7)], ['E', 'HSK 7–9', 'Sau lô D', plan.slice(7)]].map(([a, b, c, l]) => [a, b, sum(l, 'n'), c, nf(sum(l, 'review'))]), [1, 3]),
};

const mode = process.argv[2], files = ['08-lo-trinh.md', '09-rui-ro-chi-phi.md', '10-giao-trinh.md'].map(f => new URL('../' + f, import.meta.url));
if (!mode) for (const [k, v] of Object.entries(blocks)) console.log(`\n[${k}]\n${v}`);
else {
  const seen = new Set(); let bad = 0;
  for (const f of files) {
    const old = readFileSync(f, 'utf8');
    const now = old.replace(/(<!-- bang:([\w-]+) -->\n)[\s\S]*?(\n?<!-- \/bang -->)/g, (_, a, k) => { seen.add(k); return a + blocks[k] + '\n<!-- /bang -->'; });
    if (mode === '--write') writeFileSync(f, now); else if (now !== old) { bad++; console.error('Lệch số liệu: ' + f.pathname); }
  }
  for (const k of Object.keys(blocks)) if (!seen.has(k)) { bad++; console.error('Thiếu bảng ' + k); }
  process.exit(bad ? 1 : 0);
}
