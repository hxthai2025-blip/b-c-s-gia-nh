-- 03 · Dữ liệu người học. Hàng nào cũng thuộc đúng một người và mất theo tài khoản.
-- `sync_version` do trigger đóng dấu; máy khác kéo về theo số này.
create table public.user_settings (
  user_id           uuid primary key references public.profiles (id) on delete cascade,
  pinyin_mode       text not null default 'always' check (pinyin_mode in ('always', 'new_words', 'on_tap', 'never')),
  show_vi           boolean not null default true,
  audio_speed       real not null default 1 check (audio_speed between 0.5 and 1.5),
  voice             text,
  autoplay          boolean not null default true,
  new_cards_per_day smallint not null default 12 check (new_cards_per_day between 0 and 60),
  correction_mode   text not null default 'after_turn' check (correction_mode in ('after_turn', 'end_of_session')),
  theme             text not null default 'system' check (theme in ('system', 'light', 'dark')),
  reminder_at       time,
  wifi_only         boolean not null default true,
  updated_at        timestamptz not null default now(),
  sync_version      bigint not null default 0
);

create table public.user_devices (
  user_id      uuid not null references public.profiles (id) on delete cascade,
  id           uuid not null,                 -- máy tự sinh khi cài
  platform     text not null check (platform in ('ios', 'android', 'web')),
  app_version  text not null,
  last_seen_at timestamptz not null default now(),
  primary key (user_id, id)
);

create table public.user_consents (           -- nhật ký đồng ý, chỉ thêm; dòng mới nhất có hiệu lực
  id             uuid primary key default gen_random_uuid(),
  user_id        uuid not null references public.profiles (id) on delete cascade,
  purpose        text not null check (purpose in ('ai_text', 'ai_voice', 'voice_storage', 'voice_research', 'analytics')),
  granted        boolean not null,
  policy_version text not null,
  created_at     timestamptz not null default now(),
  unique (id, user_id)
);

create table public.learning_goals (
  id              uuid primary key default gen_random_uuid(),
  user_id         uuid not null references public.profiles (id) on delete cascade,
  purpose         text not null check (purpose in ('communication', 'exam', 'work', 'study_abroad', 'travel', 'other')),
  target_level_id smallint not null references public.levels (id),
  target_date     date,
  minutes_per_day smallint not null check (minutes_per_day between 5 and 240),
  days_per_week   smallint not null default 6 check (days_per_week between 1 and 7),
  focus           public.skill[] not null default '{}',
  is_active       boolean not null default true,
  created_at      timestamptz not null default now(),
  updated_at      timestamptz not null default now(),
  sync_version    bigint not null default 0
);
create unique index goals_one_active on public.learning_goals (user_id) where is_active;

create table public.enrollments (
  user_id           uuid not null references public.profiles (id) on delete cascade,
  course_id         uuid not null references public.courses (id),
  start_lesson_id   uuid references public.lessons (id),    -- theo bài kiểm tra đầu vào
  current_lesson_id uuid references public.lessons (id),
  started_at        timestamptz not null default now(),
  updated_at        timestamptz not null default now(),
  sync_version      bigint not null default 0,
  primary key (user_id, course_id)
);

create table public.lesson_progress (
  user_id        uuid not null references public.profiles (id) on delete cascade,
  lesson_id      uuid not null references public.lessons (id),
  lesson_version integer not null,
  parts_done     public.lesson_part[] not null default '{}',
  best_score     numeric(5, 2) check (best_score between 0 and 100),
  started_at     timestamptz not null default now(),
  completed_at   timestamptz,
  updated_at     timestamptz not null default now(),
  sync_version   bigint not null default 0,
  primary key (user_id, lesson_id)
);

create table public.passage_progress (
  user_id      uuid not null references public.profiles (id) on delete cascade,
  passage_id   uuid not null references public.passages (id),
  mode         text not null check (mode in ('read', 'listen')),
  times        integer not null default 0,
  best_score   numeric(5, 2) check (best_score between 0 and 100),
  updated_at   timestamptz not null default now(),
  sync_version bigint not null default 0,
  primary key (user_id, passage_id, mode)
);

create table public.saved_words (
  user_id      uuid not null references public.profiles (id) on delete cascade,
  word_id      uuid not null references public.words (id),
  note         text not null default '' check (char_length(note) <= 500),
  is_deleted   boolean not null default false,              -- xóa mềm để máy khác biết mà xóa theo
  updated_at   timestamptz not null default now(),
  sync_version bigint not null default 0,
  primary key (user_id, word_id)
);

-- Nhật ký chỉ thêm, máy tự sinh id nên gửi lại không bị trùng -------------------------------------
create table public.learning_events (
  id          uuid primary key,
  user_id     uuid not null references public.profiles (id) on delete cascade,
  type        text not null check (type in ('lesson_part_done', 'passage_done', 'study_time', 'speaking_self', 'word_looked_up')),
  payload     jsonb not null default '{}' check (jsonb_typeof(payload) = 'object'),
  occurred_at timestamptz not null,
  received_at timestamptz not null default now(),
  device_id   uuid
);

create table public.exercise_attempts (
  id           uuid primary key,
  user_id      uuid not null references public.profiles (id) on delete cascade,
  exercise_id  uuid not null references public.exercises (id),
  response     jsonb not null,
  is_correct   boolean not null,
  duration_ms  integer check (duration_ms between 0 and 3600000),
  attempted_at timestamptz not null,
  received_at  timestamptz not null default now()
);

-- Ôn cách quãng (FSRS). Trạng thái thẻ luôn tính lại được từ nhật ký srs_reviews ---------------------
create table public.srs_cards (
  user_id        uuid not null references public.profiles (id) on delete cascade,
  id             uuid not null,               -- uuid v5 từ người học + loại thẻ + mục học: hai máy tạo ra cùng một id
  facet          text not null check (facet in ('recognition', 'recall', 'listening', 'writing', 'grammar')),
  word_id        uuid references public.words (id),
  char           text references public.characters (char),
  grammar_id     uuid references public.grammar_points (id),
  due            timestamptz not null default now(),
  stability      double precision not null default 0,
  difficulty     double precision not null default 0,
  scheduled_days integer not null default 0,
  learning_steps smallint not null default 0,
  reps           integer not null default 0,  -- số lượt ôn đã tính vào trạng thái
  lapses         integer not null default 0,
  state          smallint not null default 0 check (state between 0 and 3),   -- 0 mới · 1 đang học · 2 ôn · 3 học lại
  last_review    timestamptz,
  is_suspended   boolean not null default false,
  created_at     timestamptz not null default now(),
  updated_at     timestamptz not null default now(),
  sync_version   bigint not null default 0,
  primary key (user_id, id),
  check (num_nonnulls(word_id, char, grammar_id) = 1),
  unique nulls not distinct (user_id, facet, word_id, char, grammar_id)
);

create table public.srs_reviews (
  id          uuid primary key,
  user_id     uuid not null,
  card_id     uuid not null,
  rating      smallint not null check (rating between 1 and 4),  -- 1 quên · 2 khó · 3 nhớ · 4 dễ
  reviewed_at timestamptz not null,
  duration_ms integer check (duration_ms between 0 and 3600000),
  received_at timestamptz not null default now(),
  foreign key (user_id, card_id) references public.srs_cards (user_id, id) on delete cascade
);

create table public.srs_params (
  user_id           uuid primary key references public.profiles (id) on delete cascade,
  weights           double precision[],       -- null = bộ tham số mặc định của FSRS
  desired_retention real not null default 0.9 check (desired_retention between 0.7 and 0.97),
  updated_at        timestamptz not null default now(),
  sync_version      bigint not null default 0
);

-- Số liệu tổng hợp, máy chủ tính ------------------------------------------------------------------
create table public.daily_activity (
  user_id      uuid not null references public.profiles (id) on delete cascade,
  day          date not null,                 -- theo múi giờ người học
  seconds      integer not null default 0,
  lessons      smallint not null default 0,
  reviews      integer not null default 0,
  exercises    integer not null default 0,
  updated_at   timestamptz not null default now(),
  sync_version bigint not null default 0,
  primary key (user_id, day)
);

create table public.skill_mastery (
  user_id      uuid not null references public.profiles (id) on delete cascade,
  skill        public.skill not null,
  level_id     smallint not null references public.levels (id),
  score        numeric(5, 2) not null check (score between 0 and 100),
  evidence     integer not null check (evidence > 0),        -- dựa trên bao nhiêu lượt làm
  updated_at   timestamptz not null default now(),
  sync_version bigint not null default 0,
  primary key (user_id, skill, level_id)
);

-- Kiểm tra ----------------------------------------------------------------------------------------
create table public.assessment_attempts (
  id                 uuid primary key default gen_random_uuid(),
  user_id            uuid not null references public.profiles (id) on delete cascade,
  assessment_id      uuid not null references public.assessments (id),
  assessment_version integer not null,
  status             text not null default 'in_progress' check (status in ('in_progress', 'submitted', 'graded', 'expired')),
  started_at         timestamptz not null default now(),
  deadline_at        timestamptz,
  submitted_at       timestamptz,
  score              numeric(5, 2) check (score between 0 and 100),
  section_scores     jsonb not null default '{}',
  passed             boolean,
  check ((status = 'graded') = (score is not null))
);
create unique index attempts_one_open on public.assessment_attempts (user_id, assessment_id) where status = 'in_progress';

create table public.assessment_answers (
  attempt_id  uuid not null references public.assessment_attempts (id) on delete cascade,
  exercise_id uuid not null references public.exercises (id),
  response    jsonb not null,
  is_correct  boolean,
  score       numeric(5, 2) check (score between 0 and 100),
  graded_by   text check (graded_by in ('key', 'ai', 'human')),
  answered_at timestamptz not null default now(),
  primary key (attempt_id, exercise_id)
);

create table public.writing_submissions (
  id           uuid primary key,              -- máy sinh, để soạn khi mất mạng rồi gửi sau
  user_id      uuid not null references public.profiles (id) on delete cascade,
  prompt_id    uuid references public.writing_prompts (id),
  body_zh      text not null check (char_length(body_zh) between 1 and 4000),
  status       text not null default 'pending' check (status in ('pending', 'graded', 'failed')),
  error_code   text,                          -- lý do thật khi chưa chấm được, hiện cho người học
  submitted_at timestamptz not null default now(),
  unique (id, user_id)
);

create index devices_seen_idx        on public.user_devices (last_seen_at);
create index consents_latest_idx     on public.user_consents (user_id, purpose, created_at desc);
create index goals_sync_idx          on public.learning_goals (user_id, sync_version);
create index goals_level_idx         on public.learning_goals (target_level_id);
create index enrollments_course_idx  on public.enrollments (course_id);
create index enrollments_start_idx   on public.enrollments (start_lesson_id);
create index enrollments_current_idx on public.enrollments (current_lesson_id);
create index progress_sync_idx       on public.lesson_progress (user_id, sync_version);
create index progress_lesson_idx     on public.lesson_progress (lesson_id);
create index passage_prog_sync_idx   on public.passage_progress (user_id, sync_version);
create index passage_prog_pass_idx   on public.passage_progress (passage_id);
create index saved_words_sync_idx    on public.saved_words (user_id, sync_version);
create index saved_words_word_idx    on public.saved_words (word_id);
create index events_user_idx         on public.learning_events (user_id, occurred_at desc);
create index attempts_user_idx       on public.exercise_attempts (user_id, attempted_at desc);
create index attempts_exercise_idx   on public.exercise_attempts (exercise_id);
create index cards_due_idx           on public.srs_cards (user_id, due) where not is_suspended;
create index cards_sync_idx          on public.srs_cards (user_id, sync_version);
create index cards_word_idx          on public.srs_cards (word_id) where word_id is not null;
create index cards_char_idx          on public.srs_cards (char) where char is not null;
create index cards_grammar_idx       on public.srs_cards (grammar_id) where grammar_id is not null;
create index reviews_card_idx        on public.srs_reviews (user_id, card_id, reviewed_at);
create index activity_sync_idx       on public.daily_activity (user_id, sync_version);
create index mastery_sync_idx        on public.skill_mastery (user_id, sync_version);
create index mastery_level_idx       on public.skill_mastery (level_id);
create index assess_user_idx         on public.assessment_attempts (user_id, started_at desc);
create index assess_assessment_idx   on public.assessment_attempts (assessment_id);
create index answers_exercise_idx    on public.assessment_answers (exercise_id);
create index submissions_user_idx    on public.writing_submissions (user_id, submitted_at desc);
create index submissions_prompt_idx  on public.writing_submissions (prompt_id);
