// Akilly yönetim ekranı: restoranlar, sözleşmeler, sahip girişleri
const A = { list: [], me: null };
const app = () => $('#app');
const run = (b, f) => busyBtn(b, async () => { try { await f() } catch (e) { toast(errText(e), 4000) } });
const AT = {
  tr: { reserved: 'Bu adres sitenin kendi sayfası, başka bir adres seçin.', title: 'Akilly Yönetim', login: 'Giriş', email: 'E-posta', pass: 'Şifre', tenants: 'Restoranlar', add: 'Yeni restoran', slug: 'Adres (akilly.de/…)', slugH: 'En az 3 karakter: küçük harf, rakam ve tire. Sonradan değiştirilemez.', name: 'Restoran adı', addr: 'Adres', start: 'Sözleşme başlangıcı', end: 'Sözleşme bitişi', fee: 'Kurulum ücreti (€)', year: 'Yıllık ücret (€)', mods: 'Modüller', note: 'Not (fatura, iletişim)', save: 'Kaydet', enter: 'Panele gir', guest: 'Misafir sayfası', owner: 'Sahip girişi oluştur', ownerU: 'Kullanıcı adı', ownerN: 'Sahibin adı', created: 'Sahip girişi oluşturuldu', share: 'WhatsApp ile gönder', st_active: 'aktif', st_grace: 'süre doldu (tolerans)', st_readonly: 'salt okunur', st_suspended: 'durduruldu', status: 'Durum', suspend: 'Durdur', resume: 'Aç', days: '{d} gün kaldı', expired: '{d} gün önce bitti', stats: '{b} rezervasyon · {s} personel · {t} masa', logout: 'Çıkış', noAdmin: 'Bu hesap yönetici değil.', soon: 'Bitişi yaklaşanlar', total: 'Yıllık gelir', edit: 'Düzenle' },
  de: { reserved: 'Diese Adresse ist für die Website reserviert. Bitte eine andere wählen.', title: 'Akilly Verwaltung', login: 'Anmelden', email: 'E-Mail', pass: 'Passwort', tenants: 'Restaurants', add: 'Neues Restaurant', slug: 'Adresse (akilly.de/…)', slugH: 'Mindestens 3 Zeichen: Kleinbuchstaben, Ziffern, Bindestrich. Später nicht änderbar.', name: 'Name des Restaurants', addr: 'Adresse', start: 'Vertragsbeginn', end: 'Vertragsende', fee: 'Einrichtung (€)', year: 'Jahresbeitrag (€)', mods: 'Module', note: 'Notiz (Rechnung, Kontakt)', save: 'Speichern', enter: 'Panel öffnen', guest: 'Gästeseite', owner: 'Inhaber-Zugang anlegen', ownerU: 'Benutzername', ownerN: 'Name des Inhabers', created: 'Inhaber-Zugang angelegt', share: 'Per WhatsApp senden', st_active: 'aktiv', st_grace: 'abgelaufen (Kulanz)', st_readonly: 'nur lesen', st_suspended: 'gesperrt', status: 'Status', suspend: 'Sperren', resume: 'Freigeben', days: 'noch {d} Tage', expired: 'seit {d} Tagen abgelaufen', stats: '{b} Reservierungen · {s} Mitarbeiter · {t} Tische', logout: 'Abmelden', noAdmin: 'Dieses Konto ist kein Verwalter.', soon: 'Läuft bald ab', total: 'Jahresumsatz', edit: 'Bearbeiten' },
  en: { reserved: 'This address is reserved for the website. Please choose another.', title: 'Akilly Admin', login: 'Sign in', email: 'Email', pass: 'Password', tenants: 'Restaurants', add: 'New restaurant', slug: 'Address (akilly.de/…)', slugH: 'At least 3 characters: lowercase, digits, dash. Cannot be changed later.', name: 'Restaurant name', addr: 'Address', start: 'Contract start', end: 'Contract end', fee: 'Setup fee (€)', year: 'Yearly fee (€)', mods: 'Modules', note: 'Note (billing, contact)', save: 'Save', enter: 'Open panel', guest: 'Guest page', owner: 'Create owner login', ownerU: 'Username', ownerN: 'Owner name', created: 'Owner login created', share: 'Send via WhatsApp', st_active: 'active', st_grace: 'expired (grace)', st_readonly: 'read only', st_suspended: 'suspended', status: 'Status', suspend: 'Suspend', resume: 'Resume', days: '{d} days left', expired: 'expired {d} days ago', stats: '{b} bookings · {s} staff · {t} tables', logout: 'Sign out', noAdmin: 'This account is not an admin.', soon: 'Expiring soon', total: 'Yearly revenue', edit: 'Edit' },
};
const X = (k, v) => { let s = (AT[L] || AT.tr)[k] ?? AT.tr[k] ?? T(k); if (v) for (const x in v) s = s.split('{' + x + '}').join(v[x]); return s };
const MODS = ['iftar', 'restaurant', 'kiosk', 'barber'];
// Sitenin kendi klasörleri restoran adresi olamaz (404.html ve 006_platform.sql ile aynı liste)
const RESERVED = ['app', 'admin', 'iftar', 'demo', 'entwurf', 'img', 'fonts', 'css', 'js', 'api', 'www', 'static', 'assets', 'impressum', 'datenschutz', 'panel', 'login', 'tr', 'en', 'de', 'ar'];
const toSlug = v => String(v || '').trim().toLocaleLowerCase('tr').replace(/[çğıöşüäß]/g, c => ({ ç: 'c', ğ: 'g', ı: 'i', ö: 'o', ş: 's', ü: 'u', ä: 'a', ß: 'ss' }[c])).normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/&/g, 'und').replace(/[^a-z0-9]+/g, '-').replace(/^-+|-+$/g, '').slice(0, 31);
const daysTo = d => Math.round((pd(d) - pd(todayIso())) / 864e5);

function loginView(msg) {
  app().innerHTML = `<div class="wrap" style="max-width:420px"><div class="hd" style="padding-top:40px"><div class="logo">A</div><div class="sp"><h1>${esc(X('title'))}</h1></div></div>
   <div class="card"><div class="fld"><label for="le">${esc(X('email'))}</label><input id="le" class="inp" type="email" autocomplete="username"></div>
   <div class="fld"><label for="lp">${esc(X('pass'))}</label><input id="lp" class="inp" type="password" autocomplete="current-password"></div>
   ${msg ? `<p class="sm" style="color:var(--bad);margin-bottom:10px">${esc(msg)}</p>` : ''}<button class="btn w" id="lb">${esc(X('login'))}</button></div></div>`;
  $('#lb').onclick = e => busyBtn(e.currentTarget, async () => {
    const { error } = await API.client().auth.signInWithPassword({ email: $('#le').value.trim().toLowerCase(), password: $('#lp').value });
    if (error) return loginView(T('loginBad')); start();
  });
  $('#lp').onkeydown = e => { if (e.key === 'Enter') $('#lb').click() };
}

function listView() {
  const L0 = A.list, yearly = L0.filter(t => t.status === 'active').reduce((a, t) => a + t.yearly_cents, 0);
  const soon = L0.filter(t => t.contract_end && daysTo(t.contract_end) <= 60).length;
  app().innerHTML = `${LIVE ? '' : `<div class="demo">${esc(T('demo'))}</div>`}<div class="wrap pw">
   <div class="hd"><div class="logo">A</div><div class="sp"><h1>${esc(X('title'))}</h1><div class="sub">${esc(A.me || '')}</div></div><div class="langs">${LANGS.map(l => `<button data-lang="${l}" class="${l === L ? 'on' : ''}">${l.toUpperCase()}</button>`).join('')}</div></div>
   <div class="stats" style="grid-template-columns:repeat(3,1fr)"><div><b>${L0.length}</b><span>${esc(X('tenants'))}</span></div><div class="ok"><b>${eur(yearly).replace(/,00\s?/, ' ')}</b><span>${esc(X('total'))}</span></div><div class="wt"><b>${soon}</b><span>${esc(X('soon'))}</span></div></div>
   <button class="btn w" data-new style="margin-bottom:14px">＋ ${esc(X('add'))}</button>
   ${L0.map(t => { const d = t.contract_end ? daysTo(t.contract_end) : null, pill = t.state === 'active' ? (d !== null && d <= 60 ? 'p-wait' : 'p-paid') : t.state === 'grace' ? 'p-wait' : 'p-bad';
     return `<div class="bk"><div class="top"><div class="dt"><b>${esc(t.name.trim()[0] || '?')}</b><small>${esc(t.slug.slice(0, 6))}</small></div>
      <div class="tx"><b>${esc(t.name)}</b><small>akilly.de/${esc(t.slug)} · ${esc(X('stats', { b: t.bookings, s: t.staff, t: t.tables }))}</small>
      <div class="row wrapr" style="gap:4px;margin-top:5px"><span class="pill ${pill}">${esc(X('st_' + t.state))}</span>${d !== null ? `<span class="pill p-none">${esc(d >= 0 ? X('days', { d }) : X('expired', { d: -d }))}</span>` : ''}<span class="pill p-none">${esc((t.modules || []).join(', '))}</span></div></div></div>
      <div class="acts"><button class="btn sm" data-enter="${t.id}" data-slug="${esc(t.slug)}">${esc(X('enter'))}</button><a class="btn sm g" href="/${esc(t.slug)}/" target="_blank">${esc(X('guest'))}</a><button class="btn sm o" data-edit="${t.id}">✎</button></div></div>` }).join('')}
   <p style="margin-top:20px"><button class="btn sm o" data-logout>${esc(X('logout'))}</button></p></div>`;
}

function editSheet(id) {
  const t = id ? A.list.find(x => x.id === id) : { modules: ['iftar'], contract_start: todayIso(), contract_end: iso(new Date(new Date().getFullYear() + 1, new Date().getMonth(), new Date().getDate())), setup_fee_cents: 300000, yearly_cents: 358800 };
  const f = (k, lab, v, type = 'text', extra = '') => `<div class="fld"><label for="f_${k}">${esc(lab)}</label><input id="f_${k}" class="inp" type="${type}" value="${esc(v ?? '')}" ${extra}></div>`;
  const sh = sheet(`<h2>${esc(id ? t.name : X('add'))}</h2>
   ${f('name', X('name'), t.name)}
   ${id ? `<p class="sm mut" style="margin:-4px 0 12px">akilly.de/${esc(t.slug)}</p>` : f('slug', X('slug'), '', 'text', 'autocapitalize="none" spellcheck="false"') + `<p class="xs mut" style="margin:-8px 0 12px">${esc(X('slugH'))}</p>` + f('addr', X('addr'), '')}
   <div class="row">${f('cs', X('start'), t.contract_start, 'date')}${f('ce', X('end'), t.contract_end, 'date')}</div>
   <div class="row">${f('fee', X('fee'), (t.setup_fee_cents / 100).toFixed(0), 'number')}${f('year', X('year'), (t.yearly_cents / 100).toFixed(0), 'number')}</div>
   <div class="fld"><label>${esc(X('mods'))}</label><div class="tl" style="margin:0">${MODS.map(m => `<button type="button" data-mod="${m}" class="${(t.modules || []).includes(m) ? 'on' : ''}">${m}</button>`).join('')}</div></div>
   ${f('note', X('note'), t.billing_note)}
   ${id ? `<div class="fld"><label>${esc(X('status'))}</label><div class="seg">${['active', 'suspended'].map(s => `<button type="button" data-st="${s}" class="${t.status === s ? 'on' : ''}">${esc(s === 'active' ? X('resume') : X('suspend'))}</button>`).join('')}</div></div>` : ''}
   <button class="btn w" id="fSave">${esc(X('save'))}</button>
   ${id ? `<div class="sec">${esc(X('owner'))}</div><div class="row"><input id="oN" class="inp" placeholder="${esc(X('ownerN'))}"><input id="oU" class="inp" placeholder="${esc(X('ownerU'))}" autocapitalize="none"></div><button class="btn w g" id="oGo" style="margin-top:8px">${esc(X('owner'))}</button>` : ''}`);
  let mods = [...(t.modules || [])], status = t.status;
  if (!id) $('#f_name').oninput = e => { if (!$('#f_slug').dataset.edited) $('#f_slug').value = toSlug(e.target.value) };
  if (!id) $('#f_slug').oninput = e => { e.target.dataset.edited = 1 };
  sh.addEventListener('click', e => {
    const m = e.target.closest('[data-mod]'); if (m) { const k = m.dataset.mod; mods = mods.includes(k) ? mods.filter(x => x !== k) : [...mods, k]; m.classList.toggle('on') }
    const s = e.target.closest('[data-st]'); if (s) { status = s.dataset.st; $$('[data-st]', sh).forEach(b => b.classList.toggle('on', b === s)) }
  });
  $('#fSave').onclick = e => run(e.currentTarget, async () => {
    const v = k => ($('#f_' + k) || {}).value;
    const p = { name: v('name').trim(), contract_start: v('cs') || null, contract_end: v('ce') || null, setup_fee_cents: Math.round(+v('fee') * 100), yearly_cents: Math.round(+v('year') * 100), modules: mods, billing_note: v('note') };
    if (id) Object.assign(p, { id, status }); else Object.assign(p, { slug: toSlug(v('slug')), addr: v('addr') });
    if (!p.name) return toast(T('e_name'));
    if (!id && !/^[a-z0-9][a-z0-9-]{2,30}$/.test(p.slug)) return toast(X('slugH'));
    if (!id && RESERVED.includes(p.slug)) return toast(X('reserved'));
    await API.rpc('admin_save_tenant', { p }); closeSheet(); toast(T('saved')); await load();
  });
  if (id) $('#oGo').onclick = e => run(e.currentTarget, async () => {
    const n = $('#oN').value.trim(), u = slugU($('#oU').value || n), pw = genPw();
    if (!n) return toast(T('e_name'));
    await API.rpc('admin_create_owner', { p_tenant: id, p_user: u, p_pass: pw, p_name: n });
    const url = location.origin + '/' + t.slug + '/panel/', txt = TL(L, 'loginMsg', { r: t.name, n, url, u, p: pw });
    sheet(`<div class="done"><div class="big">🔑</div><h2>${esc(X('created'))}</h2></div>
     <div class="iban"><span>${esc(X('ownerU'))}</span><b>${esc(u)}</b><button data-copy="${esc(u)}">⧉</button><span>${esc(T('pass'))}</span><b>${esc(pw)}</b><button data-copy="${esc(pw)}">⧉</button><span>Link</span><b>${esc(url)}</b><button data-copy="${esc(url)}">⧉</button></div>
     <a class="btn w ok" style="margin-top:12px" href="https://wa.me/?text=${encodeURIComponent(txt)}" target="_blank" rel="noopener">💬 ${esc(X('share'))}</a>`);
    load();
  });
}
const slugU = v => String(v || '').trim().toLocaleLowerCase('tr').replace(/[çğıöşüäß]/g, c => ({ ç: 'c', ğ: 'g', ı: 'i', ö: 'o', ş: 's', ü: 'u', ä: 'a', ß: 'ss' }[c])).normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/\s+/g, '.').replace(/[^a-z0-9._-]/g, '').slice(0, 30);
function genPw() { const a = 'abcdefghjkmnpqrstuvwxyz', r = n => crypto.getRandomValues(new Uint32Array(1))[0] % n; return a[r(23)] + a[r(23)] + a[r(23)] + '-' + String(1000 + r(9000)) }

async function load() { A.list = await API.rpc('admin_tenants'); listView() }
document.addEventListener('click', e => {
  const t = e.target;
  const lg = t.closest('[data-lang]'); if (lg) { setLang(lg.dataset.lang); return listView() }
  const cp = t.closest('[data-copy]'); if (cp) return copy(cp.dataset.copy);
  if (t.closest('[data-new]')) return editSheet(null);
  const ed = t.closest('[data-edit]'); if (ed) return editSheet(ed.dataset.edit);
  const en = t.closest('[data-enter]'); if (en) return run(en, async () => { await API.rpc('admin_enter', { p_tenant: en.dataset.enter }); location.href = '/' + en.dataset.slug + '/panel/' });
  if (t.closest('[data-logout]')) return API.client().auth.signOut().then(() => location.reload());
});
async function start() {
  const me = await API.rpc('staff_me').catch(() => null);
  if (!me || !me.admin) return loginView(me ? X('noAdmin') : null);
  const { data } = await API.client().auth.getUser(); A.me = data.user && data.user.email;
  await API.rpc('admin_leave').catch(() => {});
  load();
}
(async function init() {
  setLang(L);
  if (!LIVE) { app().innerHTML = `<div class="wrap"><p style="padding:40px 0">${esc(T('demo'))}</p></div>`; return }
  const { data } = await API.client().auth.getSession(); if (!data.session) return loginView();
  start();
})();
