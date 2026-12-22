-- The founder's dashboard (app.deepkids.in/dashboard): what it needs in the database. Safe to run again.
-- schema.sql comes first: the tables visits, topic_gaps, ai_ledger, payments, subscriptions, plans, docs and editors are made there.

-- 1. The app also notes a few things that happened (kind 'event'), beside the screens opened:
--      setup:open, setup:done     a new family opened set-up, and finished it
--      Unit done: <title>         a whole unit finished (the same words as the screen "Unit: <title>", so the two can be paired)
--      Lesson done: <key>         a whole board chapter finished (as "Lesson: <key>")
--      paywall:open, pay:start    the "free week is over" page was shown; a plan was chosen and the payment window opened
--    Nothing the family typed is ever in them.
alter table public.visits drop constraint if exists visits_kind_check;
alter table public.visits add constraint visits_kind_check check (kind in ('screen', 'time', 'event'));
create index if not exists visits_at on public.visits (at);
-- Someone trying the app without signing in has no account, so only three things are counted, with nothing that says who it was
alter table public.visits alter column user_id drop not null;
drop policy if exists "guests are counted" on public.visits;
create policy "guests are counted" on public.visits for insert to anon
  with check (user_id is null and kind = 'event' and name in ('guest:start', 'setup:open', 'setup:done') and seconds is null and length(visit) <= 40);
grant insert (visit, kind, name) on public.visits to anon;

-- 2. Who may open the dashboard: a yes beside a name in the list of editors. Whoever is on the list when this first runs gets it;
--    an editor added later does not, until the founder says so:  update public.editors set dashboard = true where email = '…';
do $$ begin
  if not exists (select 1 from information_schema.columns where table_schema = 'public' and table_name = 'editors' and column_name = 'dashboard') then
    alter table public.editors add column dashboard boolean not null default false;
    update public.editors set dashboard = true;
  end if;
end $$;

-- 3. Every number on the page, in one answer. It reads all families' rows, so it checks who is asking before anything else.
--    Families are numbered in the order they joined: no names, emails, child details or anything written to IAm leave the database.
--    p_days: how many days back, today included. p_mine: count the asker's own account too (left out unless asked for).
create or replace function public.founder_stats(p_days int default 30, p_mine boolean default false)
returns jsonb language plpgsql stable security definer set search_path = '' as $$
declare
  me uuid := auth.uid();
  tz constant text := 'Asia/Kolkata';
  today date := (now() at time zone tz)::date;
  d0 date := today - (least(greatest(coalesce(p_days, 30), 1), 366) - 1);
  t0 timestamptz := d0::timestamp at time zone tz;
  out jsonb;
begin
  if me is null or not exists (
    select 1 from auth.users u join public.editors e on lower(e.email) = lower(u.email)
    where u.id = me and u.email_confirmed_at is not null and e.dashboard
  ) then raise exception 'not allowed' using errcode = '42501'; end if;

  with
  fam0 as (
    select u.id, u.created_at, (u.created_at at time zone tz)::date as joined, row_number() over (order by u.created_at, u.id) as no from auth.users u
  ),
  fam as (select * from fam0 where p_mine or id <> me),
  -- what each family's saved plan says: set-up done, and the days with a lesson in the diary (this reaches back before visits were kept)
  plan as (
    select d.owner as id, bool_or(d.data -> 'setup' = 'true'::jsonb) as setup
    from public.docs d join fam f on f.id = d.owner where d.path like '%/acct\_%' group by 1
  ),
  diary as (
    select distinct d.owner as id, (l ->> 'date')::date as day
    from public.docs d join fam f on f.id = d.owner
    cross join lateral jsonb_array_elements(case when jsonb_typeof(d.data -> 'log') = 'array' then d.data -> 'log' else '[]'::jsonb end) l
    where d.path like '%/acct\_%' and l ->> 'date' ~ '^20\d\d-[01]\d-[0-3]\d$' and coalesce(l ->> 'kind', '') <> 'skipped'
  ),
  v as (
    select x.*, (x.at at time zone tz)::date as day from public.visits x join fam f on f.id = x.user_id
  ),
  vp as (select * from v where at >= t0),
  seen as (select user_id as id, day from v union select id, day from diary where day <= today),
  member as (select user_id as id from public.subscriptions where status in ('authenticated', 'active', 'pending')),
  -- what each AI call cost us, in rupees. The prices are those in functions/claude/index.ts (PRICE): change both together.
  -- The voice is charged by the second, so its cost is its credits at INR 2 each
  ai as (
    select l.user_id as id, l.kind, l.credits,
      case when l.kind = 'voice' then l.credits * 2
           when l.model like 'claude-haiku%' and l.in_tokens > 100000 then (l.in_tokens * 0.5 + l.out_tokens * 2.5) / 1e6 * 90
           when l.model like 'claude-haiku%' then (l.in_tokens * 0.1 + l.out_tokens * 0.5) / 1e6 * 90
           when l.model like 'claude-opus%' then (l.in_tokens * 4 + l.out_tokens * 20) / 1e6 * 90
           else (l.in_tokens * 2 + l.out_tokens * 10) / 1e6 * 90 end as inr
    from public.ai_ledger l join fam f on f.id = l.user_id where l.at >= t0
  ),
  one as (
    select f.no, f.id, f.joined,
      coalesce(p.setup, false) as setup,
      (select max(s.day) from seen s where s.id = f.id) as last,
      (select count(*) from seen s where s.id = f.id) as days_ever,
      (select count(*) from seen s where s.id = f.id and s.day >= d0) as days,
      (select coalesce(sum(vp.seconds), 0) from vp where vp.user_id = f.id and vp.kind = 'time') as secs,
      (select count(distinct vp.name) from vp where vp.user_id = f.id and vp.kind = 'screen' and (vp.name like 'Unit: %' or vp.name like 'Lesson: %')) as opened,
      (select count(distinct vp.name) from vp where vp.user_id = f.id and vp.kind = 'event' and (vp.name like 'Unit done: %' or vp.name like 'Lesson done: %')) as finished,
      exists (select 1 from v where v.user_id = f.id and v.kind = 'screen' and (v.name like 'Unit: %' or v.name like 'Lesson: %'))
        or exists (select 1 from diary y where y.id = f.id) as lesson,
      exists (select 1 from member m where m.id = f.id) as member,
      pl.trial_ends,
      (select coalesce(sum(ai.inr), 0) from ai where ai.id = f.id) as ai_inr
    from fam f left join plan p on p.id = f.id left join public.plans pl on pl.user_id = f.id
  )
  select jsonb_build_object(
    'from', d0, 'to', today,
    'visits_since', (select min(day) from v),
    'events_since', (select min((x.at at time zone tz)::date) from public.visits x where x.kind = 'event'),
    'families', (select count(*) from one),
    'joined', (select count(*) from one where joined >= d0),
    'active', (select count(*) from one where days > 0),
    'back', (select count(*) from one where days > 1),
    'members', (select count(*) from one where member),
    'in_trial', (select count(*) from one where not member and trial_ends > now()),
    'lapsed', (select count(*) from one where not member and trial_ends <= now()),
    'paid_inr', (select coalesce(sum(p.amount), 0) / 100.0 from public.payments p join fam f on f.id = p.user_id where p.status = 'paid' and p.paid_at >= t0),
    'ai_inr', (select coalesce(round(sum(inr)::numeric, 2), 0) from ai),
    'ai_kinds', (select coalesce(jsonb_agg(jsonb_build_object('kind', kind, 'calls', n, 'inr', inr) order by inr desc), '[]') from
      (select kind, count(*) n, round(sum(inr)::numeric, 2) inr from ai group by kind) q),
    'days', (select jsonb_agg(jsonb_build_object('day', g::date,
        'active', (select count(distinct s.id) from seen s where s.day = g::date),
        'joined', (select count(*) from one where joined = g::date),
        'mins', (select round(coalesce(sum(vp.seconds), 0) / 60.0) from vp where vp.day = g::date)) order by g)
      from generate_series(d0, today, interval '1 day') g),
    -- the families who joined in these days, and how far each got
    'steps', (select jsonb_build_object('joined', count(*), 'setup', count(*) filter (where setup), 'lesson', count(*) filter (where setup and lesson),
        'back', count(*) filter (where setup and lesson and days_ever > 1), 'member', count(*) filter (where member)) from one where joined >= d0),
    'setup_seen', (select count(distinct user_id) from vp where kind = 'event' and name = 'setup:open'),
    'paywall', (select count(distinct user_id) from vp where kind = 'event' and name = 'paywall:open'),
    'pay_start', (select count(distinct user_id) from vp where kind = 'event' and name = 'pay:start'),
    'guests', (select jsonb_build_object('start', count(distinct visit) filter (where name = 'guest:start'), 'setup', count(distinct visit) filter (where name = 'setup:done'))
      from public.visits where user_id is null and at >= t0),
    'lessons', (select coalesce(jsonb_agg(to_jsonb(q) order by q.families desc, q.opens desc, q.name), '[]') from (
      select regexp_replace(name, '^(Unit|Lesson)( done)?: ', '') as name,
        count(distinct user_id) filter (where kind = 'screen') as families, count(*) filter (where kind = 'screen') as opens,
        count(distinct user_id) filter (where kind = 'event') as finished
      from vp where name ~ '^(Unit|Lesson)( done)?: ' group by 1 order by 2 desc, 3 desc, 1 limit 40) q),
    'screens', (select coalesce(jsonb_agg(to_jsonb(q) order by q.families desc, q.opens desc, q.name), '[]') from (
      select name, count(distinct user_id) as families, count(*) as opens
      from vp where kind = 'screen' and name !~ '^(Unit|Lesson): ' group by 1 order by 2 desc, 3 desc, 1 limit 30) q),
    'searches', (select coalesce(jsonb_agg(to_jsonb(q) order by q.asked desc, q.families desc, q.times desc, q.topic), '[]') from (
      select max(g.topic) as topic, count(*) as families, sum(g.searches) as times, bool_or(g.status = 'requested') as asked
      from public.topic_gaps g join fam f on f.id = g.user_id where g.status <> 'ready' and g.last_seen >= t0
      group by g.topic_key order by 4 desc, 2 desc, 3 desc, 1 limit 40) q),
    'each', (select coalesce(jsonb_agg(jsonb_build_object('no', no, 'joined', joined, 'last', last, 'days', days, 'mins', round(secs / 60.0), 'opened', opened,
        'finished', finished, 'setup', setup, 'ai_inr', round(ai_inr::numeric, 2),
        'plan', case when member then 'member' when trial_ends > now() then 'week' when trial_ends is not null then 'ended' else '' end)
        order by last desc nulls last, no desc), '[]') from one)
  ) into out;
  return out;
end $$;
revoke all on function public.founder_stats(int, boolean) from public, anon;
grant execute on function public.founder_stats(int, boolean) to authenticated;
