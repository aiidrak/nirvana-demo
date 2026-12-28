# Unterseiten (Zielgruppen), Kontaktformular und neue Startseiten-Texte.
# Jede Seite gibt es in allen Sprachen: /<slug>/, /tr/<slug>/, /en/<slug>/.
# "sections" = welche Abschnitte aus template.html auf der Seite stehen (Reihenfolge wie im Template).

WA_NUMBER = "491638811775"   # WhatsApp des Vertriebs; wird nur als Link genutzt, nicht als Text angezeigt
SUPABASE_URL = "https://jxunxvxkmdognahwkpgp.supabase.co"
SUPABASE_KEY = "sb_publishable_NKnUPoOyOxCxAUyMTXf5tQ_2sItM3nJ"   # öffentlicher Schlüssel, Schutz über Datenbankregeln

ALL = ["zielgruppen", "ablauf", "ki", "tischplan", "buchhaltung", "konfigurator", "jtl", "module", "assistent", "kunden", "prinzipien"]

PAGES = {
    "home": {"slug": "", "sections": ["zielgruppen", "videos", "einblick", "ablauf", "module", "kunden", "ueberuns", "einfuehrung", "faq", "assistent", "prinzipien"], "feed": None},
    "gastro": {"slug": "gastro/", "sections": ["videos", "ablauf", "ki", "tischplan", "kunden", "einfuehrung", "assistent", "prinzipien"], "feed": "Gastro", "branch": "gastro"},
    "handel": {"slug": "handel/", "sections": ["ablauf", "konfigurator", "jtl", "kunden", "einfuehrung", "assistent", "prinzipien"], "feed": "Groß", "branch": "trade"},
    "buchhaltung": {"slug": "buchhaltung/", "sections": ["buchhaltung", "einfuehrung", "assistent", "prinzipien"], "feed": "Rechnung", "branch": "accounting"},
    "sicherheit": {"slug": "sicherheit/", "sections": ["sicherheit", "ueberuns"], "feed": None, "plain": True},
    "erechnung": {"slug": "e-rechnung/", "sections": ["erechnung"], "feed": None, "plain": True, "branch": "accounting"},
    "referenzen": {"slug": "referenzen/", "sections": ["referenzen", "ueberuns", "einfuehrung"], "feed": None, "plain": True},
}

# Texte je Seite: meta_title, meta_desc, hero_h1, hero_sub, hero_proof, hero_cta1 (Ziel), nav_name
P = {
 "home": {
  "de": {"hero_h1": "Aus jeder Nachricht ein fertiger Auftrag."},
  "tr": {"hero_h1": "Her mesajdan onaya hazır bir iş."},
  "en": {"hero_h1": "Every message, a job ready to approve."},
 },
 "gastro": {
  "de": {"meta_title": "Restaurant-Software mit KI · Reservierung, 3D-Tischplan · akilly",
         "meta_desc": "Reservierungen per Telefon, WhatsApp oder Sprachnachricht: akilly trägt sie ein, Ihr Team bestätigt. Online-Reservierung mit Anzahlung und 3D-Tischplan, live in einem Restaurant in Essen.",
         "hero_eyebrow": "Gastronomie",
         "hero_h1": "Restaurant-Software, die Anfragen versteht.",
         "hero_sub": "Reservierungen kommen per Telefon, WhatsApp oder Sprachnachricht. akilly liest Datum, Uhrzeit und Personen, schlägt einen Tisch im 3D-Tischplan vor und bereitet die Antwort vor. Ihr Team bestätigt mit einem Fingertipp.",
         "hero_proof": "Live in einem Restaurant in Essen: Online-Reservierung mit Anzahlung, Gäste-Link und 3D-Saalplan."},
  "tr": {"meta_title": "Yapay zekâlı restoran yazılımı · Rezervasyon, 3D masa planı · akilly",
         "meta_desc": "Telefon, WhatsApp ya da sesli mesajla gelen rezervasyonları akilly kaydeder, ekibiniz onaylar. Kaporalı online rezervasyon ve 3D masa planı Essen'de bir restoranda canlı.",
         "hero_eyebrow": "Gastronomi",
         "hero_h1": "Talepleri anlayan restoran yazılımı.",
         "hero_sub": "Rezervasyonlar telefonla, WhatsApp'tan ya da sesli mesajla gelir. akilly tarihi, saati ve kişi sayısını okur, 3D masa planında masa önerir ve cevabı hazırlar. Ekibiniz tek dokunuşla onaylar.",
         "hero_proof": "Essen'de bir restoranda canlı: kaporalı online rezervasyon, misafir bağlantısı ve 3D salon planı."},
  "en": {"meta_title": "Restaurant software with AI · Reservations, 3D table plan · akilly",
         "meta_desc": "Reservations by phone, WhatsApp or voice note: akilly enters them, your team confirms. Online booking with deposit and a 3D table plan, live in a restaurant in Essen.",
         "hero_eyebrow": "Restaurants",
         "hero_h1": "Restaurant software that understands requests.",
         "hero_sub": "Reservations arrive by phone, WhatsApp or voice note. akilly reads date, time and party size, suggests a table in the 3D table plan and drafts the reply. Your team confirms with one tap.",
         "hero_proof": "Live in a restaurant in Essen: online booking with deposit, guest link and 3D floor plan."},
 },
 "handel": {
  "de": {"meta_title": "Software für Großhandel und Handwerk · KI-Bestellannahme, JTL · akilly",
         "meta_desc": "Händler bestellen per Sprachnachricht, E-Mail oder Portal. akilly prüft Maße und Regeln, erstellt Material- und Zuschnittliste und übergibt an JTL oder Ihr System. Im Einsatz bei Terrasmarkt.",
         "hero_eyebrow": "Großhandel und Handwerk",
         "hero_h1": "Anfrage rein, Auftrag fertig geprüft.",
         "hero_sub": "Fachhändler und Kunden bestellen per Sprachnachricht, E-Mail, Foto oder Portal. akilly liest Maße und Varianten, prüft sie gegen Ihre Regeln und erstellt Material- und Zuschnittliste. Mit oder ohne JTL.",
         "hero_proof": "Täglich im Einsatz beim Großhändler <b>Terrasmarkt</b> mit mehr als 60 Fachhändlern und bei <b>Premlux</b>."},
  "tr": {"meta_title": "Toptan ticaret ve zanaat için yazılım · Yapay zekâ ile sipariş, JTL · akilly",
         "meta_desc": "Bayiler sesli mesaj, e-posta ya da portal üzerinden sipariş verir. akilly ölçüleri ve kuralları kontrol eder, malzeme ve kesim listesini çıkarır, JTL'ye ya da sisteminize aktarır. Terrasmarkt'ta kullanımda.",
         "hero_eyebrow": "Toptan ticaret ve zanaat",
         "hero_h1": "Talep gelir, sipariş kontrol edilmiş çıkar.",
         "hero_sub": "Bayiler ve müşteriler sesli mesaj, e-posta, fotoğraf ya da portal üzerinden sipariş verir. akilly ölçüleri ve varyantları okur, kurallarınıza göre kontrol eder, malzeme ve kesim listesini hazırlar. JTL ile ya da JTL olmadan.",
         "hero_proof": "60'tan fazla bayisi olan toptancı <b>Terrasmarkt</b>'ta ve <b>Premlux</b>'te her gün kullanımda."},
  "en": {"meta_title": "Software for wholesale and trades · AI order intake, JTL · akilly",
         "meta_desc": "Dealers order by voice note, email or portal. akilly checks sizes and rules, creates material and cutting lists and hands over to JTL or your system. In use at Terrasmarkt.",
         "hero_eyebrow": "Wholesale and trades",
         "hero_h1": "Request in, order checked and ready.",
         "hero_sub": "Dealers and customers order by voice note, email, photo or portal. akilly reads sizes and variants, checks them against your rules and creates material and cutting lists. With or without JTL.",
         "hero_proof": "Used daily at wholesaler <b>Terrasmarkt</b> with more than 60 dealers, and at <b>Premlux</b>."},
 },
 "buchhaltung": {
  "de": {"meta_title": "Buchhaltung per Foto · Belege an die Steuerberatung · akilly",
         "meta_desc": "Beleg fotografieren, akilly macht ein sauberes PDF, schickt es an Ihre Steuerberatung und bereitet die Buchung vor. In Entwicklung, Pilotbetriebe gesucht.",
         "hero_eyebrow": "Buchhaltung · in Entwicklung",
         "hero_h1": "Beleg fotografieren. Den Rest bereitet akilly vor.",
         "hero_sub": "Aus dem Foto wird ein sauberes PDF. akilly liest Datum, Betrag und Steuersatz, schickt den Beleg an Ihre Steuerberatung und bereitet die Buchung vor. Ihre Kasse, Bank und DATEV bleiben, wie sie sind.",
         "hero_proof": "Ehrlich gesagt: Diese Funktion ist in Entwicklung. Wir suchen Pilotbetriebe, vom Kiosk bis zum Handwerk."},
  "tr": {"meta_title": "Fotoğrafla muhasebe · Fişler mali müşavire · akilly",
         "meta_desc": "Fişi fotoğraflayın, akilly temiz bir PDF yapar, mali müşavirinize gönderir ve kaydı hazırlar. Geliştiriliyor, pilot işletmeler aranıyor.",
         "hero_eyebrow": "Muhasebe · geliştiriliyor",
         "hero_h1": "Fişi fotoğraflayın. Gerisini akilly hazırlar.",
         "hero_sub": "Fotoğraf temiz bir PDF olur. akilly tarihi, tutarı ve KDV oranını okur, fişi mali müşavirinize gönderir ve kaydı hazırlar. Kasanız, bankanız ve DATEV olduğu gibi kalır.",
         "hero_proof": "Açıkça söyleyelim: Bu özellik geliştiriliyor. Büfeden zanaatkâra pilot işletmeler arıyoruz."},
  "en": {"meta_title": "Bookkeeping by photo · Receipts to your tax adviser · akilly",
         "meta_desc": "Snap a receipt, akilly makes a clean PDF, sends it to your tax adviser and prepares the booking. In development, pilot businesses wanted.",
         "hero_eyebrow": "Bookkeeping · in development",
         "hero_h1": "Snap the receipt. akilly prepares the rest.",
         "hero_sub": "The photo becomes a clean PDF. akilly reads date, amount and VAT rate, sends the receipt to your tax adviser and prepares the booking. Your till, bank and DATEV stay as they are.",
         "hero_proof": "To be clear: this feature is in development. We are looking for pilot businesses, from kiosks to trades."},
 },
}

# Zusätzliche Oberflächentexte (alle Seiten)
X = {
 "nav_gastro": {"de": "Gastronomie", "tr": "Gastronomi", "en": "Restaurants"},
 "nav_handel": {"de": "Handel und Handwerk", "tr": "Ticaret ve zanaat", "en": "Wholesale and trades"},
 "nav_bk2": {"de": "Buchhaltung", "tr": "Muhasebe", "en": "Bookkeeping"},
 "nav_home": {"de": "Startseite", "tr": "Ana sayfa", "en": "Home"},
 "zg_h": {"de": "Für wen ist akilly?", "tr": "akilly kimin için?", "en": "Who is akilly for?"},
 "zg_more": {"de": "Ansehen", "tr": "İncele", "en": "Take a look"},
 "zg_gastro": {"de": "Reservierungen per Telefon und WhatsApp, 3D-Tischplan, Anzahlung. Live in Essen.",
               "tr": "Telefon ve WhatsApp'tan rezervasyon, 3D masa planı, kapora. Essen'de canlı.",
               "en": "Reservations by phone and WhatsApp, 3D table plan, deposits. Live in Essen."},
 "zg_handel": {"de": "KI-Bestellannahme, Konfigurator, Händlerportal, mit oder ohne JTL. Im Einsatz bei Terrasmarkt.",
               "tr": "Yapay zekâ ile sipariş alma, konfigüratör, bayi portalı, JTL ile ya da olmadan. Terrasmarkt'ta kullanımda.",
               "en": "AI order intake, configurator, dealer portal, with or without JTL. In use at Terrasmarkt."},
 "zg_bk": {"de": "Beleg fotografieren, PDF an die Steuerberatung. In Entwicklung, Pilotbetriebe gesucht.",
           "tr": "Fişi fotoğrafla, PDF mali müşavire. Geliştiriliyor, pilot işletmeler aranıyor.",
           "en": "Snap a receipt, PDF to your tax adviser. In development, pilot businesses wanted."},
 # Kontakt
 "end_p2": {"de": "30 Minuten Gespräch, kostenlos und unverbindlich. Wir melden uns innerhalb eines Werktags.",
            "tr": "30 dakikalık görüşme, ücretsiz ve bağlayıcı değil. Bir iş günü içinde dönüş yaparız.",
            "en": "A 30-minute call, free and without obligation. We reply within one working day."},
 "wa_label": {"de": "Per WhatsApp schreiben", "tr": "WhatsApp'tan yaz", "en": "Message on WhatsApp"},
 "wa_text": {"de": "Hallo akilly, ich interessiere mich für ", "tr": "Merhaba akilly, şununla ilgileniyorum: ", "en": "Hello akilly, I'm interested in "},
 "or_direct": {"de": "Oder direkt:", "tr": "Ya da doğrudan:", "en": "Or directly:"},
 "f_name": {"de": "Ihr Name", "tr": "Adınız", "en": "Your name"},
 "f_company": {"de": "Betrieb (optional)", "tr": "İşletme (isteğe bağlı)", "en": "Business (optional)"},
 "f_contact": {"de": "E-Mail oder Telefon", "tr": "E-posta ya da telefon", "en": "Email or phone"},
 "f_branch": {"de": "Branche", "tr": "Sektör", "en": "Industry"},
 "f_b_gastro": {"de": "Gastronomie", "tr": "Gastronomi", "en": "Restaurant"},
 "f_b_trade": {"de": "Großhandel oder Handwerk", "tr": "Toptan ticaret ya da zanaat", "en": "Wholesale or trades"},
 "f_b_accounting": {"de": "Buchhaltung", "tr": "Muhasebe", "en": "Bookkeeping"},
 "f_b_other": {"de": "Andere Branche", "tr": "Diğer sektör", "en": "Other industry"},
 "f_msg": {"de": "Worum geht es? (optional)", "tr": "Konu nedir? (isteğe bağlı)", "en": "What is it about? (optional)"},
 "f_consent": {"de": "Ich bin einverstanden, dass akilly meine Angaben zur Bearbeitung meiner Anfrage speichert. Mehr in der <a href=\"/datenschutz.html\">Datenschutzerklärung</a>.",
               "tr": "akilly'nin bilgilerimi talebimi işlemek için saklamasını kabul ediyorum. Ayrıntılar <a href=\"/datenschutz.html\">gizlilik bildiriminde</a> (Almanca).",
               "en": "I agree that akilly stores my details to handle my request. More in the <a href=\"/datenschutz.html\">privacy policy</a> (German)."},
 "f_send": {"de": "Gespräch anfragen", "tr": "Görüşme iste", "en": "Request a call"},
 "f_sending": {"de": "Wird gesendet …", "tr": "Gönderiliyor …", "en": "Sending …"},
 "f_ok": {"de": "Danke! Ihre Anfrage ist da. Wir melden uns innerhalb eines Werktags.",
          "tr": "Teşekkürler! Talebiniz bize ulaştı. Bir iş günü içinde dönüş yaparız.",
          "en": "Thank you! Your request has arrived. We will get back to you within one working day."},
 "f_err": {"de": "Das hat nicht geklappt. Bitte schreiben Sie uns an <a href=\"mailto:info@akilly.de\">info@akilly.de</a> oder per WhatsApp.",
           "tr": "Gönderilemedi. Lütfen <a href=\"mailto:info@akilly.de\">info@akilly.de</a> adresine ya da WhatsApp'tan yazın.",
           "en": "That didn't work. Please write to <a href=\"mailto:info@akilly.de\">info@akilly.de</a> or on WhatsApp."},
 "f_e_name": {"de": "Bitte geben Sie Ihren Namen an.", "tr": "Lütfen adınızı yazın.", "en": "Please enter your name."},
 "f_e_contact": {"de": "Bitte geben Sie eine E-Mail-Adresse oder Telefonnummer an.", "tr": "Lütfen bir e-posta adresi ya da telefon numarası yazın.", "en": "Please enter an email address or phone number."},
 "f_e_consent": {"de": "Bitte bestätigen Sie die Einwilligung.", "tr": "Lütfen onay kutusunu işaretleyin.", "en": "Please confirm your consent."},
 "f_e_rate": {"de": "Zu viele Anfragen in kurzer Zeit. Bitte versuchen Sie es später oder schreiben Sie per WhatsApp.",
              "tr": "Kısa sürede çok fazla talep. Lütfen daha sonra deneyin ya da WhatsApp'tan yazın.",
              "en": "Too many requests in a short time. Please try later or message us on WhatsApp."},
 "f_hp": {"de": "Website (bitte leer lassen)", "tr": "Web sitesi (boş bırakın)", "en": "Website (leave empty)"},
}

# Beispiel-Eingang für die Buchhaltungsseite (Beispiele, keine echten Kundendaten)
FEED_BK = {
 "de": [["Foto · Kassenbon", "Großmarkt, 3 Positionen", "t3", "Beleg", ["12.12.2026", "40,50 €", "19 %", "PDF erstellt"]],
        ["E-Mail · Lieferant", "Rechnung als PDF im Anhang", "t1", "Rechnung", ["Getränke Müller", "318,00 €", "19 %", "an Steuerberatung"]],
        ["Foto · Tankbeleg", "Tankstelle, Diesel", "t2", "Beleg", ["11.12.2026", "62,40 €", "19 %", "Buchung vorbereitet"]]],
 "tr": [["Fotoğraf · Fiş", "Toptan market, 3 kalem", "t3", "Fiş", ["12.12.2026", "40,50 €", "%19", "PDF oluşturuldu"]],
        ["E-posta · Tedarikçi", "Ekte PDF fatura", "t1", "Fatura", ["Getränke Müller", "318,00 €", "%19", "mali müşavire"]],
        ["Fotoğraf · Akaryakıt fişi", "Benzinlik, dizel", "t2", "Fiş", ["11.12.2026", "62,40 €", "%19", "kayıt hazır"]]],
 "en": [["Photo · Till receipt", "Cash & carry, 3 items", "t3", "Receipt", ["12 Dec 2026", "€40.50", "19 %", "PDF created"]],
        ["Email · Supplier", "Invoice attached as PDF", "t1", "Invoice", ["Getränke Müller", "€318.00", "19 %", "to tax adviser"]],
        ["Photo · Fuel receipt", "Petrol station, diesel", "t2", "Receipt", ["11 Dec 2026", "€62.40", "19 %", "booking prepared"]]],
}

# Wohin ein Anker führt, wenn der Abschnitt auf der aktuellen Seite fehlt
ANCHOR_PAGE = {"tischplan": "gastro/", "ki": "gastro/", "jtl": "handel/", "konfigurator": "handel/", "buchhaltung": "buchhaltung/"}

# ---------------------------------------------------------------------------
# Vertrauen und Einführung (Dezember 2026): Wer wir sind, Einführung, Einblick,
# Sicherheit, Ratgeber E-Rechnung, Footer. Nur belegte Angaben, keine Preise.

P["sicherheit"] = {
 "de": {"meta_title": "Sicherheit und Datenschutz · Server in der EU · akilly",
        "meta_desc": "Wo akilly Ihre Daten speichert, wer darauf zugreift, wie wir sichern und was die KI darf: Server in der EU, AVV nach DSGVO, tägliche Sicherung.",
        "hero_eyebrow": "Sicherheit und Datenschutz",
        "hero_h1": "Ihre Daten liegen in der EU und gehören Ihnen.",
        "hero_sub": "Wo akilly Ihre Daten speichert, wer darauf zugreift und was passiert, wenn etwas schiefgeht. In klaren Worten, ohne Kleingedrucktes.",
        "hero_proof": "Fragen zur Sicherheit beantworten wir direkt: <a href=\"mailto:info@akilly.de\">info@akilly.de</a>"},
 "tr": {"meta_title": "Güvenlik ve veri koruma · Sunucular AB'de · akilly",
        "meta_desc": "akilly verilerinizi nerede saklar, kim erişir, nasıl yedekleriz ve yapay zekâ neye karar verebilir: sunucular AB'de, DSGVO'ya uygun AVV, günlük yedek.",
        "hero_eyebrow": "Güvenlik ve veri koruma",
        "hero_h1": "Verileriniz AB'de durur ve size aittir.",
        "hero_sub": "akilly verilerinizi nerede saklar, kim erişir, bir sorun olursa ne olur. Açık sözlerle, küçük harfli dipnot olmadan.",
        "hero_proof": "Güvenlik sorularını doğrudan cevaplıyoruz: <a href=\"mailto:info@akilly.de\">info@akilly.de</a>"},
 "en": {"meta_title": "Security and data protection · Servers in the EU · akilly",
        "meta_desc": "Where akilly stores your data, who can access it, how we back it up and what the AI may do: servers in the EU, GDPR processing agreement, daily backups.",
        "hero_eyebrow": "Security and data protection",
        "hero_h1": "Your data is stored in the EU and belongs to you.",
        "hero_sub": "Where akilly stores your data, who can access it and what happens if something goes wrong. In plain words, no small print.",
        "hero_proof": "We answer security questions directly: <a href=\"mailto:info@akilly.de\">info@akilly.de</a>"},
}

P["erechnung"] = {
 "de": {"meta_title": "E-Rechnung 2025 bis 2028: Pflichten für Betriebe · Ratgeber · akilly",
        "meta_desc": "Seit 2025 müssen alle Betriebe E-Rechnungen empfangen können, ab 2027 bei über 800.000 Euro Umsatz auch senden, ab 2028 alle. Fristen, Formate, Ausnahmen und Checkliste.",
        "hero_eyebrow": "Ratgeber · Stand Dezember 2026",
        "hero_h1": "E-Rechnung 2025 bis 2028: Was Ihr Betrieb jetzt tun muss.",
        "hero_sub": "Seit 2025 müssen alle Betriebe in Deutschland E-Rechnungen empfangen können. Ab dem 1. Januar 2027 müssen viele sie auch versenden. Das Wichtigste auf einer Seite.",
        "hero_proof": "Allgemeine Information, keine Steuerberatung. Für Ihren Fall fragen Sie bitte Ihre Steuerberatung."},
 "tr": {"meta_title": "E-fatura 2025–2028: İşletmelerin yükümlülükleri · Rehber · akilly",
        "meta_desc": "2025'ten beri tüm işletmeler e-fatura alabilmeli; 2027'den itibaren 800.000 euro üzeri cirolu işletmeler göndermeli, 2028'den itibaren herkes. Tarihler, formatlar, istisnalar ve kontrol listesi.",
        "hero_eyebrow": "Rehber · Aralık 2026 itibarıyla",
        "hero_h1": "E-fatura 2025–2028: İşletmeniz şimdi ne yapmalı?",
        "hero_sub": "2025'ten beri Almanya'daki tüm işletmeler e-fatura alabilmek zorunda. 1 Ocak 2027'den itibaren birçoğu göndermek de zorunda. En önemlileri tek sayfada.",
        "hero_proof": "Genel bilgidir, vergi danışmanlığı değildir. Kendi durumunuz için mali müşavirinize danışın."},
 "en": {"meta_title": "E-invoicing in Germany 2025 to 2028: what businesses must do · Guide · akilly",
        "meta_desc": "Since 2025 all businesses in Germany must be able to receive e-invoices; from 2027 those above €800,000 turnover must send them, from 2028 everyone. Deadlines, formats, exceptions and a checklist.",
        "hero_eyebrow": "Guide · as of December 2026",
        "hero_h1": "E-invoicing 2025 to 2028: what your business must do now.",
        "hero_sub": "Since 2025 every business in Germany must be able to receive e-invoices. From 1 January 2027 many must also send them. The essentials on one page.",
        "hero_proof": "General information, not tax advice. For your case, please ask your tax adviser."},
}

X.update({
 # Footer und Navigation
 "ft_solutions": {"de": "Lösungen", "tr": "Çözümler", "en": "Solutions"},
 "ft_company": {"de": "Unternehmen", "tr": "Şirket", "en": "Company"},
 "ft_contact": {"de": "Kontakt", "tr": "İletişim", "en": "Contact"},
 "ft_legal": {"de": "Rechtliches", "tr": "Yasal", "en": "Legal"},
 "ft_about": {"de": "Wer wir sind", "tr": "Biz kimiz", "en": "Who we are"},
 "ft_security": {"de": "Sicherheit und Datenschutz", "tr": "Güvenlik ve veri koruma", "en": "Security and data protection"},
 "ft_erech": {"de": "Ratgeber E-Rechnung", "tr": "E-fatura rehberi", "en": "E-invoicing guide"},
 "ft_updated": {"de": "Stand", "tr": "Güncelleme", "en": "Updated"},
 "ft_legal_note": {"de": "Rechtstexte auf Deutsch", "tr": "Yasal metinler Almanca", "en": "Legal texts in German"},
 # Einblick
 "eb_h": {"de": "Ein Blick in die App", "tr": "Uygulamaya bir bakış", "en": "A look inside the app"},
 "eb_p": {"de": "Echte Bildschirme aus der Restaurant-App, mit Beispieldaten. Den Konfigurator für Großhändler können Sie live ansehen.",
          "tr": "Restoran uygulamasından gerçek ekranlar, örnek verilerle. Toptancılar için konfigüratörü canlı görebilirsiniz.",
          "en": "Real screens from the restaurant app, with sample data. You can see the configurator for wholesalers live."},
 # Wer wir sind
 "ab_eyebrow": {"de": "Wer hinter akilly steht", "tr": "akilly'nin arkasında kim var", "en": "Who is behind akilly"},
 "ab_h": {"de": "Aus Dinslaken, für Betriebe wie Ihren.", "tr": "Dinslaken'den, sizin gibi işletmeler için.", "en": "From Dinslaken, for businesses like yours."},
 "ab_p": {"de": "Ein fünfköpfiges Team aus Entwicklung, Design und Beratung baut akilly in Dinslaken, mit dem Anspruch internationaler Software-Standards: mobil zuerst, barrierefrei, in zehn Sprachen und mit Datenhaltung in der EU. Jede Funktion entsteht zusammen mit Betrieben, die sie täglich nutzen. Sie sprechen direkt mit uns, auf Deutsch, Türkisch oder Englisch.",
          "tr": "Geliştirme, tasarım ve danışmanlıktan oluşan beş kişilik bir ekip, akilly'yi Dinslaken'de uluslararası yazılım standartlarında geliştiriyor: önce mobil, erişilebilir, on dilde ve verileri AB'de. Her özellik, onu her gün kullanan işletmelerle birlikte doğar. Bizimle doğrudan konuşursunuz: Almanca, Türkçe ya da İngilizce.",
          "en": "A five-person team of developers, designers and consultants builds akilly in Dinslaken to international software standards: mobile first, accessible, in ten languages and with data kept in the EU. Every feature is built together with businesses that use it every day. You talk to us directly, in German, Turkish or English."},
 "ab_s1": {"de": "Menschen im Team", "tr": "kişilik ekip", "en": "people on the team"},
 "ab_s2": {"de": "Sprachen", "tr": "dil", "en": "languages"},
 "ab_s3": {"de": "Server und Daten", "tr": "sunucular ve veriler", "en": "servers and data"},
 "ab_s4": {"de": "Barrierefreiheit nach WCAG", "tr": "WCAG'ye göre erişilebilirlik", "en": "accessibility under WCAG"},
 "ab_legal": {"de": "Terras Vertriebs- und Marketing GmbH · Geschäftsführer A. Selman Sen · Amtsgericht Gelsenkirchen HRB 17335 · Dieselstraße 25, 46539 Dinslaken",
              "tr": "Terras Vertriebs- und Marketing GmbH · Genel müdür A. Selman Sen · Gelsenkirchen Sicil Mahkemesi HRB 17335 · Dieselstraße 25, 46539 Dinslaken",
              "en": "Terras Vertriebs- und Marketing GmbH · Managing director A. Selman Sen · Gelsenkirchen local court HRB 17335 · Dieselstraße 25, 46539 Dinslaken"},
 # Referenzen
 "ref_tm_quote": {"de": "Unsere Händler planen ihre Dächer jetzt selbst in 3D und schicken Bestellungen einfach per Mail oder WhatsApp. Was früher 10 bis 20 Minuten Erfassung war, ist heute in ein bis zwei Minuten erledigt.",
                  "tr": "Bayilerimiz artık çatılarını kendileri 3D olarak planlıyor ve siparişlerini e-posta ya da WhatsApp'la gönderiyor. Eskiden 10–20 dakika süren sipariş girişi bugün bir iki dakikada bitiyor.",
                  "en": "Our dealers now plan their roofs themselves in 3D and simply send orders by email or WhatsApp. What used to take 10 to 20 minutes to enter is now done in one to two minutes."},
 "ref_pl_quote": {"de": "Kunden schicken ihre Anfrage mit Fotos direkt über die Website oder per WhatsApp. Wir haben sofort alle Angaben zusammen und können schneller ein passendes Angebot machen.",
                  "tr": "Müşteriler taleplerini fotoğraflarla birlikte doğrudan web sitesinden ya da WhatsApp'tan gönderiyor. Tüm bilgiler hemen elimizde oluyor ve uygun teklifi daha hızlı hazırlıyoruz.",
                  "en": "Customers send their request with photos straight from the website or via WhatsApp. We have all the details at once and can make a fitting offer faster."},
 "ref_tm_m1": {"de": "Fachhändler arbeiten damit", "tr": "bayi bununla çalışıyor", "en": "dealers work with it"},
 "ref_tm_m2": {"de": "Minuten je Bestellung statt 10–20", "tr": "dakika, eskiden 10–20", "en": "minutes per order instead of 10–20"},
 "ref_tm_c1": {"de": "Jedes Dach in 3D planen", "tr": "Her çatıyı 3D planlayın", "en": "Plan every roof in 3D"},
 "ref_tm_c2": {"de": "Bestellung aus Mail oder WhatsApp, die KI füllt aus", "tr": "E-posta ya da WhatsApp'tan sipariş, yapay zekâ doldurur", "en": "Order from email or WhatsApp, the AI fills it in"},
 "ref_tm_c3": {"de": "Angebot mit dem Logo des Händlers", "tr": "Bayinin logosuyla teklif", "en": "Offer with the dealer's logo"},
 "ref_pl_c": {"de": "Schneelast-Rechner auf premlux.de", "tr": "premlux.de'de kar yükü hesaplayıcı", "en": "Snow load calculator on premlux.de"},
 "ref_visit": {"de": "Website ansehen", "tr": "Siteyi incele", "en": "Visit website"},
 "ref_cfg_live": {"de": "Konfigurator ansehen", "tr": "Konfigüratöre bak", "en": "See the configurator"},
 "ab_more": {"de": "Sicherheit und Datenschutz ansehen", "tr": "Güvenlik ve veri korumaya bakın", "en": "See security and data protection"},
 # Einführung
 "ef_h": {"de": "So läuft die Einführung", "tr": "Kurulum nasıl ilerler", "en": "How getting started works"},
 "ef_p": {"de": "Sie wissen vor dem Start, was eingerichtet wird und was es kostet, schriftlich.",
          "tr": "Başlamadan önce neyin kurulacağını ve ne kadar tutacağını yazılı olarak bilirsiniz.",
          "en": "Before you start, you know in writing what will be set up and what it costs."},
 "ef_price": {"de": "Was den Preis bestimmt: welche Module Sie nutzen, wie viele Standorte Sie haben und wie viel Einrichtung nötig ist. Alle Preise sind netto, zuzüglich Mehrwertsteuer.",
              "tr": "Fiyatı belirleyen şeyler: hangi modülleri kullandığınız, kaç şubeniz olduğu ve ne kadar kurulum gerektiği. Tüm fiyatlar KDV hariç nettodur.",
              "en": "What determines the price: which modules you use, how many locations you have and how much setup is needed. All prices are net, plus VAT."},
 # Sicherheit
 "sec_h": {"de": "Zehn Antworten zu Ihren Daten", "tr": "Verileriniz hakkında on cevap", "en": "Ten answers about your data"},
 "sec_links": {"de": "Die vollständigen Texte: <a href=\"/datenschutz.html\">Datenschutzerklärung</a> und <a href=\"/avv.html\">Vertrag zur Auftragsverarbeitung</a> (auf Deutsch).",
               "tr": "Tam metinler: <a href=\"/datenschutz.html\">Gizlilik bildirimi</a> ve <a href=\"/avv.html\">veri işleme sözleşmesi</a> (Almanca).",
               "en": "The full texts: <a href=\"/datenschutz.html\">privacy policy</a> and <a href=\"/avv.html\">data processing agreement</a> (in German)."},
 # E-Rechnung
 "er_tl_h": {"de": "Die Fristen", "tr": "Tarihler", "en": "The deadlines"},
 "er_what_h": {"de": "Was als E-Rechnung zählt", "tr": "Ne e-fatura sayılır", "en": "What counts as an e-invoice"},
 "er_what_p": {"de": "XRechnung und ZUGFeRD ab Version 2.0.1. Ein PDF per E-Mail ist seit 2025 keine E-Rechnung mehr, sondern eine „sonstige Rechnung“.",
               "tr": "XRechnung ve 2.0.1 sürümünden itibaren ZUGFeRD. E-postayla gönderilen bir PDF 2025'ten beri e-fatura değil, \"diğer fatura\" sayılır.",
               "en": "XRechnung and ZUGFeRD from version 2.0.1. Since 2025, a PDF sent by email is no longer an e-invoice but an \"other invoice\"."},
 "er_exc_h": {"de": "Ausnahmen", "tr": "İstisnalar", "en": "Exceptions"},
 "er_exc_p": {"de": "Rechnungen an Privatkunden (B2C), Kleinbetragsrechnungen bis 250 Euro, Fahrausweise und bestimmte steuerfreie Leistungen. Kleinunternehmer müssen keine E-Rechnungen ausstellen, sie aber empfangen können.",
              "tr": "Bireysel müşterilere faturalar (B2C), 250 euroya kadar küçük tutarlı faturalar, yolcu biletleri ve bazı vergiden muaf hizmetler. Küçük işletmeler (Kleinunternehmer) e-fatura kesmek zorunda değildir ama alabilmelidir.",
              "en": "Invoices to private customers (B2C), small invoices up to €250, travel tickets and certain tax-exempt services. Small businesses under the Kleinunternehmer rule need not issue e-invoices but must be able to receive them."},
 "er_check_h": {"de": "Checkliste für Ihren Betrieb", "tr": "İşletmeniz için kontrol listesi", "en": "Checklist for your business"},
 "er_akilly_h": {"de": "Wobei akilly hilft", "tr": "akilly nerede yardımcı olur", "en": "Where akilly helps"},
 "er_akilly_p": {"de": "Beim Großhändler Terrasmarkt liest akilly Eingangsrechnungen als E-Rechnung und PDF, prüft Preise, Steuer und Dubletten und übergibt sie an DATEV. Für alle anderen Betriebe ist dieses Modul in Entwicklung; wir suchen Pilotbetriebe.",
                 "tr": "Toptancı Terrasmarkt'ta akilly gelen faturaları e-fatura ve PDF olarak okur, fiyat, vergi ve mükerrer kayıt kontrolü yapar ve DATEV'e aktarır. Diğer tüm işletmeler için bu modül geliştiriliyor; pilot işletmeler arıyoruz.",
                 "en": "At wholesaler Terrasmarkt, akilly reads incoming invoices as e-invoices and PDFs, checks prices, tax and duplicates and hands them to DATEV. For all other businesses this module is in development; we are looking for pilot businesses."},
 "er_akilly_cta": {"de": "Zur Buchhaltung", "tr": "Muhasebeye git", "en": "Go to bookkeeping"},
 "er_src": {"de": "Quellen", "tr": "Kaynaklar", "en": "Sources"},
 # Module gruppiert
 "mods_live": {"de": "Heute im Einsatz", "tr": "Bugün kullanımda", "en": "In use today"},
 "mods_dev": {"de": "In Entwicklung", "tr": "Geliştiriliyor", "en": "In development"},
})

EF_STEPS = {
 "de": [["Gespräch", "30 Minuten, kostenlos. Sie zeigen uns, wo heute Zeit verloren geht."],
        ["Angebot", "Sie erhalten ein schriftliches Angebot mit Modulen, Einrichtung und monatlichem Preis."],
        ["Einrichtung", "Wir richten akilly ein, übernehmen Ihre Daten wie Artikel, Tische oder Kunden und verbinden Kasse, JTL oder DATEV, wo nötig."],
        ["Schulung und Start", "Wir schulen Ihr Team und bleiben in den ersten Wochen eng an Ihrer Seite."]],
 "tr": [["Görüşme", "30 dakika, ücretsiz. Bugün nerede zaman kaybettiğinizi bize gösterirsiniz."],
        ["Teklif", "Modülleri, kurulumu ve aylık fiyatı içeren yazılı bir teklif alırsınız."],
        ["Kurulum", "akilly'yi kurarız, ürün, masa ya da müşteri gibi verilerinizi aktarırız, gerekirse kasa, JTL ya da DATEV bağlantısını yaparız."],
        ["Eğitim ve başlangıç", "Ekibinizi eğitiriz ve ilk haftalarda yakından destek oluruz."]],
 "en": [["Call", "30 minutes, free. You show us where time gets lost today."],
        ["Offer", "You receive a written offer with modules, setup and monthly price."],
        ["Setup", "We set up akilly, import your data such as products, tables or customers, and connect your till, JTL or DATEV where needed."],
        ["Training and launch", "We train your team and stay close by during the first weeks."]],
}

SEC_ITEMS = {
 "de": [["Datenbank in der EU", "Die Datenbank liegt bei Supabase in einem Rechenzentrum in Irland (EU). Nutzen Sie KI-Funktionen, verarbeiten Anthropic und Google die dafür nötigen Inhalte, auch in den USA. Alle Anbieter stehen im AVV (Anlage 3)."],
        ["Jeder Betrieb sieht nur seine Daten", "Zugriffsregeln direkt in der Datenbank trennen die Daten jedes Betriebs, nicht nur die Oberfläche."],
        ["Verschlüsselt", "Alle Verbindungen laufen über HTTPS. Die Datenbank wird beim Anbieter verschlüsselt gespeichert."],
        ["Jede Nacht gesichert", "Jede Nacht um 3 Uhr sichern wir die Datenbank zusätzlich auf ein eigenes Speichersystem und prüfen, ob sich die Sicherung wiederherstellen lässt."],
        ["Vertrag nach DSGVO", "Sie erhalten einen Vertrag zur Auftragsverarbeitung (AVV) nach Art. 28 DSGVO."],
        ["Geld fließt nie über uns", "Zahlungen per Karte (Stripe), PayPal oder Überweisung gehen direkt an Ihren Betrieb. akilly hält kein Geld."],
        ["Die KI entscheidet nichts allein", "Die KI schlägt vor, ein Mensch gibt frei. Nichts wird ohne Bestätigung bestellt, gebucht, bezahlt oder verschickt. Ausnahme: Der KI-Chat auf Ihrer Gästeseite beantwortet Fragen selbst. Er ist als KI gekennzeichnet, und Sie können ihn abschalten."],
        ["Nachrichten über Ihre Leitung", "WhatsApp- und SMS-Texte verschickt Ihr Team über Ihr eigenes Telefon und Ihren Anbieter. akilly betreibt keinen Nachrichtendienst."],
        ["Löschen auf Wunsch", "Auf Wunsch löschen wir Ihre Daten, soweit keine gesetzliche Aufbewahrungspflicht besteht."],
        ["Diese Website", "Keine Werbe-Tracker. Der Assistent speichert nichts; das Kontaktformular speichert nur, was Sie absenden, in der EU."]],
 "tr": [["Veritabanı AB'de", "Veritabanı Supabase'te, İrlanda'daki (AB) bir veri merkezinde durur. Yapay zekâ özelliklerini kullanırsanız bunun için gereken içerikleri Anthropic ve Google işler, ABD'de de. Tüm sağlayıcılar AVV'de (Ek 3) yazar."],
        ["Her işletme yalnızca kendi verisini görür", "Erişim kuralları doğrudan veritabanında her işletmenin verisini ayırır, yalnızca arayüzde değil."],
        ["Şifreli", "Tüm bağlantılar HTTPS üzerinden geçer. Veritabanı sağlayıcıda şifreli saklanır."],
        ["Her gece yedeklenir", "Her gece saat 3'te veritabanını ayrıca kendi depolama sistemimize yedekler ve yedeğin geri yüklenebildiğini kontrol ederiz."],
        ["DSGVO'ya uygun sözleşme", "DSGVO madde 28'e göre bir veri işleme sözleşmesi (AVV) alırsınız."],
        ["Para asla bizden geçmez", "Kart (Stripe), PayPal ya da havale ödemeleri doğrudan işletmenize gider. akilly para tutmaz."],
        ["Yapay zekâ tek başına karar vermez", "Yapay zekâ önerir, bir insan onaylar. Onay olmadan hiçbir şey sipariş edilmez, kaydedilmez, ödenmez ya da gönderilmez. İstisna: Misafir sayfanızdaki yapay zekâ sohbeti soruları kendisi yanıtlar. Yapay zekâ olduğu belirtilir ve isterseniz kapatabilirsiniz."],
        ["Mesajlar sizin hattınızdan", "WhatsApp ve SMS metinlerini ekibiniz kendi telefonunuz ve sağlayıcınız üzerinden gönderir. akilly mesaj servisi işletmez."],
        ["İstek üzerine silme", "Yasal saklama yükümlülüğü yoksa verilerinizi istek üzerine sileriz."],
        ["Bu web sitesi", "Reklam takibi yok. Asistan hiçbir şey saklamaz; iletişim formu yalnızca gönderdiğinizi AB'de saklar."]],
 "en": [["Database in the EU", "The database is stored with Supabase in a data centre in Ireland (EU). If you use AI features, Anthropic and Google process the content needed for them, also in the USA. All providers are listed in the processing agreement (AVV, Annex 3)."],
        ["Each business sees only its own data", "Access rules inside the database separate each business's data, not just the interface."],
        ["Encrypted", "All connections use HTTPS. The database is stored encrypted at the provider."],
        ["Backed up every night", "Every night at 3 a.m. we also back up the database to our own storage system and check that the backup can be restored."],
        ["GDPR agreement", "You receive a data processing agreement (AVV) under Art. 28 GDPR."],
        ["Money never passes through us", "Card (Stripe), PayPal or bank transfer payments go straight to your business. akilly holds no money."],
        ["The AI decides nothing on its own", "The AI suggests, a person approves. Nothing is ordered, booked, paid or sent without confirmation. Exception: the AI chat on your guest page answers questions itself. It is labelled as AI, and you can switch it off."],
        ["Messages over your own line", "Your team sends WhatsApp and SMS texts from your own phone and provider. akilly runs no messaging service."],
        ["Deletion on request", "On request we delete your data unless a legal retention duty applies."],
        ["This website", "No advertising trackers. The assistant stores nothing; the contact form stores only what you send, in the EU."]],
}

ER_TL = {
 "de": [["seit 1. Januar 2025", "Alle inländischen Unternehmen müssen E-Rechnungen empfangen können, auch Kleinunternehmer und Vereine. Dafür gibt es keine Übergangsfrist."],
        ["ab 1. Januar 2027", "Wer 2026 mehr als 800.000 Euro Umsatz hatte, muss bei Inlandsgeschäften mit anderen Unternehmen E-Rechnungen ausstellen. Kleinere Betriebe dürfen 2027 noch Papier oder PDF nutzen, PDF nur mit Zustimmung des Empfängers."],
        ["ab 1. Januar 2028", "Alle inländischen Unternehmen müssen bei Geschäften mit anderen Unternehmen E-Rechnungen ausstellen."]],
 "tr": [["1 Ocak 2025'ten beri", "Almanya'daki tüm işletmeler, küçük işletmeler ve dernekler dahil, e-fatura alabilmek zorunda. Bunun için geçiş süresi yok."],
        ["1 Ocak 2027'den itibaren", "2026'da cirosu 800.000 euroyu aşan işletmeler, yurt içi işletmeler arası satışlarda e-fatura kesmek zorunda. Daha küçük işletmeler 2027'de hâlâ kâğıt ya da PDF kullanabilir; PDF yalnızca alıcının onayıyla."],
        ["1 Ocak 2028'den itibaren", "Yurt içindeki tüm işletmeler, diğer işletmelerle yaptıkları satışlarda e-fatura kesmek zorunda."]],
 "en": [["since 1 January 2025", "All domestic businesses must be able to receive e-invoices, including small businesses and associations. There is no transition period for this."],
        ["from 1 January 2027", "Businesses with more than €800,000 turnover in 2026 must issue e-invoices for domestic B2B sales. Smaller businesses may still use paper or PDF in 2027, PDF only with the recipient's consent."],
        ["from 1 January 2028", "All domestic businesses must issue e-invoices for sales to other businesses."]],
}

ER_CHECK = {
 "de": ["Ein Postfach festlegen, in dem E-Rechnungen ankommen und gelesen werden.",
        "Prüfen, ob Ihre Kasse oder Ihr Rechnungsprogramm XRechnung oder ZUGFeRD erzeugen kann.",
        "Ihren Umsatz 2026 prüfen: Liegt er über 800.000 Euro, gilt die Pflicht schon ab 2027.",
        "Mit Ihrer Steuerberatung klären, wie E-Rechnungen geprüft, gebucht und archiviert werden."],
 "tr": ["E-faturaların geleceği ve okunacağı bir posta kutusu belirleyin.",
        "Kasanızın ya da fatura programınızın XRechnung veya ZUGFeRD üretip üretemediğini kontrol edin.",
        "2026 cironuzu kontrol edin: 800.000 euroyu aşıyorsa yükümlülük 2027'de başlar.",
        "E-faturaların nasıl kontrol edileceğini, kaydedileceğini ve arşivleneceğini mali müşavirinizle netleştirin."],
 "en": ["Set up a mailbox where e-invoices arrive and get read.",
        "Check whether your till or invoicing software can create XRechnung or ZUGFeRD.",
        "Check your 2026 turnover: above €800,000, the duty already applies from 2027.",
        "Agree with your tax adviser how e-invoices are checked, booked and archived."],
}

ER_SOURCES = [("IHK Region Stuttgart: E-Rechnungen", "https://www.ihk.de/stuttgart/fuer-unternehmen/recht-und-steuern/steuerrecht/steuermeldungen/e-rechnungen-5864496"),
              ("DIHK: E-Rechnung 2027", "https://www.dihk.de/de/serviceportal/fuer-gewerbetreibende-unternehmer/recht-regeln-und-sicherheit/e-rechnung-2027-endet-fuer-groessere-betriebe-die-allgemeine-uebergangsfrist--194590")]

# Einblick auf der Startseite: Bildschirme aus C.KI_CARDS (Index)
EINBLICK = [5, 1, 0]

# Stand der Seite (Footer)
UPDATED = "2026-12-27"


# Häufige Fragen (Startseite, mit FAQPage-Daten). Antworten: geprüfte Texte des Assistenten (C.TOPICS).
FAQ_TOPICS = [0, 4, 5, 6, 7, 8, 9]
FAQ = {
 "de": [
  "Funktioniert akilly mit JTL-Wawi?",
  "Was kostet akilly?",
  "Ersetzt akilly meine Kasse oder mein ERP?",
  "Wo liegen meine Daten, und ist akilly DSGVO-konform?",
  "In welchen Sprachen gibt es akilly?",
  "Können Kunden weiter per WhatsApp oder Sprachnachricht bestellen?",
  "Wie laufen Zahlungen und Anzahlungen?"
 ],
 "tr": [
  "akilly JTL-Wawi ile çalışır mı?",
  "akilly ne kadar tutar?",
  "akilly kasamın ya da ERP'min yerini mi alır?",
  "Verilerim nerede duruyor, akilly DSGVO'ya uygun mu?",
  "akilly hangi dillerde var?",
  "Müşteriler WhatsApp ya da sesli mesajla sipariş vermeye devam edebilir mi?",
  "Ödemeler ve kaporalar nasıl işliyor?"
 ],
 "en": [
  "Does akilly work with JTL-Wawi?",
  "What does akilly cost?",
  "Does akilly replace my till or ERP?",
  "Where is my data stored, and is akilly GDPR-compliant?",
  "Which languages is akilly available in?",
  "Can customers keep ordering by WhatsApp or voice message?",
  "How do payments and deposits work?"
 ]
}
X["faq_h"] = {"de": "Häufige Fragen", "tr": "Sık sorulan sorular", "en": "Frequently asked questions"}

# Videos: liegen zentral auf app.akilly.de/downloads/, hier nur verlinkt. Name: (Textschlüssel, Breite, Höhe, Sekunden)
VIDEO_BASE = "https://app.akilly.de/demo/downloads/video/"
VIDEO_LANGS = ("de", "tr", "en", "it", "el", "ar")
VIDEOS = {
 "product-video": ("vd_prod", 2560, 1440, 211),
 "promo-short": ("vd_promo", 1440, 2560, 58),
 "ai-inbox": ("vd_inbox", 1170, 2532, {"de": 65, "tr": 66, "en": 65, "it": 66, "el": 66, "ar": 65}),
 "tischblick": ("vd_table", 2560, 1440, 127),
 "order-flow": ("vd_order", 1920, 1080, {"de": 137, "tr": 130, "en": 127, "it": 131, "el": 142, "ar": 136}),
}
# Das erste Video steht groß, die übrigen daneben. product-video und promo-short zeigen Preise und gehören deshalb nicht auf die Website.
PAGE_VIDEOS = {"home": ["order-flow", "tischblick", "ai-inbox"], "gastro": ["order-flow", "tischblick", "ai-inbox"]}
X.update({
 "vd_h": {"de": "akilly in Videos", "tr": "Videolarla akilly", "en": "akilly in videos"},
 "vd_p": {"de": "Kurze Videos aus der Restaurant-App, mit Beispieldaten.", "tr": "Restoran uygulamasından kısa videolar, örnek verilerle.", "en": "Short videos from the restaurant app, with sample data."},
 "vd_close": {"de": "Video schließen", "tr": "Videoyu kapat", "en": "Close video"},
 "vd_en": {"de": "", "tr": "", "en": ""},
 "vd_prod_h": {"de": "akilly für Restaurants", "tr": "Restoranlar için akilly", "en": "akilly for restaurants"},
 "vd_prod_p": {"de": "Der ganze Rundgang: von der Reservierung bis zur Auswertung.", "tr": "Baştan sona tur: rezervasyondan raporlara.", "en": "The full tour: from bookings to reports."},
 "vd_promo_h": {"de": "Kurz erklärt", "tr": "Kısaca", "en": "In brief"},
 "vd_promo_p": {"de": "akilly in einer Minute.", "tr": "Bir dakikada akilly.", "en": "akilly in one minute."},
 "vd_inbox_h": {"de": "KI-Eingang", "tr": "Yapay zekâ gelen kutusu", "en": "AI inbox"},
 "vd_inbox_p": {"de": "WhatsApp, Sprachnachricht oder Screenshot: reserviert in 3 Tipps.", "tr": "WhatsApp, sesli mesaj ya da ekran görüntüsü: 3 dokunuşta rezervasyon.", "en": "WhatsApp, voice note or screenshot: booked in 3 taps."},
 "vd_table_h": {"de": "Tischblick", "tr": "Tischblick", "en": "Tischblick"},
 "vd_table_p": {"de": "Der Status Ihrer Tische, live auf einen Blick.", "tr": "Masalarınızın durumu, canlı ve tek bakışta.", "en": "The status of your tables, live at a glance."},
 "vd_order_h": {"de": "Bestellablauf", "tr": "Sipariş akışı", "en": "Order flow"},
 "vd_order_p": {"de": "Vom QR-Code am Tisch über Küche und Service bis zur Zahlung.", "tr": "Masadaki QR koddan mutfağa, servise ve ödemeye.", "en": "From the QR code at the table through kitchen and service to payment."},
})
