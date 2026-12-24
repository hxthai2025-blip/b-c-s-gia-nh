# 4. Cấu trúc thư mục

```text
chinese-master/
├─ apps/
│  ├─ web/                     Next.js: trang web, API, khu duyệt nội dung
│  │  ├─ app/(auth)/           đăng nhập, làm quen
│  │  ├─ app/(learn)/          các màn hình học
│  │  ├─ app/admin/            duyệt nội dung, sức khỏe hệ thống
│  │  ├─ app/api/v1/[[...route]]/route.ts   gắn ứng dụng Hono, không chứa nghiệp vụ
│  │  └─ components/           phần vẽ màn hình của web
│  └─ mobile/                  Expo: iOS và Android
│     ├─ app/                  đường dẫn theo Expo Router
│     ├─ components/           phần vẽ màn hình của mobile
│     └─ modules/              mã gốc iOS, Android khi thật sự cần (ghi âm PCM)
├─ packages/
│  ├─ core/                    luật học: chấm bài, FSRS, mở khóa bài, kế hoạch trong ngày, so chuỗi, pinyin
│  ├─ contracts/               kiểu dữ liệu và luật kiểm tra (Zod) cho API, bài tập, gói bài, kết quả AI
│  ├─ sync/                    hàng chờ, đẩy, kéo, `LocalStore` và hai bản SQLite, IndexedDB
│  ├─ app-core/                hook cho từng màn hình, dùng chung cho web và mobile
│  ├─ server/                  các ca sử dụng phía máy chủ và ứng dụng Hono
│  ├─ ai/                      Tutor, soát lỗi, soạn bài tập; mỗi nhà cung cấp một thư mục con
│  ├─ speech/                  nhận dạng, đánh giá phát âm, giọng đọc, đường cao độ
│  ├─ db/                      kiểu TypeScript sinh từ cơ sở dữ liệu, hàm truy cập
│  ├─ ui-tokens/               màu, cỡ chữ, khoảng cách
│  ├─ i18n/                    mọi câu chữ tiếng Việt của giao diện
│  └─ config/                  cấu hình TypeScript, kiểm mã, kiểm thử
├─ content/                    giáo trình, nguồn gốc duy nhất của nội dung
│  ├─ levels/hsk1/01-ban-ten-la-gi.yaml
│  ├─ words/hsk1.tsv           từ, pinyin, nghĩa, Hán Việt
│  ├─ grammar/  passages/  scenarios/  assessments/
│  └─ sources.yaml             nguồn và giấy phép
├─ supabase/
│  ├─ migrations/              thay đổi cơ sở dữ liệu, chỉ thêm tệp mới
│  ├─ seed.sql
│  └─ tests/                   phân quyền, ràng buộc, đồng thời
├─ tools/
│  ├─ content/                 kiểm tra → tạo âm thanh → đóng gói → nạp → phát hành
│  └─ eval/                    bộ câu chuẩn và máy chấm cho Tutor, nhận dạng, phát âm
├─ e2e/                        Playwright cho web, Maestro cho mobile
├─ docs/                       bộ tài liệu này
└─ .github/workflows/          kiểm tra tự động
```

## Ai được gọi ai

```mermaid
flowchart TD
  apps["apps/web, apps/mobile"] --> appcore["app-core"]
  apps --> look["ui-tokens, i18n"]
  appcore --> sync --> core --> contracts
  route["apps/web: API"] --> server
  server --> core
  server --> db --> contracts
  server --> ai --> contracts
  server --> speech --> contracts
```

- `core` và `contracts` không phụ thuộc React, mạng, thời gian hệ thống hay cơ sở dữ liệu. Giờ hiện tại luôn được truyền vào, nên kiểm thử lặp lại được.
- `ai`, `speech`, `server`, `db` không được xuất hiện trong gói gửi xuống máy người học. Có một bước quét gói phát hành để chắc điều đó.
- Màn hình gọi `app-core`, không gọi thẳng `sync` hay API.

## Đặt đồ ở đâu

| Muốn thêm | Đặt vào |
| --- | --- |
| Một dạng bài tập mới | Kiểu dữ liệu ở `contracts`, cách chấm ở `core`, hai phần vẽ ở `apps/*/components/exercise` |
| Một API mới | Kiểu ở `contracts`, ca sử dụng ở `server`; tệp `route.ts` không đổi |
| Một nhà cung cấp AI mới | Một thư mục trong `ai/providers` hoặc `speech/providers`, chạy qua cùng bộ kiểm thử chung |
| Một bài học | Một tệp YAML trong `content/levels` |
| Một bảng | Một tệp mới trong `supabase/migrations`, kèm RLS và kiểm thử trong cùng thay đổi |

## Một bài học trong Git trông như thế nào

```yaml
code: hsk1-01
title: { vi: Bạn tên là gì?, zh: 你叫什么名字？ }
objectives:
  - { skill: speaking, vi: "Tôi có thể chào, nói tên mình và hỏi tên người khác." }
words: [你好, 你, 叫, 什么, 名字, 我, 呢, 认识, 很, 高兴, 也, 再见]
grammar: [hsk1-tu-de-hoi, hsk1-ne]
dialogue:
  - { who: A, zh: "你好！", vi: "Chào bạn!" }
  - { who: B, zh: "你好！你叫什么名字？", vi: "Chào bạn! Bạn tên là gì?" }
speaking: [{ kind: role_play, as: B }, { kind: answer, scenario: hsk1-lam-quen }]
review: [{ word: 什么 }, { grammar: hsk1-ne }]
exercises:
  - { type: order_words, vi: "Bạn tên là gì?", tiles: [名字, 你, 什么, 叫], answer: 你叫什么名字 }
quiz: [hsk1-01-09, hsk1-01-10, hsk1-01-11]
```

Người viết không gõ pinyin cho từng câu. Công cụ tách từ, tra pinyin, rồi báo những chỗ có nhiều cách đọc để người duyệt chọn.

## Quy ước

- Tên tệp, biến, bảng bằng tiếng Anh. Giao diện, tài liệu, ghi chú nghiệp vụ bằng tiếng Việt.
- Một thay đổi làm một việc, có kiểm thử đi kèm.
- Tệp `.env.example` liệt kê đủ tên biến, không có giá trị thật. Biến bí mật thiếu thì máy chủ dừng ngay khi khởi động, báo tên biến.
