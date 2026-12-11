# Bản ghi DNS bacsi115.com trước ra mắt (chụp 07/12/2026 17:11)

Nguồn: portal iNET → OneShield → DNS + WAF → Bản ghi DNS (11 mục). Dùng để quay lui. **Không xóa hoặc sửa các bản ghi thư và xác minh.**

| Tên | Loại | Giá trị | TTL | Bảo vệ OneShield |
|---|---|---|---|---|
| staging | A | 202.92.6.37 | 5 phút | Đang bật |
| @ | TXT | google-site-verification=… (giữ nguyên) | 5 phút | – |
| @ | A | 185.199.111.153 (GitHub Pages) | 5 phút | Tắt |
| @ | A | 185.199.110.153 (GitHub Pages) | 5 phút | Tắt |
| @ | A | 185.199.108.153 (GitHub Pages) | 5 phút | Tắt |
| @ | A | 185.199.109.153 (GitHub Pages) | 5 phút | Tắt |
| _dmarc | TXT | v=DMARC1; p=quarantine; … (giữ nguyên) | 5 phút | – |
| @ | TXT | v=spf1 include:_spf.oxmail… (giữ nguyên) | 5 phút | – |
| @ | MX | ưu tiên 0, gw.oxmail.vn (giữ nguyên) | 5 phút | – |
| default._domainkey | TXT | v=DKIM1; k=rsa; … (giữ nguyên) | 5 phút | – |
| www | CNAME | hxthai2025-blip.github.io | 5 phút | Tắt |

## Đã xác nhận (11/12/2026)
- **IP của hosting WordPress (WordPress Hosting WP-H1) là `202.92.6.37`** (OnePortal → Hosting, hết hạn 29/11/2027). Trùng bản ghi `staging`.
- Tra DNS ngoài của `staging` ra các IP `103.x` (lớp OneShield, đổi theo thời điểm); đó không phải IP gốc.
- iNET: đổi tên miền chính không đụng MX/SPF/DKIM/DMARC; SSL chỉ cấp khi tên miền đã trỏ về hosting; hỗ trợ **1900 9250, thứ Hai–thứ Sáu 8h00–17h30**.
- Hồ sơ tên miền `bacsi115.com` **vẫn “Chờ bổ sung hồ sơ”** (11/12). Chưa rõ thiếu gì.

## Chỉ được đổi khi ra mắt
| Bản ghi | Trước | Sau |
|---|---|---|
| `@` A ×4 (GitHub) | 185.199.108–111.153 | **Xóa 4 dòng**, thay bằng **1 dòng A → 202.92.6.37**, bảo vệ OneShield **Tắt** |
| `www` | CNAME → hxthai2025-blip.github.io | CNAME → `bacsi115.com` (hoặc A → 202.92.6.37), bảo vệ Tắt |
| MX, SPF, DKIM, DMARC, TXT Google | giữ | **giữ nguyên** |
| `staging` | A → 202.92.6.37 | giữ (không còn dùng được sau khi đổi tên miền chính) |

Sau khi site ổn và SSL đã cài, nhờ iNET mở dải IP OneShield trên máy chủ gốc rồi mới bật bảo vệ cho `@`.

## Quay lui
Đặt lại đúng 4 bản ghi A của `@` và CNAME `www` như bảng đầu tài liệu.

## Còn mở
1. Hồ sơ tên miền: ticket iNET (11/12 21:54) trả lời “tên miền đã đủ hồ sơ”. **Chủ dự án cần kiểm tra lại trạng thái trong Tên miền** trên OnePortal (không còn “Chờ bổ sung hồ sơ”) trước khi ra mắt.
2. Khôi phục sao lưu an toàn (riêng cơ sở dữ liệu / vị trí tạm): ticket chưa trả lời.
3. Bật lại 2FA trước ra mắt (đang tắt bằng tệp tạm `mu-plugins/tat-2fa-tam.php`).
