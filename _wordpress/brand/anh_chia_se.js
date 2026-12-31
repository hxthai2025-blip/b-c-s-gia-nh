/* Vẽ ảnh chia sẻ (1200×630) cho từng bài, dùng khi gửi liên kết qua Zalo, Facebook.
 * Chạy: node _wordpress/brand/anh_chia_se.js [một-phần-đường-dẫn]   rồi   python3 _wordpress/brand/nen_anh_chia_se.py [một-phần-đường-dẫn]
 * Kết quả: themes/familydoctor/assets/og/{slug}.png
 * Chỉ ghi tên bài, chuyên mục và thương hiệu; không ghi tên bác sĩ, không ghi số liệu.
 */
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path'), url = require('url');
const T = path.join(__dirname, '../themes/familydoctor/assets');
const OUT = path.join(T, 'og');
fs.mkdirSync(OUT, { recursive: true });

// slug: [chuyên mục, tiêu đề lớn, dòng phụ, biểu tượng]
const BAI = {
  'tang-huyet-ap-chan-doan-dieu-tri-theo-huong-dan-moi': ['Tim mạch', 'Tăng huyết áp (cao huyết áp)', 'Cách đo tại nhà, đọc chỉ số và điều trị', 'heart-pulse'],
  'dai-thao-duong-type-2-dau-hieu-chan-doan-dieu-tri': ['Nội tiết', 'Đái tháo đường type 2 (tiểu đường)', 'Dấu hiệu, xét nghiệm và điều trị', 'droplet'],
  'cum-mua-trieu-chung-dieu-tri-phong-ngua': ['Hô hấp', 'Cúm mùa', 'Chăm sóc tại nhà, thuốc và cách phòng ngừa', 'thermometer'],
  'roi-loan-mo-mau-chi-so-muc-tieu-ldl-dieu-tri': ['Tim mạch', 'Rối loạn mỡ máu (mỡ máu cao)', 'Hiểu chỉ số, mục tiêu và cách điều trị', 'flask'],
  'hen-phe-quan-nguoi-lon-chan-doan-dieu-tri': ['Hô hấp', 'Hen phế quản ở người lớn (hen suyễn)', 'Thuốc hít, kế hoạch hành động, xử trí cơn hen', 'wind'],
  'dot-quy-dau-hieu-be-fast-cap-cuu-phong-ngua': ['Thần kinh', 'Đột quỵ (tai biến mạch máu não)', 'Nhận biết sớm và việc cần làm trong lúc chờ cấp cứu', 'brain'],
  'viem-phoi-mac-phai-cong-dong-trieu-chung-dieu-tri': ['Hô hấp', 'Viêm phổi mắc phải cộng đồng', 'Triệu chứng, mức độ nặng, điều trị và phòng ngừa', 'wind'],
  'dau-that-lung-thoat-vi-dia-dem-khi-nao-can-chup-dieu-tri': ['Cơ xương khớp', 'Đau thắt lưng, thoát vị đĩa đệm', 'Khi nào cần chụp phim và cách điều trị', 'bone'],
  'gut-con-cap-ha-acid-uric-dieu-tri-lau-dai': ['Cơ xương khớp', 'Bệnh gút (thống phong)', 'Xử trí cơn cấp, hạ acid uric và điều trị lâu dài', 'bone'],
  'benh-tuyen-giap-suy-giap-cuong-giap-xet-nghiem-tsh': ['Nội tiết', 'Bệnh tuyến giáp', 'Suy giáp, cường giáp và cách đọc xét nghiệm TSH', 'flask'],
  'benh-than-man-sang-loc-egfr-acr-bao-ve-than': ['Thận – Tiết niệu', 'Bệnh thận mạn', 'Ai cần kiểm tra và cách bảo vệ thận', 'kidney'],
  'gerd-la-gi-trieu-chung-phan-biet-viem-loet-da-day': ['Tiêu hóa', 'Trào ngược dạ dày (GERD) là gì?', 'Cách nhận biết và phân biệt với viêm loét dạ dày', 'stomach'],
  'trao-nguoc-da-day-nen-an-gi-kieng-gi': ['Tiêu hóa', 'Trào ngược dạ dày nên ăn gì, kiêng gì?', 'Chế độ ăn cho người bị trào ngược', 'apple'],
  'thuoc-dieu-tri-trao-nguoc-da-day-cach-dung-ppi': ['Tiêu hóa', 'Thuốc điều trị trào ngược dạ dày', 'Các nhóm thuốc và cách dùng an toàn', 'pill'],
  'barrett-thuc-quan-la-gi-nguy-co-ung-thu-theo-doi': ['Tiêu hóa', 'Barrett thực quản', 'Khi nào trào ngược dạ dày trở nên đáng lo?', 'stomach'],
  'benh-tri-la-gi-nguyen-nhan-trieu-chung-dieu-tri': ['Tiêu hóa', 'Bệnh trĩ là gì?', 'Nguyên nhân, triệu chứng và cách điều trị', 'book-open'],
  'dau-hieu-benh-tri-di-ngoai-ra-mau': ['Tiêu hóa', 'Dấu hiệu bệnh trĩ', 'Khi nào đi ngoài ra máu cần đi khám?', 'droplet'],
  'phan-biet-tri-noi-tri-ngoai-tri-hon-hop': ['Tiêu hóa', 'Phân biệt trĩ nội, trĩ ngoại và trĩ hỗn hợp', '', 'list-check'],
  'phan-do-tri-goligher-chan-doan-benh-tri': ['Tiêu hóa', 'Bệnh trĩ có mấy độ?', 'Phân độ Goligher và cách bác sĩ chẩn đoán', 'list-check'],
  'dieu-tri-benh-tri-tai-nha-an-uong-sinh-hoat-thuoc': ['Tiêu hóa', 'Điều trị bệnh trĩ tại nhà', 'Ăn uống, sinh hoạt và thuốc', 'leaf'],
  'phuong-phap-dieu-tri-benh-tri-longo-laser-phau-thuat': ['Tiêu hóa', 'Thủ thuật và phẫu thuật điều trị bệnh trĩ', 'Thắt vòng, Longo, laser, cắt trĩ', 'stethoscope'],
  'benh-tri-khi-mang-thai-tri-ngoai-tac-mach': ['Tiêu hóa', 'Bệnh trĩ khi mang thai và trĩ ngoại tắc mạch', '', 'baby'],
  'ung-thu-dai-trang-dau-hieu-nguyen-nhan-nguy-co': ['Ung thư đại tràng', 'Dấu hiệu ung thư đại tràng', 'Nguyên nhân và ai có nguy cơ cao', 'stethoscope'],
  'tam-soat-ung-thu-dai-trang-xet-nghiem-phan-noi-soi': ['Ung thư đại tràng', 'Tầm soát ung thư đại tràng', 'Từ mấy tuổi, xét nghiệm phân hay nội soi?', 'calendar'],
  'polyp-dai-trang-loai-nguy-co-sau-cat-bao-lau-noi-soi-lai': ['Ung thư đại tràng', 'Polyp đại tràng', 'Loại nào dễ thành ung thư, bao lâu soi lại?', 'search'],
  'ung-thu-dai-trang-chan-doan-giai-doan-dieu-tri': ['Ung thư đại tràng', 'Điều trị ung thư đại tràng', 'Chẩn đoán, các giai đoạn và lựa chọn điều trị', 'list-check'],
  'sau-mo-ung-thu-dai-trang-an-uong-hau-mon-nhan-tao-theo-doi': ['Ung thư đại tràng', 'Sau mổ ung thư đại tràng', 'Ăn uống, vận động và theo dõi tái phát', 'activity'],
  'ung-thu-da-day-dau-hieu-nguyen-nhan-nguy-co': ['Ung thư dạ dày', 'Dấu hiệu ung thư dạ dày', 'Nguyên nhân và ai có nguy cơ cao', 'stomach'],
  'vi-khuan-hp-ung-thu-da-day-xet-nghiem-diet-tru': ['Ung thư dạ dày', 'Vi khuẩn HP và ung thư dạ dày', 'Ai cần xét nghiệm, diệt trừ và kiểm tra lại?', 'flask'],
  'viem-teo-chuyen-san-ruot-loan-san-da-day-bao-lau-noi-soi-lai': ['Ung thư dạ dày', 'Viêm teo, chuyển sản ruột, loạn sản dạ dày', 'Có phải ung thư không, bao lâu soi lại?', 'search'],
  'tam-soat-ung-thu-da-day-noi-soi-tu-may-tuoi': ['Ung thư dạ dày', 'Tầm soát ung thư dạ dày', 'Nội soi từ mấy tuổi, xét nghiệm máu có đủ không?', 'calendar'],
  'ung-thu-da-day-chan-doan-giai-doan-dieu-tri': ['Ung thư dạ dày', 'Điều trị ung thư dạ dày', 'Chẩn đoán, các giai đoạn và lựa chọn điều trị', 'list-check'],
  'sau-cat-da-day-an-uong-dumping-vitamin-b12-theo-doi': ['Ung thư dạ dày', 'Sau cắt dạ dày', 'Ăn uống, hội chứng dumping, vitamin B12 và theo dõi', 'activity'],
  'hoa-tri-ung-thu-da-day-tac-dung-phu-cham-soc-tai-nha': ['Ung thư dạ dày', 'Đang hóa trị ung thư dạ dày', 'Tác dụng phụ, ăn uống, khi nào phải đi viện ngay', 'thermometer'],
  'ung-thu-da-day-giai-doan-cuoi-giam-dau-cham-soc-tai-nha': ['Ung thư dạ dày', 'Giảm đau và chăm sóc tại nhà', 'Khi ung thư dạ dày ở giai đoạn cuối', 'heart'],
  'cham-soc-hau-mon-nhan-tao-theo-doi-bien-chung': ['Hậu môn nhân tạo', 'Chăm sóc hậu môn nhân tạo', 'Biết loại, theo dõi mỗi ngày, khi nào đi viện', 'heart'],
  'thay-tui-hau-mon-nhan-tao-cham-soc-da': ['Hậu môn nhân tạo', 'Thay túi và chăm sóc da', 'Sáu bước, túi bị rò, da bị rát', 'shield-check'],
  'hau-mon-nhan-tao-nen-an-gi-kieng-gi': ['Hậu môn nhân tạo', 'Ăn gì, kiêng gì?', 'Ba giai đoạn ăn uống, táo bón, nghẹt thức ăn', 'apple'],
  'hoi-trang-ra-da-phong-mat-nuoc-dung-thuoc': ['Hậu môn nhân tạo', 'Hồi tràng ra da: phòng mất nước', 'Đo lượng phân, bù nước, dùng thuốc', 'droplet'],
  'bien-chung-hau-mon-nhan-tao-nhan-biet-xu-tri': ['Hậu môn nhân tạo', 'Biến chứng hậu môn nhân tạo', 'Nhận biết sớm, biết khi nào đi cấp cứu', 'alert-triangle'],
  'song-voi-hau-mon-nhan-tao-van-dong-di-lam-tam-ly': ['Hậu môn nhân tạo', 'Sống với hậu môn nhân tạo', 'Vận động, đi làm, vợ chồng và tâm lý', 'users'],
  'dong-hau-mon-nhan-tao-khi-nao-chuan-bi-sau-dong': ['Hậu môn nhân tạo', 'Đóng hậu môn nhân tạo', 'Khi nào đóng, chuẩn bị gì, đi ngoài sau đóng', 'check-circle'],
  'kham-suc-khoe-dinh-ky-nguoi-lon-theo-do-tuoi': ['Khám sức khỏe và tầm soát', 'Khám sức khỏe định kỳ', 'Nên kiểm tra gì theo từng độ tuổi?', 'calendar'],
  'doc-ket-qua-xet-nghiem-mau-nuoc-tieu': ['Khám sức khỏe và tầm soát', 'Đọc kết quả xét nghiệm máu, nước tiểu', 'Chỉ số nào đáng lo, chỉ số nào có thể chờ?', 'flask'],
  'tam-soat-ung-thu-nguoi-lon-nen-lam-chua-can': ['Khám sức khỏe và tầm soát', 'Tầm soát ung thư ở người lớn', 'Loại nào nên làm, loại nào chưa cần?', 'search'],
  'tinh-nguy-co-tim-mach-cach-giam': ['Khám sức khỏe và tầm soát', 'Tính nguy cơ tim mạch', 'Tự tính theo bảng của Bộ Y tế và cách giảm', 'heart-pulse'],
  'tiem-vac-xin-nguoi-lon-nguoi-cao-tuoi': ['Khám sức khỏe và tầm soát', 'Vắc xin cho người lớn', 'Nên tiêm gì, khi nào, ai cần ưu tiên?', 'shield-check'],
  'chuan-bi-di-kham-nhin-an-thuoc-ho-so-cau-hoi': ['Khám sức khỏe và tầm soát', 'Chuẩn bị đi khám', 'Nhịn ăn, uống thuốc, mang gì và hỏi gì?', 'list-check'],
};

const sprite = fs.readFileSync(path.join(T, 'icons.svg'), 'utf8');
const base = url.pathToFileURL(T).href;
// Giữ từ ghép trên cùng một dòng
const GHEP = ['hậu môn nhân tạo', 'chăm sóc da', 'mất nước', 'hồi tràng', 'bệnh trĩ', 'trĩ nội', 'trĩ ngoại', 'trĩ hỗn hợp', 'dạ dày', 'phẫu thuật', 'thủ thuật', 'tai biến', 'mắc phải', 'hành động', 'phân biệt', 'thực quản', 'tại nhà', 'mang thai', 'tắc mạch', 'hen suyễn', 'người lớn', 'điều trị', 'cấp cứu', 'xét nghiệm', 'cần làm', 'mạch máu não', 'tiểu đường', 'ung thư', 'vi khuẩn', 'viêm teo', 'chuyển sản ruột', 'loạn sản', 'vitamin B12', 'hội chứng dumping', 'soi lại', 'mấy tuổi', 'giai đoạn', 'hóa trị', 'tác dụng phụ', 'giảm đau', 'chăm sóc', 'đi viện ngay', 'sức khỏe', 'định kỳ', 'độ tuổi', 'nước tiểu', 'tầm soát', 'nguy cơ', 'tim mạch', 'vắc xin', 'cao tuổi', 'bệnh nền', 'Bộ Y tế', 'đi khám', 'nhịn ăn', 'uống thuốc', 'có thể chờ', 'chưa cần', 'đáng lo'];
const dinh = (s) => GHEP.reduce((x, g) => x.replace(new RegExp(g, 'gi'), (m) => m.replace(/ /g, '\u00a0')), s);
const html = ([cat, title0, sub0, icon]) => {
  const title = dinh(title0), sub = dinh(sub0);
  const fs1 = title.length > 34 ? 66 : title.length > 22 ? 76 : 92;
  return `<!doctype html><html lang="vi"><head><meta charset="utf-8"><link rel="stylesheet" href="${base}/fonts/fonts.css"><style>
*{box-sizing:border-box}html,body{margin:0}body{width:1200px;height:630px;background:#123D68;font-family:"Be Vietnam Pro",sans-serif;position:relative;overflow:hidden;color:#fff}
.r{position:absolute;right:-150px;top:55px;width:520px;height:520px;border-radius:50%;background:#1B4E80}
.ic{position:absolute;right:70px;top:205px;width:220px;height:220px;fill:none;stroke:#9ED3EE;stroke-width:1.25;stroke-linecap:round;stroke-linejoin:round}
.m{position:absolute;left:72px;top:64px;width:770px;height:400px;display:flex;flex-direction:column;justify-content:center;align-items:flex-start}
.k{font-size:28px;font-weight:600;color:#123D68;background:#CFE5F1;border-radius:999px;padding:8px 24px;line-height:1.3}
h1{margin:26px 0 0;font-size:${fs1}px;line-height:1.16;font-weight:700;letter-spacing:-.5px;text-wrap:balance}
p{margin:20px 0 0;font-size:35px;line-height:1.35;font-weight:500;color:#CFE5F1;text-wrap:balance}
.f{position:absolute;left:0;right:0;bottom:0;height:110px;background:#0D2E4F;display:flex;align-items:center;gap:20px;padding:0 72px}
.f img{width:60px;height:60px}.f b{font-size:36px}.f span{margin-left:auto;font-size:32px;font-weight:600;color:#9ED3EE}
</style></head><body>${sprite}<div class="r"></div><svg class="ic" viewBox="0 0 24 24"><use href="#${icon}"/></svg>
<div class="m"><span class="k">${cat}</span><h1>${title}</h1>${sub ? `<p>${sub}</p>` : ''}</div>
<div class="f"><img src="${base}/logo-reversed.svg"><b>Family Doctor</b><span>bacsi115.com</span></div></body></html>`;
};

(async () => {
  const tmp = fs.mkdtempSync(path.join(require('os').tmpdir(), 'og-'));
  const b = await chromium.launch();
  const c = await b.newContext({ viewport: { width: 1200, height: 630 } });
  // Chỉ vẽ ảnh của bài mới: thêm một phần đường dẫn, ví dụ  node anh_chia_se.js dai-trang
  const ds = Object.keys(BAI).filter((k) => !process.argv[2] || k.includes(process.argv[2]));
  let bad = 0;
  await Promise.all([0, 1, 2, 3].map(async (k) => {
    const p = await c.newPage();
    for (let i = k; i < ds.length; i += 4) {
      const f = path.join(tmp, ds[i] + '.html');
      fs.writeFileSync(f, html(BAI[ds[i]]));
      await p.goto(url.pathToFileURL(f).href);
      await p.evaluate(() => document.fonts.ready);
      const o = await p.evaluate(() => { const m = document.querySelector('.m'); return m.scrollHeight - m.clientHeight; });
      if (o > 0) { bad++; console.log('TRÀN CHỮ', ds[i], o); }
      await p.screenshot({ path: path.join(OUT, ds[i] + '.png') });
    }
  }));
  await b.close();
  fs.rmSync(tmp, { recursive: true });
  console.log(ds.length + ' ảnh, tràn chữ: ' + bad);
})();
