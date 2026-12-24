-- 01 · Nền: phần mở rộng, kiểu dữ liệu, người dùng.
create extension if not exists pg_trgm with schema extensions;

-- `public`  : bảng có RLS.   `private`: hàm nội bộ, quyền, sổ chi phí; người học không có quyền đọc bảng.
create schema if not exists private;
revoke all on schema private from public;

create type public.content_status   as enum ('draft', 'checked', 'beta', 'published', 'retired');
create type public.skill            as enum ('pronunciation', 'vocabulary', 'characters', 'grammar', 'listening', 'speaking', 'reading', 'writing');
create type public.lesson_part      as enum ('objectives', 'vocabulary', 'examples', 'grammar', 'audio', 'exercises', 'speaking', 'review', 'assessment');
create type public.exercise_purpose as enum ('practice', 'assessment');
create type public.exercise_type    as enum (
  'choice', 'multi_choice', 'true_false', 'match', 'order_words', 'fill_blank', 'type_pinyin', 'type_hanzi',
  'listen_choice', 'dictation', 'tone_choice', 'speak_repeat', 'speak_answer', 'handwrite', 'translate', 'short_answer');
create type public.content_entity   as enum ('word', 'sentence', 'grammar', 'passage', 'lesson', 'assessment', 'scenario', 'writing_prompt');

-- Người dùng: một hàng cho mỗi tài khoản Supabase Auth. Xóa tài khoản là xóa sạch mọi bảng tham chiếu.
create table public.profiles (
  id           uuid primary key references auth.users (id) on delete cascade,
  display_name text not null default '' check (char_length(display_name) <= 80),
  locale       text not null default 'vi',
  timezone     text not null default 'Asia/Ho_Chi_Minh',
  created_at   timestamptz not null default now(),
  updated_at   timestamptz not null default now()
);

-- Quyền và kênh nội dung: chỉ máy chủ sửa được, nên nằm ngoài `public`.
create table private.user_access (
  user_id uuid primary key references public.profiles (id) on delete cascade,
  roles   text[] not null default '{}' check (roles <@ array['admin', 'reviewer', 'editor']),
  channel text   not null default 'stable' check (channel in ('stable', 'beta')),
  plan    text   not null default 'personal'
);

-- Tổng đài đồng bộ: mỗi người một bộ đếm tăng dần. Khóa hàng này giữ thứ tự ghi của từng người.
create table private.sync_state (
  user_id uuid primary key references public.profiles (id) on delete cascade,
  version bigint not null default 0
);

-- Bật tắt tính năng và cấu hình công khai (phiên bản tối thiểu…). `value` có "channel": "beta" là chỉ mở cho kênh thử. Không chứa bí mật.
create table public.feature_flags (
  key        text primary key,
  enabled    boolean not null default false,
  value      jsonb not null default '{}',
  note_vi    text not null default '',
  updated_at timestamptz not null default now()
);

-- Việc nền cần làm lại được khi lỗi: xóa tệp ghi âm, xóa tài khoản, xuất dữ liệu.
create table private.jobs (
  id         bigint generated always as identity primary key,
  kind       text not null check (kind in ('purge_recording', 'delete_account', 'export_data', 'grade_writing')),
  payload    jsonb not null default '{}',
  run_after  timestamptz not null default now(),
  attempts   smallint not null default 0,
  last_error text,
  done_at    timestamptz,
  created_at timestamptz not null default now()
);
create index jobs_pending_idx on private.jobs (run_after) where done_at is null;
