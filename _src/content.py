# -*- coding: utf-8 -*-
"""Alle Texte der Startseite in DE / TR / EN.
Regel: keine erfundenen Kunden, Zahlen oder Zitate. Was in Entwicklung ist, steht so da."""

LANGS = ["de", "tr", "en"]
PATHS = {"de": "/", "tr": "/tr/", "en": "/en/"}
OG = {"de": "de_DE", "tr": "tr_TR", "en": "en_GB"}

# Icons (inline SVG, stroke)
def ic(d):
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{d}</svg>'
I_CUBE = ic('<path d="M12 2l9 5v10l-9 5-9-5V7z"/><path d="M12 22V12M21 7l-9 5-9-5"/>')
I_DOTS = ic('<circle cx="6" cy="6" r="2.5"/><circle cx="18" cy="6" r="2.5"/><circle cx="6" cy="18" r="2.5"/><circle cx="18" cy="18" r="2.5"/>')
I_HAND = ic('<path d="M9 11V5a2 2 0 0 1 4 0v6"/><path d="M13 10V8a2 2 0 0 1 4 0v5a7 7 0 0 1-7 7h-.5A6.5 6.5 0 0 1 3 13.5V12a2 2 0 0 1 4 0"/>')
I_PHONE = ic('<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/>')
I_MAP = ic('<path d="M3 6l6-3 6 3 6-3v15l-6 3-6-3-6 3z"/><path d="M9 3v15M15 6v15"/>')
I_CAM = ic('<path d="M23 19a2 2 0 0 1-2 2H3a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h4l2-3h6l2 3h4a2 2 0 0 1 2 2z"/><circle cx="12" cy="13" r="4"/>')

T = {
 "meta_title": {
  "de": "akilly · KI-Software für kleine und mittlere Betriebe",
  "tr": "akilly · Küçük ve orta işletmeler için yapay zekâlı yazılım",
  "en": "akilly · AI software for small and medium-sized businesses"},
 "meta_desc": {
  "de": "Bestellungen, Reservierungen und Belege per Nachricht, Telefon, Foto oder Sprache: akilly versteht, prüft und bereitet vor. 3D-Tischplan, Konfigurator, Buchhaltung in Entwicklung.",
  "tr": "Mesaj, telefon, fotoğraf ya da sesle gelen sipariş, rezervasyon ve fişler: akilly anlar, kontrol eder ve hazırlar. 3D masa planı, konfigüratör, geliştirilmekte olan muhasebe.",
  "en": "Orders, bookings and receipts by message, phone, photo or voice: akilly understands, checks and prepares them. 3D table plan, configurator, bookkeeping in development."},
 "skip": {"de": "Zum Inhalt", "tr": "İçeriğe geç", "en": "Skip to content"},
 "nav_label": {"de": "Hauptmenü", "tr": "Ana menü", "en": "Main menu"},
 "menu_word": {"de": "Menü", "tr": "Menü", "en": "Menu"},
 "pr_pos_note": {"de": "<b>akilly ist keine Kasse.</b> „Bestellung und Kasse“ nimmt die Bestellung auf und schreibt sie sofort in Ihre eigene Kasse. Bon, Rechnung, Zahlung und TSE bleiben dort. Ihre TSE-Kasse brauchen Sie also weiterhin.", "tr": "<b>akilly bir kasa değildir.</b> „Bestellung und Kasse“ (sipariş ve kasa) siparişi alır ve hemen sizin kasanıza yazar. Fiş, hesap, ödeme ve TSE kasada kalır. Yani kendi TSE'li kasanıza ihtiyacınız devam eder.", "en": "<b>akilly is not a till.</b> “Ordering and till” takes the order and writes it straight into your own till. Receipt, bill, payment and the fiscal security device (TSE) stay there. So you still need your own TSE till."},
 "pr_ki_auto": {"de": "Ist das Kontingent verbraucht, buchen wir automatisch ein Zusatzpaket hinzu, im selben Monat bei Bedarf auch mehrere, und teilen Ihnen jede Zubuchung mit. Beispiel: 2.300 Aktionen bei 300 inklusive sind vier Zusatzpakete, also 60 € netto zusätzlich. In den Einstellungen können Sie die automatische Zubuchung jederzeit abschalten. Dann pausieren die KI-Funktionen bis zum Monatsende, alles Übrige läuft weiter.", "tr": "Kota bitince otomatik olarak bir ek paket eklenir, gerekirse aynı ay içinde birden fazla, ve her eklemeyi size bildiririz. Örnek: 300 işlem dahilken 2.300 işlem dört ek paket eder, yani net 60 € ek ücret. Otomatik eklemeyi Ayarlar'dan istediğiniz zaman kapatabilirsiniz. O zaman yapay zekâ işlevleri ay sonuna kadar durur, diğer her şey çalışmaya devam eder.", "en": "When the allowance is used up, we automatically add an extra pack, several in the same month if needed, and tell you about each one. Example: 2,300 actions with 300 included means four extra packs, so €60 net on top. You can switch off automatic top-ups in the settings at any time. The AI functions then pause until the end of the month, everything else keeps running."},
 "pr_quote_handel": {"de": "Für Handel und Handwerk erstellen wir ein Angebot nach Umfang: welche Bereiche Sie brauchen, wie viele Nutzer und welche Anbindungen.", "tr": "Ticaret ve zanaat için kapsama göre teklif hazırlıyoruz: hangi bölümlere ihtiyacınız var, kaç kullanıcı ve hangi bağlantılar.", "en": "For retail and trades we prepare a quote by scope: which areas you need, how many users and which connections."},
 "pr_quote_bk": {"de": "Buchhaltung vorbereiten ist in der Gastronomie ein Modul für 49 € im Monat, 100 Belege inklusive. Für andere Branchen erstellen wir ein Angebot.", "tr": "Muhasebe hazırlığı gastronomide aylık 49 € olan bir modüldür, 100 belge dahildir. Diğer sektörler için teklif hazırlıyoruz.", "en": "Accounting preparation is a module for €49 per month in the restaurant range, 100 documents included. For other sectors we prepare a quote."},
 "pr_quote_btn": {"de": "Angebot anfragen", "tr": "Teklif iste", "en": "Request a quote"},
 "nav_flow": {"de": "So arbeitet akilly", "tr": "Nasıl çalışır", "en": "How it works"},
 "nav_3d": {"de": "3D-Tischplan", "tr": "3D masa planı", "en": "3D table plan"},
 "nav_bk": {"de": "Buchhaltung", "tr": "Muhasebe", "en": "Bookkeeping"},
 "nav_chat": {"de": "Assistent", "tr": "Asistan", "en": "Assistant"},
 "nav_mods": {"de": "Module", "tr": "Modüller", "en": "Modules"},
 "lang_label": {"de": "Sprache", "tr": "Dil", "en": "Language"},
 "theme_label": {"de": "Hell oder dunkel", "tr": "Açık ya da koyu mod", "en": "Light or dark mode"},
 "cta_demo": {"de": "Gespräch anfragen", "tr": "Görüşme iste", "en": "Book a call"},

 "hero_h1": {"de": "Ihr Betrieb. Mit KI im Hintergrund.", "tr": "İşletmeniz. Arka planda yapay zekâ.", "en": "Your business. With AI in the background."},
 "hero_sub": {
  "de": "Bestellungen, Reservierungen und Anfragen kommen als Nachricht, PDF, Excel, Foto, Sprachnachricht oder per Telefon. akilly versteht, prüft und bereitet alles vor. Ihr Team bestätigt nur noch.",
  "tr": "Siparişler, rezervasyonlar ve talepler mesaj, PDF, Excel, fotoğraf, sesli mesaj ya da telefonla gelir. akilly anlar, kontrol eder ve her şeyi hazırlar. Ekibiniz sadece onaylar.",
  "en": "Orders, bookings and requests arrive as messages, PDFs, Excel files, photos, voice notes or by phone. akilly understands, checks and prepares everything. Your team just confirms."},
 "hero_cta1": {"de": "Assistent fragen", "tr": "Asistana sor", "en": "Ask the assistant"},
 "hero_cta2": {"de": "So funktioniert es", "tr": "Nasıl çalışır", "en": "How it works"},
 "hero_proof": {
  "de": "Im täglichen Einsatz beim Großhändler <b>Terrasmarkt</b> mit mehr als 60 Fachhändlern, bei <b>Premlux</b> und live in einem Restaurant in Essen.",
  "tr": "Toptancı <b>Terrasmarkt</b>'ta 60'tan fazla bayiyle ve <b>Premlux</b>'ta her gün kullanılıyor; Essen'de bir restoranda canlı çalışıyor.",
  "en": "In daily use at the wholesaler <b>Terrasmarkt</b> with more than 60 specialist dealers and at <b>Premlux</b>, and live in a restaurant in Essen."},
 "feed_label": {"de": "Beispiel: eingehende Nachrichten werden automatisch erkannt", "tr": "Örnek: gelen mesajlar otomatik tanınır", "en": "Example: incoming messages are recognised automatically"},
 "feed_today": {"de": "Eingang heute · Beispiele", "tr": "Bugün gelenler · örnekler", "en": "Today's inbox · examples"},

 "flow_h": {"de": "So arbeitet akilly", "tr": "akilly nasıl çalışır", "en": "How akilly works"},
 "flow_p": {
  "de": "Fünf Schritte, immer gleich, egal ob Dachbestellung oder Tischreservierung. Die KI übernimmt das Lesen und Rechnen, Ihr Team behält die Entscheidung.",
  "tr": "Çatı siparişi de olsa masa rezervasyonu da, hep aynı beş adım. Okumayı ve hesaplamayı yapay zekâ yapar, karar ekibinizde kalır.",
  "en": "Five steps, always the same, whether it's a roof order or a table booking. The AI does the reading and maths, your team keeps the decision."},

 "ki_h": {"de": "KI in unseren Apps", "tr": "Uygulamalarımızda yapay zekâ", "en": "AI in our apps"},
 "ki_p": {
  "de": "Bildschirme aus unserem Restaurant-Prototyp mit Beispieldaten. Diese Funktionen sind in Entwicklung; live ist heute die Reservierung mit Anzahlung und 3D-Saalplan.",
  "tr": "Restoran prototipimizden örnek verili ekranlar. Bu özellikler geliştiriliyor; bugün canlı olan kaporalı rezervasyon ve 3D salon planı.",
  "en": "Screens from our restaurant prototype with sample data. These features are in development; live today is booking with deposit and the 3D floor plan."},

 "t3_eyebrow": {"de": "Live in einem Restaurant in Essen", "tr": "Essen'de bir restoranda canlı", "en": "Live in a restaurant in Essen"},
 "t3_h": {"de": "Der 3D-Tischplan", "tr": "3D masa planı", "en": "The 3D table plan"},
 "t3_p": {
  "de": "Ihr Gastraum als 3D-Modell, direkt im Browser. Team und Gäste sehen auf einen Blick, welcher Tisch frei ist, und vergeben ihn mit einem Fingertipp.",
  "tr": "Salonunuz tarayıcıda 3D model olarak. Ekip de misafir de hangi masanın boş olduğunu bir bakışta görür ve tek dokunuşla ayırır.",
  "en": "Your dining room as a 3D model, right in the browser. Staff and guests see at a glance which table is free and assign it with one tap."},
 "t3_legend_label": {"de": "Farben im Plan", "tr": "Plandaki renkler", "en": "Colours in the plan"},
 "t3_cta": {"de": "Demo mit Beispieldaten öffnen", "tr": "Örnek verili demoyu aç", "en": "Open the demo (sample data)"},
 "t3_cta_note": {"de": "Ohne Anmeldung, im Browser", "tr": "Kayıt yok, tarayıcıda", "en": "No sign-up, in the browser"},
 "t3_img1_alt": {"de": "Team-Ansicht: Gastraum in 3D, Tische nach Zahlungsstatus eingefärbt", "tr": "Ekip görünümü: 3D salon, masalar ödeme durumuna göre renkli", "en": "Staff view: dining room in 3D, tables coloured by payment status"},
 "t3_img1_cap": {"de": "Team: ganzer Saal in 3D, mit Bereichen und Zahlungsstatus", "tr": "Ekip: bölgeleri ve ödeme durumuyla tüm salon 3D", "en": "Staff: the whole room in 3D, with areas and payment status"},
 "t3_img2_alt": {"de": "Gäste-Ansicht: Uhrzeit gewählt, bester Tisch vorgeschlagen, Wahl in 3D möglich", "tr": "Misafir görünümü: saat seçildi, en uygun masa önerildi, 3D'de seçim mümkün", "en": "Guest view: time picked, best table suggested, choose in 3D"},
 "t3_img2_cap": {"de": "Gäste: Tisch wird vorgeschlagen, auf Wunsch in 3D wählen", "tr": "Misafir: masa önerilir, isterse 3D'de seçer", "en": "Guests: a table is suggested, or they pick one in 3D"},

 "bk_badge": {"de": "In Entwicklung", "tr": "Geliştiriliyor", "en": "In development"},
 "bk_h": {"de": "Buchhaltung für alle", "tr": "Herkes için muhasebe", "en": "Bookkeeping for everyone"},
 "bk_lead": {
  "de": "Beleg fotografieren, fertig. akilly macht daraus ein sauberes PDF, schickt es an Ihre Steuerberatung und bereitet die Buchung vor. Für jeden Betrieb, vom Kiosk bis zum Handwerk.",
  "tr": "Fişin fotoğrafını çekin, bitti. akilly onu temiz bir PDF'e çevirir, mali müşavirinize gönderir ve muhasebe kaydını hazırlar. Büfeden zanaatkâra her işletme için.",
  "en": "Snap the receipt, done. akilly turns it into a clean PDF, sends it to your tax adviser and prepares the booking. For every business, from kiosk to trade."},
 "bk_status_h": {"de": "Ehrlicher Stand: Dieses Modul entwickeln wir gerade.", "tr": "Dürüst durum: Bu modül şu anda geliştiriliyor.", "en": "Honest status: we are building this module right now."},
 "bk_status_p": {
  "de": "Beim Großhändler Terrasmarkt läuft der Kern schon im Alltag: Eingangsrechnungen lesen, an DATEV übergeben und mit der Bank abgleichen. Der Monatsabschluss in der Buchhaltung dauert dort mit JTL einen Tag statt zwei bis vier. Das geht mit oder ohne JTL. Neu ist die Version für jeden Betrieb, mit Belegfoto vom Handy. Wir suchen Pilotbetriebe, die von Anfang an mitreden.",
  "tr": "Çekirdeği toptancı Terrasmarkt'ta günlük işte çalışıyor: gelen faturaları okuma, DATEV'e aktarma ve bankayla eşleştirme. Orada JTL'li sürümle ay sonu kapanışı 2–4 gün yerine 1 gün sürüyor. Bu JTL'li ya da JTL'siz olur. Yeni olan, telefondan fiş fotoğrafıyla her işletmeye uygun sürüm. En baştan söz sahibi olacak pilot işletmeler arıyoruz.",
  "en": "The core already runs day to day at the wholesaler Terrasmarkt: reading incoming invoices, handing them to DATEV and matching them with the bank. With JTL, the month-end close there takes one day instead of two to four. This works with or without JTL. What's new is the version for every business, with a receipt photo from your phone. We're looking for pilot businesses who want a say from day one."},
 "bk_mail_subject": {"de": "Pilotbetrieb%20Buchhaltung", "tr": "Muhasebe%20pilot%20i%C5%9Fletme", "en": "Bookkeeping%20pilot"},
 "bk_cta": {"de": "Als Pilotbetrieb melden", "tr": "Pilot işletme olarak başvur", "en": "Join as a pilot"},
 "bk_anim_title": {"de": "Beleg erfassen", "tr": "Fiş ekle", "en": "Add receipt"},
 "bk_anim_shop": {"de": "BÜROBEDARF MUSTER", "tr": "ÖRNEK KIRTASİYE", "en": "SAMPLE OFFICE SUPPLY"},
 "bk_anim_l1": {"de": "Druckerpapier", "tr": "Yazıcı kâğıdı", "en": "Printer paper"},
 "bk_anim_l2": {"de": "Kugelschreiber", "tr": "Tükenmez kalem", "en": "Ballpoint pens"},
 "bk_anim_l3": {"de": "Toner", "tr": "Toner", "en": "Toner"},
 "bk_anim_sum": {"de": "SUMME", "tr": "TOPLAM", "en": "TOTAL"},
 "bk_anim_vat": {"de": "darin MwSt 19 %", "tr": "içindeki KDV %19", "en": "incl. VAT 19%"},
 "bk_anim_r1": {"de": "Datum", "tr": "Tarih", "en": "Date"},
 "bk_anim_r2": {"de": "Betrag", "tr": "Tutar", "en": "Amount"},
 "bk_anim_r3": {"de": "Steuersatz", "tr": "KDV oranı", "en": "VAT rate"},
 "bk_anim_send": {"de": "An Steuerberatung senden", "tr": "Mali müşavire gönder", "en": "Send to tax adviser"},
 "bk_anim_cap": {"de": "Konzeptansicht mit Beispieldaten, kein fertiges Produkt", "tr": "Örnek verili konsept görünümü, hazır ürün değil", "en": "Concept view with sample data, not a finished product"},
 "bk_note": {
  "de": "akilly ersetzt keine Steuerberatung. Die Software bereitet vor, Ihre Steuerberatung oder Sie prüfen und geben frei.",
  "tr": "akilly mali müşavirin yerini tutmaz. Yazılım hazırlar; mali müşaviriniz ya da siz kontrol edip onaylarsınız.",
  "en": "akilly does not replace a tax adviser. The software prepares; your adviser or you check and approve."},

 "cfg_h": {"de": "Der Konfigurator für Terrassendächer", "tr": "Veranda çatıları için konfigüratör", "en": "The configurator for patio roofs"},
 "cfg_p": {
  "de": "Gebaut für Terrasmarkt und seine Händler. Planen im Browser in 3D, Bestellen rund um die Uhr, auch per Nachricht.",
  "tr": "Terrasmarkt ve bayileri için geliştirildi. Tarayıcıda 3D planlama, günün her saati sipariş, mesajla da.",
  "en": "Built for Terrasmarkt and its dealers. Plan in 3D in the browser, order around the clock, by message too."},
 "cfg_cta": {"de": "Konfigurator ansehen", "tr": "Konfigüratörü gör", "en": "See the configurator"},
 "cfg_svg_label": {"de": "Darstellung: Terrassendach mit drei Feldern und Zuschnittliste", "tr": "Görsel: üç bölmeli veranda çatısı ve kesim listesi", "en": "Illustration: patio roof with three bays and cutting list"},
 "cfg_svg_ok": {"de": "Abstände geprüft ✓", "tr": "Aralıklar kontrol ✓", "en": "Spacing checked ✓"},
 "cfg_note": {"de": "Vereinfachte Darstellung. Im Konfigurator drehen Sie das Dach in 3D.", "tr": "Basitleştirilmiş görsel. Konfigüratörde çatıyı 3D döndürürsünüz.", "en": "Simplified illustration. In the configurator you rotate the roof in 3D."},

 "mods_h": {"de": "Module für jede Branche", "tr": "Her sektöre modül", "en": "Modules for every trade"},
 "mods_p": {"de": "Einzeln oder als Komplettpaket. Wir richten alles ein und schulen Ihr Team.", "tr": "Tek tek ya da komple paket. Her şeyi biz kurar, ekibinizi eğitiriz.", "en": "Individually or as a complete package. We set everything up and train your team."},

 "chat_eyebrow": {"de": "Fragen Sie uns", "tr": "Bize sorun", "en": "Ask us"},
 "chat_h": {"de": "Was kann akilly für Ihren Betrieb tun?", "tr": "akilly işletmeniz için ne yapabilir?", "en": "What can akilly do for your business?"},
 "chat_p": {
  "de": "Unser Assistent zeigt, was heute schon läuft, was wir für Ihre Branche anpassen können und was gerade entsteht. Antippen genügt, Sie können auch frei schreiben.",
  "tr": "Asistanımız bugün neyin çalıştığını, sektörünüz için neyi uyarlayabileceğimizi ve neyin geliştirilmekte olduğunu gösterir. Dokunmanız yeterli, serbestçe de yazabilirsiniz.",
  "en": "Our assistant shows what already works today, what we can adapt for your trade and what's being built. Just tap, or type freely."},
 "chat_groups_label": {"de": "Branchen", "tr": "Sektörler", "en": "Trades"},
 "chat_name": {"de": "akilly-Assistent", "tr": "akilly asistanı", "en": "akilly assistant"},
 "chat_sub": {"de": "Antwortet sofort, aus geprüften Angaben", "tr": "Anında, doğrulanmış bilgilerle yanıtlar", "en": "Answers instantly, from verified facts"},
 "chat_reset": {"de": "Neu starten", "tr": "Baştan", "en": "Restart"},
 "chat_disc": {
  "de": "Automatischer Assistent: Antworten kommen aus unseren geprüften Angaben, nicht aus einem frei schreibenden KI-Modell. Ihre Eingaben bleiben in Ihrem Browser und werden nicht gespeichert.",
  "tr": "Yanıtlar serbest yazan bir yapay zekâ modelinden değil, kendi doğrulanmış bilgilerimizden gelir. Yazdıklarınız tarayıcınızda kalır, kaydedilmez.",
  "en": "Answers come from our own verified information, not from a free-writing AI model. What you type stays in your browser and is not stored."},
 "chat_input_label": {"de": "Ihre Frage", "tr": "Sorunuz", "en": "Your question"},
 "chat_placeholder": {"de": "z. B. Ich habe eine Bäckerei", "tr": "ör. Fırınım var", "en": "e.g. I run a bakery"},
 "chat_send": {"de": "Senden", "tr": "Gönder", "en": "Send"},
 "fab": {"de": "Fragen?", "tr": "Sorunuz mu var?", "en": "Questions?"},

 "cust_h": {"de": "Referenzprojekte", "tr": "Referans projeler", "en": "Reference projects"},
 "cust_th1": {"de": "Projekt", "tr": "Proje", "en": "Project"},
 "cust_th2": {"de": "Branche", "tr": "Sektör", "en": "Trade"},
 "cust_th3": {"de": "Was läuft", "tr": "Neler çalışıyor", "en": "What's running"},
 "cust_th4": {"de": "Website", "tr": "Web sitesi", "en": "Website"},
 "cust_more": {
  "de": "Dazu läuft unsere Online-Reservierung mit Anzahlung, Gäste-Link und 3D-Saalplan live in einem Restaurant in Essen. Weitere Restaurant-Funktionen zeigen wir als Prototyp: <a href=\"https://app.akilly.de/demo/gastro/\">Demo mit Beispieldaten ansehen</a>",
  "tr": "Buna ek olarak kaporalı online rezervasyonumuz, misafir linki ve 3D salon planımız Essen'de bir restoranda canlı çalışıyor. Diğer restoran özelliklerini prototip olarak gösteriyoruz: <a href=\"https://app.akilly.de/demo/gastro/\">Örnek verili demoyu gör</a>",
  "en": "In addition, our online booking with deposit, guest link and 3D floor plan runs live in a restaurant in Essen. Further restaurant features are a prototype: <a href=\"https://app.akilly.de/demo/gastro/\">See the demo with sample data</a>"},

 "prin_h": {"de": "Wie wir KI einsetzen", "tr": "Yapay zekâyı nasıl kullanıyoruz", "en": "How we use AI"},
 "end_h": {"de": "Was soll akilly für Sie erledigen?", "tr": "akilly sizin için neyi halletsin?", "en": "What should akilly handle for you?"},
 "end_p": {"de": "30 Minuten Gespräch, kostenlos und unverbindlich.", "tr": "30 dakikalık görüşme, ücretsiz ve bağlayıcı değil.", "en": "A 30-minute call, free and without obligation."},
 "end_mail_subject": {"de": "Gespr%C3%A4ch%20mit%20akilly", "tr": "akilly%20ile%20g%C3%B6r%C3%BC%C5%9Fme", "en": "Call%20with%20akilly"},
 "footer_copy": {"de": "© 2026 akilly, ein Angebot der Terras Vertriebs- und Marketing GmbH · Dieselstraße 25, 46539 Dinslaken", "tr": "© 2026 akilly, Terras Vertriebs- und Marketing GmbH'nin bir hizmetidir · Dieselstraße 25, 46539 Dinslaken", "en": "© 2026 akilly, a service of Terras Vertriebs- und Marketing GmbH · Dieselstraße 25, 46539 Dinslaken, Germany"},
 "footer_privacy": {"de": "Datenschutz", "tr": "Gizlilik (Almanca)", "en": "Privacy (German)"},
}

UI = {
 "de": {"found": "{n} erkannt", "exA": "Großhandel: Dachbestellung", "exB": "Restaurant: Reservierung"},
 "tr": {"found": "{n} tanındı", "exA": "Toptan: çatı siparişi", "exB": "Restoran: rezervasyon"},
 "en": {"found": "{n} recognised", "exA": "Wholesale: roof order", "exB": "Restaurant: booking"},
}

FLOW_TABS = {
 "de": [("Eingang", "E-Mail, PDF, Excel, Foto, Sprache, Telefon"), ("Verstehen", "KI liest Text, Bild und Sprache"), ("Prüfen", "Regeln, Bestand, Kapazität"), ("Bestätigen", "Ein Fingertipp vom Team"), ("Erledigen", "Auftrag, Kasse, Zahlung, Nachricht")],
 "tr": [("Gelen", "E-posta, PDF, Excel, fotoğraf, ses, telefon"), ("Anlama", "Yapay zekâ metin, görsel ve sesi okur"), ("Kontrol", "Kurallar, stok, kapasite"), ("Onay", "Ekipten tek dokunuş"), ("Tamamlama", "Sipariş, kasa, ödeme, mesaj")],
 "en": [("Inbox", "Email, PDF, Excel, photo, voice, phone"), ("Understand", "AI reads text, images and voice"), ("Check", "Rules, stock, capacity"), ("Confirm", "One tap from the team"), ("Done", "Order, till, payment, message")],
}

def chips(*xs, cls=""):
    c = f' {cls}' if cls else ''
    return "".join(f'<span class="chip{c}">{x}</span>' for x in xs)
def ok(*xs): return chips(*xs, cls="ok")
def warn(*xs): return chips(*xs, cls="warn")
def msg(x): return f'<div class="msg">{x}</div>'

STEPS = {
 "de": [
  {"t": "Eingang: Kunden schreiben wie immer", "p": "Niemand muss eine neue App lernen. Nachrichten kommen dort an, wo sie heute schon ankommen.",
   "a": [msg("Dach 6,20 auf 3,50, drei Felder, anthrazit, VSG klar, zwei Seitenkeile. Lieferung 46539."), chips("E-Mail", "Sprachnachricht 0:14")],
   "b": [msg("Samstag sechs Personen um 19 Uhr, zwei Kinder, einer hat Geburtstag."), chips("Telefon", "Gäste-Link")]},
  {"t": "Verstehen: die KI liest mit", "p": "Text, Fotos, PDFs und Sprachaufnahmen werden in klare Felder übersetzt, in jeder Sprache.",
   "a": [chips("Breite 620 cm", "Tiefe 350 cm", "3 Felder", "RAL 7016", "VSG 8 mm", "2 Seitenkeile", "PLZ 46539")],
   "b": [chips("Samstag 19:00", "6 Personen", "2 Kinder", "Anlass Geburtstag")]},
  {"t": "Prüfen: Regeln statt Bauchgefühl", "p": "Bevor etwas zählt, prüft akilly die Regeln Ihres Betriebs.",
   "a": [ok("Pfostenabstand zulässig", "Durchgangshöhe 2,20 m") + warn("Feldbreite nahe Grenze") + ok("Lieferkosten berechnet")],
   "b": [ok("Tisch 18 frei", "2 Kinderstühle verfügbar") + warn("Gast hat 1 No-Show")]},
  {"t": "Bestätigen: ein Fingertipp vom Team", "p": "Die KI entscheidet nichts allein. Ihr Team sieht alles auf einen Blick und gibt frei.",
   "a": [chips("Händler prüft Zuschnittliste") + ok("Bestellen")], "b": [chips("Service sieht Vorschlag") + ok("Tisch 18 vergeben")]},
  {"t": "Erledigen: der Rest ist vorbereitet", "p": "Auftrag, Zahlung und Nachricht liegen fertig bereit. Was nach außen geht, schickt Ihr Team mit einem Fingertipp.",
   "a": [ok("Auftrag im Lager", "Zuschnitt-PDF", "Lieferdatum nach Anzahlung")], "b": [ok("WhatsApp-Bestätigung, ein Fingertipp", "Erinnerung vorbereitet", "Kerze fürs Dessert notiert")]}],
 "tr": [
  {"t": "Gelen: müşteriler her zamanki gibi yazar", "p": "Kimsenin yeni bir uygulama öğrenmesi gerekmez. Mesajlar bugün nereye geliyorsa oraya gelir.",
   "a": [msg("Çatı 6,20'ye 3,50, üç bölme, antrasit, VSG şeffaf, iki yan kama. Teslimat 46539."), chips("E-posta", "Sesli mesaj 0:14")],
   "b": [msg("Cumartesi saat 19'da altı kişi, iki çocuk, birinin doğum günü."), chips("Telefon", "Misafir linki")]},
  {"t": "Anlama: yapay zekâ okur", "p": "Metin, fotoğraf, PDF ve ses kayıtları her dilde net alanlara dönüştürülür.",
   "a": [chips("Genişlik 620 cm", "Derinlik 350 cm", "3 bölme", "RAL 7016", "VSG 8 mm", "2 yan kama", "PK 46539")],
   "b": [chips("Cumartesi 19:00", "6 kişi", "2 çocuk", "Doğum günü")]},
  {"t": "Kontrol: his yerine kurallar", "p": "Bir şey geçerli sayılmadan önce akilly işletmenizin kurallarını kontrol eder.",
   "a": [ok("Direk aralığı uygun", "Geçiş yüksekliği 2,20 m") + warn("Bölme genişliği sınıra yakın") + ok("Nakliye hesaplandı")],
   "b": [ok("Masa 18 boş", "2 çocuk sandalyesi var") + warn("Misafirin 1 gelmeme kaydı var")]},
  {"t": "Onay: ekipten tek dokunuş", "p": "Yapay zekâ tek başına karar vermez. Ekibiniz her şeyi bir bakışta görür ve onaylar.",
   "a": [chips("Bayi kesim listesini kontrol eder") + ok("Sipariş ver")], "b": [chips("Servis öneriyi görür") + ok("Masa 18 verildi")]},
  {"t": "Tamamlama: gerisi hazır", "p": "Sipariş, ödeme ve mesaj hazır bekler. Dışarı giden her şeyi ekibiniz tek dokunuşla gönderir.",
   "a": [ok("Sipariş depoda", "Kesim PDF'i", "Kapora sonrası teslim tarihi")], "b": [ok("WhatsApp onayı tek dokunuşla", "Hatırlatma hazır", "Tatlıya mum notu alındı")]}],
 "en": [
  {"t": "Inbox: customers write as usual", "p": "Nobody has to learn a new app. Messages arrive where they already arrive today.",
   "a": [msg("Roof 6.20 by 3.50, three bays, anthracite, clear laminated glass, two side wedges. Delivery 46539."), chips("Email", "Voice note 0:14")],
   "b": [msg("Saturday, six people at 7 pm, two kids, one has a birthday."), chips("Phone", "Guest link")]},
  {"t": "Understand: the AI reads along", "p": "Text, photos, PDFs and voice recordings become clear fields, in any language.",
   "a": [chips("Width 620 cm", "Depth 350 cm", "3 bays", "RAL 7016", "VSG 8 mm", "2 side wedges", "Postcode 46539")],
   "b": [chips("Saturday 19:00", "6 guests", "2 kids", "Birthday")]},
  {"t": "Check: rules, not gut feeling", "p": "Before anything counts, akilly checks your business rules.",
   "a": [ok("Post spacing OK", "Clearance 2.20 m") + warn("Bay width near limit") + ok("Delivery cost calculated")],
   "b": [ok("Table 18 free", "2 high chairs available") + warn("Guest has 1 no-show")]},
  {"t": "Confirm: one tap from the team", "p": "The AI decides nothing on its own. Your team sees everything at a glance and approves.",
   "a": [chips("Dealer checks cutting list") + ok("Order")], "b": [chips("Service sees suggestion") + ok("Table 18 assigned")]},
  {"t": "Done: the rest is prepared", "p": "Order, payment and message are ready. Anything that goes out, your team sends with one tap.",
   "a": [ok("Order in warehouse", "Cutting PDF", "Delivery date after deposit")], "b": [ok("WhatsApp confirmation, one tap", "Reminder prepared", "Candle for dessert noted")]}],
}

FEED = {
 "de": [["Sprachnachricht · Fachbetrieb", "Dach 6,20 auf 3,50, drei Felder, anthrazit, VSG klar", "t1", "Großhandel", ["620 × 350 cm", "RAL 7016", "VSG 8 mm", "Zuschnitt fertig"]],
  ["Telefon · Restaurant", "Samstag sechs Personen um 19 Uhr, zwei Kinder", "t2", "Gastronomie", ["Sa 19:00", "6 Pers.", "Tisch 18", "Bestätigung gesendet"]],
  ["Foto · Rechnung", "Großhändler-Rechnung, 12 Positionen", "t2", "Gastronomie", ["12 Positionen gelesen", "Rezepten zugeordnet"]],
  ["E-Mail · Händler", "Bitte Angebot Lamellendach 4 × 3 m mit LED", "t1", "Großhandel", ["400 × 300 cm", "LED", "Angebot vorbereitet"]],
  ["Google · Bewertung", "2 Sterne: 25 Minuten Wartezeit", "t3", "Gastronomie", ["Antwort entworfen", "zur Freigabe"]],
  ["Sprachnachricht · Gast", "Können wir statt 20 Uhr um 19 Uhr kommen?", "t2", "Gastronomie", ["Umbuchung 19:00", "Tisch frei", "Bestätigung gesendet"]]],
 "tr": [["Sesli mesaj · Uzman işletme", "Çatı 6,20'ye 3,50, üç bölme, antrasit, VSG şeffaf", "t1", "Toptan", ["620 × 350 cm", "RAL 7016", "VSG 8 mm", "Kesim hazır"]],
  ["Telefon · Restoran", "Cumartesi saat 19'da altı kişi, iki çocuk", "t2", "Gastronomi", ["Cmt 19:00", "6 kişi", "Masa 18", "Onay gönderildi"]],
  ["Fotoğraf · Fatura", "Toptancı faturası, 12 kalem", "t2", "Gastronomi", ["12 kalem okundu", "Tariflere eşlendi"]],
  ["E-posta · Bayi", "Lütfen LED'li 4 × 3 m lamel çatı teklifi", "t1", "Toptan", ["400 × 300 cm", "LED", "Teklif hazır"]],
  ["Google · Yorum", "2 yıldız: 25 dakika bekleme", "t3", "Gastronomi", ["Yanıt taslağı hazır", "onay bekliyor"]],
  ["Sesli mesaj · Misafir", "Saat 20 yerine 19'da gelebilir miyiz?", "t2", "Gastronomi", ["19:00'a alındı", "Masa boş", "Onay gönderildi"]]],
 "en": [["Voice note · Trade partner", "Roof 6.20 by 3.50, three bays, anthracite, clear glass", "t1", "Wholesale", ["620 × 350 cm", "RAL 7016", "VSG 8 mm", "Cut list ready"]],
  ["Phone · Restaurant", "Saturday, six people at 7 pm, two kids", "t2", "Hospitality", ["Sat 19:00", "6 guests", "Table 18", "Confirmation sent"]],
  ["Photo · Invoice", "Wholesaler invoice, 12 lines", "t2", "Hospitality", ["12 lines read", "Matched to recipes"]],
  ["Email · Dealer", "Please quote a louvred roof 4 × 3 m with LED", "t1", "Wholesale", ["400 × 300 cm", "LED", "Quote prepared"]],
  ["Google · Review", "2 stars: 25 minutes waiting", "t3", "Hospitality", ["Reply drafted", "awaiting approval"]],
  ["Voice note · Guest", "Can we come at 7 instead of 8?", "t2", "Hospitality", ["Moved to 19:00", "Table free", "Confirmation sent"]]],
}

KI_CARDS = {
 "de": [("ai_ai", "KI-Tagesbrief für den Inhaber", "Assistent", "Der Tagesbrief am Morgen", "Was heute ansteht: volle Zeiten, unbestätigte Reservierungen, Geburtstage, Verluste von gestern. Mit Vorschlag, was zu tun ist."),
  ("ai_scan", "Rechnung fotografieren", "Bilderkennung", "Rechnung fotografieren", "Lieferantenrechnung als Foto oder PDF. Die KI liest jede Position und ordnet sie den Rezepten zu."),
  ("ai_rev", "Antwort auf Google-Bewertung", "Texte", "Bewertungen beantworten", "Für jede neue Google-Bewertung liegt ein passender Antwortentwurf bereit. Freigeben mit einem Fingertipp."),
  ("ai_leak", "Wo Geld verloren geht", "Auswertung", "Wo Geld verloren geht", "Weggeworfene Ware, No-Shows, Kassendifferenzen, Personalessen: als Euro-Betrag pro Monat, nicht als Gefühl."),
  ("ai_profit", "Echter Gewinn", "Auswertung", "Der echte Gewinn", "Was am Monatsende wirklich bleibt, und was das pro Arbeitsstunde für Sie heißt."),
  ("ai_tables", "Tische und Auslastung", "Planung", "Tische und Warteliste", "Wer kommt wann, wo ist Platz, wer wartet. Mehr dazu im <a href=\"#tischplan\">3D-Tischplan</a>.")],
 "tr": [("ai_ai", "İşletme sahibi için günlük özet", "Asistan", "Sabah özeti", "Bugün neler var: yoğun saatler, onaylanmamış rezervasyonlar, doğum günleri, dünkü kayıplar. Ne yapılacağına dair öneriyle."),
  ("ai_scan", "Faturayı fotoğrafla", "Görsel tanıma", "Faturayı fotoğrafla", "Tedarikçi faturası fotoğraf ya da PDF olarak. Yapay zekâ her kalemi okur ve tariflere eşler."),
  ("ai_rev", "Google yorumuna yanıt", "Metin", "Yorumlara yanıt", "Her yeni Google yorumu için uygun bir yanıt taslağı hazır. Tek dokunuşla onaylayın."),
  ("ai_leak", "Paranın kaybolduğu yerler", "Analiz", "Para nerede kayboluyor", "Atılan ürün, gelmeyen misafir, kasa farkı, personel yemeği: his olarak değil, aylık euro tutarı olarak."),
  ("ai_profit", "Gerçek kâr", "Analiz", "Gerçek kâr", "Ay sonunda gerçekten ne kalıyor ve bu sizin için çalışma saati başına ne demek."),
  ("ai_tables", "Masalar ve doluluk", "Planlama", "Masalar ve bekleme listesi", "Kim ne zaman geliyor, nerede yer var, kim bekliyor. Ayrıntılar <a href=\"#tischplan\">3D masa planında</a>.")],
 "en": [("ai_ai", "AI morning brief for the owner", "Assistant", "The morning brief", "What's on today: busy times, unconfirmed bookings, birthdays, yesterday's losses. With a suggestion what to do."),
  ("ai_scan", "Photograph an invoice", "Image recognition", "Photograph invoices", "Supplier invoice as a photo or PDF. The AI reads every line and matches it to your recipes."),
  ("ai_rev", "Reply to a Google review", "Writing", "Reply to reviews", "Every new Google review gets a fitting draft reply. Approve with one tap."),
  ("ai_leak", "Where money gets lost", "Reports", "Where money gets lost", "Waste, no-shows, till differences, staff meals: as a euro amount per month, not a feeling."),
  ("ai_profit", "Real profit", "Reports", "The real profit", "What's really left at the end of the month, and what that means per hour worked."),
  ("ai_tables", "Tables and occupancy", "Planning", "Tables and waitlist", "Who's coming when, where there's room, who's waiting. More in the <a href=\"#tischplan\">3D table plan</a>.")],
}

T3_FEATS = {
 "de": [(I_CUBE, "Echtes 3D im Browser", "Drehen, von oben ansehen, zoomen. Läuft auf jedem aktuellen Handy, ohne App-Installation."),
  (I_DOTS, "Farben statt Listen", "Frei, belegt, passt nicht zur Personenzahl, Anzahlung offen oder bezahlt: sofort sichtbar."),
  (I_HAND, "Gäste wählen selbst", "Uhrzeit wählen, passende Tische leuchten auf, Wunschtisch antippen. Oder den Vorschlag übernehmen."),
  (I_PHONE, "Walk-in und Telefon", "Das Team trägt Telefonreservierungen ein und vergibt Tische direkt im Plan."),
  (I_MAP, "Bereiche einzeln", "Terrasse, Fensterreihe oder Familienbereich einzeln zeigen und saisonal schließen."),
  (I_CAM, "Ihr Raum, nachgebaut", "Aus Fotos oder einem Video erstellt die KI einen Entwurf Ihres Gastraums. Sie prüfen, korrigieren und speichern.")],
 "tr": [(I_CUBE, "Tarayıcıda gerçek 3D", "Döndürün, yukarıdan bakın, yakınlaştırın. Uygulama kurmadan her güncel telefonda çalışır."),
  (I_DOTS, "Liste yerine renkler", "Boş, dolu, kişi sayısına uymuyor, kapora bekleniyor ya da ödendi: hemen görünür."),
  (I_HAND, "Misafir kendisi seçer", "Saati seçer, uygun masalar yanar, istediği masaya dokunur. Ya da öneriyi kabul eder."),
  (I_PHONE, "Kapıdan gelen ve telefon", "Ekip telefon rezervasyonunu girer ve masayı doğrudan planda verir."),
  (I_MAP, "Bölge bölge", "Teras, cam kenarı ya da aile bölümünü ayrı gösterin, mevsime göre kapatın."),
  (I_CAM, "Sizin salonunuz", "Yapay zekâ fotoğraf ya da videodan salonunuzun taslağını çıkarır. Siz kontrol eder, düzeltir ve kaydedersiniz.")],
 "en": [(I_CUBE, "Real 3D in the browser", "Rotate, view from above, zoom. Works on any current phone, no app to install."),
  (I_DOTS, "Colours, not lists", "Free, taken, wrong size for the party, deposit open or paid: visible at once."),
  (I_HAND, "Guests choose", "Pick a time, suitable tables light up, tap the one you want. Or accept the suggestion."),
  (I_PHONE, "Walk-ins and phone", "Staff enter phone bookings and assign tables right in the plan."),
  (I_MAP, "Area by area", "Show the terrace, window row or family area on its own, and close areas by season."),
  (I_CAM, "Your room, rebuilt", "From photos or a video the AI drafts your dining room. You check, correct and save it.")],
}
T3_LEGEND = {
 "de": [("#3FB37F", "frei"), ("#9AA3B5", "belegt"), ("#E5B53A", "Anzahlung offen"), ("#E5484D", "bezahlt"), ("#5B8CFF", "gewählt")],
 "tr": [("#3FB37F", "boş"), ("#9AA3B5", "dolu"), ("#E5B53A", "kapora bekleniyor"), ("#E5484D", "ödendi"), ("#5B8CFF", "seçildi")],
 "en": [("#3FB37F", "free"), ("#9AA3B5", "taken"), ("#E5B53A", "deposit open"), ("#E5484D", "paid"), ("#5B8CFF", "selected")],
}

BK_STEPS = {
 "de": [("Foto", "Kassenbon, Rechnung oder Quittung mit dem Handy fotografieren. Auch mehrseitig oder als E-Mail-Anhang.", "Geplant"),
  ("PDF", "akilly begradigt das Bild, macht es gut lesbar und legt es als PDF ab. Die KI liest Datum, Betrag, Steuersatz und Lieferant.", "Rechnungen lesen: läuft beim Großhändler"),
  ("Steuerberatung", "Mit einem Fingertipp an Ihre Steuerberatung, gesammelt pro Monat oder sofort. Die Übergabe an DATEV läuft beim Großhändler bereits.", "DATEV-Übergabe: läuft beim Großhändler"),
  ("Buchhaltung", "Der Beleg wird als Buchung vorbereitet: Konto-Vorschlag, Steuer, bezahlt oder offen. Erst nach Freigabe gilt er.", "Bankabgleich: läuft beim Großhändler")],
 "tr": [("Fotoğraf", "Fiş, fatura ya da makbuzu telefonla çekin. Çok sayfalı ya da e-posta eki olarak da olur.", "Planlandı"),
  ("PDF", "akilly görüntüyü düzeltir, okunaklı hale getirir ve PDF olarak saklar. Yapay zekâ tarih, tutar, KDV oranı ve satıcıyı okur.", "Fatura okuma: toptancıda çalışıyor"),
  ("Mali müşavir", "Tek dokunuşla mali müşavirinize: aylık toplu ya da hemen. DATEV'e aktarım toptancıda zaten çalışıyor.", "DATEV aktarımı: toptancıda çalışıyor"),
  ("Muhasebe", "Fiş muhasebe kaydı olarak hazırlanır: hesap önerisi, vergi, ödendi ya da açık. Onaydan sonra geçerli olur.", "Banka eşleştirme: toptancıda çalışıyor")],
 "en": [("Photo", "Snap a receipt, invoice or bill with your phone. Multi-page or as an email attachment too.", "Planned"),
  ("PDF", "akilly straightens the image, makes it readable and files it as a PDF. The AI reads date, amount, VAT rate and supplier.", "Reading invoices: live at the wholesaler"),
  ("Tax adviser", "One tap sends it to your tax adviser, bundled monthly or right away. Handover to DATEV already runs at the wholesaler.", "DATEV handover: live at the wholesaler"),
  ("Bookkeeping", "The receipt is prepared as a booking: account suggestion, tax, paid or open. It only counts after approval.", "Bank matching: live at the wholesaler")],
}
BK_FACTS = {
 "de": [("E-Rechnung im Blick", "Seit 2025 müssen Unternehmen in Deutschland E-Rechnungen empfangen können, ab 2027 und 2028 schrittweise auch ausstellen. Wir planen, XRechnung und ZUGFeRD direkt zu lesen. <a href=\"https://www.dihk.de/de/serviceportal/fuer-gewerbetreibende-unternehmer/recht-regeln-und-sicherheit/e-rechnung-2027-endet-fuer-groessere-betriebe-die-allgemeine-uebergangsfrist--194590\" target=\"_blank\" rel=\"noopener\">Quelle: DIHK</a>"),
  ("Mensch entscheidet", "Die KI schlägt vor. Gebucht und gesendet wird erst, wenn Sie oder Ihre Steuerberatung freigeben."),
  ("Für jede Branche", "Ob Kiosk, Friseur, Handwerk oder Restaurant: Belege sind überall gleich. Die Oberfläche öffnet sich in der Sprache Ihres Handys.")],
 "tr": [("E-fatura hazırlığı", "Almanya'da şirketler 2025'ten beri e-fatura alabilmek zorunda; 2027 ve 2028'den itibaren adım adım düzenlemek de zorunlu olacak. XRechnung ve ZUGFeRD'yi doğrudan okumayı planlıyoruz. <a href=\"https://www.dihk.de/de/serviceportal/fuer-gewerbetreibende-unternehmer/recht-regeln-und-sicherheit/e-rechnung-2027-endet-fuer-groessere-betriebe-die-allgemeine-uebergangsfrist--194590\" target=\"_blank\" rel=\"noopener\">Kaynak: DIHK (Almanca)</a>"),
  ("Karar insanda", "Yapay zekâ önerir. Siz ya da mali müşaviriniz onaylamadan hiçbir şey kaydedilmez ve gönderilmez."),
  ("Her sektör için", "Büfe, kuaför, zanaat ya da restoran: fişler her yerde aynı. Arayüz telefonunuzun dilinde açılır.")],
 "en": [("E-invoicing in view", "Since 2025 businesses in Germany must be able to receive e-invoices, and from 2027 and 2028 issue them step by step. We plan to read XRechnung and ZUGFeRD directly. <a href=\"https://www.dihk.de/de/serviceportal/fuer-gewerbetreibende-unternehmer/recht-regeln-und-sicherheit/e-rechnung-2027-endet-fuer-groessere-betriebe-die-allgemeine-uebergangsfrist--194590\" target=\"_blank\" rel=\"noopener\">Source: DIHK (German)</a>"),
  ("People decide", "The AI suggests. Nothing is booked or sent until you or your tax adviser approve."),
  ("For every trade", "Kiosk, hairdresser, trade or restaurant: receipts are the same everywhere. The app opens in your phone's language.")],
}

CFG_LIST = {
 "de": ["3D-Planung mit Sonderformen wie Trapez, Erker und L-Form, mit Seitenwänden, Schiebewänden, Markisen und LED", "Automatische Prüfung von Feldbreiten, Pfostenabständen und Durchgangshöhe", "Maßskizze, Material- und Zuschnittliste mit Artikelnummern als PDF", "Bestellung aus Text, PDF, Excel, Bild oder Sprache, auch auf Türkisch, Polnisch und Russisch", "Händlerportal auf Deutsch, Türkisch und Englisch, mit Händler-Chat, Angebots-PDF und AR-Ansicht", "Produktions- und Lager-App mit QR-Arbeitskarte, Anbindung an das ERP (JTL)"],
 "tr": ["Trapez, cumba ve L gibi özel formlarla 3D planlama; yan duvar, sürgülü cam, tente ve LED ile", "Bölme genişliği, direk aralığı ve geçiş yüksekliğinin otomatik kontrolü", "Ölçü çizimi, malzeme ve kesim listesi, ürün numaralarıyla PDF", "Metin, PDF, Excel, resim ya da sesten sipariş; Türkçe, Lehçe ve Rusça da", "Almanca, Türkçe ve İngilizce bayi portalı; bayi sohbeti, teklif PDF'i ve AR görünümü", "QR iş kartlı üretim ve depo uygulaması, ERP (JTL) bağlantısı"],
 "en": ["3D planning with special shapes like trapezoid, bay and L-shape, with side walls, sliding walls, awnings and LED", "Automatic checks of bay widths, post spacing and clearance height", "Dimensioned sketch, material and cutting list with item numbers as PDF", "Orders from text, PDF, Excel, image or voice, also in Turkish, Polish and Russian", "Dealer portal in German, Turkish and English, with dealer chat, quote PDF and AR view", "Production and warehouse app with QR job cards, connected to the ERP (JTL)"],
}
CFG_CUT = {
 "de": ("Teil", "Länge", "Stk.", [("Rinne, anthrazit", "6200 mm", "1"), ("Sparren", "3500 mm", "4"), ("Pfosten", "2500 mm", "4"), ("VSG 8 mm klar", "2040 × 3450", "3"), ("Seitenkeil", "3500 mm", "2")]),
 "tr": ("Parça", "Uzunluk", "Adet", [("Oluk, antrasit", "6200 mm", "1"), ("Kiriş", "3500 mm", "4"), ("Direk", "2500 mm", "4"), ("VSG 8 mm şeffaf", "2040 × 3450", "3"), ("Yan kama", "3500 mm", "2")]),
 "en": ("Part", "Length", "Qty", [("Gutter, anthracite", "6200 mm", "1"), ("Rafter", "3500 mm", "4"), ("Post", "2500 mm", "4"), ("VSG 8 mm clear", "2040 × 3450", "3"), ("Side wedge", "3500 mm", "2")]),
}

# Module: (Titel, Text, Status-Typ live/dev, Status-Text, extra)
SEASON = {
 "de": '<p class="season" data-until="2027-03-10">🌙 Saisonmodul bis Ramadan-Ende: Iftar-Reservierung mit Anzahlung. <a href="https://app.akilly.de/demo/">Ansehen</a></p>',
 "tr": '<p class="season" data-until="2027-03-10">🌙 Ramazan sonuna kadar sezon modülü: kaporalı iftar rezervasyonu. <a href="https://app.akilly.de/demo/">Gör</a></p>',
 "en": '<p class="season" data-until="2027-03-10">🌙 Seasonal module until the end of Ramadan: iftar booking with deposit. <a href="https://app.akilly.de/demo/">View</a></p>',
}
MODS = {
 "de": [("Restaurant-Software", "Live: Online-Reservierung mit Anzahlung, Gäste-Link und 3D-Saalplan. Als Prototyp: Warteliste, Gästekartei, Anbindung an Ihre TSE-Kasse und Gewinnauswertung.", "live", "Reservierung live in Essen, Rest Prototyp", True),
  ("Großhandel und Handwerk", "3D-Konfigurator, Prüfregeln, Material- und Zuschnittliste, Händlerportal und KI-Bestellannahme.", "live", "Im Einsatz bei Terrasmarkt", False),
  ("Websites", "Anfrage mit Foto-Upload, WhatsApp, Rechner und Galerie, verbunden mit Ihren Abläufen.", "live", "Im Einsatz bei Premlux", False),
  ("CRM", "Kundenhistorie auf einem Bildschirm, Erinnerungen nach Bestellrhythmus, Angebots-Board und KI-Assistent. <a href=\"#jtl\">Mehr zum CRM</a>", "live", "Im Einsatz bei Terrasmarkt", False),
  ("Buchhaltung für alle", "Beleg fotografieren, PDF an die Steuerberatung, Buchung vorbereitet. <a href=\"#buchhaltung\">Mehr erfahren</a>", "dev", "In Entwicklung, Pilotbetriebe gesucht", False),
  ("Kiosk und Einzelhandel", "Warenwirtschaft am Handy, Anbindung an Ihre Kasse, Nachbestellung aus Regalfoto und Verkaufszahlen.", "dev", "In Entwicklung, Pilotbetriebe gesucht", False),
  ("Friseur und Barbershop", "Online-Termine, Kundenkarte, Erinnerungen gegen leere Stühle.", "dev", "In Entwicklung, Pilotbetriebe gesucht", False)],
 "tr": [("Restoran yazılımı", "Canlı: kaporalı online rezervasyon, misafir linki ve 3D salon planı. Prototip: bekleme listesi, misafir kartı, TSE'li kasanıza bağlantı ve kâr analizi.", "live", "Rezervasyon Essen'de canlı, gerisi prototip", True),
  ("Toptan ve zanaat", "3D konfigüratör, kontrol kuralları, malzeme ve kesim listesi, bayi portalı ve yapay zekâyla sipariş alma.", "live", "Terrasmarkt'ta kullanılıyor", False),
  ("Web siteleri", "Fotoğraf yüklemeli talep, WhatsApp, hesaplayıcı ve galeri; iş akışlarınıza bağlı.", "live", "Premlux'ta kullanılıyor", False),
  ("CRM", "Müşterinin tüm geçmişi tek ekranda, sipariş ritmine göre hatırlatma, teklif panosu ve yapay zekâ asistanı. <a href=\"#jtl\">CRM ayrıntıları</a>", "live", "Terrasmarkt'ta kullanılıyor", False),
  ("Herkes için muhasebe", "Fişi fotoğrafla, PDF mali müşavire, kayıt hazır. <a href=\"#buchhaltung\">Ayrıntılar</a>", "dev", "Geliştiriliyor, pilot işletme aranıyor", False),
  ("Büfe ve perakende", "Telefonda stok yönetimi, kasanıza bağlantı, raf fotoğrafı ve satışlardan yeniden sipariş.", "dev", "Geliştiriliyor, pilot işletme aranıyor", False),
  ("Kuaför ve berber", "Online randevu, müşteri kartı, boş koltuklara karşı hatırlatmalar.", "dev", "Geliştiriliyor, pilot işletme aranıyor", False)],
 "en": [("Restaurant software", "Live: online booking with deposit, guest link and 3D floor plan. Prototype: waitlist, guest file, connection to your TSE till and profit reports.", "live", "Booking live in Essen, rest prototype", True),
  ("Wholesale and trades", "3D configurator, check rules, material and cutting lists, dealer portal and AI order intake.", "live", "In use at Terrasmarkt", False),
  ("Websites", "Enquiries with photo upload, WhatsApp, calculators and galleries, connected to your workflows.", "live", "In use at Premlux", False),
  ("CRM", "Full customer history on one screen, reminders by order rhythm, quote board and AI assistant. <a href=\"#jtl\">More about CRM</a>", "live", "In use at Terrasmarkt", False),
  ("Bookkeeping for everyone", "Snap the receipt, PDF to your tax adviser, booking prepared. <a href=\"#buchhaltung\">Learn more</a>", "dev", "In development, pilots wanted", False),
  ("Kiosk and retail", "Stock on your phone, connection to your till, reordering from a shelf photo and sales figures.", "dev", "In development, pilots wanted", False),
  ("Hairdresser and barber", "Online appointments, customer card, reminders against empty chairs.", "dev", "In development, pilots wanted", False)],
}
MOD_OWN = {
 "de": ("Ihr Ablauf", "Etwas, das in Ihrem Betrieb jeden Tag von Hand läuft? Wir bauen das passende Modul.", "Anfragen"),
 "tr": ("Sizin iş akışınız", "İşletmenizde her gün elle yapılan bir iş mi var? Uygun modülü biz geliştiririz.", "Talep et"),
 "en": ("Your workflow", "Something in your business that's done by hand every day? We'll build the right module.", "Enquire"),
}

CUST = {
 "de": [("Terrasmarkt", "Großhandel, Dinslaken", "Händlerportal, 3D-Konfigurator, KI-Bestellannahme aus Text, PDF, Excel und Sprache, Produktions- und Lager-App, ERP-Anbindung an JTL, Belegvorbereitung für die Buchhaltung. Mehr als 60 Fachhändler arbeiten damit. Die Erfassung einer Bestellung sank dort von 10–20 auf 1–2 Minuten, und dank Chat und Konfigurator rufen die Händler seltener an.", "https://www.terrasmarkt.de/", "Ansehen"),
  ("Premlux", "Überdachungen, NRW", "Website mit Foto-Anfrage, WhatsApp, Projektgalerie und Schneelastzonen-Rechner.", "https://www.premlux.de/", "Ansehen")],
 "tr": [("Terrasmarkt", "Toptan, Dinslaken", "Bayi portalı, 3D konfigüratör, metin, PDF, Excel ve sesten yapay zekâyla sipariş, üretim ve depo uygulaması, JTL bağlantısı, muhasebe için belge hazırlığı. 60'tan fazla bayi bununla çalışıyor. Orada bir siparişin girişi 10–20 dakikadan 1–2 dakikaya indi; sohbet ve konfigüratör sayesinde bayiler daha az arıyor.", "https://www.terrasmarkt.de/", "Gör"),
  ("Premlux", "Çatı sistemleri, NRW", "Fotoğraflı talep, WhatsApp, proje galerisi ve kar yükü bölgesi hesaplayıcılı web sitesi.", "https://www.premlux.de/", "Gör")],
 "en": [("Terrasmarkt", "Wholesale, Dinslaken", "Dealer portal, 3D configurator, AI order intake from text, PDF, Excel and voice, production and warehouse app, JTL connection, document preparation for bookkeeping. More than 60 specialist dealers work with it. Entering an order there dropped from 10–20 minutes to 1–2, and thanks to chat and configurator, dealers call less often.", "https://www.terrasmarkt.de/", "View"),
  ("Premlux", "Patio roofs, NRW", "Website with photo enquiry, WhatsApp, project gallery and snow-load zone calculator.", "https://www.premlux.de/", "View")],
}

PRIN = {
 "de": [("Ergänzt statt ersetzt", "akilly ist kein ERP. Es macht aus Nachrichten, Fotos und Sprache freigabefertige Arbeit und gibt die Daten an Kasse, Bank und DATEV weiter."), ("Mensch entscheidet", "Die KI füllt aus und schlägt vor. Bestellt, gebucht und bezahlt wird erst nach Bestätigung."), ("Ohne IT-Abteilung", "Läuft im Browser auf dem Handy. Wir richten ein und schulen."), ("In Ihrer Sprache", "Die Oberfläche öffnet sich in der Sprache des Handys: Deutsch, Türkisch, Englisch und Arabisch, weitere folgen.")],
 "tr": [("Yerine geçmez, tamamlar", "akilly bir ERP değil. Mesaj, fotoğraf ve sesi onaya hazır işe çevirir, verileri kasa, banka ve DATEV'e aktarır."), ("Karar insanda", "Yapay zekâ doldurur ve önerir. Sipariş, rezervasyon ve ödeme ancak onaydan sonra yapılır."), ("BT departmanı gerekmez", "Telefonda tarayıcıda çalışır. Kurulumu ve eğitimi biz yaparız."), ("Sizin dilinizde", "Arayüz telefonun dilinde açılır: Almanca, Türkçe, İngilizce ve Arapça; diğerleri gelecek.")],
 "en": [("Adds, doesn't replace", "akilly is not an ERP. It turns messages, photos and voice into work ready to approve, and passes the data to your till, bank and DATEV."), ("People decide", "The AI fills in and suggests. Nothing is ordered, booked or paid without confirmation."), ("No IT department needed", "Runs in the browser on your phone. We set it up and train you."), ("In your language", "The app opens in your phone's language: German, Turkish, English and Arabic, more to come.")],
}

# ---------------- Assistent ----------------
# kw: Schlüsselwörter in allen drei Sprachen (klein, ohne Akzente wird ohnehin normalisiert)
BRANCHES = [
 {"id": "gastro", "kw": ["restaurant", "cafe", "café", "kafe", "lokanta", "restoran", "gastronomie", "gastronomi", "bar ", "kneipe", "bistro", "pizzeria", "reservierung", "rezervasyon", "booking", "tisch", "masa", "table"],
  "de": {"l": "Restaurant & Café", "today": ["Online-Reservierung mit Anzahlung (Karte, PayPal, Überweisung)", "Persönlicher Gäste-Link: bestätigen, Tisch wählen, stornieren", "3D-Saalplan mit Tischvergabe und Telefonreservierung", "WhatsApp-Texte, die Ihr Team mit einem Fingertipp sendet"], "adapt": ["Reservierung auch außerhalb des Ramadan"], "dev": ["Warteliste, Gästekartei, Anbindung an Ihre TSE-Kasse, Gewinnauswertung (Prototyp)", "Buchhaltung für alle"], "note": "Die Reservierung läuft live in einem Restaurant in Essen. <a href=\"https://app.akilly.de/demo/gastro/\">Demo mit Beispieldaten</a>"},
  "tr": {"l": "Restoran ve kafe", "today": ["Kaporalı online rezervasyon (kart, PayPal, havale)", "Kişisel misafir linki: onay, masa seçimi, iptal", "Masa atamalı ve telefon rezervasyonlu 3D salon planı", "Ekibin tek dokunuşla gönderdiği WhatsApp metinleri"], "adapt": ["Ramazan dışında da rezervasyon"], "dev": ["Bekleme listesi, misafir kartı, TSE'li kasanıza bağlantı, kâr analizi (prototip)", "Herkes için muhasebe"], "note": "Rezervasyon Essen'de bir restoranda canlı çalışıyor. <a href=\"https://app.akilly.de/demo/gastro/\">Örnek verili demo</a>"},
  "en": {"l": "Restaurant & café", "today": ["Online booking with deposit (card, PayPal, bank transfer)", "Personal guest link: confirm, choose a table, cancel", "3D floor plan with table assignment and phone bookings", "WhatsApp texts your team sends with one tap"], "adapt": ["Booking outside Ramadan too"], "dev": ["Waitlist, guest file, connection to your TSE till, profit reports (prototype)", "Bookkeeping for everyone"], "note": "Booking runs live in a restaurant in Essen. <a href=\"https://app.akilly.de/demo/gastro/\">Demo with sample data</a>"}},
 {"id": "imbiss", "kw": ["imbiss", "döner", "doner", "bäckerei", "baeckerei", "backerei", "bakery", "firin", "fırın", "pastane", "konditorei", "takeaway", "lieferdienst", "paket servis", "food truck"],
  "de": {"l": "Imbiss & Bäckerei", "today": ["Online-Bestellung ohne Provision, QR-Speisekarte und Website"], "adapt": ["Vorbestellung mit Anzahlung, wie bei der Reservierung"], "dev": ["Buchhaltung für alle"], "note": "Für Pizzeria, Imbiss und Lieferdienst gibt es das Paket Gastro Direkt für 99 € im Monat: Online-Bestellung ohne Provision, QR-Speisekarte, Website und Gästekarte."},
  "tr": {"l": "Büfe ve fırın", "today": ["Komisyonsuz online sipariş, QR menü ve web sitesi"], "adapt": ["Rezervasyondaki gibi kaporalı ön sipariş"], "dev": ["Herkes için muhasebe"], "note": "Pizzacı, büfe ve paket servis için aylık 99 €'luk Gastro Direkt paketi var: komisyonsuz online sipariş, QR menü, web sitesi ve misafir kartı."},
  "en": {"l": "Takeaway & bakery", "today": ["Online ordering without commission, QR menu and website"], "adapt": ["Pre-orders with deposit, like bookings"], "dev": ["Bookkeeping for everyone"], "note": "For pizzerias, takeaways and delivery there is the Gastro Direkt package at €99 a month: online ordering without commission, QR menu, website and guest file."}},
 {"id": "event", "kw": ["event", "saal", "festsaal", "hochzeit", "dugun", "düğün", "salon", "catering", "venue", "wedding", "veranstaltung", "organizasyon"],
  "de": {"l": "Eventlocation & Festsaal", "today": [], "adapt": ["3D-Saalplan mit Tischvergabe", "Reservierung mit Anzahlung", "Sitzplan für Hochzeiten und Feiern"], "dev": ["Buchhaltung für alle"], "note": ""},
  "tr": {"l": "Etkinlik ve düğün salonu", "today": [], "adapt": ["Masa atamalı 3D salon planı", "Kaporalı rezervasyon", "Düğün ve davetler için oturma planı"], "dev": ["Herkes için muhasebe"], "note": ""},
  "en": {"l": "Event venue & hall", "today": [], "adapt": ["3D floor plan with table assignment", "Booking with deposit", "Seating plans for weddings and parties"], "dev": ["Bookkeeping for everyone"], "note": ""}},
 {"id": "wholesale", "kw": ["großhandel", "grosshandel", "wholesale", "toptan", "händler", "haendler", "bayi", "dealer", "terrassendach", "überdachung", "ueberdachung", "carport", "lager", "distributor"],
  "de": {"l": "Großhandel", "today": ["3D-Konfigurator mit Prüfregeln", "Material- und Zuschnittliste als PDF", "Händlerportal", "KI-Bestellannahme aus Text, PDF, Excel, Bild, Sprache", "Produktions- und Lager-App, ERP-Anbindung", "Eingangsrechnungen lesen, an DATEV übergeben, mit der Bank abgleichen"], "adapt": ["Konfigurator für Ihre Produkte und Regeln", "Direkte Anbindung an Ihre JTL-Wawi", "CRM für Anfragen und Angebote"], "dev": ["Buchhaltung für alle"], "note": "Läuft bei Terrasmarkt. <a href=\"https://terrasmarkt.de/planen/konfigurator/\" target=\"_blank\" rel=\"noopener\">Konfigurator ansehen</a>"},
  "tr": {"l": "Toptan ticaret", "today": ["Kontrol kurallı 3D konfigüratör", "PDF malzeme ve kesim listesi", "Bayi portalı", "Metin, PDF, Excel, resim ve sesten sipariş alma", "Üretim ve depo uygulaması, ERP bağlantısı", "Gelen faturaları okuma, DATEV'e aktarma, bankayla eşleştirme"], "adapt": ["Sizin ürünlerinize ve kurallarınıza göre konfigüratör", "JTL-Wawi'nize doğrudan bağlantı", "Talepler ve teklifler için CRM"], "dev": ["Herkes için muhasebe"], "note": "Terrasmarkt'ta çalışıyor. <a href=\"https://terrasmarkt.de/planen/konfigurator/\" target=\"_blank\" rel=\"noopener\">Konfigüratörü gör</a>"},
  "en": {"l": "Wholesale", "today": ["3D configurator with check rules", "Material and cutting lists as PDF", "Dealer portal", "AI order intake from text, PDF, Excel, image, voice", "Production and warehouse app, ERP connection", "Reading incoming invoices, handing over to DATEV, matching with the bank"], "adapt": ["A configurator for your products and rules", "Direct connection to your JTL-Wawi", "CRM for enquiries and quotes"], "dev": ["Bookkeeping for everyone"], "note": "Running at Terrasmarkt. <a href=\"https://terrasmarkt.de/planen/konfigurator/\" target=\"_blank\" rel=\"noopener\">See the configurator</a>"}},
 {"id": "trade", "kw": ["handwerk", "handwerker", "montage", "fenster", "tür", "tuer", "zaun", "metallbau", "tischler", "schreiner", "fliesen", "maler", "dachdecker", "elektriker", "sanitär", "sanitaer", "zanaat", "usta", "tadilat", "insaat", "inşaat", "pencere", "kapi", "kapı", "tradesman", "craftsman", "carpenter", "builder", "plumber", "electrician"],
  "de": {"l": "Handwerk & Montage", "today": ["Website mit Foto-Anfrage und WhatsApp"], "adapt": ["Konfigurator und Angebot für Ihre Produkte, z. B. Fenster, Türen, Zäune", "Aufträge aus Sprachnachricht oder Foto vorbereiten", "Prüfregeln für Maße und Machbarkeit"], "dev": ["Buchhaltung für alle"], "note": "Die Technik dafür läuft schon im Großhandel. Für Ihr Gewerk passen wir Regeln und Produkte an."},
  "tr": {"l": "Zanaat ve montaj", "today": ["Fotoğraflı talep ve WhatsApp'lı web sitesi"], "adapt": ["Ürünleriniz için konfigüratör ve teklif, ör. pencere, kapı, çit", "Sesli mesaj ya da fotoğraftan iş hazırlama", "Ölçü ve uygulanabilirlik kuralları"], "dev": ["Herkes için muhasebe"], "note": "Bunun teknolojisi toptan ticarette zaten çalışıyor. Sizin işinize göre kuralları ve ürünleri uyarlarız."},
  "en": {"l": "Trades & installation", "today": ["Website with photo enquiry and WhatsApp"], "adapt": ["Configurator and quotes for your products, e.g. windows, doors, fences", "Prepare jobs from a voice note or photo", "Check rules for dimensions and feasibility"], "dev": ["Bookkeeping for everyone"], "note": "The technology already runs in wholesale. We adapt rules and products to your trade."}},
 {"id": "beauty", "kw": ["friseur", "barber", "barbershop", "kosmetik", "nagel", "beauty", "kuafor", "kuaför", "berber", "guzellik", "güzellik", "hairdresser", "salon de", "termin", "randevu", "appointment", "massage", "spa"],
  "de": {"l": "Friseur, Barbershop & Kosmetik", "today": ["Website mit WhatsApp und Galerie"], "adapt": [], "dev": ["Online-Termine", "Kundenkarte", "Erinnerungen gegen leere Stühle", "Buchhaltung für alle"], "note": "Dafür suchen wir Pilotbetriebe."},
  "tr": {"l": "Kuaför, berber ve güzellik", "today": ["WhatsApp'lı ve galerili web sitesi"], "adapt": [], "dev": ["Online randevu", "Müşteri kartı", "Boş koltuklara karşı hatırlatmalar", "Herkes için muhasebe"], "note": "Bunun için pilot işletmeler arıyoruz."},
  "en": {"l": "Hairdresser, barber & beauty", "today": ["Website with WhatsApp and gallery"], "adapt": [], "dev": ["Online appointments", "Customer card", "Reminders against empty chairs", "Bookkeeping for everyone"], "note": "We're looking for pilot businesses."}},
 {"id": "retail", "kw": ["kiosk", "spati", "späti", "einzelhandel", "laden", "geschäft", "geschaeft", "shop", "büfe", "bufe", "market", "bakkal", "magaza", "mağaza", "retail", "store", "tekel"],
  "de": {"l": "Kiosk & Einzelhandel", "today": ["Website mit WhatsApp"], "adapt": [], "dev": ["Warenwirtschaft am Handy", "Anbindung an Ihre Kasse", "Nachbestellung aus Regalfoto", "Buchhaltung für alle"], "note": "Dafür suchen wir Pilotbetriebe."},
  "tr": {"l": "Büfe ve perakende", "today": ["WhatsApp'lı web sitesi"], "adapt": [], "dev": ["Telefonda stok yönetimi", "Kasanıza bağlantı", "Raf fotoğrafından yeniden sipariş", "Herkes için muhasebe"], "note": "Bunun için pilot işletmeler arıyoruz."},
  "en": {"l": "Kiosk & retail", "today": ["Website with WhatsApp"], "adapt": [], "dev": ["Stock management on your phone", "Connection to your till", "Reordering from a shelf photo", "Bookkeeping for everyone"], "note": "We're looking for pilot businesses."}},
 {"id": "service", "kw": ["dienstleist", "reinigung", "hausmeister", "büro", "buero", "agentur", "umzug", "temizlik", "nakliyat", "ofis", "ajans", "cleaning", "office", "agency", "removal"],
  "de": {"l": "Dienstleister & Büro", "today": ["Website mit Anfrage, Foto-Upload und WhatsApp"], "adapt": ["Anfragen aus Nachrichten automatisch erfassen und vorbereiten"], "dev": ["Buchhaltung für alle"], "note": ""},
  "tr": {"l": "Hizmet ve ofis", "today": ["Talep formlu, fotoğraf yüklemeli ve WhatsApp'lı web sitesi"], "adapt": ["Mesajlardaki talepleri otomatik kaydetme ve hazırlama"], "dev": ["Herkes için muhasebe"], "note": ""},
  "en": {"l": "Services & office", "today": ["Website with enquiry form, photo upload and WhatsApp"], "adapt": ["Capture and prepare enquiries from messages automatically"], "dev": ["Bookkeeping for everyone"], "note": ""}},
 {"id": "other", "kw": ["werkstatt", "kfz", "auto", "praxis", "arzt", "hotel", "pension", "oto", "tamirci", "doktor", "otel", "garage", "doctor", "clinic"],
  "de": {"l": "Andere Branche", "today": ["Website mit Anfrage und WhatsApp"], "adapt": ["Ein eigenes Modul für Ihren täglichen Ablauf"], "dev": ["Buchhaltung für alle"], "note": "Für Ihre Branche gibt es noch kein fertiges Modul. Schreiben Sie uns, was bei Ihnen jeden Tag von Hand läuft: <a href=\"mailto:info@akilly.de\">info@akilly.de</a>"},
  "tr": {"l": "Başka sektör", "today": ["Talep formlu ve WhatsApp'lı web sitesi"], "adapt": ["Günlük iş akışınıza özel bir modül"], "dev": ["Herkes için muhasebe"], "note": "Sektörünüz için henüz hazır bir modül yok. İşletmenizde her gün elle yapılan işi bize yazın: <a href=\"mailto:info@akilly.de\">info@akilly.de</a>"},
  "en": {"l": "Other trade", "today": ["Website with enquiry and WhatsApp"], "adapt": ["A custom module for your daily workflow"], "dev": ["Bookkeeping for everyone"], "note": "There's no ready-made module for your trade yet. Tell us what's done by hand every day: <a href=\"mailto:info@akilly.de\">info@akilly.de</a>"}},
]

def ul(xs): return "<ul>" + "".join(f"<li>{x}</li>" for x in xs) + "</ul>"

CHAT = {
 "de": {
  "hello": "<p>Hallo, ich bin der automatische Assistent von akilly: kein Mensch und kein frei schreibendes KI-Modell. Ich antworte nur mit geprüften Angaben. Womit fangen wir an?</p>",
  "back": "← Zurück",
  "lbl": {"today": "Heute nutzbar", "adapt": "Für Sie anpassbar", "dev": "In Entwicklung"},
  "start": [{"id": "today", "l": "Was kann akilly heute?"}, {"id": "branches", "l": "Was gibt es für meine Branche?"}, {"id": "dev", "l": "Was ist in Entwicklung?"}, {"id": "contact", "l": "Gespräch vereinbaren"}],
  "after": [{"id": "branches", "l": "Andere Branche"}, {"id": "home", "l": "Übersicht"}, {"id": "contact", "l": "Gespräch vereinbaren"}],
  "a": {
   "home": "<p>Was möchten Sie wissen?</p>",
   "today": "<p>Das läuft heute im echten Betrieb:</p>" + ul(["<b>Großhandel (Terrasmarkt):</b> Händlerportal, 3D-Konfigurator, Bestellung aus Text, PDF, Excel und Sprache, Produktions- und Lager-App, Belegvorbereitung für die Buchhaltung, Anbindung an JTL", "<b>Websites</b> mit Foto-Anfrage, WhatsApp und Rechnern (Premlux)", "<b>Restaurants:</b> Online-Reservierung mit Anzahlung, Gäste-Link und 3D-Saalplan, live in einem Restaurant in Essen", "<b>KI:</b> Nachrichten, Fotos und Sprachnachrichten verstehen; Saalplan-Entwurf aus Fotos oder Video"]),
   "dev": "<p>Daran arbeiten wir gerade, ehrlich als <b>in Entwicklung</b>:</p>" + ul(["<b>Buchhaltung für alle:</b> Beleg-Foto → PDF → Steuerberatung → Buchung. <a href=\"#buchhaltung\">Mehr</a>", "<b>Restaurant-Prototyp:</b> Warteliste, Gästekartei, Anbindung an Ihre TSE-Kasse, Gewinnauswertung (<a href=\"https://app.akilly.de/demo/gastro/\">Demo</a>)", "<b>Kiosk und Einzelhandel:</b> Warenwirtschaft, Kassenanbindung, Nachbestellung aus Regalfoto", "<b>Friseur und Barbershop:</b> Online-Termine, Kundenkarte, Erinnerungen"]) + "<p>Wir nennen kein Datum und suchen Pilotbetriebe.</p>",
   "branches": "<p>In welcher Branche sind Sie? Tippen Sie oder schreiben Sie es einfach.</p>",
   "contact": "<p>Gern! 30 Minuten, kostenlos und unverbindlich:</p>" + ul(["<a href=\"mailto:info@akilly.de?subject=Gespr%C3%A4ch%20mit%20akilly\">info@akilly.de</a>", "<a href=\"tel:+4920644571335\">02064 4571335</a>"]),
   "fallback": "<p>Dazu habe ich keine geprüfte Antwort. Schreiben Sie uns kurz an <a href=\"mailto:info@akilly.de\">info@akilly.de</a>, oder wählen Sie ein Thema:</p>",
  }},
 "tr": {
  "hello": "<p>Merhaba, ben akilly'nin otomatik asistanıyım: insan değilim, serbest yazan bir yapay zekâ modeli de değilim. Yalnızca doğrulanmış bilgilerle yanıt veririm. Nereden başlayalım?</p>",
  "back": "← Geri",
  "lbl": {"today": "Bugün kullanılabilir", "adapt": "Size göre uyarlanabilir", "dev": "Geliştiriliyor"},
  "start": [{"id": "today", "l": "akilly bugün ne yapabiliyor?"}, {"id": "branches", "l": "Sektörüm için ne var?"}, {"id": "dev", "l": "Neler geliştiriliyor?"}, {"id": "contact", "l": "Görüşme ayarla"}],
  "after": [{"id": "branches", "l": "Başka sektör"}, {"id": "home", "l": "Genel bakış"}, {"id": "contact", "l": "Görüşme ayarla"}],
  "a": {
   "home": "<p>Ne öğrenmek istersiniz?</p>",
   "today": "<p>Bugün gerçek işletmelerde çalışanlar:</p>" + ul(["<b>Toptan (Terrasmarkt):</b> bayi portalı, 3D konfigüratör, metin, PDF, Excel ve sesten sipariş, üretim ve depo uygulaması, muhasebe için belge hazırlığı, JTL bağlantısı", "Fotoğraflı talep, WhatsApp ve hesaplayıcılı <b>web siteleri</b> (Premlux)", "<b>Restoranlar:</b> kaporalı online rezervasyon, misafir linki ve 3D salon planı, Essen'de bir restoranda canlı", "<b>Yapay zekâ:</b> mesaj, fotoğraf ve sesli mesajları anlama; fotoğraf ya da videodan salon planı taslağı"]),
   "dev": "<p>Şu anda üzerinde çalıştıklarımız, dürüstçe <b>geliştiriliyor</b>:</p>" + ul(["<b>Herkes için muhasebe:</b> fiş fotoğrafı → PDF → mali müşavir → kayıt. <a href=\"#buchhaltung\">Ayrıntı</a>", "<b>Restoran prototipi:</b> bekleme listesi, misafir kartı, TSE'li kasanıza bağlantı, kâr analizi (<a href=\"https://app.akilly.de/demo/gastro/\">demo</a>)", "<b>Büfe ve perakende:</b> stok, kasa bağlantısı, raf fotoğrafından sipariş", "<b>Kuaför ve berber:</b> online randevu, müşteri kartı, hatırlatmalar"]) + "<p>Tarih vermiyoruz; pilot işletmeler arıyoruz.</p>",
   "branches": "<p>Hangi sektördesiniz? Dokunun ya da yazın.</p>",
   "contact": "<p>Memnuniyetle! 30 dakika, ücretsiz ve bağlayıcı değil:</p>" + ul(["<a href=\"mailto:info@akilly.de?subject=akilly%20ile%20g%C3%B6r%C3%BC%C5%9Fme\">info@akilly.de</a>", "<a href=\"tel:+4920644571335\">+49 2064 4571335</a>"]),
   "fallback": "<p>Bununla ilgili doğrulanmış bir yanıtım yok. Kısaca <a href=\"mailto:info@akilly.de\">info@akilly.de</a> adresine yazın ya da bir konu seçin:</p>",
  }},
 "en": {
  "hello": "<p>Hi, I'm akilly's automated assistant: not a person and not a free-writing AI model. I only answer with verified information. Where shall we start?</p>",
  "back": "← Back",
  "lbl": {"today": "Available today", "adapt": "Can be adapted for you", "dev": "In development"},
  "start": [{"id": "today", "l": "What can akilly do today?"}, {"id": "branches", "l": "What's there for my trade?"}, {"id": "dev", "l": "What's in development?"}, {"id": "contact", "l": "Book a call"}],
  "after": [{"id": "branches", "l": "Another trade"}, {"id": "home", "l": "Overview"}, {"id": "contact", "l": "Book a call"}],
  "a": {
   "home": "<p>What would you like to know?</p>",
   "today": "<p>Running in real businesses today:</p>" + ul(["<b>Wholesale (Terrasmarkt):</b> dealer portal, 3D configurator, orders from text, PDF, Excel and voice, production and warehouse app, document preparation for bookkeeping, JTL connection", "<b>Websites</b> with photo enquiries, WhatsApp and calculators (Premlux)", "<b>Restaurants:</b> online booking with deposit, guest link and 3D floor plan, live in a restaurant in Essen", "<b>AI:</b> understanding messages, photos and voice notes; floor plan drafts from photos or video"]),
   "dev": "<p>What we're working on now, honestly labelled <b>in development</b>:</p>" + ul(["<b>Bookkeeping for everyone:</b> receipt photo → PDF → tax adviser → booking. <a href=\"#buchhaltung\">More</a>", "<b>Restaurant prototype:</b> waitlist, guest file, connection to your TSE till, profit reports (<a href=\"https://app.akilly.de/demo/gastro/\">demo</a>)", "<b>Kiosk and retail:</b> stock, till connection, reordering from a shelf photo", "<b>Hairdresser and barber:</b> online appointments, customer card, reminders"]) + "<p>We don't give dates, and we're looking for pilot businesses.</p>",
   "branches": "<p>What's your trade? Tap or just type it.</p>",
   "contact": "<p>Happy to! 30 minutes, free and without obligation:</p>" + ul(["<a href=\"mailto:info@akilly.de?subject=Call%20with%20akilly\">info@akilly.de</a>", "<a href=\"tel:+4920644571335\">+49 2064 4571335</a>"]),
   "fallback": "<p>I don't have a verified answer for that. Drop us a line at <a href=\"mailto:info@akilly.de\">info@akilly.de</a>, or pick a topic:</p>",
  }},
}

# Freitext-Themen: kw in allen Sprachen; id = vorhandene Antwort, sonst a je Sprache
TOPICS = [
 {"kw": ["3d", "tischplan", "saalplan", "masa plan", "salon plan", "floor plan", "table plan"],
  "de": "<p>Der <b>3D-Tischplan</b> zeigt Ihren Gastraum im Browser: drehen, zoomen, freie Tische leuchten auf. Gäste wählen selbst, das Team vergibt Walk-ins und Telefonreservierungen direkt im Plan. <a href=\"#tischplan\">Mehr</a> · <a href=\"https://app.akilly.de/demo/gastro/\">Demo</a></p>",
  "tr": "<p><b>3D masa planı</b> salonunuzu tarayıcıda gösterir: döndürün, yakınlaştırın, boş masalar yanar. Misafir kendisi seçer, ekip kapıdan gelen ve telefonla arayan misafirlere masayı doğrudan planda verir. <a href=\"#tischplan\">Ayrıntı</a> · <a href=\"https://app.akilly.de/demo/gastro/\">Demo</a></p>",
  "en": "<p>The <b>3D table plan</b> shows your dining room in the browser: rotate, zoom, free tables light up. Guests choose themselves, staff assign walk-ins and phone bookings right in the plan. <a href=\"#tischplan\">More</a> · <a href=\"https://app.akilly.de/demo/gastro/\">Demo</a></p>"},
 {"kw": ["buchhaltung", "beleg", "steuerberat", "quittung", "kassenbon", "rechnung", "datev", "muhasebe", "fiş", "fis ", "fatura", "mali müşavir", "mali musavir", "vergi", "bookkeeping", "accounting", "receipt", "invoice", "tax"],
  "de": "<p><b>Buchhaltung für alle</b> ist <b>in Entwicklung</b>: Beleg fotografieren, akilly macht ein PDF, schickt es an Ihre Steuerberatung und bereitet die Buchung vor. akilly ersetzt keine Steuerberatung. <a href=\"#buchhaltung\">Mehr</a></p>",
  "tr": "<p><b>Herkes için muhasebe</b> <b>geliştiriliyor</b>: fişi fotoğraflayın, akilly PDF yapar, mali müşavirinize gönderir ve kaydı hazırlar. akilly mali müşavirin yerini tutmaz. <a href=\"#buchhaltung\">Ayrıntı</a></p>",
  "en": "<p><b>Bookkeeping for everyone</b> is <b>in development</b>: snap a receipt, akilly makes a PDF, sends it to your tax adviser and prepares the booking. akilly does not replace a tax adviser. <a href=\"#buchhaltung\">More</a></p>"},
 {"kw": ["preis", "kosten", "kostet", "teuer", "fiyat", "ücret", "ucret", "kaç para", "kac para", "price", "cost", "how much"],
  "de": "<p>Was akilly kostet, hängt davon ab, welche Abläufe wir für Sie umsetzen. Das besprechen wir im persönlichen Gespräch und Sie bekommen ein klares Angebot. <a href=\"mailto:info@akilly.de?subject=Angebot\">Angebot anfragen</a></p>",
  "tr": "<p>akilly'nin fiyatı, sizin için hangi iş akışlarını kuracağımıza bağlı. Bunu görüşmede konuşuruz, size net bir teklif veririz. <a href=\"mailto:info@akilly.de?subject=Teklif\">Teklif iste</a></p>",
  "en": "<p>What akilly costs depends on which workflows we set up for you. We discuss it in a call and you get a clear quote. <a href=\"mailto:info@akilly.de?subject=Quote\">Request a quote</a></p>"},
 {"kw": ["erp", "datev", "bank", "ersetzt", "ersetzen", "warenwirtschaft", "yerine", "muhasebe programı", "replace", "integration", "schnittstelle", "entegrasyon"],
  "de": "<p>akilly ist bewusst <b>kein ERP</b>, das alles ersetzt. Seine Stärke: verstreute Anfragen aus Nachrichten, Fotos und Sprache in Arbeit verwandeln, die Ihr Team mit einem Fingertipp freigibt. Die Daten gibt akilly an Ihre vorhandene Kasse, Bank und DATEV weiter.</p>",
  "tr": "<p>akilly bilerek her şeyin yerine geçen bir <b>ERP değil</b>. Gücü, mesaj, fotoğraf ve sesten gelen dağınık talebi ekibinizin tek dokunuşla onaylayacağı işe çevirmek. Verileri mevcut kasanıza, bankanıza ve DATEV'e aktarır.</p>",
  "en": "<p>akilly is deliberately <b>not an ERP</b> that replaces everything. Its strength: turning scattered requests from messages, photos and voice into work your team approves with one tap. It passes the data on to your existing till, bank and DATEV.</p>"},
 {"kw": ["datenschutz", "dsgvo", "gdpr", "daten", "server", "sicher", "gizlilik", "veri", "güvenli", "guvenli", "privacy", "data", "secure"],
  "de": "<p>Server in der EU, <a href=\"/avv.html\">Vertrag zur Auftragsverarbeitung</a> nach DSGVO. Die KI schlägt vor, entschieden wird von Menschen; nur der KI-Chat für Gäste antwortet selbst. KI-Dienste verarbeiten Inhalte auch in den USA. <a href=\"/datenschutz.html\">Datenschutz</a></p>",
  "tr": "<p>Sunucular AB'de, GDPR'a (DSGVO) uygun <a href=\"/avv.html\">veri işleme sözleşmesi</a> (Almanca). Yapay zekâ önerir, kararı insanlar verir; yalnızca misafirler için yapay zekâ sohbeti kendisi yanıtlar. Yapay zekâ hizmetleri içerikleri ABD'de de işler. <a href=\"/datenschutz.html\">Gizlilik (Almanca)</a></p>",
  "en": "<p>Servers in the EU, <a href=\"/avv.html\">data processing agreement</a> under GDPR (German). The AI suggests, people decide; only the AI chat for guests answers by itself. AI services also process content in the USA. <a href=\"/datenschutz.html\">Privacy (German)</a></p>"},
 {"kw": ["sprache", "türkisch", "tuerkisch", "englisch", "dil", "türkçe", "turkce", "ingilizce", "language", "turkish", "english", "polnisch", "russisch"],
  "de": "<p>Die Oberfläche öffnet sich in der Sprache des Handys: Deutsch, Türkisch, Englisch und Arabisch. Diese Website gibt es zusätzlich auf Italienisch, Griechisch, Polnisch, Rumänisch, Russisch und Ukrainisch (mit KI übersetzt). Nachrichten und Sprachnachrichten versteht die KI in vielen Sprachen.</p>",
  "tr": "<p>Arayüz telefonun dilinde açılır: Almanca, Türkçe, İngilizce ve Arapça. Bu site ayrıca İtalyanca, Yunanca, Lehçe, Rumence, Rusça ve Ukraynaca olarak da var (yapay zekâ ile çevrildi). Yapay zekâ mesajları ve sesli mesajları birçok dilde anlar.</p>",
  "en": "<p>The app opens in your phone's language: German, Turkish, English and Arabic. This website is also available in Italian, Greek, Polish, Romanian, Russian and Ukrainian (translated with AI). The AI understands messages and voice notes in many languages.</p>"},
 {"kw": ["whatsapp", "sprachnachricht", "sesli mesaj", "voice", "telefon", "e-mail", "email", "eposta", "e-posta"],
  "de": "<p>Kunden schreiben wie immer: als Text, PDF, Excel, Foto oder Sprachnachricht. Fertige WhatsApp-Texte sendet Ihr Team mit einem Fingertipp. akilly liest mit, macht daraus klare Felder, und Ihr Team bestätigt und antwortet mit einem Fingertipp. <a href=\"#ablauf\">So funktioniert es</a></p>",
  "tr": "<p>Müşteriler her zamanki gibi yazar: metin, PDF, Excel, fotoğraf ya da sesli mesaj. Hazır WhatsApp metinlerini ekibiniz tek dokunuşla gönderir. akilly okur, net alanlara çevirir, ekibiniz tek dokunuşla onaylar. <a href=\"#ablauf\">Nasıl çalışır</a></p>",
  "en": "<p>Customers write as usual: text, PDF, Excel, photo or voice note. Your team sends ready WhatsApp texts with one tap. akilly reads along, turns it into clear fields and your team confirms with one tap. <a href=\"#ablauf\">How it works</a></p>"},
 {"kw": ["zahlung", "bezahl", "anzahlung", "stripe", "paypal", "überweisung", "ueberweisung", "ödeme", "odeme", "kapora", "payment", "deposit", "transfer"],
  "de": "<p>Zahlungen per Karte (Stripe), PayPal oder Überweisung gehen <b>direkt an Ihren Betrieb</b>. akilly hält kein Geld. Anzahlungen sind optional und lassen sich abschalten; in der Kasse werden sie als Anzahlung verbucht.</p>",
  "tr": "<p>Kart (Stripe), PayPal ya da havale ile ödemeler <b>doğrudan işletmenize</b> gider. akilly para tutmaz. Kapora isteğe bağlıdır, kapatılabilir; kasada Anzahlung (kapora) olarak işlenir.</p>",
  "en": "<p>Payments by card (Stripe), PayPal or bank transfer go <b>straight to your business</b>. akilly never holds money. Deposits are optional and can be switched off; the till records them as deposits.</p>"},
 {"kw": ["kasse", "tse", "kasa", "till", "pos"],
  "de": "<p>akilly verkauft keine eigene Kasse. Ziel ist die Anbindung Ihrer vorhandenen TSE-Kasse (heute als Prototyp in der Demo); Anzahlungen werden dort als Anzahlung erfasst.</p>",
  "tr": "<p>akilly kendi kasasını satmaz. Hedef, kullandığınız TSE'li kasaya bağlanmak (bugün demoda prototip); kaporalar kasada Anzahlung olarak işlenir.</p>",
  "en": "<p>akilly doesn't sell its own till. The goal is to connect your existing TSE till (a prototype in the demo today); deposits are recorded there as deposits.</p>"},
 {"kw": ["website", "webseite", "homepage", "web sitesi", "internet sitesi", "site"],
  "de": "<p>Wir bauen Websites, die mit Ihren Abläufen verbunden sind: Anfrage mit Foto-Upload, WhatsApp, Rechner und Galerie Beispiel: <a href=\"https://www.premlux.de/\" target=\"_blank\" rel=\"noopener\">Premlux</a></p>",
  "tr": "<p>İş akışlarınıza bağlı web siteleri yapıyoruz: fotoğraf yüklemeli talep, WhatsApp, hesaplayıcı ve galeri Örnek: <a href=\"https://www.premlux.de/\" target=\"_blank\" rel=\"noopener\">Premlux</a></p>",
  "en": "<p>We build websites connected to your workflows: enquiries with photo upload, WhatsApp, calculators and galleries Example: <a href=\"https://www.premlux.de/\" target=\"_blank\" rel=\"noopener\">Premlux</a></p>"},
 {"kw": ["konfigurator", "konfigüratör", "konfiguartor", "configurator"],
  "de": "<p>Der 3D-Konfigurator läuft bei Terrasmarkt: Planen in 3D, automatische Prüfung, Zuschnittliste als PDF. <a href=\"#konfigurator\">Mehr</a></p>",
  "tr": "<p>3D konfigüratör Terrasmarkt'ta çalışıyor: 3D planlama, otomatik kontrol, PDF kesim listesi. <a href=\"#konfigurator\">Ayrıntı</a></p>",
  "en": "<p>The 3D configurator runs at Terrasmarkt: plan in 3D, automatic checks, cutting list as PDF. <a href=\"#konfigurator\">More</a></p>"},
 {"kw": ["kontakt", "gespräch", "gespraech", "termin vereinbaren", "anrufen", "iletisim", "iletişim", "görüşme", "gorusme", "ara ", "contact", "call", "meeting"], "id": "contact"},
 {"kw": ["entwicklung", "geplant", "bald", "geliştir", "gelistir", "planlan", "yakında", "yakinda", "development", "planned", "soon", "roadmap"], "id": "dev"},
 {"kw": ["was kann", "funktionen", "neler yap", "ne yapabil", "özellik", "ozellik", "what can", "features"], "id": "today"},
 {"kw": ["hallo", "hi ", "hey", "merhaba", "selam", "hello", "guten tag"], "id": "home"},
]

# ---------------- Module aus der Praxis (Terrasmarkt), mit oder ohne JTL ----------------
T.update({
 "nav_jtl": {"de": "Für JTL", "tr": "JTL için", "en": "For JTL"},
 "jtl_eyebrow": {"de": "Im Einsatz beim Großhändler Terrasmarkt", "tr": "Toptancı Terrasmarkt'ta kullanılıyor", "en": "In use at the wholesaler Terrasmarkt"},
 "jtl_h": {"de": "Module aus der Praxis. Mit oder ohne JTL.", "tr": "Sahada çalışan modüller. JTL'li ya da JTL'siz.", "en": "Modules proven in practice. With or without JTL."},
 "jtl_p": {
  "de": "Was bei Terrasmarkt täglich läuft, bieten wir als acht einzelne Module an. Alle laufen dort heute mit JTL-Wawi: Nutzen Sie JTL, sind wir am schnellsten bei Ihnen. Sie bestellen, lagern und buchen weiter in JTL, akilly bereitet die Arbeit aus Nachricht, Foto und Sprache vor. Ohne JTL passen wir dieselben Module an Ihre Abläufe an. Bei Terrasmarkt sank die Erfassung einer Bestellung von 10–20 auf 1–2 Minuten.",
  "tr": "Terrasmarkt'ta her gün çalışanları sekiz ayrı modül olarak sunuyoruz. Hepsi orada bugün JTL-Wawi ile çalışıyor: JTL kullanıyorsanız en hızlı biz kurarız. Sipariş, stok ve muhasebe JTL'de kalır; akilly işi mesaj, fotoğraf ve sesten hazırlar. JTL kullanmıyorsanız aynı modülleri sizin düzeninize uyarlarız. Terrasmarkt'ta bir siparişin girişi 10–20 dakikadan 1–2 dakikaya indi.",
  "en": "What runs daily at Terrasmarkt, we offer as eight individual modules. All of them run there today with JTL-Wawi: if you use JTL, we're fastest. You keep ordering, stocking and booking in JTL; akilly prepares the work from messages, photos and voice. Without JTL we adapt the same modules to your processes. At Terrasmarkt, entering an order dropped from 10–20 minutes to 1–2."},
 "jtl_q": {"de": "Nutzen Sie JTL-Wawi?", "tr": "JTL-Wawi kullanıyor musunuz?", "en": "Do you use JTL-Wawi?"},
 "jtl_yes": {"de": "Ja, mit JTL", "tr": "Evet, JTL'li", "en": "Yes, with JTL"},
 "jtl_no": {"de": "Nein, ohne JTL", "tr": "Hayır, JTL'siz", "en": "No, without JTL"},
 "jtl_with": {"de": "Mit JTL", "tr": "JTL ile", "en": "With JTL"},
 "jtl_without": {"de": "Ohne JTL", "tr": "JTL olmadan", "en": "Without JTL"},
 "jtl_cta": {"de": "Passende Kombination besprechen", "tr": "Size uygun kombinasyonu konuşalım", "en": "Discuss the right combination"},
 "jtl_mail_subject": {"de": "Module%20mit%20JTL", "tr": "JTL%20mod%C3%BClleri", "en": "Modules%20with%20JTL"},
 "jtl_note": {"de": "JTL und JTL-Wawi sind Marken der JTL-Software-GmbH. akilly ist ein eigenständiges Angebot.", "tr": "JTL ve JTL-Wawi, JTL-Software-GmbH'nin markalarıdır. akilly bağımsız bir hizmettir.", "en": "JTL and JTL-Wawi are trademarks of JTL-Software-GmbH. akilly is an independent offering."},
})
# (Titel, Text, mit JTL, ohne JTL, Status)
JTL_MODS = {
 "de": [("Händler- und Kundenportal", "Login, Schnellbestellung, Händlerpreise, Bestell- und Angebotsverfolgung, Lieferung und Versand, mehrsprachig.", "Artikel, Konditionen, Bestand und Belege kommen aus JTL; Bestellungen landen in JTL.", "Artikel und Preise aus Excel oder von Hand; Bestellungen kommen als E-Mail oder PDF. Wird angepasst."),
  ("3D-Konfigurator", "3D-Planung nach Produktregeln, Prüfregeln, Teile- und Zuschnittliste, Angebot und Montageplan als PDF, Teilen-Link, AR.", "Preise und Teile mit JTL-Artikelnummern.", "Preise und Teile aus Ihrer eigenen Liste; Einrichtung je Produktfamilie."),
  ("KI-Bestellung und Chat", "Bestellentwurf aus Text, PDF, Excel, Bild und Sprache; Kunden-Chat; Postfach sortieren und Antwortentwürfe. Ein Mensch gibt frei.", "Der Entwurf wird mit JTL-Artikeln abgeglichen und geht nach Freigabe nach JTL.", "Der Entwurf bleibt in akilly und geht als PDF oder E-Mail raus."),
  ("CRM und Büro", "Kundenhistorie auf einem Bildschirm, Erinnerungen nach Bestellrhythmus, Angebots-Board, KI-Assistent, Kundenprofil aus E-Mails, Vorlagen, Bestellzentrale, Händlerverwaltung, Newsletter.", "Kunden, Aufträge, Rechnungen und Zahlungen werden aus JTL gelesen.", "Mit Ihren eigenen Kunden- und Auftragsdaten. Wird angepasst."),
  ("Produktion und Lager", "QR-Arbeitskarten, Zeiterfassung für Produktion und Fahrt, Kommissionierliste, Etikettendruck.", "Bestandskorrekturen gehen automatisch nach JTL.", "Ohne oder mit einfachem Bestand. Wird angepasst."),
  ("Beschaffung", "Bestellung beim Lieferanten, Auftragsbestätigung und Lieferschein aus dem Foto lesen, Wareneingang freigeben.", "Wareneingang mit Preis und Bestand nach JTL.", "Belege lesen und abgleichen wie mit JTL; der Wareneingang bleibt in akilly."),
  ("Buchhaltung vorbereiten", "Eingangsrechnungen lesen (E-Rechnung und PDF), Preis-, Steuer- und Dublettenprüfung, Bankabgleich, Kassenbuch und Kartenzahlungen, Übergabe an DATEV und Steuerberatung.", "Rechnungen, Bar- und Kartenzahlungen werden mit JTL-Belegen abgeglichen.", "Beleg, Bank und DATEV brauchen kein JTL. Daraus entsteht „Buchhaltung für alle“."),
  ("Website und Anfragen", "Produktseiten, Händlerbewerbung, Endkunden-Anfrage, Anfrage mit Foto, Ratgeber (Terrasmarkt, Premlux).", "Anfragen lassen sich mit der Büro-App verbinden.", "Läuft eigenständig.")],
 "tr": [("Bayi ve müşteri portalı", "Giriş, hızlı sipariş, bayiye özel fiyat, sipariş ve teklif takibi, teslimat ve nakliye, çok dilli arayüz.", "Ürünler, kondisyonlar, stok ve belgeler JTL'den gelir; sipariş JTL'e düşer.", "Ürün ve fiyat listesi Excel'den ya da elle; sipariş e-posta veya PDF olarak gelir. Uyarlanır."),
  ("3D konfigüratör", "Ürün kurallarıyla 3D planlama, kontrol kuralları, parça ve kesim listesi, teklif ve montaj planı PDF'i, paylaşım linki, AR.", "Fiyat ve parçalar JTL artikel numaralarıyla.", "Fiyat ve parçalar kendi listenizden; her ürün ailesi için kurulum."),
  ("Yapay zekâyla sipariş ve sohbet", "Metin, PDF, Excel, resim ve sesten sipariş taslağı; müşteri sohbeti; gelen kutusunu sınıflandırma ve cevap taslağı. İnsan onaylar.", "Taslak JTL ürünleriyle eşleşir, onayla JTL'e gider.", "Taslak akilly'de kalır, PDF veya e-posta olarak çıkar."),
  ("CRM ve ofis", "Müşterinin tüm geçmişi tek ekranda, sipariş ritmine göre hatırlatma, teklif panosu, yapay zekâ asistanı, e-postalardan müşteri profili, şablonlar, sipariş merkezi, bayi yönetimi, bülten.", "Müşteri, sipariş, fatura ve ödeme JTL'den okunur.", "Kendi müşteri ve sipariş kayıtlarınızla. Uyarlanır."),
  ("Üretim ve depo", "QR'lı iş kartları, üretim ve sürüş süre sayacı, toplama listesi, etiket yazdırma.", "Stok düzeltmesi JTL'e otomatik gider.", "Stoksuz ya da basit stokla. Uyarlanır."),
  ("Tedarik", "Tedarikçiye sipariş, sipariş teyidi ve irsaliyeyi fotoğraftan okuma, mal girişi onayı.", "Mal girişi fiyat ve stokla JTL'e gider.", "Belge okuma ve eşleştirme aynı; mal girişi akilly'de kalır."),
  ("Muhasebe ön işleri", "Gelen faturayı okuma (e-fatura ve PDF), fiyat, KDV ve mükerrer kontrolü, banka eşleştirme, kasa defteri ve kart ödemeleri, DATEV'e ve mali müşavire gönderim.", "Fatura, nakit ve kart ödemeleri JTL belgeleriyle eşleşir.", "Belge, banka ve DATEV yolu JTL gerektirmez. \"Herkes için muhasebe\" bundan doğuyor."),
  ("Web sitesi ve talepler", "Ürün sayfaları, bayi başvurusu, son müşteri talebi, fotoğraflı talep, bilgi yazıları (Terrasmarkt, Premlux).", "Talepler ofis uygulamasına bağlanabilir.", "Bağımsız çalışır.")],
 "en": [("Dealer and customer portal", "Login, quick order, dealer prices, order and quote tracking, delivery and shipping, multilingual.", "Items, terms, stock and documents come from JTL; orders land in JTL.", "Items and prices from Excel or by hand; orders arrive as email or PDF. Adapted for you."),
  ("3D configurator", "3D planning by product rules, check rules, parts and cutting list, quote and installation plan as PDF, share link, AR.", "Prices and parts with JTL item numbers.", "Prices and parts from your own list; set up per product family."),
  ("AI ordering and chat", "Order drafts from text, PDF, Excel, image and voice; customer chat; inbox sorting and draft replies. A person approves.", "The draft is matched with JTL items and goes to JTL once approved.", "The draft stays in akilly and goes out as PDF or email."),
  ("CRM and office", "Full customer history on one screen, reminders by order rhythm, quote board, AI assistant, customer profile learned from emails, templates, order centre, dealer management, newsletter.", "Customers, orders, invoices and payments are read from JTL.", "With your own customer and order records. Adapted for you."),
  ("Production and warehouse", "QR job cards, time tracking for production and driving, picking list, label printing.", "Stock corrections go to JTL automatically.", "Without stock or with simple stock. Adapted for you."),
  ("Purchasing", "Orders to suppliers, reading order confirmations and delivery notes from a photo, approving goods receipt.", "Goods receipt with price and stock goes to JTL.", "Reading and matching documents works the same; goods receipt stays in akilly."),
  ("Bookkeeping prep", "Reading incoming invoices (e-invoice and PDF), price, VAT and duplicate checks, bank matching, cash book and card payments, handover to DATEV and your tax adviser.", "Invoices, cash and card payments are matched with JTL documents.", "Documents, bank and DATEV don't need JTL. This is where \"Bookkeeping for everyone\" comes from."),
  ("Website and enquiries", "Product pages, dealer applications, end-customer enquiries, photo enquiries, guides (Terrasmarkt, Premlux).", "Enquiries can be linked to the office app.", "Runs on its own.")],
}
JTL_STATUS = {"de": "Mit JTL live bei Terrasmarkt", "tr": "JTL ile Terrasmarkt'ta canlı", "en": "Live with JTL at Terrasmarkt"}

TOPICS.insert(0, {"kw": ["crm", "kundenverwaltung", "müşteri yönetimi", "musteri yonetimi", "customer management", "nachfassen", "follow-up", "takip"],
  "de": "<p>Ja. Unser <b>CRM</b> läuft bei Terrasmarkt mit JTL: Kundenhistorie auf einem Bildschirm, Erinnerungen nach Bestellrhythmus, Angebots-Board, KI-Assistent und Kundenprofil aus E-Mails. Ohne JTL passen wir es an Ihre Daten an. Was Sie brauchen, besprechen wir im Gespräch. <a href=\"#kontakt\">Kontakt</a></p>",
  "tr": "<p>Evet. <b>CRM</b>'imiz Terrasmarkt'ta JTL ile çalışıyor: müşterinin tüm geçmişi tek ekranda, sipariş ritmine göre hatırlatma, teklif panosu, yapay zekâ asistanı ve e-postalardan müşteri profili. JTL olmadan sizin verilerinize uyarlarız. Neye ihtiyacınız olduğunu görüşmede konuşuruz. <a href=\"#kontakt\">İletişim</a></p>",
  "en": "<p>Yes. Our <b>CRM</b> runs at Terrasmarkt with JTL: full customer history on one screen, reminders by order rhythm, quote board, AI assistant and customer profiles learned from emails. Without JTL we adapt it to your data. We'll discuss what you need in a call. <a href=\"#kontakt\">Contact</a></p>"})
TOPICS.insert(0, {"kw": ["jtl", "wawi", "warenwirtschaft"],
  "de": "<p>Nutzen Sie <b>JTL-Wawi</b>? Dann verbinden wir unsere Module direkt damit: KI-Bestellannahme, Händlerportal, 3D-Konfigurator, Produktions- und Lager-App und Buchhaltung (Eingangsrechnungen → DATEV → Bankabgleich). Das läuft so bei Terrasmarkt. Ohne JTL passen wir dieselben Module an Ihre Abläufe an. <a href=\"#jtl\">Kombinationen ansehen</a></p>",
  "tr": "<p><b>JTL-Wawi</b> mi kullanıyorsunuz? O zaman modüllerimizi doğrudan ona bağlarız: yapay zekâyla sipariş alma, bayi portalı, 3D konfigüratör, üretim ve depo uygulaması ve muhasebe (gelen fatura → DATEV → banka eşleştirme). Terrasmarkt'ta böyle çalışıyor. JTL kullanmıyorsanız aynı modülleri düzeninize uyarlarız. <a href=\"#jtl\">Kombinasyonları gör</a></p>",
  "en": "<p>Using <b>JTL-Wawi</b>? Then we connect our modules directly to it: AI order intake, dealer portal, 3D configurator, production and warehouse app and bookkeeping (incoming invoices → DATEV → bank matching). That's how it runs at Terrasmarkt. Without JTL, we adapt the same modules to your processes. <a href=\"#jtl\">See the combinations</a></p>"})
