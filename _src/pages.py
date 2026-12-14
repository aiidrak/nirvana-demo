# Unterseiten (Zielgruppen), Kontaktformular und neue Startseiten-Texte.
# Jede Seite gibt es in allen Sprachen: /<slug>/, /tr/<slug>/, /en/<slug>/.
# "sections" = welche Abschnitte aus template.html auf der Seite stehen (Reihenfolge wie im Template).

WA_NUMBER = "491634837543"   # WhatsApp des Vertriebs; wird nur als Link genutzt, nicht als Text angezeigt
SUPABASE_URL = "https://jxunxvxkmdognahwkpgp.supabase.co"
SUPABASE_KEY = "sb_publishable_NKnUPoOyOxCxAUyMTXf5tQ_2sItM3nJ"   # öffentlicher Schlüssel, Schutz über Datenbankregeln

ALL = ["zielgruppen", "ablauf", "ki", "tischplan", "buchhaltung", "konfigurator", "jtl", "module", "assistent", "kunden", "prinzipien"]

PAGES = {
    "home": {"slug": "", "sections": ["zielgruppen", "ablauf", "module", "assistent", "kunden", "prinzipien"], "feed": None},
    "gastro": {"slug": "gastro/", "sections": ["ablauf", "ki", "tischplan", "assistent", "kunden", "prinzipien"], "feed": "Gastro", "branch": "gastro"},
    "handel": {"slug": "handel/", "sections": ["ablauf", "konfigurator", "jtl", "assistent", "kunden", "prinzipien"], "feed": "Groß", "branch": "trade"},
    "buchhaltung": {"slug": "buchhaltung/", "sections": ["buchhaltung", "assistent", "prinzipien"], "feed": "Rechnung", "branch": "accounting"},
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
