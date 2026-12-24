// Đo cao độ giọng nói và nhận hình dạng thanh điệu. Không phụ thuộc giao diện để kiểm thử được.

/** Cao độ từng khung 10 ms (Hz, 0 = vô thanh) bằng tự tương quan chuẩn hóa. */
export function pitchTrack(samples, rate) {
  const step = Math.max(1, Math.round(rate / 16000)), sr = rate / step;
  const n = Math.floor(samples.length / step), x = new Float32Array(n);
  for (let i = 0; i < n; i++) { let s = 0; for (let k = 0; k < step; k++) s += samples[i * step + k]; x[i] = s / step; }
  const win = Math.round(sr * 0.04), hop = Math.round(sr * 0.01), lo = Math.floor(sr / 450), hi = Math.ceil(sr / 70);
  const frames = Math.max(0, Math.floor((n - win - hi) / hop)), rms = [];
  for (let f = 0; f < frames; f++) { let e = 0; for (let i = f * hop; i < f * hop + win; i++) e += x[i] * x[i]; rms.push(Math.sqrt(e / win)); }
  const gate = Math.max(0.004, Math.max(0, ...rms) * 0.15);
  return rms.map((r, f) => {
    if (r < gate) return 0;
    const a = f * hop, c = new Float32Array(hi + 1); let top = 0;
    for (let lag = lo; lag <= hi; lag++) {
      let xy = 0, xx = 0, yy = 0;
      for (let i = a; i < a + win; i += 2) { const p = x[i], q = x[i + lag]; xy += p * q; xx += p * p; yy += q * q; }
      c[lag] = xy / Math.sqrt(xx * yy + 1e-12); if (c[lag] > top) top = c[lag];
    }
    if (top < 0.6) return 0;
    // Lấy đỉnh đầu tiên đủ cao để tránh nhầm xuống một quãng tám.
    for (let lag = lo + 1; lag < hi; lag++) if (c[lag] >= top * 0.9 && c[lag] >= c[lag - 1] && c[lag] >= c[lag + 1]) {
      const d = c[lag - 1] - 2 * c[lag] + c[lag + 1];
      return sr / (lag + (d ? 0.5 * (c[lag - 1] - c[lag + 1]) / d : 0));
    }
    return 0;
  });
}
const median = a => [...a].sort((p, q) => p - q)[a.length >> 1];

/** Đường cao độ 24 điểm, tính bằng nửa cung quanh mức trung bình; null nếu quá ngắn. */
export function contour(samples, rate) {
  const f0 = pitchTrack(samples, rate);
  let best = [], cur = [], gap = 0;
  for (const f of [...f0, 0, 0, 0, 0, 0]) {
    if (f) { cur.push(f); gap = 0; } else if (++gap > 4) { if (cur.length > best.length) best = cur; cur = []; }
  }
  if (best.length < 10) return null;
  let st = best.map(f => 12 * Math.log2(f));
  const m = median(st);
  st = st.filter(v => Math.abs(v - m) < 11).map((v, i, a) => median(a.slice(Math.max(0, i - 2), i + 3)));
  const cutN = Math.floor(st.length * 0.06); st = st.slice(cutN, st.length - cutN);
  if (st.length < 8) return null;
  const pts = Array.from({ length: 24 }, (_, i) => { const p = i * (st.length - 1) / 23, k = Math.floor(p); return st[k] + (p - k) * ((st[k + 1] ?? st[k]) - st[k]); });
  const mean = pts.reduce((s, v) => s + v, 0) / pts.length;
  return pts.map(v => v - mean);
}

/** Hình dạng: 1 bằng · 2 lên · 3 xuống rồi lên · 4 xuống. */
export function shape(p) {
  const avg = a => a.reduce((s, v) => s + v, 0) / a.length;
  const start = avg(p.slice(0, 4)), end = avg(p.slice(-4)), min = Math.min(...p), at = p.indexOf(min) / (p.length - 1);
  if (at > 0.2 && at < 0.9 && start - min >= 1.5 && end - min >= 1.5) return 3;
  if (end - start >= 2) return 2;
  if (start - end >= 2.5) return 4;
  return 1;
}
export const MODEL = {
  1: Array(24).fill(0),
  2: Array.from({ length: 24 }, (_, i) => -3 + 6.5 * Math.pow(i / 23, 1.4)),
  3: Array.from({ length: 24 }, (_, i) => { const t = i / 23; return t < 0.55 ? 1.5 - 4.5 * Math.sin(t / 0.55 * Math.PI / 2) : -3 + 5.5 * Math.pow((t - 0.55) / 0.45, 1.3); }),
  4: Array.from({ length: 24 }, (_, i) => 4.5 - 9 * Math.pow(i / 23, 1.2)),
};
