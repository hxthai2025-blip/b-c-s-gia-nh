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

## Chỉ được đổi khi ra mắt
- 4 bản ghi `@` kiểu A (GitHub) → 1 bản ghi A trỏ IP hosting (IP thật cần iNET xác nhận; nghi là 202.92.6.37, giá trị của `staging`).
- `www` CNAME → `bacsi115.com` (hoặc A cùng IP hosting).

## Quay lui
Đặt lại đúng 4 bản ghi A của `@` và CNAME `www` như bảng trên.

## Còn chờ iNET xác nhận
1. IP thật của hosting WordPress (202.92.6.37 là IP gốc hay IP của OneShield).
2. Bản ghi `@` bật hay tắt bảo vệ OneShield; có cần tắt khi cấp Let's Encrypt không.
