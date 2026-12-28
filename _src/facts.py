"""Wissen des Website-Assistenten aus Restaurant-Katalog, Broschüre und Videos (Stand Dezember 2026).

Die Texte stehen in facts/*.txt, ein Block je Thema, alle zehn Sprachen. Der Assistent antwortet nur mit diesen Texten.
Zeile je Sprache: "Name|Einleitung|Punkt|Punkt|…". kw = Suchwörter, next = nächste Knöpfe, link = Pfad unter app.akilly.de.
Ändert sich Katalog, Preisliste oder ein Video, hier mitziehen.
"""
import glob, os

HERE = os.path.dirname(os.path.abspath(__file__))
LANGS = ("de", "tr", "en", "it", "el", "pl", "ro", "ru", "uk", "ar")
TRY = {"de": "Live testen", "tr": "Canlı deneyin", "en": "Try it live", "it": "Prova dal vivo", "el": "Δοκιμάστε το ζωντανά", "pl": "Wypróbuj na żywo", "ro": "Încearcă live", "ru": "Попробовать вживую", "uk": "Спробувати наживо", "ar": "جرّب مباشرة"}
OPEN = {"de": "Alle Downloads öffnen", "tr": "Tüm indirmeleri aç", "en": "Open all downloads", "it": "Apri tutti i download", "el": "Όλες οι λήψεις", "pl": "Otwórz wszystkie pliki", "ro": "Deschide toate descărcările", "ru": "Открыть все загрузки", "uk": "Відкрити всі завантаження", "ar": "افتح كل التنزيلات"}
FEATURES = {
    "de": ("Alle Funktionen fürs Restaurant", "Was möchten Sie genauer wissen?"), "tr": ("Restoran için tüm özellikler", "Hangisini daha yakından görmek istersiniz?"),
    "en": ("All restaurant features", "What would you like to know more about?"), "it": ("Tutte le funzioni per ristoranti", "Cosa vuoi approfondire?"),
    "el": ("Όλες οι λειτουργίες για εστιατόρια", "Τι θέλετε να δείτε αναλυτικά;"), "pl": ("Wszystkie funkcje dla restauracji", "O czym chcesz wiedzieć więcej?"),
    "ro": ("Toate funcțiile pentru restaurant", "Despre ce vrei să afli mai mult?"), "ru": ("Все функции для ресторана", "О чём рассказать подробнее?"),
    "uk": ("Усі функції для ресторану", "Про що розповісти докладніше?"), "ar": ("كل ميزات المطاعم", "ما الذي تود معرفته بالتفصيل؟")}
FEATURE_KW = ["module", "alle funktionen", "restaurant-funktion", "modül", "tüm özellik", "özellikleri neler", "all features", "tutte le funzioni", "moduli", "λειτουργίες", "wszystkie funkcje", "moduły", "toate funcți", "все функции", "модул", "усі функції", "كل الميزات", "ميزات"]
COMPANY = ("f_start", "f_media", "f_about", "f_refs", "f_hw", "f_erech")

def _entry(block):
    f = {}
    for line in block.strip().splitlines():
        k, _, v = line.partition(":")
        f[k.strip()] = v.strip()
    e = {"id": f["== id"], "kw": [w.strip() for w in f["kw"].split(",") if w.strip()], "next": [n.strip() for n in f["next"].split(",")]}
    for l in LANGS:
        name, intro, *points = f[l].split("|")
        a = f"<p><b>{name}.</b> {intro}</p><ul>" + "".join(f"<li>{p}</li>" for p in points) + "</ul>"
        if f["link"]:
            a += f'<p><a href="https://app.akilly.de/{f["link"]}" target="_blank" rel="noopener">{(OPEN if f["link"] == "downloads/" else TRY)[l]}</a></p>'
        e[l] = {"l": name, "a": a}
    return e

def _erechnung(PG, C):
    """E-Rechnung: dieselben Texte wie die Ratgeberseite, damit Fristen nur an einer Stelle stehen."""
    e = {"id": "f_erech", "kw": ["e-rechnung", "erechnung", "elektronische rechnung", "xrechnung", "zugferd", "e-fatura", "efatura", "e-invoic", "einvoic", "electronic invoice", "fattura elettronica", "fatture elettroniche", "ηλεκτρονικό τιμολόγιο", "ηλεκτρονικά τιμολόγια", "e-faktur", "e-factur", "электронный счёт", "электронные счета", "електронний рахунок", "електронні рахунки", "الفاتورة الإلكترونية", "الفواتير الإلكترونية"], "next": ["contact"]}
    for l in LANGS:
        name = PG.X["ft_erech"][l]
        a = f"<p><b>{name}</b></p><ul>" + "".join(f"<li><b>{d}:</b> {t}</li>" for d, t in PG.ER_TL[l]) + f'</ul><p>{PG.X["er_akilly_p"][l]}</p><p><a href="{C.PATHS[l]}{PG.PAGES["erechnung"]["slug"]}">{name}</a></p>'
        e[l] = {"l": name, "a": a}
    return e

def load(PG, C):
    out = []
    for path in sorted(glob.glob(os.path.join(HERE, "facts", "*.txt"))):
        text = open(path, encoding="utf-8").read()
        out += [_entry("== id: " + b) for b in text.split("== ")[1:]]
    out.append(_erechnung(PG, C))
    nxt = [e["id"] for e in out if e["id"] not in COMPANY] + ["f_media"]
    out.append({"id": "features", "kw": FEATURE_KW, "next": nxt, **{l: {"l": h, "a": f"<p><b>{h}.</b> {q}</p>"} for l, (h, q) in FEATURES.items()}})
    return out
