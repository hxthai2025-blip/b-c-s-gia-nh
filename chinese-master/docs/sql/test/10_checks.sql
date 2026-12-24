-- Kiểm tra những luật quan trọng. Dừng ngay ở lỗi đầu tiên.
\set QUIET on
\pset tuples_only on
create schema t;
grant usage on schema t to anon, authenticated;
create function t.uid(text) returns uuid language sql immutable as $$ select md5($1)::uuid $$;
create function t.ok(cond boolean, what text) returns void language plpgsql as $$ begin
  if cond is distinct from true then raise exception 'HỎNG: %', what; end if; raise notice 'đạt: %', what; end $$;
-- Chạy một câu lệnh và đòi nó phải lỗi với đúng nội dung mong đợi.
create function t.fails(cmd text, pattern text, what text) returns void language plpgsql as $$
declare msg text := null; more text; begin
  begin execute cmd; exception when others then get stacked diagnostics more = pg_exception_detail; msg := concat_ws(' · ', sqlerrm, more); end;
  if msg is null then raise exception 'HỎNG: % — câu lệnh đáng ra phải bị chặn', what; end if;
  if msg !~* pattern then raise exception 'HỎNG: % — lỗi khác dự kiến: %', what, msg; end if;
  raise notice 'đạt: %', what; end $$;
create function t.login(who text) returns void language sql as $$
  select set_config('request.jwt.claims', json_build_object('sub', t.uid(who), 'role', 'authenticated')::text, false) $$;
grant execute on all functions in schema t to anon, authenticated;
set client_min_messages = notice;

-- 1. Cấu trúc ------------------------------------------------------------------------------------------
select t.ok(not exists (select from pg_class c where c.relnamespace = 'public'::regnamespace and c.relkind = 'r' and not c.relrowsecurity), 'mọi bảng public đều bật RLS');
select t.ok(not exists (select from pg_class c where c.relnamespace = 'public'::regnamespace and c.relkind = 'r'
  and not exists (select from pg_policy p where p.polrelid = c.oid)), 'mọi bảng public đều có chính sách');
select t.ok((select array_agg(table_name::text) from information_schema.role_table_grants where grantee = 'anon' and table_schema in ('public', 'private')) = '{feature_flags}', 'khách chưa đăng nhập chỉ đọc được feature_flags');
select t.ok(not exists (select from information_schema.role_table_grants where grantee in ('anon', 'authenticated') and table_schema = 'private'), 'không ai ngoài máy chủ đọc được schema private');
select t.ok(not exists (select from pg_constraint k where k.contype = 'f' and k.connamespace in ('public'::regnamespace, 'private'::regnamespace)
  and not exists (select from pg_index i where i.indrelid = k.conrelid
    and (select array_agg(x order by x) from unnest((i.indkey::int2[])[0:cardinality(k.conkey) - 1]) x) = (select array_agg(x order by x) from unnest(k.conkey) x))), 'mọi khóa ngoại đều có chỉ mục');
select t.ok((select count(*) from pg_proc where pronamespace = 'public'::regnamespace and prokind = 'f' and has_function_privilege('authenticated', oid, 'execute')) = 3, 'người học chỉ gọi được 3 hàm: sync_push, sync_pull, search_words');
select t.ok(not exists (select from pg_proc where pronamespace in ('public'::regnamespace, 'private'::regnamespace) and prosecdef and (proconfig is null or not 'search_path=""' = any (proconfig))), 'mọi hàm security definer đều khóa search_path');

create function public.later() returns integer language sql as 'select 1'; create table public.later_table (id integer);
select t.ok(not has_function_privilege('anon', 'public.later()', 'execute') and not has_function_privilege('authenticated', 'public.later()', 'execute')
  and not has_table_privilege('authenticated', 'public.later_table', 'select'), 'bảng và hàm thêm sau này mặc định đóng');
drop function public.later(); drop table public.later_table;

-- 2. Đăng ký ---------------------------------------------------------------------------------------------
insert into auth.users (id, email, raw_user_meta_data) values (t.uid('an'), 'an@example.test', '{"display_name": "An"}'), (t.uid('binh'), 'binh@example.test', '{}'), (t.uid('co'), 'co@example.test', '{}');
select t.ok((select count(*) from public.profiles p, public.user_settings s, public.srs_params r, private.user_access a, private.sync_state y
  where p.id = s.user_id and p.id = r.user_id and p.id = a.user_id and p.id = y.user_id) = 3, 'đăng ký xong có đủ hồ sơ, cài đặt, quyền');
update private.user_access set roles = '{reviewer}' where user_id = t.uid('co');

-- 3. Cổng nội dung -----------------------------------------------------------------------------------------
select t.ok(private.lesson_gaps(t.uid('lesson:hsk1-01'), 'beta') = '{audio,unreleased_items}', 'bài mẫu chỉ còn thiếu âm thanh và khâu duyệt');
select t.fails($$update public.lessons set status = 'beta' where code = 'hsk1-01'$$, 'lesson_incomplete', 'không cho phát hành thử bài thiếu âm thanh');
set role authenticated; select t.login('an');
select t.ok((select count(*) from public.lessons) = 0 and (select count(*) from public.words) = 0 and (select count(*) from public.exercise_keys) = 0, 'người học không thấy bản nháp');
select t.fails($$insert into public.content_reviews (entity, entity_id, entity_version, reviewer_id, decision) values ('lesson', t.uid('lesson:hsk1-01'), 1, t.uid('an'), 'approved')$$, 'row-level security', 'người học không tự duyệt nội dung được');
select t.login('co');
select t.ok((select count(*) from public.lessons) = 1, 'người duyệt thấy bản nháp');
reset role;
-- Âm thanh giả chỉ dùng trong kiểm tra này.
insert into public.audio_assets (word_id, voice, origin, source_code, storage_path, sha256, duration_ms, bytes, is_ready)
  select id, 'test', 'tts', 'tts', 'test/w/' || id, repeat('a', 64), 500, 1000, true from public.words;
insert into public.audio_assets (sentence_id, voice, origin, source_code, storage_path, sha256, duration_ms, bytes, is_ready)
  select id, 'test', 'tts', 'tts', 'test/s/' || id, repeat('b', 64), 1500, 3000, true from public.sentences;
update public.words set status = 'beta'; update public.sentences set status = 'beta'; update public.grammar_points set status = 'beta'; update public.passages set status = 'beta';
update public.lessons set status = 'beta';
set role authenticated; select t.login('an');
select t.ok((select count(*) from public.lessons) = 0, 'kênh chính không thấy bản thử');
reset role; update private.user_access set channel = 'beta' where user_id = t.uid('an'); set role authenticated;
select t.ok((select count(*) from public.lessons) = 1 and (select count(*) from public.words) = 14 and (select count(*) from public.lesson_words) = 12, 'kênh thử thấy bản thử cùng bảng con');
reset role;
select t.fails($$update public.words set status = 'published'$$, 'content_review_required', 'chưa duyệt thì không phát hành chính thức');
select t.fails($$update public.words set pinyin = 'x' where hanzi = '你'$$, 'content_version_required', 'sửa nội dung đang phát hành phải tăng phiên bản');
set role authenticated; select t.login('co');
insert into public.content_reviews (entity, entity_id, entity_version, reviewer_id, decision)
  select 'word'::public.content_entity, id, version, t.uid('co'), 'approved' from public.words union all select 'sentence', id, version, t.uid('co'), 'approved' from public.sentences
  union all select 'grammar', id, version, t.uid('co'), 'approved' from public.grammar_points union all select 'passage', id, version, t.uid('co'), 'approved' from public.passages
  union all select 'lesson', id, version, t.uid('co'), 'approved' from public.lessons union all select 'assessment', id, version, t.uid('co'), 'approved' from public.assessments
  union all select 'scenario', id, version, t.uid('co'), 'approved' from public.tutor_scenarios union all select 'writing_prompt', id, version, t.uid('co'), 'approved' from public.writing_prompts;
reset role;
select t.fails($$update public.lessons set status = 'published'$$, 'unreleased_items', 'bài chính thức không được chứa từ còn ở bản thử');
update public.words set status = 'published'; update public.sentences set status = 'published'; update public.grammar_points set status = 'published'; update public.passages set status = 'published';
update public.assessments set status = 'published'; update public.tutor_scenarios set status = 'published'; update public.writing_prompts set status = 'published'; update public.lessons set status = 'published';
select t.fails($$update public.words set pinyin = 'x', version = 2 where hanzi = '你'$$, 'content_review_required', 'phiên bản mới phải được duyệt lại');
set role authenticated; select t.login('binh');
select t.ok((select count(*) from public.lessons) = 1 and (select count(*) from public.exercise_keys) = 11, 'đã duyệt thì mọi người học đều thấy, kèm đáp án luyện tập để chấm khi mất mạng');
select t.fails($$update public.words set hanzi = 'x'$$, 'permission denied', 'người học không sửa được nội dung');
reset role;

-- 4. Đề thi kín ---------------------------------------------------------------------------------------------
insert into public.assessments (id, code, kind, level_id, title_vi) values (t.uid('exam'), 'hsk1-thi-thu', 'mock', 1, 'Thi thử');
insert into public.content_reviews (entity, entity_id, entity_version, reviewer_id, decision) values ('assessment', t.uid('exam'), 1, t.uid('co'), 'approved');
update public.assessments set status = 'published' where id = t.uid('exam');
insert into public.exercises (id, code, level_id, skill, type, purpose, prompt) values (t.uid('q1'), 'thi-1', 1, 'reading', 'choice', 'assessment', '{}');
insert into public.exercise_keys values (t.uid('q1'), '{"index": 2}', '');
insert into public.assessment_items (assessment_id, position, exercise_id) values (t.uid('exam'), 1, t.uid('q1'));
set role authenticated; select t.login('binh');
select t.ok((select count(*) from public.assessments where kind = 'mock') = 1, 'thấy tên đề thi');
select t.ok(not exists (select from public.exercises where purpose = 'assessment') and not exists (select from public.exercise_keys where exercise_id = t.uid('q1'))
  and not exists (select from public.assessment_items where assessment_id = t.uid('exam')), 'không đọc được câu hỏi và đáp án đề thi');
reset role;

-- 5. Đồng bộ và ôn tập ------------------------------------------------------------------------------------------
set role authenticated; select t.login('an');
select t.ok((select count(*) from public.sync_push(
  jsonb_build_array(jsonb_build_object('id', t.uid('card1'), 'facet', 'recognition', 'word_id', t.uid('word:你'))),
  jsonb_build_array(jsonb_build_object('id', t.uid('r1'), 'card_id', t.uid('card1'), 'rating', 3, 'reviewed_at', now() - interval '2 days')))) = 1, 'đẩy thẻ và lượt ôn: báo 1 thẻ cần tính lại');
select count(*) from public.sync_push(
  jsonb_build_array(jsonb_build_object('id', t.uid('card1'), 'facet', 'recognition', 'word_id', t.uid('word:你'))),
  jsonb_build_array(jsonb_build_object('id', t.uid('r1'), 'card_id', t.uid('card1'), 'rating', 3, 'reviewed_at', now() - interval '2 days'))) \gset
select t.ok((select count(*) from public.srs_cards) = 1 and (select count(*) from public.srs_reviews) = 1 and (select sum(reviews) from public.daily_activity) = 1, 'gửi lại không tạo bản trùng, không đếm hai lần');
select count(*) from public.sync_push('[]', jsonb_build_array(jsonb_build_object('id', t.uid('r2'), 'card_id', t.uid('card1'), 'rating', 1, 'reviewed_at', now() + interval '9 days'))) \gset
select t.ok((select max(reviewed_at) <= now() from public.srs_reviews), 'đồng hồ máy chạy sai không đẩy lượt ôn vào tương lai');
select t.fails($$select public.srs_apply(t.uid('an'), '[]')$$, 'permission denied', 'người học không tự đặt lịch ôn được');
select t.fails($$update public.srs_cards set due = now() + interval '99 days'$$, 'permission denied', 'người học không sửa trực tiếp lịch ôn được');
update public.srs_cards set is_suspended = true;
select t.ok((select is_suspended from public.srs_cards), 'người học tạm dừng được thẻ');
reset role;
select t.ok(public.srs_apply(t.uid('an'), jsonb_build_array(jsonb_build_object('id', t.uid('card1'), 'due', now(), 'stability', 1, 'difficulty', 5, 'scheduled_days', 1, 'learning_steps', 0, 'reps', 1, 'lapses', 0, 'state', 1, 'last_review', now()))) = 0, 'từ chối lịch tính thiếu lượt ôn');
select t.ok(public.srs_apply(t.uid('an'), jsonb_build_array(jsonb_build_object('id', t.uid('card1'), 'due', now() + interval '3 days', 'stability', 3.1, 'difficulty', 5, 'scheduled_days', 3, 'learning_steps', 0, 'reps', 2, 'lapses', 0, 'state', 2, 'last_review', now()))) = 1, 'nhận lịch đã tính đủ lượt ôn');
set role authenticated;
select max(sync_version) as cur from public.sync_pull(0) \gset
select t.ok((select array_agg(distinct entity order by entity) from public.sync_pull(0)) = '{daily_activity,srs_cards,srs_params,user_settings}', 'kéo về đủ các bảng đã đổi');
select t.ok(not exists (select from public.sync_pull(:cur)), 'con trỏ mới nhất thì không còn gì để kéo');
update public.user_settings set theme = 'dark';
select t.ok((select count(*) = 1 and min(entity) = 'user_settings' and min(data ->> 'theme') = 'dark' from public.sync_pull(:cur)), 'chỉ kéo phần thay đổi sau con trỏ');
select t.fails($$update public.user_settings set sync_version = 0$$, 'permission denied', 'người học không sửa được số đồng bộ');

-- 6. Tiến độ bài học tính từ nhật ký, đến sai thứ tự vẫn đúng ------------------------------------------------------
select count(*) from public.sync_push(p_events => (select jsonb_agg(jsonb_build_object('id', t.uid('ev' || p), 'type', 'lesson_part_done',
  'payload', jsonb_build_object('lesson_id', t.uid('lesson:hsk1-01'), 'lesson_version', 1, 'part', p, 'score', case when p = 'assessment' then 66.67 end), 'occurred_at', now() - interval '1 hour'))
  from unnest(array['assessment', 'review', 'speaking', 'audio', 'exercises', 'grammar', 'examples', 'vocabulary']) p)) \gset
select t.ok((select cardinality(parts_done) = 8 and completed_at is null from public.lesson_progress), 'mới xong 8 phần thì bài chưa hoàn thành');
select count(*) from public.sync_push(p_events => jsonb_build_array(
  jsonb_build_object('id', t.uid('ev-objectives'), 'type', 'lesson_part_done', 'payload', jsonb_build_object('lesson_id', t.uid('lesson:hsk1-01'), 'lesson_version', 1, 'part', 'objectives'), 'occurred_at', now() - interval '2 hours'),
  jsonb_build_object('id', t.uid('ev-time'), 'type', 'study_time', 'payload', jsonb_build_object('seconds', 1500), 'occurred_at', now()),
  jsonb_build_object('id', t.uid('ev-lost'), 'type', 'lesson_part_done', 'payload', jsonb_build_object('lesson_id', t.uid('không-có'), 'part', 'audio'), 'occurred_at', now()))) \gset
select t.ok((select completed_at is not null and best_score = 66.67 from public.lesson_progress), 'đủ 9 phần thì bài hoàn thành, giữ điểm cao nhất');
select t.ok((select sum(lessons) = 1 and sum(seconds) = 1500 from public.daily_activity), 'thời gian học và số bài vào đúng ngày');
select t.fails($$insert into public.lesson_progress (user_id, lesson_id, lesson_version) values (t.uid('an'), t.uid('lesson:hsk1-01'), 1)$$, 'permission denied', 'người học không ghi thẳng tiến độ');
reset role;

-- 7. Ngân sách AI ------------------------------------------------------------------------------------------------
update private.ai_limits set monthly_usd = 0.05 where plan = 'personal';
select public.ai_reserve(t.uid('an'), 'tutor', 'openai', 'test', 0.03) as req \gset
select t.fails($$select public.ai_reserve(t.uid('an'), 'tutor', 'openai', 'test', 0.03)$$, 'ai_budget_exceeded', 'hết ngân sách thì chặn trước khi gọi AI');
select t.ok(public.ai_settle(:'req', 'done', 0.01, '{"input": 900}'), 'quyết toán theo chi phí thật');
select t.ok(not public.ai_settle(:'req', 'done', 0.01), 'quyết toán lần hai không trừ tiền thêm');
select t.ok((select reserved_usd = 0 and spent_usd = 0.01 from private.ai_usage where user_id = t.uid('an')) and (select spent_usd = 0.01 from private.ai_usage where user_id is null), 'sổ người dùng và sổ chung khớp nhau');
select public.ai_reserve(t.uid('an'), 'tutor', 'openai', 'test', 0.02) as req \gset
update private.ai_requests set created_at = now() - interval '1 hour' where id = :'req';
select public.ai_expire() as expired \gset
select t.ok(:expired = 1 and (select spent_usd = 0.03 and reserved_usd = 0 from private.ai_usage where user_id = t.uid('an')), 'lượt gọi bị đứt được ghi đủ số đã giữ');
select t.fails($$select public.ai_reserve(t.uid('an'), 'tutor', 'mock', 'test', 0.001)$$, 'provider', 'nhà cung cấp giả không ghi sổ được');
update private.ai_limits set daily_requests = 2 where plan = 'personal';
select t.fails($$select public.ai_reserve(t.uid('an'), 'tutor', 'openai', 'test', 0.001)$$, 'ai_daily_limit', 'giới hạn số lượt trong ngày');
set role authenticated;
select t.fails($$select public.ai_reserve(t.uid('an'), 'tutor', 'openai', 'test', 0.001)$$, 'permission denied', 'người học không tự gọi hàm ngân sách');
reset role;

-- 8. Giọng nói và luật thanh điệu -----------------------------------------------------------------------------------
insert into public.user_consents (id, user_id, purpose, granted, policy_version) values (t.uid('consent'), t.uid('an'), 'voice_storage', true, '1');
insert into public.speaking_attempts (id, user_id, kind, target_zh) values (t.uid('say'), t.uid('an'), 'repeat', '你好');
select t.fails($$insert into public.speech_recordings (attempt_id, user_id, consent_id, storage_path, mime, duration_ms, bytes, keep_until) values (t.uid('say'), t.uid('an'), t.uid('không-có'), t.uid('an') || '/a.m4a', 'audio/mp4', 900, 9000, now())$$, 'foreign key', 'chưa đồng ý thì không lưu ghi âm');
insert into public.speech_recordings (attempt_id, user_id, consent_id, storage_path, mime, duration_ms, bytes, keep_until) values (t.uid('say'), t.uid('an'), t.uid('consent'), t.uid('an') || '/a.m4a', 'audio/mp4', 900, 9000, now() + interval '30 days');
insert into public.speech_transcripts (attempt_id, user_id, engine, engine_version, text_zh, match_ratio) values (t.uid('say'), t.uid('an'), 'stt', '1', '你好', 1);
insert into public.pronunciation_assessments (id, attempt_id, user_id, engine, engine_version, overall) values (t.uid('pa'), t.uid('say'), t.uid('an'), 'vendor-x', '1', 80);
insert into public.pronunciation_syllables (assessment_id, user_id, position, char, pinyin_num, tone_heard) values (t.uid('pa'), t.uid('an'), 1, '你', 'ni3', 2);
select t.fails($$insert into public.pronunciation_assessments (attempt_id, user_id, engine, engine_version, tone_score) values (t.uid('say'), t.uid('an'), 'vendor-x', '1', 90)$$, 'tone_score_needs_validation', 'chưa kiểm định thì không ghi được điểm thanh điệu');
select t.fails($$insert into public.speech_validations (engine, engine_version, speakers, syllables, flagged, labelers, kappa, error_precision, error_recall, report_path, approved_by) values ('vendor-x', '1', 40, 4000, 400, 2, 0.75, 0.71, 0.5, 'x', 'x')$$, 'error_precision', 'kiểm định không đạt ngưỡng thì không vào sổ');
insert into public.speech_validations (id, engine, engine_version, speakers, syllables, flagged, labelers, kappa, error_precision, error_recall, report_path, approved_by) values (t.uid('val'), 'vendor-x', '1', 40, 4000, 400, 2, 0.75, 0.93, 0.5, 'x', 'x');
select t.fails($$insert into public.pronunciation_assessments (attempt_id, user_id, engine, engine_version, tone_score, validation_id) values (t.uid('say'), t.uid('an'), 'vendor-x', '2', 90, t.uid('val'))$$, 'foreign key', 'kiểm định bản 1 không dùng cho bản 2');
insert into public.pronunciation_assessments (attempt_id, user_id, engine, engine_version, tone_score, validation_id) values (t.uid('say'), t.uid('an'), 'vendor-x', '1', 90, t.uid('val'));
select t.ok(true, 'đủ kiểm định thì ghi được');
insert into storage.objects (bucket_id, name) values ('user-recordings', t.uid('an') || '/a.m4a');
select t.fails($$insert into public.audio_assets (word_id, syllable, voice, origin, source_code, storage_path, sha256, duration_ms, bytes) values (t.uid('word:你'), 'ni3', 'x', 'tts', 'tts', 'zz', repeat('c', 64), 1, 1)$$, 'check', 'một tệp âm thanh chỉ thuộc một đối tượng');

-- 9. Người này không thấy dữ liệu người kia: thử với mọi bảng có user_id ---------------------------------------------------
insert into public.user_devices (user_id, id, platform, app_version) values (t.uid('an'), t.uid('dev'), 'ios', '1.0.0');
insert into public.learning_goals (user_id, purpose, target_level_id, minutes_per_day) values (t.uid('an'), 'communication', 4, 25);
insert into public.enrollments (user_id, course_id) values (t.uid('an'), t.uid('course:main'));
insert into public.saved_words (user_id, word_id) values (t.uid('an'), t.uid('word:你'));
insert into public.learning_events (id, user_id, type, payload, occurred_at) values (t.uid('ev-p'), t.uid('an'), 'passage_done', jsonb_build_object('passage_id', t.uid('passage:hsk1-01'), 'mode', 'listen', 'score', 80), now());
insert into public.exercise_attempts (id, user_id, exercise_id, response, is_correct, attempted_at) values (t.uid('at'), t.uid('an'), t.uid('exercise:hsk1-01-1'), '{"index": 0}', true, now());
insert into public.skill_mastery (user_id, skill, level_id, score, evidence) values (t.uid('an'), 'listening', 1, 70, 12);
insert into public.assessment_attempts (id, user_id, assessment_id, assessment_version) values (t.uid('try'), t.uid('an'), t.uid('exam'), 1);
insert into public.assessment_answers (attempt_id, exercise_id, response) values (t.uid('try'), t.uid('q1'), '{"index": 1}');
insert into public.writing_submissions (id, user_id, body_zh) values (t.uid('wr'), t.uid('an'), '你好');
insert into public.tutor_sessions (id, user_id, mode, level_id) values (t.uid('ses'), t.uid('an'), 'text', 1);
insert into public.tutor_turns (id, session_id, user_id, position, role, text_zh) values (t.uid('turn'), t.uid('ses'), t.uid('an'), 1, 'learner', '你好');
insert into public.ai_feedback (id, user_id, turn_id, schema_version, result, request_id) values (t.uid('fb'), t.uid('an'), t.uid('turn'), 1, '{}', :'req');
insert into public.learner_errors (user_id, error_type, source, feedback_id, wrong_zh, correct_zh) values (t.uid('an'), 'gram.word_order', 'tutor', t.uid('fb'), 'x', 'y');
insert into public.learner_memory (user_id, kind, content_vi) values (t.uid('an'), 'interest', 'Thích nấu ăn');
insert into public.generated_exercises (user_id, type, prompt, answer, explanation_vi, reason_vi) values (t.uid('an'), 'choice', '{}', '{}', '', '');
create temp table own (tab text, col text, n bigint);
do $$ declare r record; begin
  for r in select c.table_name as tab from information_schema.columns c join pg_tables p on p.tablename = c.table_name and p.schemaname = 'public' where c.table_schema = 'public' and c.column_name = 'user_id' loop
    execute format('insert into own select %L, ''user_id'', count(*) from public.%I where user_id = t.uid(''an'')', r.tab, r.tab);
  end loop; end $$;
select t.ok((select count(*) from own) = 28 and not exists (select from own where n = 0), 'có dữ liệu thử ở cả 28 bảng của người học');
grant select on own to authenticated;
set role authenticated; select t.login('binh');
do $$ declare r record; n bigint; begin
  for r in select tab from own loop
    execute format('select count(*) from public.%I where user_id <> t.uid(''binh'')', r.tab) into n;
    if n > 0 then raise exception 'HỎNG: lộ % hàng ở %', n, r.tab; end if;
  end loop; raise notice 'đạt: người khác không đọc được hàng nào ở cả 28 bảng'; end $$;
select t.ok((select count(*) from public.assessment_answers) = 0 and (select count(*) from public.profiles) = 1 and (select count(*) from storage.objects) = 0, 'không thấy bài thi, hồ sơ, tệp ghi âm của người khác');
select t.fails($$insert into public.saved_words (user_id, word_id) values (t.uid('an'), t.uid('word:我'))$$, 'row-level security', 'không ghi hộ người khác được');
select t.fails($$insert into public.srs_reviews (id, user_id, card_id, rating, reviewed_at) values (t.uid('hack'), t.uid('binh'), t.uid('card1'), 3, now())$$, 'foreign key', 'không ôn được thẻ của người khác');
with u as (update public.learning_goals set minutes_per_day = 5 returning 1), d as (delete from public.learner_memory returning 1) select t.ok((select count(*) from u) = 0 and (select count(*) from d) = 0, 'sửa, xóa dữ liệu người khác không có tác dụng');
select t.login('an');
update public.ai_feedback set rating = -1, rating_note = 'AI sửa sai câu này';
select t.fails($$update public.ai_feedback set result = '{"x": 1}'$$, 'permission denied', 'chỉ được đánh giá nhận xét, không sửa nội dung');
select t.ok((select count(*) from storage.objects) = 1, 'nghe lại được ghi âm của mình');
reset role; set role anon; select set_config('request.jwt.claims', '', false);
select t.fails($$select * from public.words$$, 'permission denied', 'chưa đăng nhập thì không đọc được gì');
reset role;

-- 10. Tra từ --------------------------------------------------------------------------------------------------------
set role authenticated; select t.login('binh');
select t.ok((select hanzi from public.search_words('nihao') limit 1) = '你好' and (select hanzi from public.search_words('ni hao') limit 1) = '你好', 'tra bằng pinyin không dấu');
select t.ok((select hanzi from public.search_words('tam biet') limit 1) = '再见' and (select hanzi from public.search_words('高兴') limit 1) = '高兴', 'tra bằng nghĩa tiếng Việt và chữ Hán');
select t.ok((select count(*) from public.search_words('%')) = 0 and (select count(*) from public.search_words('')) = 0, 'ký tự đặc biệt không quét cả từ điển');
reset role;

-- 11. Xóa tài khoản ------------------------------------------------------------------------------------------------------
delete from auth.users where id = t.uid('an');
create temp table left_over (n bigint);
do $$ declare r record; n bigint; begin
  for r in select tab from own loop execute format('select count(*) from public.%I where user_id = t.uid(''an'')', r.tab) into n; insert into left_over values (n); end loop; end $$;
select t.ok((select sum(n) from left_over) = 0 and not exists (select from private.ai_usage where user_id = t.uid('an')), 'xóa tài khoản là sạch cả 28 bảng');
select t.ok((select count(*) = 2 and bool_and(user_id is null) from private.ai_requests) and (select spent_usd = 0.03 from private.ai_usage where user_id is null), 'sổ chi phí còn nguyên nhưng không còn gắn với người');
