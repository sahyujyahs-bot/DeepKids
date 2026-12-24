-- DeepKids database. Run once in Supabase: Dashboard -> SQL Editor -> New query -> paste -> Run.
-- Safe to run again: everything is "if not exists" / "or replace".

-- 1. Each family's private documents (plan, progress, answers, routines, settings).
--    The app saves one JSON document per path, e.g. data/users/<user id>/acct_<phone>.
create table if not exists public.docs (
  path        text primary key,
  owner       uuid not null references auth.users(id) on delete cascade default auth.uid(),
  data        jsonb not null default '{}'::jsonb,
  updated_at  timestamptz not null default now()
);
create index if not exists docs_owner on public.docs(owner);
alter table public.docs enable row level security;
drop policy if exists "own docs" on public.docs;
create policy "own docs" on public.docs for all to authenticated
  using (owner = auth.uid())
  with check (owner = auth.uid() and path like 'data/users/' || auth.uid()::text || '/%');

-- 2. Shared library: topics one family explores are saved for every family; searches help us see what's wanted.
create table if not exists public.shared (
  id          text not null,
  coll        text not null check (coll in ('topics','searches')),
  data        jsonb not null,
  by_user     uuid default auth.uid() references auth.users(id) on delete set null,
  created_at  timestamptz not null default now(),
  primary key (coll, id)
);
alter table public.shared enable row level security;
drop policy if exists "read shared" on public.shared;
drop policy if exists "add shared" on public.shared;
drop policy if exists "edit own shared" on public.shared;
create policy "read shared" on public.shared for select to authenticated using (coll = 'topics');
create policy "add shared" on public.shared for insert to authenticated with check (by_user = auth.uid());
create policy "edit own shared" on public.shared for update to authenticated using (by_user = auth.uid()) with check (by_user = auth.uid());

-- 3. Claude use per family per day (written only by the server function, never by the app).
create table if not exists public.ai_usage (
  user_id     uuid not null references auth.users(id) on delete cascade,
  day         date not null,
  calls       int not null default 0,
  in_tokens   bigint not null default 0,
  out_tokens  bigint not null default 0,
  primary key (user_id, day)
);
alter table public.ai_usage enable row level security;   -- no policies: the app can't read or write it

-- 4. Optional invite list (used when the function's INVITE_ONLY secret is "true").
create table if not exists public.invites (
  email       text primary key,
  note        text,
  added_at    timestamptz not null default now()
);
alter table public.invites enable row level security;    -- no policies: manage it in the dashboard

-- 5. Photos and files: a private bucket; each family can only reach its own folder (<user id>/...).
insert into storage.buckets (id, name, public, file_size_limit, allowed_mime_types)
values ('uploads', 'uploads', false, 20971520, array['image/jpeg','image/png','image/webp','image/gif','image/heic','image/heif','application/pdf','audio/mp4','audio/webm','audio/ogg'])
on conflict (id) do update set public = false, file_size_limit = 20971520,
  allowed_mime_types = array['image/jpeg','image/png','image/webp','image/gif','image/heic','image/heif','application/pdf','audio/mp4','audio/webm','audio/ogg'];
drop policy if exists "own uploads read" on storage.objects;
drop policy if exists "own uploads add" on storage.objects;
drop policy if exists "own uploads remove" on storage.objects;
create policy "own uploads read" on storage.objects for select to authenticated
  using (bucket_id = 'uploads' and (storage.foldername(name))[1] = auth.uid()::text);
create policy "own uploads add" on storage.objects for insert to authenticated
  with check (bucket_id = 'uploads' and (storage.foldername(name))[1] = auth.uid()::text);
create policy "own uploads remove" on storage.objects for delete to authenticated
  using (bucket_id = 'uploads' and (storage.foldername(name))[1] = auth.uid()::text);

-- 6. Who may use which table through the app (row-level security above still limits each family to its own rows)
grant select, insert, update, delete on public.docs to authenticated;
grant select, insert, update on public.shared to authenticated;
revoke all on public.docs, public.shared, public.ai_usage, public.invites from anon;
revoke all on public.ai_usage, public.invites from authenticated;

-- 7. A simple view for you (dashboard only): families, last active, Claude use this month.
create or replace view public.admin_families with (security_invoker = true) as
select u.email,
       u.created_at as joined,
       (select max(d.updated_at) from public.docs d where d.owner = u.id) as last_saved,
       (select coalesce(sum(a.calls), 0) from public.ai_usage a where a.user_id = u.id and a.day >= date_trunc('month', now())::date) as claude_calls_this_month,
       (select coalesce(sum(a.in_tokens), 0) from public.ai_usage a where a.user_id = u.id and a.day >= date_trunc('month', now())::date) as in_tokens_this_month,
       (select coalesce(sum(a.out_tokens), 0) from public.ai_usage a where a.user_id = u.id and a.day >= date_trunc('month', now())::date) as out_tokens_this_month
from auth.users u;
revoke all on public.admin_families from anon, authenticated;

-- 8. DeepKids Plus: who has Plus until when (written by the payment function; each family can read its own)
create table if not exists public.plans (
  user_id     uuid primary key references auth.users(id) on delete cascade,
  plan        text not null default 'plus',
  valid_until timestamptz not null,
  updated_at  timestamptz not null default now()
);
alter table public.plans enable row level security;
drop policy if exists "read own plan" on public.plans;
create policy "read own plan" on public.plans for select to authenticated using (user_id = auth.uid());
revoke all on public.plans from anon, authenticated;
grant select on public.plans to authenticated;

-- 9. Razorpay orders and payments (server function only)
create table if not exists public.payments (
  order_id    text primary key,
  user_id     uuid not null references auth.users(id) on delete cascade,
  amount      int not null,           -- paise
  currency    text not null default 'INR',
  months      int not null,
  status      text not null default 'created',   -- created | paid
  payment_id  text,
  created_at  timestamptz not null default now(),
  paid_at     timestamptz
);
alter table public.payments enable row level security;   -- no policies: the app can't read or write it
revoke all on public.payments from anon, authenticated;

-- 10. Membership and AI credits (written only by the payment and Claude functions; each family can read its own)
--   plans:      trial_ends = the end of the free week (set on a family's first visit); valid_until = the end of paid membership
--   ai_credits: one credit per Claude call, bought in top-up packs
alter table public.plans add column if not exists trial_ends timestamptz;
alter table public.plans alter column valid_until drop not null;
alter table public.plans alter column plan set default 'member';
alter table public.payments add column if not exists kind text not null default 'member';   -- member | ai
alter table public.payments add column if not exists credits int;                              -- for kind = ai
alter table public.payments alter column months set default 0;
create table if not exists public.ai_credits (
  user_id    uuid primary key references auth.users(id) on delete cascade,
  credits    int not null default 0 check (credits >= 0),
  updated_at timestamptz not null default now()
);
alter table public.ai_credits enable row level security;
drop policy if exists "read own credits" on public.ai_credits;
create policy "read own credits" on public.ai_credits for select to authenticated using (user_id = auth.uid());
revoke all on public.ai_credits from anon, authenticated;
grant select on public.ai_credits to authenticated;
-- takes one credit; returns what is left, or -1 when there is none
create or replace function public.use_ai_credit(p_user uuid) returns int language plpgsql security definer set search_path = public as $$
declare left_ int;
begin
  update public.ai_credits set credits = credits - 1, updated_at = now() where user_id = p_user and credits > 0 returning credits into left_;
  return coalesce(left_, -1);
end $$;
-- takes more credits after a call that cost more than one (a long answer, a PDF); never below zero; returns what is left
create or replace function public.take_ai_credits(p_user uuid, p_n int) returns int language plpgsql security definer set search_path = public as $$
declare left_ int;
begin
  update public.ai_credits set credits = greatest(credits - p_n, 0), updated_at = now() where user_id = p_user returning credits into left_;
  return coalesce(left_, 0);
end $$;
-- adds credits (a top-up, or the one given back when a call fails); returns the new total
create or replace function public.add_ai_credits(p_user uuid, p_n int) returns int language plpgsql security definer set search_path = public as $$
declare total int;
begin
  insert into public.ai_credits (user_id, credits) values (p_user, p_n)
  on conflict (user_id) do update set credits = public.ai_credits.credits + p_n, updated_at = now() returning credits into total;
  return total;
end $$;
revoke all on function public.use_ai_credit(uuid), public.add_ai_credits(uuid, int), public.take_ai_credits(uuid, int) from public, anon, authenticated;
grant execute on function public.use_ai_credit(uuid), public.add_ai_credits(uuid, int), public.take_ai_credits(uuid, int) to service_role;

-- 11. Subscriptions: membership renews by itself (Razorpay Subscriptions); written only by the payment function
create table if not exists public.subscriptions (
  user_id                  uuid primary key references auth.users(id) on delete cascade,
  razorpay_subscription_id text not null unique,
  plan_key                 text not null,                 -- '1m', '12m'
  status                   text not null default 'created', -- created | authenticated | active | pending | halted | cancelled | completed | paused
  current_end              timestamptz,                   -- the end of the period paid for
  cancel_at_period_end     boolean not null default false,
  created_at               timestamptz not null default now(),
  updated_at               timestamptz not null default now()
);
alter table public.subscriptions enable row level security;
drop policy if exists "read own subscription" on public.subscriptions;
create policy "read own subscription" on public.subscriptions for select to authenticated using (user_id = auth.uid());
revoke all on public.subscriptions from anon, authenticated;
grant select on public.subscriptions to authenticated;
-- the Razorpay plan made for each price (the payment function makes it the first time a price is used)
create table if not exists public.billing_plans (
  plan_key         text primary key,
  months           int not null,
  amount           int not null,        -- paise
  razorpay_plan_id text not null,
  updated_at       timestamptz not null default now()
);
alter table public.billing_plans enable row level security;
revoke all on public.billing_plans from anon, authenticated;

-- ---------- content edits: the owner rewrites any text in the app ----------
-- After running this, add yourself as an editor (use the Google email you sign in with):
--   insert into public.editors (email) values ('you@example.com');
create table if not exists public.editors (
  email text primary key
);
alter table public.editors enable row level security;
drop policy if exists "see own editor row" on public.editors;
create policy "see own editor row" on public.editors for select to authenticated
  using (lower(email) = lower(auth.jwt() ->> 'email'));

create table if not exists public.content_edits (
  k text primary key,           -- the original text as the app shows it
  t text not null,              -- the replacement text
  updated_at timestamptz not null default now()
);
alter table public.content_edits enable row level security;
drop policy if exists "everyone reads edits" on public.content_edits;
drop policy if exists "editors write edits" on public.content_edits;
create policy "everyone reads edits" on public.content_edits for select to authenticated using (true);
create policy "editors write edits" on public.content_edits for all to authenticated
  using (exists (select 1 from public.editors e where lower(e.email) = lower(auth.jwt() ->> 'email')))
  with check (exists (select 1 from public.editors e where lower(e.email) = lower(auth.jwt() ->> 'email')));

-- 10. Topics families searched for that DeepKids has no lesson on (the "Write this lesson for me" and "Ask DeepKids to write it" buttons).
-- One row per family and topic. status goes searched -> mini (a quick lesson was written for them) -> requested (they asked for the full
-- lesson, which is written first) -> ready (published). Rows are added and changed only by the edge function unit-request.
create table if not exists public.topic_gaps (
  id           uuid primary key default gen_random_uuid(),
  user_id      uuid not null references auth.users(id) on delete cascade,
  topic        text not null,
  topic_key    text not null,                          -- the topic in lower case without punctuation, to count the same search together
  subj         text,
  level        int,
  status       text not null default 'searched',       -- searched | mini | requested | ready
  searches     int not null default 1,
  lesson       jsonb,                                  -- the quick lesson the family was shown, if there was one
  unit_id      text,                                   -- set when the full lesson is published
  first_seen   timestamptz not null default now(),
  last_seen    timestamptz not null default now(),
  requested_at timestamptz,
  ready_at     timestamptz,
  unique (user_id, topic_key)
);
alter table public.topic_gaps enable row level security;
create policy "own topics are readable" on public.topic_gaps for select using (auth.uid() = user_id);  -- writes only through the function
-- What to write next: the topics families search for most, requested ones first
-- select topic_key, max(topic) as topic, count(*) as families, sum(searches) as searches,
--        bool_or(status = 'requested') as requested, bool_or(status = 'mini') as mini
--   from public.topic_gaps where status <> 'ready' group by topic_key
--  order by bool_or(status = 'requested') desc, families desc;

-- 11. What families ask IAm: the question and his answer, kept for the family to read and delete, and as totals for DeepKids
-- (which topics families ask about). Added by the claude edge function when the app sends a log; the family can read and delete its own rows.
create table if not exists public.iam_chats (
  id          uuid primary key default gen_random_uuid(),
  user_id     uuid not null references auth.users(id) on delete cascade,
  created_at  timestamptz not null default now(),
  place       text,            -- where in the app they opened IAm
  question    text not null,
  answer      text
);
alter table public.iam_chats enable row level security;
create policy "own chats are readable" on public.iam_chats for select using (auth.uid() = user_id);
create policy "own chats can be deleted" on public.iam_chats for delete using (auth.uid() = user_id);
-- What families ask about most, as totals (no names):
-- select left(lower(question), 60) as asked, count(*) as times, count(distinct user_id) as families
--   from public.iam_chats group by 1 order by families desc, times desc limit 50;

-- Showcases: a parent picks photos of the child's work and gets a private link (app.deepkids.in/show/#<token>) to send to family.
-- A row says which of the parent's own photos the link shows. Only the parent can add, see or remove their rows. The page
-- reads a showcase through the function "showcase", which knows the token and hands out links to the photos that last an hour.
create table if not exists public.showcases (
  token      text primary key check (length(token) >= 20),
  owner      uuid not null default auth.uid() references auth.users(id) on delete cascade,
  title      text not null,
  child      text,
  items      jsonb not null,                           -- [{ id: "<owner>/<file>", cap: "what the photo is" }]
  created_at timestamptz not null default now()
);
alter table public.showcases enable row level security;
drop policy if exists "own showcases are readable" on public.showcases;
drop policy if exists "own showcases can be added" on public.showcases;
drop policy if exists "own showcases can be removed" on public.showcases;
create policy "own showcases are readable" on public.showcases for select to authenticated using (owner = auth.uid());
create policy "own showcases can be added" on public.showcases for insert to authenticated with check (owner = auth.uid());
create policy "own showcases can be removed" on public.showcases for delete to authenticated using (owner = auth.uid());
revoke all on public.showcases from anon;
grant select, insert, delete on public.showcases to authenticated;

-- what a thing the family owns is, found on the web once and kept (edge function lookup); only the server reads it
create table if not exists public.item_lookups (
  q text primary key,
  result jsonb not null,
  created_at timestamptz not null default now()
);
alter table public.item_lookups enable row level security;

-- What each signed-in family opens and for how long, so the founder can see how a new sign-up used the app.
-- One row per screen opened (kind 'screen', name = the screen, unit, lesson, board or track) and one per time the app
-- goes to the background (kind 'time', seconds on screen). Nothing the family typed is stored. A family can add rows
-- for itself and cannot read them back; only the founder reads them (with the service key or the SQL editor).
create table if not exists public.visits (
  id      bigint generated always as identity primary key,
  user_id uuid not null default auth.uid() references auth.users(id) on delete cascade,
  visit   text not null,                                   -- one per opening of the app, so a stay can be followed
  at      timestamptz not null default now(),
  kind    text not null check (kind in ('screen', 'time')),
  name    text,
  seconds integer
);
create index if not exists visits_user_at on public.visits (user_id, at);
alter table public.visits enable row level security;
drop policy if exists "own visits can be added" on public.visits;
create policy "own visits can be added" on public.visits for insert to authenticated with check (user_id = auth.uid());
revoke all on public.visits from anon;
grant insert on public.visits to authenticated;
-- One family's stay: select at, kind, name, seconds from public.visits
--   where user_id = (select id from auth.users where email = '<their email>') order by at;

-- 12. Where each family's AI credits went: one row per AI call, written by the claude edge function (what it was for and what it cost,
-- never the words); a family can read its own rows.
create table if not exists public.ai_ledger (
  id         bigint generated always as identity primary key,
  user_id    uuid not null references auth.users(id) on delete cascade,
  at         timestamptz not null default now(),
  kind       text not null,           -- tutor, iam, or other
  place      text not null default '', -- the unit for a lesson, or what the call was for
  credits    int  not null,
  in_tokens  int  not null default 0,
  out_tokens int  not null default 0,
  model      text not null default ''
);
create index if not exists ai_ledger_user_at on public.ai_ledger (user_id, at desc);
alter table public.ai_ledger enable row level security;
create policy "own ledger is readable" on public.ai_ledger for select using (auth.uid() = user_id);
revoke all on public.ai_ledger from anon;
revoke insert, update, delete on public.ai_ledger from authenticated;

-- 13. AI Tutor credits: their own wallet, apart from the AI credits for doubts, notes checking and the like.
-- IAm's replies and his voice are charged by what they really cost, so a part of a credit not yet charged is kept in tutor_owed.
create table if not exists public.tutor_credits (
  user_id uuid primary key references auth.users(id) on delete cascade,
  credits int not null default 0,
  updated_at timestamptz not null default now()
);
create table if not exists public.tutor_owed (
  user_id uuid primary key references auth.users(id) on delete cascade,
  part real not null default 0
);
alter table public.tutor_credits enable row level security;
alter table public.tutor_owed enable row level security;
create policy "own tutor credits are readable" on public.tutor_credits for select using (auth.uid() = user_id);
revoke all on public.tutor_credits from anon;
revoke insert, update, delete on public.tutor_credits from authenticated;
revoke all on public.tutor_owed from anon, authenticated;
alter table public.ai_ledger alter column credits type numeric(10,2);

create or replace function public.add_tutor_credits(p_user uuid, p_n integer)
returns integer language plpgsql security definer set search_path to 'public' as $$
declare total int;
begin
  insert into public.tutor_credits (user_id, credits) values (p_user, p_n)
  on conflict (user_id) do update set credits = public.tutor_credits.credits + p_n, updated_at = now() returning credits into total;
  return total;
end $$;

-- charge p_amt credits (a part of one is fine): whole credits are taken, the rest is kept for next time; returns the credits left
create or replace function public.charge_tutor(p_user uuid, p_amt real)
returns integer language plpgsql security definer set search_path to 'public' as $$
declare owed real; due int; left_ int;
begin
  insert into public.tutor_owed (user_id, part) values (p_user, p_amt)
  on conflict (user_id) do update set part = public.tutor_owed.part + p_amt returning part into owed;
  due := floor(owed);
  if due > 0 then
    update public.tutor_owed set part = part - due where user_id = p_user;
    update public.tutor_credits set credits = greatest(credits - due, 0), updated_at = now() where user_id = p_user returning credits into left_;
  else
    select credits into left_ from public.tutor_credits where user_id = p_user;
  end if;
  return coalesce(left_, 0);
end $$;
revoke all on function public.add_tutor_credits(uuid, integer) from public, anon, authenticated;
revoke all on function public.charge_tutor(uuid, real) from public, anon, authenticated;

-- 14. Google Calendar link: the long-lasting key Google gives a family that links its calendar (read only). Only the gcal function reads it.
create table if not exists public.gcal_links (
  user_id uuid primary key references auth.users on delete cascade,
  refresh_token text not null,
  updated_at timestamptz not null default now()
);
alter table public.gcal_links enable row level security;
revoke all on public.gcal_links from anon, authenticated;
