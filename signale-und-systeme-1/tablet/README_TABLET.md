# Tablet-Version: Signale und Systeme 1 (eigene Zusammenfassung)

Diese Version ist eine eigene, für das Tablet umgearbeitete Fassung der
Zusammenfassung. Die Druck-Version im Hauptordner (Booklet, zweispaltig, 8 pt)
bleibt unverändert bestehen — hier wurde alles auf einspaltiges Lesen
ohne Tastatur und ohne Internet ausgelegt.

## Was anders ist

- **Einspaltig, 10 pt, Hochformat (A4):** ohne Pinch-Zoom lesbar.
  Pinch-Zoom nur noch für Bilder und grosse Tabellen nötig.
- **Jede Seite startet ein Kapitel neu** und hat dieselbe Fusszeile:
  links `Inhalt`, rechts `Themen` und `A-Z Register` (9 mm hohe Buttons,
  immer an derselben Stelle). Es gibt kein „Zurück" wie im Browser —
  der Weg zurück führt immer über diese Fusszeile.
- **Themen-Hub (Seite 2):** nach Aufgaben-Schlüsselwort statt nach Formel
  suchen („AKF und KKF", „SFD", „Stabilität" …). Jeder Button springt
  direkt zum Abschnitt.
- **Inhaltsverzeichnis mit grossen Zeilen** (Seiten 4–6): ganze Zeile
  antippbar, etwa 7 mm Zeilenhöhe.
- **Formelregister A–Z (ab Seite 48):** ca. 90 Stichworte als grosse Buttons
  mit automatischer Seitenzahl. Ersetzt die Suche ohne Tastatur.
  Oben stehen A–Z-Sprungbuttons, damit man nicht durchscrollen muss.
- **PDF-Gliederung/Lesezeichen:** Alle Kapitel und Unterkapitel sind als
  Gliederung im PDF hinterlegt. In Xodo über das Menü öffnen — das ist
  meist der schnellste Weg, wenn das Tablet quer liegt.
- **Prüfungs-Workflow (Seite 3):** eigener Ablauf in sechs Schritten
  (Signal oder System → Klasse → periodisch? → Symmetrien → Systemform →
  Plausibilisieren), dazu eine Entscheidungstabelle „Welches Werkzeug
  zuerst?“ mit Direktsprüngen, eine Stolperfallen-Liste und eine
  Abgabe-Checkliste.
- **207 benannte Sprungziele** (`sec:…`) und **437 klickbare Links**
  (geprüft mit `qpdf`). Die `(S. …)`-Angaben an den Überschriften zeigen
  weiterhin auf das Kursskript.

## JavaScript: noch nicht eingebaut

Im PDF steckt aktuell **kein JavaScript** — die Navigation läuft komplett
über native Links, benannte Ziele und die Gliederung und funktioniert
damit auch mit deaktiviertem JavaScript. Xodo bietet in den Einstellungen
die Option „JavaScript aktivieren“ (AcroForm-basiert, wie in Xodo PDF
Studio dokumentiert); ob die Android-App jede einzelne API unterstützt,
müsste für konkrete Skript-Buttons erst getestet werden. Mögliche
Erweiterungen (nur als progressive Erweiterung, nie als Ersatz für die
Links) sind als Vorschläge notiert und werden auf Wunsch nachgerüstet:
Zoom-Buttons („Seite einpassen“, „Formel gross“), ein Modus
„Nur Formeln“ über PDF-Ebenen (OCG), Merklisten-Buttons und ein
„Zurück zur letzten Seite“-Button. Sie sind so gebaut, dass das PDF ohne sie voll nutzbar bleibt.

## In Xodo nutzen (Offline-Check)

1. Datei lokal aufs Tablet kopieren (nicht nur Cloud-Stream).
2. Flugmodus einschalten, PDF öffnen — muss sofort da sein.
3. `Inhalt`, `Themen`, `A-Z Register` unten antippen: Sprünge müssen
   sofort kommen, auch im Flugmodus.
4. Gliederung/Lesezeichen im Menü einmal öffnen und schliessen.
5. Ein Register-Stichwort antippen und wieder per Fusszeile zurück.

Empfohlen: Xodo wie installiert (Version 10.7.0 getestet gegen die
Link-Struktur). Ein Reader-Wechsel ist nicht nötig; falls doch,
funktionieren dieselben nativen Links auch in GoodNotes/Notability
(iPad) und anderen Android-Readern.

Hinweis zu Anmerkungen: Ob handschriftliche Notizen oder Markierungen
im PDF erlaubt sind, entscheidet die Prüfungsordnung — das ist hier
nicht eingebaut und nicht vorausgesetzt.

## Bauen

Voraussetzungen: `pdflatex`/`latexmk` (TeX Live), Python 3.

```bash
cd tablet
python3 prepare_tablet.py      # erzeugt sections_tablet/ aus sections/
latexmk -pdf -interaction=nonstopmode signale_und_systeme_1_tablet.tex
```

Ergebnis: `signale_und_systeme_1_tablet.pdf` (54 Seiten, ca. 4,8 MB,
A4 hoch, PDF 1.7, keine Verschlüsselung, kein JavaScript).

`prepare_tablet.py` kopiert die Kapitel aus `../sections/` nach
`sections_tablet/` und fügt vor jeder Überschrift ein stabiles
Sprungziel ein (aus dem Titel abgeleitet, Liste in `targets.tsv`).
Ausserdem werden dort zwei Zweispalter-Reste für das einspaltige
Layout entschärft: `\columnbreak` entfällt, und die Trigonometrie-
Tabelle wird auf volle Breite ohne Scalebox umgebaut. Die Originale
in `../sections/` werden nie verändert — Änderungen an Inhalten
gehören deshalb in `../sections/` und werden per
`python3 prepare_tablet.py` neu übernommen. Nicht von Hand in
`sections_tablet/` editieren, sonst geht es beim nächsten Lauf verloren.
