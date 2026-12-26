#!/usr/bin/env python3
"""Divide un libro Markdown in un file per capitolo.

Uso:  dividi.py LIBRO.md CARTELLA_USCITA [--regex R] [--prova]
--regex  riconosce le righe che aprono un capitolo (default: titoli "# ").
         MinerU a volte usa "#" per ogni titolo: in quel caso, ad esempio
         --regex '^# (Chapter|Capitolo) \\d+'
--prova  mostra i capitoli trovati senza scrivere nulla.
"""
import argparse, re, sys, unicodedata
from pathlib import Path


def slug(titolo):
    t = unicodedata.normalize("NFKD", titolo).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")[:60] or "capitolo"


def dividi(righe, regex):
    """Restituisce [(titolo, righe)]; il testo prima del primo capitolo è conservato."""
    parti, titolo, blocco, in_codice = [], "premessa", [], False
    for riga in righe:
        if riga.lstrip().startswith("```"):
            in_codice = not in_codice  # un "# commento" nel codice non è un titolo
        elif not in_codice and regex.search(riga):
            if "".join(blocco).strip():
                parti.append((titolo, blocco))
            titolo, blocco = riga.lstrip("# ").strip(), []
        blocco.append(riga)
    if "".join(blocco).strip():
        parti.append((titolo, blocco))
    return parti


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("libro", type=Path)
    p.add_argument("uscita", type=Path)
    p.add_argument("--regex", default=r"^# ")
    p.add_argument("--prova", action="store_true")
    a = p.parse_args()

    righe = a.libro.read_text(encoding="utf-8").splitlines(keepends=True)
    parti = dividi(righe, re.compile(a.regex))
    for n, (titolo, blocco) in enumerate(parti):
        print(f"{n:02d}  {len(blocco):6d} righe  {titolo}")
    if a.prova:
        return
    # Non sovrascrivere: indici e piano fanno riferimento ai numeri di riga.
    if a.uscita.exists() and any(a.uscita.iterdir()):
        sys.exit(f"Errore: {a.uscita} non è vuota.")
    a.uscita.mkdir(parents=True, exist_ok=True)
    for n, (titolo, blocco) in enumerate(parti):
        (a.uscita / f"{n:02d}-{slug(titolo)}.md").write_text("".join(blocco), encoding="utf-8")


if __name__ == "__main__":
    main()
