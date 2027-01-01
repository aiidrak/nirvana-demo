# Erster Bildschirm der Startseite in allen zehn Sprachen: spricht Gastronomie an (Entscheidung 01.01.2027).
# Der Telefonassistent ist noch nicht verfügbar: Telefon steht nirgends als Eingangskanal, nur als „Demnächst“ (SOON).
HOME = {  # Zeile über der Überschrift, Überschrift, Text
 "de": ("Für Restaurants, Pizzerien und Cafés", "Reservierung, Bestellung, Rechnung: fertig zum Bestätigen.", "Nachricht, Foto oder Sprachnachricht teilen: akilly versteht, prüft und bereitet alles vor. Ihr Team bestätigt nur noch. Auch für Handel und andere Betriebe."),
 "tr": ("Restoran, pizzacı ve kafeler için", "Rezervasyon, sipariş, fatura: hepsi onayınıza hazır.", "Mesajı, fotoğrafı ya da sesli mesajı paylaşın: akilly anlar, kontrol eder ve her şeyi hazırlar. Ekibiniz sadece onaylar. Toptan, perakende ve diğer işletmeler için de."),
 "en": ("For restaurants, pizzerias and cafés", "Bookings, orders, invoices: ready for your OK.", "Share a message, photo or voice note: akilly understands, checks and prepares everything. Your team just confirms. Also for retail, wholesale and other businesses."),
 "ar": ("للمطاعم ومحلات البيتزا والمقاهي", "الحجوزات والطلبات والفواتير: جاهزة لموافقتك.", "شارك رسالة أو صورة أو رسالة صوتية: akilly يفهم ويفحص ويجهّز كل شيء. وفريقك يؤكد فقط. ومناسب أيضًا للتجارة والمنشآت الأخرى."),
 "it": ("Per ristoranti, pizzerie e bar", "Prenotazioni, ordini, fatture: pronti per il tuo ok.", "Condividi un messaggio, una foto o un vocale: akilly capisce, verifica e prepara tutto. Il tuo team deve solo confermare. Anche per il commercio e altre attività."),
 "el": ("Για εστιατόρια, πιτσαρίες και καφέ", "Κρατήσεις, παραγγελίες, τιμολόγια: έτοιμα για έγκριση.", "Μοιραστείτε ένα μήνυμα, μια φωτογραφία ή ένα φωνητικό: το akilly καταλαβαίνει, ελέγχει και ετοιμάζει τα πάντα. Η ομάδα σας απλώς επιβεβαιώνει. Και για το εμπόριο και άλλες επιχειρήσεις."),
 "pl": ("Dla restauracji, pizzerii i kawiarni", "Rezerwacje, zamówienia, faktury: gotowe do zatwierdzenia.", "Udostępnij wiadomość, zdjęcie lub nagranie głosowe: akilly rozumie, sprawdza i przygotowuje wszystko. Twój zespół tylko potwierdza. Także dla handlu i innych firm."),
 "ro": ("Pentru restaurante, pizzerii și cafenele", "Rezervări, comenzi, facturi: gata de confirmat.", "Trimite un mesaj, o fotografie sau un mesaj vocal: akilly înțelege, verifică și pregătește totul. Echipa ta doar confirmă. Și pentru comerț și alte afaceri."),
 "ru": ("Для ресторанов, пиццерий и кафе", "Брони, заказы, счета: готовы к подтверждению.", "Поделитесь сообщением, фото или голосовым: akilly понимает, проверяет и готовит всё. Вашей команде остаётся только подтвердить. Подходит и для торговли, и для других компаний."),
 "uk": ("Для ресторанів, піцерій і кафе", "Бронювання, замовлення, рахунки: готові до підтвердження.", "Поділіться повідомленням, фото або голосовим: akilly розуміє, перевіряє й готує все. Вашій команді лишається тільки підтвердити. Підходить і для торгівлі, і для інших компаній."),
}
SOON = {
 "de": "Demnächst: Telefonassistent, der Reservierungen annimmt.", "tr": "Yakında: rezervasyon alan telefon asistanı.", "en": "Coming soon: a phone assistant that takes bookings.",
 "ar": "قريبًا: مساعد هاتفي يستقبل الحجوزات.", "it": "In arrivo: un assistente telefonico che prende le prenotazioni.", "el": "Σύντομα: τηλεφωνικός βοηθός που δέχεται κρατήσεις.",
 "pl": "Wkrótce: asystent telefoniczny, który przyjmuje rezerwacje.", "ro": "În curând: un asistent telefonic care preia rezervări.", "ru": "Скоро: телефонный помощник, который принимает брони.", "uk": "Незабаром: телефонний помічник, який приймає бронювання.",
}
FEED_ORDER = (1, 2, 5, 4, 0, 3)  # Restaurantbeispiele zuerst
# Wortlaut -> Ersatz (Startseite: Beschreibung, Gastro-Karte, Schritt 1; Gastro-Seite: Beschreibung, Text)
NO_PHONE = {
 "de": [("per Nachricht, Telefon, Foto", "per Nachricht, Foto"), ("Reservierungen per Telefon und WhatsApp", "Reservierungen per WhatsApp und online"), ("Foto, Sprache, Telefon", "Foto, Sprache"), ("per Telefon, WhatsApp oder", "per E-Mail, WhatsApp oder")],
 "tr": [("Mesaj, telefon, fotoğraf", "Mesaj, fotoğraf"), ("Telefon ve WhatsApp'tan rezervasyon", "WhatsApp'tan ve online rezervasyon"), ("fotoğraf, ses, telefon", "fotoğraf, ses"), ("Telefon, WhatsApp ya da", "E-posta, WhatsApp ya da"), ("telefonla, WhatsApp'tan ya da", "e-postayla, WhatsApp'tan ya da")],
 "en": [("by message, phone, photo", "by message, photo"), ("by phone and WhatsApp", "by WhatsApp and online"), ("photo, voice, phone", "photo, voice"), ("by phone, WhatsApp or", "by email, WhatsApp or")],
 "ar": [("عبر الرسائل أو الهاتف أو الصور", "عبر الرسائل أو الصور"), ("عبر الهاتف وواتساب", "عبر واتساب والإنترنت"), ("صورة، صوت، هاتف", "صورة، صوت"), ("عبر الهاتف أو واتساب", "عبر البريد الإلكتروني أو واتساب")],
 "it": [("via messaggio, telefono, foto", "via messaggio, foto"), ("Prenotazioni per telefono e WhatsApp", "Prenotazioni via WhatsApp e online"), ("foto, voce, telefono", "foto, voce"), ("per telefono, WhatsApp o", "via e-mail, WhatsApp o")],
 "el": [("με μήνυμα, τηλέφωνο, φωτογραφία", "με μήνυμα, φωτογραφία"), ("Κρατήσεις μέσω τηλεφώνου και WhatsApp", "Κρατήσεις μέσω WhatsApp και online"), ("φωτογραφία, φωνή, τηλέφωνο", "φωτογραφία, φωνή"), ("μέσω τηλεφώνου, WhatsApp ή", "μέσω email, WhatsApp ή"), ("έρχονται τηλεφωνικά, μέσω WhatsApp", "έρχονται μέσω email, WhatsApp")],
 "pl": [("przez wiadomość, telefon, zdjęcie", "przez wiadomość, zdjęcie"), ("Rezerwacje przez telefon i WhatsApp", "Rezerwacje przez WhatsApp i online"), ("zdjęcie, głos, telefon", "zdjęcie, głos"), ("przez telefon, WhatsApp lub", "przez e-mail, WhatsApp lub"), ("telefonicznie, przez WhatsApp", "e-mailem, przez WhatsApp")],
 "ro": [("prin mesaj, telefon, fotografie", "prin mesaj, fotografie"), ("Rezervări prin telefon și WhatsApp", "Rezervări prin WhatsApp și online"), ("fotografie, voce, telefon", "fotografie, voce"), ("prin telefon, WhatsApp sau", "prin e-mail, WhatsApp sau")],
 "ru": [("через сообщения, телефон, фото", "через сообщения, фото"), ("Брони по телефону и в WhatsApp", "Брони в WhatsApp и онлайн"), ("фото, голос, телефон", "фото, голос"), ("по телефону, в WhatsApp или", "по e-mail, в WhatsApp или")],
 "uk": [("через повідомлення, телефон, фото", "через повідомлення, фото"), ("Бронювання телефоном і у WhatsApp", "Бронювання у WhatsApp та онлайн"), ("фото, голос, телефон", "фото, голос"), ("телефоном, у WhatsApp", "e-mail, у WhatsApp")],
}

def apply(v, lang, page):
    if page == "home":
        v["hero_eyebrow"], v["hero_h1"], v["hero_sub"] = HOME[lang]
        v["hero_proof"] += f'<br><span class="soon">{SOON[lang]}</span>'

def no_phone(out, lang):
    for a, b in NO_PHONE[lang]:
        out = out.replace(a, b)
    return out
