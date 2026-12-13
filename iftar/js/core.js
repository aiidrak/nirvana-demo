// Ortak yardımcılar: dil, biçim, küçük arayüz parçaları
const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => [...r.querySelectorAll(s)];
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const LANGS = ['de', 'tr', 'en'];
let L = (() => {
  try { const s = localStorage.getItem('nvLang'); if (LANGS.includes(s)) return s } catch (e) {}
  const n = (navigator.language || 'de').slice(0, 2);
  return LANGS.includes(n) ? n : 'de';
})();
const setLang = l => { L = l; try { localStorage.setItem('nvLang', l) } catch (e) {} document.documentElement.lang = l };
const LOC = () => ({ de: 'de-DE', tr: 'tr-TR', en: 'en-GB' }[L]);
const pick = o => (o && (o[L] || o.de || o.tr || Object.values(o)[0])) || '';
const eur = c => (c / 100).toLocaleString(LOC(), { style: 'currency', currency: 'EUR' });
const pd = s => { const [y, m, d] = String(s).slice(0, 10).split('-').map(Number); return new Date(y, m - 1, d) };
const iso = d => `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`;
const fDay = s => pd(s).toLocaleDateString(LOC(), { weekday: 'short', day: 'numeric', month: 'short' });
const fDayL = s => pd(s).toLocaleDateString(LOC(), { weekday: 'long', day: 'numeric', month: 'long' });
const fDT = s => new Date(s).toLocaleString(LOC(), { weekday: 'short', day: 'numeric', month: 'short', hour: '2-digit', minute: '2-digit' });
const todayIso = () => iso(new Date());
const nightNo = (s, start) => Math.round((pd(s) - pd(start)) / 864e5) + 1;

function toast(msg, ms = 2600) {
  let t = $('#toast'); if (!t) { t = document.createElement('div'); t.id = 'toast'; t.setAttribute('role', 'status'); document.body.appendChild(t) }
  t.textContent = msg; t.classList.add('on'); clearTimeout(t._h); t._h = setTimeout(() => t.classList.remove('on'), ms);
}
function sheet(html, cls = '') {
  closeSheet();
  const w = document.createElement('div'); w.id = 'sheet'; w.className = 'sheetw';
  w.innerHTML = `<div class="sheetbg" data-close></div><div class="sheet ${cls}" role="dialog" aria-modal="true"><button class="sheetx" data-close aria-label="${esc(T('close'))}">✕</button>${html}</div>`;
  document.body.appendChild(w); document.body.classList.add('noscroll');
  requestAnimationFrame(() => w.classList.add('on'));
  return w.querySelector('.sheet');
}
function closeSheet() { const w = $('#sheet'); if (w) { w.remove(); document.body.classList.remove('noscroll') } }
document.addEventListener('click', e => { if (e.target.closest('[data-close]')) closeSheet() });
document.addEventListener('keydown', e => { if (e.key === 'Escape') closeSheet() });
const busyBtn = async (b, fn) => { if (b.disabled) return; b.disabled = true; b.classList.add('busy'); try { return await fn() } finally { b.disabled = false; b.classList.remove('busy') } };
const copy = async (txt) => { try { await navigator.clipboard.writeText(txt); toast(T('copied')) } catch (e) { prompt('', txt) } };

// Telefonu WhatsApp için uluslararası biçime çevir (Almanya varsayılan)
function waPhone(p) {
  let d = String(p || '').replace(/\D/g, '');
  if (d.startsWith('00')) d = d.slice(2);
  else if (d.startsWith('0')) d = '49' + d.slice(1);
  return d;
}

// Hata kodlarını herkesin anlayacağı cümleye çevir
function errText(e) {
  const m = String(e && (e.code || e.message) || e);
  const k = ['full', 'past', 'phone', 'name', 'party', 'nights', 'closed', 'call', 'late', 'size', 'taken', 'pin_locked', 'pin_format', 'pin', 'token', 'forbidden', 'not_allowed', 'no_user', 'username', 'password', 'exists', 'self', 'net'].find(x => m.startsWith(x) || m.includes(' ' + x) || m === x);
  return T('e_' + (k || 'gen'));
}

const I18N = {
  de: {
    close: 'Schließen', copied: 'Kopiert', back: 'Zurück', next: 'Weiter', save: 'Speichern', saved: 'Gespeichert', cancel: 'Abbrechen', yes: 'Ja', no: 'Nein', edit: 'Ändern', del: 'Löschen', loading: 'Wird geladen…',
    demo: 'Demo-Modus: Daten bleiben nur in diesem Browser.',
    ram: 'Ramadan 2027', iftarAt: 'Iftar {t}', call: 'Anrufen', route: 'Route', night: 'Nacht', nights: 'Nächte', ppl: 'Personen', p1: 'Person',
    kadir: 'Kadir-Nacht', fri: 'Alle Freitage', wkend: 'Alle Wochenenden', clr: 'Auswahl löschen', left: 'noch {n} Plätze', fullN: 'ausgebucht', few: 'fast voll',
    s1: 'Wann kommen Sie?', s1s: 'Eine oder mehrere Nächte wählen.', s2: 'Iftar-Menü vorbestellen', s2s: 'Optional. Die Küche kann dann besser planen.', s3: 'Ihre Angaben', s4: 'Prüfen und reservieren',
    party: 'Personen', menuNone: 'Ohne Vorbestellung, wir bestellen vor Ort', perP: 'pro Person', kids: 'Kinder',
    name: 'Vor- und Nachname', phone: 'Handynummer', phoneH: 'Wir senden Ihnen Bestätigung und Ihren persönlichen Link per WhatsApp oder SMS.', hit: 'Anrede', hit0: 'Herr', hit1: 'Frau', hit4: 'Keine',
    consent: 'Ich habe die {dp} gelesen. Meine Daten werden nur für diese Reservierung genutzt.', dp: 'Datenschutzhinweise', imp: 'Impressum',
    sum: 'Zusammenfassung', depNote: 'Anzahlung {a}. Sie wird mit Ihrer Rechnung verrechnet.', depHow: 'Vorbestellte Menüs werden voll angezahlt, alle anderen Gäste {p} pro Person.', noDep: 'Keine Anzahlung nötig.',
    book: 'Verbindlich reservieren', booked: 'Reserviert', bookedS: 'Ihre Reservierung ist eingegangen.',
    payT: 'Anzahlung offen', payS: 'Bitte bis {d} bezahlen, sonst wird der Tisch wieder freigegeben.', payCard: 'Karte, Apple Pay, Google Pay', payPP: 'PayPal', payIban: 'Überweisung',
    ibanH: 'Bitte genau mit diesem Verwendungszweck überweisen:', holder: 'Empfänger', ref: 'Verwendungszweck', amount: 'Betrag', paidT: 'Bezahlt', paidS: 'Danke! Ihre Anzahlung ist angekommen.', payWait: 'Zahlung wird geprüft…', payFail: 'Die Zahlung wurde nicht abgeschlossen.',
    ibanMissing: 'Das Restaurant sendet Ihnen die Bankdaten per WhatsApp.',
    linkT: 'Ihr persönlicher Link', linkS: 'Speichern Sie diese Seite. Dort sehen Sie Ihre Reservierungen, bestätigen, zahlen oder ändern.', addHome: 'Zum Startbildschirm', addHomeS: 'iPhone: Teilen ↑ → „Zum Home-Bildschirm“. Android: Menü ⋮ → „Zum Startbildschirm“.',
    linkLater: 'Diese Nummer kennen wir schon. Ihren persönlichen Link schicken wir Ihnen per WhatsApp.',
    hello: 'Hallo {n}', helloH0: 'Guten Tag, Herr {n}', helloH1: 'Guten Tag, Frau {n}', mine: 'Ihre Iftar-Reservierungen', none: 'Keine aktiven Reservierungen.', more: 'Weitere Nacht reservieren',
    st_wait: 'Anzahlung offen', st_paid: 'Bezahlt', st_none: 'Reserviert', st_conf: 'Bestätigt', st_cancelled: 'Storniert', st_released: 'Freigegeben', st_noshow: 'Nicht erschienen', st_seated: 'War da',
    confirm: 'Ich komme', confirmed: 'Danke, bestätigt!', cxl: 'Stornieren', cxlQ: 'Reservierung für {d} wirklich stornieren?', cxlLate: 'Weniger als 2 Stunden vorher bitte anrufen.', cxlDone: 'Storniert',
    table: 'Tisch', tableNone: 'Tisch wird vom Restaurant zugewiesen', tableCh: 'Tisch wählen', tableT: 'Freien Tisch wählen', tableS: 'Tippen Sie auf einen grünen Tisch. Grau = belegt.', tableOk: 'Tisch geändert', fits: 'passt',
    menuT: 'Vorbestellung', settings: 'Einstellungen', setName: 'Name', setLang: 'Sprache', setEmail: 'E-Mail (optional)', pinT: 'PIN-Schutz', pinS: 'Wer Ihren Link hat, braucht zusätzlich die PIN.', pinSet: 'PIN festlegen', pinOff: 'PIN entfernen', pinNew: 'Neue PIN (4–6 Ziffern)',
    pinAsk: 'PIN eingeben', pinWrong: 'Falsche PIN', renew: 'Neuen Link erzeugen', renewS: 'Der alte Link funktioniert dann nicht mehr. Den neuen speichern!', myData: 'Meine Daten anzeigen', delReq: 'Löschung beantragen', delDone: 'Anfrage gesendet. Das Restaurant meldet sich.',
    e_full: 'Für diese Nacht ist nicht mehr genug Platz. Bitte andere Nacht wählen.', e_past: 'Diese Nacht ist schon vorbei.', e_phone: 'Bitte gültige Handynummer eingeben.', e_name: 'Bitte Namen eingeben.', e_party: 'Für so große Gruppen bitte anrufen.', e_nights: 'Bitte mindestens eine Nacht wählen.',
    e_closed: 'Online-Reservierung ist gerade geschlossen. Bitte anrufen.', e_call: 'Bitte rufen Sie uns für diese Reservierung an.', e_late: 'Zu kurzfristig. Bitte anrufen.', e_size: 'Der Tisch passt nicht zur Personenzahl.', e_taken: 'Der Tisch ist schon vergeben.',
    e_pin_locked: 'Zu viele Versuche. Bitte in 15 Minuten erneut.', e_pin_format: 'PIN: 4–6 Ziffern.', e_pin: 'Falsche PIN', e_token: 'Dieser Link ist ungültig. Bitte das Restaurant um einen neuen Link bitten.', e_forbidden: 'Keine Berechtigung.', e_not_allowed: 'Nicht erlaubt.', e_no_user: 'Diese E-Mail ist noch nicht angelegt.', e_net: 'Keine Verbindung. Bitte erneut versuchen.', e_gen: 'Etwas ist schiefgelaufen. Bitte erneut versuchen.',
    // Personal
    login: 'Anmelden', email: 'E-Mail', pass: 'Passwort', logout: 'Abmelden', tonight: 'Heute', cal: 'Kalender', newB: 'Neu', setT: 'Einstellungen',
    guests: 'Gäste', bookingsN: 'Reservierungen', paidN: 'bezahlt', waitN: 'Anzahlung offen', freeN: 'frei', list: 'Liste', salon: 'Salon 3D',
    kitchen: 'Küche', noPre: 'ohne Vorbestellung', assign: 'Tisch', arrived: 'Da', noshow: 'Nicht da', ibanIn: 'Überweisung da', cashIn: 'Bar bezahlt', pos: 'Als Anzahlung in Kasse gebucht', waSend: 'WhatsApp', waLink: 'Link senden',
    newT: 'Telefonreservierung', known: 'Bekannter Gast · {v} Besuche', blockedW: 'Achtung: gesperrter Gast', depAsk: 'Anzahlung verlangen', created: 'Reservierung angelegt', sendNow: 'Jetzt per WhatsApp senden', sayGuest: 'Sagen Sie dem Gast: „Sie bekommen gleich einen Link per WhatsApp. Dort bitte bestätigen und bezahlen.“',
    pickTables: 'Tische antippen, dann speichern', tablesFor: 'Tisch für {n} · {p} Pers.', noTables: 'Ohne Tisch', unassigned: 'ohne Tisch',
    setRam: 'Ramadan-Reservierung online', setDep: 'Anzahlung', setDepOn: 'Anzahlung verlangen', setPer: 'Pro Person ohne Vorbestellung', setFull: 'Vorbestellte Menüs voll anzahlen', setHours: 'Frist (Stunden)', setMethods: 'Zahlungsarten', setIban: 'Bankverbindung', setBic: 'BIC',
    setMenus: 'Iftar-Menüs', addMenu: '+ Menü', price: 'Preis (€)', mName: 'Name', mDesc: 'Inhalt', active: 'Im Verkauf', setTimes: 'Iftar-Zeiten', setTimesS: 'Aus dem Sonnenuntergang berechnet. Bitte mit dem Imsakiye der Moschee abgleichen.', setZones: 'Bereiche', setRest: 'Restaurant', rPhone: 'Telefon', rWa: 'WhatsApp-Nummer', rImp: 'Impressum (Text)', setStaff: 'Mitarbeiter', addStaff: 'Neuer Mitarbeiter', role_owner: 'Inhaber', role_lead: 'Schichtleitung', role_waiter: 'Service',
    stripeNote: 'Karte und PayPal erst einschalten, wenn die Konten verbunden sind (Anleitung).', check: 'Vor dem Start prüfen', chkIban: 'Bankverbindung fehlt', chkPhone: 'Telefonnummer fehlt', chkImp: 'Impressum fehlt',
    newBk: 'Neue Reservierung', lyT: 'Saalplan', lyPhoto: 'Aus Foto/Video', lpTips: 'Tipp: Von den Ecken aus fotografieren, alle Tische sichtbar, gutes Licht. Oder ein langsames Video (20–30 s) durch den Raum. Das Ergebnis ist ein Entwurf, den Sie danach anpassen.', lpPick: 'Fotos oder Video', lpCount: '{n} Bilder bereit', lpGo: 'Plan erkennen', lpWait: 'KI analysiert die Bilder… (bis 1 Min.)', lpFound: '{n} Tische erkannt, {s} Plätze', lpReplace: 'Plan damit ersetzen', lpAdd: 'Als neuen Bereich hinzufügen', lpDraft: 'Entwurf eingefügt. Tische prüfen, verschieben, dann Speichern.', lpZone: 'Neu (Foto)', lpNone: 'Keine Tische erkannt. Andere Fotos versuchen.', lpBad: 'Diese Datei kann nicht gelesen werden.', lpOff: 'Die KI-Erkennung ist noch nicht eingerichtet (Anthropic-Schlüssel fehlt).', lyAdd: 'Tisch', lyAuto: 'Auto-Verbinden', lyAutoDone: '{n} neue Kombinationen', lyStats: '{n} Tische · {s} Plätze ({o} in offenen Bereichen)', lyHint: 'Tisch antippen zum Bearbeiten, ziehen zum Verschieben.', lyNo: 'Nr.', lyZone: 'Bereich', lyRot: 'Drehen', lyDup: 'Kopieren', lyJoin: 'Kann zusammengestellt werden mit:', lyOpen: 'Offen', lyZoneAdd: 'Bereich', lyZoneNew: 'Neuer Bereich', lyOverlap: 'Einige Tische überlappen (rot). Trotzdem speichern?', lySaved: 'Gespeichert: {n} Tische, {s} Plätze', lyBtn: 'Saalplan bearbeiten', lyBtnS: 'Tische hinzufügen, verschieben, nummerieren, Bereiche', e_in_use: 'Tisch {t} hat noch zukünftige Reservierungen. Bitte zuerst umsetzen.', loginUser: 'Benutzername oder E-Mail', loginBad: 'Benutzername oder Passwort falsch.', user: 'Benutzername', userH: 'Entsteht automatisch aus dem Namen. Damit meldet sich die Person an, keine E-Mail nötig.', role: 'Rolle', passMin: 'Mindestens 6 Zeichen.', addStaffB: 'Mitarbeiter anlegen', staffCreated: 'Zugang erstellt', shareLogin: 'Per WhatsApp an Mitarbeiter senden', shareLoginS: 'Nur dieses eine Mal sichtbar. Jetzt senden oder notieren.', resetPass: 'Neues Passwort', remove: 'Entfernen', loginMsg: 'Hallo {n}, dein Zugang zum Nirvana-Iftar-Panel: {url} · Benutzername: {u} · Passwort: {p}', e_username: 'Benutzername: 3–30 Zeichen, nur a–z, 0–9, Punkt, Strich.', e_password: 'Passwort: mindestens 6 Zeichen.', e_exists: 'Diesen Benutzernamen gibt es schon.', e_self: 'Sich selbst kann man nicht ändern.', blk: 'Kundensperre', blk0: 'Keine', blkFull: 'Komplett sperren', alertNew: '{n} · {p} Pers. · {d}', waMsg: 'Hallo {n}, Ihre Iftar-Reservierung bei Nirvana: {nights}, {p} Personen.{dep} Bitte hier bestätigen: {link}', waDep: ' Bitte die Anzahlung von {a} bis {d} zahlen.',
  },
  tr: {
    close: 'Kapat', copied: 'Kopyalandı', back: 'Geri', next: 'İleri', save: 'Kaydet', saved: 'Kaydedildi', cancel: 'Vazgeç', yes: 'Evet', no: 'Hayır', edit: 'Değiştir', del: 'Sil', loading: 'Yükleniyor…',
    demo: 'Deneme modu: veriler yalnızca bu tarayıcıda kalır.',
    ram: 'Ramazan 2027', iftarAt: 'İftar {t}', call: 'Ara', route: 'Yol tarifi', night: 'Gece', nights: 'Gece', ppl: 'kişi', p1: 'kişi',
    kadir: 'Kadir Gecesi', fri: 'Tüm cumalar', wkend: 'Tüm hafta sonları', clr: 'Seçimi temizle', left: '{n} yer kaldı', fullN: 'dolu', few: 'az yer',
    s1: 'Ne zaman geliyorsunuz?', s1s: 'Bir veya birden fazla gece seçin.', s2: 'İftar menüsü ön siparişi', s2s: 'İsteğe bağlı. Mutfak daha iyi hazırlanır.', s3: 'Bilgileriniz', s4: 'Kontrol edin ve ayırtın',
    party: 'Kişi', menuNone: 'Ön sipariş yok, orada sipariş vereceğiz', perP: 'kişi başı', kids: 'Çocuk',
    name: 'Ad Soyad', phone: 'Cep telefonu', phoneH: 'Onayı ve kişisel bağlantınızı WhatsApp ya da SMS ile göndeririz.', hit: 'Hitap', hit0: 'Bey', hit1: 'Hanım', hit4: 'Yok',
    consent: '{dp} okudum. Verilerim yalnızca bu rezervasyon için kullanılır.', dp: 'Gizlilik bilgilerini', imp: 'Künye',
    sum: 'Özet', depNote: 'Ön ödeme {a}. Hesabınızdan düşülür.', depHow: 'Ön siparişli menüler tam, diğer misafirler kişi başı {p} ön ödeme.', noDep: 'Ön ödeme gerekmez.',
    book: 'Rezervasyon yap', booked: 'Rezervasyon alındı', bookedS: 'Rezervasyonunuz bize ulaştı.',
    payT: 'Ön ödeme bekleniyor', payS: 'Lütfen {d} tarihine kadar ödeyin, yoksa masa tekrar açılır.', payCard: 'Kart, Apple Pay, Google Pay', payPP: 'PayPal', payIban: 'Havale (Überweisung)',
    ibanH: 'Lütfen havale açıklamasına tam olarak bunu yazın:', holder: 'Alıcı', ref: 'Açıklama', amount: 'Tutar', paidT: 'Ödendi', paidS: 'Teşekkürler! Ön ödemeniz ulaştı.', payWait: 'Ödeme kontrol ediliyor…', payFail: 'Ödeme tamamlanmadı.',
    ibanMissing: 'Restoran banka bilgilerini size WhatsApp ile gönderecek.',
    linkT: 'Kişisel bağlantınız', linkS: 'Bu sayfayı kaydedin. Rezervasyonlarınızı burada görür, onaylar, öder veya değiştirirsiniz.', addHome: 'Ana ekrana ekle', addHomeS: 'iPhone: Paylaş ↑ → „Ana Ekrana Ekle“. Android: Menü ⋮ → „Ana ekrana ekle“.',
    linkLater: 'Bu numara bizde kayıtlı. Kişisel bağlantınızı WhatsApp ile göndereceğiz.',
    hello: 'Merhaba {n}', helloH0: 'Merhaba {n} Bey', helloH1: 'Merhaba {n} Hanım', mine: 'İftar rezervasyonlarınız', none: 'Aktif rezervasyon yok.', more: 'Başka gece ekle',
    st_wait: 'Ödeme bekleniyor', st_paid: 'Ödendi', st_none: 'Rezerve', st_conf: 'Onaylandı', st_cancelled: 'İptal edildi', st_released: 'Süresi doldu', st_noshow: 'Gelmedi', st_seated: 'Geldi',
    confirm: 'Geliyorum', confirmed: 'Teşekkürler, onaylandı!', cxl: 'İptal et', cxlQ: '{d} rezervasyonu iptal edilsin mi?', cxlLate: '2 saatten az kaldı, lütfen arayın.', cxlDone: 'İptal edildi',
    table: 'Masa', tableNone: 'Masanızı restoran belirleyecek', tableCh: 'Masa seç', tableT: 'Boş masa seçin', tableS: 'Yeşil masaya dokunun. Gri = dolu.', tableOk: 'Masa değişti', fits: 'uygun',
    menuT: 'Ön sipariş', settings: 'Ayarlar', setName: 'Ad', setLang: 'Dil', setEmail: 'E-posta (isteğe bağlı)', pinT: 'PIN koruması', pinS: 'Bağlantınızı ele geçiren biri PIN olmadan giremez.', pinSet: 'PIN belirle', pinOff: 'PIN kaldır', pinNew: 'Yeni PIN (4–6 rakam)',
    pinAsk: 'PIN girin', pinWrong: 'Yanlış PIN', renew: 'Yeni bağlantı oluştur', renewS: 'Eski bağlantı artık çalışmaz. Yenisini kaydedin!', myData: 'Verilerimi göster', delReq: 'Silinmesini iste', delDone: 'Talep gönderildi. Restoran size dönecek.',
    e_full: 'Bu gece için yeterli yer kalmadı. Lütfen başka gece seçin.', e_past: 'Bu gece geçti.', e_phone: 'Lütfen geçerli bir cep numarası girin.', e_name: 'Lütfen adınızı yazın.', e_party: 'Bu kadar büyük gruplar için lütfen arayın.', e_nights: 'Lütfen en az bir gece seçin.',
    e_closed: 'Online rezervasyon şu an kapalı. Lütfen arayın.', e_call: 'Bu rezervasyon için lütfen bizi arayın.', e_late: 'Çok az zaman kaldı. Lütfen arayın.', e_size: 'Masa kişi sayısına uymuyor.', e_taken: 'Bu masa dolu.',
    e_pin_locked: 'Çok fazla deneme. 15 dakika sonra tekrar deneyin.', e_pin_format: 'PIN: 4–6 rakam.', e_pin: 'Yanlış PIN', e_token: 'Bu bağlantı geçersiz. Restorandan yeni bağlantı isteyin.', e_forbidden: 'Yetkiniz yok.', e_not_allowed: 'İzin verilmiyor.', e_no_user: 'Bu e-posta henüz kayıtlı değil.', e_net: 'Bağlantı yok. Tekrar deneyin.', e_gen: 'Bir şeyler ters gitti. Tekrar deneyin.',
    login: 'Giriş', email: 'E-posta', pass: 'Şifre', logout: 'Çıkış', tonight: 'Bugün', cal: 'Takvim', newB: 'Yeni', setT: 'Ayarlar',
    guests: 'Misafir', bookingsN: 'Rezervasyon', paidN: 'ödendi', waitN: 'ödeme bekliyor', freeN: 'boş', list: 'Liste', salon: 'Salon 3D',
    kitchen: 'Mutfak', noPre: 'ön siparişsiz', assign: 'Masa', arrived: 'Geldi', noshow: 'Gelmedi', ibanIn: 'Havale geldi', cashIn: 'Nakit alındı', pos: 'Kasaya Anzahlung olarak işlendi', waSend: 'WhatsApp', waLink: 'Link gönder',
    newT: 'Telefonla rezervasyon', known: 'Kayıtlı misafir · {v} ziyaret', blockedW: 'Dikkat: engelli misafir', depAsk: 'Ön ödeme iste', created: 'Rezervasyon oluşturuldu', sendNow: 'Şimdi WhatsApp ile gönder', sayGuest: 'Misafire söyleyin: „Telefonunuza WhatsApp ile bir link gelecek. Oradan onaylayıp ödeme yapabilirsiniz.“',
    pickTables: 'Masalara dokunun, sonra kaydedin', tablesFor: '{n} için masa · {p} kişi', noTables: 'Masasız', unassigned: 'masasız',
    setRam: 'Ramazan rezervasyonu açık', setDep: 'Ön ödeme', setDepOn: 'Ön ödeme iste', setPer: 'Ön siparişsiz kişi başı', setFull: 'Ön siparişli menüler tam ödensin', setHours: 'Süre (saat)', setMethods: 'Ödeme yolları', setIban: 'Banka hesabı', setBic: 'BIC',
    setMenus: 'İftar menüleri', addMenu: '+ Menü', price: 'Fiyat (€)', mName: 'Ad', mDesc: 'İçerik', active: 'Satışta', setTimes: 'İftar saatleri', setTimesS: 'Güneş batışından hesaplandı. Lütfen caminin imsakiyesiyle karşılaştırın.', setZones: 'Bölümler', setRest: 'Restoran', rPhone: 'Telefon', rWa: 'WhatsApp numarası', rImp: 'Künye (Impressum) metni', setStaff: 'Personel', addStaff: 'Yeni eleman', role_owner: 'Sahip', role_lead: 'Vardiya şefi', role_waiter: 'Garson',
    stripeNote: 'Kart ve PayPal\'ı hesaplar bağlandıktan sonra açın (kurulum rehberi).', check: 'Başlamadan önce', chkIban: 'Banka hesabı eksik', chkPhone: 'Telefon numarası eksik', chkImp: 'Künye eksik',
    newBk: 'Yeni rezervasyon', lyT: 'Salon düzeni', lyPhoto: 'Foto/Videodan', lpTips: 'İpucu: Köşelerden çekin, tüm masalar görünsün, ışık iyi olsun. Ya da salonu yavaşça dolaşan 20–30 saniyelik bir video çekin. Sonuç bir taslaktır, sonra düzeltirsiniz.', lpPick: 'Fotoğraf veya video seç', lpCount: '{n} görüntü hazır', lpGo: 'Planı çıkar', lpWait: 'Yapay zekâ görüntüleri inceliyor… (1 dakikayı bulabilir)', lpFound: '{n} masa bulundu, {s} kişilik', lpReplace: 'Planı bununla değiştir', lpAdd: 'Yeni bölüm olarak ekle', lpDraft: 'Taslak eklendi. Masaları kontrol edin, gerekirse taşıyın, sonra Kaydet.', lpZone: 'Yeni (foto)', lpNone: 'Masa bulunamadı. Başka fotoğraflar deneyin.', lpBad: 'Bu dosya okunamadı.', lpOff: 'Yapay zekâ henüz kurulmadı (Anthropic anahtarı eksik).', lyAdd: 'Masa', lyAuto: 'Oto birleştir', lyAutoDone: '{n} yeni birleşim eklendi', lyStats: '{n} masa · {s} kişilik ({o} açık bölümlerde)', lyHint: 'Düzenlemek için masaya dokunun, taşımak için sürükleyin.', lyNo: 'No', lyZone: 'Bölüm', lyRot: 'Döndür', lyDup: 'Kopyala', lyJoin: 'Şununla birleşebilir:', lyOpen: 'Açık', lyZoneAdd: 'Bölüm', lyZoneNew: 'Yeni bölüm', lyOverlap: 'Bazı masalar üst üste (kırmızı). Yine de kaydedilsin mi?', lySaved: 'Kaydedildi: {n} masa, {s} kişilik', lyBtn: 'Salon düzenini değiştir', lyBtnS: 'Masa ekle, taşı, numarala, bölümler', e_in_use: 'Masa {t} için ileri tarihli rezervasyon var. Önce başka masaya taşıyın.', loginUser: 'Kullanıcı adı veya e-posta', loginBad: 'Kullanıcı adı veya şifre yanlış.', user: 'Kullanıcı adı', userH: 'Addan kendiliğinden oluşur. Eleman bununla girer, e-posta gerekmez.', role: 'Rol', passMin: 'En az 6 karakter.', addStaffB: 'Eleman ekle', staffCreated: 'Giriş bilgisi oluşturuldu', shareLogin: 'Elemana WhatsApp ile gönder', shareLoginS: 'Bu bilgi yalnızca şimdi görünür. Hemen gönderin veya not edin.', resetPass: 'Yeni şifre', remove: 'Çıkar', loginMsg: 'Merhaba {n}, Nirvana iftar paneline girişin: {url} · Kullanıcı adı: {u} · Şifre: {p}', e_username: 'Kullanıcı adı: 3–30 karakter; yalnızca a–z, 0–9, nokta, tire.', e_password: 'Şifre en az 6 karakter olmalı.', e_exists: 'Bu kullanıcı adı zaten var.', e_self: 'Kendi hesabınızı buradan değiştiremezsiniz.', blk: 'Müşteri engeli', blk0: 'Yok', blkFull: 'Tamamen engelle', alertNew: '{n} · {p} kişi · {d}', waMsg: 'Merhaba {n}, Nirvana iftar rezervasyonunuz: {nights}, {p} kişi.{dep} Lütfen buradan onaylayın: {link}', waDep: ' Lütfen {a} ön ödemeyi {d} tarihine kadar yapın.',
  },
  en: {
    close: 'Close', copied: 'Copied', back: 'Back', next: 'Next', save: 'Save', saved: 'Saved', cancel: 'Cancel', yes: 'Yes', no: 'No', edit: 'Change', del: 'Delete', loading: 'Loading…',
    demo: 'Demo mode: data stays in this browser only.',
    ram: 'Ramadan 2027', iftarAt: 'Iftar {t}', call: 'Call', route: 'Directions', night: 'Night', nights: 'Nights', ppl: 'people', p1: 'person',
    kadir: 'Night of Power', fri: 'All Fridays', wkend: 'All weekends', clr: 'Clear', left: '{n} seats left', fullN: 'full', few: 'almost full',
    s1: 'When are you coming?', s1s: 'Pick one or more nights.', s2: 'Pre-order iftar menu', s2s: 'Optional. Helps the kitchen plan.', s3: 'Your details', s4: 'Check and book',
    party: 'Guests', menuNone: 'No pre-order, we will order there', perP: 'per person', kids: 'Kids',
    name: 'Full name', phone: 'Mobile number', phoneH: 'We send your confirmation and personal link via WhatsApp or SMS.', hit: 'Title', hit0: 'Mr', hit1: 'Ms', hit4: 'None',
    consent: 'I have read the {dp}. My data is used for this booking only.', dp: 'privacy notice', imp: 'Imprint',
    sum: 'Summary', depNote: 'Deposit {a}. It is deducted from your bill.', depHow: 'Pre-ordered menus are paid in full, other guests {p} per person.', noDep: 'No deposit needed.',
    book: 'Book now', booked: 'Booked', bookedS: 'We have received your booking.',
    payT: 'Deposit due', payS: 'Please pay by {d}, otherwise the table is released.', payCard: 'Card, Apple Pay, Google Pay', payPP: 'PayPal', payIban: 'Bank transfer',
    ibanH: 'Please use exactly this reference:', holder: 'Recipient', ref: 'Reference', amount: 'Amount', paidT: 'Paid', paidS: 'Thank you! Your deposit has arrived.', payWait: 'Checking payment…', payFail: 'The payment was not completed.',
    ibanMissing: 'The restaurant will send you the bank details via WhatsApp.',
    linkT: 'Your personal link', linkS: 'Save this page. You can see, confirm, pay or change your bookings here.', addHome: 'Add to home screen', addHomeS: 'iPhone: Share ↑ → “Add to Home Screen”. Android: menu ⋮ → “Add to home screen”.',
    linkLater: 'We already know this number. We will send your personal link via WhatsApp.',
    hello: 'Hello {n}', helloH0: 'Hello Mr {n}', helloH1: 'Hello Ms {n}', mine: 'Your iftar bookings', none: 'No active bookings.', more: 'Book another night',
    st_wait: 'Deposit due', st_paid: 'Paid', st_none: 'Booked', st_conf: 'Confirmed', st_cancelled: 'Cancelled', st_released: 'Released', st_noshow: 'No-show', st_seated: 'Visited',
    confirm: "I'm coming", confirmed: 'Thanks, confirmed!', cxl: 'Cancel booking', cxlQ: 'Cancel the booking for {d}?', cxlLate: 'Less than 2 hours left, please call.', cxlDone: 'Cancelled',
    table: 'Table', tableNone: 'The restaurant will assign your table', tableCh: 'Choose table', tableT: 'Choose a free table', tableS: 'Tap a green table. Grey = taken.', tableOk: 'Table changed', fits: 'fits',
    menuT: 'Pre-order', settings: 'Settings', setName: 'Name', setLang: 'Language', setEmail: 'Email (optional)', pinT: 'PIN protection', pinS: 'Anyone with your link also needs the PIN.', pinSet: 'Set PIN', pinOff: 'Remove PIN', pinNew: 'New PIN (4–6 digits)',
    pinAsk: 'Enter PIN', pinWrong: 'Wrong PIN', renew: 'Create new link', renewS: 'The old link stops working. Save the new one!', myData: 'Show my data', delReq: 'Request deletion', delDone: 'Request sent. The restaurant will contact you.',
    e_full: 'Not enough seats left that night. Please pick another night.', e_past: 'That night is over.', e_phone: 'Please enter a valid mobile number.', e_name: 'Please enter your name.', e_party: 'For groups this large, please call.', e_nights: 'Please pick at least one night.',
    e_closed: 'Online booking is closed right now. Please call.', e_call: 'Please call us for this booking.', e_late: 'Too short notice. Please call.', e_size: 'The table does not fit your group.', e_taken: 'That table is taken.',
    e_pin_locked: 'Too many tries. Try again in 15 minutes.', e_pin_format: 'PIN: 4–6 digits.', e_pin: 'Wrong PIN', e_token: 'This link is invalid. Ask the restaurant for a new one.', e_forbidden: 'Not allowed.', e_not_allowed: 'Not allowed.', e_no_user: 'This email has no account yet.', e_net: 'No connection. Please try again.', e_gen: 'Something went wrong. Please try again.',
    login: 'Sign in', email: 'Email', pass: 'Password', logout: 'Sign out', tonight: 'Today', cal: 'Calendar', newB: 'New', setT: 'Settings',
    guests: 'Guests', bookingsN: 'Bookings', paidN: 'paid', waitN: 'deposit due', freeN: 'free', list: 'List', salon: 'Room 3D',
    kitchen: 'Kitchen', noPre: 'no pre-order', assign: 'Table', arrived: 'Arrived', noshow: 'No-show', ibanIn: 'Transfer received', cashIn: 'Paid cash', pos: 'Booked in till as deposit', waSend: 'WhatsApp', waLink: 'Send link',
    newT: 'Phone booking', known: 'Known guest · {v} visits', blockedW: 'Warning: blocked guest', depAsk: 'Ask for deposit', created: 'Booking created', sendNow: 'Send via WhatsApp now', sayGuest: 'Tell the guest: “You will get a link via WhatsApp. Please confirm and pay there.”',
    pickTables: 'Tap tables, then save', tablesFor: 'Table for {n} · {p} ppl', noTables: 'No table', unassigned: 'no table',
    setRam: 'Ramadan booking online', setDep: 'Deposit', setDepOn: 'Ask for deposit', setPer: 'Per person without pre-order', setFull: 'Pre-ordered menus paid in full', setHours: 'Deadline (hours)', setMethods: 'Payment methods', setIban: 'Bank account', setBic: 'BIC',
    setMenus: 'Iftar menus', addMenu: '+ Menu', price: 'Price (€)', mName: 'Name', mDesc: 'Contents', active: 'On sale', setTimes: 'Iftar times', setTimesS: 'Calculated from sunset. Please check against the mosque timetable.', setZones: 'Areas', setRest: 'Restaurant', rPhone: 'Phone', rWa: 'WhatsApp number', rImp: 'Imprint text', setStaff: 'Staff', addStaff: 'New staff member', role_owner: 'Owner', role_lead: 'Shift lead', role_waiter: 'Waiter',
    stripeNote: 'Turn on card and PayPal only after the accounts are connected (guide).', check: 'Before launch', chkIban: 'Bank account missing', chkPhone: 'Phone number missing', chkImp: 'Imprint missing',
    newBk: 'New booking', lyT: 'Floor plan', lyPhoto: 'From photo/video', lpTips: 'Tip: shoot from the corners, all tables visible, good light. Or a slow 20–30 s video walking through the room. The result is a draft you adjust afterwards.', lpPick: 'Choose photos or video', lpCount: '{n} images ready', lpGo: 'Detect plan', lpWait: 'AI is analysing the images… (up to 1 min)', lpFound: '{n} tables found, {s} seats', lpReplace: 'Replace plan with this', lpAdd: 'Add as new area', lpDraft: 'Draft added. Check and move tables, then Save.', lpZone: 'New (photo)', lpNone: 'No tables found. Try other photos.', lpBad: 'This file cannot be read.', lpOff: 'AI detection is not set up yet (Anthropic key missing).', lyAdd: 'Table', lyAuto: 'Auto-join', lyAutoDone: '{n} new combinations', lyStats: '{n} tables · {s} seats ({o} in open areas)', lyHint: 'Tap a table to edit, drag to move.', lyNo: 'No.', lyZone: 'Area', lyRot: 'Rotate', lyDup: 'Copy', lyJoin: 'Can be joined with:', lyOpen: 'Open', lyZoneAdd: 'Area', lyZoneNew: 'New area', lyOverlap: 'Some tables overlap (red). Save anyway?', lySaved: 'Saved: {n} tables, {s} seats', lyBtn: 'Edit floor plan', lyBtnS: 'Add, move, number tables, areas', e_in_use: 'Table {t} has future bookings. Move them first.', loginUser: 'Username or email', loginBad: 'Wrong username or password.', user: 'Username', userH: 'Made from the name automatically. Used to sign in, no email needed.', role: 'Role', passMin: 'At least 6 characters.', addStaffB: 'Add staff member', staffCreated: 'Login created', shareLogin: 'Send to staff via WhatsApp', shareLoginS: 'Shown only this once. Send or note it now.', resetPass: 'New password', remove: 'Remove', loginMsg: 'Hi {n}, your Nirvana iftar panel login: {url} · Username: {u} · Password: {p}', e_username: 'Username: 3–30 chars, only a–z, 0–9, dot, dash.', e_password: 'Password: at least 6 characters.', e_exists: 'This username already exists.', e_self: 'You cannot change your own account here.', blk: 'Block guest', blk0: 'None', blkFull: 'Block fully', alertNew: '{n} · {p} ppl · {d}', waMsg: 'Hello {n}, your iftar booking at Nirvana: {nights}, {p} people.{dep} Please confirm here: {link}', waDep: ' Please pay the deposit of {a} by {d}.',
  },
};
function T(k, v) { let s = (I18N[L] && I18N[L][k]) ?? I18N.de[k] ?? k; if (v) for (const x in v) s = s.split('{' + x + '}').join(v[x]); return s }
const TL = (l, k, v) => { const o = L; L = l; const s = T(k, v); L = o; return s };
