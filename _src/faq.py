"""Häufige Fragen nach Themen (Startseite), zehn Sprachen. Gruppe 0 sind die allgemeinen Fragen aus pages.py (FAQ).
Nur Funktionen, die es gibt: Gastro laut README im Repo nirvana-iftar, Handel laut JTL_MODS und /e-rechnung/.
Zeilen: "# Gruppe", dann "Frage|Antwort". Gleiche Reihenfolge in allen Sprachen."""

TEXT = {
"de": """
# Allgemein
# Kunden und CRM
Was kann das CRM von akilly?|Im Handel: die ganze Kundenhistorie auf einem Bildschirm, Erinnerungen nach dem Bestellrhythmus, ein Angebots-Board und ein Kundenprofil aus E-Mails. In der Gastronomie: Besuche, Lieblingstisch, Allergien, Geburtstag und ein Treueprogramm.
Erkennt mein Team Stammgäste schon an der Tür?|Ja. Bei der Ankunft öffnet sich die Gästekarte von selbst, wenn es ein Stammgast ist, eine Allergie vermerkt ist oder ein Geburtstag ansteht. Gespeichert wird nur mit Einwilligung des Gastes, und er kann sie jederzeit widerrufen.
Bringt akilly Kunden zurück, die lange nicht da waren?|akilly zeigt Ihnen, wer lange nicht da war und wer bald Geburtstag hat. Die Nachricht ist vorbereitet, Sie senden sie von Ihrem eigenen Telefon. Ohne Werbeeinwilligung bleibt sie gesperrt.
# Konfigurator und Branchen
Ist der 3D-Konfigurator nur für Terrassendächer?|Nein. Terrassendächer sind unser erstes Beispiel. Produktregeln, Preise und Teile richten wir je Produktfamilie ein, zum Beispiel für Fenster, Türen oder Zäune. Ihre Kunden planen dann im Browser, ohne Installation.
Was prüft der Konfigurator, und was kommt am Ende heraus?|Jede Planung wird gegen Ihre Regeln geprüft, zum Beispiel Maße, Abstände und Sonderformen. Am Ende stehen Angebot, Stückliste, Zuschnittliste und Montageplan als PDF, dazu ein Link zum Teilen und eine AR-Ansicht.
Passt akilly zu meiner Branche?|Für Gastronomie und Großhandel gibt es fertige Module. Für Handwerk, Montage und andere Betriebe passen wir Felder, Regeln und Abläufe an. Im kostenlosen Gespräch sagen wir Ihnen offen, was es schon gibt und was wir erst einrichten müssen.
# Buchhaltung und Gewinn
Was nimmt mir akilly in der Buchhaltung ab?|Rechnung fotografieren oder als PDF hochladen: akilly liest Lieferant, Betrag und Steuer und bereitet die Unterlagen für DATEV und Ihre Steuerberatung vor. Im Handel gleicht akilly auch mit der Bank ab. Die Steuerberatung ersetzt es nicht.
Fallen doppelte Rechnungen und Preiserhöhungen auf?|Ja. Dieselbe Rechnungsnummer desselben Lieferanten wird kein zweites Mal gebucht, auch wenn sie anders geschrieben ist. Steigt ein Einkaufspreis, sehen Sie es sofort, im Restaurant bis zu den Kosten des einzelnen Gerichts.
Kann akilly E-Rechnungen lesen?|Ja, im Handel liest akilly eingehende E-Rechnungen als XRechnung und ZUGFeRD, ebenso normale PDFs. <a href="{er}">Mehr zur E-Rechnung</a>
Sehe ich, was mir wirklich übrig bleibt?|In Gastro Komplett ja: Umsatz minus Ware, Personal, Miete und alle weiteren Kosten, für Tag, Woche und Monat, vor Steuern. akilly zeigt auch, wie viel Umsatz Sie pro offenem Tag brauchen, um auf null zu kommen.
# Die feinen Details
Wird Ware doppelt gezählt, wenn erst der Lieferschein und dann die Rechnung kommt?|Nein. Der Lieferschein erhöht den Bestand, die spätere Rechnung bucht nur den Einkauf. akilly verknüpft beide.
Kann eine Bestellung an der Kasse vergessen werden?|akilly erinnert, bis jede Bestellung in der Kasse ist, und zeigt offene Posten im Bericht. Ihre TSE-Kasse bleibt dabei die Kasse.
Können Gäste am Tisch getrennt zahlen?|Ja, am eigenen Handy: alles, nur die eigenen Positionen oder gleich geteilt, mit Trinkgeld. Ohne App. Das Geld geht direkt an Sie.
Warnt der Dienstplan vor Verstößen gegen das Arbeitszeitgesetz?|Ja. akilly weist beim Planen auf fehlende Pausen, zu kurze Ruhezeiten, zu lange Tage, Regeln für unter 18-Jährige und die Minijob-Grenze hin.
Was zeige ich bei einer Hygienekontrolle?|Den HACCP-Bericht, auf Knopfdruck. Jede Messung hat Uhrzeit und Person, und kein Eintrag lässt sich nachträglich ändern. Liegt ein Wert außerhalb der Grenze, verlangt akilly eine Maßnahme.
# Kontrolle und Rechte
Entscheidet die KI allein?|Nein. Die KI liest und schlägt vor. Bestellt, gebucht und bezahlt wird erst, wenn ein Mensch bestätigt. Nur der KI-Chat für Kunden antwortet auf Fragen selbst.
Sehen alle Mitarbeiter meinen Umsatz?|Nein. In der Gastro-App sieht jede Rolle nur, was sie braucht: Die Servicekraft ihre Tische, die Schichtleitung den Abend, den Gewinn nur der Inhaber.
""",
"tr": """
# Genel
# Müşteriler ve CRM
akilly'nin CRM'i neler yapar?|Ticarette: bütün müşteri geçmişi tek ekranda, sipariş ritmine göre hatırlatma, teklif panosu ve e-postalardan müşteri profili. Restoranda: ziyaretler, sevdiği masa, alerjiler, doğum günü ve sadakat programı.
Ekibim müdavimi daha kapıda tanır mı?|Evet. Misafir geldiğinde müdavimse, alerjisi yazılıysa ya da doğum günü yakınsa misafir kartı kendiliğinden açılır. Bilgiler yalnızca misafirin izniyle kaydedilir, misafir iznini istediği an geri alır.
akilly uzun süredir gelmeyen müşteriyi geri getirmeye yardım eder mi?|akilly kimin uzun süredir gelmediğini ve kimin doğum gününün yaklaştığını gösterir. Mesaj hazırdır, kendi telefonunuzdan siz gönderirsiniz. Reklam izni yoksa gönderim kapalı kalır.
# Konfigüratör ve sektörler
3D konfigüratör yalnızca teras çatısı için mi?|Hayır. Teras çatısı ilk örneğimiz. Ürün kurallarını, fiyatları ve parçaları her ürün ailesi için ayrı kurarız, örneğin pencere, kapı ya da çit. Müşteriniz tarayıcıda planlar, hiçbir şey yüklemez.
Konfigüratör neyi kontrol eder, sonunda ne çıkar?|Her plan sizin kurallarınıza göre kontrol edilir: ölçüler, aralıklar, özel biçimler. Sonunda teklif, parça listesi, kesim listesi ve montaj planı PDF olarak hazırdır. Paylaşım bağlantısı ve AR görünümü de vardır.
akilly benim sektörüme uyar mı?|Restoran ve toptan ticaret için hazır modüller var. Zanaat, montaj ve diğer işletmeler için alanları, kuralları ve iş akışını uyarlarız. Ücretsiz görüşmede neyin hazır olduğunu, neyi kurmamız gerektiğini açıkça söyleriz.
# Muhasebe ve kâr
akilly muhasebede hangi işi üstümden alır?|Faturanın fotoğrafını çekin ya da PDF'ini yükleyin: akilly tedarikçiyi, tutarı ve vergiyi okur, belgeleri DATEV ve mali müşaviriniz için hazırlar. Ticarette bankayla eşleştirmeyi de yapar. Mali müşavirin yerini almaz.
Aynı fatura iki kez girilirse ya da fiyat artarsa fark edilir mi?|Evet. Aynı tedarikçinin aynı fatura numarası farklı yazılsa bile ikinci kez kaydedilmez. Alış fiyatı artarsa hemen görürsünüz, restoranda tek tek yemeğin maliyetine kadar.
akilly e-faturaları okur mu?|Evet, ticarette gelen e-faturaları XRechnung ve ZUGFeRD olarak okur, normal PDF'leri de. <a href="{er}">E-fatura hakkında</a>
Cebime gerçekte ne kaldığını görür müyüm?|Gastro Komplett'te evet: ciro eksi malzeme, personel, kira ve diğer bütün giderler. Gün, hafta ve ay için, vergi öncesi. Başa baş noktası için açık olduğunuz her gün ne kadar ciro gerektiğini de gösterir.
# İnce ayrıntılar
Önce irsaliye, sonra fatura gelirse mal iki kez sayılır mı?|Hayır. Stoğu irsaliye artırır, sonra gelen fatura yalnızca alışı kaydeder. akilly ikisini birbirine bağlar.
Bir sipariş kasaya girilmeden unutulabilir mi?|akilly her sipariş kasaya girene kadar hatırlatır, açık kalanı raporda gösterir. TSE kasanız esas kasa olarak kalır.
Misafirler masada hesabı bölüşebilir mi?|Evet, kendi telefonundan: hepsi, yalnızca kendi yedikleri ya da eşit bölüşerek, bahşişiyle. Uygulama gerekmez. Para doğrudan size gelir.
Vardiya planı çalışma yasasına aykırı durumu haber verir mi?|Evet. akilly planlarken eksik molayı, kısa dinlenme süresini, fazla uzun günü, 18 yaş altı kurallarını ve Minijob sınırını bildirir.
Hijyen denetiminde ne gösteririm?|HACCP raporunu, tek dokunuşla. Her ölçümde saat ve kişi yazar, hiçbir kayıt sonradan değiştirilemez. Değer sınırın dışındaysa akilly önlem girilmesini ister.
# Kontrol ve yetkiler
Yapay zekâ kendi başına karar verir mi?|Hayır. Yapay zekâ okur ve önerir. Sipariş, kayıt ve ödeme ancak bir insan onaylayınca gerçekleşir. Yalnızca müşteriler için yapay zekâ sohbeti soruları kendisi cevaplar.
Bütün çalışanlar ciromu görür mü?|Hayır. Restoran uygulamasında herkes yalnızca ihtiyacı olanı görür: garson kendi masalarını, vardiya şefi akşamı, kârı ise yalnızca işletme sahibi.
""",
"en": """
# General
# Customers and CRM
What can akilly's CRM do?|In trade: the full customer history on one screen, reminders based on ordering rhythm, a quote board and a customer profile built from emails. In restaurants: visits, favourite table, allergies, birthday and a loyalty programme.
Will my team recognise regulars at the door?|Yes. On arrival the guest card opens by itself if the guest is a regular, has a noted allergy or has a birthday coming up. Data is stored only with the guest's consent, which can be withdrawn at any time.
Does akilly help win back customers who have stayed away?|akilly shows you who has not visited for a long time and whose birthday is near. The message is prepared and you send it from your own phone. Without marketing consent it stays locked.
# Configurator and industries
Is the 3D configurator only for patio roofs?|No. Patio roofs are our first example. We set up product rules, prices and parts for each product family, for example windows, doors or fences. Your customers then plan in the browser, with nothing to install.
What does the configurator check, and what do I get at the end?|Every plan is checked against your rules, such as dimensions, spacing and special shapes. The result is a quote, parts list, cutting list and assembly plan as PDF, plus a link to share and an AR view.
Does akilly suit my industry?|There are ready-made modules for restaurants and wholesale. For trades, installation and other businesses we adapt fields, rules and workflows. In a free call we tell you openly what already exists and what we would need to set up.
# Accounting and profit
Which accounting work does akilly take off my hands?|Photograph an invoice or upload the PDF: akilly reads supplier, amount and tax and prepares the documents for DATEV and your tax adviser. In trade it also matches them with the bank. It does not replace your tax adviser.
Will I notice duplicate invoices and price increases?|Yes. The same invoice number from the same supplier is never booked twice, even if it is written differently. If a purchase price rises you see it at once, in restaurants right down to the cost of each dish.
Can akilly read e-invoices?|Yes, in trade akilly reads incoming e-invoices in XRechnung and ZUGFeRD format, as well as ordinary PDFs. <a href="{er}">More about e-invoicing</a>
Can I see what I actually have left?|With Gastro Komplett, yes: sales minus goods, staff, rent and all other costs, by day, week and month, before tax. akilly also shows the sales you need per open day to break even.
# The finer details
Are goods counted twice if the delivery note comes first and the invoice later?|No. The delivery note increases stock, and the later invoice records only the purchase. akilly links the two.
Can an order be forgotten at the till?|akilly keeps reminding you until every order is in the till and shows open items in the report. Your certified till remains your till.
Can guests split the bill at the table?|Yes, on their own phone: everything, only their own items or an even split, with a tip. No app needed. The money goes straight to you.
Does the rota warn about breaches of German working time law?|Yes. While you plan, akilly points out missing breaks, rest periods that are too short, days that are too long, rules for under-18s and the Minijob earnings limit.
What do I show at a hygiene inspection?|The HACCP report, at the touch of a button. Every reading carries a time and a person, and no entry can be changed afterwards. If a value is out of range, akilly asks for a corrective action.
# Control and permissions
Does the AI decide on its own?|No. The AI reads and suggests. Nothing is ordered, booked or paid until a person confirms it. Only the AI chat for customers answers questions by itself.
Can all employees see my sales?|No. In the restaurant app each role sees only what it needs: waiting staff their tables, the shift manager the evening, and only the owner sees the profit.
""",
"ar": """
# أسئلة عامة
# العملاء وإدارة العلاقات (CRM)
ماذا يقدم نظام CRM في akilly؟|في التجارة: سجل العميل كاملًا على شاشة واحدة، وتذكيرات حسب وتيرة الطلب، ولوحة لعروض الأسعار، وملف للعميل من رسائل البريد. وفي المطاعم: الزيارات والطاولة المفضلة والحساسية وعيد الميلاد وبرنامج ولاء.
هل يتعرف فريقي على الضيف الدائم عند الباب؟|نعم. عند الوصول تُفتح بطاقة الضيف تلقائيًا إذا كان ضيفًا دائمًا أو لديه حساسية مسجلة أو اقترب عيد ميلاده. لا تُحفظ البيانات إلا بموافقة الضيف، ويمكنه سحبها في أي وقت.
هل يساعد akilly على استعادة عملاء غابوا منذ فترة؟|يعرض لك akilly من لم يزرك منذ مدة ومن اقترب عيد ميلاده. الرسالة جاهزة وترسلها أنت من هاتفك. وبدون موافقة على الإعلانات يبقى الإرسال مقفلًا.
# أداة التصميم والقطاعات
هل أداة التصميم ثلاثية الأبعاد لأسقف الشرفات فقط؟|لا. أسقف الشرفات هي مثالنا الأول. نضبط قواعد المنتج والأسعار والقطع لكل عائلة منتجات، مثل النوافذ أو الأبواب أو الأسوار. ويخطط عملاؤك في المتصفح دون تثبيت أي شيء.
ماذا تفحص أداة التصميم، وما النتيجة النهائية؟|يُفحص كل تصميم وفق قواعدك، مثل المقاسات والمسافات والأشكال الخاصة. والنتيجة عرض سعر وقائمة قطع وقائمة قص ومخطط تركيب بصيغة PDF، مع رابط للمشاركة وعرض بالواقع المعزز.
هل يناسب akilly قطاعي؟|توجد وحدات جاهزة للمطاعم وتجارة الجملة. وللحرف والتركيب وغيرها نكيّف الحقول والقواعد وسير العمل. وفي مكالمة مجانية نخبرك بوضوح بما هو جاهز وما يحتاج إلى إعداد.
# المحاسبة والربح
ما الذي يخففه عني akilly في المحاسبة؟|صوّر الفاتورة أو ارفع ملف PDF: يقرأ akilly المورّد والمبلغ والضريبة ويجهز المستندات لنظام DATEV ولمستشارك الضريبي. وفي التجارة يطابقها أيضًا مع البنك. وهو لا يحل محل المستشار الضريبي.
هل ألاحظ الفواتير المكررة وارتفاع الأسعار؟|نعم. لا يُسجَّل رقم الفاتورة نفسه من المورّد نفسه مرتين، حتى لو كُتب بشكل مختلف. وإذا ارتفع سعر الشراء تراه فورًا، وفي المطعم حتى تكلفة كل طبق.
هل يقرأ akilly الفواتير الإلكترونية؟|نعم، في التجارة يقرأ akilly الفواتير الإلكترونية الواردة بصيغتي XRechnung وZUGFeRD، وكذلك ملفات PDF العادية. <a href="{er}">المزيد عن الفاتورة الإلكترونية</a>
هل أرى ما يتبقى لي فعلًا؟|نعم في باقة Gastro Komplett: المبيعات ناقص البضاعة والموظفين والإيجار وكل التكاليف الأخرى، لليوم والأسبوع والشهر، قبل الضرائب. ويعرض akilly أيضًا المبيعات اللازمة في كل يوم عمل لتغطية التكاليف.
# التفاصيل الدقيقة
هل تُحسب البضاعة مرتين إذا وصل إذن التسليم أولًا ثم الفاتورة؟|لا. إذن التسليم يزيد المخزون، والفاتورة اللاحقة تسجل الشراء فقط. ويربط akilly بينهما.
هل يمكن أن يُنسى طلب دون إدخاله في الصندوق؟|يذكّرك akilly حتى يدخل كل طلب في الصندوق ويعرض ما بقي مفتوحًا في التقرير. ويبقى صندوقك المعتمد هو الصندوق الأساسي.
هل يستطيع الضيوف تقسيم الفاتورة على الطاولة؟|نعم، من هواتفهم: الفاتورة كاملة أو أصنافهم فقط أو بالتساوي، مع البقشيش. دون تطبيق. والمال يصل إليك مباشرة.
هل ينبّه جدول المناوبات إلى مخالفات قانون ساعات العمل الألماني؟|نعم. ينبّهك akilly أثناء التخطيط إلى نقص الاستراحات وقصر فترات الراحة والأيام الطويلة جدًا وقواعد من هم دون 18 عامًا وحد الدخل في Minijob.
ماذا أعرض عند التفتيش الصحي؟|تقرير HACCP بضغطة واحدة. لكل قياس وقت وشخص، ولا يمكن تغيير أي تسجيل لاحقًا. وإذا خرجت القيمة عن الحد يطلب akilly إجراءً تصحيحيًا.
# التحكم والصلاحيات
هل يقرر الذكاء الاصطناعي وحده؟|لا. الذكاء الاصطناعي يقرأ ويقترح. ولا يتم أي طلب أو تسجيل أو دفع إلا بعد تأكيد إنسان. ووحدها دردشة الذكاء الاصطناعي للعملاء تجيب عن الأسئلة بنفسها.
هل يرى جميع الموظفين مبيعاتي؟|لا. في تطبيق المطعم يرى كل دور ما يحتاجه فقط: النادل طاولاته، ومسؤول المناوبة أمسيته، أما الربح فلا يراه إلا المالك.
""",
"it": """
# In generale
# Clienti e CRM
Cosa sa fare il CRM di akilly?|Nel commercio: tutta la storia del cliente in una schermata, promemoria in base al ritmo degli ordini, bacheca delle offerte e profilo cliente ricavato dalle e-mail. Nella ristorazione: visite, tavolo preferito, allergie, compleanno e programma fedeltà.
Il mio team riconosce i clienti abituali già all'ingresso?|Sì. All'arrivo la scheda si apre da sola se l'ospite è abituale, ha un'allergia annotata o compie gli anni a breve. I dati si salvano solo con il suo consenso, revocabile in ogni momento.
akilly aiuta a far tornare chi non viene da tempo?|akilly ti mostra chi non viene da tempo e chi compie gli anni a breve. Il messaggio è pronto e lo invii dal tuo telefono. Senza consenso alla pubblicità resta bloccato.
# Configuratore e settori
Il configuratore 3D serve solo per le tettoie da terrazza?|No. Le tettoie sono il nostro primo esempio. Regole, prezzi e componenti si impostano per ogni famiglia di prodotti, ad esempio finestre, porte o recinzioni. I tuoi clienti progettano nel browser, senza installare nulla.
Cosa controlla il configuratore e cosa ottengo alla fine?|Ogni progetto viene controllato secondo le tue regole, ad esempio misure, distanze e forme speciali. Alla fine hai offerta, distinta dei pezzi, lista di taglio e piano di montaggio in PDF, più un link da condividere e la vista AR.
akilly è adatto al mio settore?|Per ristorazione e ingrosso ci sono moduli pronti. Per artigiani, montaggio e altre attività adattiamo campi, regole e flussi di lavoro. Nel colloquio gratuito ti diciamo chiaramente cosa esiste già e cosa va impostato.
# Contabilità e utile
Quale lavoro contabile mi toglie akilly?|Fotografa la fattura o carica il PDF: akilly legge fornitore, importo e imposta e prepara i documenti per DATEV e il commercialista. Nel commercio li abbina anche alla banca. Non sostituisce il commercialista.
Mi accorgo di fatture doppie e aumenti di prezzo?|Sì. Lo stesso numero di fattura dello stesso fornitore non viene registrato due volte, anche se è scritto in modo diverso. Se un prezzo d'acquisto sale lo vedi subito, nel ristorante fino al costo del singolo piatto.
akilly legge le fatture elettroniche?|Sì, nel commercio akilly legge le fatture elettroniche ricevute nei formati XRechnung e ZUGFeRD, oltre ai normali PDF. <a href="{er}">Di più sulla fattura elettronica</a>
Vedo quanto mi resta davvero?|Con Gastro Komplett sì: incasso meno merce, personale, affitto e tutti gli altri costi, per giorno, settimana e mese, prima delle imposte. akilly mostra anche quanto devi incassare per ogni giorno di apertura per andare in pari.
# I dettagli che contano
La merce viene contata due volte se arriva prima la bolla e poi la fattura?|No. La bolla aumenta le scorte, la fattura successiva registra solo l'acquisto. akilly collega le due.
Un ordine può essere dimenticato in cassa?|akilly lo ricorda finché ogni ordine non è in cassa e mostra nel report ciò che è rimasto aperto. La tua cassa certificata resta la cassa.
Gli ospiti possono dividere il conto al tavolo?|Sì, dal proprio telefono: tutto, solo le proprie voci o in parti uguali, con mancia. Senza app. I soldi arrivano direttamente a te.
Il piano turni avvisa se non rispetto la legge tedesca sull'orario di lavoro?|Sì. Mentre pianifichi, akilly segnala pause mancanti, riposi troppo brevi, giornate troppo lunghe, regole per i minori di 18 anni e il limite del Minijob.
Cosa mostro durante un controllo igienico?|Il report HACCP, con un tocco. Ogni misurazione riporta ora e persona e nessuna registrazione si può modificare dopo. Se un valore è fuori limite, akilly chiede una misura correttiva.
# Controllo e permessi
L'IA decide da sola?|No. L'IA legge e propone. Si ordina, si registra e si paga solo quando una persona conferma. Solo la chat IA per i clienti risponde da sola alle domande.
Tutti i dipendenti vedono il mio incasso?|No. Nell'app per ristoranti ogni ruolo vede solo ciò che gli serve: il cameriere i suoi tavoli, il responsabile di turno la serata, l'utile solo il titolare.
""",
"el": """
# Γενικά
# Πελάτες και CRM
Τι κάνει το CRM του akilly;|Στο εμπόριο: όλο το ιστορικό του πελάτη σε μία οθόνη, υπενθυμίσεις με βάση τον ρυθμό παραγγελιών, πίνακας προσφορών και προφίλ πελάτη από τα e-mail. Στην εστίαση: επισκέψεις, αγαπημένο τραπέζι, αλλεργίες, γενέθλια και πρόγραμμα επιβράβευσης.
Αναγνωρίζει η ομάδα μου τους τακτικούς πελάτες από την πόρτα;|Ναι. Κατά την άφιξη η κάρτα ανοίγει μόνη της, αν ο πελάτης είναι τακτικός, έχει σημειωμένη αλλεργία ή πλησιάζουν τα γενέθλιά του. Τα στοιχεία αποθηκεύονται μόνο με τη συγκατάθεσή του, που ανακαλείται όποτε θέλει.
Βοηθά το akilly να ξανάρθουν πελάτες που έχουν καιρό να φανούν;|Το akilly δείχνει ποιος έχει καιρό να έρθει και ποιος έχει σύντομα γενέθλια. Το μήνυμα είναι έτοιμο και το στέλνετε από το δικό σας τηλέφωνο. Χωρίς συγκατάθεση για διαφήμιση μένει κλειδωμένο.
# Διαμορφωτής και κλάδοι
Ο διαμορφωτής 3D είναι μόνο για στέγαστρα βεράντας;|Όχι. Τα στέγαστρα είναι το πρώτο μας παράδειγμα. Κανόνες, τιμές και εξαρτήματα ρυθμίζονται ανά οικογένεια προϊόντων, για παράδειγμα παράθυρα, πόρτες ή φράχτες. Οι πελάτες σας σχεδιάζουν στον browser, χωρίς εγκατάσταση.
Τι ελέγχει ο διαμορφωτής και τι παίρνω στο τέλος;|Κάθε σχέδιο ελέγχεται με τους δικούς σας κανόνες, όπως διαστάσεις, αποστάσεις και ειδικά σχήματα. Στο τέλος έχετε προσφορά, λίστα εξαρτημάτων, λίστα κοπής και σχέδιο τοποθέτησης σε PDF, σύνδεσμο για κοινοποίηση και προβολή AR.
Ταιριάζει το akilly στον κλάδο μου;|Για εστίαση και χονδρεμπόριο υπάρχουν έτοιμες ενότητες. Για τεχνικά επαγγέλματα, τοποθετήσεις και άλλες επιχειρήσεις προσαρμόζουμε πεδία, κανόνες και ροές. Στη δωρεάν συζήτηση σας λέμε ανοιχτά τι υπάρχει ήδη και τι πρέπει να στηθεί.
# Λογιστική και κέρδος
Ποια λογιστική δουλειά μου αφαιρεί το akilly;|Φωτογραφίστε το τιμολόγιο ή ανεβάστε το PDF: το akilly διαβάζει προμηθευτή, ποσό και φόρο και ετοιμάζει τα έγγραφα για το DATEV και τον λογιστή σας. Στο εμπόριο τα αντιστοιχίζει και με την τράπεζα. Δεν αντικαθιστά τον λογιστή.
Φαίνονται τα διπλά τιμολόγια και οι αυξήσεις τιμών;|Ναι. Ο ίδιος αριθμός τιμολογίου από τον ίδιο προμηθευτή δεν καταχωρίζεται δεύτερη φορά, ακόμη κι αν είναι γραμμένος αλλιώς. Αν ανέβει μια τιμή αγοράς, το βλέπετε αμέσως, στο εστιατόριο μέχρι το κόστος κάθε πιάτου.
Διαβάζει το akilly ηλεκτρονικά τιμολόγια;|Ναι, στο εμπόριο το akilly διαβάζει εισερχόμενα ηλεκτρονικά τιμολόγια XRechnung και ZUGFeRD, καθώς και απλά PDF. <a href="{er}">Περισσότερα για το ηλεκτρονικό τιμολόγιο</a>
Βλέπω τι μου μένει πραγματικά;|Στο Gastro Komplett ναι: τζίρος μείον υλικά, προσωπικό, ενοίκιο και όλα τα άλλα έξοδα, ανά ημέρα, εβδομάδα και μήνα, προ φόρων. Το akilly δείχνει και τον τζίρο που χρειάζεστε ανά ημέρα λειτουργίας για να καλύψετε τα έξοδα.
# Οι λεπτομέρειες
Μετριέται διπλά το εμπόρευμα αν έρθει πρώτα το δελτίο αποστολής και μετά το τιμολόγιο;|Όχι. Το δελτίο αποστολής αυξάνει το απόθεμα, το μεταγενέστερο τιμολόγιο καταχωρίζει μόνο την αγορά. Το akilly τα συνδέει.
Μπορεί να ξεχαστεί μια παραγγελία στο ταμείο;|Το akilly υπενθυμίζει μέχρι να περάσει κάθε παραγγελία στο ταμείο και δείχνει στην αναφορά ό,τι έμεινε ανοιχτό. Το πιστοποιημένο ταμείο σας παραμένει το ταμείο.
Μπορούν οι πελάτες να μοιράσουν τον λογαριασμό στο τραπέζι;|Ναι, από το κινητό τους: όλο το ποσό, μόνο τα δικά τους ή ίσα μοιρασμένα, με φιλοδώρημα. Χωρίς εφαρμογή. Τα χρήματα έρχονται απευθείας σε εσάς.
Προειδοποιεί το πρόγραμμα βαρδιών για παραβάσεις του γερμανικού νόμου για τον χρόνο εργασίας;|Ναι. Καθώς σχεδιάζετε, το akilly επισημαίνει διαλείμματα που λείπουν, πολύ σύντομη ανάπαυση, πολύ μεγάλες ημέρες, κανόνες για κάτω των 18 και το όριο Minijob.
Τι δείχνω σε υγειονομικό έλεγχο;|Την αναφορά HACCP, με ένα άγγιγμα. Κάθε μέτρηση έχει ώρα και άτομο και καμία καταχώριση δεν αλλάζει εκ των υστέρων. Αν μια τιμή είναι εκτός ορίου, το akilly ζητά διορθωτική ενέργεια.
# Έλεγχος και δικαιώματα
Αποφασίζει η ΤΝ μόνη της;|Όχι. Η ΤΝ διαβάζει και προτείνει. Παραγγελία, καταχώριση και πληρωμή γίνονται μόνο όταν επιβεβαιώσει άνθρωπος. Μόνο η συνομιλία ΤΝ για πελάτες απαντά μόνη της σε ερωτήσεις.
Βλέπουν όλοι οι εργαζόμενοι τον τζίρο μου;|Όχι. Στην εφαρμογή εστίασης κάθε ρόλος βλέπει μόνο ό,τι χρειάζεται: ο σερβιτόρος τα τραπέζια του, ο υπεύθυνος βάρδιας τη βραδιά, το κέρδος μόνο ο ιδιοκτήτης.
""",
"pl": """
# Ogólne
# Klienci i CRM
Co potrafi CRM w akilly?|W handlu: cała historia klienta na jednym ekranie, przypomnienia według rytmu zamówień, tablica ofert i profil klienta z e-maili. W gastronomii: wizyty, ulubiony stolik, alergie, urodziny i program lojalnościowy.
Czy mój zespół rozpozna stałego gościa już w drzwiach?|Tak. Po przyjściu gościa karta otwiera się sama, jeśli to stały gość, ma zapisaną alergię lub zbliżają się jego urodziny. Dane zapisujemy tylko za zgodą gościa, którą może on w każdej chwili wycofać.
Czy akilly pomaga odzyskać klientów, których dawno nie było?|akilly pokazuje, kogo dawno nie było i kto ma wkrótce urodziny. Wiadomość jest gotowa, wysyłasz ją z własnego telefonu. Bez zgody na reklamę pozostaje zablokowana.
# Konfigurator i branże
Czy konfigurator 3D służy tylko do zadaszeń tarasów?|Nie. Zadaszenia to nasz pierwszy przykład. Reguły, ceny i części ustawiamy dla każdej rodziny produktów, na przykład okien, drzwi lub ogrodzeń. Klienci projektują w przeglądarce, bez instalacji.
Co sprawdza konfigurator i co dostaję na końcu?|Każdy projekt jest sprawdzany według Twoich reguł, na przykład wymiary, odstępy i kształty specjalne. Na końcu masz ofertę, listę części, listę cięcia i plan montażu w PDF, a także link do udostępnienia i widok AR.
Czy akilly pasuje do mojej branży?|Dla gastronomii i hurtu są gotowe moduły. Dla rzemiosła, montażu i innych firm dostosowujemy pola, reguły i procesy. W bezpłatnej rozmowie mówimy otwarcie, co już jest, a co trzeba dopiero skonfigurować.
# Księgowość i zysk
Jaką pracę księgową przejmuje akilly?|Zrób zdjęcie faktury lub wgraj PDF: akilly odczytuje dostawcę, kwotę i podatek oraz przygotowuje dokumenty dla DATEV i doradcy podatkowego. W handlu uzgadnia je też z bankiem. Nie zastępuje doradcy podatkowego.
Czy zauważę podwójne faktury i podwyżki cen?|Tak. Ten sam numer faktury od tego samego dostawcy nie zostanie zaksięgowany drugi raz, nawet jeśli jest zapisany inaczej. Gdy cena zakupu rośnie, widzisz to od razu, w restauracji aż do kosztu pojedynczego dania.
Czy akilly czyta e-faktury?|Tak, w handlu akilly odczytuje przychodzące e-faktury w formatach XRechnung i ZUGFeRD, a także zwykłe pliki PDF. <a href="{er}">Więcej o e-fakturze</a>
Czy zobaczę, ile naprawdę mi zostaje?|W pakiecie Gastro Komplett tak: obrót minus towar, personel, czynsz i wszystkie inne koszty, za dzień, tydzień i miesiąc, przed podatkiem. akilly pokazuje też, jaki obrót na każdy dzień otwarcia pokrywa koszty.
# Ważne szczegóły
Czy towar zostanie policzony dwa razy, gdy najpierw przyjdzie dowód dostawy, a potem faktura?|Nie. Dowód dostawy zwiększa stan magazynu, a późniejsza faktura zapisuje tylko zakup. akilly łączy oba dokumenty.
Czy można zapomnieć o wprowadzeniu zamówienia do kasy?|akilly przypomina, dopóki każde zamówienie nie trafi do kasy, i pokazuje w raporcie otwarte pozycje. Twoja certyfikowana kasa pozostaje kasą.
Czy goście mogą podzielić rachunek przy stoliku?|Tak, na własnym telefonie: całość, tylko swoje pozycje albo po równo, z napiwkiem. Bez aplikacji. Pieniądze trafiają bezpośrednio do Ciebie.
Czy grafik ostrzega przed naruszeniem niemieckiego prawa o czasie pracy?|Tak. Podczas planowania akilly wskazuje brak przerw, zbyt krótki odpoczynek, zbyt długie dni, zasady dla osób poniżej 18 lat i limit Minijob.
Co pokażę podczas kontroli sanitarnej?|Raport HACCP, jednym dotknięciem. Każdy pomiar ma godzinę i osobę, a żadnego wpisu nie da się później zmienić. Gdy wartość przekracza granicę, akilly wymaga działania korygującego.
# Kontrola i uprawnienia
Czy AI decyduje sama?|Nie. AI czyta i proponuje. Zamówienie, księgowanie i płatność następują dopiero po potwierdzeniu przez człowieka. Tylko czat AI dla klientów sam odpowiada na pytania.
Czy wszyscy pracownicy widzą mój obrót?|Nie. W aplikacji dla gastronomii każda rola widzi tylko to, czego potrzebuje: kelner swoje stoliki, kierownik zmiany cały wieczór, a zysk tylko właściciel.
""",
"ro": """
# General
# Clienți și CRM
Ce poate face CRM-ul akilly?|În comerț: tot istoricul clientului pe un singur ecran, mementouri după ritmul comenzilor, panou de oferte și profil de client din e-mailuri. În restaurante: vizite, masa preferată, alergii, ziua de naștere și program de fidelitate.
Echipa mea recunoaște clienții fideli chiar de la ușă?|Da. La sosire, fișa se deschide singură dacă oaspetele este fidel, are o alergie notată sau își serbează curând ziua. Datele se salvează doar cu acordul lui, pe care îl poate retrage oricând.
akilly ajută la recâștigarea clienților care nu au mai venit de mult?|akilly îți arată cine nu a mai venit de mult și cine își serbează curând ziua. Mesajul este pregătit, îl trimiți de pe telefonul tău. Fără acord pentru publicitate rămâne blocat.
# Configurator și domenii
Configuratorul 3D este doar pentru acoperișuri de terasă?|Nu. Acoperișurile de terasă sunt primul nostru exemplu. Regulile, prețurile și piesele se stabilesc pentru fiecare familie de produse, de exemplu ferestre, uși sau garduri. Clienții tăi proiectează în browser, fără instalare.
Ce verifică configuratorul și ce primesc la final?|Fiecare proiect este verificat după regulile tale, de exemplu dimensiuni, distanțe și forme speciale. La final ai oferta, lista de piese, lista de debitare și planul de montaj în PDF, plus un link de distribuit și vizualizare AR.
Se potrivește akilly domeniului meu?|Pentru restaurante și comerț en gros există module gata făcute. Pentru meșteșuguri, montaj și alte firme adaptăm câmpuri, reguli și fluxuri. În discuția gratuită îți spunem deschis ce există deja și ce trebuie configurat.
# Contabilitate și profit
Ce muncă de contabilitate preia akilly?|Fotografiezi factura sau încarci PDF-ul: akilly citește furnizorul, suma și taxa și pregătește documentele pentru DATEV și consultantul fiscal. În comerț le compară și cu banca. Nu înlocuiește consultantul fiscal.
Observ facturile duble și creșterile de preț?|Da. Același număr de factură de la același furnizor nu se înregistrează a doua oară, chiar dacă este scris altfel. Dacă un preț de achiziție crește, vezi imediat, în restaurant până la costul fiecărui fel de mâncare.
akilly citește facturi electronice?|Da, în comerț akilly citește facturile electronice primite în formatele XRechnung și ZUGFeRD, precum și PDF-uri obișnuite. <a href="{er}">Mai multe despre factura electronică</a>
Văd cât îmi rămâne cu adevărat?|Cu Gastro Komplett, da: vânzări minus marfă, personal, chirie și toate celelalte costuri, pe zi, săptămână și lună, înainte de impozit. akilly arată și ce vânzări îți trebuie pe zi de deschidere ca să acoperi costurile.
# Detaliile fine
Marfa se numără de două ori dacă vine întâi avizul și apoi factura?|Nu. Avizul de livrare crește stocul, iar factura de mai târziu înregistrează doar achiziția. akilly le leagă între ele.
Poate fi uitată o comandă la casă?|akilly îți amintește până când fiecare comandă ajunge în casă și arată în raport ce a rămas deschis. Casa ta certificată rămâne casa de bază.
Pot oaspeții să împartă nota la masă?|Da, de pe propriul telefon: tot, doar produsele proprii sau în părți egale, cu bacșiș. Fără aplicație. Banii ajung direct la tine.
Programul de ture avertizează asupra încălcării legii germane privind timpul de lucru?|Da. La planificare, akilly semnalează pauze lipsă, odihnă prea scurtă, zile prea lungi, reguli pentru cei sub 18 ani și limita Minijob.
Ce arăt la un control de igienă?|Raportul HACCP, cu o atingere. Fiecare măsurare are oră și persoană, iar nicio înregistrare nu se poate modifica ulterior. Dacă o valoare depășește limita, akilly cere o măsură corectivă.
# Control și drepturi
IA decide singură?|Nu. IA citește și propune. Se comandă, se înregistrează și se plătește abia după ce confirmă un om. Doar chatul IA pentru clienți răspunde singur la întrebări.
Toți angajații îmi văd vânzările?|Nu. În aplicația pentru restaurante fiecare rol vede doar ce îi trebuie: ospătarul mesele lui, șeful de tură seara, iar profitul doar proprietarul.
""",
"ru": """
# Общие вопросы
# Клиенты и CRM
Что умеет CRM в akilly?|В торговле: вся история клиента на одном экране, напоминания по ритму заказов, доска предложений и профиль клиента из писем. В ресторане: визиты, любимый стол, аллергии, день рождения и программа лояльности.
Узнает ли команда постоянного гостя уже на входе?|Да. Когда гость приходит, карточка открывается сама, если это постоянный гость, отмечена аллергия или скоро день рождения. Данные сохраняются только с согласия гостя, и он может отозвать его в любой момент.
Помогает ли akilly вернуть клиентов, которые давно не приходили?|akilly показывает, кто давно не был и у кого скоро день рождения. Сообщение готово, вы отправляете его со своего телефона. Без согласия на рекламу отправка заблокирована.
# Конфигуратор и отрасли
3D-конфигуратор только для навесов над террасой?|Нет. Навесы — наш первый пример. Правила, цены и детали мы настраиваем для каждой группы товаров, например для окон, дверей или заборов. Ваши клиенты проектируют в браузере, ничего не устанавливая.
Что проверяет конфигуратор и что получается в итоге?|Каждый проект проверяется по вашим правилам: размеры, расстояния, особые формы. В итоге готовы предложение, список деталей, карта раскроя и план монтажа в PDF, а также ссылка и просмотр в AR.
Подходит ли akilly для моей отрасли?|Для ресторанов и оптовой торговли есть готовые модули. Для ремесла, монтажа и других компаний мы адаптируем поля, правила и процессы. На бесплатной встрече честно скажем, что уже есть, а что нужно настроить.
# Бухгалтерия и прибыль
Какую бухгалтерскую работу берёт на себя akilly?|Сфотографируйте счёт или загрузите PDF: akilly прочитает поставщика, сумму и налог и подготовит документы для DATEV и налогового консультанта. В торговле он также сверяет их с банком. Консультанта он не заменяет.
Заметны ли повторные счета и рост цен?|Да. Один и тот же номер счёта того же поставщика не проводится второй раз, даже если записан иначе. Если закупочная цена растёт, вы видите это сразу, в ресторане вплоть до себестоимости блюда.
Читает ли akilly электронные счета?|Да, в торговле akilly читает входящие электронные счета XRechnung и ZUGFeRD, а также обычные PDF. <a href="{er}">Подробнее об электронных счетах</a>
Увижу ли я, сколько остаётся на самом деле?|В Gastro Komplett да: оборот минус товар, персонал, аренда и все остальные расходы за день, неделю и месяц, до налогов. akilly показывает и оборот, который нужен за рабочий день, чтобы выйти в ноль.
# Тонкости
Посчитается ли товар дважды, если сначала пришла накладная, а потом счёт?|Нет. Накладная увеличивает остаток, а более поздний счёт записывает только закупку. akilly связывает их.
Можно ли забыть пробить заказ на кассе?|akilly напоминает, пока каждый заказ не окажется в кассе, и показывает открытые позиции в отчёте. Ваша сертифицированная касса остаётся основной.
Могут ли гости разделить счёт за столом?|Да, со своего телефона: весь счёт, только свои позиции или поровну, с чаевыми. Без приложения. Деньги поступают сразу вам.
Предупреждает ли график смен о нарушениях немецкого закона о рабочем времени?|Да. При планировании akilly указывает на пропущенные перерывы, слишком короткий отдых, слишком длинные дни, правила для лиц до 18 лет и лимит Minijob.
Что показать при санитарной проверке?|Отчёт HACCP, одним касанием. У каждого измерения есть время и имя, и ни одну запись нельзя изменить задним числом. Если значение вне нормы, akilly требует указать меру.
# Контроль и права
ИИ решает сам?|Нет. ИИ читает и предлагает. Заказ, проводка и оплата происходят только после подтверждения человеком. Только ИИ-чат для клиентов сам отвечает на вопросы.
Видят ли все сотрудники мой оборот?|Нет. В приложении для ресторанов каждая роль видит только нужное: официант свои столы, старший смены весь вечер, а прибыль только владелец.
""",
"uk": """
# Загальні питання
# Клієнти та CRM
Що вміє CRM в akilly?|У торгівлі: вся історія клієнта на одному екрані, нагадування за ритмом замовлень, дошка пропозицій і профіль клієнта з листів. У ресторані: візити, улюблений стіл, алергії, день народження та програма лояльності.
Чи впізнає команда постійного гостя вже на вході?|Так. Коли гість приходить, картка відкривається сама, якщо це постійний гість, позначена алергія або скоро день народження. Дані зберігаються лише за згодою гостя, і він може відкликати її будь-коли.
Чи допомагає akilly повернути клієнтів, які давно не приходили?|akilly показує, хто давно не був і в кого скоро день народження. Повідомлення готове, ви надсилаєте його зі свого телефону. Без згоди на рекламу надсилання заблоковане.
# Конфігуратор і галузі
3D-конфігуратор лише для навісів над терасою?|Ні. Навіси — наш перший приклад. Правила, ціни й деталі ми налаштовуємо для кожної групи товарів, наприклад для вікон, дверей чи парканів. Ваші клієнти проєктують у браузері, нічого не встановлюючи.
Що перевіряє конфігуратор і що виходить у підсумку?|Кожен проєкт перевіряється за вашими правилами: розміри, відстані, особливі форми. У підсумку готові пропозиція, список деталей, карта розкрою та план монтажу в PDF, а також посилання й перегляд в AR.
Чи підходить akilly для моєї галузі?|Для ресторанів і гуртової торгівлі є готові модулі. Для ремесла, монтажу та інших компаній ми адаптуємо поля, правила й процеси. На безкоштовній розмові чесно скажемо, що вже є, а що треба налаштувати.
# Бухгалтерія та прибуток
Яку бухгалтерську роботу бере на себе akilly?|Сфотографуйте рахунок або завантажте PDF: akilly прочитає постачальника, суму й податок і підготує документи для DATEV та податкового консультанта. У торгівлі він також звіряє їх із банком. Консультанта він не замінює.
Чи помітні повторні рахунки та зростання цін?|Так. Той самий номер рахунку від того самого постачальника не проводиться вдруге, навіть якщо записаний інакше. Якщо закупівельна ціна зростає, ви бачите це одразу, у ресторані аж до собівартості страви.
Чи читає akilly електронні рахунки?|Так, у торгівлі akilly читає вхідні електронні рахунки XRechnung і ZUGFeRD, а також звичайні PDF. <a href="{er}">Докладніше про електронні рахунки</a>
Чи побачу я, скільки залишається насправді?|У Gastro Komplett так: оборот мінус товар, персонал, оренда та всі інші витрати за день, тиждень і місяць, до податків. akilly показує й оборот, потрібний за робочий день, щоб вийти в нуль.
# Тонкощі
Чи порахується товар двічі, якщо спершу прийшла накладна, а потім рахунок?|Ні. Накладна збільшує залишок, а пізніший рахунок записує лише закупівлю. akilly пов'язує їх.
Чи можна забути провести замовлення через касу?|akilly нагадує, доки кожне замовлення не буде в касі, і показує відкриті позиції у звіті. Ваша сертифікована каса залишається основною.
Чи можуть гості розділити рахунок за столом?|Так, зі свого телефону: увесь рахунок, лише свої позиції або порівну, з чайовими. Без застосунку. Гроші надходять одразу вам.
Чи попереджає графік змін про порушення німецького закону про робочий час?|Так. Під час планування akilly вказує на пропущені перерви, надто короткий відпочинок, надто довгі дні, правила для осіб до 18 років і ліміт Minijob.
Що показати під час санітарної перевірки?|Звіт HACCP, одним дотиком. Кожен вимір має час і ім'я, і жоден запис не можна змінити заднім числом. Якщо значення поза нормою, akilly вимагає вказати захід.
# Контроль і права
ШІ вирішує сам?|Ні. ШІ читає й пропонує. Замовлення, проведення й оплата відбуваються лише після підтвердження людиною. Лише ШІ-чат для клієнтів сам відповідає на запитання.
Чи бачать усі працівники мій оборот?|Ні. У застосунку для ресторанів кожна роль бачить лише потрібне: офіціант свої столи, старший зміни весь вечір, а прибуток лише власник.
""",
}


def groups(lang, general, home):
    """[(Überschrift, [(Frage, Antwort), …]), …]; general = allgemeine Fragen für Gruppe 0."""
    out = []
    for line in TEXT[lang].strip().split("\n"):
        if line.startswith("# "):
            out.append((line[2:], []))
        else:
            q, a = line.split("|")
            out[-1][1].append((q, "<p>" + a.replace("{er}", home + "e-rechnung/") + "</p>"))
    out[0][1].extend(general)
    return out


assert len({tuple(x[:1] == "#" for x in t.strip().split("\n")) for t in TEXT.values()}) == 1, "faq.py: Sprachen ungleich"
