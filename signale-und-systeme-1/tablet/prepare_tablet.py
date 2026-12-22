#!/usr/bin/env python3
"""Kopiert sections/ nach tablet/sections_tablet/ und fuegt vor jeder
Ueberschrift ein stabiles Sprungziel (hypertarget + label) ein.
Nur fuer die Tablet-Version; die Originale bleiben unveraendert."""
import re, unicodedata, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "sections"
DST = ROOT / "tablet" / "sections_tablet"
DST.mkdir(parents=True, exist_ok=True)

def slugify(title: str) -> str:
    t = title
    t = t.replace(r"\bm", " ").replace("$", " ")
    # LaTeX-Befehle entfernen, Inhalt der Argumente behalten
    t = re.sub(r"\\[a-zA-Z]+", " ", t)
    t = t.replace("\\", " ")
    t = (t.replace("ä", "ae").replace("ö", "oe").replace("ü", "ue")
           .replace("Ä", "ae").replace("Ö", "oe").replace("Ü", "ue")
           .replace("ß", "ss"))
    t = unicodedata.normalize("NFKD", t)
    t = "".join(c for c in t if not unicodedata.combining(c))
    t = t.lower()
    t = re.sub(r"[^a-z0-9]+", "-", t).strip("-")
    t = re.sub(r"-{2,}", "-", t)
    return t[:70].strip("-") or "abschnitt"

def find_matching(text, start):
    """start zeigt auf '{'. Gibt Index der schliessenden '}' zurueck."""
    depth = 0
    i = start
    while i < len(text):
        c = text[i]
        if c == "\\":
            i += 2; continue
        if c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
            if depth == 0:
                return i
        i += 1
    raise ValueError("Unbalanced braces")

used = {}
mapping = []
heading_re = re.compile(r"\\(section|subsection|subsubsection)(\*?)")

for src in sorted(SRC.glob("*.tex")):
    text = src.read_text(encoding="utf-8")
    out = []
    pos = 0
    for m in heading_re.finditer(text):
        if m.start() < pos:
            continue
        level, star = m.group(1), m.group(2)
        i = m.end()
        # optionales Argument (Short-Title) ueberspringen, aber merken
        opt = None
        while i < len(text) and text[i] in " \t":
            i += 1
        if i < len(text) and text[i] == "[":
            j = text.index("]", i)
            opt = text[i+1:j]
            i = j + 1
            while i < len(text) and text[i] in " \t":
                i += 1
        if i >= len(text) or text[i] != "{":
            continue
        end = find_matching(text, i)
        title = text[i+1:end]
        base = slugify(opt if opt else title)
        slug = base
        n = 2
        while slug in used:
            slug = f"{base}-{n}"; n += 1
        used[slug] = (src.name, level, title)
        mapping.append((slug, level, src.name, re.sub(r"\s+", " ", title).strip()))
        out.append(text[pos:m.start()])
        out.append(f"\\hypertarget{{sec:{slug}}}{{}}%\n\\label{{sec:{slug}}}\n")
        pos = m.start()
    out.append(text[pos:])
    new = "".join(out).replace("ß", "ss")
    if src.name == "99_anhang.tex":
        # Trigonometrie-Tabelle: war 3\\columnwidth + Scalebox (Zweispalter).
        # Einspaltig: volle Textbreite, Fussnotengroesse, einfache Brueche.
        new = new.replace("\\scalebox{0.33}{\n\\Huge\n", "\\footnotesize\n", 1)
        new = new.replace("\\begin{tabularx}{3\\columnwidth}", "\\begin{tabularx}{\\textwidth}", 1)
        new = new.replace("\\end{tabularx}}", "\\end{tabularx}", 1)
        i = new.find("\\begin{tabularx}{\\textwidth}")
        j = new.find("\\end{tabularx}", i)
        if i >= 0 and j > i:
            new = new[:i] + new[i:j].replace("\\dfrac", "\\frac") + new[j:]
    # \\columnbreak (nur im Zweispalter sinnvoll) entfaellt einspaltig
    new = new.replace(r"\columnbreak", "% (Spaltenumbruch entfaellt einspaltig)")
    (DST / src.name).write_text(new, encoding="utf-8")
    print(f"{src.name}: Ziele eingetragen")

with open(ROOT / "tablet" / "targets.tsv", "w", encoding="utf-8") as f:
    f.write("slug\tlevel\tfile\ttitle\n")
    for slug, level, fn, title in mapping:
        f.write(f"{slug}\t{level}\t{fn}\t{title}\n")
print(f"Total {len(mapping)} Ziele -> tablet/targets.tsv")
