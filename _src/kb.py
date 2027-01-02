# Wissen des Website-Assistenten für Gastronomie: Preise, Bedingungen und Anleitungen.
# Quelle Preise: Preisliste Gastronomie, Stand Dezember 2026 (netto, zzgl. MwSt.).
# Quelle Anleitungen: akilly Kellner-Anleitung (Gastro-App).
# Der Assistent antwortet nur mit diesen geprüften Texten und verspricht keine Rabatte.
# Weitere Sprachen: _src/i18n/<code>.json unter "PG.KB[<index>]" mit {"l": ..., "a": ...}.

def ul(items):
    return "<ul>" + "".join(f"<li>{x}</li>" for x in items) + "</ul>"

DEMO = '<a href="https://app.akilly.de/demo/">app.akilly.de/demo</a>'

KB = [
 # 0 Preise Übersicht
 {"id": "prices", "kw": ["preis", "preise", "kosten", "kostet", "price", "prices", "pricing", "cost", "fiyat", "ücret", "ucret", "ne kadar", "kaç para", "kac para", "aylık", "aylik", "monat", "monthly", "komplett", "paket", "package", "سعر", "أسعار", "كم يكلف", "prezzo", "prezzi", "costo", "τιμή", "τιμές", "κόστος", "cena", "ceny", "koszt", "preț", "pret", "prețuri", "цена", "цены", "стоимость", "ціна", "ціни", "вартість"],
  "next": ["p_mod", "p_start", "p_ki", "p_cmp", "contact"],
  "de": {"l": "Preise Gastronomie", "a": "<p><b>Preise Gastronomie</b>, netto pro Monat, ohne Umsatzprovision:</p>" + ul([
        "<b>Gastro Komplett: 249 €</b>, rund 8 € am Tag. Alles aus Start, dazu Gewinn, Buchhaltung, Einkauf, Schwundkontrolle, Arbeitszeit, Personal, Küche, Tischblick und die Ramadan- und Iftar-Saison. Geräte kosten extra. 1.500 KI-Aktionen im Monat inklusive.",
        "<b>Gastro Start: 129 €</b>, rund 4 € am Tag. Alles aus Direkt, dazu Reservierung mit Anzahlung, 3D-Saalplan und KI-Eingang. 300 KI-Aktionen im Monat inklusive.",
        "<b>Gastro Direkt: 99 €</b>, rund 3 € am Tag. Für Pizzeria, Imbiss und Lieferdienst ohne Tischreservierung: Bestellung und Kasse, Online-Bestellung ohne Provision, QR-Speisekarte mit fertigen Gerichtbildern (KI-Symbolbilder), Website und smarte Gästekarte. 300 KI-Aktionen im Monat inklusive."]) +
        "<p>Einzeln gebucht kosten dieselben Funktionen 568 €, 265 € beziehungsweise 186 €. Alle Preise zzgl. MwSt., Stand Dezember 2026. Für Handel und andere Branchen erstellen wir ein Angebot.</p>"},
  "tr": {"l": "Gastro fiyatları", "a": "<p><b>Gastro fiyatları</b>, aylık, KDV hariç, ciro komisyonu yok:</p>" + ul([
        "<b>Gastro Komplett: 249 €</b>, günde yaklaşık 8 €. Start'taki her şey, ayrıca kâr, muhasebe, satın alma, kayıp kontrolü, çalışma saatleri, personel, mutfak, Tischblick ve Ramazan/İftar sezonu. Cihazlar ayrıca ücretlidir. Ayda 1.500 yapay zekâ işlemi dahil.",
        "<b>Gastro Start: 129 €</b>, günde yaklaşık 4 €. Direkt'teki her şey, ayrıca kaporalı rezervasyon, 3D salon planı ve yapay zekâ gelen kutusu. Ayda 300 yapay zekâ işlemi dahil.",
        "<b>Gastro Direkt: 99 €</b>, günde yaklaşık 3 €. Masa rezervasyonu almayan pizzacı, büfe ve paket servis için: sipariş ve kasa, komisyonsuz online sipariş, hazır yemek görselli (yapay zekâ üretimi temsili görseller) QR menü, web sitesi ve akıllı misafir kartı. Ayda 300 yapay zekâ işlemi dahil."]) +
        "<p>Aynı özellikler tek tek alınınca 568 €, 265 € ve 186 € tutar. Tüm fiyatlara KDV eklenir, Aralık 2026 itibarıyla. Perakende ve diğer sektörler için teklif hazırlıyoruz.</p>"},
  "en": {"l": "Restaurant prices", "a": "<p><b>Restaurant prices</b>, net per month, no commission on sales:</p>" + ul([
        "<b>Gastro Komplett: €249</b>, about €8 a day. Everything in Start, plus profit, bookkeeping, purchasing, shrinkage control, working time, staff, kitchen, Tischblick and the Ramadan and iftar season. Devices cost extra. 1,500 AI actions a month included.",
        "<b>Gastro Start: €129</b>, about €4 a day. Everything in Direkt, plus booking with deposit, 3D floor plan and AI inbox. 300 AI actions a month included.",
        "<b>Gastro Direkt: €99</b>, about €3 a day. For pizzerias, takeaways and delivery without table booking: ordering and till, online ordering without commission, QR menu with ready-made dish images (AI-generated, illustrative), website and smart guest file. 300 AI actions a month included."]) +
        "<p>Booked one by one, the same features cost €568, €265 and €186. All prices plus VAT, as of December 2026. For retail and other sectors we prepare a quote.</p>"}},
 # 1 Einzelmodule
 {"id": "p_mod", "kw": ["einzelmodul", "einzelne module", "einzelnes modul", "einzelne modul", "einzeln buchen", "modulpreis", "mindestbetrag", "tischblick", "schwundkontrolle", "single module", "individual module", "minimum", "tek modül", "tek modul", "modül fiyat", "modul fiyat", "asgari", "en az", "moduli singoli", "pojedyncze moduły", "module individuale", "отдельные модули", "окремі модулі", "وحدات منفردة"],
  "next": ["prices", "p_start", "contact"],
  "de": {"l": "Einzelmodule", "a": "<p><b>Einzelmodule</b>, netto pro Monat:</p>" + ul([
        "Reservierung und 3D-Saalplan: 79 €, mit Anzahlung, Gast-Link und WhatsApp",
        "QR-Speisekarte und Bestellung am Tisch: 49 €, fertige Gerichte mit KI-Symbolbildern, Allergene, Halal",
        "Bestellung und Kasse: 59 €, Kellner, Online-Bestellung, Küchen-App",
        "Smarte Gästekarte: 49 €, Besuche, Lieblingstisch, Allergien, Geburtstage",
        "Buchhaltung vorbereiten: 49 €, 100 Belege inklusive, danach 0,20 € je Beleg",
        "Website: 29 €, automatisch aus Ihren Daten, eigene Fotos, Reservieren-Button",
        "Einkauf: 29 €, Bestellung beim Lieferanten, Lieferschein per Foto",
        "Schwundkontrolle: 29 €, nur zusammen mit Einkauf",
        "Arbeitszeiterfassung: 29 €, Kommen, Gehen, Pausen",
        "Personal: 39 €, Dienstplan, Tausch, Trinkgeld",
        "Küche: 29 €, HACCP und Vorbereitung",
        "Ramadan und Iftar: 199 € pro Saison, mit Reservierung 149 €",
        "Tischblick, Live-Tischstatus: 99 €, in Komplett enthalten, Geräte extra"]) +
        "<p>Mindestbetrag bei Einzelmodulen: 99 € im Monat. Ab 99 € lohnt sich oft schon Gastro Start für 129 € oder Komplett für 249 €.</p>"},
  "tr": {"l": "Tek modüller", "a": "<p><b>Tek modüller</b>, aylık, KDV hariç:</p>" + ul([
        "Rezervasyon ve 3D salon planı: 79 €, kapora, misafir bağlantısı ve WhatsApp ile",
        "QR menü ve masadan sipariş: 49 €, yapay zekâ üretimi temsili görselli hazır yemekler, alerjenler, helal",
        "Sipariş ve kasa: 59 €, garson, online sipariş, mutfak uygulaması",
        "Akıllı misafir kartı: 49 €, ziyaretler, sevdiği masa, alerjiler, doğum günleri",
        "Muhasebe hazırlığı: 49 €, 100 belge dahil, sonrası belge başına 0,20 €",
        "Web sitesi: 29 €, verilerinizden otomatik, kendi fotoğraflarınız, rezervasyon düğmesi",
        "Satın alma: 29 €, tedarikçiye sipariş, irsaliye fotoğrafla",
        "Kayıp kontrolü: 29 €, yalnızca satın almayla birlikte",
        "Çalışma saatleri: 29 €, giriş, çıkış, mola",
        "Personel: 39 €, vardiya planı, takas, bahşiş",
        "Mutfak: 29 €, HACCP ve hazırlık",
        "Ramazan ve İftar: sezon başına 199 €, rezervasyonla birlikte 149 €",
        "Tischblick, canlı masa durumu: 99 €, Komplett'e dahil, cihazlar ayrı"]) +
        "<p>Tek modüllerde asgari tutar ayda 99 €. Bu noktada çoğu zaman 129 €'luk Gastro Start ya da 249 €'luk Komplett daha avantajlıdır.</p>"},
  "en": {"l": "Single modules", "a": "<p><b>Single modules</b>, net per month:</p>" + ul([
        "Booking and 3D floor plan: €79, with deposit, guest link and WhatsApp",
        "QR menu and ordering at the table: €49, ready-made dishes with illustrative AI images, allergens, halal",
        "Ordering and till: €59, waiter, online ordering, kitchen app",
        "Smart guest file: €49, visits, favourite table, allergies, birthdays",
        "Bookkeeping preparation: €49, 100 receipts included, then €0.20 per receipt",
        "Website: €29, built from your data, your own photos, booking button",
        "Purchasing: €29, orders to suppliers, delivery note by photo",
        "Shrinkage control: €29, only together with purchasing",
        "Working time: €29, clock in, clock out, breaks",
        "Staff: €39, rota, swaps, tips",
        "Kitchen: €29, HACCP and prep",
        "Ramadan and iftar: €199 per season, €149 with booking",
        "Tischblick, live table status: €99, included in Komplett, devices extra"]) +
        "<p>Minimum for single modules: €99 a month. From there, Gastro Start at €129 or Komplett at €249 is often the better deal.</p>"}},
 # 2 Start und Laufzeit
 {"id": "p_start", "kw": ["kündig", "kuendig", "abbestellen", "aufhören", "laufzeit", "vertrag", "testen", "probezeit", "60 tage", "einrichtung", "erstattung", "zurück", "iptal", "sözleşme", "sozlesme", "deneme", "kurulum", "iade", "60 gün", "60 gun", "cancel", "contract", "trial", "60 days", "setup fee", "refund", "minimum term", "إلغاء", "عقد", "disdetta", "contratto", "prova", "ακύρωση", "συμβόλαιο", "wypowiedzenie", "umowa", "reziliere", "contract", "расторжение", "договор", "пробный", "розірвання", "договір"],
  "next": ["prices", "p_mod", "contact"],
  "de": {"l": "Start und Laufzeit", "a": "<p><b>So starten Sie:</b> Zum Start zahlen Sie zwei Monatsbeiträge, bei Komplett 498 €, bei Start 258 €, bei Direkt 198 €, bei Einzelmodulen ab 198 €. Darin sind die ersten 60 Tage und die Einrichtung enthalten.</p>" + ul([
        "In den ersten 60 Tagen können Sie kündigen, ohne weitere Kosten. Der Startbetrag wird dabei nicht erstattet.",
        "Bleiben Sie, ist die Einrichtung geschenkt. Den Monatsbeitrag zahlen Sie ab dem 3. Monat.",
        "Danach können Sie monatlich kündigen, mit 30 Tagen Frist.",
        "Bei jährlicher Zahlung im Voraus schenken wir Ihnen 2 Monate. Dann gelten 12 Monate Laufzeit und keine Testphase."]) + f"<p>Vorher ausprobieren: kostenlose Demo ohne Anmeldung unter {DEMO}.</p>"},
  "tr": {"l": "Başlangıç ve süre", "a": "<p><b>Nasıl başlarsınız:</b> Başlangıçta iki aylık ücret ödersiniz: Komplett'te 498 €, Start'ta 258 €, Direkt'te 198 €, tek modüllerde 198 €'dan başlayan. İlk 60 gün ve kurulum buna dahildir.</p>" + ul([
        "İlk 60 gün içinde ek bir ücret ödemeden iptal edebilirsiniz. Başlangıç tutarı bu durumda iade edilmez.",
        "Devam ederseniz kurulum hediyedir. Aylık ücret 3. aydan itibaren başlar.",
        "Sonrasında 30 gün önceden haber vererek her ay feshedebilirsiniz.",
        "Yıllık peşin ödemede 2 ay hediye. O zaman süre 12 aydır ve deneme süresi yoktur."]) + f"<p>Önce deneyin: kayıtsız ücretsiz demo {DEMO}.</p>"},
  "en": {"l": "Getting started and term", "a": "<p><b>How you start:</b> At the start you pay two monthly fees: €498 for Komplett, €258 for Start, €198 for Direkt, from €198 for single modules. This covers the first 60 days and the setup.</p>" + ul([
        "You can cancel within the first 60 days without further costs. The start amount is not refunded.",
        "If you stay, the setup is free. You pay the monthly fee from the 3rd month.",
        "After that you can cancel monthly with 30 days' notice.",
        "If you pay yearly in advance, 2 months are free. The term is then 12 months, without a trial period."]) + f"<p>Try it first: free demo without sign-up at {DEMO}.</p>"}},
 # 3 KI-Aktionen
 {"id": "p_ki", "kw": ["ki-aktion", "ki aktion", "ki-aktionen", "kontingent", "fair use", "ai action", "ai actions", "ai limit", "kota", "ki işlem", "ki islem", "yapay zeka hakkı", "limit", "azioni ia", "akcje ai", "acțiuni ia", "действия ии", "дії ші", "إجراءات الذكاء"],
  "next": ["prices", "p_start", "contact"],
  "de": {"l": "KI-Aktionen", "a": "<p><b>KI im normalen Betrieb ist inklusive</b> (Fair Use): Gastro Direkt und Start je 300, Komplett 1.500, Einzelmodule 300 KI-Aktionen im Monat. Eine KI-Aktion ist zum Beispiel eine gelesene Nachricht oder ein gelesener Beleg. Bei 80 % bekommen Sie einen Hinweis. 500 weitere Aktionen kosten 15 €.</p>"},
  "tr": {"l": "Yapay zekâ işlemleri", "a": "<p><b>Normal kullanımda yapay zekâ dahildir</b> (adil kullanım): Gastro Direkt ve Start'ta 300, Komplett'te 1.500, tek modüllerde ayda 300 yapay zekâ işlemi. Bir yapay zekâ işlemi örneğin okunan bir mesaj ya da okunan bir fiştir. %80'e gelince uyarı alırsınız. 500 ek işlem 15 €.</p>"},
  "en": {"l": "AI actions", "a": "<p><b>AI in normal use is included</b> (fair use): Gastro Direkt and Start 300 each, Komplett 1,500, single modules 300 AI actions a month. One AI action is, for example, a message or a receipt that gets read. At 80 % you get a notice. 500 more actions cost €15.</p>"}},
 # 4 Vergleich
 {"id": "p_cmp", "kw": ["vergleich", "günstiger", "guenstiger", "andere anbieter", "konkurrenz", "markt", "compare", "comparison", "competitor", "cheaper", "karşılaştır", "karsilastir", "rakip", "daha ucuz", "piyasa", "confronto", "σύγκριση", "porównanie", "comparație", "сравнение", "порівняння", "مقارنة"],
  "next": ["prices", "p_mod", "contact"],
  "de": {"l": "Vergleich mit dem Markt", "a": "<p><b>Was Sie einzeln zahlen würden:</b> Die Funktionen von Gastro Komplett kosten bei einzelnen Anbietern in Deutschland zusammen typischerweise 200 bis 610 € im Monat, oft plus Provision oder Gebühren pro Gast.</p>" + ul([
        "Tischreservierung mit Anzahlung: 50 bis 230 €",
        "QR-Speisekarte und Bestellung am Tisch: 49 bis 69 €, oft plus 2,5 bis 5 % vom Umsatz",
        "Gästekartei und Stammgast-Pflege: 39 bis 49 €",
        "Restaurant-Website: ab 34 €",
        "Belege für die Buchhaltung: 19 bis 99 €",
        "Einkauf und Warenwirtschaft: 9 bis 129 €"]) +
        "<p>Bei akilly: 249 € für alles, ohne Provision. <small>Spannen aus veröffentlichten Preislisten, abgerufen im Dezember 2026. Funktionsumfang kann abweichen; Kassensysteme nicht verglichen.</small></p>"},
  "tr": {"l": "Piyasayla karşılaştırma", "a": "<p><b>Tek tek ödeseydiniz:</b> Gastro Komplett'teki özellikler Almanya'daki ayrı sağlayıcılarda toplam genellikle ayda 200 ile 610 € arası tutar, çoğu zaman komisyon ya da misafir başı ücret de eklenir.</p>" + ul([
        "Kaporalı masa rezervasyonu: 50 – 230 €",
        "QR menü ve masadan sipariş: 49 – 69 €, çoğu zaman cironun %2,5 – 5'i ek",
        "Misafir kartı ve sadık müşteri takibi: 39 – 49 €",
        "Restoran web sitesi: 34 €'dan başlayan",
        "Muhasebe için belge toplama: 19 – 99 €",
        "Satın alma ve stok: 9 – 129 €"]) +
        "<p>akilly'de: hepsi 249 €, komisyon yok. <small>Aralık 2026'da yayımlanmış fiyat listelerinden aralıklar. Özellik kapsamı farklı olabilir; kasa sistemleri karşılaştırılmadı.</small></p>"},
  "en": {"l": "Comparison with the market", "a": "<p><b>What you would pay one by one:</b> The features of Gastro Komplett typically cost €200 to €610 a month together at individual providers in Germany, often plus commission or fees per guest.</p>" + ul([
        "Table booking with deposit: €50 to €230",
        "QR menu and ordering at the table: €49 to €69, often plus 2.5 to 5 % of sales",
        "Guest file and regulars: €39 to €49",
        "Restaurant website: from €34",
        "Receipts for bookkeeping: €19 to €99",
        "Purchasing and stock: €9 to €129"]) +
        "<p>With akilly: €249 for everything, no commission. <small>Ranges from published price lists, retrieved December 2026. Features may differ; till systems not compared.</small></p>"}},
 # 5 Rabatt
 {"id": "p_disc", "kw": ["rabatt", "nachlass", "preisnachlass", "angebot machen", "discount", "deal", "indirim", "iskonto", "pazarlık", "pazarlik", "sconto", "έκπτωση", "rabat", "zniżka", "reducere", "скидка", "знижка", "خصم"],
  "next": ["prices", "contact"],
  "de": {"l": "Rabatt", "a": "<p>Es gelten die Preise aus unserer Preisliste. Haben Sie besondere Anforderungen, etwa mehrere Standorte, sprechen wir gern persönlich darüber. <a href=\"#kontakt\">Gespräch vereinbaren</a></p>"},
  "tr": {"l": "İndirim", "a": "<p>Fiyat listemizdeki fiyatlar geçerlidir. Birden fazla şube gibi özel ihtiyaçlarınız varsa bunu memnuniyetle yüz yüze konuşuruz. <a href=\"#kontakt\">Görüşme ayarla</a></p>"},
  "en": {"l": "Discount", "a": "<p>The prices in our price list apply. If you have special needs, such as several locations, we are happy to talk about it in person. <a href=\"#kontakt\">Book a call</a></p>"}},
 # 6 Ramadan
 {"id": "p_ram", "kw": ["ramadan", "iftar", "ramazan", "رمضان", "إفطار", "рамадан", "ραμαζάνι"],
  "next": ["prices", "p_mod", "contact"],
  "de": {"l": "Ramadan und Iftar", "a": "<p><b>Ramadan und Iftar:</b> eine eigene Saison-Ansicht für Iftar-Reservierungen mit Anzahlung. In Gastro Komplett inklusive, einzeln 199 € pro Saison, zusammen mit dem Reservierungsmodul 149 €. Netto, zzgl. MwSt.</p>"},
  "tr": {"l": "Ramazan ve İftar", "a": "<p><b>Ramazan ve İftar:</b> kaporalı iftar rezervasyonları için ayrı bir sezon görünümü. Gastro Komplett'te dahil, tek başına sezon başına 199 €, rezervasyon modülüyle birlikte 149 €. KDV hariç.</p>"},
  "en": {"l": "Ramadan and iftar", "a": "<p><b>Ramadan and iftar:</b> a separate season view for iftar bookings with deposit. Included in Gastro Komplett, on its own €199 per season, €149 together with the booking module. Net, plus VAT.</p>"}},
 # 7 Anleitungen Übersicht
 {"id": "guides", "kw": ["anleitung", "anleitungen", "handbuch", "bedienung", "wie benutze", "wie funktioniert die app", "schulung", "manual", "guide", "how to use", "kılavuz", "kilavuz", "nasıl kullan", "nasil kullan", "kullanım", "kullanim", "تعليمات", "دليل", "istruzioni", "οδηγίες", "instrukcja", "instrucțiuni", "инструкция", "інструкція"],
  "next": ["g_login", "g_guests", "g_reserve", "g_order", "g_time", "g_kitchen", "g_service"],
  "de": {"l": "Anleitungen fürs Team", "a": "<p>Kurze Anleitungen für Ihr Team in der Gastro-App. Jede Aufgabe braucht höchstens drei Fingertipps. Wobei kann ich helfen?</p>"},
  "tr": {"l": "Ekip için kılavuzlar", "a": "<p>Gastro uygulaması için ekibinize kısa kılavuzlar. Her iş en fazla üç dokunuş. Neyi öğrenmek istersiniz?</p>"},
  "en": {"l": "Guides for your team", "a": "<p>Short guides for your team in the restaurant app. Every task takes three taps at most. What can I help with?</p>"}},
 # 8 Anmelden
 {"id": "g_login", "kw": ["anmelden", "einloggen", "login", "passwort", "installieren", "home-bildschirm", "startbildschirm", "app herunterladen", "giriş yap", "giris yap", "şifre", "sifre", "ana ekran", "uygulamayı yükle", "install", "password", "sign in", "home screen"],
  "next": ["guides", "g_guests", "g_time"],
  "de": {"l": "Anmelden und installieren", "a": "<p><b>Anmelden:</b> Öffnen Sie auf dem Handy <b>app.akilly.de/panel/</b> und melden Sie sich mit Benutzername, Restaurantname und Passwort an, die Sie von Ihrer Leitung bekommen.</p><p><b>Wie eine App:</b> Auf dem iPhone über Teilen und „Zum Home-Bildschirm“, auf Android über das Menü ⋮ und „Zum Startbildschirm hinzufügen“. Installiert werden muss nichts.</p>" + f"<p>Die App öffnet sich in der Sprache des Handys; oben wechseln Sie zwischen DE, TR, EN und AR. Zum Üben: {DEMO}. Dort ist nichts echt.</p>"},
  "tr": {"l": "Giriş ve kurulum", "a": "<p><b>Giriş:</b> Telefonda <b>app.akilly.de/panel/</b> adresini açın ve şefinizin verdiği kullanıcı adı, restoran adı ve şifreyle girin.</p><p><b>Uygulama gibi:</b> iPhone'da Paylaş › „Ana Ekrana Ekle”, Android'de ⋮ › „Ana ekrana ekle”. Hiçbir şey yüklenmez.</p>" + f"<p>Uygulama telefonun dilinde açılır; üstte DE, TR, EN ve AR arasında geçiş yaparsınız. Denemek için: {DEMO}. Oradaki hiçbir şey gerçek değildir.</p>"},
  "en": {"l": "Sign in and install", "a": "<p><b>Sign in:</b> On your phone open <b>app.akilly.de/panel/</b> and sign in with the user name, restaurant name and password your manager gives you.</p><p><b>Like an app:</b> on iPhone via Share and “Add to Home Screen”, on Android via the ⋮ menu and “Add to home screen”. Nothing needs installing.</p>" + f"<p>The app opens in your phone's language; switch between DE, TR, EN and AR at the top. To practise: {DEMO}. Nothing there is real.</p>"}},
 # 9 Gäste empfangen
 {"id": "g_guests", "kw": ["angekommen", "gast kommt", "gast ist da", "laufkundschaft", "walk-in", "walk in", "ohne reservierung", "nicht gekommen", "no-show", "geldi", "kapıdan", "kapidan", "rezervasyonsuz", "gelmedi", "misafir geldi", "arrived", "guest arrived", "without booking"],
  "next": ["guides", "g_reserve", "g_service"],
  "de": {"l": "Gäste empfangen", "a": ul([
        "<b>Gast mit Reservierung kommt:</b> Reservierungen › Offen › in der Zeile des Gastes die Ankunft antippen. Falsch getippt? Reservierung öffnen und die Ankunft zurücknehmen. Kommt ein Gast nicht, die Reservierung öffnen und als nicht gekommen markieren.",
        "<b>Gast ohne Reservierung:</b> Reservierungen › Gast ohne Reservierung › Personenzahl antippen. Ein passender freier Tisch wird automatisch vergeben.",
        "Steht dort zum Beispiel „Tisch 2 · frei bis 20:30“, sagen Sie es dem Gast: Der Tisch ist ab dann reserviert."])},
  "tr": {"l": "Misafir karşılama", "a": ul([
        "<b>Rezervasyonlu misafir geldi:</b> Rezervasyonlar › Açık › misafirin satırında <b>Geldi</b>. Yanlış mı dokundunuz? Rezervasyonu açın › <b>Gelişi geri al</b>. Gelmeyen misafir için satırı açın › <b>Gelmedi</b>.",
        "<b>Rezervasyonsuz misafir:</b> Rezervasyonlar › <b>Kapıdan gelen</b> › kişi sayısına dokunun. Uygun boş masa kendiliğinden verilir.",
        "Ekranda „Masa 2 · 20:30'a kadar boş” yazıyorsa misafire söyleyin: masa o saatte rezerve."])},
  "en": {"l": "Welcoming guests", "a": ul([
        "<b>Guest with a booking arrives:</b> Reservations › Open › tap arrival in the guest's row. Tapped by mistake? Open the booking and undo the arrival. If a guest does not come, open the booking and mark it as a no-show.",
        "<b>Guest without a booking:</b> Reservations › walk-in › tap the number of people. A suitable free table is assigned automatically.",
        "If it says, for example, “Table 2 · free until 20:30”, tell the guest: the table is booked from then on."])}},
 # 10 Reservierung per Telefon und WhatsApp
 {"id": "g_reserve", "kw": ["telefonreservierung", "reservierung eintragen", "neue reservierung", "whatsapp-anfrage", "whatsapp anfrage", "ki-eingang", "ki eingang", "yeni rezervasyon", "telefonla rezervasyon", "ki-eingang", "whatsapp rezervasyon", "new booking", "phone booking", "ai inbox", "book by phone"],
  "next": ["guides", "g_guests", "g_service"],
  "de": {"l": "Reservierung per Telefon oder WhatsApp", "a": ul([
        "<b>Am Telefon:</b> Reservierungen › Neue Reservierung › Handynummer und Personenzahl eingeben, Tag und Uhrzeit wählen › Speichern. Die Bestätigung schicken Sie mit einem Tipp per WhatsApp. Bekannte Gäste erscheinen mit der Zahl ihrer Besuche.",
        "<b>Anfrage per WhatsApp:</b> Nachricht des Gastes kopieren › KI-Eingang › Einfügen. akilly liest sie aus. Prüfen, als Reservierung übernehmen und die fertige Antwort per WhatsApp senden.",
        "Nach einem Telefonat können Sie das Gespräch auch kurz per Sprache notieren."])},
  "tr": {"l": "Telefon ya da WhatsApp'tan rezervasyon", "a": ul([
        "<b>Telefonla:</b> Rezervasyonlar › <b>Yeni rezervasyon</b> › cep numarasını ve kişi sayısını yazın, gün ve saati seçin › <b>Kaydet</b>. Onayı <b>WhatsApp</b> ile tek dokunuşla gönderin. Bilinen misafir ziyaret sayısıyla gelir.",
        "<b>WhatsApp isteği:</b> Misafirin mesajını kopyalayın › <b>Yapay zekâ gelen kutusu</b> › <b>Yapıştır</b>. Okuma kendiliğinden başlar. Kontrol edin › <b>Rezervasyon</b> › hazır cevabı WhatsApp ile gönderin.",
        "Telefon görüşmesinden sonra <b>Telefonu sesle not et</b> ile kısaca söyleyebilirsiniz."])},
  "en": {"l": "Booking by phone or WhatsApp", "a": ul([
        "<b>On the phone:</b> Reservations › New reservation › enter mobile number and number of people, pick day and time › Save. Send the confirmation by WhatsApp with one tap. Known guests appear with their number of visits.",
        "<b>WhatsApp request:</b> copy the guest's message › AI inbox › Paste. akilly reads it. Check it, take it over as a booking and send the ready reply by WhatsApp.",
        "After a phone call you can also note the call briefly by voice."])}},
 # 11 Bestellung und Kasse
 {"id": "g_order", "kw": ["bestellung aufnehmen", "bestellung am tisch", "an die kasse", "nicht in der kasse", "küchenbon", "qr-bestellung", "online-bestellung", "sipariş al", "siparis al", "masada sipariş", "kasada değil", "kasada degil", "kasaya gönder", "take order", "order at the table", "not in the till", "send to till"],
  "next": ["guides", "g_service", "g_kitchen"],
  "de": {"l": "Bestellung und Kasse", "a": ul([
        "<b>Am Tisch:</b> Bestellung › Tisch › Tisch wählen › Personenzahl › Gerichte antippen › an die Kasse senden. Den Küchenbon druckt die Kasse.",
        "<b>Online- oder QR-Bestellung:</b> Bestellungen › bestätigen und Zubereitungszeit wählen. Wenn sie fertig ist, als fertig markieren.",
        "<b>Steht „nicht in der Kasse“:</b> zuerst an der Kasse nachsehen. Fehlt die Bestellung, erneut senden; ist sie schon da, als bereits in der Kasse markieren. Im Zweifel die Leitung fragen. Die App sendet nie von selbst doppelt."])},
  "tr": {"l": "Sipariş ve kasa", "a": ul([
        "<b>Masada:</b> Sipariş › <b>Masa</b> › masayı seçin › kişi sayısı › yemeklere dokunun › <b>Kasaya gönder</b>. Mutfak fişini kasa basar.",
        "<b>Online ya da QR sipariş:</b> Siparişler › <b>Onayla</b> › hazır olma süresi. Hazır olunca <b>Hazır</b>.",
        "<b>„Kasada değil” yazıyorsa:</b> önce kasaya bakın. Yoksa <b>Tekrar gönder</b>, varsa <b>Zaten kasada</b>. Emin değilseniz şefe söyleyin. Uygulama kendiliğinden iki kez göndermez."])},
  "en": {"l": "Orders and till", "a": ul([
        "<b>At the table:</b> Order › Table › pick the table › number of people › tap the dishes › send to the till. The till prints the kitchen ticket.",
        "<b>Online or QR order:</b> Orders › confirm and choose the preparation time. When it is ready, mark it as ready.",
        "<b>If it says “not in the till”:</b> check the till first. If the order is missing, send it again; if it is already there, mark it as already in the till. If unsure, ask your manager. The app never sends twice on its own."])}},
 # 12 Arbeitszeit und Schichten
 {"id": "g_time", "kw": ["arbeitszeit", "stempeln", "einstempeln", "pause", "feierabend", "schicht", "schichten", "krank melden", "personalgetränk", "personalessen", "mesai", "işe başla", "ise basla", "mola", "vardiya", "hasta bildir", "personel içeceği", "working time", "clock in", "break", "shift", "call in sick", "staff drink"],
  "next": ["guides", "g_kitchen", "g_login"],
  "de": {"l": "Arbeitszeit und Schichten", "a": ul([
        "<b>Schichtbeginn:</b> Panel › Arbeitszeit › Arbeit beginnen. Pause und Weiterarbeiten mit einem Tipp, am Ende Feierabend buchen. Am gemeinsamen Tablet: Name › PIN.",
        "<b>Eigene Schichten:</b> Personal › Meine Schichten. Dort geben Sie eine Schicht ab oder melden sich krank.",
        "<b>Personalgetränk oder -essen:</b> Personal › Artikel einmal antippen. Eine Fehlbuchung nehmen Sie innerhalb von 10 Minuten zurück.",
        "Falsch erfasste Arbeitszeit können Sie nicht selbst löschen, weil sie gesetzlich aufgezeichnet wird. Die Schichtleitung trägt die Korrektur mit Begründung ein."])},
  "tr": {"l": "Çalışma saatleri ve vardiyalar", "a": ul([
        "<b>Vardiya başı:</b> Panel › <b>Çalışma saatleri</b> › <b>İşe başla</b>. Molada <b>Mola</b>, dönünce <b>İşe devam</b>, sonunda <b>Mesaiyi bitir</b>. Ortak tablette: adınız › PIN.",
        "<b>Vardiyalarınız:</b> Personel › <b>Vardiyalarım</b>. Devretmek için <b>Devret</b>, hastaysanız <b>Hasta bildir</b>.",
        "<b>Personel içeceği ve yemeği:</b> Personel › ürüne bir kez dokunun. Yanlış kayıt 10 dakika içinde geri alınır.",
        "Yanlış girilen mesai saatini kendiniz silemezsiniz, çünkü yasal kayıttır. Vardiya şefi doğrusunu gerekçesiyle girer."])},
  "en": {"l": "Working time and shifts", "a": ul([
        "<b>Start of shift:</b> Panel › Working time › start work. Break and resume with one tap, clock out at the end. On a shared tablet: name › PIN.",
        "<b>Your shifts:</b> Staff › My shifts. There you hand over a shift or call in sick.",
        "<b>Staff drink or meal:</b> Staff › tap the item once. You can undo a wrong entry within 10 minutes.",
        "You cannot delete wrongly recorded working time yourself, because it is a legal record. The shift lead enters the correction with a reason."])}},
 # 13 Küche
 {"id": "g_kitchen", "kw": ["temperatur", "messung", "messwert", "haccp", "hygiene", "reinigung", "kühlschrank", "ısı", "isi ölçümü", "ölçüm", "olcum", "sıcaklık", "temizlik", "buzdolabı", "temperature", "measurement", "cleaning", "fridge"],
  "next": ["guides", "g_time", "g_order"],
  "de": {"l": "Küche und Temperatur", "a": ul([
        "<b>Temperatur messen:</b> Küche › Messpunkt antippen › Wert eingeben › Speichern. Liegt der Wert außerhalb der Grenze, wählen Sie eine Maßnahme.",
        "<b>Reinigung:</b> erledigte Aufgaben mit dem Haken abhaken.",
        "Falsch eingetragene Messwerte können Sie nicht selbst löschen. Die Schichtleitung korrigiert sie mit Begründung."])},
  "tr": {"l": "Mutfak ve ısı ölçümü", "a": ul([
        "<b>Isı ölçümü:</b> <b>Mutfak</b> › ölçüm noktasına dokunun › değeri yazın › <b>Kaydet</b>. Sınır dışıysa bir önlem seçin.",
        "<b>Temizlik:</b> yapılan işin yanındaki ✓ işaretine dokunun.",
        "Yanlış girilen ölçümü kendiniz silemezsiniz. Vardiya şefi doğrusunu gerekçesiyle girer."])},
  "en": {"l": "Kitchen and temperature", "a": ul([
        "<b>Measuring temperature:</b> Kitchen › tap the measuring point › enter the value › Save. If the value is outside the limit, choose an action.",
        "<b>Cleaning:</b> tick off completed tasks.",
        "You cannot delete a wrong measurement yourself. The shift lead corrects it with a reason."])}},
 # 14 Service und Nachrichten
 {"id": "g_service", "kw": ["tischblick", "aufgaben", "meine tische", "nachricht an gast", "gast anschreiben", "allergen", "allergene", "görevler", "benim masalarım", "misafire mesaj", "alerjen", "tasks", "my tables", "message guest", "allergens"],
  "next": ["guides", "g_order", "g_guests"],
  "de": {"l": "Service und Nachrichten", "a": ul([
        "<b>Welcher Tisch wartet?</b> Tischblick › Aufgaben zeigt Tische, die zahlen wollen oder auf Bestellung oder Essen warten. Mit dem grünen Button schalten Sie den Status weiter, etwa bezahlt oder serviert. Helfen Sie in einem anderen Bereich aus, übernehmen Sie die Aufgabe. „Meine Tische“ zeigt nur Ihren Bereich.",
        "<b>Nachricht an Gäste:</b> Reservierungen › Nachrichten. WhatsApp oder SMS öffnet sich mit fertigem Text in der Sprache des Gastes. Gesendet wird immer vom Telefon des Restaurants; akilly verschickt keine Nachrichten.",
        "<b>Fragt ein Gast nach Allergenen:</b> In der QR-Speisekarte stehen sie beim Gericht. Im Zweifel in der Küche fragen, nie raten."])},
  "tr": {"l": "Servis ve mesajlar", "a": ul([
        "<b>Hangi masa bekliyor?</b> <b>Tischblick</b> › <b>Görevler</b>: hesap isteyen, sipariş ya da yemek bekleyen masalar. Yeşil düğmeyle durumu ilerletin: <b>Ödendi</b>, <b>Servis edildi</b>. Başka bölüme yardım ederken <b>Ben alıyorum</b>. <b>Benim masalarım</b> yalnızca sizin bölümünüzü gösterir.",
        "<b>Misafire mesaj:</b> Rezervasyonlar › <b>Mesajlar</b>. WhatsApp ya da SMS, misafirin dilinde hazır metinle açılır. Mesaj her zaman restoranın kendi telefonundan gider; akilly mesaj göndermez.",
        "<b>Misafir alerjen sorarsa:</b> QR menüde yemeğin altında yazar. Emin değilseniz mutfağa sorun, tahmin etmeyin."])},
  "en": {"l": "Service and messages", "a": ul([
        "<b>Which table is waiting?</b> Tischblick › Tasks shows tables that want to pay or are waiting for an order or food. Move the status on with the green button, for example paid or served. When helping in another area, take over the task. “My tables” shows only your area.",
        "<b>Messages to guests:</b> Reservations › Messages. WhatsApp or SMS opens with a ready text in the guest's language. It is always sent from the restaurant's own phone; akilly sends no messages.",
        "<b>If a guest asks about allergens:</b> they are listed with the dish in the QR menu. If unsure, ask the kitchen, never guess."])}},
]

# Startknöpfe des Assistenten (zusätzlich zu den bestehenden)
START = ["features", "prices", "f_media", "guides"]
