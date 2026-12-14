# Startseite erzeugen

Die Startseite und drei Zielgruppen-Seiten (`/gastro/`, `/handel/`, `/buchhaltung/`) gibt es in drei Sprachen: DE ohne Präfix, `/tr/…`, `/en/…`. Texte stehen in `content.py` und `pages.py` (Seiten, Kontaktformular, WhatsApp), das Layout in `template.html`. Welche Abschnitte eine Seite zeigt, steht in `pages.py` unter `PAGES`; Abschnitte sind im Template mit `<!--@id-->…<!--/@id-->` markiert.

    python3 _src/build.py

Danach alle erzeugten `index.html` committen. Nicht die erzeugten Dateien von Hand ändern.

- Sprache: Nur `/` leitet beim ersten Besuch einmal nach der Handysprache weiter (TR → /tr/, andere → /en/). Eigene Wahl wird gemerkt, Suchmaschinen werden nicht umgeleitet, hreflang ist gesetzt.
- Hell/dunkel folgt dem System, Umschalter oben rechts.
- Der Assistent antwortet aus `CHAT`, `BRANCHES` und `TOPICS` in `content.py`, ganz ohne Server und API-Schlüssel.

- Kontaktformular: speichert über `submit_lead()` in Supabase (Tabelle `leads`, Migration `018_website_leads.sql` im Repo nirvana-iftar). Ohne diese Migration zeigt das Formular einen Hinweis auf E-Mail und WhatsApp.
- Neue Seiten in `sitemap.xml` eintragen.
