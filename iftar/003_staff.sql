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
