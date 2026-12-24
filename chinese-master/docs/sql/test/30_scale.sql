-- Đo tốc độ với cỡ dữ liệu thật: 11.000 từ, 20 người học, mỗi người 5.000 thẻ và 20.000 lượt ôn. Chạy sau run.sh.
\set QUIET on
set client_min_messages = warning;
alter table public.words disable trigger user;
insert into public.words (hanzi, pinyin, pinyin_num, pinyin_plain, level_id, syllabus_no, source_code, status)
  select chr(19968 + n % 6000) || chr(26000 + n / 6000 + n % 13 * 100), 'x', 'a1', translate(substr(md5(n::text), 1, 6), '0123456789', 'ghijklmnop'), 1 + n % 7, 10000 + n, 'hsk-2025', 'published'
  from generate_series(1, 11000) n on conflict do nothing;
alter table public.words enable trigger user;
insert into public.word_senses (word_id, sort, meaning_vi, meaning_plain) select id, 9, 'nghĩa ' || syllabus_no, 'nghia ' || syllabus_no from public.words where syllabus_no >= 10000;
insert into auth.users (id, email) select md5('u' || n)::uuid, 'u' || n || '@example.test' from generate_series(1, 20) n;
insert into public.srs_cards (user_id, id, facet, word_id, due, reps, state)
  select u.id, gen_random_uuid(), 'recognition', w.id, now() + (random() * 60 - 3) * interval '1 day', 4, 2
  from auth.users u, (select id from public.words where syllabus_no >= 10000 order by syllabus_no limit 5000) w where u.email like 'u%@example.test';
alter table public.srs_reviews disable trigger user;
insert into public.srs_reviews (id, user_id, card_id, rating, reviewed_at)
  select gen_random_uuid(), user_id, id, 3, now() - n * interval '9 days' from public.srs_cards, generate_series(1, 4) n where reps = 4;
alter table public.srs_reviews enable trigger user;
analyze;
select set_config('request.jwt.claims', json_build_object('sub', md5('u7')::uuid)::text, false) \gset x_
select jsonb_agg(jsonb_build_object('id', gen_random_uuid(), 'card_id', id, 'rating', 3, 'reviewed_at', now())) as batch from (select id from public.srs_cards where user_id = md5('u7')::uuid limit 200) c \gset
set role authenticated;
\pset tuples_only on
\pset format unaligned
\timing on
\echo '— 50 thẻ đến hạn:'
select count(*) from (select * from public.srs_cards where due <= now() and not is_suspended order by due limit 50) q;
\echo '— kéo 500 thay đổi đầu tiên:'
select count(*) from public.sync_pull(0, 500);
\echo '— đẩy 200 lượt ôn:'
select count(*) from public.sync_push(p_reviews => :'batch'::jsonb);
\echo '— tra pinyin:'
select count(*) from public.search_words('ab');
\echo '— tra nghĩa tiếng Việt:'
select count(*) from public.search_words('nghia 123');
\echo '— tra một chữ Hán:'
select count(*) from public.search_words('你');
