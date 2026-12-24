-- 06 · Quyền truy cập. Mặc định đóng hết, rồi mở từng thứ.
revoke all on all tables    in schema public, private from anon, authenticated;
revoke all on all functions in schema public, private from public, anon, authenticated;
alter default privileges in schema public revoke all on tables    from anon, authenticated;
alter default privileges in schema public revoke execute on functions from anon, authenticated;
alter default privileges revoke execute on functions from public;          -- phải thu hồi toàn cục: thu hồi theo schema không có tác dụng với PUBLIC
grant all on all tables    in schema public, private to service_role;
grant all on all sequences in schema public, private to service_role;
grant execute on all functions in schema public, private to service_role;
grant usage on schema private to authenticated, service_role;            -- để gọi được hai hàm dưới; không mở bảng nào
grant execute on function private.my_channel(), private.is_staff() to authenticated;
grant execute on function public.sync_push(jsonb, jsonb, jsonb, jsonb), public.sync_pull(bigint, integer), public.search_words(text, integer) to authenticated;

do $$ declare t text; begin
  for t in select tablename from pg_tables where schemaname = 'public' loop
    execute format('alter table public.%I enable row level security', t);
  end loop;

  -- Nội dung có trạng thái: bản đã duyệt cho mọi người học, bản thử cho kênh thử, bản nháp chỉ người duyệt.
  foreach t in array array['courses', 'modules', 'units', 'lessons', 'words', 'sentences', 'grammar_points', 'passages',
                           'tutor_scenarios', 'writing_prompts', 'assessments'] loop
    execute format('grant select on public.%I to authenticated', t);
    execute format($p$create policy read_released on public.%I for select to authenticated using (
      status in ('published', 'retired') or (status = 'beta' and (select private.my_channel()) = 'beta') or (select private.is_staff()))$p$, t);
  end loop;

  -- Bảng tra cứu chung.
  foreach t in array array['content_sources', 'levels', 'characters', 'error_types', 'speech_validations'] loop
    execute format('grant select on public.%I to authenticated', t);
    execute format('create policy read_all on public.%I for select to authenticated using (true)', t);
  end loop;

  -- Bảng của người học: chỉ thấy hàng của mình.
  for t in select c.table_name from information_schema.columns c join pg_tables p on p.tablename = c.table_name and p.schemaname = 'public'
           where c.table_schema = 'public' and c.column_name = 'user_id' loop
    execute format('grant select on public.%I to authenticated', t);
    execute format('create policy own_read on public.%I for select to authenticated using (user_id = (select auth.uid()))', t);
  end loop;
  foreach t in array array['user_devices', 'user_consents', 'learning_goals', 'enrollments', 'saved_words', 'learning_events', 'exercise_attempts', 'srs_reviews'] loop
    execute format('grant insert on public.%I to authenticated', t);
    execute format('create policy own_insert on public.%I for insert to authenticated with check (user_id = (select auth.uid()))', t);
  end loop;
  foreach t in array array['user_settings', 'user_devices', 'learning_goals', 'enrollments', 'saved_words', 'srs_cards', 'srs_params', 'ai_feedback', 'generated_exercises'] loop
    execute format('create policy own_update on public.%I for update to authenticated using (user_id = (select auth.uid())) with check (user_id = (select auth.uid()))', t);
  end loop;
  foreach t in array array['user_devices', 'tutor_sessions', 'learner_memory'] loop
    execute format('grant delete on public.%I to authenticated', t);
    execute format('create policy own_delete on public.%I for delete to authenticated using (user_id = (select auth.uid()))', t);
  end loop;
end $$;

-- Bảng con: thấy được khi thấy được bảng cha (RLS của bảng cha tự áp dụng).
do $$ declare r record; begin
  for r in select * from (values
    ('lesson_objectives', 'lessons', 'lesson_id'), ('lesson_words', 'lessons', 'lesson_id'), ('lesson_sentences', 'lessons', 'lesson_id'),
    ('lesson_grammar', 'lessons', 'lesson_id'), ('lesson_passages', 'lessons', 'lesson_id'), ('speaking_tasks', 'lessons', 'lesson_id'),
    ('lesson_review_items', 'lessons', 'lesson_id'), ('word_senses', 'words', 'word_id'), ('word_characters', 'words', 'word_id'),
    ('word_examples', 'words', 'word_id'), ('sentence_tokens', 'sentences', 'sentence_id'), ('grammar_examples', 'grammar_points', 'grammar_id'),
    ('grammar_mistakes', 'grammar_points', 'grammar_id'), ('passage_lines', 'passages', 'passage_id'),
    ('exercise_keys', 'exercises', 'exercise_id'), ('exercise_targets', 'exercises', 'exercise_id')) v(tab, parent, fk) loop
    execute format('grant select on public.%I to authenticated', r.tab);
    execute format('create policy read_with_parent on public.%I for select to authenticated using (exists (select 1 from public.%I p where p.id = %I))', r.tab, r.parent, r.fk);
  end loop;
end $$;

grant select on public.assessment_answers to authenticated;
create policy read_with_parent on public.assessment_answers for select to authenticated
  using (exists (select 1 from public.assessment_attempts a where a.id = attempt_id));

-- Đề thi: câu hỏi và đáp án "assessment" không bao giờ đọc được từ máy người học, chỉ qua máy chủ.
grant select on public.exercises, public.assessment_items, public.audio_assets, public.content_releases, public.content_packs to authenticated;
create policy read_practice on public.exercises for select to authenticated
  using ((purpose = 'practice' and exists (select 1 from public.lessons l where l.id = lesson_id)) or (select private.is_staff()));
create policy read_lesson_quiz on public.assessment_items for select to authenticated
  using (exists (select 1 from public.assessments a where a.id = assessment_id and a.kind = 'lesson') or (select private.is_staff()));
create policy read_ready on public.audio_assets for select to authenticated using (is_ready or (select private.is_staff()));
create policy read_published on public.content_releases for select to authenticated
  using ((published_at is not null and (channel = 'stable' or (select private.my_channel()) = 'beta')) or (select private.is_staff()));
create policy read_with_parent on public.content_packs for select to authenticated
  using (exists (select 1 from public.content_releases r where r.id = release_id));

grant select on public.feature_flags to anon, authenticated;
create policy read_all on public.feature_flags for select to anon, authenticated using (true);

-- Người duyệt nội dung.
grant select, insert on public.content_reviews to authenticated;
create policy staff_read on public.content_reviews for select to authenticated using ((select private.is_staff()));
create policy staff_insert on public.content_reviews for insert to authenticated
  with check ((select private.is_staff()) and reviewer_id = (select auth.uid()));

-- Hồ sơ và những cột người học tự sửa được. Mọi cột khác do máy chủ ghi.
grant select, update (display_name, locale, timezone) on public.profiles to authenticated;
create policy own_read   on public.profiles for select to authenticated using (id = (select auth.uid()));
create policy own_update on public.profiles for update to authenticated using (id = (select auth.uid())) with check (id = (select auth.uid()));
grant update (pinyin_mode, show_vi, audio_speed, voice, autoplay, new_cards_per_day, correction_mode, theme, reminder_at, wifi_only) on public.user_settings to authenticated;
grant update (platform, app_version, last_seen_at) on public.user_devices to authenticated;
grant update (purpose, target_level_id, target_date, minutes_per_day, days_per_week, focus, is_active) on public.learning_goals to authenticated;
grant update (start_lesson_id, current_lesson_id) on public.enrollments to authenticated;
grant update (note, is_deleted) on public.saved_words to authenticated;
grant update (is_suspended) on public.srs_cards to authenticated;
grant update (desired_retention) on public.srs_params to authenticated;
grant update (rating, rating_note) on public.ai_feedback to authenticated;
grant update (state) on public.generated_exercises to authenticated;
-- Thẻ ôn: tự thêm thẻ mới, không tự đặt lịch.
grant insert (user_id, id, facet, word_id, char, grammar_id) on public.srs_cards to authenticated;
create policy own_insert on public.srs_cards for insert to authenticated with check (user_id = (select auth.uid()));

-- Kho tệp: âm thanh bài học công khai (tên tệp là mã băm); ghi âm của ai chỉ người đó nghe được, chỉ máy chủ ghi.
insert into storage.buckets (id, name, public) values
  ('content', 'content', true), ('user-recordings', 'user-recordings', false) on conflict (id) do nothing;
create policy own_recordings on storage.objects for select to authenticated
  using (bucket_id = 'user-recordings' and (storage.foldername(name))[1] = (select auth.uid())::text);
