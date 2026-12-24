-- Dữ liệu khởi tạo: bậc học, nguồn, mã lỗi, trần chi phí, khung khóa học và MỘT bài mẫu đủ chín phần.
-- Bài mẫu ở trạng thái "draft": chưa có âm thanh và chưa được giáo viên duyệt nên cơ sở dữ liệu không cho phát hành.
begin;
create function pg_temp.uid(text) returns uuid language sql immutable as $$ select md5($1)::uuid $$;   -- id cố định theo tên, nạp lại không đổi

insert into public.content_sources (code, name, license, url, attribution, share_alike, commercial_ok) values
  ('self',         'Tự biên soạn',                             'Bản quyền của dự án', null, null, false, true),
  ('hsk-2025',     'Đại cương kỳ thi HSK 2025 (danh mục từ, chữ)', 'Số liệu dẫn chiếu; danh sách qua gói mở MIT', 'https://www.chinesetest.cn', 'Trung tâm Hợp tác và Giao lưu Ngôn ngữ (Trung Quốc)', false, true),
  ('cc-cedict',    'CC-CEDICT',                                'CC BY-SA',            'https://cc-cedict.org/wiki/', 'CC-CEDICT', true, true),
  ('hanzi-writer', 'Hanzi Writer Data (Make Me a Hanzi)',       'Arphic Public License', 'https://github.com/chanind/hanzi-writer-data', 'Arphic Technology', false, true),
  ('tts',          'Giọng đọc máy tạo sẵn',                     'Theo điều khoản nhà cung cấp', null, null, false, true);

-- Số từ và số chữ đếm từ bộ dữ liệu của đại cương 2025. Đại cương gộp chữ viết tay của cấp 1 và 2.
insert into public.levels (id, code, name_vi, stage, word_new, word_total, char_read_total, char_write_total) values
  (0, 'nhap-mon', 'Nhập môn: Pinyin và phát âm', 'foundation', null, null, null, null),
  (1, 'hsk1', 'HSK 1', 'elementary', 300, 300, 246, 100),
  (2, 'hsk2', 'HSK 2', 'elementary', 200, 500, 371, 100),
  (3, 'hsk3', 'HSK 3', 'elementary', 500, 1000, 655, 250),
  (4, 'hsk4', 'HSK 4', 'intermediate', 1000, 2000, 1096, 400),
  (5, 'hsk5', 'HSK 5', 'intermediate', 1600, 3600, 1527, 550),
  (6, 'hsk6', 'HSK 6', 'intermediate', 1800, 5400, 1940, 700),
  (7, 'hsk7-9', 'HSK 7–9', 'advanced', 5600, 11000, 3088, 1200);

insert into public.error_types (code, skill, name_vi, advice_vi) values
  ('pron.initial',      'pronunciation', 'Sai âm đầu',                         'So lại từng cặp dễ lẫn: zh/z, ch/c, sh/s, j/zh, r/d.'),
  ('pron.final',        'pronunciation', 'Sai vần',                            'Chú ý ü, e, -n và -ng.'),
  ('pron.tone',         'pronunciation', 'Sai thanh điệu',                     'Người Việt hay lẫn thanh 1 với thanh 4: thanh 4 rơi nhanh và dứt.'),
  ('gram.word_order',   'grammar',       'Sai trật tự từ',                     'Thời gian và nơi chốn đứng trước động từ.'),
  ('gram.measure_word', 'grammar',       'Thiếu hoặc sai lượng từ',            'Số + lượng từ + danh từ.'),
  ('gram.particle',     'grammar',       'Dùng sai trợ từ 了, 的, 吗, 呢',        ''),
  ('gram.complement',   'grammar',       'Dùng sai bổ ngữ',                    ''),
  ('gram.negation',     'grammar',       'Lẫn 不 và 没',                        '没 cho việc chưa xảy ra và cho 有.'),
  ('gram.missing',      'grammar',       'Thiếu thành phần câu',               ''),
  ('vocab.wrong_word',  'vocabulary',    'Dùng từ chưa đúng nghĩa',            ''),
  ('vocab.false_friend','vocabulary',    'Nhầm vì từ Hán Việt giống mà khác nghĩa', ''),
  ('vocab.collocation', 'vocabulary',    'Kết hợp từ chưa tự nhiên',           ''),
  ('char.wrong',        'characters',    'Viết sai hoặc nhầm chữ',             '');

insert into public.feature_flags (key, enabled, value, note_vi) values
  ('ai_tutor',            false, '{}', 'Bật khi đạt cổng Mốc 5'),
  ('pronunciation_ref',   false, '{}', 'Điểm phát âm tham khảo, bật ở Mốc 6'),
  ('tone_scoring',        false, '{}', 'Chỉ bật khi có biên bản kiểm định trong speech_validations'),
  ('min_app_version',     true,  '{"ios": "1.0.0", "android": "1.0.0"}', 'Phiên bản cũ hơn phải cập nhật');

insert into private.ai_limits (plan, monthly_usd, daily_requests) values ('global', 10, null), ('personal', 10, 400);

insert into public.courses (id, code, title_vi, description_vi, status) values
  (pg_temp.uid('course:main'), 'main', 'Tiếng Trung từ số 0', 'Lộ trình chính từ Pinyin tới HSK 7–9', 'draft');
insert into public.modules (id, course_id, level_id, code, kind, title_vi, sort)
  select pg_temp.uid('module:' || code), pg_temp.uid('course:main'), id, code, case when id = 0 then 'pronunciation' else 'core' end, name_vi, id from public.levels;
insert into public.units (id, module_id, code, title_vi, theme_vi, sort) values
  (pg_temp.uid('unit:hsk1-u1'), pg_temp.uid('module:hsk1'), 'hsk1-u1', 'Làm quen', 'Chào hỏi, tên, quốc tịch', 1);

-- Chữ --------------------------------------------------------------------------------------------------
insert into public.characters (char, pinyin, han_viet, stroke_count, read_level, write_level, source_code) values
  ('你', '{nǐ}', '{nhĩ}', 7, 1, 1, 'hsk-2025'),        ('好', '{hǎo,hào}', '{hảo,hiếu}', 6, 1, 1, 'hsk-2025'),
  ('我', '{wǒ}', '{ngã}', 7, 1, 1, 'hsk-2025'),        ('叫', '{jiào}', '{khiếu}', 5, 1, 1, 'hsk-2025'),
  ('什', '{shén,shí}', '{thập}', 4, 1, 1, 'hsk-2025'),  ('么', '{me}', '{ma}', 3, 1, 1, 'hsk-2025'),
  ('名', '{míng}', '{danh}', 6, 1, 1, 'hsk-2025'),     ('字', '{zì}', '{tự}', 6, 1, 1, 'hsk-2025'),
  ('呢', '{ne,ní}', '{ni}', 8, 1, null, 'hsk-2025'),    ('认', '{rèn}', '{nhận}', 4, 1, null, 'hsk-2025'),
  ('识', '{shí,zhì}', '{thức,chí}', 7, 1, null, 'hsk-2025'), ('很', '{hěn}', '{hẫn}', 9, 1, 1, 'hsk-2025'),
  ('高', '{gāo}', '{cao}', 10, 1, null, 'hsk-2025'),    ('兴', '{xìng,xīng}', '{hứng,hưng}', 6, 1, null, 'hsk-2025'),
  ('再', '{zài}', '{tái}', 6, 1, null, 'hsk-2025'),     ('见', '{jiàn}', '{kiến}', 4, 1, null, 'hsk-2025'),
  ('也', '{yě}', '{dã}', 3, 1, 1, 'hsk-2025');

-- Từ ----------------------------------------------------------------------------------------------------
create temp table w (sort int, hanzi text, pinyin text, num text, no int, pos text[], hv text, vi text, plain text) on commit drop;
insert into w values
  (1,  '你好', 'nǐ hǎo',    'ni3 hao3',    147, '{}',        null,        'chào bạn, xin chào',               'chao ban, xin chao'),
  (2,  '你',   'nǐ',        'ni3',         146, '{đại từ}',  'nhĩ',       'bạn, anh, chị (ngôi thứ hai)',      'ban, anh, chi (ngoi thu hai)'),
  (3,  '叫',   'jiào',      'jiao4',       91,  '{động từ}', 'khiếu',     'gọi, tên là',                       'goi, ten la'),
  (4,  '什么', 'shénme',    'shen2 me5',   182, '{đại từ}',  null,        'cái gì, gì',                        'cai gi, gi'),
  (5,  '名字', 'míngzi',    'ming2 zi5',   130, '{danh từ}', 'danh tự',   'tên',                               'ten'),
  (6,  '我',   'wǒ',        'wo3',         221, '{đại từ}',  'ngã',       'tôi, mình',                         'toi, minh'),
  (7,  '呢',   'ne',        'ne5',         144, '{trợ từ}',  null,        'còn … thì sao? (hỏi ngược lại)',    'con … thi sao? (hoi nguoc lai)'),
  (8,  '认识', 'rènshi',    'ren4 shi5',   171, '{động từ}', 'nhận thức', 'quen, biết (ai đó)',                'quen, biet (ai do)'),
  (9,  '很',   'hěn',       'hen3',        79,  '{phó từ}',  null,        'rất',                               'rat'),
  (10, '高兴', 'gāoxìng',   'gao1 xing4',  57,  '{tính từ}', 'cao hứng',  'vui, vui mừng',                     'vui, vui mung'),
  (11, '也',   'yě',        'ye3',         253, '{phó từ}',  null,        'cũng',                              'cung'),
  (12, '再见', 'zàijiàn',   'zai4 jian4',  272, '{động từ}', 'tái kiến',  'tạm biệt, hẹn gặp lại',             'tam biet, hen gap lai');
insert into public.words (id, hanzi, pinyin, pinyin_num, pinyin_plain, level_id, syllabus_no, pos, han_viet, source_code)
  select pg_temp.uid('word:' || hanzi), hanzi, pinyin, num, regexp_replace(num, '[0-9 ]', '', 'g'), 1, no, pos, hv, 'hsk-2025' from w;
insert into public.words (id, hanzi, pinyin, pinyin_num, pinyin_plain, is_proper, source_code) values
  (pg_temp.uid('word:阿明'), '阿明', 'Ā Míng', 'a1 ming2', 'aming', true, 'self'), (pg_temp.uid('word:王丽'), '王丽', 'Wáng Lì', 'wang2 li4', 'wangli', true, 'self');
insert into public.word_senses (word_id, meaning_vi, meaning_plain) select pg_temp.uid('word:' || hanzi), vi, plain from w;
insert into public.word_senses (word_id, meaning_vi, meaning_plain) values
  (pg_temp.uid('word:阿明'), 'Minh (tên thân mật)', 'minh (ten than mat)'), (pg_temp.uid('word:王丽'), 'Vương Lệ (tên người)', 'vuong le (ten nguoi)');
insert into public.word_characters (word_id, position, char)
  select pg_temp.uid('word:' || hanzi), n, substr(hanzi, n, 1) from w, generate_series(1, char_length(hanzi)) n;

-- Câu và tách từ: "chữ|pinyin", dấu câu để trống pinyin -----------------------------------------------------
create temp table s (no int, zh text, pinyin text, vi text, cut text) on commit drop;
insert into s values
  (1, '你好！',                    'Nǐ hǎo!',                                   'Chào bạn!',                                '你好|nǐ hǎo ！|'),
  (2, '你叫什么名字？',              'Nǐ jiào shénme míngzi?',                    'Bạn tên là gì?',                           '你|nǐ 叫|jiào 什么|shénme 名字|míngzi ？|'),
  (3, '我叫阿明。你呢？',            'Wǒ jiào Ā Míng. Nǐ ne?',                    'Mình tên là Minh. Còn bạn?',               '我|wǒ 叫|jiào 阿明|Ā_Míng 。| 你|nǐ 呢|ne ？|'),
  (4, '我叫王丽。认识你很高兴。',      'Wǒ jiào Wáng Lì. Rènshi nǐ hěn gāoxìng.',  'Mình tên là Vương Lệ. Rất vui được quen bạn.', '我|wǒ 叫|jiào 王丽|Wáng_Lì 。| 认识|rènshi 你|nǐ 很|hěn 高兴|gāoxìng 。|'),
  (5, '认识你我也很高兴。',          'Rènshi nǐ wǒ yě hěn gāoxìng.',              'Mình cũng rất vui được quen bạn.',         '认识|rènshi 你|nǐ 我|wǒ 也|yě 很|hěn 高兴|gāoxìng 。|'),
  (6, '再见！',                    'Zàijiàn!',                                  'Tạm biệt!',                                '再见|zàijiàn ！|');
insert into public.sentences (id, zh, pinyin, vi, level_id, source_code) select pg_temp.uid('sentence:' || zh), zh, pinyin, vi, 1, 'self' from s;
insert into public.sentence_tokens (sentence_id, position, surface, pinyin, word_id)
  select pg_temp.uid('sentence:' || s.zh), t.n, split_part(t.x, '|', 1), nullif(replace(split_part(t.x, '|', 2), '_', ' '), ''), wd.id
  from s, regexp_split_to_table(s.cut, ' (?=[^ ]+\|)') with ordinality t(x, n) left join public.words wd on wd.hanzi = split_part(t.x, '|', 1);
insert into public.word_examples (word_id, sentence_id) select distinct word_id, sentence_id from public.sentence_tokens where word_id is not null;

-- Ngữ pháp ----------------------------------------------------------------------------------------------
insert into public.grammar_points (id, code, level_id, kind, title_vi, pattern, explanation_vi, contrast_vi, source_code) values
  (pg_temp.uid('grammar:tu-hoi'), 'hsk1-tu-de-hoi', 1, 'grammar', 'Từ để hỏi đứng nguyên chỗ', 'Chủ ngữ + động từ + 什么 + danh từ',
   'Đặt từ để hỏi vào đúng chỗ của câu trả lời, không đảo lên đầu câu và không thêm 吗.', 'Giống tiếng Việt: "Bạn tên là gì?", chữ "gì" cũng không đảo.', 'self'),
  (pg_temp.uid('grammar:ne'), 'hsk1-ne', 1, 'grammar', 'Hỏi ngược lại với 呢', 'Danh từ hoặc đại từ + 呢？',
   'Dùng 呢 để hỏi lại đúng câu vừa nói tới mà không phải nhắc lại cả câu.', 'Tương đương "còn … thì sao?".', 'self'),
  (pg_temp.uid('grammar:t3'), 'nhap-mon-bien-dieu-thanh-3', 0, 'phonology', 'Hai thanh 3 đi liền nhau', '3 + 3 → 2 + 3',
   'Khi hai thanh 3 đứng cạnh nhau, chữ trước đọc thành thanh 2: 你好 viết nǐ hǎo nhưng đọc ní hǎo.', 'Pinyin vẫn viết thanh gốc, chỉ cách đọc thay đổi.', 'self');
insert into public.grammar_examples (grammar_id, sentence_id) values
  (pg_temp.uid('grammar:tu-hoi'), pg_temp.uid('sentence:你叫什么名字？')), (pg_temp.uid('grammar:ne'), pg_temp.uid('sentence:我叫阿明。你呢？')), (pg_temp.uid('grammar:t3'), pg_temp.uid('sentence:你好！'));
insert into public.grammar_mistakes (id, grammar_id, wrong_zh, sentence_id, note_vi) values
  (pg_temp.uid('mistake:tu-hoi-1'), pg_temp.uid('grammar:tu-hoi'), '什么名字你叫？', pg_temp.uid('sentence:你叫什么名字？'), 'Không đưa 什么名字 lên đầu câu.');

-- Hội thoại, tình huống, đề viết ---------------------------------------------------------------------------
insert into public.passages (id, code, kind, level_id, title_zh, title_vi, topic, source_code) values
  (pg_temp.uid('passage:hsk1-01'), 'hsk1-01-hoi-thoai', 'dialogue', 1, '你叫什么名字？', 'Bạn tên là gì?', 'Làm quen', 'self');
insert into public.passage_lines (passage_id, position, speaker, sentence_id)
  select pg_temp.uid('passage:hsk1-01'), no, case when no % 2 = 1 then 'A' else 'B' end, pg_temp.uid('sentence:' || zh) from s;
insert into public.tutor_scenarios (id, code, level_id, title_vi, setting_vi, tutor_role_vi, learner_role_vi, opening_zh, goals_vi) values
  (pg_temp.uid('scenario:hsk1-lam-quen'), 'hsk1-lam-quen', 1, 'Làm quen bạn mới', 'Buổi đầu ở lớp học tiếng Trung', 'Bạn cùng lớp người Trung Quốc', 'Học viên mới', '你好！你叫什么名字？',
   '{"Nói tên của mình","Hỏi tên người kia bằng 呢","Nói rất vui được quen"}');
insert into public.writing_prompts (id, code, level_id, kind, prompt_vi, min_chars, max_chars, rubric) values
  (pg_temp.uid('writing:hsk1-gioi-thieu'), 'hsk1-gioi-thieu', 1, 'message', 'Viết tin nhắn chào một người bạn mới: chào, nói tên, hỏi tên bạn ấy.', 10, 60, '{"noi_dung": 40, "ngu_phap": 40, "chu_viet": 20}');

-- Bài học mẫu đủ chín phần ----------------------------------------------------------------------------------
insert into public.lessons (id, unit_id, code, title_vi, title_zh, summary_vi, minutes, sort) values
  (pg_temp.uid('lesson:hsk1-01'), pg_temp.uid('unit:hsk1-u1'), 'hsk1-01', 'Bạn tên là gì?', '你叫什么名字？', 'Chào hỏi, nói và hỏi tên.', 25, 1);
insert into public.lesson_objectives values
  (pg_temp.uid('lesson:hsk1-01'), 1, 'speaking',  'Tôi có thể chào, nói tên mình và hỏi tên người khác.'),
  (pg_temp.uid('lesson:hsk1-01'), 2, 'listening', 'Tôi nghe hiểu khi người khác hỏi tên và tạm biệt.');
insert into public.lesson_words (lesson_id, word_id, sort) select pg_temp.uid('lesson:hsk1-01'), pg_temp.uid('word:' || hanzi), sort from w;
insert into public.lesson_sentences (lesson_id, sentence_id, sort) select pg_temp.uid('lesson:hsk1-01'), pg_temp.uid('sentence:' || zh), no from s;
insert into public.lesson_grammar (lesson_id, grammar_id, sort) values
  (pg_temp.uid('lesson:hsk1-01'), pg_temp.uid('grammar:tu-hoi'), 1), (pg_temp.uid('lesson:hsk1-01'), pg_temp.uid('grammar:ne'), 2);
insert into public.lesson_passages (lesson_id, passage_id) values (pg_temp.uid('lesson:hsk1-01'), pg_temp.uid('passage:hsk1-01'));
insert into public.speaking_tasks (id, lesson_id, sort, kind, prompt_vi, sentence_id, passage_id, scenario_id) values
  (pg_temp.uid('task:hsk1-01-1'), pg_temp.uid('lesson:hsk1-01'), 1, 'repeat', 'Nghe rồi nói theo.', pg_temp.uid('sentence:你叫什么名字？'), null, null),
  (pg_temp.uid('task:hsk1-01-2'), pg_temp.uid('lesson:hsk1-01'), 2, 'role_play', 'Đóng vai B trong hội thoại.', null, pg_temp.uid('passage:hsk1-01'), null),
  (pg_temp.uid('task:hsk1-01-3'), pg_temp.uid('lesson:hsk1-01'), 3, 'answer', 'Làm quen với một bạn mới.', null, null, pg_temp.uid('scenario:hsk1-lam-quen'));
insert into public.lesson_review_items (id, lesson_id, sort, word_id, grammar_id) values
  (pg_temp.uid('review:hsk1-01-1'), pg_temp.uid('lesson:hsk1-01'), 1, pg_temp.uid('word:什么'), null),
  (pg_temp.uid('review:hsk1-01-2'), pg_temp.uid('lesson:hsk1-01'), 2, null, pg_temp.uid('grammar:ne'));

create temp table e (no int, skill public.skill, type public.exercise_type, prompt jsonb, answer jsonb, why text, target text) on commit drop;
insert into e values
  (1, 'vocabulary', 'choice',        '{"ask_vi": "名字 nghĩa là gì?", "options": ["tên", "họ", "tuổi", "nghề nghiệp"]}', '{"index": 0}', '名字 (danh tự) là tên.', '名字'),
  (2, 'listening',  'listen_choice', '{"audio_word": "高兴", "options": ["高兴", "认识", "再见", "名字"]}', '{"index": 0}', 'gāoxìng: vui.', '高兴'),
  (3, 'pronunciation', 'tone_choice', '{"zh": "叫", "options": [1, 2, 3, 4]}', '{"index": 3}', 'jiào, thanh 4: rơi nhanh và dứt.', '叫'),
  (4, 'grammar',    'order_words',   '{"vi": "Bạn tên là gì?", "tiles": ["名字", "你", "什么", "叫"]}', '{"zh": ["你叫什么名字"]}', 'Từ để hỏi đứng nguyên chỗ.', '什么'),
  (5, 'grammar',    'fill_blank',    '{"zh": "我叫阿明。你＿？", "options": ["呢", "吗", "也"]}', '{"index": 0}', 'Hỏi ngược lại dùng 呢.', '呢'),
  (6, 'vocabulary', 'type_pinyin',   '{"zh": "认识"}', '{"pinyin": ["ren4 shi5", "ren4 shi2"]}', 'rènshi, chữ 识 đọc nhẹ.', '认识'),
  (7, 'characters', 'handwrite',     '{"char": "你"}', '{"char": "你"}', '7 nét.', '你'),
  (8, 'listening',  'dictation',     '{"audio_sentence": "认识你很高兴。"}', '{"zh": ["认识你很高兴"]}', '', '高兴'),
  (9, 'vocabulary', 'choice',        '{"ask_vi": "Chọn câu tạm biệt.", "options": ["再见", "你好", "很高兴", "什么"]}', '{"index": 0}', '再见: hẹn gặp lại.', '再见'),
  (10, 'grammar',   'order_words',   '{"vi": "Mình cũng rất vui.", "tiles": ["很", "我", "高兴", "也"]}', '{"zh": ["我也很高兴"]}', '也 đứng trước 很.', '也'),
  (11, 'listening', 'listen_choice', '{"audio_sentence": "你叫什么名字？", "options": ["Bạn tên là gì?", "Bạn khỏe không?", "Tạm biệt!"]}', '{"index": 0}', '', '名字');
insert into public.exercises (id, code, lesson_id, level_id, skill, type, prompt, sort)
  select pg_temp.uid('exercise:hsk1-01-' || no), 'hsk1-01-' || lpad(no::text, 2, '0'), pg_temp.uid('lesson:hsk1-01'), 1, skill, type, prompt, no from e;
insert into public.exercise_keys (exercise_id, answer, explanation_vi) select pg_temp.uid('exercise:hsk1-01-' || no), answer, why from e;
insert into public.exercise_targets (exercise_id, word_id) select pg_temp.uid('exercise:hsk1-01-' || no), pg_temp.uid('word:' || target) from e;
-- Ba câu cuối là bài kiểm tra ngắn của bài học.
insert into public.assessments (id, code, kind, level_id, lesson_id, title_vi, pass_score) values
  (pg_temp.uid('assessment:hsk1-01'), 'hsk1-01-kiem-tra', 'lesson', 1, pg_temp.uid('lesson:hsk1-01'), 'Kiểm tra bài 1', 60);
insert into public.assessment_items (assessment_id, position, exercise_id) select pg_temp.uid('assessment:hsk1-01'), no - 8, pg_temp.uid('exercise:hsk1-01-' || no) from e where no >= 9;
commit;
