-- Nirvana İftar · kurulum (Supabase › SQL Editor'a yapıştırıp Run). Tekrar çalıştırmak güvenlidir.
-- Nirvana İftar · veritabanı (Supabase, Postgres)
-- Tek restoran. Misafirler tabloya doğrudan erişemez; her şey aşağıdaki fonksiyonlardan geçer.
-- Personel Supabase Auth ile giriş yapar; yetki "staff" tablosundaki role göre.

create schema if not exists extensions;
create extension if not exists pgcrypto with schema extensions;

-- ───────────── Tablolar ─────────────
create table if not exists settings(
  id int primary key default 1 check (id = 1),
  data jsonb not null default '{}'::jsonb,
  updated_at timestamptz not null default now()
);

create table if not exists zones(
  code text primary key,
  name jsonb not null default '{}'::jsonb,
  open boolean not null default true,
  sort int not null default 0
);

create table if not exists rtables(
  id int primary key,
  label text not null,
  seats int not null check (seats between 1 and 40),
  zone text not null references zones(code),
  x int not null, y int not null, w int not null, h int not null,
  active boolean not null default true
);

create table if not exists combos(
  id serial primary key,
  ids int[] not null check (array_length(ids, 1) >= 2)
);

create table if not exists menus(
  id uuid primary key default gen_random_uuid(),
  name jsonb not null,
  descr jsonb not null default '{}'::jsonb,
  price_cents int not null check (price_cents >= 0),
  kids boolean not null default false,
  active boolean not null default true,
  sort int not null default 0
);

create table if not exists iftar_times(
  night date primary key,
  iftar time not null
);

create table if not exists guests(
  id uuid primary key default gen_random_uuid(),
  phone text not null unique,
  phone_raw text,
  name text not null default '',
  hit int,                       -- 0 Bey, 1 Hanım, 4 sadece ad
  lang text not null default 'de' check (lang in ('de','tr','en')),
  email text,
  addr jsonb,
  token text unique,             -- kalıcı kişisel link (yalnızca personel görür)
  pin_hash text,
  pin_fail int not null default 0,
  pin_lock_until timestamptz,
  blocked text check (blocked in ('pay','full')),
  block_reason text, block_note text, blocked_at timestamptz, blocked_by text,
  noshows int not null default 0,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now()
);

create table if not exists bookings(
  id uuid primary key default gen_random_uuid(),
  guest_id uuid not null references guests(id) on delete restrict,
  night date not null,
  party int not null check (party between 1 and 80),
  status text not null default 'active' check (status in ('active','cancelled','noshow','seated','released')),
  guest_confirmed boolean not null default false,
  pay_status text not null default 'none' check (pay_status in ('none','wait','paid','refunded')),
  pay_method text check (pay_method in ('card','paypal','iban','cash')),
  amount_cents int not null default 0,
  ref text not null,             -- aynı anda yapılan gece rezervasyonları aynı ödeme koduyla
  due_at timestamptz,
  menu jsonb not null default '{}'::jsonb,   -- {menu_id: adet}
  tables int[] not null default '{}',
  note text,
  source text not null default 'link' check (source in ('link','phone','walkin')),
  pos_booked boolean not null default false,  -- kapora kasaya "Anzahlung" olarak işlendi mi
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now()
);
create index if not exists bookings_night on bookings(night) where status = 'active';
create index if not exists bookings_ref on bookings(ref);
create index if not exists bookings_guest on bookings(guest_id);

create table if not exists payments(
  id uuid primary key default gen_random_uuid(),
  ref text not null,
  provider text not null,
  provider_id text unique,
  amount_cents int not null,
  status text not null,
  created_at timestamptz not null default now(),
  raw jsonb
);

create table if not exists staff(
  user_id uuid primary key references auth.users(id) on delete cascade,
  name text not null default '',
  role text not null check (role in ('owner','lead','waiter'))
);

create table if not exists audit(
  id bigserial primary key,
  at timestamptz not null default now(),
  actor text not null,
  action text not null,
  data jsonb
);

-- ───────────── Güvenlik: tablolara doğrudan erişim kapalı ─────────────
alter table settings enable row level security;
alter table zones enable row level security;
alter table rtables enable row level security;
alter table combos enable row level security;
alter table menus enable row level security;
alter table iftar_times enable row level security;
alter table guests enable row level security;
alter table bookings enable row level security;
alter table payments enable row level security;
alter table staff enable row level security;
alter table audit enable row level security;

revoke all on settings, zones, rtables, combos, menus, iftar_times, guests, bookings, payments, staff, audit from anon, authenticated;

create or replace function staff_role() returns text
language sql stable security definer set search_path = public as $$
  select role from staff where user_id = auth.uid()
$$;

-- Personel canlı güncelleme (Realtime) için rezervasyonları okuyabilir; yazma yalnızca fonksiyonlarla.
grant select on bookings to authenticated;
drop policy if exists staff_read_bookings on bookings;
create policy staff_read_bookings on bookings for select to authenticated using (staff_role() is not null);

-- ───────────── Yardımcılar ─────────────
create or replace function norm_phone(p text) returns text
language plpgsql immutable as $$
declare d text := regexp_replace(coalesce(p,''), '\D', '', 'g');
begin
  if d like '0049%' then d := substr(d, 5);
  elsif d like '49%' and length(d) >= 11 then d := substr(d, 3);
  end if;
  d := regexp_replace(d, '^0+', '');
  if d = '' then return ''; end if;
  return '0' || d;
end $$;

create or replace function new_token() returns text
language sql volatile set search_path = public, extensions as $$
  select translate(encode(gen_random_bytes(18), 'base64'), '+/=', 'xyz')
$$;

create or replace function cfg() returns jsonb
language sql stable security definer set search_path = public as $$
  select coalesce((select data from settings where id = 1), '{}'::jsonb)
$$;

-- Bir gecenin iftar saati: tablodan; yoksa NULL (uygulama hesaplanan saati gösterir)
create or replace function iftar_at(p_night date) returns timestamptz
language sql stable security definer set search_path = public as $$
  select (p_night + coalesce((select iftar from iftar_times where night = p_night), time '18:00')) at time zone 'Europe/Berlin'
$$;

create or replace function ramadan_nights() returns setof date
language sql stable security definer set search_path = public as $$
  select (cfg()->'ramadan'->>'start')::date + g
  from generate_series(0, coalesce((cfg()->'ramadan'->>'nights')::int, 29) - 1) g
$$;

create or replace function night_used(p_night date) returns int
language sql stable security definer set search_path = public as $$
  select coalesce(sum(party), 0)::int from bookings where night = p_night and status in ('active','seated')
$$;

create or replace function capacity() returns int
language sql stable security definer set search_path = public as $$
  select coalesce((cfg()->>'cap')::int,
    (select coalesce(sum(t.seats),0)::int from rtables t join zones z on z.code = t.zone where t.active and z.open))
$$;

-- Kapora: ön sipariş edilen menüler + sipariş vermeyen kişi başına kapora
create or replace function deposit_cents(p_party int, p_menu jsonb) returns int
language plpgsql stable security definer set search_path = public as $$
declare d jsonb := cfg()->'dep'; per int := coalesce((d->>'per_cents')::int, 1000); tot int := 0; q int := 0; k text; v int;
begin
  if p_menu is not null and coalesce((d->>'full')::boolean, true) then
    for k, v in select key, value::int from jsonb_each_text(p_menu) loop
      if v > 0 then
        tot := tot + v * coalesce((select price_cents from menus where id = k::uuid), 0);
        q := q + v;
      end if;
    end loop;
  end if;
  return tot + greatest(0, p_party - q) * per;
end $$;

create or replace function log_it(p_actor text, p_action text, p_data jsonb) returns void
language sql security definer set search_path = public as $$
  insert into audit(actor, action, data) values (p_actor, p_action, p_data)
$$;

-- ───────────── Herkese açık bilgi (müşteri sayfası) ─────────────
create or replace function public_info() returns jsonb
language sql stable security definer set search_path = public as $$
  select jsonb_build_object(
    'restaurant', cfg()->'restaurant',
    'ramadan', cfg()->'ramadan',
    'on', coalesce((cfg()->>'on')::boolean, true),
    'max_party', coalesce((cfg()->>'max_party')::int, 20),
    'guest_table', coalesce((cfg()->>'guest_table')::boolean, true),
    'dep', jsonb_build_object(
       'on', coalesce((cfg()->'dep'->>'on')::boolean, true),
       'per_cents', coalesce((cfg()->'dep'->>'per_cents')::int, 1000),
       'full', coalesce((cfg()->'dep'->>'full')::boolean, true),
       'hours', coalesce((cfg()->'dep'->>'hours')::int, 24),
       'card', coalesce((cfg()->'dep'->>'card')::boolean, false),
       'paypal', coalesce((cfg()->'dep'->>'paypal')::boolean, false),
       'iban', coalesce((cfg()->'dep'->>'iban')::boolean, true)),
    'menus', coalesce((select jsonb_agg(jsonb_build_object('id', id, 'name', name, 'descr', descr, 'price_cents', price_cents, 'kids', kids) order by sort, price_cents desc) from menus where active), '[]'::jsonb),
    'nights', coalesce((select jsonb_agg(jsonb_build_object(
        'night', n,
        'iftar', to_char((select iftar from iftar_times where night = n), 'HH24:MI'),
        'left', greatest(0, capacity() - night_used(n))) order by n) from ramadan_nights() n), '[]'::jsonb)
  )
$$;

-- ───────────── Müşteri: rezervasyon ─────────────
-- Yeni numara: misafir oluşur, kişisel link döner.
-- Kayıtlı numara + doğru link: aynı misafire eklenir.
-- Kayıtlı numara ama link yok: rezervasyon yine alınır, ama kişisel link GÖSTERİLMEZ (personel WhatsApp ile gönderir).
create or replace function guest_book(p_phone text, p_name text, p_party int, p_nights date[], p_menu jsonb default null, p_lang text default 'de', p_token text default null)
returns jsonb language plpgsql volatile security definer set search_path = public, extensions as $$
declare
  ph text := norm_phone(p_phone); g guests; is_new boolean := false; own boolean := false;
  r text := 'NV-' || upper(substr(md5(random()::text), 1, 6)); n date; amt int; need_pay boolean; due timestamptz;
  ids uuid[] := '{}'; bid uuid; dep jsonb := cfg()->'dep';
begin
  if not coalesce((cfg()->>'on')::boolean, true) then raise exception 'closed'; end if;
  if length(ph) < 7 then raise exception 'phone'; end if;
  if coalesce(trim(p_name), '') = '' then raise exception 'name'; end if;
  if p_party is null or p_party < 1 or p_party > coalesce((cfg()->>'max_party')::int, 20) then raise exception 'party'; end if;
  if p_nights is null or array_length(p_nights, 1) is null then raise exception 'nights'; end if;
  if p_lang not in ('de','tr','en') then p_lang := 'de'; end if;

  select * into g from guests where phone = ph for update;
  if not found then
    insert into guests(phone, phone_raw, name, lang, token) values (ph, p_phone, trim(p_name), p_lang, new_token()) returning * into g;
    is_new := true; own := true;
  else
    own := p_token is not null and g.token = p_token;
  end if;
  if g.blocked = 'full' then raise exception 'call'; end if;

  need_pay := coalesce((dep->>'on')::boolean, true) or g.blocked = 'pay';
  amt := case when need_pay then deposit_cents(p_party, p_menu) else 0 end;

  perform pg_advisory_xact_lock(hashtext('iftar-capacity'));
  foreach n in array p_nights loop
    if n not in (select ramadan_nights()) then raise exception 'night %', n; end if;
    if night_used(n) + p_party > capacity() then raise exception 'full %', n; end if;
    if iftar_at(n) < now() + interval '30 minutes' then raise exception 'past %', n; end if;
    due := greatest(least(now() + make_interval(hours => coalesce((dep->>'hours')::int, 24)), iftar_at(n) - interval '90 minutes'), now() + interval '30 minutes');
    insert into bookings(guest_id, night, party, menu, ref, pay_status, amount_cents, due_at, source)
      values (g.id, n, p_party, coalesce(p_menu, '{}'::jsonb), r, case when need_pay then 'wait' else 'none' end, amt, case when need_pay then due end, 'link')
      returning id into bid;
    ids := ids || bid;
  end loop;
  perform log_it('guest:' || g.id, 'book', jsonb_build_object('ref', r, 'nights', p_nights, 'party', p_party));
  return jsonb_build_object('ref', r, 'new', is_new, 'own', own,
     'token', case when own then g.token end,
     'pay', need_pay, 'amount_cents', amt * array_length(p_nights, 1));
end $$;

-- Ödeme bilgisi: yalnızca kod ile; kişisel bilgi içermez
create or replace function pay_info(p_ref text) returns jsonb
language sql stable security definer set search_path = public as $$
  select jsonb_build_object(
    'ref', p_ref,
    'amount_cents', coalesce(sum(amount_cents) filter (where pay_status = 'wait' and status = 'active'), 0),
    'paid', bool_and(pay_status in ('paid','none')) filter (where status = 'active'),
    'due_at', min(due_at) filter (where pay_status = 'wait' and status = 'active'),
    'nights', jsonb_agg(night order by night) filter (where status = 'active'),
    'iban', case when coalesce((cfg()->'dep'->>'iban')::boolean, true) then jsonb_build_object('holder', cfg()->'dep'->>'holder', 'iban', cfg()->'dep'->>'iban_no', 'bic', cfg()->'dep'->>'bic') end
  ) from bookings where ref = p_ref
$$;

-- ───────────── Müşteri: kişisel sayfa ─────────────
create or replace function guest_by_token(p_token text) returns guests
language plpgsql stable security definer set search_path = public as $$
declare g guests;
begin
  if p_token is null or length(p_token) < 16 then raise exception 'token'; end if;
  select * into g from guests where token = p_token;
  if not found then raise exception 'token'; end if;
  return g;
end $$;

create or replace function pin_ok(g guests, p_pin text) returns boolean
language plpgsql volatile security definer set search_path = public, extensions as $$
begin
  if g.pin_hash is null then return true; end if;
  if g.pin_lock_until is not null and g.pin_lock_until > now() then raise exception 'pin_locked'; end if;
  if p_pin is not null and crypt(p_pin, g.pin_hash) = g.pin_hash then
    update guests set pin_fail = 0, pin_lock_until = null where id = g.id; return true;
  end if;
  if p_pin is not null then
    update guests set pin_fail = pin_fail + 1,
      pin_lock_until = case when pin_fail + 1 >= 5 then now() + interval '15 minutes' end where id = g.id;
  end if;
  return false;
end $$;

create or replace function guest_page(p_token text, p_pin text default null) returns jsonb
language plpgsql volatile security definer set search_path = public as $$
declare g guests := guest_by_token(p_token);
begin
  if not pin_ok(g, p_pin) then return jsonb_build_object('locked', true, 'wrong', p_pin is not null); end if;
  return jsonb_build_object(
    'guest', jsonb_build_object('name', g.name, 'hit', g.hit, 'lang', g.lang, 'email', g.email, 'addr', g.addr, 'phone', g.phone_raw, 'pin', g.pin_hash is not null, 'blocked', g.blocked = 'full'),
    'bookings', coalesce((select jsonb_agg(jsonb_build_object(
        'id', b.id, 'night', b.night, 'party', b.party, 'status', b.status, 'confirmed', b.guest_confirmed,
        'pay_status', b.pay_status, 'amount_cents', b.amount_cents, 'ref', b.ref, 'due_at', b.due_at, 'menu', b.menu,
        'tables', coalesce((select jsonb_agg(jsonb_build_object('id', t.id, 'label', t.label, 'zone', t.zone)) from rtables t where t.id = any(b.tables)), '[]'::jsonb),
        'iftar', to_char((select iftar from iftar_times where night = b.night), 'HH24:MI')) order by b.night)
      from bookings b where b.guest_id = g.id and b.night >= current_date - 1 and b.status <> 'released'), '[]'::jsonb));
end $$;

create or replace function guest_booking(p_token text, p_pin text, p_id uuid) returns bookings
language plpgsql volatile security definer set search_path = public as $$
declare g guests := guest_by_token(p_token); b bookings;
begin
  if not pin_ok(g, p_pin) then raise exception 'pin'; end if;
  select * into b from bookings where id = p_id and guest_id = g.id for update;
  if not found then raise exception 'booking'; end if;
  return b;
end $$;

create or replace function guest_confirm(p_token text, p_id uuid, p_pin text default null) returns void
language plpgsql volatile security definer set search_path = public as $$
declare b bookings := guest_booking(p_token, p_pin, p_id);
begin
  update bookings set guest_confirmed = true, updated_at = now() where id = b.id and status = 'active';
  perform log_it('guest:' || b.guest_id, 'confirm', jsonb_build_object('id', b.id));
end $$;

create or replace function guest_cancel(p_token text, p_id uuid, p_pin text default null) returns void
language plpgsql volatile security definer set search_path = public as $$
declare b bookings := guest_booking(p_token, p_pin, p_id);
begin
  if b.status <> 'active' then return; end if;
  if iftar_at(b.night) < now() + interval '2 hours' then raise exception 'late'; end if;
  update bookings set status = 'cancelled', tables = '{}', updated_at = now() where id = b.id;
  perform log_it('guest:' || b.guest_id, 'cancel', jsonb_build_object('id', b.id));
end $$;

-- Masayı değiştir: boş ve yeterli büyüklükte masa(lar)
create or replace function guest_set_tables(p_token text, p_id uuid, p_tables int[], p_pin text default null) returns void
language plpgsql volatile security definer set search_path = public as $$
declare b bookings := guest_booking(p_token, p_pin, p_id); s int;
begin
  if not coalesce((cfg()->>'guest_table')::boolean, true) then raise exception 'not_allowed'; end if;
  if iftar_at(b.night) < now() + interval '2 hours' then raise exception 'late'; end if;
  select coalesce(sum(seats),0) into s from rtables t join zones z on z.code = t.zone where t.id = any(p_tables) and t.active and z.open;
  if s < b.party or s > b.party + 4 then raise exception 'size'; end if;
  if exists (select 1 from bookings o where o.night = b.night and o.id <> b.id and o.status in ('active','seated') and o.tables && p_tables) then raise exception 'taken'; end if;
  update bookings set tables = p_tables, updated_at = now() where id = b.id;
  perform log_it('guest:' || b.guest_id, 'tables', jsonb_build_object('id', b.id, 'tables', p_tables));
end $$;

-- Bir gecenin masa durumu (müşterinin 3D seçimi için; kişisel bilgi yok)
create or replace function night_tables(p_night date) returns jsonb
language sql stable security definer set search_path = public as $$
  select jsonb_build_object(
    'tables', (select jsonb_agg(jsonb_build_object('id', t.id, 'label', t.label, 'seats', t.seats, 'zone', t.zone, 'x', t.x, 'y', t.y, 'w', t.w, 'h', t.h, 'open', z.open) order by t.id) from rtables t join zones z on z.code = t.zone where t.active),
    'zones', (select jsonb_agg(jsonb_build_object('code', code, 'name', name, 'open', open) order by sort) from zones),
    'combos', (select coalesce(jsonb_agg(to_jsonb(ids) order by id), '[]'::jsonb) from combos),
    'taken', (select coalesce(jsonb_agg(distinct x), '[]'::jsonb) from bookings, unnest(tables) x where night = p_night and status in ('active','seated'))
  )
$$;

create or replace function guest_update(p_token text, p jsonb, p_pin text default null) returns void
language plpgsql volatile security definer set search_path = public as $$
declare g guests := guest_by_token(p_token);
begin
  if not pin_ok(g, p_pin) then raise exception 'pin'; end if;
  update guests set
    name = coalesce(nullif(trim(p->>'name'), ''), name),
    hit = case when p ? 'hit' then (p->>'hit')::int else hit end,
    lang = case when p->>'lang' in ('de','tr','en') then p->>'lang' else lang end,
    email = case when p ? 'email' then nullif(trim(p->>'email'), '') else email end,
    addr = case when p ? 'addr' then p->'addr' else addr end,
    updated_at = now()
  where id = g.id;
end $$;

create or replace function guest_set_pin(p_token text, p_new text, p_pin text default null) returns void
language plpgsql volatile security definer set search_path = public, extensions as $$
declare g guests := guest_by_token(p_token);
begin
  if not pin_ok(g, p_pin) then raise exception 'pin'; end if;
  if p_new is null then update guests set pin_hash = null where id = g.id; return; end if;
  if p_new !~ '^\d{4,6}$' then raise exception 'pin_format'; end if;
  update guests set pin_hash = crypt(p_new, gen_salt('bf', 8)), pin_fail = 0 where id = g.id;
end $$;

-- Link başkasına geçtiyse: yeni link, eskisi geçersiz
create or replace function guest_renew(p_token text, p_pin text default null) returns text
language plpgsql volatile security definer set search_path = public, extensions as $$
declare g guests := guest_by_token(p_token); t text := new_token();
begin
  if not pin_ok(g, p_pin) then raise exception 'pin'; end if;
  update guests set token = t where id = g.id;
  perform log_it('guest:' || g.id, 'renew', null);
  return t;
end $$;

-- Verilerim (DSGVO Art. 15) ve silme talebi (Art. 17)
create or replace function guest_export(p_token text, p_pin text default null) returns jsonb
language plpgsql volatile security definer set search_path = public as $$
declare g guests := guest_by_token(p_token);
begin
  if not pin_ok(g, p_pin) then raise exception 'pin'; end if;
  return jsonb_build_object('name', g.name, 'phone', g.phone_raw, 'email', g.email, 'addr', g.addr, 'lang', g.lang,
    'blocked', g.blocked, 'block_note', g.block_note,
    'bookings', (select jsonb_agg(jsonb_build_object('night', night, 'party', party, 'status', status, 'pay_status', pay_status, 'amount_cents', amount_cents) order by night) from bookings where guest_id = g.id));
end $$;

create or replace function guest_delete_request(p_token text, p_pin text default null) returns void
language plpgsql volatile security definer set search_path = public as $$
declare g guests := guest_by_token(p_token);
begin
  if not pin_ok(g, p_pin) then raise exception 'pin'; end if;
  perform log_it('guest:' || g.id, 'delete_request', jsonb_build_object('name', g.name));
end $$;

-- ───────────── Ödeme (yalnızca sunucu fonksiyonları çağırır) ─────────────
create or replace function mark_paid(p_ref text, p_method text, p_provider text, p_provider_id text, p_amount int, p_raw jsonb default null) returns int
language plpgsql volatile security definer set search_path = public as $$
declare n int;
begin
  if p_provider_id is not null and exists (select 1 from payments where provider_id = p_provider_id) then return 0; end if;
  insert into payments(ref, provider, provider_id, amount_cents, status, raw) values (p_ref, p_provider, p_provider_id, p_amount, 'paid', p_raw);
  update bookings set pay_status = 'paid', pay_method = p_method, guest_confirmed = true, updated_at = now()
   where ref = p_ref and pay_status = 'wait' and status = 'active';
  get diagnostics n = row_count;
  perform log_it(p_provider, 'paid', jsonb_build_object('ref', p_ref, 'amount', p_amount, 'rows', n));
  return n;
end $$;

-- Ödenmeyen rezervasyonlar süresi dolunca serbest kalır
create or replace function release_unpaid() returns int
language plpgsql volatile security definer set search_path = public as $$
declare n int;
begin
  update bookings set status = 'released', tables = '{}', updated_at = now()
   where status = 'active' and pay_status = 'wait' and due_at < now();
  get diagnostics n = row_count;
  if n > 0 then perform log_it('system', 'release', jsonb_build_object('rows', n)); end if;
  return n;
end $$;

-- ───────────── Personel ─────────────
create or replace function need_staff(p_roles text[] default array['owner','lead','waiter']) returns text
language plpgsql stable security definer set search_path = public as $$
declare r text := staff_role();
begin
  if r is null or not (r = any(p_roles)) then raise exception 'forbidden'; end if;
  return r;
end $$;

create or replace function staff_me() returns jsonb
language sql stable security definer set search_path = public as $$
  select jsonb_build_object('role', role, 'name', name) from staff where user_id = auth.uid()
$$;

create or replace function staff_overview() returns jsonb
language plpgsql stable security definer set search_path = public as $$
begin
  perform need_staff();
  return jsonb_build_object('cap', capacity(), 'nights', (select jsonb_agg(jsonb_build_object(
      'night', n,
      'iftar', to_char((select iftar from iftar_times where night = n), 'HH24:MI'),
      'people', (select coalesce(sum(party),0) from bookings where night = n and status in ('active','seated')),
      'paid', (select coalesce(sum(party),0) from bookings where night = n and status in ('active','seated') and pay_status in ('paid','none')),
      'wait', (select coalesce(sum(party),0) from bookings where night = n and status = 'active' and pay_status = 'wait'),
      'count', (select count(*) from bookings where night = n and status in ('active','seated'))) order by n) from ramadan_nights() n));
end $$;

create or replace function staff_night(p_night date) returns jsonb
language plpgsql stable security definer set search_path = public as $$
declare r text := need_staff();
begin
  return jsonb_build_object('night', p_night,
    'iftar', to_char((select iftar from iftar_times where night = p_night), 'HH24:MI'),
    'layout', night_tables(p_night),
    'menus', (select jsonb_agg(jsonb_build_object('id', id, 'name', name, 'price_cents', price_cents) order by sort) from menus),
    'bookings', coalesce((select jsonb_agg(jsonb_build_object(
      'id', b.id, 'party', b.party, 'status', b.status, 'confirmed', b.guest_confirmed, 'pay_status', b.pay_status, 'pay_method', b.pay_method,
      'amount_cents', b.amount_cents, 'ref', b.ref, 'due_at', b.due_at, 'menu', b.menu, 'tables', b.tables, 'note', b.note, 'source', b.source, 'pos_booked', b.pos_booked,
      'guest', jsonb_build_object('id', g.id, 'name', g.name, 'phone', g.phone_raw, 'lang', g.lang, 'hit', g.hit, 'noshows', g.noshows, 'blocked', g.blocked,
               'token', case when r in ('owner','lead','waiter') then g.token end)) order by b.created_at)
      from bookings b join guests g on g.id = b.guest_id where b.night = p_night and b.status in ('active','seated','noshow')), '[]'::jsonb));
end $$;

create or replace function staff_find_guest(p_phone text) returns jsonb
language plpgsql stable security definer set search_path = public as $$
declare g guests;
begin
  perform need_staff();
  select * into g from guests where phone = norm_phone(p_phone);
  if not found then return null; end if;
  return jsonb_build_object('id', g.id, 'name', g.name, 'blocked', g.blocked, 'noshows', g.noshows,
    'visits', (select count(*) from bookings where guest_id = g.id and status = 'seated'));
end $$;

-- Telefon rezervasyonu: misafir yoksa oluşur; personel kalıcı linki alır ve WhatsApp ile gönderir
create or replace function staff_book(p_phone text, p_name text, p_party int, p_nights date[], p_menu jsonb default null, p_note text default null, p_pay boolean default null)
returns jsonb language plpgsql volatile security definer set search_path = public, extensions as $$
declare
  who text := need_staff(); ph text := norm_phone(p_phone); g guests; r text := 'NV-' || upper(substr(md5(random()::text), 1, 6));
  n date; need_pay boolean; amt int; dep jsonb := cfg()->'dep';
begin
  if length(ph) < 7 then raise exception 'phone'; end if;
  select * into g from guests where phone = ph for update;
  if not found then
    insert into guests(phone, phone_raw, name, token) values (ph, p_phone, coalesce(nullif(trim(p_name), ''), '—'), new_token()) returning * into g;
  elsif g.token is null then
    update guests set token = new_token() where id = g.id returning * into g;
  end if;
  if g.blocked = 'full' and who <> 'owner' then raise exception 'blocked'; end if;
  need_pay := coalesce(p_pay, coalesce((dep->>'on')::boolean, true) or g.blocked = 'pay');
  amt := case when need_pay then deposit_cents(p_party, p_menu) else 0 end;
  perform pg_advisory_xact_lock(hashtext('iftar-capacity'));
  foreach n in array p_nights loop
    if night_used(n) + p_party > capacity() and who = 'waiter' then raise exception 'full %', n; end if;
    insert into bookings(guest_id, night, party, menu, ref, pay_status, amount_cents, due_at, source, note)
      values (g.id, n, p_party, coalesce(p_menu, '{}'::jsonb), r, case when need_pay then 'wait' else 'none' end, amt,
              case when need_pay then greatest(least(now() + make_interval(hours => coalesce((dep->>'hours')::int, 24)), iftar_at(n) - interval '90 minutes'), now() + interval '30 minutes') end, 'phone', p_note);
  end loop;
  perform log_it('staff:' || auth.uid(), 'book', jsonb_build_object('ref', r, 'guest', g.id));
  return jsonb_build_object('ref', r, 'token', g.token, 'name', g.name, 'phone', g.phone_raw, 'lang', g.lang, 'amount_cents', amt * array_length(p_nights, 1), 'pay', need_pay);
end $$;

-- Rezervasyonda değişiklik: masa, durum (geldi/gelmedi/iptal), not, ödeme elle (havale/nakit), kasaya işlendi
create or replace function staff_update_booking(p_id uuid, p jsonb) returns void
language plpgsql volatile security definer set search_path = public as $$
declare who text := need_staff(); b bookings;
begin
  select * into b from bookings where id = p_id for update;
  if not found then raise exception 'booking'; end if;
  if p ? 'tables' then
    if exists (select 1 from bookings o where o.night = b.night and o.id <> b.id and o.status in ('active','seated')
               and o.tables && array(select jsonb_array_elements_text(p->'tables')::int)) then raise exception 'taken'; end if;
    update bookings set tables = array(select jsonb_array_elements_text(p->'tables')::int) where id = b.id;
  end if;
  if p ? 'status' then
    if p->>'status' not in ('active','cancelled','noshow','seated') then raise exception 'status'; end if;
    update bookings set status = p->>'status', tables = case when p->>'status' in ('cancelled') then '{}' else tables end where id = b.id;
    if p->>'status' = 'noshow' and b.status <> 'noshow' then update guests set noshows = noshows + 1 where id = b.guest_id; end if;
  end if;
  if p ? 'note' then update bookings set note = p->>'note' where id = b.id; end if;
  if p ? 'pay' then
    if p->>'pay' in ('iban','cash','card','paypal') then
      perform mark_paid(b.ref, p->>'pay', 'staff:' || auth.uid(), null, coalesce((select sum(amount_cents) from bookings where ref = b.ref and pay_status = 'wait'), 0)::int);
    elsif p->>'pay' = 'none' and who in ('owner','lead') then
      update bookings set pay_status = 'none', due_at = null where ref = b.ref and pay_status = 'wait';
    end if;
  end if;
  if p ? 'pos_booked' then update bookings set pos_booked = (p->>'pos_booked')::boolean where ref = b.ref; end if;
  if p ? 'party' then update bookings set party = (p->>'party')::int where id = b.id; end if;
  update bookings set updated_at = now() where id = b.id;
  perform log_it('staff:' || auth.uid(), 'update', jsonb_build_object('id', p_id, 'p', p));
end $$;

-- Ayarlar ve menüler: sahip ve vardiya şefi
create or replace function staff_settings() returns jsonb
language plpgsql stable security definer set search_path = public as $$
begin
  perform need_staff(array['owner','lead']);
  return jsonb_build_object('data', cfg(),
    'menus', (select coalesce(jsonb_agg(to_jsonb(m) order by sort, price_cents desc), '[]'::jsonb) from menus m),
    'iftar', (select coalesce(jsonb_object_agg(night, to_char(iftar, 'HH24:MI')), '{}'::jsonb) from iftar_times),
    'zones', (select jsonb_agg(to_jsonb(z) order by sort) from zones z),
    'staff', case when staff_role() = 'owner' then (select jsonb_agg(jsonb_build_object('email', u.email, 'name', s.name, 'role', s.role)) from staff s join auth.users u on u.id = s.user_id) end);
end $$;

create or replace function staff_save_settings(p jsonb) returns void
language plpgsql volatile security definer set search_path = public as $$
begin
  perform need_staff(array['owner','lead']);
  insert into settings(id, data) values (1, p) on conflict (id) do update set data = settings.data || p, updated_at = now();
  perform log_it('staff:' || auth.uid(), 'settings', p);
end $$;

create or replace function staff_save_menu(p jsonb) returns uuid
language plpgsql volatile security definer set search_path = public as $$
declare i uuid;
begin
  perform need_staff(array['owner','lead']);
  if p ? 'id' and p->>'id' is not null then
    i := (p->>'id')::uuid;
    if coalesce((p->>'delete')::boolean, false) then delete from menus where id = i; return i; end if;
    update menus set name = coalesce(p->'name', name), descr = coalesce(p->'descr', descr),
      price_cents = coalesce((p->>'price_cents')::int, price_cents), active = coalesce((p->>'active')::boolean, active),
      kids = coalesce((p->>'kids')::boolean, kids), sort = coalesce((p->>'sort')::int, sort) where id = i;
  else
    insert into menus(name, descr, price_cents, active, kids, sort) values (p->'name', coalesce(p->'descr', '{}'::jsonb), (p->>'price_cents')::int, coalesce((p->>'active')::boolean, true), coalesce((p->>'kids')::boolean, false), coalesce((p->>'sort')::int, 99)) returning id into i;
  end if;
  return i;
end $$;

create or replace function staff_save_iftar(p jsonb) returns void
language plpgsql volatile security definer set search_path = public as $$
declare k text; v text;
begin
  perform need_staff(array['owner','lead']);
  for k, v in select key, value from jsonb_each_text(p) loop
    insert into iftar_times(night, iftar) values (k::date, v::time) on conflict (night) do update set iftar = excluded.iftar;
  end loop;
end $$;

create or replace function staff_zone(p_code text, p_open boolean) returns void
language plpgsql volatile security definer set search_path = public as $$
begin
  perform need_staff(array['owner','lead']);
  update zones set open = p_open where code = p_code;
end $$;

-- Müşteri engelleme (yalnızca sahip)
create or replace function staff_block(p_guest uuid, p_level text, p_reason text, p_note text) returns void
language plpgsql volatile security definer set search_path = public as $$
begin
  perform need_staff(array['owner']);
  if p_level is not null and p_level not in ('pay','full') then raise exception 'level'; end if;
  update guests set blocked = p_level, block_reason = p_reason, block_note = left(p_note, 160),
    blocked_at = case when p_level is null then null else now() end,
    blocked_by = case when p_level is null then null else (select name from staff where user_id = auth.uid()) end where id = p_guest;
  perform log_it('staff:' || auth.uid(), 'block', jsonb_build_object('guest', p_guest, 'level', p_level, 'reason', p_reason));
end $$;

-- Personel ekle: sahip, Supabase panelinde eklenen kullanıcıya rol verir
create or replace function staff_set_role(p_email text, p_role text, p_name text) returns void
language plpgsql volatile security definer set search_path = public as $$
declare u uuid;
begin
  perform need_staff(array['owner']);
  select id into u from auth.users where lower(email) = lower(p_email);
  if u is null then raise exception 'no_user'; end if;
  if p_role is null then delete from staff where user_id = u and user_id <> auth.uid(); return; end if;
  insert into staff(user_id, role, name) values (u, p_role, coalesce(p_name, '')) on conflict (user_id) do update set role = excluded.role, name = excluded.name;
end $$;

-- ───────────── Yetkiler ─────────────
revoke execute on all functions in schema public from public, anon, authenticated;
grant execute on function public_info(), guest_book(text,text,int,date[],jsonb,text,text), pay_info(text),
  guest_page(text,text), guest_confirm(text,uuid,text), guest_cancel(text,uuid,text), guest_set_tables(text,uuid,int[],text),
  night_tables(date), guest_update(text,jsonb,text), guest_set_pin(text,text,text), guest_renew(text,text),
  guest_export(text,text), guest_delete_request(text,text)
  to anon, authenticated;
grant execute on function staff_role(), staff_me(), staff_overview(), staff_night(date), staff_find_guest(text),
  staff_book(text,text,int,date[],jsonb,text,boolean), staff_update_booking(uuid,jsonb), staff_settings(), staff_save_settings(jsonb),
  staff_save_menu(jsonb), staff_save_iftar(jsonb), staff_zone(text,boolean), staff_block(uuid,text,text,text), staff_set_role(text,text,text)
  to authenticated;
grant execute on all functions in schema public to service_role;

-- Ödenmeyenleri her 10 dakikada serbest bırak (Supabase: pg_cron)
do $$ begin
  create extension if not exists pg_cron;
  perform cron.schedule('iftar-release-unpaid', '*/10 * * * *', 'select public.release_unpaid()');
exception when others then raise notice 'pg_cron yok: release_unpaid elle ya da zamanlayıcıyla çalıştırılmalı';
end $$;

-- Canlı güncelleme
do $$ begin
  alter publication supabase_realtime add table bookings;
exception when others then raise notice 'realtime yayını eklenemedi (yerel test olabilir)';
end $$;
-- Başlangıç verileri (bir kez çalışır; tekrar çalıştırmak mevcut verileri bozmaz)
insert into settings(id,data) values (1,'{"restaurant": {"name": "Nirvana Restaurant & Cafe", "addr": "Alfredstraße 99, 45131 Essen", "phone": "", "wa": "", "email": "", "impressum": "", "privacy_contact": ""}, "ramadan": {"start": "2027-02-08", "nights": 29, "kadir": "2027-03-04", "bayram": "2027-03-09"}, "on": true, "max_party": 20, "guest_table": true, "dep": {"on": true, "per_cents": 1000, "full": true, "hours": 24, "card": false, "paypal": false, "iban": true, "holder": "", "iban_no": "", "bic": ""}}'::jsonb) on conflict (id) do nothing;
insert into zones(code,name,open,sort) values ('W','{"tr": "Giriş tarafı", "de": "Eingangsbereich", "en": "Entrance area"}'::jsonb,true,0) on conflict do nothing;
insert into zones(code,name,open,sort) values ('K','{"tr": "Banket · cam kenarı", "de": "Bankreihe am Glas", "en": "Banquette by the glass"}'::jsonb,true,1) on conflict do nothing;
insert into zones(code,name,open,sort) values ('G','{"tr": "Izgara yanı", "de": "Am Grill", "en": "By the grill"}'::jsonb,true,2) on conflict do nothing;
insert into zones(code,name,open,sort) values ('F','{"tr": "Kemerler · aile bölümü", "de": "Bogennischen · Familienbereich", "en": "Arches · family area"}'::jsonb,true,3) on conflict do nothing;
insert into zones(code,name,open,sort) values ('T','{"tr": "Teras", "de": "Terrasse", "en": "Terrace"}'::jsonb,false,4) on conflict do nothing;
insert into rtables(id,label,seats,zone,x,y,w,h) values (1,'1',4,'W',10,14,40,30),(2,'2',4,'W',56,14,40,30),(3,'3',4,'W',124,14,40,30),(4,'4',4,'W',170,14,40,30),(5,'5',4,'W',10,62,40,30),(6,'6',4,'W',56,62,40,30),(7,'7',6,'W',124,62,52,30),(11,'11',4,'K',12,114,30,40),(12,'12',4,'K',12,160,30,40),(13,'13',4,'K',12,206,30,40),(14,'14',4,'K',12,252,30,40),(15,'15',4,'K',12,298,30,40),(16,'16',4,'K',12,344,30,40),(17,'17',4,'K',12,390,30,40),(18,'18',6,'K',58,114,34,50),(19,'19',6,'K',58,168,34,50),(20,'20',6,'K',58,222,34,50),(21,'21',6,'K',58,276,34,50),(22,'22',6,'K',58,330,34,50),(23,'23',6,'K',58,384,34,50),(31,'31',2,'G',128,112,28,28),(32,'32',2,'G',128,150,28,28),(33,'33',2,'G',128,188,28,28),(34,'34',2,'G',128,226,28,28),(35,'35',4,'G',128,270,40,32),(36,'36',4,'G',128,316,40,32),(37,'37',4,'G',128,362,40,32),(38,'38',4,'G',128,408,40,32),(41,'41',6,'F',10,452,60,30),(42,'42',6,'F',80,452,60,30),(43,'43',6,'F',150,452,60,30),(44,'44',8,'F',8,506,64,40),(45,'45',8,'F',78,506,64,40),(46,'46',8,'F',148,506,64,40),(61,'61',4,'T',-112,128,30,30),(66,'66',4,'T',-60,128,30,30),(62,'62',4,'T',-112,190,30,30),(67,'67',4,'T',-60,190,30,30),(63,'63',4,'T',-112,252,30,30),(68,'68',4,'T',-60,252,30,30),(64,'64',4,'T',-112,314,30,30),(69,'69',4,'T',-60,314,30,30),(65,'65',4,'T',-112,376,30,30),(70,'70',4,'T',-60,376,30,30) on conflict do nothing;
insert into combos(ids) select v from (values ('{1,2}'::int[]),('{3,4}'::int[]),('{5,6}'::int[]),('{11,12}'::int[]),('{12,13}'::int[]),('{13,14}'::int[]),('{14,15}'::int[]),('{15,16}'::int[]),('{16,17}'::int[]),('{11,12,13}'::int[]),('{12,13,14}'::int[]),('{13,14,15}'::int[]),('{14,15,16}'::int[]),('{15,16,17}'::int[]),('{11,12,13,14}'::int[]),('{14,15,16,17}'::int[]),('{18,19}'::int[]),('{19,20}'::int[]),('{20,21}'::int[]),('{21,22}'::int[]),('{22,23}'::int[]),('{18,19,20}'::int[]),('{21,22,23}'::int[]),('{31,32}'::int[]),('{32,33}'::int[]),('{33,34}'::int[]),('{35,36}'::int[]),('{36,37}'::int[]),('{37,38}'::int[]),('{35,36,37}'::int[]),('{41,42}'::int[]),('{42,43}'::int[]),('{41,42,43}'::int[]),('{44,45}'::int[]),('{45,46}'::int[]),('{44,45,46}'::int[]),('{61,62}'::int[]),('{62,63}'::int[]),('{63,64}'::int[]),('{64,65}'::int[]),('{66,67}'::int[]),('{67,68}'::int[]),('{68,69}'::int[]),('{69,70}'::int[])) t(v) where not exists (select 1 from combos);
insert into menus(name,descr,price_cents,kids,sort) select * from (values ('{"de": "Fleischmenü", "tr": "Et menüsü", "en": "Meat menu"}'::jsonb,'{"de": "Datteln, Linsensuppe, Salat, Lamm-Tandır, Reis, Künefe, Tee", "tr": "Hurma, mercimek çorbası, salata, kuzu tandır, pilav, künefe, çay", "en": "Dates, lentil soup, salad, lamb tandır, rice, künefe, tea"}'::jsonb,2490,false,0),('{"de": "Hähnchenmenü", "tr": "Tavuk menüsü", "en": "Chicken menu"}'::jsonb,'{"de": "Datteln, Suppe, Salat, Hähnchenspieß, Reis, Milchreis, Tee", "tr": "Hurma, çorba, salata, tavuk şiş, pilav, sütlaç, çay", "en": "Dates, soup, salad, chicken skewer, rice, rice pudding, tea"}'::jsonb,2190,false,1),('{"de": "Gemüsemenü", "tr": "Sebze menüsü", "en": "Vegetable menu"}'::jsonb,'{"de": "Datteln, Suppe, Salat, Gemüse in Olivenöl, Bulgur, Dessert, Tee", "tr": "Hurma, çorba, salata, zeytinyağlı sebze, bulgur, tatlı, çay", "en": "Dates, soup, salad, vegetables in olive oil, bulgur, dessert, tea"}'::jsonb,1990,false,2),('{"de": "Kindermenü", "tr": "Çocuk menüsü", "en": "Kids menu"}'::jsonb,'{"de": "Suppe, Köfte, Pommes, Ayran", "tr": "Çorba, köfte, patates, ayran", "en": "Soup, köfte, fries, ayran"}'::jsonb,1290,true,3)) t where not exists (select 1 from menus);
insert into iftar_times(night,iftar) values ('2027-02-08','17:35'),('2027-02-09','17:37'),('2027-02-10','17:38'),('2027-02-11','17:40'),('2027-02-12','17:42'),('2027-02-13','17:44'),('2027-02-14','17:46'),('2027-02-15','17:48'),('2027-02-16','17:50'),('2027-02-17','17:51'),('2027-02-18','17:53'),('2027-02-19','17:55'),('2027-02-20','17:57'),('2027-02-21','17:59'),('2027-02-22','18:01'),('2027-02-23','18:02'),('2027-02-24','18:04'),('2027-02-25','18:06'),('2027-02-26','18:08'),('2027-02-27','18:10'),('2027-02-28','18:11'),('2027-03-01','18:13'),('2027-03-02','18:15'),('2027-03-03','18:17'),('2027-03-04','18:19'),('2027-03-05','18:20'),('2027-03-06','18:22'),('2027-03-07','18:24'),('2027-03-08','18:26') on conflict do nothing;

-- Personel: e-posta olmadan kullanıcı adı + şifre ile hesap.
-- Sahip panelden oluşturur; arka planda "kullaniciadi@personel.invalid" adresli bir giriş hesabı açılır.
-- (.invalid alan adı kurala göre hiçbir zaman gerçek olamaz; bu adrese e-posta gitmez.)

create or replace function staff_domain() returns text language sql immutable as $$ select 'personel.invalid' $$;

create or replace function staff_create(p_user text, p_pass text, p_name text, p_role text) returns uuid
language plpgsql volatile security definer set search_path = public, extensions as $$
declare u text := lower(trim(p_user)); em text; id uuid := gen_random_uuid();
begin
  perform need_staff(array['owner']);
  if u !~ '^[a-z0-9._-]{3,30}$' then raise exception 'username'; end if;
  if length(coalesce(p_pass, '')) < 6 then raise exception 'password'; end if;
  if p_role not in ('owner','lead','waiter') then raise exception 'role'; end if;
  em := u || '@' || staff_domain();
  if exists (select 1 from auth.users where lower(email) = em) then raise exception 'exists'; end if;
  insert into auth.users(instance_id, id, aud, role, email, encrypted_password, email_confirmed_at,
      raw_app_meta_data, raw_user_meta_data, created_at, updated_at,
      confirmation_token, recovery_token, email_change_token_new, email_change, email_change_token_current, phone_change, phone_change_token, reauthentication_token)
    values ('00000000-0000-0000-0000-000000000000', id, 'authenticated', 'authenticated', em, crypt(p_pass, gen_salt('bf', 10)), now(),
      '{"provider":"email","providers":["email"]}'::jsonb, jsonb_build_object('name', coalesce(p_name, '')), now(), now(),
      '', '', '', '', '', '', '', '');
  insert into auth.identities(id, user_id, provider_id, provider, identity_data, last_sign_in_at, created_at, updated_at)
    values (gen_random_uuid(), id, id::text, 'email', jsonb_build_object('sub', id::text, 'email', em, 'email_verified', true), now(), now(), now());
  insert into staff(user_id, role, name) values (id, p_role, coalesce(nullif(trim(p_name), ''), u));
  perform log_it('staff:' || auth.uid(), 'staff_create', jsonb_build_object('user', u, 'role', p_role));
  return id;
end $$;

-- Şifre sıfırla (sahip)
create or replace function staff_set_pass(p_id uuid, p_pass text) returns void
language plpgsql volatile security definer set search_path = public, extensions as $$
begin
  perform need_staff(array['owner']);
  if length(coalesce(p_pass, '')) < 6 then raise exception 'password'; end if;
  if not exists (select 1 from staff where user_id = p_id) then raise exception 'no_user'; end if;
  update auth.users set encrypted_password = crypt(p_pass, gen_salt('bf', 10)), updated_at = now() where id = p_id;
  perform log_it('staff:' || auth.uid(), 'staff_pass', jsonb_build_object('id', p_id));
end $$;

-- Rol değiştir / personeli çıkar (sahip; kendini çıkaramaz)
create or replace function staff_update(p_id uuid, p_role text, p_name text default null) returns void
language plpgsql volatile security definer set search_path = public as $$
begin
  perform need_staff(array['owner']);
  if p_id = auth.uid() then raise exception 'self'; end if;
  if p_role is null then
    delete from staff where user_id = p_id;
    -- yalnızca bu sistemin açtığı (e-postasız) hesaplar tamamen silinir
    delete from auth.users where id = p_id and email like '%@' || staff_domain();
  else
    if p_role not in ('owner','lead','waiter') then raise exception 'role'; end if;
    update staff set role = p_role, name = coalesce(nullif(trim(p_name), ''), name) where user_id = p_id;
  end if;
  perform log_it('staff:' || auth.uid(), 'staff_update', jsonb_build_object('id', p_id, 'role', p_role));
end $$;

create or replace function staff_settings() returns jsonb
language plpgsql stable security definer set search_path = public as $$
begin
  perform need_staff(array['owner','lead']);
  return jsonb_build_object('data', cfg(),
    'menus', (select coalesce(jsonb_agg(to_jsonb(m) order by sort, price_cents desc), '[]'::jsonb) from menus m),
    'iftar', (select coalesce(jsonb_object_agg(night, to_char(iftar, 'HH24:MI')), '{}'::jsonb) from iftar_times),
    'zones', (select jsonb_agg(to_jsonb(z) order by sort) from zones z),
    'me', auth.uid(),
    'staff', case when staff_role() = 'owner' then (select jsonb_agg(jsonb_build_object('id', s.user_id, 'login', replace(u.email, '@' || staff_domain(), ''), 'name', s.name, 'role', s.role) order by s.role, s.name) from staff s join auth.users u on u.id = s.user_id) end);
end $$;

revoke execute on function staff_create(text,text,text,text), staff_set_pass(uuid,text), staff_update(uuid,text,text), staff_settings(), staff_domain() from public, anon;
grant execute on function staff_create(text,text,text,text), staff_set_pass(uuid,text), staff_update(uuid,text,text), staff_settings() to authenticated;
grant execute on all functions in schema public to service_role;
-- ─── İlk sahip hesabı ───
-- 1) Supabase › Authentication › Users › "Add user": e-posta + şifre, "Auto confirm" işaretli.
-- 2) Aşağıdaki satırda e-postayı kendi e-postanızla değiştirip yalnızca bu satırı çalıştırın:
-- insert into staff(user_id, role, name) select id, 'owner', 'Sahip' from auth.users where email = 'sizin@eposta.de' on conflict (user_id) do update set role = 'owner';
