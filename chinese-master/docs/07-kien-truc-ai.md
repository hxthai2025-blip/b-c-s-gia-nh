# 7. Kiến trúc AI

## Bốn dịch vụ tách rời

| Dịch vụ | Trả lời câu hỏi | Không làm |
| --- | --- | --- |
| **Tutor** (mô hình ngôn ngữ) | Nói gì tiếp? Câu này sai ở đâu? | Không nhận xét phát âm, không tự viết pinyin |
| **Nhận dạng lời nói** | Máy nghe ra chữ gì? | Không chấm điểm phát âm |
| **Đánh giá phát âm** | Từng âm tiết đọc thế nào? | Không quyết định nội dung đúng hay sai |
| **Giọng đọc** | Đọc câu này lên | – |

Nhận dạng và đánh giá phát âm phải tách nhau vì lý do kỹ thuật, không chỉ vì đề bài: máy nhận dạng được huấn luyện để đoán ra câu hợp lý, nên nó **tự sửa giúp người học**. Bạn đọc sai thanh mà câu vẫn dễ đoán thì chữ hiện ra vẫn đúng. "Máy nghe đúng" không có nghĩa là "phát âm đúng".

```mermaid
flowchart LR
  T["Gõ chữ"] --> C
  R["Ghi âm"] --> STT["Nhận dạng: ra chữ gì"] --> C["Ghép ngữ cảnh"]
  R --> PA["Đánh giá phát âm"] --> PF["Màn hình phát âm"]
  C --> G1["Mô hình: trả lời"] --> K["Kiểm tra bằng mã"]
  C --> G2["Mô hình: soát lỗi"] --> K
  K --> UI["Màn hình trò chuyện"]
  K --> TTS["Giọng đọc"] --> UI
  K --> E["Sổ lỗi"] --> X["Bài tập riêng"]
```

## Cổng dịch vụ

Mã nghiệp vụ chỉ biết bốn giao diện này. Mỗi nhà cung cấp là một bản cài đặt, chọn bằng biến môi trường phía máy chủ.

```ts
interface TutorModel         { reply(ctx: TutorContext): AsyncIterable<string>; json<T>(task: PromptTask, schema: ZodType<T>): Promise<T> }
interface Transcriber        { transcribe(audio: AudioClip, hint?: string): Promise<{ text: string; engine: EngineId }> }
interface PronunciationEngine{ assess(audio: AudioClip, target: PinyinSentence): Promise<SyllableReport> }
interface Voice              { speak(text: PinyinSentence, voice: VoiceId): Promise<AudioClip> }
```

Có một bản giả lập cho kiểm thử tự động. Bản phát hành chính thức **từ chối khởi động** nếu cấu hình trỏ tới bản giả, và cơ sở dữ liệu không nhận dòng chi phí nào của nó.

## Một lượt trò chuyện

1. **Kiểm tra:** đã đồng ý dùng AI chưa, còn ngân sách không. Giữ chỗ chi phí trước khi gọi.
2. **Ghép ngữ cảnh**, tối đa khoảng 2.300 token: vai của Tutor, bậc và số từ đã nhớ, tình huống và mục tiêu, 3 lỗi hay gặp, tối đa 10 điều cần nhớ, 8 lượt gần nhất.
3. **Hai lời gọi song song:**
   - *Bạn trò chuyện* trả lời ngắn, tự nhiên, đúng bậc, chữ hiện dần.
   - *Người soát lỗi* đọc riêng câu của bạn, trả kết quả có cấu trúc.
4. **Mã kiểm tra lại** trước khi hiện (bảng dưới).
5. **Quyết toán** chi phí thật, ghi lỗi vào sổ, cập nhật mục tiêu buổi học.

Tách hai lời gọi để người trò chuyện không biến thành thầy giáo cắt lời, và để đo riêng chất lượng sửa lỗi.

### Những gì giao cho mã, không giao cho AI

| Việc | Vì sao |
| --- | --- |
| Pinyin và tách từ | AI hay sai ở chữ nhiều cách đọc. Mã tra từ điển, chỗ mơ hồ dùng danh sách ngoại lệ đã duyệt. |
| Bậc của từng từ | Tra bảng `words`. Câu trả lời có hơn 10% từ vượt bậc thì yêu cầu viết lại một lần; vẫn vượt thì hiện kèm nghĩa. |
| Lỗi có thật hay không | Đoạn "sai" phải nằm nguyên văn trong câu của bạn, đoạn "đúng" phải khác đoạn "sai". Không thỏa thì bỏ. |
| Tiến độ, điểm, lịch ôn | Tính từ nhật ký học. AI không được ghi. |
| Chi phí | Tính từ số token nhà cung cấp trả về. |

### Kết quả của người soát lỗi

```json
{
  "corrections": [
    { "type": "gram.particle", "wrong": "你吗？", "right": "你呢？", "why_vi": "Hỏi ngược lại thì dùng 呢. 吗 chỉ đặt cuối một câu đủ ý.", "confidence": "high" }
  ],
  "natural": { "zh": "我叫阿明，你呢？", "why_vi": "Người bản xứ thường nói liền một hơi." },
  "goals_done": ["Nói tên của mình"],
  "remember": [{ "kind": "interest", "content_vi": "Thích nấu ăn" }]
}
```

- Tối đa **2 lỗi mỗi lượt**, ưu tiên: gây hiểu sai → đúng ngữ pháp đang học → lỗi lặp lại. Phần còn lại để dành cho tổng kết buổi.
- `confidence` thấp thì câu chữ là "có thể nên nói…", không khẳng định.
- Câu đến từ giọng nói thì có thêm dòng "Máy nghe được: …" để sửa lại nếu nghe nhầm, và không bao giờ kết luận về phát âm.
- Mỗi nhận xét có nút đúng, sai. Phản hồi "sai" vào danh sách câu thử của phiên bản sau.

## Chín khả năng trong đề bài

| Khả năng | Cách làm |
| --- | --- |
| Giảng bằng tiếng Việt | `POST /tutor/explain`, kèm nội dung bài và điểm ngữ pháp đã duyệt làm căn cứ |
| Hội thoại tiếng Trung | Tình huống có mục tiêu, hoặc chủ đề tự do |
| Điều chỉnh độ khó | Ba núm: từ vựng theo bậc, độ dài câu, mức trợ giúp. Tăng khi 5 lượt liền trôi chảy; giảm khi bấm "Không hiểu" hoặc phải gợi ý 2 lần. |
| Sửa ngữ pháp | Người soát lỗi, phân loại theo bảng `error_types` |
| Giải thích từ | Lấy nghĩa, ví dụ đã duyệt trước; AI chỉ giải thích thêm theo câu bạn đang đọc |
| Gợi ý cách nói tự nhiên | Trường `natural`, chỉ khi khác câu của bạn |
| Theo dõi lỗi | `learner_errors`: mỗi lần mắc là một dòng, gộp theo loại khi hiển thị |
| Lưu hồ sơ | `learner_memory`: tối đa 100 điều, xem và xóa được, không lưu sức khỏe, tài chính, giấy tờ |
| Bài tập riêng | AI soạn theo lỗi hay gặp, rồi mã và một lời gọi khác giải thử; đáp án không trùng thì bỏ |

## Năm mức năng lực giọng nói

Đây là phần trả lời yêu cầu "không tuyên bố chấm chính xác thanh điệu khi chưa kiểm định".

| Mức | App làm được | App nói với bạn | Có ở |
| --- | --- | --- | --- |
| 0. Tự so | Thu và nghe cạnh giọng mẫu, tự đánh giá | "Bạn thấy giống chưa?" | Mốc 4 |
| 1. Đúng chữ | Nhận dạng ra chữ gì, khớp câu mẫu bao nhiêu | "Máy nghe được: …" | Mốc 6 |
| 2. Nhìn thanh điệu | Vẽ đường cao độ của bạn cạnh mẫu | "Hình để tham khảo, không phải điểm" | Mốc 6 |
| 3. Điểm tham khảo | Điểm âm đầu, vần, độ trôi chảy từ nhà cung cấp | Luôn kèm nhãn "Tham khảo" | Mốc 6 |
| 4. Chấm thanh điệu | Báo thanh nào sai | Chỉ khi kiểm định đạt | Sau kiểm định |

Mức 4 bị khóa ở hai chỗ: cờ `tone_scoring`, và ràng buộc trong cơ sở dữ liệu đòi có biên bản đạt cho đúng mô hình, đúng phiên bản. Nhà cung cấp đổi phiên bản thì phải kiểm định lại.

### Kiểm định thanh điệu

| Mục | Yêu cầu |
| --- | --- |
| Người nói | Ít nhất 30 người Việt, chia đều Bắc, Trung, Nam và nam, nữ, đã đồng ý bằng văn bản. Phải đủ ba miền vì hệ thanh tiếng Việt mỗi miền khác nhau. |
| Mẫu | Ít nhất 3.000 âm tiết, đủ 4 thanh và thanh nhẹ, có cả từ đơn, từ đôi và câu |
| Người chấm | 2 giáo viên bản xứ chấm độc lập, người thứ ba phân xử. Mức đồng thuận kappa từ 0,70. |
| Máy báo sai thì phải sai thật | Từ 90%. Báo nhầm hại người học hơn bỏ sót. |
| Độ chắc của con số | Ít nhất 300 âm tiết bị máy báo sai, khi đó con số 90% có sai số khoảng ±3,4 điểm |
| Báo cáo | Bảng nhầm lẫn từng thanh, từng miền, từng giới; công bố cả tỉ lệ bỏ sót |

Nghiên cứu cho biết nên soi kỹ chỗ nào: người Việt [hay lẫn thanh 1 với thanh 4](https://bpb-us-e1.wpmucdn.com/sites.psu.edu/dist/3/112775/files/2023/02/Pelzl-Jiang-Qi-2022.pdf) cả khi nghe lẫn khi nói, và [hay bỏ qua biến điệu thanh 3](https://www.internationalphoneticassociation.org/icphs-proceedings/ICPhS2023/full_papers/48.pdf).

### Ứng viên đánh giá phát âm

Mốc 6 bắt đầu bằng việc cho các ứng viên chấm **cùng một bộ ghi âm** rồi mới chọn.

| Ứng viên | Điều đã biết | Điều chưa rõ |
| --- | --- | --- |
| Azure Speech | Có đánh giá phát âm tiếng Trung; có gói miễn phí | [Tài liệu](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/how-to-pronunciation-assessment) không nói gì về thanh điệu |
| iFLYTEK | [Tài liệu](https://global.xfyun.cn/doc/voiceservice/ise/API.html) có `tone_score` và báo lỗi thanh từng chữ | Giá, và có mở cho tài khoản ở Việt Nam không |
| Tencent SOE | [Tài liệu](https://cloud.tencent.com/document/product/1774/107384) trả về thanh nghe được của từng âm tiết | Trang quốc tế chỉ liệt kê tiếng Anh |
| SpeechSuper | Bán theo lượt, có tiếng Trung | Có điểm thanh điệu không |
| Tự làm | Đường cao độ của app cũ, chạy ngay trên máy | Mới thử với tín hiệu nhân tạo, chưa thử giọng người thật |

## Chọn mô hình và giọng

| Việc | Mặc định khi bắt đầu | Dự phòng | Chốt bằng |
| --- | --- | --- | --- |
| Trò chuyện | Mô hình nhỏ của OpenAI (GPT-6 Luna) | Gemini Flash-Lite, Claude dòng Haiku | Bộ kiểm định ở Mốc 5 |
| Soát lỗi, chấm bài viết | Mô hình vừa của OpenAI (GPT-6.1 Terra) | Claude dòng Sonnet | Bộ kiểm định ở Mốc 5 |
| Nhận dạng | `gpt-transcribe` | Azure Speech | Tỉ lệ nhận đúng trên giọng của bạn, Mốc 6 |
| Giọng đọc | Azure Speech, giọng `zh-CN` | Gemini TTS | Người bản xứ nghe thử, Mốc 4 |

Azure cho phép ghi rõ cách đọc bằng [pinyin kèm số thanh](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/speech-ssml-phonetic-sets), nên sửa được chữ nhiều âm. Kho âm thanh bài học tạo bằng gói trả phí, vì [quyền dùng tệp tạo từ gói miễn phí](https://learn.microsoft.com/en-us/answers/questions/6085784/commercial-use-of-azure-ai-speech-free-tier-f0-neu) còn nhiều câu trả lời trái nhau.

## Kiểm định chất lượng

Chưa đạt thì cờ `ai_tutor` không bật. Bộ câu chuẩn gồm 200 câu của người học (100 câu đúng, 100 câu có lỗi đã biết), 40 hội thoại mẫu, 50 câu hỏi về từ và ngữ pháp, do giáo viên xác nhận.

| Đo | Ngưỡng |
| --- | --- |
| Câu đúng mà bị "sửa" | Không quá 5% |
| Bắt được lỗi đã biết | Từ 80% |
| Câu sửa lại đúng ngữ pháp và giữ ý | Từ 95% |
| Câu trả lời nằm trong bậc cho phép | Từ 90% |
| Giải thích tiếng Việt đúng | Từ 95%, giáo viên chấm |
| Kết quả đúng cấu trúc | 100% sau tối đa một lần gọi lại |

Năm dòng máy tự đo được, riêng "Giải thích tiếng Việt đúng" cần giáo viên. Chưa có giáo viên thì năm dòng kia vẫn phải đạt, với câu lấy từ kho có nguồn, và AI Tutor chỉ mở cho tài khoản ở kênh thử, kèm nhãn "Bản thử".

Chạy lại toàn bộ mỗi khi đổi mô hình, đổi câu lệnh hoặc nhà cung cấp ra phiên bản mới. Kết quả lưu cùng phiên bản để so được.

## Khi AI hỏng

| Tình huống | App làm gì |
| --- | --- |
| Nhà cung cấp lỗi hoặc quá chậm | Thử lại một lần, rồi chuyển nhà cung cấp dự phòng nếu đã kiểm định |
| Vẫn lỗi | Nói thật là AI đang không trả lời được, giữ nguyên câu bạn gõ, mời học phần không cần AI |
| Trả lời được nhưng phần soát lỗi hỏng | Hiện câu trả lời, ghi "chưa soát được lỗi câu này" |
| Hết ngân sách | Báo đã hết hạn mức tháng, ngày nào mở lại |
| Không nghe ra lời | "Mình chưa nghe rõ", không đoán bừa |

Không có trường hợp nào trả lời bằng nội dung dựng sẵn mà giả như AI.

## An toàn và riêng tư

- Hỏi riêng từng mục trước lần dùng đầu: gửi chữ cho AI, gửi giọng nói cho AI, lưu ghi âm, góp ghi âm để kiểm định. Từ chối mục nào vẫn học được phần còn lại. Đây cũng là [yêu cầu của Apple](https://developer.apple.com/news/?id=ey6d8onl).
- Không gửi tên thật, email hay mã người dùng cho nhà cung cấp.
- OpenAI [mặc định không dùng dữ liệu API để huấn luyện](https://developers.openai.com/api/docs/guides/your-data), có thể giữ nhật ký chống lạm dụng tới 30 ngày. Điều này được ghi trong màn hình xin đồng ý.
- Nội dung người học gõ chỉ là dữ liệu: mô hình không được cấp công cụ nào, không đọc được cơ sở dữ liệu, kết quả luôn qua kiểm tra cấu trúc.
- Lọc nội dung không phù hợp ở cả hai chiều.
