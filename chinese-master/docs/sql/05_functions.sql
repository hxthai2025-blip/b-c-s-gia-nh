-- 05 · Hàm và trigger: những luật phải đúng dù mã ứng dụng có lỗi.

-- Tài khoản mới ------------------------------------------------------------------------------------
create function private.handle_new_user() returns trigger
language plpgsql security definer set search_path = '' as $$
begin
  insert into public.profiles (id, display_name)
    values (new.id, left(coalesce(new.raw_user_meta_data ->> 'display_name', ''), 80));
  insert into private.user_access (user_id) values (new.id);
  insert into private.sync_state (user_id) values (new.id);
  insert into public.user_settings (user_id) values (new.id);
  insert into public.srs_params (user_id) values (new.id);
  return new;
end $$;
create trigger on_auth_user_created after insert on auth.users
  for each row execute function private.handle_new_user();

create function private.my_channel() returns text
language sql stable security definer set search_path = '' as $$
  select channel from private.user_access where user_id = auth.uid()
$$;
create function private.is_staff() returns boolean
language sql stable security definer set search_path = '' as $$
  select coalesce((select cardinality(roles) > 0 from private.user_access where user_id = auth.uid()), false)
$$;

-- Đồng bộ: mỗi lần ghi nhận số thứ tự kế tiếp của người đó. Hàng đếm bị khóa tới khi commit,
-- nên máy kéo dữ liệu không bao giờ thấy số lớn trước số nhỏ. ------------------------------------------
create function private.stamp_sync() returns trigger
language plpgsql security definer set search_path = '' as $$
begin
  update private.sync_state set version = version + 1 where user_id = new.user_id returning version into new.sync_version;
  new.updated_at := now();
  return new;
end $$;
do $$ declare t text; begin
  foreach t in array array['user_settings', 'learning_goals', 'enrollments', 'lesson_progress', 'passage_progress', 'saved_words',
                           'srs_cards', 'srs_params', 'daily_activity', 'skill_mastery', 'generated_exercises'] loop
    execute format('create trigger stamp_sync before insert or update on public.%I for each row execute function private.stamp_sync()', t);
  end loop;
end $$;

-- Cổng nội dung -------------------------------------------------------------------------------------
-- Những gì một bài học còn thiếu so với chín phần bắt buộc. Mảng rỗng = đủ.
create function private.lesson_gaps(p_lesson uuid, p_status public.content_status) returns text[]
language sql stable set search_path = '' as $$
  with ok as (select case when p_status = 'published' then array['published'] else array['beta', 'published'] end::public.content_status[] as st),
  sents as (
    select sentence_id from public.lesson_sentences where lesson_id = p_lesson
    union select l.sentence_id from public.lesson_passages p join public.passage_lines l using (passage_id) where p.lesson_id = p_lesson
  ),
  drills as (
    select id from public.exercises where lesson_id = p_lesson and purpose = 'practice'
    union select i.exercise_id from public.assessments a join public.assessment_items i on i.assessment_id = a.id where a.lesson_id = p_lesson
  )
  select coalesce(array_agg(gap order by gap), '{}') from (
    select 'objectives' where not exists (select from public.lesson_objectives where lesson_id = p_lesson)
    union all select 'vocabulary' where not exists (select from public.lesson_words where lesson_id = p_lesson)
    union all select 'examples'   where not exists (select from public.lesson_sentences where lesson_id = p_lesson)
    union all select 'grammar'    where not exists (select from public.lesson_grammar where lesson_id = p_lesson)
    union all select 'exercises'  where (select count(*) from public.exercises e where e.lesson_id = p_lesson and e.purpose = 'practice'
      and not exists (select from public.assessment_items i where i.exercise_id = e.id)) < 6
    union all select 'speaking'   where not exists (select from public.speaking_tasks where lesson_id = p_lesson)
    union all select 'review'     where not exists (select from public.lesson_review_items where lesson_id = p_lesson)
    union all select 'assessment' where not exists (select from public.assessments a join public.assessment_items i on i.assessment_id = a.id where a.lesson_id = p_lesson)
    union all select 'answer_keys' where exists (select from drills d where not exists (select from public.exercise_keys k where k.exercise_id = d.id))
    union all select 'audio' where
      exists (select from public.lesson_words w where w.lesson_id = p_lesson
              and not exists (select from public.audio_assets a where a.word_id = w.word_id and a.is_ready))
      or exists (select from sents s where not exists (select from public.audio_assets a where a.sentence_id = s.sentence_id and a.is_ready))
    union all select 'unreleased_items' where
      exists (select from public.lesson_words x join public.words w on w.id = x.word_id, ok where x.lesson_id = p_lesson and w.status <> all (ok.st))
      or exists (select from sents x join public.sentences s on s.id = x.sentence_id, ok where s.status <> all (ok.st))
      or exists (select from public.lesson_grammar x join public.grammar_points g on g.id = x.grammar_id, ok where x.lesson_id = p_lesson and g.status <> all (ok.st))
      or exists (select from public.lesson_passages x join public.passages p on p.id = x.passage_id, ok where x.lesson_id = p_lesson and p.status <> all (ok.st))
  ) g(gap)
$$;

-- Chỉ "published" khi có người duyệt đúng phiên bản đó; sửa nội dung đang phát hành thì phải tăng phiên bản.
create function private.guard_release() returns trigger
language plpgsql security definer set search_path = '' as $$
declare
  meta constant text[] := array['status', 'version', 'updated_at', 'published_at'];
  gaps text[];
begin
  new.updated_at := now();
  if tg_op = 'UPDATE' then
    if new.version = old.version and old.status in ('beta', 'published')
       and (to_jsonb(new) - meta) is distinct from (to_jsonb(old) - meta) then
      raise exception 'content_version_required' using detail = format('%s %s', tg_argv[0], new.id);
    end if;
    if new.version = old.version and new.status = old.status then return new; end if;
  end if;
  if new.status = 'published' and coalesce((
       select r.decision from public.content_reviews r
       where r.entity = tg_argv[0]::public.content_entity and r.entity_id = new.id and r.entity_version = new.version
       order by r.created_at desc limit 1), '') <> 'approved' then
    raise exception 'content_review_required' using detail = format('%s %s v%s', tg_argv[0], new.id, new.version);
  end if;
  if tg_argv[0] = 'lesson' and new.status in ('beta', 'published') then
    gaps := private.lesson_gaps(new.id, new.status);
    if gaps <> '{}' then raise exception 'lesson_incomplete' using detail = array_to_string(gaps, ', '); end if;
  end if;
  return new;
end $$;
do $$ declare r record; begin
  for r in select * from (values ('words', 'word'), ('sentences', 'sentence'), ('grammar_points', 'grammar'), ('passages', 'passage'),
      ('lessons', 'lesson'), ('assessments', 'assessment'), ('tutor_scenarios', 'scenario'), ('writing_prompts', 'writing_prompt')) v(tab, kind) loop
    execute format('create trigger guard_release before insert or update on public.%I for each row execute function private.guard_release(%L)', r.tab, r.kind);
  end loop;
end $$;

-- Tính tiến độ từ nhật ký. Nhật ký trùng id bị bỏ qua trước khi tới đây, nên gửi lại bao nhiêu lần cũng vậy. --
create function private.local_day(p_user uuid, p_at timestamptz) returns date
language sql stable set search_path = '' as $$
  select (p_at at time zone timezone)::date from public.profiles where id = p_user
$$;

create function private.on_events() returns trigger
language plpgsql security definer set search_path = '' as $$
begin
  insert into public.lesson_progress as p (user_id, lesson_id, lesson_version, parts_done, best_score, started_at)
  select n.user_id, l.id, coalesce(max((n.payload ->> 'lesson_version')::integer), l.version),
         array_agg(distinct (n.payload ->> 'part')::public.lesson_part), max((n.payload ->> 'score')::numeric), min(n.occurred_at)
  from new_rows n join public.lessons l on l.id = (n.payload ->> 'lesson_id')::uuid
  where n.type = 'lesson_part_done' group by n.user_id, l.id, l.version
  on conflict (user_id, lesson_id) do update set
    lesson_version = greatest(p.lesson_version, excluded.lesson_version),
    parts_done = (select array_agg(distinct x order by x) from unnest(p.parts_done || excluded.parts_done) x),
    best_score = greatest(p.best_score, excluded.best_score),
    started_at = least(p.started_at, excluded.started_at);

  with done as (
    update public.lesson_progress p set completed_at = n.at
    from public.lessons l, (select user_id, (payload ->> 'lesson_id')::uuid as lesson_id, max(occurred_at) as at
                            from new_rows where type = 'lesson_part_done' group by 1, 2) n
    where p.user_id = n.user_id and p.lesson_id = n.lesson_id and l.id = p.lesson_id
      and p.completed_at is null and p.parts_done @> l.step_order
    returning p.user_id, p.completed_at
  )
  insert into public.daily_activity as d (user_id, day, lessons)
  select user_id, private.local_day(user_id, completed_at), count(*) from done group by 1, 2
  on conflict (user_id, day) do update set lessons = d.lessons + excluded.lessons;

  insert into public.passage_progress as p (user_id, passage_id, mode, times, best_score)
  select n.user_id, s.id, n.payload ->> 'mode', count(*), max((n.payload ->> 'score')::numeric)
  from new_rows n join public.passages s on s.id = (n.payload ->> 'passage_id')::uuid
  where n.type = 'passage_done' group by 1, 2, 3
  on conflict (user_id, passage_id, mode) do update set
    times = p.times + excluded.times, best_score = greatest(p.best_score, excluded.best_score);

  insert into public.daily_activity as d (user_id, day, seconds)
  select user_id, private.local_day(user_id, occurred_at), sum(least(greatest((payload ->> 'seconds')::integer, 0), 3600))
  from new_rows where type = 'study_time' group by 1, 2
  on conflict (user_id, day) do update set seconds = least(d.seconds + excluded.seconds, 86400);
  return null;
end $$;
create trigger on_events after insert on public.learning_events
  referencing new table as new_rows for each statement execute function private.on_events();

create function private.count_activity() returns trigger
language plpgsql security definer set search_path = '' as $$
begin
  if tg_table_name = 'srs_reviews' then
    insert into public.daily_activity as d (user_id, day, reviews)
    select user_id, private.local_day(user_id, reviewed_at), count(*) from new_rows group by 1, 2
    on conflict (user_id, day) do update set reviews = d.reviews + excluded.reviews;
  else
    insert into public.daily_activity as d (user_id, day, exercises)
    select user_id, private.local_day(user_id, attempted_at), count(*) from new_rows group by 1, 2
    on conflict (user_id, day) do update set exercises = d.exercises + excluded.exercises;
  end if;
  return null;
end $$;
create trigger count_activity after insert on public.srs_reviews
  referencing new table as new_rows for each statement execute function private.count_activity();
create trigger count_activity after insert on public.exercise_attempts
  referencing new table as new_rows for each statement execute function private.count_activity();

-- Đẩy lên: chạy bằng quyền của chính người học (RLS vẫn áp dụng). Trả về các thẻ cần tính lại lịch ôn.
create function public.sync_push(p_cards jsonb default '[]', p_reviews jsonb default '[]', p_attempts jsonb default '[]', p_events jsonb default '[]')
returns setof uuid language plpgsql security invoker set search_path = '' as $$
declare uid uuid := auth.uid();
begin
  if uid is null then raise exception 'not_authenticated' using errcode = '28000'; end if;
  insert into public.srs_cards (user_id, id, facet, word_id, char, grammar_id)
    select uid, x.id, x.facet, x.word_id, x.char, x.grammar_id
    from jsonb_to_recordset(p_cards) x(id uuid, facet text, word_id uuid, char text, grammar_id uuid)
    on conflict do nothing;
  insert into public.srs_reviews (id, user_id, card_id, rating, reviewed_at, duration_ms)
    select x.id, uid, x.card_id, x.rating, least(x.reviewed_at, now()), x.duration_ms
    from jsonb_to_recordset(p_reviews) x(id uuid, card_id uuid, rating smallint, reviewed_at timestamptz, duration_ms integer)
    on conflict (id) do nothing;
  insert into public.exercise_attempts (id, user_id, exercise_id, response, is_correct, duration_ms, attempted_at)
    select x.id, uid, x.exercise_id, x.response, x.is_correct, x.duration_ms, least(x.attempted_at, now())
    from jsonb_to_recordset(p_attempts) x(id uuid, exercise_id uuid, response jsonb, is_correct boolean, duration_ms integer, attempted_at timestamptz)
    on conflict (id) do nothing;
  insert into public.learning_events (id, user_id, type, payload, occurred_at, device_id)
    select x.id, uid, x.type, x.payload, least(x.occurred_at, now()), x.device_id
    from jsonb_to_recordset(p_events) x(id uuid, type text, payload jsonb, occurred_at timestamptz, device_id uuid)
    on conflict (id) do nothing;
  return query
    select c.id from public.srs_cards c
    where c.user_id = uid and c.id in (select x.card_id from jsonb_to_recordset(p_reviews) x(card_id uuid))
      and c.reps <> (select count(*) from public.srs_reviews r where r.user_id = uid and r.card_id = c.id);
end $$;

-- Máy chủ ghi lịch ôn mới. Chỉ nhận khi đã tính đủ mọi lượt ôn hiện có, nên hai máy đẩy cùng lúc không đè nhau.
create function public.srs_apply(p_user uuid, p_cards jsonb) returns integer
language sql security definer set search_path = '' as $$
  with x as (
    select * from jsonb_to_recordset(p_cards) t(id uuid, due timestamptz, stability double precision, difficulty double precision,
      scheduled_days integer, learning_steps smallint, reps integer, lapses integer, state smallint, last_review timestamptz)
  ), u as (
    update public.srs_cards c set due = x.due, stability = x.stability, difficulty = x.difficulty, scheduled_days = x.scheduled_days,
      learning_steps = x.learning_steps, reps = x.reps, lapses = x.lapses, state = x.state, last_review = x.last_review
    from x where c.user_id = p_user and c.id = x.id and x.reps >= c.reps
      and x.reps = (select count(*) from public.srs_reviews r where r.user_id = p_user and r.card_id = c.id)
    returning 1
  ) select count(*)::integer from u
$$;

-- Kéo về: mọi thứ thay đổi sau con trỏ, theo đúng thứ tự.
create function public.sync_pull(p_cursor bigint default 0, p_limit integer default 500)
returns table (entity text, sync_version bigint, data jsonb)
language plpgsql stable security invoker set search_path = '' as $$
declare t text; q text := '';
begin
  foreach t in array array['user_settings', 'learning_goals', 'enrollments', 'lesson_progress', 'passage_progress', 'saved_words',
                           'srs_cards', 'srs_params', 'daily_activity', 'skill_mastery', 'generated_exercises'] loop
    q := q || case when q = '' then '' else ' union all ' end || format(
      '(select %L::text as entity, x.sync_version, to_jsonb(x) - ''user_id'' as data from public.%I x where x.user_id = $1 and x.sync_version > $2 order by x.sync_version limit $3)', t, t);
  end loop;
  return query execute 'select * from (' || q || ') u order by u.sync_version limit $3'
    using auth.uid(), p_cursor, least(greatest(p_limit, 1), 1000);
end $$;

-- Tra từ điển. `q` đã được mã ứng dụng đưa về chữ thường, bỏ dấu (trừ chữ Hán).
create function public.search_words(q text, p_limit integer default 30)
returns table (id uuid, hanzi text, pinyin text, han_viet text, level_id smallint, meaning_vi text)
language sql stable security invoker set search_path = '' as $$
  with k as (select translate(lower(btrim(q)), '%_\', '') as s), p as (select replace(s, ' ', '') as s from k),
  hit as (
    select w.id, case when w.hanzi = p.s then 0 when w.hanzi like p.s || '%' then 1 else 3 end as rank
      from public.words w, p where p.s <> '' and w.hanzi like '%' || p.s || '%'
    union all select w.id, case when w.pinyin_plain = p.s then 0 else 2 end
      from public.words w, p where p.s <> '' and w.pinyin_plain like p.s || '%'
    union all select m.word_id, case when m.meaning_plain = k.s then 0 else 2 end
      from public.word_senses m, k where k.s <> '' and m.meaning_plain like '%' || k.s || '%'
  ), best as (select hit.id, min(rank) as rank from hit group by hit.id)
  select w.id, w.hanzi, w.pinyin, w.han_viet, w.level_id,
         (select string_agg(m.meaning_vi, '; ' order by m.sort) from public.word_senses m where m.word_id = w.id)
  from best join public.words w on w.id = best.id
  order by best.rank, w.level_id nulls last, char_length(w.hanzi), w.syllabus_no
  limit least(greatest(p_limit, 1), 100)
$$;

-- Ngân sách AI: giữ tiền trước khi gọi, quyết toán sau khi gọi. ------------------------------------------
create function public.ai_reserve(p_user uuid, p_feature text, p_provider text, p_model text, p_estimate numeric) returns uuid
language plpgsql security definer set search_path = '' as $$
declare
  m date := date_trunc('month', now() at time zone 'Asia/Ho_Chi_Minh')::date;
  who uuid; lim private.ai_limits; new_id uuid;
begin
  foreach who in array array[null, p_user]::uuid[] loop        -- khóa trần chung rồi tới trần riêng, luôn cùng thứ tự
    select l.* into lim from private.ai_limits l
      where l.plan = case when who is null then 'global' else (select a.plan from private.user_access a where a.user_id = p_user) end;
    if lim.plan is null then raise exception 'ai_limit_missing'; end if;
    insert into private.ai_usage (month, user_id) values (m, who) on conflict do nothing;
    update private.ai_usage u set reserved_usd = u.reserved_usd + p_estimate
      where u.month = m and u.user_id is not distinct from who and u.spent_usd + u.reserved_usd + p_estimate <= lim.monthly_usd;
    if not found then
      raise exception 'ai_budget_exceeded' using detail = case when who is null then 'global' else 'user' end;
    end if;
  end loop;
  if (select count(*) from private.ai_requests r where r.user_id = p_user
        and r.created_at >= date_trunc('day', now() at time zone 'Asia/Ho_Chi_Minh') at time zone 'Asia/Ho_Chi_Minh') >= lim.daily_requests then
    raise exception 'ai_daily_limit';
  end if;
  insert into private.ai_requests (user_id, feature, provider, model, month, reserved_usd)
    values (p_user, p_feature, p_provider, p_model, m, p_estimate) returning id into new_id;
  return new_id;
end $$;

create function public.ai_settle(p_request uuid, p_status text, p_cost numeric, p_usage jsonb default '{}', p_latency_ms integer default null, p_error text default null)
returns boolean language plpgsql security definer set search_path = '' as $$
declare r private.ai_requests;
begin
  update private.ai_requests set status = p_status, cost_usd = p_cost, usage = p_usage, latency_ms = p_latency_ms, error_code = p_error, settled_at = now()
    where id = p_request and status = 'reserved' returning * into r;
  if r.id is null then return false; end if;                    -- đã quyết toán rồi: không trừ hai lần
  update private.ai_usage set reserved_usd = reserved_usd - r.reserved_usd, spent_usd = spent_usd + p_cost
    where month = r.month and user_id is null;
  update private.ai_usage set reserved_usd = reserved_usd - r.reserved_usd, spent_usd = spent_usd + p_cost
    where month = r.month and user_id = r.user_id;
  return true;
end $$;

-- Lượt gọi bị đứt giữa chừng: không biết nhà cung cấp đã tính tiền chưa, nên ghi đủ số đã giữ.
create function public.ai_expire(p_older interval default '15 minutes') returns integer
language sql security definer set search_path = '' as $$
  select count(public.ai_settle(id, 'stale', reserved_usd))::integer
  from private.ai_requests where status = 'reserved' and created_at < now() - p_older
$$;
