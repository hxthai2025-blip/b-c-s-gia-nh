-- 04 · AI Tutor, giọng nói, chi phí. Người học đọc được của mình; chỉ máy chủ được ghi.
create table public.error_types (             -- bảng mã lỗi dùng chung cho Tutor, bài viết, bài tập
  code     text primary key check (code ~ '^[a-z]+(\.[a-z_]+)+$'),
  skill    public.skill not null,
  name_vi  text not null,
  advice_vi text not null default ''
);

-- Sổ chi phí AI (giữ lại khi xóa tài khoản, nhưng không còn gắn với người) ---------------------------
create table private.ai_limits (              -- 'global' là trần chung của cả hệ thống
  plan              text primary key,
  monthly_usd       numeric(10, 4) not null check (monthly_usd >= 0),
  daily_requests    integer check (daily_requests >= 0)
);
create table private.ai_usage (
  month        date not null,
  user_id      uuid references public.profiles (id) on delete cascade,   -- null = cả hệ thống
  reserved_usd numeric(12, 6) not null default 0,
  spent_usd    numeric(12, 6) not null default 0,
  unique nulls not distinct (month, user_id)
);
create table private.ai_requests (
  id            uuid primary key default gen_random_uuid(),
  user_id       uuid references public.profiles (id) on delete set null,
  feature       text not null check (feature in ('tutor', 'transcribe', 'pronunciation', 'speech_synthesis', 'writing', 'exercise', 'summary', 'moderation')),
  provider      text not null check (provider <> 'mock'),    -- nhà cung cấp giả không bao giờ được ghi sổ
  model         text not null,
  month         date not null,
  status        text not null default 'reserved' check (status in ('reserved', 'done', 'failed', 'stale')),
  reserved_usd  numeric(12, 6) not null check (reserved_usd > 0),
  cost_usd      numeric(12, 6) check (cost_usd >= 0),
  usage         jsonb not null default '{}',  -- token vào, ra, đệm; mili giây âm thanh; số ký tự
  latency_ms    integer,
  error_code    text,
  created_at    timestamptz not null default now(),
  settled_at    timestamptz,
  check ((status = 'reserved') = (settled_at is null))
);

-- Hội thoại với AI Tutor ----------------------------------------------------------------------------
create table public.tutor_sessions (
  id          uuid primary key,               -- máy sinh
  user_id     uuid not null references public.profiles (id) on delete cascade,
  mode        text not null check (mode in ('text', 'voice')),
  scenario_id uuid references public.tutor_scenarios (id),
  lesson_id   uuid references public.lessons (id),
  level_id    smallint not null references public.levels (id),
  topic_vi    text not null default '',
  status      text not null default 'active' check (status in ('active', 'ended')),
  summary     jsonb,                          -- từ mới, lỗi chính, việc nên làm tiếp
  started_at  timestamptz not null default now(),
  ended_at    timestamptz,
  unique (id, user_id)
);
create table public.tutor_turns (
  id         uuid primary key,                -- máy sinh cho lượt người học: gửi lại không tạo lượt mới
  session_id uuid not null,
  user_id    uuid not null,
  position   smallint not null check (position > 0),
  role       text not null check (role in ('learner', 'tutor')),
  source     text not null default 'text' check (source in ('text', 'voice')),
  text_zh    text not null default '',
  text_vi    text not null default '',
  tokens     jsonb,                           -- tách từ và pinyin do mã nguồn tính, không lấy từ mô hình ngôn ngữ
  request_id uuid references private.ai_requests (id) on delete set null,
  created_at timestamptz not null default now(),
  unique (session_id, position),
  unique (id, user_id),
  foreign key (session_id, user_id) references public.tutor_sessions (id, user_id) on delete cascade
);

-- Giọng nói: ghi âm · nghe ra chữ gì · phát âm tốt không là ba bảng riêng ------------------------------
create table public.speaking_attempts (
  id          uuid primary key,
  user_id     uuid not null references public.profiles (id) on delete cascade,
  kind        text not null check (kind in ('repeat', 'answer', 'role_play', 'tutor', 'assessment')),
  task_id     uuid references public.speaking_tasks (id),
  sentence_id uuid references public.sentences (id),
  turn_id     uuid references public.tutor_turns (id) on delete cascade,
  target_zh   text,                           -- câu mẫu; null khi nói tự do
  created_at  timestamptz not null default now(),
  unique (id, user_id)
);
create table public.speech_recordings (       -- chỉ có khi người học đồng ý lưu; tự xóa khi hết hạn
  id           uuid primary key default gen_random_uuid(),
  attempt_id   uuid not null unique,
  user_id      uuid not null,
  consent_id   uuid not null,
  storage_path text not null unique,          -- {user_id}/{attempt_id}.m4a
  mime         text not null,
  duration_ms  integer not null check (duration_ms between 1 and 120000),
  bytes        integer not null check (bytes > 0),
  keep_until   timestamptz not null,
  created_at   timestamptz not null default now(),
  foreign key (attempt_id, user_id) references public.speaking_attempts (id, user_id) on delete cascade,
  foreign key (consent_id, user_id) references public.user_consents (id, user_id) on delete cascade,
  check (storage_path like user_id::text || '/%')
);
create table public.speech_transcripts (      -- NỘI DUNG: máy nghe ra chữ gì. Không phải điểm phát âm.
  id            uuid primary key default gen_random_uuid(),
  attempt_id    uuid not null,
  user_id       uuid not null,
  engine        text not null,
  engine_version text not null,
  text_zh       text not null,
  match_ratio   real check (match_ratio between 0 and 1),    -- so với câu mẫu
  diff          jsonb,
  request_id    uuid references private.ai_requests (id) on delete set null,
  created_at    timestamptz not null default now(),
  foreign key (attempt_id, user_id) references public.speaking_attempts (id, user_id) on delete cascade
);
create table public.speech_validations (      -- biên bản kiểm định ĐẠT của một mô hình chấm thanh điệu
  id               uuid primary key default gen_random_uuid(),
  engine           text not null,
  engine_version   text not null,
  speakers         integer not null check (speakers >= 30),            -- người Việt, đủ ba miền
  syllables        integer not null check (syllables >= 3000),
  flagged          integer not null check (flagged >= 300),            -- số âm tiết máy báo sai
  labelers         smallint not null check (labelers >= 2),            -- giáo viên bản xứ chấm độc lập
  kappa            real not null check (kappa >= 0.70 and kappa <= 1),
  error_precision  real not null check (error_precision >= 0.90 and error_precision <= 1),  -- máy báo sai thì sai thật
  error_recall     real not null check (error_recall between 0 and 1),
  report_path      text not null,
  approved_by      text not null,
  approved_at      timestamptz not null default now(),
  unique (id, engine, engine_version)
);
create table public.pronunciation_assessments (              -- CHẤT LƯỢNG phát âm
  id             uuid primary key default gen_random_uuid(),
  attempt_id     uuid not null,
  user_id        uuid not null,
  engine         text not null,
  engine_version text not null,
  overall        numeric(5, 2) check (overall between 0 and 100),
  accuracy       numeric(5, 2) check (accuracy between 0 and 100),
  fluency        numeric(5, 2) check (fluency between 0 and 100),
  completeness   numeric(5, 2) check (completeness between 0 and 100),
  tone_score     numeric(5, 2) check (tone_score between 0 and 100),
  validation_id  uuid,
  raw            jsonb,
  request_id     uuid references private.ai_requests (id) on delete set null,
  created_at     timestamptz not null default now(),
  unique (id, user_id),
  foreign key (attempt_id, user_id) references public.speaking_attempts (id, user_id) on delete cascade,
  -- Không có biên bản kiểm định đạt cho đúng mô hình, đúng phiên bản thì không ghi được điểm thanh điệu.
  foreign key (validation_id, engine, engine_version) references public.speech_validations (id, engine, engine_version),
  constraint tone_score_needs_validation check (tone_score is null or validation_id is not null)
);
create table public.pronunciation_syllables (
  assessment_id uuid not null,
  user_id       uuid not null,
  position      smallint not null check (position > 0),
  char          text not null,
  pinyin_num    text not null,                -- âm phải đọc
  initial_ok    boolean,
  final_ok      boolean,
  score         numeric(5, 2) check (score between 0 and 100),
  tone_heard    smallint check (tone_heard between 1 and 5),  -- máy nghe thành thanh mấy, chỉ để tham khảo
  tone_confidence real check (tone_confidence between 0 and 1),
  f0            real[],                       -- đường cao độ để vẽ
  primary key (assessment_id, position),
  foreign key (assessment_id, user_id) references public.pronunciation_assessments (id, user_id) on delete cascade
);

-- Nhận xét, lỗi, trí nhớ, bài tập riêng ---------------------------------------------------------------
create table public.ai_feedback (
  id             uuid primary key default gen_random_uuid(),
  user_id        uuid not null references public.profiles (id) on delete cascade,
  turn_id        uuid,
  submission_id  uuid,
  attempt_id     uuid,
  schema_version smallint not null,
  result         jsonb not null,
  request_id     uuid references private.ai_requests (id) on delete set null,
  rating         smallint check (rating in (-1, 1)),          -- người học báo nhận xét đúng hay sai
  rating_note    text check (char_length(rating_note) <= 500),
  created_at     timestamptz not null default now(),
  check (num_nonnulls(turn_id, submission_id, attempt_id) = 1),
  foreign key (turn_id, user_id)       references public.tutor_turns (id, user_id) on delete cascade,
  foreign key (submission_id, user_id) references public.writing_submissions (id, user_id) on delete cascade,
  foreign key (attempt_id, user_id)    references public.speaking_attempts (id, user_id) on delete cascade
);
create table public.learner_errors (
  id          uuid primary key default gen_random_uuid(),
  user_id     uuid not null references public.profiles (id) on delete cascade,
  error_type  text not null references public.error_types (code),
  source      text not null check (source in ('tutor', 'writing', 'speaking', 'exercise')),
  feedback_id uuid references public.ai_feedback (id) on delete cascade,
  word_id     uuid references public.words (id),
  grammar_id  uuid references public.grammar_points (id),
  wrong_zh    text not null,
  correct_zh  text not null,
  note_vi     text not null default '',
  created_at  timestamptz not null default now(),
  resolved_at timestamptz
);
create table public.learner_memory (          -- điều Tutor nhớ về người học; người học xem và xóa được
  id                uuid primary key default gen_random_uuid(),
  user_id           uuid not null references public.profiles (id) on delete cascade,
  kind              text not null check (kind in ('about_me', 'interest', 'goal', 'difficulty')),
  content_vi        text not null check (char_length(content_vi) between 1 and 300),
  source_session_id uuid references public.tutor_sessions (id) on delete set null,
  created_at        timestamptz not null default now()
);
create table public.generated_exercises (     -- bài tập AI soạn riêng, đã qua bước kiểm tra tự động
  id             uuid primary key default gen_random_uuid(),
  user_id        uuid not null references public.profiles (id) on delete cascade,
  type           public.exercise_type not null,
  prompt         jsonb not null,
  answer         jsonb not null,
  explanation_vi text not null,
  reason_vi      text not null,               -- vì sao bạn nhận bài này
  error_type     text references public.error_types (code),
  word_id        uuid references public.words (id),
  grammar_id     uuid references public.grammar_points (id),
  request_id     uuid references private.ai_requests (id) on delete set null,
  state          text not null default 'ready' check (state in ('ready', 'correct', 'wrong', 'discarded')),
  created_at     timestamptz not null default now(),
  updated_at     timestamptz not null default now(),
  sync_version   bigint not null default 0
);

create index ai_usage_user_idx         on private.ai_usage (user_id);
create index ai_requests_user_idx      on private.ai_requests (user_id, created_at desc);
create index ai_requests_open_idx      on private.ai_requests (created_at) where status = 'reserved';
create index sessions_user_idx         on public.tutor_sessions (user_id, started_at desc);
create index sessions_scenario_idx     on public.tutor_sessions (scenario_id);
create index sessions_lesson_idx       on public.tutor_sessions (lesson_id);
create index sessions_level_idx        on public.tutor_sessions (level_id);
create index turns_session_user_idx    on public.tutor_turns (session_id, user_id);
create index turns_request_idx         on public.tutor_turns (request_id);
create index speaking_user_idx         on public.speaking_attempts (user_id, created_at desc);
create index speaking_task_idx         on public.speaking_attempts (task_id);
create index speaking_attempt_sent_idx on public.speaking_attempts (sentence_id);
create index speaking_turn_idx         on public.speaking_attempts (turn_id);
create index recordings_attempt_idx    on public.speech_recordings (attempt_id, user_id);
create index recordings_consent_idx    on public.speech_recordings (consent_id, user_id);
create index recordings_expiry_idx     on public.speech_recordings (keep_until);
create index transcripts_attempt_idx   on public.speech_transcripts (attempt_id, user_id);
create index transcripts_request_idx   on public.speech_transcripts (request_id);
create index pron_attempt_idx          on public.pronunciation_assessments (attempt_id, user_id);
create index pron_validation_idx       on public.pronunciation_assessments (validation_id, engine, engine_version);
create index pron_request_idx          on public.pronunciation_assessments (request_id);
create index syllables_parent_idx      on public.pronunciation_syllables (assessment_id, user_id);
create index feedback_user_idx         on public.ai_feedback (user_id, created_at desc);
create index feedback_turn_idx         on public.ai_feedback (turn_id, user_id);
create index feedback_submission_idx   on public.ai_feedback (submission_id, user_id);
create index feedback_attempt_idx      on public.ai_feedback (attempt_id, user_id);
create index feedback_request_idx      on public.ai_feedback (request_id);
create index errors_user_idx           on public.learner_errors (user_id, error_type, created_at desc);
create index errors_type_idx           on public.learner_errors (error_type);
create index errors_feedback_idx       on public.learner_errors (feedback_id);
create index errors_word_idx           on public.learner_errors (word_id);
create index errors_grammar_idx        on public.learner_errors (grammar_id);
create index memory_user_idx           on public.learner_memory (user_id);
create index memory_session_idx        on public.learner_memory (source_session_id);
create index generated_sync_idx        on public.generated_exercises (user_id, sync_version);
create index generated_type_idx        on public.generated_exercises (error_type);
create index generated_word_idx        on public.generated_exercises (word_id);
create index generated_grammar_idx     on public.generated_exercises (grammar_id);
create index generated_request_idx     on public.generated_exercises (request_id);
