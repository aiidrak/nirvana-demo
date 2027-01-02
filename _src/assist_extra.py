"""Zusätzliche Assistenten-Antworten aus bereits geprüften Texten der Website.

Q: Fragen aus den „Häufigen Fragen“ (faq.py, Position in der Liste), die der Assistent
   bisher nicht oder mit einer anderen Antwort beantwortet hat. Antwort = Text aus faq.py.
Preis für Handel/Handwerk und Buchhaltung: Texte der Preisseite (pr_quote_*).
Keine neuen Aussagen; nur Stichwörter, damit freie Fragen die vorhandene Antwort finden.
"""
import faq

Q = {
 0: ["crm"],
 2: ["lange nicht da", "kunden zurück", "zurückgewinn", "reaktivier", "uzun süredir gelmeyen", "gelmeyen müşteri", "geri getir", "geri kazan",
     "win back", "bring back", "lapsed", "haven't been", "riconquist", "non vengono da", "επαναφέρ", "καιρό να έρθ", "odzysk", "dawno nie był",
     "recâștig", "n-au mai venit", "вернуть клиент", "давно не был", "повернути клієнт", "давно не бул", "استعادة عملاء", "غابوا"],
 5: ["meiner branche", "meine branche", "passt akilly", "für meinen betrieb", "sektörüme", "sektorume", "bana uyar", "işletmeme uyar",
     "my industry", "my business", "right for me", "fit my", "mio settore", "κλάδο μου", "mojej branży", "domeniul meu", "domeniului meu",
     "моей отрасли", "мне подходит", "моїй галузі", "мені підходить", "قطاعي"],
 7: ["doppelte rechnung", "rechnung doppelt", "dieselbe rechnung", "preiserhöh", "aynı fatura", "fatura iki kez", "çift fatura", "mükerrer fatura", "fiyat art",
     "duplicate invoice", "same invoice", "invoice twice", "price increase", "fattura doppia", "stessa fattura", "aumento di prezzo", "aumenti di prezzo",
     "διπλά τιμολόγια", "ίδιο τιμολόγιο", "αύξηση τιμ", "podwójne faktury", "ta sama faktura", "podwyżk", "facturi duble", "aceeași factură", "scumpir",
     "двойные счета", "тот же счёт", "повышение цен", "подвійні рахунки", "той самий рахунок", "підвищення цін", "الفواتير المكررة", "الفاتورة نفسها", "ارتفاع الأسعار"],
 9: ["übrig bleib", "was bleibt mir", "unterm strich", "cebime", "elime ne", "bana ne kal", "ne kaldığını", "left over", "what is left", "what's left", "take home",
     "cosa mi resta", "mi rimane", "τι μου μένει", "ile mi zostaje", "zostaje mi", "îmi rămâne", "imi ramane", "мне остаётся", "мне остается", "мені залишається", "يتبقى لي"],
 11: ["bestellung vergess", "vergessen werden", "nicht gebongt", "unutul", "kasaya girilmeden", "forgotten", "forget an order", "not rung up", "dimentic",
      "ξεχαστ", "zapomn", "uitat", "забыт", "забут", "يُنسى", "ينسى"],
 15: ["entscheidet die ki", "ki allein", "allein entscheid", "ki von selbst", "kendi başına", "kendi kendine karar", "decide on its own", "ai decide", "decides alone",
      "decide da sola", "αποφασίζει μόν", "sama decyduje", "decyduje sam", "decide singur", "решает сам", "сам решает", "вирішує сам", "сам вирішує", "يقرر الذكاء", "يقرر وحده"],
 16: ["meinen umsatz", "umsatz sehen", "sehen alle mitarbeiter", "wer sieht", "ciromu", "ciroyu gör", "çalışanlar ciro", "kim görür", "see my revenue", "see my turnover",
      "staff see", "employees see", "who can see", "vedono il mio fatturato", "dipendenti vedono", "τζίρο μου", "βλέπουν όλοι", "widzą mój obrót", "pracownicy widzą",
      "văd toți", "cifra mea de afaceri", "видят мою выручку", "сотрудники видят", "бачать мій оборот", "працівники бачать", "يرى جميع الموظفين", "مبيعاتي"],
}

# Preisfrage + eines dieser Wörter = Angebot nach Umfang statt Gastro-Preisliste
TRADE = ["handel", "handwerk", "wholesale", "trade", "craft", "toptan", "zanaat", "ticaret", "bayi", "commercio", "artigian", "ingrosso", "χονδρικ", "εμπόρι", "τεχνίτ",
         "hurt", "rzemios", "handl", "comerț", "comert", "meșteșug", "mestesug", "en-gros", "торговл", "оптов", "ремесл", "торгівл", "гуртов", "تجارة", "الجملة", "الحرف",
         "konfigurator", "konfigüratör", "configurator", "jtl"]
ACC = ["buchhaltung", "muhasebe", "bookkeeping", "accounting", "contabilit", "λογιστ", "księgow", "бухгалтер", "محاسب"]

DEMO = ["demo", "ausprobieren", "anschauen", "denemek", "deneyebilir", "try it", "try out", "provare", "δοκιμ", "wypróbow", "încerc", "попробовать", "спробувати", "تجربة", "تجريب"]


def entries(lang, v, home, lbl):
    items = [line.split("|") for line in faq.TEXT[lang].strip().split("\n") if "|" in line]
    nx = [{"id": x, "l": lbl[x]} for x in ("contact", "home")]
    pnx = [{"id": x, "l": lbl[x]} for x in ("prices", "contact", "home")]
    out = [{"id": f"q_{i}", "kw": kw, "a": "<p>" + items[i][1].replace("{er}", home + "e-rechnung/") + "</p>", "next": nx} for i, kw in Q.items()]
    btn = f' <a href="#kontakt">{v["pr_quote_btn"]}</a>'
    out.append({"id": "p_trade", "kw": [], "a": "<p>" + v["pr_quote_handel"] + btn + "</p>", "next": pnx})
    out.append({"id": "p_acc", "kw": [], "a": "<p>" + v["pr_quote_bk"] + btn + "</p>", "next": pnx})
    out.append({"id": "demo", "kw": DEMO, "a": f'<p><a href="https://app.akilly.de/demo/gastro/">{v.get("t3_cta") or v["ref_demo"]}</a></p>', "next": nx})
    return out
