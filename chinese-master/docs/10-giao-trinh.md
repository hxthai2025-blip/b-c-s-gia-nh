# 10. Giáo trình

## Xương sống

- Theo **đại cương HSK 2025** (HSK 3.0): 6 bậc đầu và một dải HSK 7–9. Trước HSK 1 có bậc **Nhập môn** dạy Pinyin và phát âm.
- Danh sách từ lấy từ [bộ dữ liệu mở](https://www.npmjs.com/package/hsk3.1-syllabus) của đại cương này. Đã so với [bộ dữ liệu của một tác giả khác](https://www.npmjs.com/package/hsk30): cả 10.896 mặt chữ khác nhau đều cùng bậc. Mình chưa mở được bản gốc từ môi trường làm việc, nên khi soạn từng bậc phải đối chiếu lại với [bản gốc](https://hsk.cn-bj.ufileos.com/3.0/%E6%96%B0%E7%89%88HSK%E8%80%83%E8%AF%95%E5%A4%A7%E7%BA%B21219.pdf).
- Bậc gắn với **từng cách đọc**, không phải từng chữ: 长 đọc `cháng` (dài) thuộc HSK 2, đọc `zhǎng` (lớn lên) thuộc HSK 3. Bảng `words` thiết kế theo đúng cách này.
- Số điểm ngữ pháp mỗi bậc chưa ghi ở đây vì các nguồn thứ cấp nói khác nhau; sẽ lấy từ bản gốc khi soạn.

| Bậc | Chữ nhận mặt (cộng dồn) | Chữ viết tay (cộng dồn) | Giai đoạn |
| --- | --: | --: | --- |
| HSK 1 | 246 | 100 (gộp với HSK 2) | Sơ cấp |
| HSK 2 | 371 | 100 | Sơ cấp |
| HSK 3 | 655 | 250 | Sơ cấp |
| HSK 4 | 1.096 | 400 | Trung cấp |
| HSK 5 | 1.527 | 550 | Trung cấp |
| HSK 6 | 1.940 | 700 | Trung cấp |
| HSK 7–9 | 3.088 | 1.200 | Cao cấp |

## Khối lượng

<!-- bang:giao-trinh -->
| Bậc | Từ mới | Tổng từ | Từ mỗi bài | Số bài | Phút mỗi bài | Cộng dồn giờ học bài |
| --- | --: | --: | --: | --: | --: | --: |
| Nhập môn | 0 | 0 | – | 12 | 20 | 4 |
| HSK 1 | 300 | 300 | 12 | 25 | 25 | 14 |
| HSK 2 | 200 | 500 | 12 | 17 | 25 | 22 |
| HSK 3 | 500 | 1.000 | 12 | 42 | 30 | 43 |
| HSK 4 | 1.000 | 2.000 | 16 | 63 | 35 | 79 |
| HSK 5 | 1.600 | 3.600 | 20 | 80 | 50 | 146 |
| HSK 6 | 1.800 | 5.400 | 20 | 90 | 50 | 221 |
| HSK 7–9 | 5.600 | 11.000 | 28 | 200 | 75 | 471 |
| **Cộng** | **11.000** |  |  | **529** |  | **471** |
<!-- /bang -->

Từ mỗi bài tăng dần vì bậc trên học từ qua bài đọc dài. Bài HSK 5–6 học trong 2 buổi, HSK 7–9 trong 3 buổi.

Mỗi phút học bài đi kèm khoảng 1,5 phút ôn tập, nói, nghe, đọc. Với giả định đó:

<!-- bang:thoi-gian-hoc -->
| Học xong tới | Giờ học bài | Giờ kể cả ôn, nói, nghe, đọc | 30 phút/ngày | 45 phút/ngày | 60 phút/ngày |
| --- | --: | --: | --: | --: | --: |
| HSK 2 | 22 | 54 | 3,5 tháng | 2,4 tháng | 1,8 tháng |
| HSK 4 | 79 | 198 | 13 tháng | 8,7 tháng | 6,5 tháng |
| HSK 6 | 221 | 552 | 36 tháng | 24 tháng | 18 tháng |
| HSK 7–9 | 471 | 1.177 | 77 tháng | 52 tháng | 39 tháng |
<!-- /bang -->

Đây là phép tính số học, không phải lời hứa. Sau 4 tuần dùng thật, app thay bằng tốc độ của chính bạn.

## Một bài học 25 phút

| Phần | Phút | Bạn làm gì |
| --- | --: | --- |
| 1. Mục tiêu | 1 | Đọc 2 câu "Tôi có thể…" |
| 2. Từ vựng | 6 | 9–14 từ: nghe, đọc theo, xem Hán Việt, đoán nghĩa trong câu |
| 3. Ví dụ | 2 | Câu ngắn chỉ dùng từ đã biết |
| 4. Ngữ pháp | 3 | 1–3 điểm: công thức, khác tiếng Việt ở đâu, lỗi hay mắc |
| 5. Âm thanh | 3 | Hội thoại: nghe không nhìn chữ, rồi nghe có chữ |
| 6. Bài tập | 4 | 6–10 câu trộn nghe, chọn, xếp câu, gõ pinyin, viết chữ |
| 7. Nói | 3 | Nói theo, đóng vai, rồi nói tự do |
| 8. Ôn | 1 | 2–4 mục của các bài trước |
| 9. Kiểm tra | 2 | 3–5 câu, từ 60 điểm là đạt; chưa đạt vẫn học tiếp được |

Bài mẫu đầy đủ nằm trong [`sql/seed.sql`](sql/seed.sql).

## Nhập môn: Pinyin và phát âm (12 bài)

| Bài | Nội dung | Chú ý cho người Việt |
| --: | --- | --- |
| 1 | Bốn thanh và thanh nhẹ: mā má mǎ mà ma | Thanh 1 cao và giữ bằng, gần thanh ngang nhưng cao hơn |
| 2 | a o e i u ü; b p m f | ü: tròn môi mà đọc i. e không phải "e" tiếng Việt |
| 3 | d t n l; ai ei ao ou; thanh 1 đối thanh 4 | Cặp [người Việt hay lẫn nhất](https://bpb-us-e1.wpmucdn.com/sites.psu.edu/dist/3/112775/files/2023/02/Pelzl-Jiang-Qi-2022.pdf): thanh 4 rơi nhanh từ cao xuống thấp |
| 4 | g k h; an en ang eng ong | Cuối -n đầu lưỡi chạm lợi, cuối -ng không chạm |
| 5 | j q x; ia ie iao iu ian in iang ing iong | j q x: đầu lưỡi hạ, mặt lưỡi nâng. ju đọc là jü |
| 6 | z c s; zi ci si | c bật hơi mạnh |
| 7 | zh ch sh r; zhi chi shi ri | Cong lưỡi; luyện cặp zh/z, ch/c, sh/s |
| 8 | ua uo uai ui uan un uang ueng; üe üan ün | ui và un viết tắt của uei và uen |
| 9 | Âm bật hơi: b/p, d/t, g/k, j/q, zh/ch, z/c | Thử với tờ giấy trước miệng |
| 10 | Thanh 2, thanh 3; hai thanh 3 đi liền | Biến điệu thanh 3 là chỗ [hay bị bỏ qua](https://www.internationalphoneticassociation.org/icphs-proceedings/ICPhS2023/full_papers/48.pdf) |
| 11 | Biến điệu của 一 và 不; thanh nhẹ; vần er và đuôi cuộn lưỡi 儿 | 不是 đọc bú shì, 一个 đọc yí ge |
| 12 | Quy tắc viết pinyin, đặt dấu; kiểm tra | Nghe một âm tiết bất kỳ, viết được pinyin |

Mỗi bài dạy kèm vài câu dùng được ngay (你好, 谢谢, 再见…) để không chỉ học âm khô khan.

## HSK 1: 25 bài

Mỗi từ của HSK 1 xuất hiện là từ mới đúng một lần. Đã đối chiếu tự động: đủ 300/300 từ, không thừa, không trùng; tên bài chỉ dùng chữ đã học tới bài đó.

| Bài | Tên bài | Tình huống | Ngữ pháp | Âm trọng tâm | Từ mới |
| --: | --- | --- | --- | --- | --- |
| 1 | 你叫什么名字？ | Bạn tên là gì? | Từ để hỏi đứng nguyên chỗ; hỏi lại với 呢 | 3 + 3: 你好 | 你好 你 叫 什么 名字 我 呢 认识 很 高兴 也 再见 |
| 2 | 你是哪国人？ | Bạn là người nước nào? | 是; câu hỏi với 吗; 不; sở hữu với 的 | 不是: bú shì | 是 吗 不 对 哪 国 人 中国 他 她 的 朋友 谁 |
| 3 | 谢谢！ | Cảm ơn, xin lỗi | Mời, nhờ với 请; số nhiều với 们; câu tính từ với 很 | Thanh nhẹ: 谢谢 | 您 好 大家 老师 学生 请 请问 谢谢 不客气 对不起 没关系 没事 们 我们 你们 他们 她们 |
| 4 | 你的电话是多少？ | Số điện thoại | Đọc số; hỏi số với 多少 | s, sh, j, q: 四, 十, 九, 七 | 零 一 二 三 四 五 六 七 八 九 十 电话 手机 多少 |
| 5 | 你家有几口人？ | Gia đình | 有 và 没有; 几 + lượng từ; 和 | Từ lặp đọc nhẹ: 爸爸 | 家 家人 有 没有 几 口 和 爸爸 妈妈 哥哥 姐姐 弟弟 妹妹 |
| 6 | 你今年多大？ | Tuổi | 多大; 两 khác 二; nói tuổi không cần 是 | ü sau n: 女儿 | 岁 今年 去年 明年 年 多 大 小 两 孩子 儿子 女儿 |
| 7 | 今天星期几？ | Thứ, ngày, tháng | Thứ tự năm, tháng, ngày | Thanh 1: 今天, 星期 | 今天 明天 昨天 星期 星期日 星期天 月 日 号 天 上课 课 |
| 8 | 现在几点？ | Giờ giấc | Nói giờ, phút, 半; 点 khác 小时 | -n và -ng: 分, 上 | 现在 点 分 半 分钟 小时 时间 早上 上午 中午 下午 晚上 |
| 9 | 你几点起床？ | Một ngày của tôi | Thời gian đứng trước động từ | Thanh 4 đi liền: 睡觉 | 起床 早饭 午饭 晚饭 上班 下班 睡觉 睡 早 晚 白天 做 做饭 |
| 10 | 你什么时候来？ | Hẹn gặp | 想, 可以; rủ với 吧; 一下 | 一下: yíxià | 时候 见 来 去 忙 到 前 后 想 可以 吧 一下 |
| 11 | 你想喝什么？ | Gọi đồ uống | 要, 不要; 给 + người; 喜欢 + động từ | h và k: 喝, 可 | 喝 茶 水 牛奶 杯子 吃 饭 要 不要 喜欢 给 再 |
| 12 | 我们吃饺子吧 | Gọi món | Số + lượng từ + danh từ; 这个, 那个 | Âm cuộn lưỡi: 面条儿 | 菜 米饭 面条儿 饺子 包子 面包 鸡蛋 好吃 个 这 那 这个 那个 |
| 13 | 这个多少钱？ | Hỏi giá | Nói số tiền; 太…了 | q và ch: 钱, 茶 | 钱 块 元 百 千 贵 便宜 买 卖 太 了 真 |
| 14 | 我想买衣服 | Mua quần áo | 哪个; 觉得 + câu nhận xét | x và sh: 新, 商 | 商店 衣服 件 穿 新 好看 漂亮 哪个 觉得 |
| 15 | 我想买一些水果 | Đi siêu thị | 一点儿, 一些; 有的…有的… | 一点儿: yìdiǎnr | 超市 东西 水果 苹果 一点儿 一些 些 这些 那些 哪些 有的 有些 一半 |
| 16 | 我的手机在哪儿？ | Đồ vật ở đâu | 在 + nơi chốn; 里, 上, 下 | z và zh: 在, 桌 | 在 哪儿 哪里 这儿 这里 那儿 那里 里 上 下 桌子 椅子 |
| 17 | 你住在哪儿？ | Nhà ở đâu | 住在; …边; thứ tự với 第 | zh và sh: 住, 书 | 边 这边 那边 外 外边 住 房间 学校 书店 店 电影院 饭店 第 |
| 18 | 你怎么去？ | Đi bằng gì | 怎么 hỏi cách làm; 坐 + xe | ch bật hơi: 车, 出租车 | 怎么 坐 车 出租车 火车 飞机 开 开车 回 |
| 19 | 今天天气怎么样？ | Thời tiết | 怎么样; 有点儿; 都 | r và l: 热, 冷 | 天气 怎么样 冷 热 雨 下雨 雪 非常 有点儿 都 |
| 20 | 喂，你在做什么？ | Gọi điện thoại | 正在; kết quả với 见 | Vần ian: 电, 见 | 喂 打电话 正在 找 看 看见 听 听见 电视 电脑 事 知道 |
| 21 | 你会说汉语吗？ | Học tiếng Trung | 会; 学 + động từ | üe: 学 | 会 说 说话 汉语 中文 汉字 字 写 读 学 学习 |
| 22 | 你在哪儿上学？ | Trường lớp | 在 + nơi chốn + động từ | ong và eng: 中, 生 | 上学 小学 小学生 中学 中学生 大学 大学生 同学 下课 书 本 读书 问 问题 |
| 23 | 我生病了 | Bị ốm | 了 báo thay đổi hoặc việc đã xảy ra; 能, 不能; 还 | ing và in: 病, 您 | 病 生病 看病 医生 医院 休息 能 少 还 |
| 24 | 你喜欢看电影吗？ | Sở thích | Hỏi kiểu 喜欢不喜欢; 只 đếm con vật | Thanh 2 và 3: 玩, 好玩儿 | 电影 唱 歌 好听 玩 好玩儿 爱 猫 狗 只 它 它们 |
| 25 | 你做什么工作？ | Công việc; ôn cả bậc | 在 + công ty + 工作; 的 nối nhiều lớp | Đọc trọn câu dài | 工作 公司 先生 女士 男 女 男朋友 女朋友 小朋友 |

Bài 3 có 17 mục nhưng 5 mục cùng một quy tắc 们. Bài 4 có 11 mục là các con số.

## HSK 2 tới HSK 7–9

| Bậc | Số bài | Chặng | Chủ đề | Ngữ pháp tiêu biểu | Làm được khi xong |
| --- | --: | --: | --- | --- | --- |
| HSK 2 | 17 | 4 | Sở thích và thể thao · đi lại, du lịch · sức khỏe, mua sắm · trường lớp, công việc | So sánh 比; 过; 得 sau động từ; 因为…所以, 虽然…但是; 从…到, 离 | Hỏi đường, đặt vé, khám bệnh đơn giản, kể việc đã làm |
| HSK 3 | 42 | 7 | Thuê nhà · ăn uống, nấu ăn · văn phòng · khách sạn, sân bay · ngân hàng, bưu phẩm · bạn bè, cảm xúc · thành phố | 把, 被; bổ ngữ kết quả và khả năng; 除了…以外; 不但…而且; 是…的 | Tự lo việc hằng ngày ở Trung Quốc |
| HSK 4 | 63 | 9 | Phỏng vấn, công việc · tranh luận nhẹ · mua bán · sức khỏe · giáo dục · môi trường · văn hóa · tin tức · kế hoạch | 连…都; 无论…都; 即使…也; 随着; 对…来说 | Trò chuyện thoải mái về đời sống, công việc |
| HSK 5 | 80 | 10 | Kinh tế gia đình, công nghệ, tâm lý, lịch sử, nghệ thuật, xã hội | Văn viết, liên từ nhiều tầng, cách nói trang trọng | Theo dõi bài nói, bài báo dài; trình bày quan điểm |
| HSK 6 | 90 | 10 | Kinh doanh, truyền thông, khoa học, pháp luật phổ thông, văn học hiện đại | Thành ngữ, sắc thái gần nghĩa, câu dài | Làm việc bằng tiếng Trung |
| HSK 7–9 | 200 | 20 | Chuyên đề học thuật, chính luận, văn học, đàm phán, diễn thuyết, dịch thuật | Văn phong, ẩn ý, chất cổ trong văn hiện đại | Thảo luận chuyên sâu, viết luận, dịch hai chiều |

Danh sách chặng và bài của mỗi bậc được chốt khi soạn bậc đó, theo cùng cách với HSK 1: phân bổ đủ từ trước, viết bài sau.

## Năm mạch kỹ năng chạy song song

Các con số là mục tiêu của app, không phải của đại cương.

| Bậc | Nghe | Nói | Đọc | Viết | Giao tiếp thực tế |
| --- | --- | --- | --- | --- | --- |
| Nhập môn | Phân biệt thanh, cặp âm | Nói theo từng âm tiết | Đọc pinyin | Gõ pinyin | Chào, cảm ơn |
| HSK 1 | Câu 3–8 chữ, đọc chậm | Đóng vai 4–6 lượt | Đoạn 40–80 chữ có pinyin | 100 chữ cơ bản, câu ngắn | 10 tình huống: làm quen, mua đồ, hỏi giờ |
| HSK 2 | Hội thoại 6–8 lượt | Kể việc hôm qua, 30 giây | 100–150 chữ, pinyin cho từ mới | Tin nhắn 30–50 chữ | 10 tình huống: hỏi đường, đặt vé, khám bệnh |
| HSK 3 | 1 phút, tốc độ gần tự nhiên | Nói 1 phút theo tranh | 200–300 chữ, chạm mới hiện pinyin | 250 chữ, đoạn 80 chữ | 15 tình huống: thuê nhà, đổi trả hàng |
| HSK 4 | 2 phút, tốc độ tự nhiên | Kể lại, nêu ý kiến 2 phút | 400–600 chữ | Đoạn 150 chữ, email | 15 tình huống: phỏng vấn, từ chối khéo |
| HSK 5–6 | Phỏng vấn, tin tức 3–5 phút | Trình bày 3 phút, phản biện | 800–1.500 chữ | Bài 300–500 chữ | Họp, thương lượng, xử lý khiếu nại |
| HSK 7–9 | Bài giảng, tranh luận | Diễn thuyết, dịch nói | Bài dài, văn học | Bài luận 600 chữ trở lên, dịch viết | Đàm phán, hội thảo |

## Tận dụng vốn tiếng Việt

- **Hán Việt** hiện cạnh từ khi giúp nhớ: 高兴 cao hứng, 认识 nhận thức, 学生 học sinh.
- **Cảnh báo từ giống mà khác nghĩa:** 便宜 (tiện nghi) là *rẻ*; 东西 (đông tây) là *đồ vật*; 大家 (đại gia) là *mọi người*. Lỗi loại này có mã riêng `vocab.false_friend`.
- **Ngữ pháp dạy theo chỗ khác nhau:** định ngữ đứng trước danh từ (我的书, không phải "sách của tôi"), thời gian và nơi chốn đứng trước động từ.

## Quy trình duyệt nội dung

```mermaid
flowchart LR
  A["Nháp"] --> B["Kiểm tra tự động"] --> C["Bản thử, có nhãn"] --> D["Giáo viên duyệt"] --> E["Chính thức"]
  D -- "cần sửa" --> A
  E -- "có báo lỗi" --> A
```

**Máy kiểm tra trước**, hỏng một điều là không qua:

1. Pinyin khớp từ điển; chữ nhiều cách đọc phải được chọn rõ. Ví dụ bộ dữ liệu ghi 学生 là `xuéshēng`, còn khi nói thường đọc nhẹ `xuésheng`: chỗ như vậy đánh dấu để giáo viên quyết.
2. Câu ví dụ và hội thoại chỉ dùng từ đã học, tối đa 5% từ ngoài và phải có nghĩa kèm.
3. Mỗi từ có ít nhất 2 câu ví dụ, xuất hiện lại trong 3 bài sau.
4. Đủ chín phần, đủ đáp án, đáp án nhiễu không vô tình đúng.
5. Âm thanh đủ và đọc đúng: cho máy nhận dạng nghe lại từng tệp rồi so với chữ.
6. Không trùng câu với nguồn có bản quyền trong danh sách đối chiếu; mọi mục ghi rõ nguồn.

**Giáo viên duyệt** (bản xứ hoặc trình độ tương đương, đọc được tiếng Việt) xem bốn điều: câu có tự nhiên không, nghĩa tiếng Việt có đúng không, giải thích ngữ pháp có chính xác không, giọng đọc có đúng không. Mỗi mục là một quyết định gắn với đúng phiên bản, lưu trong `content_reviews`.

Mình soạn được bản nháp và viết công cụ kiểm tra, nhưng **không tự nhận là người duyệt**. Bài chưa qua giáo viên luôn mang nhãn "Bản thử".

## Dùng lại từ app cũ

| Có sẵn trong `app-tieng-trung` | Dùng lại thế nào |
| --- | --- |
| 1.173 từ có nghĩa tiếng Việt | 1.073 từ nằm trong HSK 1–4 mới; xếp lại bậc cho khoảng một phần tư |
| 1.160 câu, 60 hội thoại, 16 truyện, 48 câu phản xạ | Đưa vào kho nháp, xếp theo bậc mới, duyệt lại từ đầu |
| 40 điểm ngữ pháp | Làm khung cho HSK 1–4, viết thêm phần lỗi hay mắc |
| Dữ liệu nét của 1.097 chữ | Dùng ngay |
| Mã đo cao độ | Đưa vào `packages/speech` cho mức 2, phải thử với giọng thật |

So với danh sách mới, đếm theo mặt chữ, app cũ đã có 210/300 từ HSK 1, 106/197 HSK 2, 284/491 HSK 3 và 475/990 HSK 4. App cũ giữ nguyên, vẫn dùng được trong lúc làm bản mới.
