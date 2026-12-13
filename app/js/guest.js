// Müşteri sayfası: iftar rezervasyonu ve kişisel sayfa
const G = { info: null, tok: null, pin: null, page: null, W: null };
const app = () => $('#app');
const TOKKEY = 'akTok:' + SLUG;
const saveTok = t => { try { t ? localStorage.setItem(TOKKEY, t) : localStorage.removeItem(TOKKEY) } catch (e) {} };
// Eski /iftar/ sürümü bağlantıyı 'nvIftarTok' altında saklıyordu: Nirvana misafirleri kaybetmesin
const readTok = () => { try { return localStorage.getItem(TOKKEY) || (SLUG === 'nirvana' ? localStorage.getItem('nvIftarTok') : null) } catch (e) { return null } };
const myUrl = t => BASE + '#t=' + t;
const hashTok = () => (location.hash.match(/[#&]t=([A-Za-z0-9]+)/) || [])[1] || null;

function header() {
  const r = G.info.restaurant || {};
  const tel = r.phone ? `<a href="tel:${esc(r.phone.replace(/\s/g, ''))}">📞 ${esc(T('call'))}</a>` : '';
  return `${LIVE ? '' : `<div class="demo">${esc(T('demo'))}</div>`}
  <div class="wrap" style="padding-bottom:0"><div class="hd"><div class="logo">${esc((r.name || 'A').trim()[0].toUpperCase())}</div><div class="sp"><h1>${esc(r.name || '')}</h1><div class="sub">${esc(r.addr || '')}</div></div>
  <div class="langs">${LANGS.map(l => `<button data-lang="${l}" class="${l === L ? 'on' : ''}">${l.toUpperCase()}</button>`).join('')}</div></div>
  <div class="qa">${tel}<a href="https://www.google.com/maps/dir/?api=1&destination=${encodeURIComponent(r.addr || '')}" target="_blank" rel="noopener">🧭 ${esc(T('route'))}</a>${G.tok && !G.page ? `<a href="#t=${esc(G.tok)}">🌙 ${esc(T('mine'))}</a>` : ''}</div></div>`;
}
function footer() { return `<div class="foot"><button data-legal="imp">${esc(T('imp'))}</button><button data-legal="dp">${esc(T('dp'))}</button></div>` }

// ───────── Rezervasyon sihirbazı ─────────
function newWizard(pre) { G.W = { step: 1, nights: new Set(), party: 2, menu: {}, name: '', phone: '', hit: null, consent: false, ...(pre || {}) } }

function calHtml() {
  const W = G.W, N = G.info.nights, kad = G.info.ramadan.kadir;
  const first = pd(N[0].night), pad = (first.getDay() + 6) % 7;
  const wd = Array.from({ length: 7 }, (_, i) => new Date(2027, 1, 1 + i).toLocaleDateString(LOC(), { weekday: 'narrow' }));
  let h = `<div class="cal">${wd.map(x => `<div class="wd">${esc(x)}</div>`).join('')}`;
  for (let i = 0; i < pad; i++) h += '<div class="day pad"></div>';
  const now = Date.now();
  N.forEach(n => {
    const d = pd(n.night), [hh, mm] = (n.iftar || '18:00').split(':').map(Number); d.setHours(hh, mm);
    const gone = d - now < 30 * 6e4, full = n.left < W.party, few = !full && n.left < 20, on = W.nights.has(n.night);
    h += `<button type="button" class="day${on ? ' on' : ''}${full || gone ? ' full' : ''}${n.night === kad ? ' kadir' : ''}" data-night="${n.night}" ${full || gone ? 'disabled' : ''} aria-pressed="${on}" aria-label="${esc(fDayL(n.night))}, ${esc(T('iftarAt', { t: n.iftar }))}${full ? ', ' + esc(T('fullN')) : ''}">
      <b>${d.getDate()}</b><small>${esc(n.iftar || '')}</small>${few && !on ? '<i class="dot"></i>' : ''}</button>`;
  });
  return h + `</div><div class="legend"><span><i class="dot" style="position:static;display:inline-block;width:7px;height:7px;border-radius:50%;background:var(--warn)"></i>${esc(T('few'))}</span><span style="color:var(--gold)">★ ${esc(T('kadir'))}</span><span>${esc(T('iftarAt', { t: '' }).trim())} · Essen</span></div>`;
}
const selNights = () => [...G.W.nights].sort();
const menuQty = () => Object.values(G.W.menu).reduce((a, b) => a + b, 0);
function depositCents() {
  const d = G.info.dep; if (!d.on) return 0;
  let t = 0, q = 0;
  if (d.full) for (const m of G.info.menus) { const v = G.W.menu[m.id] || 0; t += v * m.price_cents; q += v }
  return (t + Math.max(0, G.W.party - q) * d.per_cents) * G.W.nights.size;
}

function renderWizard() {
  const W = G.W; let body = '';
  const nm = G.info.menus.length;
  const total = nm ? 3 : 2, stepIdx = W.step === 3 && !nm ? 2 : W.step;
  body += `<div class="steps">${Array.from({ length: total }, (_, i) => `<i class="${i < stepIdx ? 'on' : ''}"></i>`).join('')}</div>`;
  if (W.step === 1) {
    body += `<div class="st"><h2>${esc(T('s1'))}</h2><p class="mut">${esc(T('s1s'))}</p>
     <div class="ctr"><span class="lb">${esc(T('party'))}</span><div class="v"><button class="rb" data-party="-1" ${W.party <= 1 ? 'disabled' : ''} aria-label="−">−</button><b aria-live="polite">${W.party}</b><button class="rb" data-party="1" ${W.party >= (G.info.max_party || 20) ? 'disabled' : ''} aria-label="+">+</button></div></div>
     <div class="chips"><button class="chip" data-quick="fri">${esc(T('fri'))}</button><button class="chip" data-quick="wk">${esc(T('wkend'))}</button>${W.nights.size ? `<button class="chip" data-quick="clr">✕ ${esc(T('clr'))}</button>` : ''}</div>
     ${calHtml()}</div>`;
  } else if (W.step === 2) {
    body += `<div class="st"><h2>${esc(T('s2'))}</h2><p class="mut">${esc(T('s2s'))}</p>
     ${G.info.menus.map(m => { const q = W.menu[m.id] || 0; return `<div class="menu"><div class="tx"><b>${esc(pick(m.name))}</b><small>${esc(pick(m.descr))}</small></div><div class="col" style="gap:6px;align-items:flex-end"><span class="pr">${eur(m.price_cents)}</span><div class="mq"><button class="rb" data-mq="${m.id}" data-d="-1" ${q ? '' : 'disabled'} aria-label="−">−</button><b>${q}</b><button class="rb" data-mq="${m.id}" data-d="1" ${menuQty() >= W.party ? 'disabled' : ''} aria-label="+">+</button></div></div></div>` }).join('')}
     <p class="note">${menuQty() ? esc(`${menuQty()} / ${W.party} ${T('ppl')}`) + (menuQty() < W.party ? ' · ' + esc(T('noPre')) + ': ' + (W.party - menuQty()) : '') : esc(T('menuNone'))}</p></div>`;
  } else {
    const dep = depositCents(), d = G.info.dep;
    body += `<div class="st"><h2>${esc(T('s3'))}</h2><p class="mut" style="margin-bottom:14px"></p>
     <div class="fld"><label for="fn">${esc(T('name'))}</label><input id="fn" class="inp" autocomplete="name" value="${esc(W.name)}" required></div>
     <div class="fld"><label for="fp">${esc(T('phone'))}</label><input id="fp" class="inp" type="tel" inputmode="tel" autocomplete="tel" value="${esc(W.phone)}" placeholder="0176 …" required ${W.lockPhone ? 'readonly' : ''}><span class="h">${esc(T('phoneH'))}</span></div>
     <div class="fld"><label for="fnote">${esc(T('gNote'))}</label><input id="fnote" class="inp" maxlength="200" value="${esc(W.note || '')}"><span class="h">${esc(T('gNoteH'))}</span></div>
     <div class="fld"><label>${esc(T('hit'))}</label><div class="seg" role="radiogroup">${[0, 1, 4].map(h => `<button type="button" role="radio" aria-checked="${W.hit === h}" data-hit="${h}" class="${W.hit === h ? 'on' : ''}">${esc(T('hit' + h))}</button>`).join('')}</div></div>
     <div class="card" style="margin:16px 0 12px"><h3 style="margin-bottom:8px">${esc(T('sum'))}</h3>
      <p class="sm">${selNights().map(n => esc(fDay(n))).join(' · ')}</p>
      <p class="sm mut" style="margin-top:4px">${W.party} ${esc(T('ppl'))}${menuQty() ? ' · ' + G.info.menus.filter(m => W.menu[m.id]).map(m => `${W.menu[m.id]}× ${esc(pick(m.name))}`).join(', ') : ''}</p>
      <p class="sm" style="margin-top:10px">${dep ? `<b>${esc(T('depNote', { a: eur(dep) }))}</b><br><span class="mut">${esc(T('depHow', { p: eur(d.per_cents) }))}</span>` : esc(T('noDep'))}</p>
      <p class="xs mut" style="margin-top:8px"><b>${esc(T('polT'))}:</b> ${esc(policyText())}</p></div>
     <label class="chk"><input type="checkbox" id="fc" ${W.consent ? 'checked' : ''}><span>${T('consent', { dp: `<a href="#" data-legal="dp">${esc(T('dp'))}</a>` })}</span></label></div>`;
  }
  const can = W.step === 1 ? W.nights.size > 0 : W.step === 2 ? true : true;
  const dep = depositCents();
  app().innerHTML = header() + `<div class="wrap">${W.step === 1 && !G.page ? `<div class="ban"><span class="moon">🌙</span><div><b>${esc(T('ram'))}</b><small>${esc(fDay(G.info.nights[0].night))} – ${esc(fDay(G.info.nights[G.info.nights.length - 1].night))}</small></div></div>` : ''}${body}${footer()}</div>
   <div class="bar"><div class="in">${W.step > 1 || G.page ? `<button class="btn g" data-wz="back" aria-label="${esc(T('back'))}">←</button>` : ''}
   <div class="tot sp">${W.nights.size ? `<b>${W.nights.size} ${esc(W.nights.size === 1 ? T('night') : T('nights'))} · ${W.party} ${esc(T('ppl'))}</b>${dep ? esc(T('setDep')) + ' ' + eur(dep) : ''}` : ''}</div>
   <button class="btn" data-wz="${W.step === 3 ? 'book' : 'next'}" ${can ? '' : 'disabled'}>${esc(W.step === 3 ? T('book') : T('next'))}</button></div></div>`;
}

function wizardClick(e) {
  const W = G.W; if (!W) return;
  const t = e.target.closest('[data-night],[data-party],[data-quick],[data-mq],[data-hit],[data-wz]'); if (!t) return;
  if (t.dataset.night) { const n = t.dataset.night; W.nights.has(n) ? W.nights.delete(n) : W.nights.add(n); return renderWizard() }
  if (t.dataset.party) { W.party = Math.max(1, Math.min(G.info.max_party || 20, W.party + +t.dataset.party)); for (const n of [...W.nights]) { const x = G.info.nights.find(y => y.night === n); if (x.left < W.party) W.nights.delete(n) } if (menuQty() > W.party) W.menu = {}; return renderWizard() }
  if (t.dataset.quick) {
    const q = t.dataset.quick; if (q === 'clr') W.nights.clear();
    else G.info.nights.forEach(n => { const d = pd(n.night).getDay(), [h, m] = (n.iftar || '18:00').split(':').map(Number), dt = pd(n.night); dt.setHours(h, m); if (n.left >= W.party && dt - Date.now() > 30 * 6e4 && (q === 'fri' ? d === 5 : d === 5 || d === 6 || d === 0)) W.nights.add(n.night) });
    return renderWizard();
  }
  if (t.dataset.mq) { const id = t.dataset.mq; W.menu[id] = Math.max(0, (W.menu[id] || 0) + +t.dataset.d); if (!W.menu[id]) delete W.menu[id]; return renderWizard() }
  if (t.dataset.hit) { readForm(); W.hit = +t.dataset.hit; return renderWizard() }
  const a = t.dataset.wz;
  if (a === 'back') { readForm(); if (W.step === 1) { G.W = null; return go() } W.step = W.step === 3 && !G.info.menus.length ? 1 : W.step - 1; renderWizard(); scrollTo(0, 0) }
  if (a === 'next') { W.step = W.step === 1 && !G.info.menus.length ? 3 : W.step + 1; renderWizard(); scrollTo(0, 0) }
  if (a === 'book') busyBtn(t, doBook);
}
function readForm() { const W = G.W; if (!W || W.step !== 3) return; W.name = ($('#fn') || {}).value || W.name; W.phone = ($('#fp') || {}).value || W.phone; W.note = ($('#fnote') || {}).value ?? W.note; W.consent = !!($('#fc') || {}).checked }
const policyText = () => pick(G.info.policy) || T('polDef');
async function doBook() {
  readForm(); const W = G.W;
  if (!W.name.trim()) return toast(T('e_name')), $('#fn').focus();
  if (String(W.phone).replace(/\D/g, '').length < 7) return toast(T('e_phone')), $('#fp').focus();
  if (!W.consent) return toast(T('consent', { dp: T('dp') }));
  try {
    const r = await API.rpc('guest_book', { p_slug: SLUG, p_phone: W.phone, p_name: W.name.trim(), p_party: W.party, p_nights: selNights(), p_menu: menuQty() ? W.menu : null, p_lang: L, p_token: G.tok, p_note: W.note || null });
    if (r.own && r.token) {
      if (W.hit != null && r.new) await API.rpc('guest_update', { p_token: r.token, p: { hit: W.hit }, p_pin: G.pin }).catch(() => {});
      G.tok = r.token; saveTok(r.token); G.W = null; G.fresh = r.new;
      history.replaceState(null, '', '#t=' + r.token); return loadPage();
    }
    G.W = null; G.done = r; renderDone();
  } catch (e) { toast(errText(e), 4000); if (String(e.code).startsWith('full')) { G.info = await API.rpc('public_info', { p_slug: SLUG }); renderWizard() } }
}
async function renderDone() {
  const r = G.done; const pi = r.pay ? await API.rpc('pay_info', { p_ref: r.ref }) : null;
  app().innerHTML = header() + `<div class="wrap"><div class="done"><div class="big">🌙</div><h2>${esc(T('booked'))}</h2><p class="mut">${esc(T('bookedS'))}</p></div>
   ${pi && !pi.paid ? `<div class="bk">${payBox(pi)}</div>` : ''}
   <div class="card"><p class="sm">📲 ${esc(T('linkLater'))}</p></div>${footer()}</div>`;
}

// ───────── Ödeme kutusu ─────────
function payBox(pi) {
  const d = G.info.dep, m = [];
  if (d.card) m.push(`<button class="btn" data-pay="card" data-ref="${pi.ref}"><span class="ic">💳</span>${esc(T('payCard'))}</button>`);
  if (d.paypal) m.push(`<button class="btn" data-pay="paypal" data-ref="${pi.ref}"><span class="ic">🅿️</span>${esc(T('payPP'))}</button>`);
  let ib = '';
  if (d.iban) {
    if (pi.iban && pi.iban.iban) ib = `<p class="sm" style="margin:10px 0 6px"><b>${esc(T('payIban'))}</b> · ${esc(T('ibanH'))}</p><div class="iban">
      <span>${esc(T('holder'))}</span><b>${esc(pi.iban.holder)}</b><i></i>
      <span>IBAN</span><b>${esc(pi.iban.iban)}</b><button data-copy="${esc(pi.iban.iban.replace(/\s/g, ''))}">⧉</button>
      <span>${esc(T('ref'))}</span><b>${esc(pi.ref)}</b><button data-copy="${esc(pi.ref)}">⧉</button>
      <span>${esc(T('amount'))}</span><b>${eur(pi.amount_cents)}</b><button data-copy="${(pi.amount_cents / 100).toFixed(2).replace('.', ',')}">⧉</button></div>`;
    else ib = `<p class="sm mut" style="margin-top:8px">${esc(T('ibanMissing'))}</p>`;
  }
  return `<div class="pay"><h3>⏳ ${esc(T('payT'))} · ${eur(pi.amount_cents)}</h3><p>${esc(T('payS', { d: fDT(pi.due_at) }))}</p><div class="pm">${m.join('')}</div>${ib}</div>`;
}
async function startPay(b) {
  const ref = b.dataset.ref, k = b.dataset.pay;
  if (k === 'demo') { await API.rpc('_demo_pay', { p_ref: ref, p_method: 'paypal' }); toast(T('paidS')); return G.page ? loadPage() : go() }
  const back = location.origin + location.pathname + (G.tok ? '#t=' + G.tok : '');
  try { const r = await API.fn(k === 'card' ? 'pay-stripe' : 'pay-paypal', { ref, lang: L, back }); if (r.demo) { await API.rpc('_demo_pay', { p_ref: ref, p_method: k }); toast(T('paidS')); return G.page ? loadPage() : go() } if (r.paid) { toast(T('paidS')); return loadPage() } location.href = r.url }
  catch (e) { toast(errText(e)) }
}

// ───────── Kişisel sayfa ─────────
async function loadPage(pin) {
  app().innerHTML = header() + `<div class="wrap"><p class="mut" style="padding:40px 0;text-align:center">${esc(T('loading'))}</p></div>`;
  try {
    const p = await API.rpc('guest_page', { p_token: G.tok, p_pin: pin ?? G.pin });
    if (p.slug && p.slug !== SLUG) { location.replace('/' + p.slug + '/' + location.hash); return }
    if (p.locked) return renderPin(p.wrong);
    if (pin) G.pin = pin;
    G.page = p;
    if (p.guest.lang && !G.langSet && p.guest.lang !== L) { setLang(p.guest.lang) }
    G.langSet = true;
    renderPage();
  } catch (e) {
    if (e.code === 'token') { saveTok(null); G.tok = null; app().innerHTML = header() + `<div class="wrap"><div class="card" style="margin-top:20px"><p>${esc(T('e_token'))}</p></div><p style="margin-top:14px"><a class="btn w" href="./">${esc(T('book'))}</a></p></div>`; return }
    if (e.code === 'pin_locked') return renderPin(false, T('e_pin_locked'));
    toast(errText(e));
  }
}
function renderPin(wrong, msg) {
  app().innerHTML = header() + `<div class="wrap"><div class="card" style="margin-top:20px;text-align:center"><div style="font-size:40px">🔒</div><h2 style="margin:6px 0 12px">${esc(T('pinAsk'))}</h2>
   <input id="pin" class="inp" type="password" inputmode="numeric" autocomplete="one-time-code" maxlength="6" style="text-align:center;font-size:24px;letter-spacing:.4em">
   ${wrong || msg ? `<p class="sm" style="color:var(--bad);margin-top:8px">${esc(msg || T('pinWrong'))}</p>` : ''}
   <button class="btn w" style="margin-top:12px" data-pinok>${esc(T('next'))}</button></div></div>`;
  $('#pin').focus();
}
const stPill = b => b.status !== 'active' ? `<span class="pill ${b.status === 'seated' ? 'p-conf' : 'p-bad'}">${esc(T('st_' + b.status))}</span>` : b.pay_status === 'wait' ? `<span class="pill p-wait">${esc(T('st_wait'))}</span>` : b.confirmed ? `<span class="pill p-conf">✓ ${esc(T('st_conf'))}</span>` : b.pay_status === 'paid' ? `<span class="pill p-paid">${esc(T('st_paid'))}</span>` : b.pay_status === 'refunded' ? `<span class="pill p-none">${esc(T('st_refunded'))}</span>` : `<span class="pill p-none">${esc(T('st_none'))}</span>`;
function renderPage() {
  const p = G.page, g = p.guest, first = (g.name || '').split(' ')[0];
  const hello = g.hit === 0 || g.hit === 1 ? T('helloH' + g.hit, { n: L === 'tr' ? first : (g.name || '').split(' ').slice(-1)[0] }) : T('hello', { n: first });
  // Ödenecekler en üstte: aynı anda yapılan geceler tek ödeme
  const refs = [...new Set(p.bookings.filter(b => b.status === 'active' && b.pay_status === 'wait').map(b => b.ref))];
  const pays = refs.map(r => { const same = p.bookings.filter(x => x.ref === r && x.status === 'active' && x.pay_status === 'wait');
    return `<div class="bk">${payBox({ ref: r, amount_cents: same.reduce((a, x) => a + x.amount_cents, 0), due_at: same.map(x => x.due_at).sort()[0], iban: G.iban || null }).replace('<h3>', `<p class="xs" style="margin-bottom:4px">${same.map(x => esc(fDay(x.night))).join(' · ')}</p><h3>`)}</div>` }).join('');
  const cards = p.bookings.map(b => {
    const d = pd(b.night), act = b.status === 'active', pay = '';
    const tb = b.tables && b.tables.length ? `${esc(T('table'))} ${b.tables.map(t => esc(t.label)).join(' + ')}` : esc(T('tableNone'));
    const mn = Object.keys(b.menu || {}).length ? '<br>' + esc(T('menuT')) + ': ' + G.info.menus.filter(m => b.menu[m.id]).map(m => `${b.menu[m.id]}× ${esc(pick(m.name))}`).join(', ') : '';
    return `<div class="bk${act ? '' : ' cx'}"><div class="top"><div class="dt"><small>${esc(d.toLocaleDateString(LOC(), { weekday: 'short' }))}</small><b>${d.getDate()}</b><small>${esc(d.toLocaleDateString(LOC(), { month: 'short' }))}</small></div>
     <div class="tx"><b>${esc(T('iftarAt', { t: b.iftar || '' }))} · ${b.party} ${esc(T('ppl'))}</b><div style="margin:3px 0">${stPill(b)}</div><small>${tb}${mn}</small></div></div>
     ${act ? `<div class="acts">${!b.confirmed && b.pay_status !== 'wait' ? `<button class="btn sm ok" data-conf="${b.id}">✓ ${esc(T('confirm'))}</button>` : ''}${G.info.guest_table !== false ? `<button class="btn sm g" data-tab="${b.id}">🪑 ${esc(T('tableCh'))}</button>` : ''}<button class="btn sm g" data-ics="${b.id}" aria-label="${esc(T('ics'))}">📅</button><button class="btn sm o" data-cxl="${b.id}">${esc(T('cxl'))}</button></div>` : ''}${pay}</div>`;
  }).join('');
  app().innerHTML = header() + `<div class="wrap">
   <div class="row" style="margin:6px 0 14px"><h2 class="sp">${esc(hello)} 🌙</h2><button class="btn sm g" data-set aria-label="${esc(T('settings'))}">⚙️</button></div>
   ${G.fresh ? `<div class="card" style="margin-bottom:14px;border-color:var(--pri)"><h3>🔖 ${esc(T('linkT'))}</h3><p class="sm mut" style="margin:4px 0 10px">${esc(T('linkS'))}</p><div class="link"><span class="sp">${esc(myUrl(G.tok))}</span><button class="btn sm g" data-copy="${esc(myUrl(G.tok))}">⧉</button></div><p class="xs mut" style="margin-top:8px">📱 <b>${esc(T('addHome'))}:</b> ${esc(T('addHomeS'))}</p></div>` : ''}
   ${pays}<div class="sec">${esc(T('mine'))}</div>${cards || `<p class="mut">${esc(T('none'))}</p>`}
   <button class="btn w o" style="margin-top:6px" data-more>＋ ${esc(T('more'))}</button>
   <p class="xs mut" style="margin-top:14px"><b>${esc(T('polT'))}:</b> ${esc(policyText())}</p>${footer()}</div>`;
  // Havale bilgisini (IBAN) ödeme koduyla bir kez getir
  const wait = p.bookings.find(b => b.status === 'active' && b.pay_status === 'wait');
  if (wait && G.iban === undefined) API.rpc('pay_info', { p_ref: wait.ref }).then(pi => { G.iban = pi.iban; renderPage() }).catch(() => { G.iban = null });
}

// ───────── Masa seçimi ─────────
async function tablePicker(id) {
  const b = G.page.bookings.find(x => x.id === id);
  const lay = await API.rpc('night_tables', { p_slug: SLUG, p_night: b.night });
  const mine = new Set((b.tables || []).map(t => t.id));
  const taken = new Set(lay.taken.filter(x => !mine.has(x)));
  const T0 = lay.tables.filter(t => t.open);
  const seats = ids => ids.reduce((a, i) => a + ((T0.find(t => t.id === i) || {}).seats || 0), 0);
  const ok = ids => ids.every(i => T0.find(t => t.id === i) && !taken.has(i)) && seats(ids) >= b.party && seats(ids) <= b.party + 4;
  const units = T0.map(t => [t.id]).concat(lay.combos).filter(ok).sort((a, c) => seats(a) - seats(c) || a.length - c.length);
  const free = new Set(units.flat());
  let sel = (b.tables || []).map(t => t.id);
  const sh = sheet(`<h2>${esc(T('tableT'))}</h2><p class="sm mut">${esc(T('tableS'))}</p>
    <div class="key"><span><i style="background:#3fae6d"></i>${esc(T('fits'))}</span><span><i style="background:#f2b53a"></i>✓</span><span><i style="background:#a7a39d"></i>${esc(T('fullN'))}</span></div>
    <div id="tpBox" class="s3box" style="height:46dvh"></div><div class="tl" id="tpL"></div>
    <button class="btn w" style="margin-top:12px" id="tpSave" disabled>${esc(T('save'))}</button>`, 'full');
  const paint = () => {
    $('#tpL').innerHTML = units.slice(0, 14).map(u => `<button class="free${u.join() === sel.join() ? ' on' : ''}" data-u="${u.join(',')}">${esc(T('table'))} ${u.map(i => esc(T0.find(t => t.id === i).label)).join('+')} · ${seats(u)}</button>`).join('');
    $('#tpSave').disabled = !sel.length || sel.join() === [...mine].join();
    if (S3.E) s3Paint(i => sel.includes(i) ? 'sel' : free.has(i) ? 'ok' : 'busy');
    else draw2d();
  };
  const choose = i => { const u = units.find(u => u.length === 1 && u[0] === i) || units.find(u => u.includes(i)); if (u) { sel = u.slice(); paint() } else toast(T('e_taken')) };
  const draw2d = () => { $('#tpBox').className = 'plan2'; $('#tpBox').innerHTML = plan2d(T0, i => sel.includes(i) ? '#f2b53a' : free.has(i) ? '#3fae6d' : '#a7a39d') };
  s3SetLayout(lay);
  S3.onTap = choose;
  if (!s3Mount($('#tpBox'))) draw2d();
  paint();
  sh.addEventListener('click', e => { const u = e.target.closest('[data-u]'); if (u) { sel = u.dataset.u.split(',').map(Number); paint() } const r = e.target.closest('[data-t2]'); if (r) choose(+r.dataset.t2) });
  $('#tpSave').onclick = e => busyBtn(e.currentTarget, async () => {
    try { await API.rpc('guest_set_tables', { p_token: G.tok, p_id: id, p_tables: sel, p_pin: G.pin }); toast(T('tableOk')); closeSheet(); loadPage() } catch (er) { toast(errText(er)) }
  });
}
// 3D çalışmayan cihazlar için düz plan
function plan2d(tabs, col) {
  const xs = tabs.flatMap(t => [t.x, t.x + t.w]), ys = tabs.flatMap(t => [t.y, t.y + t.h]);
  const x0 = Math.min(...xs) - 10, y0 = Math.min(...ys) - 10, w = Math.max(...xs) - x0 + 10, h = Math.max(...ys) - y0 + 10;
  return `<svg viewBox="${x0} ${y0} ${w} ${h}" role="img">${tabs.map(t => `<g data-t2="${t.id}" style="cursor:pointer"><rect x="${t.x}" y="${t.y}" width="${t.w}" height="${t.h}" rx="5" fill="${col(t.id)}"/><text x="${t.x + t.w / 2}" y="${t.y + t.h / 2 + 4}" text-anchor="middle" font-size="11" font-weight="700" fill="#fff">${esc(t.label)}</text></g>`).join('')}</svg>`;
}

// ───────── Ayarlar ─────────
function settingsSheet() {
  const g = G.page.guest;
  const sh = sheet(`<h2>${esc(T('settings'))}</h2>
   <div class="fld" style="margin-top:12px"><label for="sn">${esc(T('setName'))}</label><input id="sn" class="inp" value="${esc(g.name)}"></div>
   <div class="fld"><label>${esc(T('hit'))}</label><div class="seg" id="sh">${[0, 1, 4].map(h => `<button type="button" data-h="${h}" class="${(g.hit ?? 4) === h ? 'on' : ''}">${esc(T('hit' + h))}</button>`).join('')}</div></div>
   <div class="fld"><label>${esc(T('setLang'))}</label><div class="seg" id="sl">${LANGS.map(l => `<button type="button" data-l="${l}" class="${g.lang === l ? 'on' : ''}">${{ de: 'Deutsch', tr: 'Türkçe', en: 'English' }[l]}</button>`).join('')}</div></div>
   <div class="fld"><label for="se">${esc(T('setEmail'))}</label><input id="se" class="inp" type="email" value="${esc(g.email || '')}"></div>
   <button class="btn w" id="sSave">${esc(T('save'))}</button>
   <div class="sec">${esc(T('pinT'))}</div><p class="sm mut" style="margin-bottom:8px">${esc(T('pinS'))}</p>
   <div class="row"><input id="sp" class="inp" type="password" inputmode="numeric" maxlength="6" placeholder="${esc(T('pinNew'))}"><button class="btn g" id="sPin">${esc(T('pinSet'))}</button></div>
   ${g.pin ? `<button class="btn sm o" style="margin-top:8px" id="sPinOff">${esc(T('pinOff'))}</button>` : ''}
   <div class="sec">🔖 ${esc(T('linkT'))}</div><div class="link"><span class="sp">${esc(myUrl(G.tok))}</span><button class="btn sm g" data-copy="${esc(myUrl(G.tok))}">⧉</button></div>
   <p class="xs mut" style="margin:8px 0">${esc(T('addHomeS'))}</p>
   <button class="btn sm o" id="sRenew">${esc(T('renew'))}</button>
   <div class="sec">DSGVO</div><div class="row wrapr"><button class="btn sm g" id="sData">${esc(T('myData'))}</button><button class="btn sm d" id="sDel">${esc(T('delReq'))}</button></div><div id="sOut"></div>`);
  let hit = g.hit ?? 4, lg = g.lang;
  sh.addEventListener('click', e => {
    const h = e.target.closest('[data-h]'); if (h) { hit = +h.dataset.h; $$('#sh button').forEach(b => b.classList.toggle('on', b === h)) }
    const l = e.target.closest('[data-l]'); if (l) { lg = l.dataset.l; $$('#sl button').forEach(b => b.classList.toggle('on', b === l)) }
  });
  const run = (b, f) => b.onclick = () => busyBtn(b, async () => { try { await f() } catch (er) { toast(errText(er)) } });
  run($('#sSave'), async () => { await API.rpc('guest_update', { p_token: G.tok, p: { name: $('#sn').value, hit: hit === 4 ? null : hit, lang: lg, email: $('#se').value }, p_pin: G.pin }); setLang(lg); toast(T('saved')); closeSheet(); loadPage() });
  run($('#sPin'), async () => { const v = $('#sp').value.trim(); await API.rpc('guest_set_pin', { p_token: G.tok, p_new: v, p_pin: G.pin }); G.pin = v; toast(T('saved')); closeSheet(); loadPage() });
  if ($('#sPinOff')) run($('#sPinOff'), async () => { await API.rpc('guest_set_pin', { p_token: G.tok, p_new: null, p_pin: G.pin }); G.pin = null; toast(T('saved')); closeSheet(); loadPage() });
  run($('#sRenew'), async () => { if (!confirm(T('renewS'))) return; const t = await API.rpc('guest_renew', { p_token: G.tok, p_pin: G.pin }); G.tok = t; saveTok(t); history.replaceState(null, '', '#t=' + t); G.fresh = true; closeSheet(); loadPage() });
  run($('#sData'), async () => { const d = await API.rpc('guest_export', { p_token: G.tok, p_pin: G.pin }); $('#sOut').innerHTML = `<pre class="note" style="white-space:pre-wrap;font-size:12px;margin-top:10px">${esc(JSON.stringify(d, null, 2))}</pre>` });
  run($('#sDel'), async () => { if (!confirm(T('delReq') + '?')) return; await API.rpc('guest_delete_request', { p_token: G.tok, p_pin: G.pin }); toast(T('delDone'), 4000) });
}

// ───────── Yasal ─────────
function legal(k) {
  const r = G.info.restaurant || {};
  if (k === 'imp') return sheet(`<h2>${esc(T('imp'))}</h2><p style="white-space:pre-wrap;margin-top:10px">${esc(r.impressum || r.name + '\n' + r.addr)}</p>`);
  const DP = {
    de: `Verantwortlich: ${r.name}, ${r.addr}${r.email ? ', ' + r.email : ''}.\n\nWir verarbeiten Name, Handynummer, gewählte Nächte, Personenzahl, Vorbestellung und Zahlungsstatus, um Ihre Reservierung durchzuführen (Art. 6 Abs. 1 lit. b DSGVO). Zahlungen laufen direkt über Stripe, PayPal oder Ihre Bank; Kartendaten sehen wir nicht.\n\nSpeicherort: Supabase, Rechenzentrum in der EU. Wir löschen Reservierungsdaten spätestens 12 Monate nach Ramadan, soweit keine Aufbewahrungspflicht besteht.\n\nIhre Rechte: Auskunft, Berichtigung, Löschung, Einschränkung, Widerspruch, Beschwerde bei einer Aufsichtsbehörde. Auf Ihrer persönlichen Seite können Sie Ihre Daten ansehen und die Löschung beantragen.\n\nWir verwenden keine Tracking-Cookies. Im Browser speichern wir nur Ihre Sprache und Ihren persönlichen Link.`,
    tr: `Sorumlu: ${r.name}, ${r.addr}${r.email ? ', ' + r.email : ''}.\n\nRezervasyonunuzu yapmak için ad, cep numarası, seçilen geceler, kişi sayısı, ön sipariş ve ödeme durumunu işleriz (DSGVO md. 6/1 b). Ödemeler doğrudan Stripe, PayPal veya bankanız üzerinden olur; kart bilgilerinizi görmeyiz.\n\nVeriler Supabase'in AB'deki veri merkezinde tutulur. Saklama yükümlülüğü yoksa rezervasyon verileri en geç Ramazan'dan 12 ay sonra silinir.\n\nHaklarınız: bilgi alma, düzeltme, silme, kısıtlama, itiraz ve denetim makamına şikâyet. Kişisel sayfanızda verilerinizi görebilir ve silinmesini isteyebilirsiniz.\n\nTakip çerezi kullanmayız. Tarayıcıda yalnızca dilinizi ve kişisel bağlantınızı saklarız.`,
    en: `Controller: ${r.name}, ${r.addr}${r.email ? ', ' + r.email : ''}.\n\nWe process your name, mobile number, chosen nights, party size, pre-order and payment status to handle your booking (Art. 6(1)(b) GDPR). Payments go directly through Stripe, PayPal or your bank; we never see card data.\n\nData is stored with Supabase in the EU. Booking data is deleted at the latest 12 months after Ramadan unless we must keep it by law.\n\nYour rights: access, rectification, erasure, restriction, objection, complaint to a supervisory authority. On your personal page you can view your data and request deletion.\n\nNo tracking cookies. The browser only stores your language and personal link.`,
  };
  sheet(`<h2>${esc(T('dp'))}</h2><p style="white-space:pre-wrap;margin-top:10px;font-size:14px">${esc(DP[L])}</p>`);
}

// ───────── Olaylar ─────────
document.addEventListener('click', e => {
  const t = e.target;
  const lg = t.closest('[data-lang]'); if (lg) { setLang(lg.dataset.lang); return rerender() }
  const lgl = t.closest('[data-legal]'); if (lgl) { e.preventDefault(); return legal(lgl.dataset.legal) }
  const cp = t.closest('[data-copy]'); if (cp) return copy(cp.dataset.copy);
  const pay = t.closest('[data-pay]'); if (pay) return busyBtn(pay, () => startPay(pay));
  if (t.closest('[data-pinok]')) return loadPage($('#pin').value.trim());
  const cf = t.closest('[data-conf]'); if (cf) return busyBtn(cf, async () => { try { await API.rpc('guest_confirm', { p_token: G.tok, p_id: cf.dataset.conf, p_pin: G.pin }); toast(T('confirmed')); loadPage() } catch (er) { toast(errText(er)) } });
  const cx = t.closest('[data-cxl]'); if (cx) { const b = G.page.bookings.find(x => x.id === cx.dataset.cxl); if (!confirm(T('cxlQ', { d: fDayL(b.night) }))) return; return busyBtn(cx, async () => { try { await API.rpc('guest_cancel', { p_token: G.tok, p_id: b.id, p_pin: G.pin }); toast(T('cxlDone')); loadPage() } catch (er) { toast(errText(er), 4000) } }) }
  const tb = t.closest('[data-tab]'); if (tb) return busyBtn(tb, () => tablePicker(tb.dataset.tab));
  if (t.closest('[data-set]')) return settingsSheet();
  const ic = t.closest('[data-ics]'); if (ic) { const b = G.page.bookings.find(x => x.id === ic.dataset.ics), r = G.info.restaurant || {}; return icsFile(b.night, b.iftar, 'Iftar · ' + (r.name || '') + ' · ' + b.party + ' ' + T('ppl'), (r.addr || '') + '\n' + myUrl(G.tok), myUrl(G.tok)) }
  if (t.closest('[data-more]')) { newWizard({ name: G.page.guest.name, phone: G.page.guest.phone || '', lockPhone: true, consent: true, hit: G.page.guest.hit }); G.fresh = false; return renderWizard() }
  if (G.W) wizardClick(e);
});
document.addEventListener('keydown', e => { if (e.key === 'Enter' && e.target.id === 'pin') loadPage(e.target.value.trim()) });
function rerender() { if (G.W) { readForm(); renderWizard() } else if (G.page) renderPage(); else if (G.done) renderDone(); else go() }
window.addEventListener('hashchange', () => { const h = hashTok(); if (h && h !== G.tok) { G.tok = h; saveTok(h); G.page = null; G.W = null; loadPage() } });

async function go() {
  G.page = null; G.done = null;
  if (G.tok) return loadPage();
  newWizard(); renderWizard();
}
(async function init() {
  setLang(L);
  try { G.info = await API.rpc('public_info', { p_slug: SLUG }); document.title = (G.info.restaurant.name || '') + ' · Iftar' } catch (e) { app().innerHTML = `<div class="wrap"><p style="padding:40px 0">${esc(errText(e))}</p></div>`; return }
  G.info.guest_table = G.info.guest_table ?? true;
  const qs = new URLSearchParams(location.search);
  G.tok = hashTok() || readTok();
  if (hashTok()) saveTok(G.tok);
  if (qs.has('paid')) { toast(T('payWait'), 3000); history.replaceState(null, '', location.pathname + location.hash); setTimeout(() => G.tok && loadPage(), 3500) }
  if (qs.has('payfail')) { toast(T('payFail'), 4000); history.replaceState(null, '', location.pathname + location.hash) }
  if (qs.has('new')) { G.tok = null }
  if (G.info.on === false && !G.tok) { app().innerHTML = header() + `<div class="wrap"><div class="card" style="margin-top:20px"><p>${esc(T('e_closed'))}</p></div>${footer()}</div>`; return }
  go();
})();
