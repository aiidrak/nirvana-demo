# Startseite erzeugen

Die Startseite, drei Zielgruppen-Seiten (`/gastro/`, `/handel/`, `/buchhaltung/`) sowie `/referenzen/` und `/e-rechnung/` gibt es in zehn Sprachen: DE ohne Präfix, sonst `/<code>/…`. Texte stehen in `content.py` und `pages.py` (Seiten, Kontaktformular, WhatsApp), das Layout in `template.html`. Welche Abschnitte eine Seite zeigt, steht in `pages.py` unter `PAGES`; Abschnitte sind im Template mit `<!--@id-->…<!--/@id-->` markiert.

    python3 _src/build.py

Danach alle erzeugten `index.html` committen. Nicht die erzeugten Dateien von Hand ändern.

- Sprache: Nur `/` leitet beim ersten Besuch einmal nach der Handysprache weiter (TR → /tr/, andere → /en/). Eigene Wahl wird gemerkt, Suchmaschinen werden nicht umgeleitet, hreflang ist gesetzt.
- Hell/dunkel folgt dem System, Umschalter oben rechts.
- Der Assistent antwortet aus `CHAT`, `BRANCHES` und `TOPICS` in `content.py`, ganz ohne Server und API-Schlüssel.

- Website-Assistent: Preise und Anleitungen in `kb.py`, alle Funktionen aus Katalog, Broschüre und Videos in `facts/*.txt` (zehn Sprachen, geladen von `facts.py`), E-Rechnung aus den Ratgebertexten. Ändert sich Katalog, Preisliste oder Video, dort mitziehen.
- Erster Bildschirm der Startseite: Texte aller Sprachen, Reihenfolge der Beispiele und der Hinweis „Demnächst: Telefonassistent“ in `hero.py`. Ist der Telefonassistent verfügbar, dort `SOON` und `NO_PHONE` leeren.
- Preisseite `/preise/`: ein Abschnitt je Bereich aus `PRICE_AREAS` in `pages.py`. Neue Software = ein neuer Eintrag dort (`list` mit Preisen aus `kb.py` oder `quote` mit Angebotstext aus `content.py`). Rechtsseiten (von Hand gepflegt) bekommen ihr Menü beim Bauen aus `legal_nav()`.
- Häufige Fragen: Themen, Fragen und Antworten aller Sprachen in `faq.py`; die allgemeinen Fragen kommen aus `FAQ` in `pages.py`.
- Iftar-Werbung (Start- und Gastro-Seite): Texte aller Sprachen und Enddatum in `iftar.py`; ab dem Enddatum blendet der Browser sie aus. Der Demo-Knopf füllt das Kontaktformular vor.
- Kontaktformular: speichert über `submit_lead()` in Supabase (Tabelle `leads`, Migration `018_website_leads.sql` im Repo nirvana-iftar). Ohne diese Migration zeigt das Formular einen Hinweis auf E-Mail und WhatsApp.
- `sitemap.xml` entsteht beim Bauen aus `PAGES`.
- `messaging.py` legt fest, wie Produkte vorgestellt werden: über ihren Nutzen, ohne Status-Etiketten und ohne Einsatzorte. Kunden stehen auf `/referenzen/`. Es überschreibt Texte aus `content.py` und `pages.py` (DE, TR, EN); die übrigen Sprachen stehen unter denselben Pfaden in `i18n/<code>.json`.

- Datenspeicherung (Serverstandort, DSGVO, Anbieter) steht nur in Datenschutzerklärung und AVV, nicht auf den Werbeseiten (Entscheidung 28.12.2026). `/sicherheit/` leitet dorthin weiter; der Assistent antwortet auf Nachfrage.

## Sprachen

- Jede Sprache ist eine Datei in `_src/i18n/<code>.json` und ein Eintrag in `LANG_META` in `_src/i18n.py`. Dann `python3 _src/build.py` ausführen.
- DE, TR und EN stehen direkt in `content.py` und `pages.py`. AR ist von Hand übersetzt und wird von rechts nach links gesetzt (`dir="rtl"`).
- IT, EL, PL, RO, RU und UK sind einmal mit KI übersetzt. Ihre Seiten zeigen im Footer den Hinweis, dass die deutsche Fassung gilt. Rechtstexte (Impressum, Datenschutz, AGB, AVV) bleiben deutsch.
- `null` in einer Sprachdatei übernimmt den englischen Wert (Symbole, Farben, Links).
- Nur deutsche Seiten leiten weiter: zur gemerkten Wahl (`akilly-lang`), sonst zur Handysprache, sonst Englisch. Suchmaschinen werden nie umgeleitet.
- Jede Seite verweist per `hreflang` auf alle Sprachen und `x-default` (Deutsch); die `sitemap.xml` enthält alle Sprachfassungen.
- Schriften: Griechisch, Kyrillisch und ș/ț kommen aus Fira Sans, Arabisch aus Noto Sans Arabic und Noto Kufi Arabic, alle per `unicode-range` und nur bei Bedarf geladen.

## Videos
Die Videos liegen zentral auf app.akilly.de/downloads/ und werden von dort abgespielt, nie hierher kopieren. Welche Seite welche Videos zeigt, steht in `PAGE_VIDEOS` (`pages.py`), das erste steht groß. Vorschaubilder: `/img/video/<name>-<sprache>-640.webp`, für das große Video zusätzlich `-1280.webp`. Sprachen ohne eigenes Video zeigen das englische mit Hinweis.

Unter den Videos stehen Broschüre und Katalog (`PDFS` in `pages.py`) als Link auf dieselbe zentrale Stelle. Beim Erneuern der PDFs die Dateinamen beibehalten, dann bleibt hier alles gültig.
