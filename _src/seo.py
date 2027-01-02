"""Kurze Seitentitel und Beschreibungen für Suchergebnisse.

Letzte Schicht nach allen anderen Texten: Titel höchstens 65 Zeichen,
Beschreibung höchstens 165 Zeichen. Nur Einträge, die sonst zu lang wären.
"""
T = "meta_title"
D = "meta_desc"
SEO = {
 "erechnung": {
  "de": {T: "E-Rechnung 2025 bis 2028: Pflichten für Betriebe · akilly",
         D: "Seit 2025 müssen alle Betriebe E-Rechnungen empfangen, ab 2027 bei über 800.000 Euro Umsatz auch senden, ab 2028 alle. Fristen, Formate, Ausnahmen, Checkliste."},
  "en": {T: "E-invoicing in Germany 2025 to 2028 · Guide · akilly",
         D: "Since 2025 all businesses in Germany must receive e-invoices; from 2027 those above €800,000 turnover must send them, from 2028 everyone. Deadlines and checklist."},
  "tr": {D: "2025'ten beri tüm işletmeler e-fatura alabilmeli; 2027'den itibaren 800.000 euro üzeri cirolular göndermeli, 2028'den itibaren herkes. Tarihler ve kontrol listesi."},
  "ar": {T: "الفاتورة الإلكترونية في ألمانيا 2025–2028 · دليل · akilly",
         D: "منذ 2025 على كل المنشآت في ألمانيا استلام الفواتير الإلكترونية، ومن 2027 إرسالها لمن تتجاوز مبيعاته 800.000 يورو، ومن 2028 للجميع. المواعيد والصيغ وقائمة تحقق."},
  "it": {T: "Fattura elettronica in Germania 2025–2028 · Guida · akilly",
         D: "Dal 2025 tutte le imprese in Germania devono ricevere fatture elettroniche; dal 2027 le emette chi supera 800.000 euro di fatturato, dal 2028 tutti."},
  "el": {T: "Ηλεκτρονική τιμολόγηση στη Γερμανία 2025–2028 · Οδηγός · akilly",
         D: "Από το 2025 όλες οι επιχειρήσεις στη Γερμανία λαμβάνουν ηλεκτρονικά τιμολόγια· από το 2027 τα στέλνουν όσες έχουν τζίρο άνω των 800.000 ευρώ, από το 2028 όλες."},
  "pl": {T: "E-faktura w Niemczech 2025–2028: obowiązki firm · akilly",
         D: "Od 2025 roku wszystkie firmy w Niemczech muszą odbierać e-faktury; od 2027 wysyłają je firmy z obrotem powyżej 800 000 euro, od 2028 wszystkie."},
  "ro": {T: "Factura electronică în Germania 2025–2028 · Ghid · akilly",
         D: "Din 2025 toate firmele din Germania trebuie să primească facturi electronice; din 2027 le trimit cele cu cifră de afaceri peste 800.000 de euro, din 2028 toate."},
  "ru": {T: "Электронные счета в Германии 2025–2028 · Гид · akilly",
         D: "С 2025 года все компании в Германии должны принимать электронные счета; с 2027 года их отправляют компании с оборотом свыше 800 000 евро, с 2028 года — все."},
  "uk": {T: "Електронні рахунки в Німеччині 2025–2028 · Гід · akilly",
         D: "З 2025 року всі компанії в Німеччині повинні приймати електронні рахунки; з 2027 року їх надсилають компанії з оборотом понад 800 000 євро, з 2028 року — всі."},
 },
 "gastro": {
  "de": {D: "Reservierungen per E-Mail, WhatsApp oder Sprachnachricht: akilly trägt sie ein, Ihr Team bestätigt. Anzahlung, 3D-Tischplan, Warteliste und Gewinnauswertung."},
  "en": {T: "Restaurant software with AI · Bookings, 3D table plan · akilly"},
  "tr": {T: "Yapay zekâlı restoran yazılımı · Rezervasyon, masa planı · akilly",
         D: "E-posta, WhatsApp ya da sesli mesajla gelen rezervasyonları akilly kaydeder, ekibiniz onaylar. Kapora, 3D masa planı, bekleme listesi ve kâr analizi."},
  "ar": {T: "برنامج مطاعم بالذكاء الاصطناعي · حجوزات ومخطط طاولات · akilly",
         D: "حجوزات عبر البريد الإلكتروني أو واتساب أو الرسائل الصوتية: يسجّلها akilly ويؤكدها فريقك. حجز مع عربون، مخطط طاولات ثلاثي الأبعاد، قائمة انتظار وتقرير الأرباح."},
  "it": {T: "Software per ristoranti con IA · Prenotazioni, pianta 3D · akilly",
         D: "Prenotazioni via e-mail, WhatsApp o nota vocale: akilly le inserisce, il tuo team conferma. Caparra, pianta dei tavoli in 3D, lista d'attesa e analisi dei profitti."},
  "el": {T: "Λογισμικό εστιατορίου με ΤΝ · Κρατήσεις, κάτοψη 3D · akilly",
         D: "Κρατήσεις με email, WhatsApp ή φωνητικό μήνυμα: το akilly τις καταχωρεί, η ομάδα σας επιβεβαιώνει. Προκαταβολή, 3D κάτοψη τραπεζιών, λίστα αναμονής."},
  "pl": {T: "Oprogramowanie dla restauracji z AI · Rezerwacje, plan 3D",
         D: "Rezerwacje przez e-mail, WhatsApp lub notatkę głosową: akilly je wpisuje, Twój zespół potwierdza. Zaliczka, plan stolików 3D, lista oczekujących i analiza zysku."},
  "ro": {T: "Software pentru restaurante cu IA · Rezervări, plan 3D · akilly",
         D: "Rezervări prin e-mail, WhatsApp sau mesaj vocal: akilly le introduce, echipa ta confirmă. Avans, plan de mese 3D, listă de așteptare și analiză de profit."},
  "ru": {D: "Брони по e-mail, в WhatsApp или голосовым сообщением: akilly вносит их, ваша команда подтверждает. Предоплата, 3D-план столов, лист ожидания и анализ прибыли."},
  "uk": {D: "Бронювання e-mail, у WhatsApp чи голосовим повідомленням: akilly вносить їх, ваша команда підтверджує. Передоплата, 3D-план столів, список очікування."},
 },
 "handel": {
  "de": {T: "Software für Großhandel und Handwerk · KI-Bestellannahme · akilly"},
  "tr": {T: "Toptan ve zanaat yazılımı · Yapay zekâyla sipariş · akilly",
         D: "Bayiler sesli mesaj, e-posta ya da portaldan sipariş verir. akilly ölçüleri ve kuralları kontrol eder, malzeme ve kesim listesini çıkarır, JTL'ye aktarır."},
  "ar": {T: "برمجيات لتجارة الجملة والحرف · طلبات بالذكاء الاصطناعي · akilly"},
  "el": {T: "Λογισμικό για χονδρική και τεχνίτες · Παραγγελίες με ΤΝ · akilly",
         D: "Οι μεταπωλητές παραγγέλνουν με φωνητικό μήνυμα, email ή πύλη. Το akilly ελέγχει διαστάσεις, φτιάχνει λίστες υλικών και κοπής και τις περνά στο JTL."},
  "pl": {T: "Oprogramowanie dla hurtu i rzemiosła · Zamówienia z AI · akilly",
         D: "Dealerzy zamawiają notatką głosową, e-mailem lub przez portal. akilly sprawdza wymiary i reguły, tworzy listy materiałów i cięcia i przekazuje je do JTL."},
  "ro": {T: "Software pentru en-gros și meșteșuguri · Comenzi cu IA · akilly",
         D: "Dealerii comandă prin mesaj vocal, e-mail sau portal. akilly verifică dimensiunile și regulile, creează liste de materiale și de tăiere și le transmite în JTL."},
  "ru": {D: "Дилеры заказывают голосовым сообщением, по почте или через портал. akilly проверяет размеры и правила, создаёт списки материалов и раскроя и передаёт их в JTL."},
  "uk": {D: "Дилери замовляють голосовим повідомленням, поштою або через портал. akilly перевіряє розміри й правила, створює списки матеріалів і розкрою та передає їх у JTL."},
 },
 "buchhaltung": {
  "ro": {T: "Contabilitate din poză · Bonuri la consultantul fiscal · akilly"},
 },
 "referenzen": {
  "tr": {D: "Terrasmarkt ve Premlux akilly ile nasıl çalışıyor: 3D konfigüratör, e-posta ve WhatsApp'tan yapay zekâyla sipariş, kendi logolu teklifler, kar yükü hesaplayıcı."},
  "it": {D: "Come Terrasmarkt e Premlux lavorano con akilly: configuratore 3D, ordini con IA da e-mail e WhatsApp, preventivi con il proprio logo, sito con calcolo carico neve."},
  "el": {D: "Πώς δουλεύουν η Terrasmarkt και η Premlux με το akilly: 3D configurator, παραγγελίες με ΤΝ από email και WhatsApp, προσφορές με το δικό τους λογότυπο."},
  "pl": {D: "Jak Terrasmarkt i Premlux pracują z akilly: konfigurator 3D, zamówienia przez AI z e-maili i WhatsApp, oferty z własnym logo, strona z kalkulatorem śniegu."},
  "ro": {T: "Referințe · Configurator, portal dealeri, site-uri · akilly",
         D: "Cum lucrează Terrasmarkt și Premlux cu akilly: configurator 3D, comenzi cu IA din e-mail și WhatsApp, oferte cu logoul propriu, site cu calculator de zăpadă."},
  "ru": {D: "Как Terrasmarkt и Premlux работают с akilly: 3D-конфигуратор, заказы с ИИ из почты и WhatsApp, предложения со своим логотипом, сайт с расчётом снега."},
  "uk": {D: "Як Terrasmarkt і Premlux працюють з akilly: 3D-конфігуратор, замовлення з ШІ з пошти та WhatsApp, пропозиції з власним логотипом, сайт із розрахунком снігу."},
 },
 "preise": {
  "it": {D: "Quanto costa akilly: pacchetti per ristoranti e moduli singoli con prezzo, avvio e durata. Per commercio, artigianato e contabilità un preventivo su misura."},
  "el": {D: "Πόσο κοστίζει το akilly: πακέτα εστίασης και μεμονωμένες ενότητες με τιμές, έναρξη και διάρκεια. Για εμπόριο και λογιστική, προσφορά ανάλογα με το εύρος."},
  "ro": {D: "Cât costă akilly: pachete pentru restaurante și module separate cu prețuri, pornire și durată. Pentru comerț, meșteșuguri și contabilitate, ofertă după necesar."},
 },
 "home": {
  "it": {D: "Ordini, prenotazioni e ricevute via messaggio, foto o voce: akilly li capisce, li controlla e li prepara. Pianta dei tavoli 3D, configuratore, contabilità da foto."},
  "el": {D: "Παραγγελίες, κρατήσεις και αποδείξεις με μήνυμα, φωτογραφία ή φωνή: το akilly τα ελέγχει και τα προετοιμάζει. Κάτοψη 3D, configurator, λογιστική με φωτογραφία."},
  "pl": {D: "Zamówienia, rezerwacje i paragony przez wiadomość, zdjęcie lub głos: akilly je rozumie i przygotowuje. Plan stolików 3D, konfigurator, księgowość ze zdjęcia."},
  "ro": {D: "Comenzi, rezervări și bonuri prin mesaj, fotografie sau voce: akilly le înțelege și le pregătește. Plan de mese 3D, configurator, contabilitate din fotografie."},
 },
}


def apply(v, lang, page):
    v.update(SEO.get(page, {}).get(lang, {}))
