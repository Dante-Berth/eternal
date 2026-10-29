#!/usr/bin/env python3
"""Déplace des fiches (git mv) et réécrit tous les liens relatifs du dépôt.

Usage :
  python3 scripts/deplacer.py ancien.md nouveau.md [ancien2.md nouveau2.md ...]

Chemins relatifs à la racine du dépôt. Réécrit les liens vers les fiches déplacées et
les liens sortants des fiches déplacées. Ne modifie pas le frontmatter : si le type change,
corriger `type` (le dossier fiches/<type>s/ doit correspondre), puis lancer scripts/verifier.py.
"""
import os
import re
import subprocess
import sys

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RE_LIEN = re.compile(r"(\[[^\]]*\]\()([^)\s]+)(\))")


def fichiers_md():
    for d, sous, noms in os.walk(RACINE):
        sous[:] = [s for s in sous if not s.startswith(".")]
        for n in noms:
            if n.endswith(".md"):
                yield os.path.relpath(os.path.join(d, n), RACINE)


def main(args):
    if not args or len(args) % 2:
        sys.exit(__doc__)
    depl = {os.path.normpath(a): os.path.normpath(b) for a, b in zip(args[::2], args[1::2])}
    tous = set(fichiers_md())
    for a, b in depl.items():
        if a not in tous:
            sys.exit(f"Introuvable : {a}")
        if os.path.exists(os.path.join(RACINE, b)):
            sys.exit(f"Existe déjà : {b}")

    nouveaux = {}
    for c in sorted(tous):
        neuf = depl.get(c, c)
        texte = open(os.path.join(RACINE, c), encoding="utf-8").read()

        def remplacer(m):
            cible = m.group(2)
            if re.match(r"[a-z]+:|#", cible):
                return m.group(0)
            chemin, sep, ancre = cible.partition("#")
            dest = os.path.normpath(os.path.join(os.path.dirname(c), chemin))
            if dest not in depl and c not in depl:
                return m.group(0)
            rel = os.path.relpath(depl.get(dest, dest), os.path.dirname(neuf) or ".")
            return m.group(1) + rel + sep + ancre + m.group(3)

        t2 = RE_LIEN.sub(remplacer, texte)
        if t2 != texte or c in depl:
            nouveaux[c] = t2

    for c, t in nouveaux.items():
        neuf = depl.get(c, c)
        if c != neuf:
            os.makedirs(os.path.join(RACINE, os.path.dirname(neuf)), exist_ok=True)
            subprocess.run(["git", "-C", RACINE, "mv", c, neuf], check=True)
            print(f"déplacé   {c} → {neuf}")
        else:
            print(f"liens     {c}")
        open(os.path.join(RACINE, neuf), "w", encoding="utf-8").write(t)


if __name__ == "__main__":
    main(sys.argv[1:])
