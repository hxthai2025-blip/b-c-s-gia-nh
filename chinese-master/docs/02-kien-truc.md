# 2. Kiến trúc đề xuất

## Năm nguyên tắc

1. **Học trước, mạng sau.** Bài học và ôn tập chạy từ kho dữ liệu trên máy. Mạng chỉ để tải bài, đồng bộ và gọi AI.
2. **Một bộ luật, hai giao diện.** Lịch ôn, chấm bài, mở khóa bài, kiểm tra pinyin chỉ viết một lần bằng TypeScript thuần. Web và mobile chỉ khác phần vẽ màn hình.
3. **Nhà cung cấp nào cũng thay được.** Màn hình không biết đang dùng OpenAI hay Azure. Đổi nhà cung cấp là đổi một tệp cấu hình phía máy chủ.
4. **Luật quan trọng nằm ở cơ sở dữ liệu.** Phân quyền, duyệt nội dung, trần chi phí AI, điều kiện chấm thanh điệu vẫn đúng kể cả khi mã ứng dụng có lỗi.
5. **Nói thật.** Lỗi thì báo lỗi, chưa kiểm định thì ghi "tham khảo", chưa làm thì không hiện nút.

## Toàn cảnh

```mermaid
flowchart LR
  subgraph DEV["Máy người học"]
    WEB["Web: Next.js, cài được như app"]
    MOB["iOS và Android: Expo"]
    LOCAL[("Kho trên máy")]
    WEB --- LOCAL
    MOB --- LOCAL
  end
  subgraph VERCEL["Vercel"]
    API["API /api/v1"]
    CORE["Nghiệp vụ phía máy chủ"]
    GATE["Cổng AI và giọng nói"]
    API --> CORE --> GATE
  end
  subgraph SUPA["Supabase, vùng Singapore"]
    AUTH["Đăng nhập"]
    DB[("PostgreSQL + RLS")]
    FILES["Kho tệp"]
  end
  AI["Nhà cung cấp AI"]
  GIT["Nội dung trong Git"] --> TOOL["Công cụ kiểm tra và nạp"]
  TOOL --> DB
  TOOL --> FILES
  WEB --> API
  MOB --> API
  WEB --> AUTH
  MOB --> AUTH
  FILES -- "gói bài, âm thanh" --> LOCAL
  CORE --> DB
  GATE --> AI
```

Khóa của nhà cung cấp AI và khóa quản trị Supabase chỉ có ở Vercel. Máy người học chỉ giữ địa chỉ dự án và khóa công khai của Supabase, vốn được thiết kế để lộ ra ngoài vì mọi bảng đều có RLS.

## Ba lớp tách rời

| Lớp | Nằm ở | Được biết về | Không được biết về |
| --- | --- | --- | --- |
| Giao diện | `apps/web`, `apps/mobile` | Lớp nghiệp vụ qua hook, màu sắc và câu chữ dùng chung | SQL, nhà cung cấp AI, công thức chấm |
| Nghiệp vụ | `packages/core`, `packages/sync`, `packages/server` | Kiểu dữ liệu chung, cổng AI ở dạng giao diện trừu tượng | React, tên nhà cung cấp |
| Dịch vụ AI | `packages/ai`, `packages/speech` | API của từng nhà cung cấp | Màn hình, tiến độ học |

Quy tắc phụ thuộc được kiểm tra tự động khi chạy kiểm mã, vi phạm là không gộp được. Chi tiết ở [04-cau-truc-thu-muc.md](04-cau-truc-thu-muc.md).

## Công nghệ và phiên bản

Phiên bản tra ngày 24/12/2026. Khi bắt đầu Mốc 1 sẽ khóa đúng số trong tệp khóa gói.

| Phần | Chọn | Lý do | Đã cân nhắc |
| --- | --- | --- | --- |
| Mobile | Expo SDK 58, React Native 0.88, Expo Router | Theo đề bài. SDK 59 [mới ở bản thử](https://expo.dev/changelog/sdk-59-beta); nâng khi bản chính thức ổn định. | Flutter: phải bỏ phần dùng chung với web |
| Web | Next.js 16, cài được như app và học ngoại tuyến | Theo đề bài | Expo cho cả web: `expo-sqlite` trên web [còn ở mức alpha](https://docs.expo.dev/versions/latest/sdk/sqlite/) |
| Ngôn ngữ | TypeScript 6.0, Node 24, React 19.3 | Đúng bộ mà mẫu chính thức của Expo SDK 58 dùng. `ts-fsrs` 6 cần Node từ 24. | TypeScript 7: chờ Expo hỗ trợ |
| Kho mã | pnpm, Turborepo | Một kho cho web, mobile, máy chủ, nội dung | Nhiều kho: dễ lệch phiên bản |
| API | Hono đặt trong Next.js, Zod mô tả dữ liệu, tự sinh OpenAPI | Tách khỏi Next.js được mà không viết lại | tRPC: khó mở cho bên thứ ba |
| Dữ liệu | Supabase PostgreSQL 17, gọi qua `supabase-js` và hàm SQL | Mọi truy vấn của người học đều qua RLS; máy chủ không giữ mật khẩu cơ sở dữ liệu | Drizzle, Prisma: thêm một đường truy cập phải canh quyền |
| Kho trên máy | SQLite trên mobile, IndexedDB (Dexie) trên web | Cùng một giao diện `LocalStore`, cùng bộ kiểm thử | PowerSync: thêm một dịch vụ phải trả tiền và vận hành |
| Ôn cách quãng | `ts-fsrs` (MIT) | Thuật toán FSRS, chạy được trên máy lẫn máy chủ | SM-2: đời cũ, không tự chỉnh theo từng người |
| Viết chữ | `hanzi-writer` và dữ liệu nét (giấy phép Arphic) | App cũ đã dùng, đã có 1.097 chữ | |
| Kiểm thử | Vitest, pgTAP, Playwright, Maestro | Luật nghiệp vụ, cơ sở dữ liệu, web, mobile | |
| Theo dõi lỗi | Sentry, tắt gửi nội dung học và âm thanh | | |

Khóa API của Supabase dùng loại mới (`sb_publishable_…`, `sb_secret_…`), vì loại cũ [bị ngừng đầu năm 2027](https://supabase.com/docs/guides/getting-started/migrating-to-new-api-keys).

## Học ngoại tuyến

- **Gói bài.** Mỗi bài là một tệp JSON kèm danh sách âm thanh, đặt tên theo mã băm nên không bao giờ sai phiên bản. Từ điển và dữ liệu nét chữ là gói riêng.
- **Danh mục.** Máy hỏi `GET /content/manifest`, so mã băm, chỉ tải phần mới. Ước tính 106 MB âm thanh cho Nhập môn tới HSK 4 với một giọng; tải theo từng chặng, xóa được.
- **Chấm bài** chạy trên máy bằng cùng mã với máy chủ. Riêng đề kiểm tra chặng, bậc và thi thử phải có mạng vì đáp án không gửi xuống máy.

## Đồng bộ nhiều máy

Ba loại dữ liệu, ba cách xử lý:

| Loại | Ví dụ | Khi hai máy cùng sửa |
| --- | --- | --- |
| Nhật ký chỉ thêm | lượt ôn, lượt làm bài, phần bài đã xong | Gộp cả hai. Mỗi dòng có mã do máy sinh nên gửi lại không bị trùng. |
| Kết quả tính ra | lịch ôn, tiến độ bài, thời gian học | Máy chủ tính lại từ nhật ký. Không bao giờ chép đè từ máy lên. |
| Tài liệu nhỏ | cài đặt, mục tiêu, từ đã lưu | Bản tới máy chủ sau cùng thắng, theo từng mục. |

```mermaid
sequenceDiagram
  participant A as Điện thoại
  participant S as API
  participant D as PostgreSQL
  Note over A: Ôn 40 thẻ khi mất mạng, ghi vào hàng chờ trên máy
  A->>S: POST /sync/push (thẻ, lượt ôn, bài làm, sự kiện)
  S->>D: sync_push, quyền của người học
  D-->>S: các thẻ cần tính lại lịch
  S->>S: chạy lại FSRS từ toàn bộ lượt ôn của thẻ
  S->>D: srs_apply, chỉ nhận nếu tính đủ lượt ôn
  S-->>A: đã nhận, xóa khỏi hàng chờ
  A->>S: GET /sync/pull?cursor=1520
  S-->>A: mọi thay đổi sau số 1520, theo thứ tự
```

Mỗi người có một bộ đếm riêng, tăng sau mỗi lần ghi và bị khóa tới khi ghi xong. Nhờ vậy máy kéo dữ liệu theo con trỏ không bỏ sót dòng nào; điều này đã chạy thử với hai phiên ghi cùng lúc. FSRS chạy lại từ nhật ký gộp cho ra cùng một lịch bất kể thứ tự gửi; cũng đã chạy thử với `ts-fsrs`.

## Đăng nhập và bảo mật

- **Đăng nhập:** mã một lần qua email, Google; thêm Apple khi lên App Store, vì app có đăng nhập bên thứ ba [phải kèm một lựa chọn tương đương tôn trọng riêng tư](https://developer.apple.com/app-store/review/guidelines/). Email mặc định của Supabase [chỉ gửi cho thành viên dự án, 2 thư mỗi giờ](https://supabase.com/docs/guides/auth/auth-smtp), đủ cho cá nhân, phải thay khi có người dùng khác.
- **Phiên:** web giữ trong cookie `HttpOnly`; mobile giữ trong kho khóa của hệ điều hành.
- **Hai loại quyền ở máy chủ:** việc của người học chạy bằng phiên của chính họ, RLS vẫn áp dụng; chỉ kết quả AI, điểm thi, lịch ôn và chi phí mới dùng khóa quản trị.
- **Chống lạm dụng:** trần tiền AI theo người và toàn hệ thống giữ chỗ trước khi gọi, giới hạn số lượt mỗi ngày, giới hạn độ dài văn bản và âm thanh.
- **Nhật ký kỹ thuật** không chứa nội dung hội thoại, bài viết, âm thanh hay email.
- **Ghi âm** chỉ lưu khi bạn đồng ý riêng, tự xóa sau 30 ngày.

## Môi trường và phát hành

| Môi trường | Dùng để | Dữ liệu |
| --- | --- | --- |
| Máy lập trình | Viết và thử | Supabase chạy tại chỗ, dữ liệu mẫu |
| Bản xem trước | Tự sinh cho mỗi thay đổi | Dự án Supabase thử nghiệm |
| Bản chính | Bạn học thật | Dự án Supabase chính |

Mỗi thay đổi phải qua kiểm kiểu, kiểm mã, kiểm thử nghiệp vụ, dựng cơ sở dữ liệu từ đầu và thử phân quyền, thử web, rồi mới được gộp. Thay đổi cơ sở dữ liệu chỉ tiến, theo kiểu "thêm mới trước, bỏ cũ sau", vì điện thoại của người dùng có thể chưa cập nhật.

**Kho mã riêng tư và gói Vercel miễn phí.** Tài liệu Vercel ghi rằng với kho riêng tư, gói Hobby [chỉ nhận bản cập nhật do chính chủ tài khoản ghi](https://vercel.com/docs/deployments/troubleshoot-project-collaboration). Họ có [nới cho bản cập nhật do Claude Code viết](https://vercel.com/changelog/claude-code-and-cursor-agent-no-longer-require-a-team-seat), nhưng vẫn có [người dùng báo bị chặn](https://community.vercel.com/t/vercel-hobby-plan-deployment-blocked-because-commit-author-lacks-access/35446). Vì vậy Mốc 1 thử ngay. Nếu bị chặn, có ba lối:

1. Bạn bấm gộp trên GitHub, bản cập nhật khi đó đứng tên bạn. Không tốn tiền, nhưng mất bản xem trước.
2. Mở công khai kho mã. Không tốn tiền, nhưng ai cũng đọc được giáo trình.
3. Vercel Pro, 20 USD mỗi tháng.

Gói Free của Supabase không kèm sao lưu tự động, nên có một việc chạy hằng tuần xuất dữ liệu ra tệp mã hóa.

## Mở rộng thành sản phẩm thương mại

| Khi cần | Đã chừa sẵn | Việc phải làm thêm |
| --- | --- | --- |
| Thu tiền | `private.user_access.plan`, `private.ai_limits` theo gói | Bảng gói cước, cổng thanh toán, mua trong app |
| Nhiều người dùng | RLS mọi bảng, API không giữ trạng thái | Nâng Supabase Pro, Vercel Pro (gói Hobby [cấm dùng thương mại](https://vercel.com/docs/plans/hobby)) |
| Đội ngũ nội dung | Vai trò duyệt, trạng thái và phiên bản nội dung | Trình soạn bài trên web nếu không muốn sửa trong Git |
| Lọc nguồn theo giấy phép | `content_sources.commercial_ok`, `share_alike` | Rà lại trước ngày bán |
| Tách máy chủ khỏi Vercel | API là một ứng dụng Hono độc lập | Đổi nơi chạy, giữ nguyên mã |
| Mô hình chấm phát âm riêng | Cổng `PronunciationEngine` | Thêm một dịch vụ Python, đăng ký như một nhà cung cấp |

## Các quyết định và cái giá của chúng

| Quyết định | Được gì | Mất gì | Đổi ý có khó không |
| --- | --- | --- | --- |
| Hai bộ giao diện riêng cho web và mobile | Mỗi nền tảng đúng thói quen, nâng cấp độc lập | Viết phần vẽ màn hình hai lần, khoảng 36 màn hình | Khó về sau, nên quyết ngay |
| Học từ kho trên máy là chính | Nhanh, chạy khi mất mạng, ít tải máy chủ | Phải làm đồng bộ cẩn thận | Khó |
| Tự viết đồng bộ | Không thêm dịch vụ, đúng nhu cầu | Tự chịu trách nhiệm kiểm thử | Vừa: thay được bằng PowerSync |
| Nội dung ở Git, cơ sở dữ liệu chỉ là bản phát hành | Xem lại được từng thay đổi, dựng lại được từ đầu | Người duyệt sửa chữ phải qua công cụ | Dễ |
| Hội thoại theo lượt, chưa làm thời gian thực | Rẻ hơn khoảng 4 lần, tách được nội dung và phát âm | Không ngắt lời nhau được | Dễ: thêm một chế độ mới |
| Giọng đọc tạo sẵn thành tệp | Nghe lại vô hạn không tốn tiền, dùng khi mất mạng | Sửa câu là phải tạo lại | Dễ |
