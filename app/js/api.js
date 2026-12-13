// Veri katmanı: Supabase'e bağlanır; ayar yoksa tarayıcı içi deneme verisiyle aynı işlevleri taklit eder.
const CFG = window.NV_CONFIG || {};
const LIVE = !!(CFG.url && CFG.key) && !/[?&]demo=1/.test(location.search);

class ApiError extends Error { constructor(code) { super(code); this.code = code } }

// ───── Gerçek sunucu ─────
const Live = {
  sb: null,
  client() {
    if (!this.sb && window.supabase) this.sb = window.supabase.createClient(CFG.url, CFG.key, { auth: { persistSession: true, storageKey: 'nvStaffAuth' } });
    return this.sb;
  },
  async rpc(name, args = {}) {
    const c = this.client();
    if (c) {
      const { data, error } = await c.rpc(name, args);
      if (error) throw new ApiError(clean(error.message));
      return data;
    }
    let r;
    try {
      r = await fetch(`${CFG.url}/rest/v1/rpc/${name}`, { method: 'POST', headers: { apikey: CFG.key, 'Content-Type': 'application/json' }, body: JSON.stringify(args) });
    } catch (e) { throw new ApiError('net') }
    const t = await r.text(); const j = t ? JSON.parse(t) : null;
    if (!r.ok) throw new ApiError(clean(j && j.message || 'gen'));
    return j;
  },
  // Giriş yapmış personel adına fonksiyon çağır
  async fnAuth(name, body) {
    const { data, error } = await this.client().functions.invoke(name, { body });
    if (error) { let c = 'gen'; try { c = (await error.context.json()).error || c } catch (e) {} throw new ApiError(c) }
    return data;
  },
  async fn(name, body) {
    let r;
    try { r = await fetch(`${CFG.url}/functions/v1/${name}`, { method: 'POST', headers: { apikey: CFG.key, 'Content-Type': 'application/json' }, body: JSON.stringify(body) }) }
    catch (e) { throw new ApiError('net') }
    const j = await r.json().catch(() => ({}));
    if (!r.ok || j.error) throw new ApiError(j.error || 'gen');
    return j;
  },
};
const clean = m => String(m || 'gen').replace(/^.*?:\s*/, '').trim() || 'gen';

// ───── Deneme modu (veritabanı kurallarının aynısı, tarayıcıda) ─────
const Mock = (() => {
  const KEY = 'akMock:' + SLUG;
  let D;
  const load = () => {
    try { D = JSON.parse(localStorage.getItem(KEY)) } catch (e) {}
    if (!D || !D.v) {
      D = JSON.parse(JSON.stringify({ v: 1, ...SEED, guests: [], bookings: [], payments: [], audit: [], staff: [{ id: 'me', login: 'demo', name: 'Demo', role: 'owner' }] }));
      Object.assign(D.settings.dep, { card: true, paypal: true, iban: true, holder: 'Nirvana Gastro GmbH (Demo)', iban_no: 'DE00 0000 0000 0000 0000 00' });
      Object.assign(D.settings.restaurant, { phone: '0201 0000000' });
      demoData();
    }
  };
  const save = () => { try { localStorage.setItem(KEY, JSON.stringify(D)) } catch (e) {} };
  const err = c => { throw new ApiError(c) };
  const tok = () => { const a = new Uint8Array(18); crypto.getRandomValues(a); return btoa(String.fromCharCode(...a)).replace(/[+/=]/g, c => ({ '+': 'x', '/': 'y', '=': 'z' }[c])) };
  const uid = () => crypto.randomUUID ? crypto.randomUUID() : 'id' + Math.random().toString(36).slice(2);
  const ref = () => 'NV-' + Math.floor(Math.random() * 0xffffff).toString(16).toUpperCase().padStart(6, '0');
  const norm = p => { let d = String(p || '').replace(/\D/g, ''); if (d.startsWith('0049')) d = d.slice(4); else if (d.startsWith('49') && d.length >= 11) d = d.slice(2); d = d.replace(/^0+/, ''); return d ? '0' + d : '' };
  const S = () => D.settings;
  const nights = () => { const s = pd(S().ramadan.start), n = S().ramadan.nights || 29; return Array.from({ length: n }, (_, i) => iso(new Date(s.getFullYear(), s.getMonth(), s.getDate() + i))) };
  const iftarAt = n => { const [h, m] = (D.iftar[n] || '18:00').split(':').map(Number); const d = pd(n); d.setHours(h, m, 0, 0); return d };
  const open = z => (D.zones.find(x => x.code === z) || {}).open;
  const cap = () => S().cap || D.tables.filter(t => t.active && open(t.zone)).reduce((a, t) => a + t.seats, 0);
  const used = n => D.bookings.filter(b => b.night === n && ['active', 'seated'].includes(b.status)).reduce((a, b) => a + b.party, 0);
  const dep = () => ({ on: true, per_cents: 1000, full: true, hours: 24, ...S().dep });
  const depCents = (party, menu) => { const d = dep(); let t = 0, q = 0; if (menu && d.full) for (const k in menu) { const v = +menu[k]; if (v > 0) { const m = D.menus.find(x => x.id === k); t += v * (m ? m.price_cents : 0); q += v } } return t + Math.max(0, party - q) * d.per_cents };
  const due = n => new Date(Math.max(Math.min(Date.now() + dep().hours * 36e5, iftarAt(n) - 90 * 6e4), Date.now() + 30 * 6e4)).toISOString();
  const log = (a, x) => D.audit.push({ at: new Date().toISOString(), a, x });
  const gTok = t => { if (!t || t.length < 16) err('token'); const g = D.guests.find(x => x.token === t); if (!g) err('token'); return g };
  const pinOk = (g, p) => {
    if (!g.pin) return true;
    if (g.pin_lock && g.pin_lock > Date.now()) err('pin_locked');
    if (p != null && p === g.pin) { g.pin_fail = 0; return true }
    if (p != null) { g.pin_fail = (g.pin_fail || 0) + 1; if (g.pin_fail >= 5) g.pin_lock = Date.now() + 15 * 6e4; save() }
    return false;
  };
  const tabInfo = ids => D.tables.filter(t => (ids || []).includes(t.id)).map(t => ({ id: t.id, label: t.label, zone: t.zone }));
  const release = () => { let n = 0; D.bookings.forEach(b => { if (b.status === 'active' && b.pay_status === 'wait' && b.due_at && new Date(b.due_at) < Date.now()) { b.status = 'released'; b.tables = []; n++ } }); if (n) save() };
  const markPaid = (r, method, prov, pid, amt) => { if (pid && D.payments.some(p => p.provider_id === pid)) return 0; D.payments.push({ ref: r, provider: prov, provider_id: pid, amount_cents: amt }); let n = 0; D.bookings.forEach(b => { if (b.ref === r && b.pay_status === 'wait' && b.status === 'active') { b.pay_status = 'paid'; b.pay_method = method; b.guest_confirmed = true; n++ } }); save(); return n };
  const role = () => D.staff[0].role;

  function demoData() {
    // Personel panelini dolu göstermek için birkaç örnek misafir
    const ns = (() => { const s = pd(SEED.settings.ramadan.start); return Array.from({ length: 29 }, (_, i) => iso(new Date(s.getFullYear(), s.getMonth(), s.getDate() + i))) })();
    const add = (name, phone, party, night, pay, tables, menu, hit) => {
      let g = D.guests.find(x => x.phone === norm(phone));
      if (!g) { g = { id: uid(), phone: norm(phone), phone_raw: phone, name, hit, lang: 'tr', token: tok(), noshows: 0 }; D.guests.push(g) }
      const amt = pay === 'none' ? 0 : party * 1000;
      D.bookings.push({ id: uid(), guest_id: g.id, night, party, status: 'active', guest_confirmed: pay === 'paid', pay_status: pay, pay_method: pay === 'paid' ? 'paypal' : null, amount_cents: amt, ref: ref(), due_at: pay === 'wait' ? new Date(Date.now() + 20 * 36e5).toISOString() : null, menu: menu || {}, tables: tables || [], source: 'phone', created_at: new Date().toISOString() });
    };
    add('Ahmet Yıldız', '0176 2201144', 6, ns[0], 'paid', [18], { m0: 4, m3: 2 }, 0);
    add('Fatma Demir', '0157 3399812', 4, ns[0], 'wait', [], null, 1);
    add('Familie Kaya', '0201 7788123', 8, ns[0], 'paid', [44], { m0: 6, m3: 2 }, 4);
    add('Mehmet Arslan', '0170 5566771', 2, ns[0], 'wait', [31], null, 0);
    add('Elif Şahin', '0162 4455663', 5, ns[1], 'paid', [], { m1: 5 }, 1);
    add('Hasan Çelik', '0176 9988776', 12, ns[4], 'wait', [41, 42], null, 0);
    D.guests.push({ id: uid(), phone: '01510000000', phone_raw: '0151 0000000', name: 'Test Sahte', lang: 'de', token: tok(), noshows: 3, blocked: 'pay', block_reason: 'noshow', block_note: '3× nicht erschienen' });
  }

  const F = {
    public_info() {
      release();
      return { restaurant: S().restaurant, ramadan: S().ramadan, on: S().on !== false, max_party: S().max_party || 20, policy: S().policy || null, guest_table: S().guest_table !== false, dep: dep(),
        menus: D.menus.filter(m => m.active).sort((a, b) => a.sort - b.sort).map(m => ({ id: m.id, name: m.name, descr: m.descr, price_cents: m.price_cents, kids: m.kids })),
        nights: nights().map(n => ({ night: n, iftar: D.iftar[n], left: Math.max(0, cap() - used(n)) })) };
    },
    guest_book({ p_phone, p_name, p_party, p_nights, p_menu, p_lang = 'de', p_token, p_note }) {
      if (S().on === false) err('closed');
      const ph = norm(p_phone); if (ph.length < 7) err('phone'); if (!String(p_name || '').trim()) err('name');
      if (!p_party || p_party < 1 || p_party > (S().max_party || 20)) err('party'); if (!p_nights || !p_nights.length) err('nights');
      let g = D.guests.find(x => x.phone === ph), isNew = false, own;
      if (!g) { g = { id: uid(), phone: ph, phone_raw: p_phone, name: p_name.trim(), lang: p_lang, token: tok(), noshows: 0 }; D.guests.push(g); isNew = true; own = true }
      else own = !!p_token && g.token === p_token;
      if (g.blocked === 'full') err('call');
      const need = dep().on || g.blocked === 'pay', amt = need ? depCents(p_party, p_menu) : 0, r = ref(), all = nights();
      if (p_nights.length > 15) err('too_many');
      for (const n of p_nights) { if (!all.includes(n)) err('night'); if (D.bookings.some(b => b.guest_id === g.id && b.night === n && b.status === 'active')) err('dup_night'); if (used(n) + p_party > cap()) err('full'); if (iftarAt(n) < Date.now() + 30 * 6e4) err('past') }
      for (const n of p_nights) D.bookings.push({ id: uid(), guest_id: g.id, night: n, party: p_party, status: 'active', guest_confirmed: false, pay_status: need ? 'wait' : 'none', amount_cents: amt, ref: r, due_at: need ? due(n) : null, menu: p_menu || {}, tables: [], source: 'link', guest_note: p_note || null, created_at: new Date().toISOString() });
      log('book', { r }); save();
      return { ref: r, new: isNew, own, token: own ? g.token : null, pay: need, amount_cents: amt * p_nights.length };
    },
    pay_info({ p_ref }) {
      const B = D.bookings.filter(b => b.ref === p_ref && b.status === 'active');
      const d = dep();
      return { ref: p_ref, amount_cents: B.filter(b => b.pay_status === 'wait').reduce((a, b) => a + b.amount_cents, 0), paid: B.every(b => b.pay_status !== 'wait'),
        due_at: B.filter(b => b.pay_status === 'wait').map(b => b.due_at).sort()[0] || null, nights: B.map(b => b.night).sort(),
        iban: d.iban ? { holder: d.holder || '', iban: d.iban_no || '', bic: d.bic || '' } : null };
    },
    guest_page({ p_token, p_pin }) {
      release(); const g = gTok(p_token);
      if (!pinOk(g, p_pin)) return { locked: true, wrong: p_pin != null };
      const y = iso(new Date(Date.now() - 864e5));
      return { guest: { name: g.name, hit: g.hit, lang: g.lang, email: g.email, addr: g.addr, phone: g.phone_raw, pin: !!g.pin, blocked: g.blocked === 'full' },
        bookings: D.bookings.filter(b => b.guest_id === g.id && b.night >= y && b.status !== 'released').sort((a, b) => a.night < b.night ? -1 : 1)
          .map(b => ({ id: b.id, night: b.night, party: b.party, status: b.status, confirmed: b.guest_confirmed, pay_status: b.pay_status, amount_cents: b.amount_cents, ref: b.ref, due_at: b.due_at, menu: b.menu, tables: tabInfo(b.tables), iftar: D.iftar[b.night] })) };
    },
    _gb(t, p, id) { const g = gTok(t); if (!pinOk(g, p)) err('pin'); const b = D.bookings.find(x => x.id === id && x.guest_id === g.id); if (!b) err('booking'); return b },
    guest_confirm({ p_token, p_id, p_pin }) { const b = F._gb(p_token, p_pin, p_id); if (b.status === 'active') b.guest_confirmed = true; save() },
    guest_cancel({ p_token, p_id, p_pin }) { const b = F._gb(p_token, p_pin, p_id); if (b.status !== 'active') return; if (iftarAt(b.night) < Date.now() + 2 * 36e5) err('late'); b.status = 'cancelled'; b.tables = []; save() },
    guest_set_tables({ p_token, p_id, p_tables, p_pin }) {
      const b = F._gb(p_token, p_pin, p_id); if (S().guest_table === false) err('not_allowed'); if (iftarAt(b.night) < Date.now() + 2 * 36e5) err('late');
      const s = D.tables.filter(t => p_tables.includes(t.id) && t.active && open(t.zone)).reduce((a, t) => a + t.seats, 0);
      if (s < b.party || s > b.party + 4) err('size');
      if (D.bookings.some(o => o.night === b.night && o.id !== b.id && ['active', 'seated'].includes(o.status) && o.tables.some(x => p_tables.includes(x)))) err('taken');
      b.tables = p_tables.slice(); save();
    },
    night_tables({ p_night }) {
      return { tables: D.tables.filter(t => t.active).map(t => ({ ...t, open: open(t.zone) })), zones: D.zones, combos: D.combos,
        taken: [...new Set(D.bookings.filter(b => b.night === p_night && ['active', 'seated'].includes(b.status)).flatMap(b => b.tables))] };
    },
    guest_update({ p_token, p, p_pin }) { const g = gTok(p_token); if (!pinOk(g, p_pin)) err('pin'); if (p.name && p.name.trim()) g.name = p.name.trim(); if ('hit' in p) g.hit = p.hit; if (LANGS.includes(p.lang)) g.lang = p.lang; if ('email' in p) g.email = p.email || null; if ('addr' in p) g.addr = p.addr; save() },
    guest_set_pin({ p_token, p_new, p_pin }) { const g = gTok(p_token); if (!pinOk(g, p_pin)) err('pin'); if (p_new == null) { g.pin = null; save(); return } if (!/^\d{4,6}$/.test(p_new)) err('pin_format'); g.pin = p_new; g.pin_fail = 0; save() },
    guest_renew({ p_token, p_pin }) { const g = gTok(p_token); if (!pinOk(g, p_pin)) err('pin'); g.token = tok(); save(); return g.token },
    guest_export({ p_token, p_pin }) { const g = gTok(p_token); if (!pinOk(g, p_pin)) err('pin'); return { name: g.name, phone: g.phone_raw, email: g.email || null, addr: g.addr || null, lang: g.lang, blocked: g.blocked || null, bookings: D.bookings.filter(b => b.guest_id === g.id).map(b => ({ night: b.night, party: b.party, status: b.status, pay_status: b.pay_status, amount_cents: b.amount_cents })) } },
    guest_delete_request({ p_token, p_pin }) { const g = gTok(p_token); if (!pinOk(g, p_pin)) err('pin'); g.delete_requested_at = new Date().toISOString(); save() },
    staff_requests() { return D.guests.filter(g => g.delete_requested_at).map(g => ({ id: g.id, name: g.name, phone: g.phone_raw, at: g.delete_requested_at })) },
    staff_delete_guest({ p_guest }) { const g = D.guests.find(x => x.id === p_guest); D.bookings.forEach(b => { if (b.guest_id === g.id) { if (b.status === 'active' && b.night >= todayIso()) { b.status = 'cancelled'; b.tables = [] } b.guest_note = null; b.note = null } }); Object.assign(g, { phone: 'deleted-' + g.id, phone_raw: null, name: '—', email: null, token: null, pin: null, delete_requested_at: null }); save() },
    staff_mark({ p_id, p_what }) { const b = D.bookings.find(x => x.id === p_id); if (p_what === 'reminded') b.reminded_at = new Date().toISOString(); if (p_what === 'refunded') D.bookings.forEach(x => { if (x.ref === b.ref && x.pay_status === 'paid') x.pay_status = 'refunded' }); save() },

    // Personel
    staff_me() { return { role: role(), name: D.staff[0].name, slug: SLUG, tenant: S().restaurant.name, state: 'active', contract_end: '2027-12-13', modules: ['iftar'], admin: false } },
    staff_overview() { release(); return { cap: cap(), nights: nights().map(n => { const B = D.bookings.filter(b => b.night === n && ['active', 'seated'].includes(b.status)); return { night: n, iftar: D.iftar[n], people: B.reduce((a, b) => a + b.party, 0), paid: B.filter(b => b.pay_status !== 'wait').reduce((a, b) => a + b.party, 0), wait: B.filter(b => b.pay_status === 'wait').reduce((a, b) => a + b.party, 0), count: B.length } }) } },
    staff_night({ p_night }) {
      release();
      return { night: p_night, iftar: D.iftar[p_night], layout: F.night_tables({ p_night }), menus: D.menus.map(m => ({ id: m.id, name: m.name, price_cents: m.price_cents })),
        bookings: D.bookings.filter(b => b.night === p_night && ['active', 'seated', 'noshow'].includes(b.status)).map(b => { const g = D.guests.find(x => x.id === b.guest_id); return { ...b, confirmed: b.guest_confirmed, guest: { id: g.id, name: g.name, phone: g.phone_raw, lang: g.lang, hit: g.hit, noshows: g.noshows, blocked: g.blocked || null, token: g.token } } }) };
    },
    staff_find_guest({ p_phone }) { const g = D.guests.find(x => x.phone === norm(p_phone)); if (!g) return null; return { id: g.id, name: g.name, blocked: g.blocked || null, noshows: g.noshows, visits: D.bookings.filter(b => b.guest_id === g.id && b.status === 'seated').length } },
    staff_book({ p_phone, p_name, p_party, p_nights, p_menu, p_note, p_pay }) {
      const ph = norm(p_phone); if (ph.length < 7) err('phone');
      let g = D.guests.find(x => x.phone === ph);
      if (!g) { g = { id: uid(), phone: ph, phone_raw: p_phone, name: (p_name || '').trim() || '—', lang: L, token: tok(), noshows: 0 }; D.guests.push(g) }
      if (g.blocked === 'full' && role() !== 'owner') err('call');
      const need = p_pay ?? (dep().on || g.blocked === 'pay'), amt = need ? depCents(p_party, p_menu) : 0, r = ref();
      for (const n of p_nights) { if (used(n) + p_party > cap() && role() === 'waiter') err('full') }
      for (const n of p_nights) D.bookings.push({ id: uid(), guest_id: g.id, night: n, party: p_party, status: 'active', guest_confirmed: false, pay_status: need ? 'wait' : 'none', amount_cents: amt, ref: r, due_at: need ? due(n) : null, menu: p_menu || {}, tables: [], source: 'phone', note: p_note || null, created_at: new Date().toISOString() });
      save(); return { ref: r, token: g.token, name: g.name, phone: g.phone_raw, lang: g.lang, amount_cents: amt * p_nights.length, pay: need };
    },
    staff_update_booking({ p_id, p }) {
      const b = D.bookings.find(x => x.id === p_id); if (!b) err('booking');
      if ('tables' in p) { if (D.bookings.some(o => o.night === b.night && o.id !== b.id && ['active', 'seated'].includes(o.status) && o.tables.some(x => p.tables.includes(x)))) err('taken'); b.tables = p.tables.slice() }
      if ('status' in p) { if (p.status === 'noshow' && b.status !== 'noshow') D.guests.find(g => g.id === b.guest_id).noshows++; b.status = p.status; if (p.status === 'cancelled') b.tables = [] }
      if ('note' in p) b.note = p.note;
      if ('pay' in p) { if (p.pay === 'none') D.bookings.forEach(x => { if (x.ref === b.ref && x.pay_status === 'wait') { x.pay_status = 'none'; x.due_at = null } }); else markPaid(b.ref, p.pay, 'staff', null, D.bookings.filter(x => x.ref === b.ref && x.pay_status === 'wait').reduce((a, x) => a + x.amount_cents, 0)) }
      if ('pos_booked' in p) D.bookings.forEach(x => { if (x.ref === b.ref) x.pos_booked = !!p.pos_booked });
      if ('party' in p) b.party = +p.party;
      save();
    },
    staff_settings() { return { data: S(), menus: D.menus, iftar: D.iftar, zones: D.zones, me: 'me', staff: role() === 'owner' ? D.staff : null, plan: { slug: SLUG, contract_end: '2027-12-13', yearly_cents: 358800, modules: ['iftar'] } } },
    staff_save_settings({ p }) { for (const k in p) S()[k] = p[k]; save() },
    staff_save_menu({ p }) { if (p.id) { const i = D.menus.findIndex(m => m.id === p.id); if (p.delete) { D.menus.splice(i, 1); save(); return p.id } Object.assign(D.menus[i], p); save(); return p.id } const m = { id: uid(), descr: {}, active: true, kids: false, sort: 99, ...p }; D.menus.push(m); save(); return m.id },
    staff_save_layout({ p }) {
      const ids = p.tables.map(t => +t.id); if (new Set(ids).size !== ids.length) err('dup');
      const busy = [...new Set(D.bookings.filter(b => ['active', 'seated'].includes(b.status) && b.night >= todayIso()).flatMap(b => b.tables).filter(x => !ids.includes(x)))];
      if (busy.length) err('in_use ' + busy.join(','));
      (p.zones || []).forEach(z => { const o = D.zones.find(x => x.code === z.code); o ? Object.assign(o, z) : D.zones.push({ ...z }) });
      D.tables.forEach(t => { if (!ids.includes(t.id)) t.active = false });
      p.tables.forEach(t => { const o = D.tables.find(x => x.id === +t.id), v = { id: +t.id, label: t.label || String(t.id), seats: +t.seats, zone: t.zone, x: Math.round(t.x), y: Math.round(t.y), w: Math.round(t.w), h: Math.round(t.h), active: true }; o ? Object.assign(o, v) : D.tables.push(v) });
      D.combos = (p.combos || []).filter(c => c.every(x => ids.includes(+x))).map(c => c.map(Number).sort((a, b) => a - b));
      D.zones = D.zones.filter(z => D.tables.some(t => t.zone === z.code) || (p.zones || []).some(x => x.code === z.code));
      save(); return { tables: ids.length, seats: D.tables.filter(t => t.active).reduce((a, t) => a + t.seats, 0) };
    },
    staff_save_iftar({ p }) { Object.assign(D.iftar, p); save() },
    staff_zone({ p_code, p_open }) { D.zones.find(z => z.code === p_code).open = p_open; save() },
    staff_block({ p_guest, p_level, p_reason, p_note }) { const g = D.guests.find(x => x.id === p_guest); g.blocked = p_level; g.block_reason = p_reason; g.block_note = p_note; save() },
    staff_create({ p_user, p_pass, p_name, p_role }) { const u = String(p_user || '').toLowerCase(); if (!/^[a-z0-9._-]{3,30}$/.test(u)) err('username'); if (String(p_pass || '').length < 6) err('password'); if (D.staff.some(x => x.login === u)) err('exists'); D.staff.push({ id: uid(), login: u, name: p_name, role: p_role }); save() },
    staff_set_pass() {},
    staff_update({ p_id, p_role }) { const i = D.staff.findIndex(x => x.id === p_id); if (i <= 0) err('self'); if (!p_role) D.staff.splice(i, 1); else D.staff[i].role = p_role; save() },
    staff_set_role({ p_email, p_role, p_name }) { const s = D.staff.find(x => x.email === p_email); if (!p_role) { D.staff = D.staff.filter(x => x !== s || x === D.staff[0]); } else if (s) Object.assign(s, { role: p_role, name: p_name }); else D.staff.push({ email: p_email, role: p_role, name: p_name }); save() },
    // Deneme ödemesi (gerçekte Stripe/PayPal webhooks yapar)
    _demo_pay({ p_ref, p_method }) { return markPaid(p_ref, p_method, 'demo', 'demo-' + p_ref, 0) },
  };
  return {
    async rpc(name, args = {}) {
      if (!D) load();
      await new Promise(r => setTimeout(r, 120));
      if (!F[name]) throw new ApiError('gen');
      const r = F[name](args); return r === undefined ? null : JSON.parse(JSON.stringify(r));
    },
    async fn(name, body) { await new Promise(r => setTimeout(r, 200)); return { demo: true } },
    async fnAuth(name, body) {
      await new Promise(r => setTimeout(r, 1200));
      // Deneme: fotoğraf sayısına göre örnek bir taslak
      const T0 = [];
      for (let r = 0; r < 4; r++) for (let c = 0; c < 3; c++) T0.push({ x: 15 + c * 30, y: 15 + r * 22, seats: [4, 4, 6][c], shape: 'rect', long: 'x', area: r < 1 ? 'entrance' : 'hall', conf: .7 });
      return { tables: T0, obstacles: [], notes: 'Deneme modu: bu taslak örnektir, gerçek analiz değildir.', demo: true };
    },
    reset() { localStorage.removeItem(KEY); D = null },
  };
})();

const API = LIVE ? Live : Mock;
