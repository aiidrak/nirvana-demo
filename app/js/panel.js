// Personel paneli: bu gece, takvim, telefon rezervasyonu, ayarlar
const P = { me: null, ov: null, night: null, data: null, view: 'list', tab: 'night', set: null, N: null };
const app = () => $('#app');
const SITE = BASE;
const RN = () => (P.info && P.info.restaurant && P.info.restaurant.name) || '';
const guestLink = t => BASE + '#t=' + t;
const isLead = () => P.me && ['owner', 'lead'].includes(P.me.role);
const run = (b, f) => busyBtn(b, async () => { try { await f() } catch (e) { toast(errText(e), 3500) } });

// ───── Giriş ─────
function loginView(msg) {
  app().innerHTML = `<div class="wrap" style="max-width:420px"><div class="hd" style="padding-top:40px"><div class="logo">${esc((RN() || 'A')[0].toUpperCase())}</div><div class="sp"><h1>${esc(RN() || 'Akilly')}</h1><div class="sub">${esc(T('login'))}</div></div>${langSw()}</div>
   <div class="card"><div class="fld"><label for="le">${esc(T('loginUser'))}</label><input id="le" class="inp" type="text" autocomplete="username" autocapitalize="none" autocorrect="off" spellcheck="false"></div>
   <div class="fld"><label for="lp">${esc(T('pass'))}</label><input id="lp" class="inp" type="password" autocomplete="current-password"></div>
   ${msg ? `<p class="sm" style="color:var(--bad);margin-bottom:10px">${esc(msg)}</p>` : ''}<button class="btn w" id="lb">${esc(T('login'))}</button>
   <button class="btn sm o w" id="lf" style="margin-top:10px">${esc(T('forgot'))}</button></div></div>`;
  $('#lf').onclick = e => busyBtn(e.currentTarget, async () => {
    const v = $('#le').value.trim(); if (!v.includes('@')) return toast(T('forgotU'), 5000);
    await API.client().auth.resetPasswordForEmail(v.toLowerCase(), { redirectTo: location.origin + location.pathname }); toast(T('forgotS'), 5000);
  });
  $('#lb').onclick = e => busyBtn(e.currentTarget, async () => {
    const { error } = await API.client().auth.signInWithPassword({ email: loginEmail($('#le').value), password: $('#lp').value });
    if (error) return loginView(T('loginBad'));
    start();
  });
  $('#lp').onkeydown = e => { if (e.key === 'Enter') $('#lb').click() };
}
const loginEmail = v => { v = v.trim(); return v.includes('@') ? v.toLowerCase() : slug(v) + '@' + SLUG + '.personel.invalid' };
const langSw = () => `<div class="langs">${LANGS.map(l => `<button data-lang="${l}" class="${l === L ? 'on' : ''}">${l.toUpperCase()}</button>`).join('')}</div>`;

// ───── Kabuk ─────
function shell(body) {
  const tabs = [['night', '🌙', T('tonight')], ['cal', '📅', T('cal')], ['new', '＋', T('newB')]];
  if (isLead()) tabs.push(['set', '⚙️', T('setT')]);
  const st = P.me && P.me.state, ce = P.me && P.me.contract_end;
  const warn = st === 'readonly' ? T('roT') : st === 'grace' ? T('grT', { d: Math.max(0, 14 - Math.floor((Date.now() - pd(ce)) / 864e5)) }) : '';
  app().innerHTML = `${LIVE ? '' : `<div class="demo">${esc(T('demo'))}</div>`}${warn ? `<div class="demo" style="background:var(--badBg);color:var(--bad)">${esc(warn)}</div>` : ''}${P.me && P.me.admin ? `<div class="demo" style="background:var(--card2);color:var(--mut)">Admin · ${esc(RN())} · <a href="/admin/" data-adminback>${esc(T('adminBack'))}</a></div>` : ''}<div class="wrap pw">${body}</div>
   <nav class="tabs">${tabs.map(([k, i, t]) => `<button data-tabk="${k}" class="${P.tab === k ? 'on' : ''}"><span>${i}</span>${esc(t)}</button>`).join('')}</nav>`;
}
function nightNav() {
  const N = P.ov.nights, i = N.findIndex(n => n.night === P.night), n = N[i];
  return `<div class="nnav"><button class="rb" data-nn="-1" ${i <= 0 ? 'disabled' : ''} aria-label="←">‹</button>
   <button class="sp nt" data-tabk="cal"><b>${esc(fDayL(P.night))}</b><small>${esc(T('night'))} ${i + 1}/${N.length} · ${esc(T('iftarAt', { t: n.iftar || '' }))}${P.night === P.ov.kadir ? ' · ★ ' + esc(T('kadir')) : ''}</small></button>
   <button class="rb" data-nn="1" ${i >= N.length - 1 ? 'disabled' : ''} aria-label="→">›</button></div>`;
}

// ───── Bu gece ─────
const bkAct = d => d.bookings.filter(b => ['active', 'seated'].includes(b.status));
function nightView() {
  const d = P.data, A = bkAct(d), ppl = A.reduce((a, b) => a + b.party, 0);
  const paid = A.filter(b => b.pay_status !== 'wait').reduce((a, b) => a + b.party, 0), wait = ppl - paid, noT = A.filter(b => !b.tables.length).length;
  let body = nightNav() + `<div class="stats"><div><b>${ppl}<small>/${P.ov.cap}</small></b><span>${esc(T('guests'))}</span></div><div class="ok"><b>${paid}</b><span>${esc(T('paidN'))}</span></div><div class="wt"><b>${wait}</b><span>${esc(T('waitN'))}</span></div><div><b>${noT}</b><span>${esc(T('unassigned'))}</span></div></div>
   ${A.some(b => b.status === 'active') ? `<button class="btn sm g w" data-remind style="margin-bottom:10px">🔔 ${esc(T('remind'))} · ${A.filter(b => b.status === 'active' && !b.reminded_at).length}/${A.filter(b => b.status === 'active').length}</button>` : ''}
   <div class="seg" style="margin-bottom:12px">${[['list', T('list')], ['salon', T('salon')], ['kit', T('kitchen')]].map(([k, t]) => `<button data-view="${k}" class="${P.view === k ? 'on' : ''}">${esc(t)}</button>`).join('')}</div>`;
  if (P.view === 'list') body += listHtml(d);
  else if (P.view === 'kit') body += kitHtml(d);
  else body += `<div class="key"><span><i style="background:#e0b23a"></i>${esc(T('waitN'))}</span><span><i style="background:#c8463b"></i>${esc(T('paidN'))}</span><span><i style="background:#9a6a40"></i>${esc(T('freeN'))}</span></div><div id="nBox" class="s3box" style="height:60dvh"></div>`;
  shell(body);
  if (P.view === 'salon') mountSalon();
}
function listHtml(d) {
  const L0 = d.bookings.slice().sort((a, b) => (a.status === 'noshow') - (b.status === 'noshow') || (a.tables[0] || 999) - (b.tables[0] || 999));
  if (!L0.length) return `<p class="mut" style="text-align:center;padding:30px 0">—</p>`;
  return L0.map(b => {
    const g = b.guest, lb = b.tables.map(id => (d.layout.tables.find(t => t.id === id) || {}).label).join('+');
    const pay = b.pay_status === 'wait' ? `<span class="pill p-wait">⏳ ${eur(b.amount_cents)}</span>` : b.pay_status === 'paid' ? `<span class="pill p-paid">✓ ${eur(b.amount_cents)}${b.pay_method ? ' · ' + esc(b.pay_method) : ''}</span>` : '';
    const st = b.status === 'seated' ? `<span class="pill p-conf">${esc(T('arrived'))}</span>` : b.status === 'noshow' ? `<span class="pill p-bad">${esc(T('noshow'))}</span>` : b.confirmed ? `<span class="pill p-conf">✓ ${esc(T('st_conf'))}</span>` : '';
    const mn = Object.keys(b.menu || {}).length ? d.menus.filter(m => b.menu[m.id]).map(m => `${b.menu[m.id]}× ${esc(pick(m.name))}`).join(', ') : '';
    return `<div class="bk${b.status === 'noshow' ? ' cx' : ''}"><div class="top"><button class="tchip${lb ? '' : ' no'}" data-asg="${b.id}">${lb ? esc(lb) : '＋'}</button>
     <div class="tx"><b>${esc(g.name)} · ${b.party}</b><small>${g.blocked ? '⛔ ' : ''}${g.noshows ? `⚠️ ${g.noshows}× ${esc(T('noshow'))} · ` : ''}<a href="tel:${esc((g.phone || '').replace(/\s/g, ''))}">${esc(g.phone || '')}</a>${mn ? '<br>' + mn : ''}${b.guest_note ? '<br>💬 ' + esc(b.guest_note) : ''}${b.note ? '<br>📝 ' + esc(b.note) : ''}</small>
     <div class="row wrapr" style="gap:4px;margin-top:5px">${pay}${st}${b.pos_booked ? '<span class="pill p-none">🧾 Kasse</span>' : ''}${b.reminded_at ? `<span class="pill p-none">🔔 ${esc(T('reminded'))}</span>` : ''}${b.pay_status === 'refunded' ? `<span class="pill p-none">${esc(T('st_refunded'))}</span>` : ''}</div></div></div>
     <div class="acts">${b.status === 'active' ? `<button class="btn sm g" data-wa="${b.id}">💬 ${esc(T('waSend'))}</button>${b.pay_status === 'wait' ? `<button class="btn sm g" data-up="${b.id}" data-p='{"pay":"iban"}'>🏦 ${esc(T('ibanIn'))}</button>` : `<button class="btn sm ok" data-up="${b.id}" data-p='{"status":"seated"}'>✓ ${esc(T('arrived'))}</button>`}` : ''}<button class="btn sm o" data-more="${b.id}" aria-label="…">⋯</button></div></div>`;
  }).join('');
}
function kitHtml(d) {
  const A = bkAct(d), c = {}; let pre = 0;
  A.forEach(b => Object.entries(b.menu || {}).forEach(([k, v]) => { c[k] = (c[k] || 0) + v; pre += v }));
  const ppl = A.reduce((a, b) => a + b.party, 0);
  return `<div class="card"><div class="kit">${d.menus.map(m => `<div><b>${c[m.id] || 0}</b><span>${esc(pick(m.name))}</span></div>`).join('')}<div><b>${ppl - pre}</b><span>${esc(T('noPre'))}</span></div></div>
   <p class="sm mut" style="margin-top:12px">${esc(T('iftarAt', { t: d.iftar || '' }))} · ${ppl} ${esc(T('ppl'))}</p></div>`;
}
function tableState(id) {
  const b = bkAct(P.data).find(x => x.tables.includes(id));
  if (!b) return 'wood'; return b.pay_status === 'wait' ? 'pay' : 'paid';
}
function mountSalon() {
  s3SetLayout(P.data.layout);
  S3C.pay = '#e0b23a'; S3C.paid = '#c8463b';
  S3.onTap = id => { const b = bkAct(P.data).find(x => x.tables.includes(id)); if (b) moreSheet(b.id); else toast(T('table') + ' ' + id + ' · ' + T('freeN')) };
  if (!s3Mount($('#nBox'))) { $('#nBox').className = 'plan2'; $('#nBox').innerHTML = plan2d(P.data.layout.tables.filter(t => t.open), i => ({ wood: '#9a6a40', pay: '#e0b23a', paid: '#c8463b' }[tableState(i)])); return }
  s3Paint(tableState);
}

// Masa ata: personel istediği masaları birleştirebilir
function assignSheet(id) {
  const d = P.data, b = d.bookings.find(x => x.id === id), T0 = d.layout.tables.filter(t => t.open);
  const taken = new Set(bkAct(d).filter(x => x.id !== id).flatMap(x => x.tables));
  const seats = ids => ids.reduce((a, i) => a + ((T0.find(t => t.id === i) || {}).seats || 0), 0);
  const units = T0.map(t => [t.id]).concat(d.layout.combos).filter(u => u.every(i => T0.find(t => t.id === i) && !taken.has(i)) && seats(u) >= b.party && seats(u) <= b.party + 4).sort((a, c) => seats(a) - seats(c) || a.length - c.length);
  let sel = b.tables.slice();
  const sh = sheet(`<h2>${esc(T('tablesFor', { n: b.guest.name, p: b.party }))}</h2><p class="sm mut">${esc(T('pickTables'))}</p>
   <div id="aBox" class="s3box" style="height:44dvh;margin-top:10px"></div><div class="tl" id="aL"></div>
   <div class="row" style="margin-top:12px"><button class="btn o" id="aNone">${esc(T('noTables'))}</button><button class="btn sp" id="aSave">${esc(T('save'))}</button></div>`, 'full');
  const paint = () => {
    $('#aL').innerHTML = `<span class="sm b" style="width:100%">${sel.length ? '✓ ' + sel.map(i => T0.find(t => t.id === i).label).join(' + ') + ' · ' + seats(sel) + ' ' + esc(T('ppl')) : ''}</span>` + units.slice(0, 10).map(u => `<button class="free${u.join() === sel.join() ? ' on' : ''}" data-u="${u.join(',')}">${u.map(i => esc(T0.find(t => t.id === i).label)).join('+')} · ${seats(u)}</button>`).join('');
    if (S3.E) s3Paint(i => sel.includes(i) ? 'sel' : !T0.find(t => t.id === i) ? 'cl' : taken.has(i) ? 'busy' : 'ok'); else $('#aBox').innerHTML = plan2d(T0, i => sel.includes(i) ? '#f2b53a' : taken.has(i) ? '#a7a39d' : '#3fae6d');
  };
  const tog = i => { if (taken.has(i)) return toast(T('e_taken')); sel = sel.includes(i) ? sel.filter(x => x !== i) : [...sel, i].sort((a, c) => a - c); paint() };
  s3SetLayout(d.layout); S3.onTap = tog;
  if (!s3Mount($('#aBox'))) $('#aBox').className = 'plan2';
  paint();
  sh.addEventListener('click', e => { const u = e.target.closest('[data-u]'); if (u) { sel = u.dataset.u.split(',').map(Number); paint() } const r = e.target.closest('[data-t2]'); if (r) tog(+r.dataset.t2) });
  const save = async t => { await API.rpc('staff_update_booking', { p_id: id, p: { tables: t } }); closeSheet(); toast(T('saved')); refresh() };
  $('#aSave').onclick = e => run(e.currentTarget, () => save(sel));
  $('#aNone').onclick = e => run(e.currentTarget, () => save([]));
}
function plan2d(tabs, col) {
  const xs = tabs.flatMap(t => [t.x, t.x + t.w]), ys = tabs.flatMap(t => [t.y, t.y + t.h]);
  const x0 = Math.min(...xs) - 10, y0 = Math.min(...ys) - 10, w = Math.max(...xs) - x0 + 10, h = Math.max(...ys) - y0 + 10;
  return `<svg viewBox="${x0} ${y0} ${w} ${h}">${tabs.map(t => `<g data-t2="${t.id}" style="cursor:pointer"><rect x="${t.x}" y="${t.y}" width="${t.w}" height="${t.h}" rx="5" fill="${col(t.id)}"/><text x="${t.x + t.w / 2}" y="${t.y + t.h / 2 + 4}" text-anchor="middle" font-size="11" font-weight="700" fill="#fff">${esc(t.label)}</text></g>`).join('')}</svg>`;
}

// Diğer işlemler
function moreSheet(id) {
  const b = P.data.bookings.find(x => x.id === id), g = b.guest, own = P.me.role === 'owner';
  const B = (p, t, c = 'g') => `<button class="btn sm ${c}" data-up="${id}" data-p='${JSON.stringify(p)}'>${esc(t)}</button>`;
  const sh = sheet(`<h2>${esc(g.name)} · ${b.party} ${esc(T('ppl'))}</h2><p class="sm mut">${esc(fDayL(b.night))} · ${esc(b.ref)}${g.phone ? ' · ' + esc(g.phone) : ''}</p>
   <div class="col" style="margin-top:14px">
    <div class="row wrapr">${B({ status: 'seated' }, '✓ ' + T('arrived'), 'ok')}${B({ status: 'noshow' }, T('noshow'), 'o')}${B({ status: 'active' }, '↺', 'o')}</div>
    ${b.pay_status === 'wait' ? `<div class="row wrapr">${B({ pay: 'iban' }, '🏦 ' + T('ibanIn'))}${B({ pay: 'cash' }, '💶 ' + T('cashIn'))}${isLead() ? B({ pay: 'none' }, '✕ ' + T('setDep'), 'o') : ''}</div>` : ''}
    ${b.pay_status === 'paid' && isLead() ? `<div class="row"><button class="btn sm o" data-refund="${id}">↩︎ ${esc(T('refund'))}</button></div>` : ''}
    ${b.pay_status === 'paid' ? `<label class="tg"><span class="tx">🧾 ${esc(T('pos'))}</span><input type="checkbox" class="sw" id="mPos" ${b.pos_booked ? 'checked' : ''}></label>` : ''}
    <div class="row"><span class="sp b">${esc(T('party'))}</span><button class="rb" data-pp="-1">−</button><b id="mP" style="min-width:26px;text-align:center">${b.party}</b><button class="rb" data-pp="1">+</button></div>
    <div class="fld" style="margin:0"><input id="mNote" class="inp" placeholder="📝" value="${esc(b.note || '')}"></div>
    <div class="row"><button class="btn sm g" data-wa="${id}">💬 ${esc(T('waLink'))}</button><button class="btn sm g" id="mCopy">⧉ Link</button><span class="sp"></span><button class="btn sm d" data-up="${id}" data-p='{"status":"cancelled"}' data-ask>${esc(T('cxl'))}</button></div>
    ${own ? `<div class="sec">⛔ ${esc(T('blk'))}</div><div class="row wrapr">${[[null, T('blk0')], ['pay', T('setDepOn')], ['full', '⛔ ' + T('blkFull')]].map(([k, t]) => `<button class="btn sm ${(g.blocked || null) === k ? '' : 'o'}" data-blk="${k}">${esc(t)}</button>`).join('')}</div>` : ''}
    <button class="btn w" id="mSave">${esc(T('save'))}</button></div>`);
  let pp = b.party;
  sh.addEventListener('click', e => {
    const q = e.target.closest('[data-pp]'); if (q) { pp = Math.max(1, pp + +q.dataset.pp); $('#mP').textContent = pp }
    const k = e.target.closest('[data-blk]'); if (k) run(k, async () => { const v = k.dataset.blk === 'null' ? null : k.dataset.blk; await API.rpc('staff_block', { p_guest: g.id, p_level: v, p_reason: v ? 'manual' : null, p_note: null }); toast(T('saved')); closeSheet(); refresh() });
  });
  $('#mCopy').onclick = () => copy(guestLink(g.token));
  $('#mSave').onclick = e => run(e.currentTarget, async () => {
    const p = {}; if (pp !== b.party) p.party = pp; if (($('#mNote').value || '') !== (b.note || '')) p.note = $('#mNote').value; if ($('#mPos') && $('#mPos').checked !== !!b.pos_booked) p.pos_booked = $('#mPos').checked;
    if (Object.keys(p).length) await API.rpc('staff_update_booking', { p_id: id, p }); closeSheet(); refresh();
  });
}

// WhatsApp: personelin telefonundan, misafirin dilinde
function waText(g, nights, party, amount, due, token) {
  const l = LANGS.includes(g.lang) ? g.lang : 'de', o = L; L = l;
  const ns = nights.map(n => fDay(n)).join(', ');
  const s = T('waMsg', { r: RN(), n: (g.name || '').split(' ')[0], nights: ns, p: party, dep: amount ? T('waDep', { a: eur(amount), d: fDT(due) }) : '', link: guestLink(token) });
  L = o; return s;
}
function openWa(phone, text) { location.href = `https://wa.me/${waPhone(phone)}?text=${encodeURIComponent(text)}` }
function waBooking(id) {
  const b = P.data.bookings.find(x => x.id === id), same = P.data.bookings.filter(x => x.ref === b.ref && x.status === 'active');
  const amt = same.filter(x => x.pay_status === 'wait').reduce((a, x) => a + x.amount_cents, 0);
  openWa(b.guest.phone, waText(b.guest, same.map(x => x.night), b.party, amt, b.due_at, b.guest.token));
}

// Hatırlatmalar: her misafire kendi dilinde, personelin WhatsApp'ından
function remindSheet() {
  const d = P.data, today = P.night === todayIso();
  const L0 = bkAct(d).filter(b => b.status === 'active').sort((a, b) => !!a.reminded_at - !!b.reminded_at);
  const txt = b => { const l = LANGS.includes(b.guest.lang) ? b.guest.lang : 'de', n = (b.guest.name || '').split(' ')[0];
    return TL(l, today ? 'remindMsg' : 'remindMsg2', { r: RN(), n, t: d.iftar || '', p: b.party, d: (() => { const o = L; L = l; const s = fDayL(b.night); L = o; return s })(), link: guestLink(b.guest.token) }) };
  const sh = sheet(`<h2>🔔 ${esc(T('remindT', { d: fDayL(P.night) }))}</h2><p class="sm mut" style="margin-bottom:12px">${esc(T('remindS'))}</p>
   ${L0.map(b => `<div class="tg"><span class="tx">${esc(b.guest.name)} · ${b.party}<small>${esc(b.guest.phone || '')}${b.reminded_at ? ' · ✓ ' + esc(T('reminded')) : ''}</small></span>
    <a class="btn sm ${b.reminded_at ? 'g' : 'ok'}" data-rm="${b.id}" href="https://wa.me/${waPhone(b.guest.phone)}?text=${encodeURIComponent(txt(b))}" target="_blank" rel="noopener">💬</a></div>`).join('')}`);
  sh.addEventListener('click', e => { const a = e.target.closest('[data-rm]'); if (!a) return; API.rpc('staff_mark', { p_id: a.dataset.rm, p_what: 'reminded' }).then(() => { const b = P.data.bookings.find(x => x.id === a.dataset.rm); if (b) b.reminded_at = new Date().toISOString(); a.classList.replace('ok', 'g'); }).catch(() => {}) });
}

// ───── Takvim ─────
function calView() {
  const N = P.ov.nights, cap = P.ov.cap;
  shell(`<h2 style="margin:10px 0 12px">${esc(T('cal'))}</h2>${N.map((n, i) => { const pc = Math.min(100, n.people / cap * 100), pp = Math.min(100, n.paid / cap * 100);
    return `<button class="crow${n.night === P.night ? ' on' : ''}" data-go="${n.night}"><span class="cd"><b>${pd(n.night).getDate()}</b><small>${esc(pd(n.night).toLocaleDateString(LOC(), { weekday: 'short' }))}</small></span>
     <span class="sp"><span class="cbar"><i class="w" style="width:${pc}%"></i><i class="p" style="width:${pp}%"></i></span><small>${n.people}/${cap} ${esc(T('ppl'))} · ${n.count} · ${esc(n.iftar || '')}${n.wait ? ` · <b style="color:var(--warn)">${n.wait} ⏳</b>` : ''}${n.night === P.ov.kadir ? ' · ★' : ''}</small></span><span class="mut">›</span></button>` }).join('')}`);
}

// ───── Telefon rezervasyonu ─────
function newView() {
  const N = P.N || (P.N = { phone: '', name: '', party: 2, nights: new Set([P.night]), menu: {}, pay: P.set ? P.set.data.dep.on !== false : true, note: '', found: null, mOpen: false });
  const menus = P.data.menus;
  shell(`<h2 style="margin:10px 0 12px">${esc(T('newT'))}</h2>
   <div class="fld"><label for="np">${esc(T('phone'))}</label><input id="np" class="inp" type="tel" inputmode="tel" value="${esc(N.phone)}" placeholder="0176 …"><span class="h" id="nf">${N.found ? (N.found.blocked ? `<b style="color:var(--bad)">⛔ ${esc(T('blockedW'))}</b>` : '✓ ' + esc(T('known', { v: N.found.visits }))) : ''}</span></div>
   <div class="fld"><label for="nn">${esc(T('name'))}</label><input id="nn" class="inp" value="${esc(N.name)}"></div>
   <div class="ctr"><span class="lb">${esc(T('party'))}</span><div class="v"><button class="rb" data-np="-1">−</button><b>${N.party}</b><button class="rb" data-np="1">+</button></div></div>
   <div class="fld"><label>${esc(T('nights'))}</label><div class="mini">${'<i></i>'.repeat((pd(P.ov.nights[0].night).getDay() + 6) % 7)}${P.ov.nights.map(n => { const full = n.people + N.party > P.ov.cap; return `<button class="${N.nights.has(n.night) ? 'on' : ''}${full ? ' full' : ''}" data-nd="${n.night}"><b>${pd(n.night).getDate()}</b><small>${P.ov.cap - n.people}</small></button>` }).join('')}</div></div>
   <button class="btn sm o" data-mo style="margin-bottom:10px">${N.mOpen ? '▾' : '▸'} ${esc(T('menuT'))}${Object.keys(N.menu).length ? ' · ' + Object.values(N.menu).reduce((a, b) => a + b, 0) : ''}</button>
   ${N.mOpen ? menus.map(m => `<div class="menu"><div class="tx"><b>${esc(pick(m.name))}</b><small>${eur(m.price_cents)}</small></div><div class="mq"><button class="rb" data-nm="${m.id}" data-d="-1">−</button><b>${N.menu[m.id] || 0}</b><button class="rb" data-nm="${m.id}" data-d="1">+</button></div></div>`).join('') : ''}
   <label class="tg"><span class="tx">${esc(T('depAsk'))}</span><input type="checkbox" class="sw" id="nPay" ${N.pay ? 'checked' : ''}></label>
   <div class="fld" style="margin-top:8px"><input id="nNote" class="inp" placeholder="📝" value="${esc(N.note)}"></div>
   <button class="btn w" id="nGo">${esc(T('book'))}</button>`);
  let tm; $('#np').oninput = e => { N.phone = e.target.value; clearTimeout(tm); tm = setTimeout(async () => { if (N.phone.replace(/\D/g, '').length < 7) return; N.found = await API.rpc('staff_find_guest', { p_phone: N.phone }).catch(() => null); if (N.found && !$('#nn').value) { N.name = N.found.name; $('#nn').value = N.name } $('#nf').innerHTML = N.found ? (N.found.blocked ? `<b style="color:var(--bad)">⛔ ${esc(T('blockedW'))}</b>` : '✓ ' + esc(T('known', { v: N.found.visits }))) : '' }, 350) };
  $('#nn').oninput = e => N.name = e.target.value; $('#nNote').oninput = e => N.note = e.target.value; $('#nPay').onchange = e => N.pay = e.target.checked;
  $('#nGo').onclick = e => run(e.currentTarget, async () => {
    if (!N.name.trim()) return toast(T('e_name')); if (!N.nights.size) return toast(T('e_nights'));
    const nights = [...N.nights].sort();
    const r = await API.rpc('staff_book', { p_phone: N.phone, p_name: N.name, p_party: N.party, p_nights: nights, p_menu: Object.keys(N.menu).length ? N.menu : null, p_note: N.note || null, p_pay: N.pay });
    P.N = null;
    const pi = r.pay ? await API.rpc('pay_info', { p_ref: r.ref }) : null;
    const txt = waText({ name: r.name, lang: r.lang }, nights, N.party, pi ? pi.amount_cents : 0, pi && pi.due_at, r.token);
    sheet(`<div class="done"><div class="big">✅</div><h2>${esc(T('created'))}</h2><p class="mut">${esc(r.name)} · ${N.party} ${esc(T('ppl'))} · ${nights.map(fDay).join(', ')}</p></div>
     <p class="note" style="margin:8px 0 12px">🗣️ ${esc(T('sayGuest'))}</p>
     <a class="btn w ok" href="https://wa.me/${waPhone(r.phone)}?text=${encodeURIComponent(txt)}" target="_blank" rel="noopener">💬 ${esc(T('sendNow'))}</a>
     <a class="btn w g" style="margin-top:8px" href="sms:${esc(r.phone.replace(/\s/g, ''))}?&body=${encodeURIComponent(txt)}">✉️ SMS</a>
     <p class="xs mut" style="margin-top:12px;white-space:pre-wrap">${esc(txt)}</p>`);
    refresh();
  });
}

// ───── Ayarlar ─────
async function setView() {
  P.set = await API.rpc('staff_settings'); const s = P.set, d = s.data, dep = d.dep || {}, r = d.restaurant || {};
  const reqs = P.me.role === 'owner' ? await API.rpc('staff_requests').catch(() => []) : [];
  const chk = [!dep.iban_no && dep.iban && T('chkIban'), !r.phone && T('chkPhone'), !r.impressum && T('chkImp')].filter(Boolean);
  const tg = (id, on, t, sub) => `<label class="tg"><span class="tx">${esc(t)}${sub ? `<small>${esc(sub)}</small>` : ''}</span><input type="checkbox" class="sw" id="${id}" ${on ? 'checked' : ''}></label>`;
  const inp = (id, v, t, type = 'text') => `<div class="fld"><label for="${id}">${esc(t)}</label><input id="${id}" class="inp" type="${type}" value="${esc(v ?? '')}"></div>`;
  shell(`<h2 style="margin:10px 0 12px">${esc(T('setT'))}</h2>
   ${s.plan ? `<div class="card" style="margin-bottom:12px"><b>📄 ${esc(T('planT'))}</b><div class="iban" style="margin-top:8px;grid-template-columns:auto 1fr"><span>${esc(T('planEnd'))}</span><b>${s.plan.contract_end ? esc(pd(s.plan.contract_end).toLocaleDateString(LOC())) : '—'}</b><span>${esc(T('planYear'))}</span><b>${eur(s.plan.yearly_cents)}</b><span>${esc(T('planMods'))}</span><b>${esc((s.plan.modules || []).join(', '))}</b></div><p class="xs mut" style="margin-top:6px">${esc(T('planNote'))}</p></div>` : ''}
   ${chk.length ? `<div class="card" style="border-color:var(--warn);background:var(--warnBg);margin-bottom:12px"><b>⚠️ ${esc(T('check'))}</b><p class="sm">${chk.map(esc).join(' · ')}</p></div>` : ''}
   <button class="crow" data-layout style="margin-bottom:12px"><span style="font-size:24px">🪑</span><span class="sp"><b>${esc(T('lyBtn'))}</b><br><small>${esc(T('lyBtnS'))}</small></span><span class="mut">›</span></button>
   <div class="card">${tg('sOn', d.on !== false, T('setRam'))}</div>
   <div class="sec">${esc(T('setDep'))}</div><div class="card">${tg('sDep', dep.on !== false, T('setDepOn'))}${tg('sFull', dep.full !== false, T('setFull'))}
    <div class="row" style="margin-top:10px">${inp('sPer', ((dep.per_cents ?? 1000) / 100).toFixed(2), T('setPer') + ' (€)', 'number')}${inp('sHrs', dep.hours ?? 24, T('setHours'), 'number')}</div></div>
   <div class="sec">${esc(T('setMethods'))}</div><div class="card">${tg('sCard', dep.card, '💳 ' + T('payCard'), T('stripeNote'))}${tg('sPP', dep.paypal, '🅿️ PayPal')}${tg('sIban', dep.iban !== false, '🏦 ' + T('payIban'))}
    ${inp('sHold', dep.holder, T('holder'))}${inp('sIbanNo', dep.iban_no, 'IBAN')}${inp('sBic', dep.bic, T('setBic'))}</div>
   <div class="sec">${esc(T('polSet'))}</div><div class="card"><textarea id="sPol" class="inp" rows="3">${esc(pick(d.policy) || T('polDef'))}</textarea></div>
   <div class="sec">${esc(T('setRest'))}</div><div class="card">${inp('rPh', r.phone, T('rPhone'), 'tel')}${inp('rEm', r.email, T('email'), 'email')}
    <div class="fld"><label for="rImp">${esc(T('rImp'))}</label><textarea id="rImp" class="inp" rows="4">${esc(r.impressum || '')}</textarea></div></div>
   <button class="btn w" id="sSave" style="margin-top:12px">${esc(T('save'))}</button>
   <div class="sec">${esc(T('setMenus'))}</div><div id="mL">${s.menus.map(menuRow).join('')}</div><button class="btn sm o" data-madd>${esc(T('addMenu'))}</button>
   <div class="sec">${esc(T('setZones'))}</div><div class="card">${s.zones.map(z => tg('z_' + z.code, z.open, pick(z.name))).join('')}</div>
   <div class="sec">${esc(T('setTimes'))}</div><p class="sm mut" style="margin-bottom:8px">${esc(T('setTimesS'))}</p><div class="times">${Object.keys(s.iftar).sort().map(n => `<label><span>${esc(fDay(n))}</span><input type="time" class="inp" data-it="${n}" value="${esc(s.iftar[n])}"></label>`).join('')}</div>
   <button class="btn sm g" id="sTimes" style="margin-top:8px">${esc(T('save'))}</button>
   ${reqs && reqs.length ? `<div class="sec">⚠️ ${esc(T('reqT'))}</div><div class="card" style="border-color:var(--warn)">${reqs.map(q => `<div class="tg"><span class="tx">${esc(q.name)}<small>${esc(q.phone || '')} · ${esc(fDT(q.at))}</small></span><button class="btn sm d" data-reqdel="${q.id}">${esc(T('reqDel'))}</button></div>`).join('')}</div>` : ''}
   ${s.staff ? `<div class="sec">${esc(T('setStaff'))}</div><div class="card" id="stL">${s.staff.map(x => `<div class="tg"><span class="tx">${esc(x.name)}<small>👤 ${esc(x.login)}</small></span>
     ${x.id === s.me ? `<span class="pill p-none">${esc(T('role_' + x.role))}</span>` : `<select class="inp" style="width:auto;padding:6px" data-srole="${x.id}">${['waiter', 'lead', 'owner'].map(r => `<option value="${r}" ${r === x.role ? 'selected' : ''}>${esc(T('role_' + r))}</option>`).join('')}</select><button class="btn sm g" data-spass="${x.id}" data-sl="${esc(x.login)}" aria-label="${esc(T('resetPass'))}">🔑</button><button class="btn sm d" data-sdel="${x.id}" aria-label="${esc(T('remove'))}">✕</button>`}</div>`).join('')}
    <div class="sec" style="margin-top:14px">${esc(T('addStaff'))}</div>
    <div class="row"><div class="fld sp"><label for="stN">${esc(T('name'))}</label><input id="stN" class="inp" autocomplete="off"></div><div class="fld"><label for="stR">${esc(T('role'))}</label><select id="stR" class="inp">${['waiter', 'lead', 'owner'].map(r => `<option value="${r}">${esc(T('role_' + r))}</option>`).join('')}</select></div></div>
    <div class="fld"><label for="stU">${esc(T('user'))}</label><input id="stU" class="inp" autocapitalize="none" autocorrect="off" spellcheck="false"><span class="h">${esc(T('userH'))}</span></div>
    <div class="fld"><label for="stP">${esc(T('pass'))}</label><div class="row"><input id="stP" class="inp" type="text" autocomplete="new-password" value="${genPass()}"><button class="btn sm g" id="stGen" aria-label="↻">↻</button></div><span class="h">${esc(T('passMin'))}</span></div>
    <button class="btn w" id="stGo">${esc(T('addStaffB'))}</button></div>` : ''}
   <p style="margin-top:24px"><button class="btn sm o" data-logout>${esc(T('logout'))}</button> ${langSw()}</p>`);
  $('#sSave').onclick = e => run(e.currentTarget, async () => {
    const v = id => $('#' + id).value.trim(), c = id => $('#' + id).checked;
    await API.rpc('staff_save_settings', { p: { on: c('sOn'),
      dep: { ...dep, on: c('sDep'), full: c('sFull'), per_cents: Math.round(parseFloat(v('sPer').replace(',', '.') || 0) * 100), hours: +v('sHrs') || 24, card: c('sCard'), paypal: c('sPP'), iban: c('sIban'), holder: v('sHold'), iban_no: v('sIbanNo').toUpperCase(), bic: v('sBic').toUpperCase() },
      restaurant: { ...r, phone: v('rPh'), email: v('rEm'), impressum: $('#rImp').value },
      policy: { ...(d.policy || {}), [L]: $('#sPol').value.trim() } } });
    toast(T('saved')); setView();
  });
  $$('[id^=z_]').forEach(x => x.onchange = () => API.rpc('staff_zone', { p_code: x.id.slice(2), p_open: x.checked }).then(() => toast(T('saved'))).catch(e => toast(errText(e))));
  $('#sTimes').onclick = e => run(e.currentTarget, async () => { const p = {}; $$('[data-it]').forEach(i => p[i.dataset.it] = i.value); await API.rpc('staff_save_iftar', { p }); toast(T('saved')) });
  if ($('#stGo')) {
    $('#stGen').onclick = () => $('#stP').value = genPass();
    // Kullanıcı adı addan kendiliğinden oluşur (değiştirilebilir)
    let uEdited = false;
    $('#stN').oninput = () => { if (!uEdited) $('#stU').value = slug($('#stN').value) };
    $('#stU').oninput = () => { uEdited = true };
    $('#stU').onblur = () => { $('#stU').value = slug($('#stU').value) };
    $('#stGo').onclick = e => run(e.currentTarget, async () => {
      const n = $('#stN').value.trim(), u = slug($('#stU').value || n), pw = $('#stP').value.trim();
      if (!n) { $('#stN').focus(); return toast(T('e_name')) }
      $('#stU').value = u;
      await API.rpc('staff_create', { p_user: u, p_pass: pw, p_name: n, p_role: $('#stR').value });
      await setView(); loginCard(n, u, pw);
    });
    $$('[data-srole]').forEach(x => x.onchange = () => API.rpc('staff_update', { p_id: x.dataset.srole, p_role: x.value }).then(() => toast(T('saved'))).catch(er => toast(errText(er))));
    $$('[data-spass]').forEach(x => x.onclick = () => run(x, async () => { const pw = genPass(); if (!confirm(T('resetPass') + '?')) return; await API.rpc('staff_set_pass', { p_id: x.dataset.spass, p_pass: pw }); loginCard('', x.dataset.sl, pw) }));
    $$('[data-sdel]').forEach(x => x.onclick = () => run(x, async () => { if (!confirm(T('remove') + '?')) return; await API.rpc('staff_update', { p_id: x.dataset.sdel, p_role: null }); toast(T('saved')); setView() }));
  }
}
// "Ahmet Yılmaz" → "ahmet.yilmaz"
const slug = v => String(v || '').trim().toLocaleLowerCase('tr').replace(/[çğıöşüäß]/g, c => ({ ç: 'c', ğ: 'g', ı: 'i', ö: 'o', ş: 's', ü: 'u', ä: 'a', ß: 'ss' }[c])).normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/\s+/g, '.').replace(/[^a-z0-9._-]/g, '').replace(/\.{2,}/g, '.').replace(/^[.-]+|[.-]+$/g, '').slice(0, 30);
// Kolay okunur şifre: 3 harf + 4 rakam (ör. kar-4821)
function genPass() { const a = 'abcdefghjkmnpqrstuvwxyz', r = n => crypto.getRandomValues(new Uint32Array(1))[0] % n; return a[r(23)] + a[r(23)] + a[r(23)] + '-' + String(1000 + r(9000)) }
function loginCard(n, u, pw) {
  const url = SITE + 'panel/', txt = T('loginMsg', { r: RN(), n: n || u, url, u, p: pw });
  sheet(`<div class="done"><div class="big">🔑</div><h2>${esc(T('staffCreated'))}</h2></div>
   <div class="iban"><span>${esc(T('user'))}</span><b>${esc(u)}</b><button data-copy="${esc(u)}">⧉</button><span>${esc(T('pass'))}</span><b>${esc(pw)}</b><button data-copy="${esc(pw)}">⧉</button><span>Link</span><b>${esc(url)}</b><button data-copy="${esc(url)}">⧉</button></div>
   <p class="sm mut" style="margin:10px 0">${esc(T('shareLoginS'))}</p>
   <a class="btn w ok" href="https://wa.me/?text=${encodeURIComponent(txt)}" target="_blank" rel="noopener">💬 ${esc(T('shareLogin'))}</a>`);
}
const menuRow = m => `<div class="menu" data-mid="${m.id}"><div class="tx"><b>${esc(pick(m.name))}</b><small>${esc(pick(m.descr))}</small></div><span class="pr">${eur(m.price_cents)}</span>${m.active ? '' : '<span class="pill p-none">off</span>'}<button class="btn sm g" data-medit="${m.id}">✎</button></div>`;
function menuSheet(id) {
  const m = id ? P.set.menus.find(x => x.id === id) : { name: {}, descr: {}, price_cents: 0, active: true };
  const sh = sheet(`<h2>${esc(T('setMenus'))}</h2>${LANGS.map(l => `<div class="fld"><label>${esc(T('mName'))} · ${l.toUpperCase()}</label><input class="inp" data-mn="${l}" value="${esc(m.name[l] || '')}"></div><div class="fld"><label>${esc(T('mDesc'))} · ${l.toUpperCase()}</label><input class="inp" data-md="${l}" value="${esc(m.descr[l] || '')}"></div>`).join('')}
   <div class="fld"><label>${esc(T('price'))}</label><input id="mpr" class="inp" type="number" step="0.1" value="${(m.price_cents / 100).toFixed(2)}"></div>
   <label class="tg"><span class="tx">${esc(T('active'))}</span><input type="checkbox" class="sw" id="mac" ${m.active ? 'checked' : ''}></label>
   <div class="row" style="margin-top:12px">${id ? `<button class="btn d" id="mdel">${esc(T('del'))}</button>` : ''}<button class="btn sp" id="msv">${esc(T('save'))}</button></div>`);
  const val = () => { const n = {}, d = {}; $$('[data-mn]', sh).forEach(i => i.value.trim() && (n[i.dataset.mn] = i.value.trim())); $$('[data-md]', sh).forEach(i => i.value.trim() && (d[i.dataset.md] = i.value.trim())); return { id: id || null, name: n, descr: d, price_cents: Math.round(parseFloat($('#mpr').value || 0) * 100), active: $('#mac').checked } };
  $('#msv').onclick = e => run(e.currentTarget, async () => { const v = val(); if (!Object.keys(v.name).length) return toast(T('e_name')); await API.rpc('staff_save_menu', { p: v }); closeSheet(); setView(); refresh(true) });
  if ($('#mdel')) $('#mdel').onclick = e => run(e.currentTarget, async () => { if (!confirm(T('del') + '?')) return; await API.rpc('staff_save_menu', { p: { id, delete: true } }); closeSheet(); setView() });
}

// ───── Yönlendirme ve olaylar ─────
async function refresh(quiet) {
  try {
    const [ov, d] = await Promise.all([API.rpc('staff_overview'), API.rpc('staff_night', { p_night: P.night })]);
    ov.kadir = P.kadir; P.ov = ov; P.data = d;
  } catch (e) { return toast(errText(e)) }
  render();
}
function render() { if (P.tab === 'night') nightView(); else if (P.tab === 'cal') calView(); else if (P.tab === 'new') newView(); else if (P.tab === 'set') setView() }
document.addEventListener('click', e => {
  const t = e.target;
  const lg = t.closest('[data-lang]'); if (lg) { setLang(lg.dataset.lang); return P.me ? render() : loginView() }
  const tb = t.closest('[data-tabk]'); if (tb) { P.tab = tb.dataset.tabk; render(); return scrollTo(0, 0) }
  const nn = t.closest('[data-nn]'); if (nn) { const N = P.ov.nights, i = N.findIndex(n => n.night === P.night); P.night = N[i + +nn.dataset.nn].night; return refresh() }
  const g = t.closest('[data-go]'); if (g) { P.night = g.dataset.go; P.tab = 'night'; return refresh() }
  const v = t.closest('[data-view]'); if (v) { P.view = v.dataset.view; return nightView() }
  const a = t.closest('[data-asg]'); if (a) return assignSheet(a.dataset.asg);
  if (t.closest('[data-remind]')) return remindSheet();
  const rf = t.closest('[data-refund]'); if (rf) { if (!confirm(T('refund') + '?')) return; return run(rf, async () => { await API.rpc('staff_mark', { p_id: rf.dataset.refund, p_what: 'refunded' }); closeSheet(); toast(T('saved')); refresh() }) }
  const rq = t.closest('[data-reqdel]'); if (rq) { if (!confirm(T('reqQ'))) return; return run(rq, async () => { await API.rpc('staff_delete_guest', { p_guest: rq.dataset.reqdel }); toast(T('saved')); setView() }) }
  const m = t.closest('[data-more]'); if (m) return moreSheet(m.dataset.more);
  const w = t.closest('[data-wa]'); if (w) return waBooking(w.dataset.wa);
  const u = t.closest('[data-up]'); if (u) { if (u.dataset.ask && !confirm(T('cxl') + '?')) return; return run(u, async () => { await API.rpc('staff_update_booking', { p_id: u.dataset.up, p: JSON.parse(u.dataset.p) }); closeSheet(); toast(T('saved')); refresh() }) }
  if (P.N) {
    const np = t.closest('[data-np]'); if (np) { P.N.party = Math.max(1, P.N.party + +np.dataset.np); return newView() }
    const nd = t.closest('[data-nd]'); if (nd) { const k = nd.dataset.nd; P.N.nights.has(k) ? P.N.nights.delete(k) : P.N.nights.add(k); return newView() }
    const nm = t.closest('[data-nm]'); if (nm) { const k = nm.dataset.nm; P.N.menu[k] = Math.max(0, (P.N.menu[k] || 0) + +nm.dataset.d); if (!P.N.menu[k]) delete P.N.menu[k]; return newView() }
    if (t.closest('[data-mo]')) { P.N.mOpen = !P.N.mOpen; return newView() }
  }
  const me = t.closest('[data-medit]'); if (me) return menuSheet(me.dataset.medit);
  if (t.closest('[data-madd]')) return menuSheet(null);
  const ly = t.closest('[data-layout]'); if (ly) return run(ly, openLayout);
  const ab = t.closest('[data-adminback]'); if (ab) { e.preventDefault(); return API.rpc('admin_leave').finally(() => location.href = '/admin/') }
  if (t.closest('[data-logout]')) { if (!LIVE) { Mock.reset(); return location.reload() } return API.client().auth.signOut().then(() => location.reload()) }
});

// Yeni rezervasyon gelince: ses + bildirim
let lastIds = null;
function beep() { try { const c = new (window.AudioContext || window.webkitAudioContext)(), o = c.createOscillator(), g = c.createGain(); o.frequency.value = 880; g.gain.value = .15; o.connect(g); g.connect(c.destination); o.start(); setTimeout(() => { o.stop(); c.close() }, 220) } catch (e) {} if (navigator.vibrate) navigator.vibrate(200) }
function watch() {
  if (LIVE) {
    API.client().channel('bk').on('postgres_changes', { event: '*', schema: 'public', table: 'bookings' }, p => {
      if (p.eventType === 'INSERT') { beep(); toast('🌙 ' + T('newBk'), 4000) }
      clearTimeout(watch.t); watch.t = setTimeout(() => !$('#sheet') && P.tab !== 'new' && refresh(true), 600);
    }).subscribe();
  }
  setInterval(() => { if (!$('#sheet') && P.tab === 'night' && document.visibilityState === 'visible') refresh(true) }, 60000);
}

async function start() {
  try { P.me = await API.rpc('staff_me') } catch (e) { P.me = null }
  if (!P.me) { if (LIVE) { const { data } = await API.client().auth.getSession(); if (data.session) return loginView(T('e_forbidden')) } return loginView() }
  // Giriş başka restorana aitse: yönetici o restorana girer, personel kendi paneline gider
  if (P.me.slug !== SLUG) {
    if (P.me.admin) {
      const t = (await API.rpc('admin_tenants')).find(x => x.slug === SLUG);
      if (!t) return loginView(T('noR'));
      await API.rpc('admin_enter', { p_tenant: t.id }); P.me = await API.rpc('staff_me');
    } else if (P.me.slug) { location.replace('/' + P.me.slug + '/panel/'); return }
    else return loginView(T('e_forbidden'));
  }
  const info = P.info || await API.rpc('public_info', { p_slug: SLUG }); P.info = info; document.title = (info.restaurant.name || '') + ' · Personal';
  P.kadir = info.ramadan.kadir;
  const td = todayIso(), N = info.nights.map(n => n.night);
  P.night = N.find(n => n >= td) || N[N.length - 1];
  await refresh(); watch();
}
function recoveryView() {
  app().innerHTML = `<div class="wrap" style="max-width:420px;padding-top:40px"><div class="card"><h2 style="margin-bottom:12px">🔑 ${esc(T('newPass'))}</h2>
   <div class="fld"><input id="np1" class="inp" type="password" autocomplete="new-password"><span class="h">${esc(T('passMin'))}</span></div><button class="btn w" id="npGo">${esc(T('save'))}</button></div></div>`;
  $('#npGo').onclick = e => busyBtn(e.currentTarget, async () => {
    const pw = $('#np1').value; if (pw.length < 6) return toast(T('e_password'));
    const { error } = await API.client().auth.updateUser({ password: pw }); if (error) return toast(error.message);
    history.replaceState(null, '', location.pathname); toast(T('saved')); start();
  });
}
(async function init() {
  setLang(L);
  try { P.info = await API.rpc('public_info', { p_slug: SLUG }) } catch (e) { app().innerHTML = `<div class="wrap"><p style="padding:40px 0">${esc(errText(e))}</p></div>`; return }
  if (LIVE) {
    if (/type=recovery/.test(location.hash)) { API.client().auth.onAuthStateChange(ev => { if (ev === 'PASSWORD_RECOVERY') recoveryView() }); return }
    const { data } = await API.client().auth.getSession(); if (!data.session) return loginView()
  }
  start();
})();
