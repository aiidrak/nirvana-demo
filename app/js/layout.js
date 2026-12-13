// Salon düzenleyici (sahip / vardiya şefi): masa ekle, taşı, döndür, sil, kişi sayısı, numara, bölüm, birleşim
const LY = { t: [], z: [], c: [], sel: null, zone: null };
// Binanın sabit kısımları (3D modelle aynı ölçüler; 1 birim ≈ 10 cm)
const ROOM = { x0: -128, x1: 216, y0: 2, y1: 556, view: '-140 -14 372 584' };
const OBST = [{ x: 176, y: 104, w: 40, h: 132, k: 'buf' }, { x: 176, y: 268, w: 40, h: 168, k: 'grill' }];
const ZCOL = ['#2f7d8c', '#7a5c2e', '#9c4f3c', '#5b6b2f', '#6a4c8c', '#2e6b4f', '#8c2f5e', '#4f5f8c'];
const zCol = code => ZCOL[Math.max(0, LY.z.findIndex(z => z.code === code)) % ZCOL.length];
const sizeFor = (s, rot) => { const w = s <= 2 ? 28 : 12 + Math.ceil(s / 2) * 14, h = s <= 2 ? 28 : s >= 8 ? 40 : 30; return rot ? [h, w] : [w, h] };
const ov = (a, b) => a.x < b.x + b.w && b.x < a.x + a.w && a.y < b.y + b.h && b.y < a.y + a.h;
const gap = (a, b) => Math.max(b.x - (a.x + a.w), a.x - (b.x + b.w), b.y - (a.y + a.h), a.y - (b.y + b.h));
const near = (a, b) => a.zone === b.zone && gap(a, b) <= 18;
const hasPair = (a, b) => LY.c.some(c => c.length === 2 && c.includes(a) && c.includes(b));

async function openLayout() {
  const lay = await API.rpc('night_tables', { p_slug: SLUG, p_night: P.night });
  LY.t = lay.tables.map(t => ({ id: t.id, label: t.label, seats: t.seats, zone: t.zone, x: t.x, y: t.y, w: t.w, h: t.h }));
  LY.z = JSON.parse(JSON.stringify(lay.zones)); LY.c = JSON.parse(JSON.stringify(lay.combos || [])); LY.sel = null; LY.dirty = false;
  LY.zone = (LY.z[0] || {}).code;
  const sh = sheet(`<h2>🪑 ${esc(T('lyT'))}</h2><p class="xs mut" id="lyS"></p>
   <div class="lytb"><button class="btn sm" data-ly="add">＋ ${esc(T('lyAdd'))}</button><button class="btn sm g" data-ly="zones">${esc(T('setZones'))}</button><button class="btn sm g" data-ly="auto">🔗 ${esc(T('lyAuto'))}</button><button class="btn sm g" data-ly="photo">📷 ${esc(T('lyPhoto'))}</button></div>
   <div id="lyBox" class="lybox"></div><div id="lyEd"></div>
   <div class="row" style="margin-top:10px"><button class="btn o" data-close>${esc(T('cancel'))}</button><button class="btn sp" data-ly="save">${esc(T('save'))}</button></div>`, 'full lysheet');
  sh.addEventListener('click', lyClick); sh.addEventListener('input', lyInput); sh.addEventListener('change', lyInput);
  lyDraw(); lyEditor();
}
function lyStats() {
  const open = c => (LY.z.find(z => z.code === c) || {}).open;
  const all = LY.t.reduce((a, t) => a + +t.seats, 0), on = LY.t.filter(t => open(t.zone)).reduce((a, t) => a + +t.seats, 0);
  $('#lyS').textContent = T('lyStats', { n: LY.t.length, s: all, o: on }) + (LY.dirty ? ' · ✎' : '');
}
function lyDraw() {
  const bad = new Set(); LY.t.forEach((a, i) => LY.t.forEach((b, j) => { if (i < j && ov(a, b)) { bad.add(a.id); bad.add(b.id) } }));
  const pairs = LY.c.filter(c => c.length === 2).map(([a, b]) => [LY.t.find(t => t.id === a), LY.t.find(t => t.id === b)]).filter(([a, b]) => a && b);
  const zl = { W: [110, 10] };
  $('#lyBox').innerHTML = `<svg id="lySvg" viewBox="${ROOM.view}" role="img" aria-label="${esc(T('lyT'))}">
    <rect x="-128" y="104" width="124" height="336" rx="3" class="ly-ter"/><text x="-66" y="98" class="ly-lab">${esc(pick((LY.z.find(z => z.code === 'T') || {}).name) || 'Terrasse')}</text>
    <rect x="0" y="0" width="220" height="560" rx="3" class="ly-hall"/><rect x="98" y="-3" width="24" height="6" class="ly-door"/><text x="110" y="-6" class="ly-lab">⇣</text>
    ${OBST.map(o => `<rect x="${o.x}" y="${o.y}" width="${o.w}" height="${o.h}" rx="3" class="ly-obs"/><text x="${o.x + o.w / 2}" y="${o.y + o.h / 2}" class="ly-lab" transform="rotate(90 ${o.x + o.w / 2} ${o.y + o.h / 2})">${esc(g(o.k))}</text>`).join('')}
    ${pairs.map(([a, b]) => `<line x1="${a.x + a.w / 2}" y1="${a.y + a.h / 2}" x2="${b.x + b.w / 2}" y2="${b.y + b.h / 2}" class="ly-link"/>`).join('')}
    ${LY.t.map(t => `<g class="ly-t${LY.sel === t.id ? ' sel' : ''}${bad.has(t.id) ? ' bad' : ''}" data-tid="${t.id}"><rect x="${t.x}" y="${t.y}" width="${t.w}" height="${t.h}" rx="4" fill="${zCol(t.zone)}"/>
      <text x="${t.x + t.w / 2}" y="${t.y + t.h / 2 - 1}" class="ly-n">${esc(t.label)}</text><text x="${t.x + t.w / 2}" y="${t.y + t.h / 2 + 8}" class="ly-s">${t.seats}👤</text></g>`).join('')}
  </svg>`;
  lyStats(); lyDrag();
}
function lyDrag() {
  const svg = $('#lySvg'); let d = null;
  const pt = e => { const p = svg.createSVGPoint(); p.x = e.clientX; p.y = e.clientY; return p.matrixTransform(svg.getScreenCTM().inverse()) };
  svg.addEventListener('pointerdown', e => {
    const gEl = e.target.closest('[data-tid]'); if (!gEl) { if (LY.sel != null) { LY.sel = null; lyDraw(); lyEditor() } return }
    const t = LY.t.find(x => x.id === +gEl.dataset.tid), p = pt(e);
    d = { t, dx: p.x - t.x, dy: p.y - t.y, moved: false, el: gEl }; svg.setPointerCapture(e.pointerId); e.preventDefault();
  });
  svg.addEventListener('pointermove', e => {
    if (!d) return; const p = pt(e), t = d.t;
    const nx = Math.round(Math.min(ROOM.x1 - t.w, Math.max(ROOM.x0, p.x - d.dx)) / 2) * 2, ny = Math.round(Math.min(ROOM.y1 - t.h, Math.max(ROOM.y0, p.y - d.dy)) / 2) * 2;
    if (nx === t.x && ny === t.y) return;
    t.x = nx; t.y = ny; d.moved = true; LY.dirty = true;
    const r = d.el.querySelectorAll('rect,text'); r[0].setAttribute('x', nx); r[0].setAttribute('y', ny);
    r[1].setAttribute('x', nx + t.w / 2); r[1].setAttribute('y', ny + t.h / 2 - 1); r[2].setAttribute('x', nx + t.w / 2); r[2].setAttribute('y', ny + t.h / 2 + 8);
  });
  const up = () => { if (!d) return; const t = d.t; LY.sel = t.id; d = null; lyDraw(); lyEditor() };
  svg.addEventListener('pointerup', up); svg.addEventListener('pointercancel', up);
}
function lyEditor() {
  const t = LY.t.find(x => x.id === LY.sel), box = $('#lyEd');
  if (!t) { box.innerHTML = `<p class="sm mut" style="margin-top:8px">${esc(T('lyHint'))}</p>`; return }
  const nb = LY.t.filter(o => o.id !== t.id && near(t, o));
  box.innerHTML = `<div class="lyed"><div class="row"><div class="fld" style="margin:0;width:92px"><label>${esc(T('lyNo'))}</label><input class="inp" data-f="label" value="${esc(t.label)}" maxlength="12"></div>
    <div class="fld" style="margin:0"><label>${esc(T('party'))}</label><div class="mq"><button class="rb" data-ly="s-">−</button><b>${t.seats}</b><button class="rb" data-ly="s+">+</button></div></div>
    <div class="fld sp" style="margin:0"><label>${esc(T('lyZone'))}</label><select class="inp" data-f="zone">${LY.z.map(z => `<option value="${z.code}" ${z.code === t.zone ? 'selected' : ''}>${esc(pick(z.name) || z.code)}</option>`).join('')}</select></div></div>
   <div class="row" style="margin-top:8px;gap:6px"><button class="btn sm g" data-ly="rot">⟳ ${esc(T('lyRot'))}</button><button class="btn sm g" data-ly="dup">⧉ ${esc(T('lyDup'))}</button><span class="sp"></span><button class="btn sm d" data-ly="del">${esc(T('del'))}</button></div>
   ${nb.length ? `<p class="xs mut" style="margin:8px 0 4px">🔗 ${esc(T('lyJoin'))}</p><div class="tl" style="margin:0">${nb.map(o => `<button class="${hasPair(t.id, o.id) ? 'on' : ''}" data-ly="pair" data-o="${o.id}">${esc(t.label)} + ${esc(o.label)}</button>`).join('')}</div>` : ''}</div>`;
}
function lyInput(e) {
  const f = e.target.dataset.f, t = LY.t.find(x => x.id === LY.sel); if (!f || !t) return;
  if (f === 'label') t.label = e.target.value.slice(0, 12); if (f === 'zone') t.zone = e.target.value;
  LY.dirty = true; if (e.type === 'change') { lyDraw(); if (f === 'zone') lyEditor() } else { const n = $(`[data-tid="${t.id}"] .ly-n`); if (n) n.textContent = t.label }
}
function lyClick(e) {
  const b = e.target.closest('[data-ly]'); if (!b) return;
  const k = b.dataset.ly, t = LY.t.find(x => x.id === LY.sel);
  if (k === 'add' || k === 'dup') {
    const id = Math.max(0, ...LY.t.map(x => x.id)) + 1, s = t ? t.seats : 4, [w, h] = t ? [t.w, t.h] : sizeFor(4);
    const zone = t ? t.zone : LY.zone, x = t ? Math.min(ROOM.x1 - w, t.x + 8) : 102, y = t ? Math.min(ROOM.y1 - h, t.y + t.h + 6) : 40;
    LY.t.push({ id, label: String(id), seats: s, zone, x, y, w, h }); LY.sel = id; LY.dirty = true; lyDraw(); lyEditor(); return;
  }
  if (k === 'auto') {
    // Aynı bölümde yan yana duran masaları ikili ve üçlü birleşim olarak ekle
    const P2 = [], T3 = [];
    LY.t.forEach((a, i) => LY.t.forEach((b2, j) => { if (i < j && near(a, b2) && !ov(a, b2)) P2.push([a.id, b2.id].sort((x, y) => x - y)) }));
    P2.forEach(([a, b2]) => P2.forEach(([c, d2]) => { if (b2 === c && a !== d2) T3.push([a, b2, d2]) }));
    const key = c => c.join(','), have = new Set(LY.c.map(key));
    let n = 0; [...P2, ...T3].forEach(c => { if (!have.has(key(c))) { LY.c.push(c); have.add(key(c)); n++ } });
    LY.dirty = true; toast(T('lyAutoDone', { n })); lyDraw(); lyEditor(); return;
  }
  if (k === 'zones') return lyZones();
  if (k === 'photo') return lyPhoto();
  if (k === 'save') return run(b, lySave);
  if (!t) return;
  if (k === 's-' || k === 's+') { t.seats = Math.max(1, Math.min(40, t.seats + (k === 's+' ? 1 : -1))); const [w, h] = sizeFor(t.seats, t.h > t.w); t.w = w; t.h = h; t.x = Math.min(t.x, ROOM.x1 - w); t.y = Math.min(t.y, ROOM.y1 - h) }
  if (k === 'rot') { [t.w, t.h] = [t.h, t.w]; t.x = Math.min(t.x, ROOM.x1 - t.w); t.y = Math.min(t.y, ROOM.y1 - t.h) }
  if (k === 'del') { LY.t = LY.t.filter(x => x !== t); LY.c = LY.c.filter(c => !c.includes(t.id)); LY.sel = null }
  if (k === 'pair') { const o = +b.dataset.o; if (hasPair(t.id, o)) LY.c = LY.c.filter(c => !(c.includes(t.id) && c.includes(o))); else LY.c.push([t.id, o].sort((x, y) => x - y)) }
  LY.dirty = true; lyDraw(); lyEditor();
}
function lyZones() {
  const box = $('#lyEd');
  box.innerHTML = `<div class="lyed"><p class="b sm" style="margin-bottom:6px">${esc(T('setZones'))}</p>${LY.z.map((z, i) => `<div class="row" style="margin-bottom:6px"><i style="width:14px;height:14px;border-radius:4px;background:${zCol(z.code)};flex:none"></i><input class="inp" data-zn="${i}" value="${esc(pick(z.name))}" style="padding:8px"><input type="checkbox" class="sw" data-zo="${i}" ${z.open ? 'checked' : ''} aria-label="${esc(T('lyOpen'))}"></div>`).join('')}
   <button class="btn sm o" data-lz="add">＋ ${esc(T('lyZoneAdd'))}</button> <button class="btn sm g" data-lz="done">✓</button></div>`;
  box.oninput = box.onchange = e => {
    const i = e.target.dataset.zn ?? e.target.dataset.zo; if (i == null) return; const z = LY.z[+i];
    if (e.target.dataset.zn != null) z.name = { ...z.name, [L]: e.target.value }; else z.open = e.target.checked;
    LY.dirty = true; lyStats();
  };
  box.onclick = e => {
    const k = e.target.closest('[data-lz]'); if (!k) return;
    if (k.dataset.lz === 'add') { const used = new Set(LY.z.map(z => z.code)), code = 'ABCDEFHIJLMNOPQRSUVXYZ'.split('').find(c => !used.has(c)); LY.z.push({ code, name: { [L]: T('lyZoneNew') }, open: true, sort: LY.z.length }); LY.zone = code; lyZones() }
    else { box.oninput = box.onchange = box.onclick = null; lyDraw(); lyEditor() }
  };
}
async function lySave() {
  const bad = LY.t.some((a, i) => LY.t.some((b, j) => i < j && ov(a, b)));
  if (bad && !confirm(T('lyOverlap'))) return;
  const used = new Set(LY.t.map(t => t.zone));
  const zones = LY.z.filter(z => used.has(z.code)).map((z, i) => ({ ...z, sort: i }));
  try {
    const r = await API.rpc('staff_save_layout', { p: { tables: LY.t, combos: LY.c, zones } });
    LY.dirty = false; closeSheet(); toast(T('lySaved', { n: r.tables, s: r.seats }), 3500); refresh();
  } catch (e) {
    const m = String(e.code || e.message);
    if (m.startsWith('in_use')) return toast(T('e_in_use', { t: m.replace(/^in_use\s*/, '') }), 5000);
    throw e;
  }
}

// ───── Fotoğraf / videodan taslak plan ─────
const LP = { imgs: [], res: null };
function lyPhoto() {
  const box = $('#lyEd');
  const thumbs = LP.imgs.map((d, i) => `<span class="lpth"><img src="${d}" alt=""><button data-lp="rm" data-i="${i}" aria-label="${esc(T('del'))}">✕</button></span>`).join('');
  let res = '';
  if (LP.res) { const r = LP.res, s = r.tables.reduce((a, t) => a + t.seats, 0);
    res = `<div class="note" style="margin-top:8px"><b>${esc(T('lpFound', { n: r.tables.length, s }))}</b>${r.notes ? '<br>' + esc(r.notes) : ''}</div>
     <div class="row" style="margin-top:8px"><button class="btn sm" data-lp="replace">${esc(T('lpReplace'))}</button><button class="btn sm g" data-lp="addz">${esc(T('lpAdd'))}</button></div>` }
  box.innerHTML = `<div class="lyed"><p class="b sm">📷 ${esc(T('lyPhoto'))}</p>
   <p class="xs mut" style="margin:4px 0 8px">${esc(T('lpTips'))}</p>
   <label class="btn sm o" style="cursor:pointer">＋ ${esc(T('lpPick'))}<input type="file" accept="image/*,video/*" multiple hidden id="lpIn"></label>
   <div class="lpths">${thumbs}</div><p class="xs mut" id="lpSt">${LP.imgs.length ? esc(T('lpCount', { n: LP.imgs.length })) : ''}</p>
   <div class="row" style="margin-top:6px"><button class="btn sm g" data-lp="back">${esc(T('back'))}</button><button class="btn sm sp" data-lp="go" ${LP.imgs.length ? '' : 'disabled'}>✨ ${esc(T('lpGo'))}</button></div>${res}</div>`;
  $('#lpIn').onchange = async e => {
    const files = [...e.target.files]; $('#lpSt').textContent = T('loading');
    for (const f of files) {
      try { if (f.type.startsWith('video')) LP.imgs.push(...await videoFrames(f, 8)); else LP.imgs.push(await shrink(f)) } catch (er) { toast(T('lpBad')) }
    }
    LP.imgs = LP.imgs.slice(-12); LP.res = null; lyPhoto();
  };
  box.onclick = e => {
    const b = e.target.closest('[data-lp]'); if (!b) return; const k = b.dataset.lp;
    if (k === 'rm') { LP.imgs.splice(+b.dataset.i, 1); LP.res = null; return lyPhoto() }
    if (k === 'back') { box.onclick = null; return lyEditor() }
    if (k === 'go') return run(b, async () => {
      $('#lpSt').textContent = T('lpWait');
      try { LP.res = await API.fnAuth('layout-ai', { images: LP.imgs, lang: L }) }
      catch (er) { if (er.code === 'ai_off') return toast(T('lpOff'), 6000); throw er }
      if (!LP.res.tables.length) toast(T('lpNone'), 5000); lyPhoto();
    });
    if (k === 'replace' || k === 'addz') { lpApply(k === 'replace'); box.onclick = null; LP.res = null; lyDraw(); lyEditor(); toast(T('lpDraft'), 5000) }
  };
}
// Taslağı plana uygula (0–100 ızgarasını salon ölçüsüne çevir)
function lpApply(replace) {
  const r = LP.res; let zone;
  if (replace) { LY.t = []; LY.c = []; zone = (LY.z.find(z => z.code !== 'T') || LY.z[0]).code }
  else { const used = new Set(LY.z.map(z => z.code)); zone = 'ABCDEFHIJLMNOPQRSUVXYZ'.split('').find(c => !used.has(c)); LY.z.push({ code: zone, name: { [L]: T('lpZone') }, open: true, sort: LY.z.length }) }
  let id = Math.max(0, ...LY.t.map(x => x.id)) + 1;
  r.tables.forEach(t => {
    let [w, h] = sizeFor(t.seats, t.long === 'y'); if (t.shape === 'round' || t.long === '-') { const m = Math.max(w, h); w = h = Math.min(m, 40) }
    const x = Math.round(Math.min(ROOM.x1 - 44 - w, Math.max(2, 2 + t.x / 100 * 168 - w / 2)) / 2) * 2;
    const y = Math.round(Math.min(ROOM.y1 - h, Math.max(8, 8 + t.y / 100 * 540 - h / 2)) / 2) * 2;
    LY.t.push({ id, label: String(id), seats: t.seats, zone, x, y, w, h }); id++;
  });
  LY.dirty = true;
}
function shrink(file, max = 1280) {
  return new Promise((res, rej) => { const im = new Image(), u = URL.createObjectURL(file); im.onload = () => { const k = Math.min(1, max / Math.max(im.width, im.height)), c = document.createElement('canvas'); c.width = Math.round(im.width * k); c.height = Math.round(im.height * k); c.getContext('2d').drawImage(im, 0, 0, c.width, c.height); URL.revokeObjectURL(u); res(c.toDataURL('image/jpeg', .8)) }; im.onerror = rej; im.src = u });
}
// Videodan eşit aralıklı kareler
function videoFrames(file, n, max = 1280) {
  return new Promise((res, rej) => {
    const v = document.createElement('video'), u = URL.createObjectURL(file), out = [];
    v.muted = true; v.playsInline = true; v.preload = 'auto'; v.src = u;
    v.onerror = () => rej(new Error('video'));
    v.onloadedmetadata = async () => {
      const d = v.duration || 1, k = Math.min(1, max / Math.max(v.videoWidth, v.videoHeight)), c = document.createElement('canvas');
      c.width = Math.round(v.videoWidth * k); c.height = Math.round(v.videoHeight * k); const g2 = c.getContext('2d');
      for (let i = 0; i < n; i++) {
        await new Promise(r => { v.onseeked = r; v.currentTime = Math.min(d - .05, (i + .5) * d / n) });
        g2.drawImage(v, 0, 0, c.width, c.height); out.push(c.toDataURL('image/jpeg', .75));
      }
      URL.revokeObjectURL(u); res(out);
    };
  });
}
