# Startseite erzeugen

Die Startseite gibt es in drei Sprachen: `/` (DE), `/tr/`, `/en/`. Alle Texte stehen in `content.py`, das Layout in `template.html`.

    python3 _src/build.py

Danach `index.html`, `tr/index.html` und `en/index.html` committen. Nicht die erzeugten Dateien von Hand ändern.

- Sprache: Nur `/` leitet beim ersten Besuch einmal nach der Handysprache weiter (TR → /tr/, andere → /en/). Eigene Wahl wird gemerkt, Suchmaschinen werden nicht umgeleitet, hreflang ist gesetzt.
- Hell/dunkel folgt dem System, Umschalter oben rechts.
- Der Assistent antwortet aus `CHAT`, `BRANCHES` und `TOPICS` in `content.py`, ganz ohne Server und API-Schlüssel.
