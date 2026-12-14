"""Weitere Sprachen für die Website.

DE, TR und EN stehen direkt in content.py und pages.py. Jede weitere Sprache ist eine Datei _src/i18n/<code>.json
mit denselben Schlüsseln wie die englischen Texte (Pfad -> Wert). Fehlt ein Wert oder steht null, gilt Englisch.
"_kw" ergänzt Suchwörter des Assistenten. Neue Sprache: Datei anlegen, unten in LANG_META eintragen, build.py ausführen.
Plan: DE/TR/EN/AR werden von Hand übersetzt, alle anderen einmal mit KI übersetzt und hier gespeichert (Hinweis im Footer).
"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))

# code: (Name in der eigenen Sprache, og:locale, Schreibrichtung, Übersetzung "hand" oder "ki")
LANG_META = {
    "de": ("Deutsch", "de_DE", "ltr", "hand"),
    "tr": ("Türkçe", "tr_TR", "ltr", "hand"),
    "en": ("English", "en_GB", "ltr", "hand"),
    "ar": ("العربية", "ar_AR", "rtl", "hand"),
    "it": ("Italiano", "it_IT", "ltr", "ki"),
    "el": ("Ελληνικά", "el_GR", "ltr", "ki"),
    "pl": ("Polski", "pl_PL", "ltr", "ki"),
    "ro": ("Română", "ro_RO", "ltr", "ki"),
    "ru": ("Русский", "ru_RU", "ltr", "ki"),
    "uk": ("Українська", "uk_UA", "ltr", "ki"),
}

def _merge(tr, en):
    if tr is None:
        return en
    if isinstance(en, dict) and isinstance(tr, dict):
        return {k: _merge(tr.get(k), v) for k, v in en.items()}
    if isinstance(en, (list, tuple)) and isinstance(tr, (list, tuple)):
        out = [_merge(tr[i] if i < len(tr) else None, v) for i, v in enumerate(en)]
        return tuple(out) if isinstance(en, tuple) else out
    return tr

def _walk(o, path, fn):
    if isinstance(o, dict):
        if "en" in o and "de" in o:
            fn(o, path)
            return
        for k, v in o.items():
            _walk(v, f"{path}.{k}", fn)
    elif isinstance(o, list):
        for i, v in enumerate(o):
            _walk(v, f"{path}[{i}]", fn)

AI_NOTE = {}

def install(C, PG):
    """Hängt alle Sprachen aus i18n/*.json an die Inhalte an."""
    for code, (name, og, d, how) in list(LANG_META.items()):
        if code in ("de", "tr", "en"):
            continue
        f = os.path.join(HERE, "i18n", code + ".json")
        if not os.path.exists(f):
            print("! Übersetzung fehlt, Sprache übersprungen:", code)
            del LANG_META[code]
            continue
        tr = json.load(open(f, encoding="utf-8"))
        if tr.get("_ai_note"):
            AI_NOTE[code] = tr["_ai_note"]
        def put(o, path):
            o[code] = _merge(tr.get(path), o["en"])
        for mod, name_ in ((C, "C"), (PG, "PG")):
            for k in dir(mod):
                if k.isupper() and k not in ("LANGS", "PATHS", "OG"):
                    _walk(getattr(mod, k), f"{name_}.{k}", put)
        C.PATHS[code] = f"/{code}/"
        C.OG[code] = og
        if code not in C.LANGS:
            C.LANGS.append(code)
        kw = tr.get("_kw", {})
        for b in C.BRANCHES:
            b["kw"] = b["kw"] + kw.get("branch:" + b["id"], [])
        for t in C.TOPICS:
            key = "topic:" + (t.get("id") or t["kw"][0])
            t["kw"] = t["kw"] + kw.get(key, [])
