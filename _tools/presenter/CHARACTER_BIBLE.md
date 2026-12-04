# BacSi – Người dẫn chương trình AI (Character Bible)

> **Nhân vật hư cấu do AI tạo ra, không phải bác sĩ thật.** Không dựa trên khuôn mặt, giọng nói hay tên của bất kỳ người thật nào (kể cả bác sĩ phụ trách nội dung của bacsi115.com). Mọi video phải ghi rõ điều này (xem mục 7).

Tài liệu này là “nguồn sự thật duy nhất” cho ngoại hình, bối cảnh và giọng nói của người dẫn. Đừng sửa phần **KHÓA** giữa các video; chỉ thay phần “hành động / nội dung”.

---

## 1. Hồ sơ nhân vật (KHÓA)

| Thuộc tính | Giá trị cố định |
|---|---|
| Tên gọi trên kênh | **“Người dẫn BacSi”** (không xưng là bác sĩ có thật, không gắn số chứng chỉ hành nghề) |
| Giới tính / tuổi | Nam, người Việt (Đông Á), trông khoảng **37 tuổi** (35–40) |
| Khuôn mặt | Hình bầu dục hơi vuông, gò má vừa, cằm gọn; mắt một mí nhẹ, nâu sẫm; lông mày đen gọn, thẳng; mũi thẳng vừa; môi cân đối; da sáng màu tự nhiên kiểu Việt (light-medium, ánh vàng ấm), có lỗ chân lông và kết cấu da thật; cạo râu sạch |
| Tóc | Đen, ngắn gọn gàng, mái vuốt nhẹ sang phải, rẽ ngôi bên trái, hai bên tỉa ngắn, hơi bóng mờ |
| Biểu cảm mặc định | Thân thiện, tự tin, đáng tin; nụ cười nhẹ, ánh mắt nhìn thẳng ống kính |
| Trang phục | Áo blouse trắng (áo khoác bác sĩ) cổ bẻ, **không có logo, bảng tên hay chữ**; bên trong là **sơ mi xanh navy** trơn, cài nút đến cổ, **không cà vạt** |
| Phụ kiện | **Ống nghe màu bạc** quàng quanh cổ, hai tai nghe buông xuống trước ngực; không đeo kính, không đồng hồ lộ ra, không trang sức |
| Khung hình | Trung cận (medium close-up): từ giữa ngực trở lên, đầu cách mép trên ~8% khung, mắt nằm trên đường 1/3 trên |
| Tư thế | Đứng thẳng, vai thả lỏng, hướng thẳng vào máy quay (có thể xoay nhẹ 5–10°), tay thỉnh thoảng cử chỉ nhẹ ở ngang ngực |

**Ảnh chuẩn (reference):** sau khi tạo được ảnh ưng ý ở mục 3, lưu vào `_tools/presenter/reference/` (ảnh chính diện, ¾ trái, ¾ phải, toàn khung trung cận). Mọi lần tạo sau **bắt buộc** đính kèm ảnh chuẩn này. Đây là cách duy nhất để giữ nhân vật đồng nhất; chỉ dùng câu lệnh (prompt) thì không đủ.

---

## 2. Bối cảnh trường quay (KHÓA)

- Trường quay y khoa hiện đại, nền **navy (#0B2230 → #183C48) chuyển sang teal (#087E83)**, đúng màu thương hiệu bacsi115.com.
- Ánh sáng: đèn chính mềm từ trước-trái (softbox lớn), đèn phụ nhẹ bên phải, viền sáng teal nhẹ sau vai; nhiệt độ màu ~5200K; không bóng gắt.
- Đồ họa hệ tiêu hóa (thực quản → dạ dày → ruột non → đại tràng) dạng nét mảnh, mờ, đặt ở **phần ba bên phải**, hơi nhòe hậu cảnh.
- Độ sâu trường ảnh nông: người dẫn nét, nền nhòe nhẹ (tương đương 50–85mm, f/2.8).

**Có sẵn:** `assets/studio-background-1920x1080.png` dùng làm nền ghép (green screen / thay nền trong HeyGen) hoặc làm ảnh tham chiếu bối cảnh. `assets/framing-guide-1920x1080.png` chỉ vị trí đặt người dẫn và vùng an toàn chữ. `assets/lower-third-1920x1080.png` (nền trong suốt) là thanh tên có dòng công bố AI.

Tạo lại tài sản: `python3 _tools/presenter/build_assets.py`

---

## 3. Câu lệnh tạo ảnh chuẩn (image prompt)

Dùng cho Midjourney v7 / Flux / Imagen / GPT-Image / Ideogram. Viết bằng tiếng Anh vì các công cụ này hiểu tiếng Anh tốt nhất.

### 3.1 Ảnh chuẩn chính diện (master portrait)

```
Photorealistic medium close-up portrait of a fictional Vietnamese man, about 37 years old,
working as a medical educator presenter. East Asian features, slightly squared oval face,
dark brown eyes with subtle monolid, neat straight black eyebrows, clean-shaven, natural
light-medium warm skin with realistic pores and texture. Neatly styled short black hair,
side-parted on the left, front gently swept to the right, short tapered sides, soft matte sheen.
Friendly, confident, trustworthy expression with a gentle closed-mouth smile, looking
directly into the camera. Wearing a crisp plain white doctor's lab coat with notched lapels,
no logos, no name badge, no text, over a solid navy blue button-up shirt buttoned to the collar,
no tie. A silver stethoscope draped around the neck, earpieces hanging in front of the chest.
Modern medical TV studio background in deep navy blue and teal, soft blurred line-art graphic
of the human digestive system on the right side of the frame. Soft professional key light from
front-left, gentle fill, subtle teal rim light, 5200K, 85mm lens, f/2.8, shallow depth of field,
broadcast quality, sharp focus on the eyes, 16:9.
```

Midjourney: thêm `--ar 16:9 --style raw --s 50`; sau khi có ảnh ưng ý, dùng `--oref <link ảnh chuẩn> --ow 100` (omni/character reference) cho mọi ảnh tiếp theo.
Flux / SDXL: dùng **cùng seed**, sau đó huấn luyện **LoRA nhân vật** từ 15–25 ảnh chuẩn đã chọn lọc (nhiều góc, cùng trang phục) để giữ khuôn mặt ổn định.

### 3.2 Bộ ảnh nhiều góc (character turnaround)

Đổi câu đầu của prompt 3.1 thành từng dòng dưới đây; phần còn lại giữ nguyên, nhớ đính kèm ảnh chuẩn:

- `...three-quarter view facing left, eyes to camera...`
- `...three-quarter view facing right, eyes to camera...`
- `...speaking mid-sentence, mouth slightly open, open-palm gesture at chest height...`
- `...warm smile showing teeth, slight head nod...`
- `...thoughtful expression, explaining calmly...`

### 3.3 Negative prompt (KHÓA)

```
cartoon, anime, 3d render, plastic skin, airbrushed, uncanny, distorted face, asymmetric eyes,
extra fingers, deformed hands, glasses, beard, mustache, stubble, tie, scrubs, mask, surgical cap,
logo, name tag, badge, text, watermark, hospital bed, blood, gore, harsh shadows, oversaturated,
gold stethoscope, black stethoscope, different hairstyle, long hair, grey hair, age older than 45,
younger than 30
```

---

## 4. Video & khớp khẩu hình (lip-sync)

Khuyến nghị dùng **nền tảng avatar** vì video sẽ ra hàng loạt và nhân vật phải giống hệt nhau:

| Mục đích | Công cụ gợi ý | Cách làm |
|---|---|---|
| Avatar nói theo kịch bản, khớp môi chính xác (chính) | HeyGen (Photo Avatar / Avatar IV), Synthesia, D-ID, Hedra | Tải **ảnh chuẩn chính diện** → tạo avatar một lần → mọi video dùng lại đúng avatar ID đó. Đặt nền = `studio-background-1920x1080.png` |
| Cảnh mở đầu điện ảnh, chuyển động tự nhiên | Kling, Veo, Runway (image-to-video) | Dùng ảnh chuẩn làm khung đầu (first frame), prompt chuyển động bên dưới, sau đó lồng tiếng / lip-sync lại |

**Prompt chuyển động (image-to-video):**

```
The same presenter from the reference image speaks warmly to the camera in a modern navy and
teal medical studio. Natural subtle head movements, natural blinking, relaxed shoulders,
occasional gentle open-hand gesture at chest height, realistic lip movement synchronized
with speech. Locked-off medium close-up camera, very slow push-in. Soft professional lighting.
Keep face, hair, white lab coat, navy shirt and silver stethoscope identical to the reference.
No text, no logos, no camera shake.
```

**Kiểm tra trước khi xuất bản mỗi video:**

- [ ] Khuôn mặt, kiểu tóc, sơ mi navy, ống nghe bạc giống ảnh chuẩn (so sánh cạnh nhau)
- [ ] Môi khớp âm tiết tiếng Việt, đặc biệt các âm tròn môi (ô, u, o) và âm môi (b, m, p)
- [ ] Không có ngón tay biến dạng, chữ lạ hay logo xuất hiện trên áo
- [ ] Chớp mắt tự nhiên, không nhìn chằm chằm quá lâu
- [ ] Có thanh công bố AI (lower third) trong 10 giây đầu

---

## 5. Giọng nói (KHÓA)

| Thuộc tính | Giá trị |
|---|---|
| Ngôn ngữ / vùng | Tiếng Việt, **giọng nam miền Nam** (Sài Gòn), chuẩn mực, không quá địa phương |
| Âm sắc | Trầm ấm (baritone nhẹ), rõ ràng, điềm tĩnh, chuyên nghiệp |
| Tốc độ | Vừa phải, khoảng **150–165 âm tiết/phút**; ngắt nghỉ sau mỗi ý chính |
| Phong cách | Trò chuyện tự nhiên như đang tư vấn cho người nhà; không đọc như bản tin |
| Xưng hô | “mình”, “các bạn”, “bà con mình”; tránh tiếng lóng |

**Lựa chọn công cụ** (kiểm tra danh sách giọng hiện có, vì các nhà cung cấp hay thay đổi):

1. **FPT.AI TTS / Zalo AI TTS / Viettel AI**: có sẵn giọng nam miền Nam, phát âm tiếng Việt chuẩn nhất, đọc số và từ viết tắt y khoa tốt.
2. **ElevenLabs (Multilingual v2 / v3)**: chọn hoặc tạo giọng nam miền Nam. Thiết lập gợi ý: Stability 0.50, Similarity 0.80, Style 0.15, Speaker boost bật, tốc độ 0.95–1.0.
3. **Nhân bản giọng (voice clone)**: chỉ dùng giọng của **diễn viên lồng tiếng đã ký đồng ý bằng văn bản** cho mục đích này. Không nhân bản giọng người thật nào khác.

Khi đã chọn giọng, ghi lại **tên giọng / voice ID và các thông số** vào bảng dưới đây và không đổi nữa:

| Nhà cung cấp | Voice ID | Thông số | Ngày chốt |
|---|---|---|---|
| _(điền)_ | _(điền)_ | _(điền)_ | _(điền)_ |

**Mẹo phát âm cho TTS:** viết số thành chữ khi cần (“hai mươi mg” → “hai mươi mi-li-gam”); viết phiên âm cho từ ngoại (“GERD” → “bệnh trào ngược dạ dày thực quản”, “PPI” → “thuốc ức chế bơm proton”); dùng dấu phẩy để tạo ngắt nghỉ thay vì ký hiệu SSML nếu công cụ không hỗ trợ.

---

## 6. Kịch bản mẫu (30 giây – thử giọng và khẩu hình)

> Xin chào các bạn, mình là người dẫn chương trình của kênh BacSi. Mình là nhân vật được tạo bằng trí tuệ nhân tạo, còn nội dung trong video thì được biên soạn và kiểm duyệt từ tài liệu y khoa.
>
> Hôm nay mình cùng tìm hiểu về chứng ợ nóng, hay còn gọi là trào ngược dạ dày thực quản. Nếu bạn hay thấy nóng rát sau xương ức, nhất là sau bữa ăn hoặc khi nằm xuống, thì video này dành cho bạn.
>
> Lưu ý nhỏ: video chỉ nhằm cung cấp kiến thức. Nếu có triệu chứng kéo dài, nuốt khó, sụt cân hay đi cầu phân đen, bạn nên đi khám bác sĩ sớm nha.

Đoạn này có đủ các âm khó (ợ, ức, nuốt, phân, nhân tạo) để kiểm tra khẩu hình và dấu thanh.

---

## 7. Minh bạch & tuân thủ (BẮT BUỘC)

- **YouTube:** khi tải lên, bật mục *Altered or synthetic content* (“Nội dung bị thay đổi hoặc tổng hợp”) = **Có**, vì đây là người trông như thật do AI tạo.
- **Trong video:** lower third “Người dẫn chương trình AI – không phải bác sĩ thật” hiện trong 10 giây đầu; người dẫn tự giới thiệu là nhân vật AI (xem kịch bản mẫu).
- **Mô tả video:** thêm dòng
  `Người dẫn trong video là nhân vật do AI tạo ra, không phải bác sĩ thật. Nội dung chỉ mang tính tham khảo, không thay thế việc khám và tư vấn trực tiếp với nhân viên y tế. Nội dung được biên soạn/kiểm duyệt theo chính sách biên tập tại bacsi115.com/chinh-sach-bien-tap/`
- Không để nhân vật tự xưng tên một bác sĩ thật, nơi công tác hay số chứng chỉ hành nghề; không để nhân vật “khám”, chẩn đoán hay kê đơn cho từng người xem.
- Nội dung y khoa phải được người có chuyên môn thật duyệt trước khi lên giọng đọc, theo đúng quy trình biên tập của website.
