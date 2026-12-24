-- 02 · Nội dung học. Nạp từ kho Git bằng công cụ, người học chỉ đọc.
create table public.content_sources (        -- nguồn và giấy phép, để lọc được khi bán sản phẩm
  code          text primary key,
  name          text not null,
  license       text not null,
  url           text,
  attribution   text,
  share_alike   boolean not null default false,
  commercial_ok boolean not null default true
);

create table public.levels (
  id               smallint primary key check (id between 0 and 7),   -- 0 nhập môn, 1–6, 7 = HSK 7–9
  code             text not null unique,
  name_vi          text not null,
  stage            text not null check (stage in ('foundation', 'elementary', 'intermediate', 'advanced')),
  standard         text not null default 'hsk-2025',
  word_new         integer check (word_new >= 0),
  word_total       integer check (word_total >= word_new),
  char_read_total  integer,
  char_write_total integer
);

create table public.courses (
  id             uuid primary key default gen_random_uuid(),
  code           text not null unique,
  title_vi       text not null,
  description_vi text not null default '',
  script         text not null default 'Hans' check (script in ('Hans', 'Hant')),
  sort           smallint not null default 0,
  status         public.content_status not null default 'draft'
);

create table public.modules (
  id        uuid primary key default gen_random_uuid(),
  course_id uuid not null references public.courses (id),
  level_id  smallint not null references public.levels (id),
  code      text not null,
  kind      text not null check (kind in ('core', 'pronunciation', 'listening', 'speaking', 'reading', 'writing', 'communication')),
  title_vi  text not null,
  sort      smallint not null,
  status    public.content_status not null default 'draft',
  unique (course_id, code),
  unique (course_id, sort)
);

create table public.units (
  id        uuid primary key default gen_random_uuid(),
  module_id uuid not null references public.modules (id),
  code      text not null,
  title_vi  text not null,
  theme_vi  text not null default '',
  sort      smallint not null,
  status    public.content_status not null default 'draft',
  unique (module_id, code),
  unique (module_id, sort)
);

create table public.lessons (
  id           uuid primary key default gen_random_uuid(),
  unit_id      uuid not null references public.units (id),
  code         text not null unique check (code ~ '^[a-z0-9]+(-[a-z0-9]+)*$'),
  title_vi     text not null,
  title_zh     text,
  summary_vi   text not null default '',
  minutes      smallint not null default 25 check (minutes between 3 and 120),
  step_order   public.lesson_part[] not null default enum_range(null::public.lesson_part),
  sort         smallint not null,
  status       public.content_status not null default 'draft',
  version      integer not null default 1 check (version > 0),
  published_at timestamptz,
  updated_at   timestamptz not null default now(),
  unique (unit_id, sort)
);

create table public.lesson_objectives (
  lesson_id uuid not null references public.lessons (id) on delete cascade,
  sort      smallint not null,
  skill     public.skill not null,
  can_do_vi text not null,                    -- "Tôi có thể…"
  primary key (lesson_id, sort)
);

-- Chữ, từ, câu -------------------------------------------------------------------------------
create table public.characters (
  char          text primary key check (char_length(char) = 1),
  pinyin        text[] not null check (cardinality(pinyin) > 0),
  han_viet      text[] not null default '{}',
  radical       text,
  stroke_count  smallint check (stroke_count between 1 and 64),
  read_level    smallint references public.levels (id),
  write_level   smallint references public.levels (id),
  source_code   text not null references public.content_sources (code)
);

create table public.words (
  id           uuid primary key default gen_random_uuid(),
  hanzi        text not null check (hanzi <> ''),
  pinyin       text not null,                 -- nǐ hǎo
  pinyin_num   text not null check (pinyin_num ~ '^[a-zü]+[1-5]( [a-zü]+[1-5])*$'),   -- ni3 hao3
  pinyin_plain text not null check (pinyin_plain ~ '^[a-zü]+$'),                       -- nihao, để tra không dấu
  homograph    smallint not null default 1 check (homograph > 0),                      -- 本₁, 本₂
  level_id     smallint references public.levels (id),                                 -- null = ngoài đại cương
  syllabus_no  integer,                       -- số thứ tự trong đại cương HSK 2025
  pos          text[] not null default '{}',
  han_viet     text,
  is_proper    boolean not null default false,
  source_code  text not null references public.content_sources (code),
  status       public.content_status not null default 'draft',
  version      integer not null default 1 check (version > 0),
  updated_at   timestamptz not null default now(),
  unique (hanzi, pinyin_num, homograph)
);

create table public.word_senses (
  id            uuid primary key default gen_random_uuid(),
  word_id       uuid not null references public.words (id) on delete cascade,
  sort          smallint not null default 1,
  pos           text,
  meaning_vi    text not null,
  meaning_plain text not null,                -- nghĩa bỏ dấu tiếng Việt, để tra
  note_vi       text,
  unique (word_id, sort)
);

create table public.word_characters (
  word_id  uuid not null references public.words (id) on delete cascade,
  position smallint not null check (position > 0),
  char     text not null references public.characters (char),
  primary key (word_id, position)
);

create table public.sentences (
  id          uuid primary key default gen_random_uuid(),
  zh          text not null check (zh <> ''),
  pinyin      text not null,
  vi          text not null,
  level_id    smallint references public.levels (id),
  source_code text not null references public.content_sources (code),
  status      public.content_status not null default 'draft',
  version     integer not null default 1 check (version > 0),
  updated_at  timestamptz not null default now(),
  unique (zh, vi)
);

create table public.sentence_tokens (         -- tách từ sẵn để chạm vào là tra được
  sentence_id uuid not null references public.sentences (id) on delete cascade,
  position    smallint not null check (position > 0),
  surface     text not null,
  pinyin      text,                           -- null = dấu câu
  word_id     uuid references public.words (id),
  primary key (sentence_id, position)
);

create table public.word_examples (
  word_id     uuid not null references public.words (id) on delete cascade,
  sentence_id uuid not null references public.sentences (id) on delete cascade,
  sort        smallint not null default 1,
  primary key (word_id, sentence_id)
);

-- Ngữ pháp và quy tắc phát âm ------------------------------------------------------------------
create table public.grammar_points (
  id             uuid primary key default gen_random_uuid(),
  code           text not null unique,
  level_id       smallint not null references public.levels (id),
  kind           text not null default 'grammar' check (kind in ('grammar', 'phonology', 'usage')),
  title_vi       text not null,
  pattern        text,
  explanation_vi text not null,
  contrast_vi    text,                        -- khác tiếng Việt ở đâu
  source_code    text not null references public.content_sources (code),
  status         public.content_status not null default 'draft',
  version        integer not null default 1 check (version > 0),
  updated_at     timestamptz not null default now()
);

create table public.grammar_examples (
  grammar_id  uuid not null references public.grammar_points (id) on delete cascade,
  sentence_id uuid not null references public.sentences (id) on delete cascade,
  sort        smallint not null default 1,
  primary key (grammar_id, sentence_id)
);

create table public.grammar_mistakes (        -- lỗi người Việt hay mắc
  id          uuid primary key default gen_random_uuid(),
  grammar_id  uuid not null references public.grammar_points (id) on delete cascade,
  wrong_zh    text not null,
  sentence_id uuid not null references public.sentences (id),
  note_vi     text not null
);

-- Hội thoại, truyện, bài nghe ------------------------------------------------------------------
create table public.passages (
  id          uuid primary key default gen_random_uuid(),
  code        text not null unique,
  kind        text not null check (kind in ('dialogue', 'story', 'article', 'listening')),
  level_id    smallint not null references public.levels (id),
  title_zh    text not null,
  title_vi    text not null,
  topic       text not null default '',
  source_code text not null references public.content_sources (code),
  status      public.content_status not null default 'draft',
  version     integer not null default 1 check (version > 0),
  updated_at  timestamptz not null default now()
);

create table public.passage_lines (
  passage_id  uuid not null references public.passages (id) on delete cascade,
  position    smallint not null check (position > 0),
  speaker     text,
  sentence_id uuid not null references public.sentences (id),
  primary key (passage_id, position)
);

-- Âm thanh: mỗi tệp thuộc đúng một đối tượng ----------------------------------------------------
create table public.audio_assets (
  id           uuid primary key default gen_random_uuid(),
  word_id      uuid references public.words (id) on delete cascade,
  sentence_id  uuid references public.sentences (id) on delete cascade,
  passage_id   uuid references public.passages (id) on delete cascade,
  syllable     text check (syllable ~ '^[a-zü]+[1-5]$'),
  voice        text not null,
  speed        text not null default 'normal' check (speed in ('normal', 'slow')),
  origin       text not null check (origin in ('human', 'tts')),
  source_code  text not null references public.content_sources (code),
  storage_path text not null unique,
  sha256       text not null check (sha256 ~ '^[0-9a-f]{64}$'),
  duration_ms  integer not null check (duration_ms > 0),
  bytes        integer not null check (bytes > 0),
  is_ready     boolean not null default false,          -- đã nghe kiểm tra
  check (num_nonnulls(word_id, sentence_id, passage_id, syllable) = 1)
);

-- Bài tập. Đáp án nằm bảng riêng để đáp án đề thi không bao giờ xuống máy người học ---------------
create table public.exercises (
  id             uuid primary key default gen_random_uuid(),
  code           text not null unique,
  lesson_id      uuid references public.lessons (id) on delete cascade,
  level_id       smallint not null references public.levels (id),
  skill          public.skill not null,
  type           public.exercise_type not null,
  purpose        public.exercise_purpose not null default 'practice',
  prompt         jsonb not null check (jsonb_typeof(prompt) = 'object'),
  schema_version smallint not null default 1,
  points         smallint not null default 1 check (points > 0),
  difficulty     real,                        -- hiệu chỉnh từ dữ liệu làm bài thật
  sort           smallint not null default 0,
  check (purpose = 'assessment' or lesson_id is not null)
);

create table public.exercise_keys (
  exercise_id    uuid primary key references public.exercises (id) on delete cascade,
  answer         jsonb not null,
  explanation_vi text not null default ''
);

create table public.exercise_targets (        -- câu này đo từ nào, ngữ pháp nào
  id          uuid primary key default gen_random_uuid(),
  exercise_id uuid not null references public.exercises (id) on delete cascade,
  word_id     uuid references public.words (id),
  grammar_id  uuid references public.grammar_points (id),
  check (num_nonnulls(word_id, grammar_id) = 1),
  unique nulls not distinct (exercise_id, word_id, grammar_id)
);

create table public.tutor_scenarios (
  id              uuid primary key default gen_random_uuid(),
  code            text not null unique,
  level_id        smallint not null references public.levels (id),
  title_vi        text not null,
  setting_vi      text not null,
  tutor_role_vi   text not null,
  learner_role_vi text not null,
  opening_zh      text not null,
  goals_vi        text[] not null check (cardinality(goals_vi) > 0),
  status          public.content_status not null default 'draft',
  version         integer not null default 1 check (version > 0),
  updated_at      timestamptz not null default now()
);

create table public.writing_prompts (
  id         uuid primary key default gen_random_uuid(),
  code       text not null unique,
  level_id   smallint not null references public.levels (id),
  kind       text not null check (kind in ('sentence', 'message', 'email', 'paragraph', 'essay')),
  prompt_vi  text not null,
  prompt_zh  text,
  min_chars  smallint not null check (min_chars > 0),
  max_chars  smallint not null,
  rubric     jsonb not null default '{}',
  status     public.content_status not null default 'draft',
  version    integer not null default 1 check (version > 0),
  updated_at timestamptz not null default now(),
  check (max_chars >= min_chars)
);

-- Chín phần của một bài học ---------------------------------------------------------------------
create table public.lesson_words (
  lesson_id uuid not null references public.lessons (id) on delete cascade,
  word_id   uuid not null references public.words (id),
  sort      smallint not null default 0,
  primary key (lesson_id, word_id)
);
create table public.lesson_sentences (        -- câu ví dụ
  lesson_id   uuid not null references public.lessons (id) on delete cascade,
  sentence_id uuid not null references public.sentences (id),
  sort        smallint not null default 0,
  primary key (lesson_id, sentence_id)
);
create table public.lesson_grammar (
  lesson_id  uuid not null references public.lessons (id) on delete cascade,
  grammar_id uuid not null references public.grammar_points (id),
  sort       smallint not null default 0,
  primary key (lesson_id, grammar_id)
);
create table public.lesson_passages (
  lesson_id  uuid not null references public.lessons (id) on delete cascade,
  passage_id uuid not null references public.passages (id),
  sort       smallint not null default 0,
  primary key (lesson_id, passage_id)
);
create table public.speaking_tasks (
  id          uuid primary key default gen_random_uuid(),
  lesson_id   uuid not null references public.lessons (id) on delete cascade,
  sort        smallint not null,
  kind        text not null check (kind in ('repeat', 'role_play', 'answer', 'describe', 'retell')),
  prompt_vi   text not null,
  sentence_id uuid references public.sentences (id),        -- câu mẫu
  passage_id  uuid references public.passages (id),         -- hội thoại để đóng vai
  scenario_id uuid references public.tutor_scenarios (id),  -- mở tiếp với AI Tutor
  unique (lesson_id, sort)
);
create table public.lesson_review_items (     -- gặp lại kiến thức bài trước
  id         uuid primary key default gen_random_uuid(),
  lesson_id  uuid not null references public.lessons (id) on delete cascade,
  sort       smallint not null,
  word_id    uuid references public.words (id),
  grammar_id uuid references public.grammar_points (id),
  check (num_nonnulls(word_id, grammar_id) = 1),
  unique (lesson_id, sort)
);

create table public.assessments (
  id           uuid primary key default gen_random_uuid(),
  code         text not null unique,
  kind         text not null check (kind in ('placement', 'lesson', 'unit', 'level', 'mock')),
  level_id     smallint not null references public.levels (id),
  lesson_id    uuid references public.lessons (id),
  unit_id      uuid references public.units (id),
  title_vi     text not null,
  time_limit_s integer check (time_limit_s > 0),
  pass_score   numeric(5, 2) not null default 60 check (pass_score between 0 and 100),
  status       public.content_status not null default 'draft',
  version      integer not null default 1 check (version > 0),
  updated_at   timestamptz not null default now(),
  check ((kind = 'lesson') = (lesson_id is not null)),
  check ((kind = 'unit') = (unit_id is not null))
);

create table public.assessment_items (
  assessment_id uuid not null references public.assessments (id) on delete cascade,
  position      smallint not null check (position > 0),
  section       text not null default '',
  exercise_id   uuid not null references public.exercises (id),
  primary key (assessment_id, position),
  unique (assessment_id, exercise_id)
);

-- Kiểm duyệt và phát hành ------------------------------------------------------------------------
create table public.content_reviews (
  id             uuid primary key default gen_random_uuid(),
  entity         public.content_entity not null,
  entity_id      uuid not null,
  entity_version integer not null check (entity_version > 0),
  reviewer_id    uuid references public.profiles (id) on delete set null,
  decision       text not null check (decision in ('approved', 'changes_requested')),
  note           text not null default '',
  created_at     timestamptz not null default now()
);

create table public.content_releases (
  id           uuid primary key default gen_random_uuid(),
  version      text not null unique,          -- 2027.02.1
  channel      text not null check (channel in ('beta', 'stable')),
  notes_vi     text not null default '',
  published_at timestamptz,
  created_at   timestamptz not null default now()
);

create table public.content_packs (           -- gói tải về để học ngoại tuyến, bất biến theo sha256
  id           uuid primary key default gen_random_uuid(),
  release_id   uuid not null references public.content_releases (id) on delete cascade,
  code         text not null,                 -- lesson:hsk1-01, dictionary, strokes:07
  lesson_id    uuid references public.lessons (id),
  storage_path text not null,
  sha256       text not null check (sha256 ~ '^[0-9a-f]{64}$'),
  bytes        integer not null check (bytes > 0),
  unique (release_id, code)
);

-- Chỉ mục: tra từ điển và khóa ngoại -------------------------------------------------------------
create index words_hanzi_trgm          on public.words using gin (hanzi extensions.gin_trgm_ops);
create index words_pinyin_trgm         on public.words using gin (pinyin_plain extensions.gin_trgm_ops);
create index senses_meaning_trgm       on public.word_senses using gin (meaning_plain extensions.gin_trgm_ops);
create index words_level_idx           on public.words (level_id, syllabus_no);
create index words_source_idx          on public.words (source_code);
create index modules_level_idx         on public.modules (level_id);
create index characters_read_idx       on public.characters (read_level);
create index characters_write_idx      on public.characters (write_level);
create index characters_source_idx     on public.characters (source_code);
create index word_characters_char_idx  on public.word_characters (char);
create index sentences_level_idx       on public.sentences (level_id);
create index sentences_source_idx      on public.sentences (source_code);
create index tokens_word_idx           on public.sentence_tokens (word_id);
create index word_examples_sent_idx    on public.word_examples (sentence_id);
create index grammar_level_idx         on public.grammar_points (level_id);
create index grammar_source_idx        on public.grammar_points (source_code);
create index grammar_examples_sent_idx on public.grammar_examples (sentence_id);
create index mistakes_grammar_idx      on public.grammar_mistakes (grammar_id);
create index mistakes_sentence_idx     on public.grammar_mistakes (sentence_id);
create index passages_level_idx        on public.passages (level_id, kind);
create index passages_source_idx       on public.passages (source_code);
create index passage_lines_sent_idx    on public.passage_lines (sentence_id);
create index audio_word_idx            on public.audio_assets (word_id) where word_id is not null;
create index audio_sentence_idx        on public.audio_assets (sentence_id) where sentence_id is not null;
create index audio_passage_idx         on public.audio_assets (passage_id) where passage_id is not null;
create index audio_syllable_idx        on public.audio_assets (syllable) where syllable is not null;
create index audio_source_idx          on public.audio_assets (source_code);
create index exercises_lesson_idx      on public.exercises (lesson_id, sort);
create index exercises_level_idx       on public.exercises (level_id, skill);
create index targets_word_idx          on public.exercise_targets (word_id) where word_id is not null;
create index targets_grammar_idx       on public.exercise_targets (grammar_id) where grammar_id is not null;
create index scenarios_level_idx       on public.tutor_scenarios (level_id);
create index prompts_level_idx         on public.writing_prompts (level_id);
create index lesson_words_word_idx     on public.lesson_words (word_id);
create index lesson_sentences_sent_idx on public.lesson_sentences (sentence_id);
create index lesson_grammar_gram_idx   on public.lesson_grammar (grammar_id);
create index lesson_passages_pass_idx  on public.lesson_passages (passage_id);
create index speaking_sentence_idx     on public.speaking_tasks (sentence_id);
create index speaking_passage_idx      on public.speaking_tasks (passage_id);
create index speaking_scenario_idx     on public.speaking_tasks (scenario_id);
create index review_items_word_idx     on public.lesson_review_items (word_id);
create index review_items_grammar_idx  on public.lesson_review_items (grammar_id);
create index assessments_level_idx     on public.assessments (level_id, kind);
create index assessments_lesson_idx    on public.assessments (lesson_id);
create index assessments_unit_idx      on public.assessments (unit_id);
create index assessment_items_ex_idx   on public.assessment_items (exercise_id);
create index reviews_entity_idx        on public.content_reviews (entity, entity_id, entity_version);
create index reviews_reviewer_idx      on public.content_reviews (reviewer_id);
create index packs_lesson_idx          on public.content_packs (lesson_id);
