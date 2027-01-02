import re
# Positionierung ab Dezember 2026: Produkte werden über ihren Nutzen vorgestellt.
# Keine Status-Etiketten ("in Entwicklung", "Prototyp") und keine Einsatzorte in den
# Produkttexten; Kunden stehen auf der Seite /referenzen/.
# apply(C, PG) überschreibt die betroffenen Texte aus content.py und pages.py (DE, TR, EN).
# Weitere Sprachen: gleiche Pfade in _src/i18n/<code>.json.

T = {
 "meta_desc": {"de": "Bestellungen, Reservierungen und Belege per Nachricht, Telefon, Foto oder Sprache: akilly versteht, prüft und bereitet vor. 3D-Tischplan, Konfigurator, Buchhaltung per Foto.",
               "tr": "Mesaj, telefon, fotoğraf ya da sesle gelen sipariş, rezervasyon ve fişler: akilly anlar, kontrol eder ve hazırlar. 3D masa planı, konfigüratör, fotoğrafla muhasebe.",
               "en": "Orders, bookings and receipts by message, phone, photo or voice: akilly understands, checks and prepares them. 3D table plan, configurator, bookkeeping by photo."},
 "hero_proof": {"de": "Läuft im Browser auf jedem Handy. Wir richten alles ein und schulen Ihr Team.",
                "tr": "Her telefonda tarayıcıda çalışır. Her şeyi biz kurar, ekibinizi biz eğitiriz.",
                "en": "Runs in the browser on any phone. We set everything up and train your team."},
 "ki_p": {"de": "Die KI arbeitet im Hintergrund mit: Sie liest Rechnungen, beantwortet Bewertungen, zeigt jeden Morgen, was ansteht, und rechnet aus, was am Monatsende wirklich bleibt.",
          "tr": "Yapay zekâ arka planda çalışır: faturaları okur, yorumları cevaplar, her sabah gününüzü özetler ve ay sonunda gerçekte ne kaldığını hesaplar.",
          "en": "The AI works in the background: it reads invoices, answers reviews, shows you every morning what is coming and works out what is really left at the end of the month."},
 "t3_eyebrow": {"de": "Restaurant-Software", "tr": "Restoran yazılımı", "en": "Restaurant software"},
 "bk_badge": {"de": "Buchhaltung", "tr": "Muhasebe", "en": "Bookkeeping"},
 "bk_status_h": {"de": "Was Sie gewinnen", "tr": "Ne kazanırsınız", "en": "What you gain"},
 "bk_status_p": {"de": "Kein Schuhkarton mehr: Jeder Beleg ist in Sekunden erfasst, gut lesbar abgelegt und bei Ihrer Steuerberatung. Eingangsrechnungen werden gelesen und an DATEV übergeben, im Handel auch mit der Bank abgeglichen. Der Monatsabschluss wird deutlich kürzer, und Sie suchen nie wieder einen Beleg.",
                 "tr": "Ayakkabı kutusu devri biter: Her fiş saniyeler içinde kaydedilir, okunaklı şekilde arşivlenir ve mali müşavirinize ulaşır. Gelen faturalar okunur ve DATEV'e aktarılır, ticarette ayrıca bankayla eşleştirilir. Ay sonu kapanışı belirgin şekilde kısalır, bir daha fiş aramazsınız.",
                 "en": "No more shoebox: every receipt is captured in seconds, filed legibly and with your tax adviser. Incoming invoices are read and handed to DATEV, and in wholesale and trade also matched with the bank. Month-end closing gets much shorter, and you never search for a receipt again."},
 "bk_cta": {"de": "Gespräch anfragen", "tr": "Görüşme iste", "en": "Request a call"},
 "bk_anim_cap": {"de": "Beispielansicht mit Beispieldaten", "tr": "Örnek verilerle örnek görünüm", "en": "Example view with sample data"},
 "cfg_p": {"de": "Ihre Händler und Kunden planen im Browser in 3D und bestellen rund um die Uhr, auch per Nachricht. Jede Planung wird automatisch geprüft.",
           "tr": "Bayileriniz ve müşterileriniz tarayıcıda 3D planlar ve günün her saati, mesajla bile sipariş verir. Her plan otomatik kontrol edilir.",
           "en": "Your dealers and customers plan in 3D in the browser and order around the clock, even by message. Every plan is checked automatically."},
 "jtl_eyebrow": {"de": "Für Großhandel und Handwerk", "tr": "Toptan ticaret ve zanaat için", "en": "For wholesale and trades"},
 "jtl_p": {"de": "Acht Module, einzeln oder zusammen. Nutzen Sie JTL-Wawi, verbinden wir sie direkt: Sie bestellen, lagern und buchen weiter in JTL, akilly bereitet die Arbeit aus Nachricht, Foto und Sprache vor. Ohne JTL passen wir dieselben Module an Ihre Abläufe an. Aus 10–20 Minuten Erfassung pro Bestellung werden 1–2.",
           "tr": "Sekiz modül, tek tek ya da birlikte. JTL-Wawi kullanıyorsanız doğrudan bağlarız: siparişi, stoğu ve muhasebeyi JTL'de yürütmeye devam edersiniz, akilly işi mesajdan, fotoğraftan ve sesten hazırlar. JTL yoksa aynı modülleri iş akışlarınıza uyarlarız. Sipariş başına 10–20 dakikalık giriş 1–2 dakikaya iner.",
           "en": "Eight modules, alone or together. If you use JTL-Wawi, we connect directly: you keep ordering, stocking and booking in JTL while akilly prepares the work from messages, photos and voice. Without JTL we adapt the same modules to your processes. 10–20 minutes of entry per order become 1–2."},
 "cust_h": {"de": "Referenzen", "tr": "Referanslar", "en": "References"},
 "cust_more": {"de": "Dazu arbeitet ein Restaurant in Essen mit der Online-Reservierung mit Anzahlung, dem Gäste-Link und dem 3D-Saalplan von akilly.",
               "tr": "Ayrıca Essen'de bir restoran akilly'nin kaporalı online rezervasyonu, misafir bağlantısı ve 3D salon planıyla çalışıyor.",
               "en": "In addition, a restaurant in Essen works with akilly's online booking with deposit, guest link and 3D floor plan."},
 "chat_p": {"de": "Unser Assistent zeigt, was akilly für Ihre Branche kann und was Sie davon haben. Antippen genügt, Sie können auch frei schreiben.",
            "tr": "Asistanımız akilly'nin sektörünüz için neler yapabildiğini ve size ne kazandırdığını gösterir. Dokunmanız yeterli, serbestçe de yazabilirsiniz.",
            "en": "Our assistant shows what akilly can do for your trade and what you gain from it. Just tap, or type freely."},
 "bk_mail_subject": {"de": "Buchhaltung%20mit%20akilly", "tr": "akilly%20ile%20muhasebe", "en": "Bookkeeping%20with%20akilly"},
}

JTL_STATUS = {"de": "Mit oder ohne JTL", "tr": "JTL ile ya da olmadan", "en": "With or without JTL"}

MODS = {
 "de": [("Restaurant-Software", "Online-Reservierung mit Anzahlung, Gäste-Link, 3D-Saalplan, Warteliste, Gästekartei, Kassenanbindung und Gewinnauswertung. <a href=\"/gastro/\">Mehr erfahren</a>", "live", "Volle Tische, weniger No-Shows", True),
        ("Großhandel und Handwerk", "3D-Konfigurator, Prüfregeln, Material- und Zuschnittliste, Händlerportal und KI-Bestellannahme. <a href=\"/handel/\">Mehr erfahren</a>", "live", "Bestellung in 1–2 statt 10–20 Minuten", False),
        ("Buchhaltung", "Beleg fotografieren, PDF an die Steuerberatung, Buchung vorbereitet, im Handel auch E-Rechnungen gelesen. <a href=\"/buchhaltung/\">Mehr erfahren</a>", "live", "Nie wieder Belege suchen", False),
        ("CRM", "Kundenhistorie auf einem Bildschirm, Erinnerungen nach Bestellrhythmus, Angebots-Board und KI-Assistent.", "live", "Kein Kunde gerät in Vergessenheit", False),
        ("Websites", "Anfrage mit Foto-Upload, WhatsApp, Rechner und Galerie, verbunden mit Ihren Abläufen.", "live", "Anfragen kommen vollständig an", False),
        ("Kiosk und Einzelhandel", "Warenwirtschaft am Handy, Anbindung an Ihre Kasse, Nachbestellung aus dem Regalfoto und Verkaufszahlen.", "live", "Volle Regale ohne Zettelwirtschaft", False),
        ("Friseur und Barbershop", "Online-Termine, Kundenkarte und Erinnerungen per WhatsApp.", "live", "Weniger leere Stühle", False)],
 "tr": [("Restoran yazılımı", "Kaporalı online rezervasyon, misafir bağlantısı, 3D salon planı, bekleme listesi, misafir kartı, kasa bağlantısı ve kâr analizi. <a href=\"/tr/gastro/\">Daha fazla</a>", "live", "Dolu masalar, daha az gelmeyen", True),
        ("Toptan ticaret ve zanaat", "3D konfigüratör, kontrol kuralları, malzeme ve kesim listesi, bayi portalı ve yapay zekâyla sipariş alma. <a href=\"/tr/handel/\">Daha fazla</a>", "live", "Sipariş 10–20 yerine 1–2 dakikada", False),
        ("Muhasebe", "Fişi fotoğrafla, PDF mali müşavire, kayıt hazır, ticarette e-faturalar da okunur. <a href=\"/tr/buchhaltung/\">Daha fazla</a>", "live", "Bir daha fiş aramak yok", False),
        ("CRM", "Müşterinin tüm geçmişi tek ekranda, sipariş ritmine göre hatırlatmalar, teklif panosu ve yapay zekâ asistanı.", "live", "Hiçbir müşteri unutulmaz", False),
        ("Web siteleri", "Fotoğraf yüklemeli talep, WhatsApp, hesaplayıcı ve galeri; iş akışlarınıza bağlı.", "live", "Talepler eksiksiz gelir", False),
        ("Büfe ve perakende", "Telefonda stok yönetimi, kasa bağlantısı, raf fotoğrafından sipariş ve satış rakamları.", "live", "Kâğıtsız dolu raflar", False),
        ("Kuaför ve berber", "Online randevu, müşteri kartı ve WhatsApp hatırlatmaları.", "live", "Daha az boş koltuk", False)],
 "en": [("Restaurant software", "Online booking with deposit, guest link, 3D floor plan, waiting list, guest file, till connection and profit report. <a href=\"/en/gastro/\">Learn more</a>", "live", "Full tables, fewer no-shows", True),
        ("Wholesale and trades", "3D configurator, validation rules, material and cutting lists, dealer portal and AI order intake. <a href=\"/en/handel/\">Learn more</a>", "live", "An order in 1–2 instead of 10–20 minutes", False),
        ("Bookkeeping", "Snap the receipt, PDF to your tax adviser, booking prepared, e-invoices read too in wholesale and trade. <a href=\"/en/buchhaltung/\">Learn more</a>", "live", "Never search for a receipt again", False),
        ("CRM", "Full customer history on one screen, reminders based on order rhythm, quote board and AI assistant.", "live", "No customer gets forgotten", False),
        ("Websites", "Requests with photo upload, WhatsApp, calculators and galleries, connected to your processes.", "live", "Requests arrive complete", False),
        ("Kiosk and retail", "Stock on your phone, till connection, reordering from a shelf photo and sales figures.", "live", "Full shelves without paperwork", False),
        ("Hair salon and barbershop", "Online appointments, customer card and reminders by WhatsApp.", "live", "Fewer empty chairs", False)],
}

BK_STEPS = {
 "de": [("Foto", "Kassenbon, Rechnung oder Quittung mit dem Handy fotografieren. Auch mehrseitig oder als E-Mail-Anhang.", "In Sekunden erfasst"),
        ("PDF", "akilly begradigt das Bild, macht es gut lesbar und legt es als PDF ab. Die KI liest Datum, Betrag, Steuersatz und Lieferant.", "Immer lesbar abgelegt"),
        ("Steuerberatung", "Mit einem Fingertipp an Ihre Steuerberatung, gesammelt pro Monat oder sofort, mit Übergabe an DATEV.", "Ein Fingertipp statt Ordner"),
        ("Buchhaltung", "Der Beleg wird als Buchung vorbereitet: Konto-Vorschlag, Steuer, bezahlt oder offen, im Handel auch abgeglichen mit der Bank. Erst nach Freigabe gilt er.", "Weniger Tipparbeit")],
 "tr": [("Fotoğraf", "Kasa fişini, faturayı ya da makbuzu telefonla fotoğraflayın. Çok sayfalı ya da e-posta eki olarak da olur.", "Saniyeler içinde kaydedilir"),
        ("PDF", "akilly görüntüyü düzeltir, okunaklı hale getirir ve PDF olarak saklar. Yapay zekâ tarihi, tutarı, KDV oranını ve tedarikçiyi okur.", "Her zaman okunaklı arşiv"),
        ("Mali müşavir", "Tek dokunuşla mali müşavirinize, aylık toplu ya da hemen, DATEV aktarımıyla.", "Klasör yerine tek dokunuş"),
        ("Muhasebe", "Fiş kayıt olarak hazırlanır: hesap önerisi, vergi, ödendi ya da açık, ticarette ayrıca bankayla eşleştirilmiş. Onaydan sonra geçerli olur.", "Daha az elle giriş")],
 "en": [("Photo", "Snap a till receipt, invoice or receipt with your phone. Multi-page or as an email attachment works too.", "Captured in seconds"),
        ("PDF", "akilly straightens the image, makes it legible and files it as a PDF. The AI reads date, amount, VAT rate and supplier.", "Always filed legibly"),
        ("Tax adviser", "One tap sends it to your tax adviser, collected monthly or right away, with handover to DATEV.", "One tap instead of folders"),
        ("Bookkeeping", "The receipt is prepared as a booking: account suggestion, tax, paid or open, and in wholesale and trade also matched with the bank. It only counts after approval.", "Less typing")],
}

BK_FACT0 = {
 "de": ("E-Rechnung im Griff", "Seit 2025 müssen Unternehmen in Deutschland E-Rechnungen empfangen können, ab 2027 und 2028 schrittweise auch ausstellen. Im Handel liest akilly XRechnung und ZUGFeRD direkt. <a href=\"/e-rechnung/\">Ratgeber E-Rechnung</a>"),
 "tr": ("E-fatura kontrol altında", "2025'ten beri Almanya'daki şirketler e-fatura alabilmek zorunda, 2027 ve 2028'den itibaren adım adım kesmek de zorunda. Ticarette akilly XRechnung ve ZUGFeRD'yi doğrudan okur. <a href=\"/tr/e-rechnung/\">E-fatura rehberi</a>"),
 "en": ("E-invoices under control", "Since 2025 businesses in Germany must be able to receive e-invoices, and from 2027 and 2028 gradually issue them. In wholesale and trade, akilly reads XRechnung and ZUGFeRD directly. <a href=\"/en/e-rechnung/\">E-invoicing guide</a>"),
}

CHAT_TODAY = {
 "de": "<p>Das bekommen Sie mit akilly:</p><ul><li><b>Großhandel und Handwerk:</b> Händlerportal, 3D-Konfigurator, Bestellungen aus Text, PDF, Excel und Sprache, Produktions- und Lager-App, JTL-Anbindung</li><li><b>Restaurants:</b> Online-Reservierung mit Anzahlung, Gäste-Link, 3D-Saalplan, Warteliste und Gästekartei</li><li><b>Buchhaltung:</b> Beleg fotografieren, PDF an die Steuerberatung, E-Rechnungen lesen</li><li><b>Websites</b> mit Foto-Anfrage, WhatsApp und Rechnern</li><li><b>KI</b>, die Nachrichten, Fotos und Sprachnachrichten in vielen Sprachen versteht</li></ul>",
 "tr": "<p>akilly ile şunları alırsınız:</p><ul><li><b>Toptan ticaret ve zanaat:</b> bayi portalı, 3D konfigüratör, metin, PDF, Excel ve sesten sipariş, üretim ve depo uygulaması, JTL bağlantısı</li><li><b>Restoranlar:</b> kaporalı online rezervasyon, misafir bağlantısı, 3D salon planı, bekleme listesi ve misafir kartı</li><li><b>Muhasebe:</b> fişi fotoğrafla, PDF mali müşavire, e-faturaları oku</li><li>Fotoğraflı talep, WhatsApp ve hesaplayıcılı <b>web siteleri</b></li><li>Mesajları, fotoğrafları ve sesli mesajları birçok dilde anlayan <b>yapay zekâ</b></li></ul>",
 "en": "<p>Here is what you get with akilly:</p><ul><li><b>Wholesale and trades:</b> dealer portal, 3D configurator, orders from text, PDF, Excel and voice, production and warehouse app, JTL connection</li><li><b>Restaurants:</b> online booking with deposit, guest link, 3D floor plan, waiting list and guest file</li><li><b>Bookkeeping:</b> snap receipts, PDF to your tax adviser, read e-invoices</li><li><b>Websites</b> with photo requests, WhatsApp and calculators</li><li><b>AI</b> that understands messages, photos and voice notes in many languages</li></ul>",
}
CHAT_LBL = {"de": "Das bekommen Sie", "tr": "Neler alırsınız", "en": "What you get"}

CHAT_START_TODAY = {"de": "Was kann akilly?", "tr": "akilly neler yapar?", "en": "What can akilly do?"}

TOPICS = {
 6: {"de": "<p>Server in der EU, jeder Betrieb sieht nur seine Daten, jede Nacht gesichert, <a href=\"/avv.html\">Vertrag zur Auftragsverarbeitung</a> nach DSGVO. Die KI schlägt vor, entschieden wird von Menschen; nur der KI-Chat für Gäste antwortet selbst. KI-Dienste verarbeiten Inhalte auch in den USA. <a href=\"/datenschutz.html\">Datenschutz</a></p>",
     "tr": "<p>Sunucular AB'de, her işletme yalnızca kendi verisini görür, her gece yedeklenir, DSGVO'ya göre <a href=\"/avv.html\">veri işleme sözleşmesi</a>. Yapay zekâ önerir, kararı insanlar verir; yalnızca misafirler için yapay zekâ sohbeti kendisi yanıtlar. Yapay zekâ hizmetleri içerikleri ABD'de de işler. <a href=\"/datenschutz.html\">Gizlilik bildirimi (Almanca)</a></p>",
     "en": "<p>Servers in the EU, each business sees only its own data, backed up every night, <a href=\"/avv.html\">data processing agreement</a> under GDPR. The AI suggests, people decide; only the AI chat for guests answers by itself. AI services also process content in the USA. <a href=\"/datenschutz.html\">Privacy policy (German)</a></p>"},
 0: {"de": "<p>Sie nutzen <b>JTL-Wawi</b>? Dann verbinden wir unsere Module direkt: KI-Bestellannahme, Händlerportal, 3D-Konfigurator, Produktions- und Lager-App und Buchhaltung (Eingangsrechnungen → DATEV → Bankabgleich). Ohne JTL passen wir dieselben Module an Ihre Abläufe an. <a href=\"#jtl\">Kombinationen ansehen</a></p>",
     "tr": "<p><b>JTL-Wawi</b> mi kullanıyorsunuz? O zaman modüllerimizi doğrudan bağlarız: yapay zekâyla sipariş alma, bayi portalı, 3D konfigüratör, üretim ve depo uygulaması ve muhasebe (gelen faturalar → DATEV → banka eşleştirme). JTL yoksa aynı modülleri iş akışlarınıza uyarlarız. <a href=\"#jtl\">Kombinasyonlara bakın</a></p>",
     "en": "<p>Do you use <b>JTL-Wawi</b>? Then we connect our modules directly: AI order intake, dealer portal, 3D configurator, production and warehouse app and bookkeeping (incoming invoices → DATEV → bank matching). Without JTL we adapt the same modules to your processes. <a href=\"#jtl\">See the combinations</a></p>"},
 1: {"de": "<p>Ja. Das <b>CRM</b> von akilly zeigt die ganze Kundenhistorie auf einem Bildschirm, erinnert nach Bestellrhythmus, hat ein Angebots-Board, einen KI-Assistenten und lernt Kundenprofile aus E-Mails. Mit JTL oder mit Ihren eigenen Daten. <a href=\"#kontakt\">Kontakt</a></p>",
     "tr": "<p>Evet. akilly'nin <b>CRM</b>'i müşterinin tüm geçmişini tek ekranda gösterir, sipariş ritmine göre hatırlatır, teklif panosu ve yapay zekâ asistanı vardır, müşteri profillerini e-postalardan öğrenir. JTL ile ya da kendi verilerinizle. <a href=\"#kontakt\">İletişim</a></p>",
     "en": "<p>Yes. akilly's <b>CRM</b> shows the full customer history on one screen, reminds you based on order rhythm, has a quote board and an AI assistant, and learns customer profiles from emails. With JTL or with your own data. <a href=\"#kontakt\">Contact</a></p>"},
 3: {"de": "<p><b>Buchhaltung per Foto:</b> Sie fotografieren den Beleg, akilly macht ein PDF, schickt es an Ihre Steuerberatung und bereitet die Buchung vor. Im Handel liest akilly auch E-Rechnungen direkt. akilly ersetzt keine Steuerberatung. <a href=\"#buchhaltung\">Mehr</a></p>",
     "tr": "<p><b>Fotoğrafla muhasebe:</b> Fişi fotoğraflarsınız, akilly PDF yapar, mali müşavirinize gönderir ve kaydı hazırlar. Ticarette akilly e-faturaları da doğrudan okur. akilly mali müşavirin yerini tutmaz. <a href=\"#buchhaltung\">Daha fazla</a></p>",
     "en": "<p><b>Bookkeeping by photo:</b> you snap the receipt, akilly makes a PDF, sends it to your tax adviser and prepares the booking. In wholesale and trade, akilly also reads e-invoices directly. akilly does not replace your tax adviser. <a href=\"#buchhaltung\">More</a></p>"},
 10: {"de": "<p>akilly verkauft keine eigene Kasse. Wir binden Ihre vorhandene TSE-Kasse an; Anzahlungen werden dort als Anzahlung gebucht.</p>",
      "tr": "<p>akilly kendi kasasını satmaz. Mevcut TSE'li kasanızı bağlarız; kaporalar orada kapora olarak kaydedilir.</p>",
      "en": "<p>akilly does not sell its own till. We connect your existing TSE till; deposits are booked there as deposits.</p>"},
 11: {"de": "<p>Wir bauen Websites, die mit Ihren Abläufen verbunden sind: Anfrage mit Foto-Upload, WhatsApp, Rechner und Galerie. Beispiele finden Sie bei den <a href=\"/referenzen/\">Referenzen</a>.</p>",
      "tr": "<p>İş akışlarınıza bağlı web siteleri yapıyoruz: fotoğraf yüklemeli talep, WhatsApp, hesaplayıcı ve galeri. Örnekleri <a href=\"/tr/referenzen/\">referanslarda</a> bulabilirsiniz.</p>",
      "en": "<p>We build websites connected to your processes: requests with photo upload, WhatsApp, calculators and galleries. See examples among our <a href=\"/en/referenzen/\">references</a>.</p>"},
 12: {"de": "<p>Mit dem 3D-Konfigurator planen Händler und Kunden im Browser in 3D, akilly prüft automatisch und erstellt die Zuschnittliste als PDF. <a href=\"#konfigurator\">Mehr</a></p>",
      "tr": "<p>3D konfigüratörle bayiler ve müşteriler tarayıcıda 3D planlar, akilly otomatik kontrol eder ve kesim listesini PDF olarak çıkarır. <a href=\"#konfigurator\">Daha fazla</a></p>",
      "en": "<p>With the 3D configurator, dealers and customers plan in 3D in the browser; akilly checks automatically and creates the cutting list as a PDF. <a href=\"#konfigurator\">More</a></p>"},
}

P = {
 "gastro": {
  "de": {"meta_desc": "Reservierungen per Telefon, WhatsApp oder Sprachnachricht: akilly trägt sie ein, Ihr Team bestätigt. Online-Reservierung mit Anzahlung, 3D-Tischplan, Warteliste und Gewinnauswertung.",
         "hero_proof": "Online-Reservierung mit Anzahlung, Gäste-Link und 3D-Saalplan in einer App, auf jedem Handy."},
  "tr": {"meta_desc": "Telefon, WhatsApp ya da sesli mesajla gelen rezervasyonları akilly kaydeder, ekibiniz onaylar. Kaporalı online rezervasyon, 3D masa planı, bekleme listesi ve kâr analizi.",
         "hero_proof": "Kaporalı online rezervasyon, misafir bağlantısı ve 3D salon planı tek uygulamada, her telefonda."},
  "en": {"meta_desc": "Reservations by phone, WhatsApp or voice note: akilly enters them, your team confirms. Online booking with deposit, 3D table plan, waiting list and profit report.",
         "hero_proof": "Online booking with deposit, guest link and 3D floor plan in one app, on any phone."}},
 "handel": {
  "de": {"meta_desc": "Händler bestellen per Sprachnachricht, E-Mail oder Portal. akilly prüft Maße und Regeln, erstellt Material- und Zuschnittliste und übergibt an JTL oder Ihr System.",
         "hero_proof": "Mit oder ohne JTL-Wawi. Ihre Händler bestellen rund um die Uhr, auch abends und am Wochenende."},
  "tr": {"meta_desc": "Bayiler sesli mesaj, e-posta ya da portal üzerinden sipariş verir. akilly ölçüleri ve kuralları kontrol eder, malzeme ve kesim listesini çıkarır, JTL'ye ya da sisteminize aktarır.",
         "hero_proof": "JTL-Wawi ile ya da olmadan. Bayileriniz akşam ve hafta sonu dahil günün her saati sipariş verir."},
  "en": {"meta_desc": "Dealers order by voice note, email or portal. akilly checks sizes and rules, creates material and cutting lists and hands over to JTL or your system.",
         "hero_proof": "With or without JTL-Wawi. Your dealers order around the clock, evenings and weekends included."}},
 "buchhaltung": {
  "de": {"meta_desc": "Beleg fotografieren, akilly macht ein sauberes PDF, schickt es an Ihre Steuerberatung und bereitet die Buchung vor. Im Handel auch E-Rechnungen.",
         "hero_eyebrow": "Buchhaltung",
         "hero_proof": "Für jeden Betrieb, vom Kiosk bis zum Handwerk. Ihre Steuerberatung bleibt Ihre Steuerberatung."},
  "tr": {"meta_desc": "Fişi fotoğraflayın, akilly temiz bir PDF yapar, mali müşavirinize gönderir ve kaydı hazırlar. Ticarette e-faturalar da dahil.",
         "hero_eyebrow": "Muhasebe",
         "hero_proof": "Büfeden zanaatkâra her işletme için. Mali müşaviriniz yine mali müşaviriniz olarak kalır."},
  "en": {"meta_desc": "Snap a receipt, akilly makes a clean PDF, sends it to your tax adviser and prepares the booking. E-invoices too, in wholesale and trade.",
         "hero_eyebrow": "Bookkeeping",
         "hero_proof": "For every business, from kiosks to trades. Your tax adviser stays your tax adviser."}},
 "referenzen": {
  "de": {"meta_title": "Referenzen · Konfigurator, Händlerportal, Websites · akilly",
         "meta_desc": "Wie Terrasmarkt und Premlux mit akilly arbeiten: 3D-Konfigurator, KI-Bestellung aus Mail und WhatsApp, Angebote mit eigenem Logo, Website mit Schneelast-Rechner.",
         "hero_eyebrow": "Referenzen",
         "hero_h1": "Betriebe, die mit akilly arbeiten.",
         "hero_sub": "Ein Großhändler mit mehr als 60 Fachhändlern, ein Spezialist für Terrassendächer und ein Restaurant in Essen. So sieht die Arbeit mit akilly bei ihnen aus.",
         "hero_proof": "Logos und Bildschirme mit Freigabe der Unternehmen."},
  "tr": {"meta_title": "Referanslar · Konfigüratör, bayi portalı, web siteleri · akilly",
         "meta_desc": "Terrasmarkt ve Premlux akilly ile nasıl çalışıyor: 3D konfigüratör, e-posta ve WhatsApp'tan yapay zekâyla sipariş, kendi logolu teklifler, kar yükü hesaplayıcılı web sitesi.",
         "hero_eyebrow": "Referanslar",
         "hero_h1": "akilly ile çalışan işletmeler.",
         "hero_sub": "60'tan fazla bayisi olan bir toptancı, bir teras çatısı uzmanı ve Essen'de bir restoran. akilly ile çalışmak onlarda böyle görünüyor.",
         "hero_proof": "Logolar ve ekranlar firmaların izniyle."},
  "en": {"meta_title": "References · Configurator, dealer portal, websites · akilly",
         "meta_desc": "How Terrasmarkt and Premlux work with akilly: 3D configurator, AI orders from email and WhatsApp, offers with their own logo, website with snow load calculator.",
         "hero_eyebrow": "References",
         "hero_h1": "Businesses that work with akilly.",
         "hero_sub": "A wholesaler with more than 60 dealers, a terrace roof specialist and a restaurant in Essen. This is what working with akilly looks like for them.",
         "hero_proof": "Logos and screens shown with the companies' permission."}},
}

X = {
 "er_akilly_p": {"de": "Im Handel liest akilly Eingangsrechnungen als E-Rechnung (XRechnung, ZUGFeRD) und als PDF, prüft Preise, Steuer und Dubletten, gleicht mit der Bank ab und übergibt an DATEV. So erfüllen Sie die Empfangspflicht ohne Mehraufwand.",
                 "tr": "Ticarette akilly gelen faturaları e-fatura (XRechnung, ZUGFeRD) ve PDF olarak okur, fiyat, vergi ve mükerrer kayıt kontrolü yapar, bankayla eşleştirir ve DATEV'e aktarır. Böylece alma yükümlülüğünü ek iş olmadan yerine getirirsiniz.",
                 "en": "In wholesale and trade, akilly reads incoming invoices as e-invoices (XRechnung, ZUGFeRD) and as PDFs, checks prices, tax and duplicates, matches them with the bank and hands them to DATEV. You meet the duty to receive without extra work."},
 "zg_gastro": {"de": "Reservierungen per Telefon und WhatsApp, 3D-Tischplan, Anzahlung. Volle Tische, weniger No-Shows.",
               "tr": "Telefon ve WhatsApp'tan rezervasyon, 3D masa planı, kapora. Dolu masalar, daha az gelmeyen.",
               "en": "Reservations by phone and WhatsApp, 3D table plan, deposits. Full tables, fewer no-shows."},
 "zg_handel": {"de": "KI-Bestellannahme, Konfigurator, Händlerportal, mit oder ohne JTL. Bestellung in 1–2 Minuten.",
               "tr": "Yapay zekâyla sipariş alma, konfigüratör, bayi portalı, JTL ile ya da olmadan. Sipariş 1–2 dakikada.",
               "en": "AI order intake, configurator, dealer portal, with or without JTL. An order in 1–2 minutes."},
 "zg_bk": {"de": "Beleg fotografieren, PDF an die Steuerberatung, im Handel auch E-Rechnungen.",
           "tr": "Fişi fotoğrafla, PDF mali müşavire, ticarette e-faturalar da.",
           "en": "Snap a receipt, PDF to your tax adviser, e-invoices too in wholesale and trade."},
 "nav_refs": {"de": "Referenzen", "tr": "Referanslar", "en": "References"},
 "ref_more": {"de": "Alle Referenzen ansehen", "tr": "Tüm referanslara bak", "en": "See all references"},
 "ref_r_h": {"de": "Restaurant in Essen", "tr": "Essen'de bir restoran", "en": "Restaurant in Essen"},
 "ref_r_b": {"de": "Gastronomie", "tr": "Gastronomi", "en": "Restaurant"},
 "ref_r_p": {"de": "Online-Reservierung mit Anzahlung, persönlicher Gäste-Link und 3D-Saalplan, in dem das Team Tische vergibt.",
             "tr": "Kaporalı online rezervasyon, kişisel misafir bağlantısı ve ekibin masa verdiği 3D salon planı.",
             "en": "Online booking with deposit, personal guest link and a 3D floor plan in which the team assigns tables."},
 "ref_demo": {"de": "Demo öffnen", "tr": "Demoyu aç", "en": "Open the demo"},
}


def apply(C, PG):
    for k, d in T.items():
        C.T[k] = dict(d)
    C.JTL_STATUS.update(JTL_STATUS)
    for l in ("de", "tr", "en"):
        C.MODS[l] = MODS[l]
        C.BK_STEPS[l] = BK_STEPS[l]
        C.BK_FACTS[l] = [BK_FACT0[l]] + list(C.BK_FACTS[l][1:])
        C.CHAT[l]["a"]["today"] = CHAT_TODAY[l]
        C.CHAT[l]["lbl"]["today"] = CHAT_LBL[l]
    for l in C.CHAT:
        C.CHAT[l]["start"] = [o for o in C.CHAT[l]["start"] if o["id"] != "dev"]
        if l in CHAT_START_TODAY:
            for o in C.CHAT[l]["start"]:
                if o["id"] == "today":
                    o["l"] = CHAT_START_TODAY[l]
    # Einsatzorte aus Produkttexten entfernen
    for l in C.JTL_MODS:
        C.JTL_MODS[l] = [tuple(x.replace(" (Terrasmarkt, Premlux)", "") for x in row) for row in C.JTL_MODS[l]]
    for i, d in TOPICS.items():
        C.TOPICS[i].update(d)
    for page, langs in P.items():
        PG.P.setdefault(page, {})
        for l, vals in langs.items():
            PG.P[page].setdefault(l, {}).update(vals)
    PG.X.update(X)
    apply_terrasmarkt(C, PG)


# Terrasmarkt-Angaben, von Terrasmarkt am 15.12.2026 im System geprüft:
# 68 Fachhändler; eine Zeitersparnis ist nicht gemessen und steht deshalb nirgends.
TM = {
 "ref_tm_quote": {"de": "Unsere Händler planen ihre Dächer jetzt selbst in 3D. Eine Bestellung schreiben sie einfach hinein, wie eine WhatsApp. Die KI macht daraus in Sekunden die fertige Position mit Preis und 3D-Bild.", "tr": "Bayilerimiz artık çatılarını kendileri 3D olarak planlıyor. Siparişi bir WhatsApp mesajı gibi yazmaları yeterli. Yapay zekâ bunu saniyeler içinde fiyatı ve 3D görseliyle hazır bir kaleme dönüştürüyor.", "en": "Our dealers now plan their roofs themselves in 3D. They simply type in an order, like a WhatsApp message. The AI turns it into the finished item with price and 3D image in seconds."},
 "ref_tm_m2": {"de": "Dachformen, von Rechteck bis L-Form", "tr": "çatı biçimi, dikdörtgenden L biçimine", "en": "roof shapes, from rectangle to L-shape"},
 "ref_tm_c1": {"de": "Konfigurator mit 3D-Ansicht, Maßskizze und AR", "tr": "3D görünüm, ölçü çizimi ve AR'li konfigüratör", "en": "Configurator with 3D view, dimension sketch and AR"},
 "ref_tm_c4": {"de": "Planen am Handy, auch in 3D", "tr": "Telefonda planlama, 3D dahil", "en": "Planning on the phone, in 3D too"},
}
TM_BADGE = {"de": "Bestellungen rund um die Uhr", "tr": "Günün her saati sipariş", "en": "Orders around the clock"}
TM_68 = [["mehr als 60", "68"], ["Mehr als 60", "68"], ["60'tan fazla", "68"], ["more than 60", "68"], ["More than 60", "68"], ["أكثر من 60", "68"], ["più di 60", "68"], ["περισσότερους από 60", "68"], ["πάνω από 60", "68"], ["ponad 60", "68"], ["peste 60", "68"], ["более чем 60", "68"], ["более 60", "68"], ["понад 60", "68"]]


def _sentences(s):
    return re.split(r"(?<=[.])\s+", s.strip())


def n68(s):
    for a, b in TM_68:
        s = s.replace(a, b)
    return s


def apply_terrasmarkt(C, PG):
    for k, d in TM.items():
        PG.X[k] = dict(d)
    for l in ("de", "tr", "en"):
        rows = [list(r) for r in C.MODS[l]]
        rows[1][3] = TM_BADGE[l]
        C.MODS[l] = [tuple(r) for r in rows]
        zg = _sentences(PG.X["zg_handel"][l])
        PG.X["zg_handel"][l] = " ".join(zg[:-1] + [TM_BADGE[l] + "."])
        C.T["jtl_p"][l] = " ".join(_sentences(C.T["jtl_p"][l])[:-1])
        PG.P["referenzen"][l]["hero_sub"] = n68(PG.P["referenzen"][l]["hero_sub"])
        cust = [list(r) for r in C.CUST[l]]
        cust[0][2] = n68(" ".join(_sentences(cust[0][2])[:2]))
        C.CUST[l] = [tuple(r) for r in cust]
