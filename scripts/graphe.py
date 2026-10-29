#!/usr/bin/env python3
"""Graphe des fiches : liens, frontmatter et PMID partagés (bibliothèque standard uniquement).

Usage :
  python3 scripts/graphe.py                    # écrit graphe/graphe.json, graphe/graphe.html et cibles.md
  python3 scripts/graphe.py --cible muscle-os  # fiches d'une cible (champ « cibles » du frontmatter)
  python3 scripts/graphe.py --fiche minoxidil  # voisins d'une fiche : entrants, sortants, PMID partagés
  python3 scripts/graphe.py --pmid 23732711    # fiches et lignes qui citent ce PMID
  python3 scripts/graphe.py --suggestions      # fiches qui partagent ≥ 3 PMID sans lien entre elles
  python3 scripts/graphe.py --tags             # même PMID, tags sans lettre commune d'une fiche à l'autre

Le graphe ne contient que ce qui est écrit dans les fiches (liens Markdown, frontmatter, PMID) :
aucune relation n'est déduite du texte.
"""
import json
import os
import re
import sys
from collections import defaultdict
from itertools import combinations

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from verifier import RACINE, RE_DETTE, RE_LIEN, RE_TAG, est_fiche, fichiers_md, frontmatter, pmids  # noqa: E402

SORTIE = os.path.join(RACINE, "graphe")
SEUIL_SUGGESTION = 3


def lire():
    fiches = {}
    for c in fichiers_md():
        if not est_fiche(c):
            continue
        t = open(os.path.join(RACINE, c), encoding="utf-8").read()
        fm = frontmatter(t) or {}
        corps, _, _ = t.partition("\n## Sources")
        sortants = set()
        for cible in RE_LIEN.findall(t):
            if re.match(r"[a-z]+:|#", cible):
                continue
            dest = os.path.normpath(os.path.join(os.path.dirname(c), cible.partition("#")[0]))
            if dest != c and dest.endswith(".md"):
                sortants.add(dest)
        # Lignes du corps qui citent chaque PMID (pour comparer les fiches entre elles)
        citations = defaultdict(list)
        for ligne in corps.splitlines():
            for p in pmids(ligne):
                citations[p].append(ligne.strip())
        fiches[c] = {
            "titre": fm.get("titre", c), "type": fm.get("type", ""), "categorie": c.split(os.sep)[0],
            "cibles": [x.strip() for x in fm.get("cibles", "").strip("[]").split(",") if x.strip()],
            "preuve": fm.get("preuve_globale", ""), "statut": fm.get("statut_fr", ""),
            "sources_verifiees": fm.get("sources_verifiees", ""), "maj": fm.get("derniere_maj", ""),
            "sortants": sortants, "pmid": pmids(t), "citations": citations,
            "dette_q": len(re.findall(r"\[\?\]", t)), "dette_nv": len(RE_DETTE.findall(t)),
        }
    for f in fiches.values():
        f["sortants"] = sorted(d for d in f["sortants"] if d in fiches)
        f["entrants"] = []
    for c, f in fiches.items():
        for d in f["sortants"]:
            fiches[d]["entrants"].append(c)
    return fiches


def index_pmid(fiches):
    par_pmid = defaultdict(set)
    for c, f in fiches.items():
        for p in f["pmid"]:
            par_pmid[p].add(c)
    return par_pmid


def partages(fiches, par_pmid):
    """{(a, b): nombre de PMID communs} pour toutes les paires de fiches."""
    paires = defaultdict(int)
    for p, cs in par_pmid.items():
        for a, b in combinations(sorted(cs), 2):
            paires[(a, b)] += 1
    return paires


def trouver(fiches, motif):
    res = [c for c in fiches if motif.lower() in c.lower() or motif.lower() in fiches[c]["titre"].lower()]
    if not res:
        sys.exit(f"Aucune fiche ne correspond à « {motif} ».")
    return res


ORDRE_TYPES = [("condition", "Conditions"), ("biomarqueur", "Biomarqueurs"), ("actif", "Actifs"), ("produit", "Produits"),
               ("acte", "Actes"), ("protocole", "Protocoles")]


def ecrire_cibles(fiches):
    """cibles.md : index par cible (une fiche apparaît sous chacune de ses cibles)."""
    par = defaultdict(list)
    for c, f in fiches.items():
        for cible in f["cibles"]:
            par[cible].append(c)
    lignes = ["# Fiches par cible", "",
              "Fichier généré par `python3 scripts/graphe.py` à partir du champ `cibles` du frontmatter : ne pas l'éditer à la main. "
              "Une fiche figure sous chacune de ses cibles ; le dossier est celui de son usage principal.", ""]
    for cible in sorted(par):
        lignes += [f"## {cible} ({len(par[cible])})", ""]
        for t, titre in ORDRE_TYPES:
            fs = sorted((c for c in par[cible] if fiches[c]["type"] == t), key=lambda c: fiches[c]["titre"].lower())
            if fs:
                lignes.append(f"**{titre}** : " + " · ".join(
                    f"[{fiches[c]['titre']}]({c}) [{fiches[c]['preuve']}]" for c in fs))
                lignes.append("")
    with open(os.path.join(RACINE, "cibles.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(lignes))


def ecrire(fiches, par_pmid, paires):
    ecrire_cibles(fiches)
    os.makedirs(SORTIE, exist_ok=True)
    donnees = {
        "fiches": {c: {k: v for k, v in f.items() if k != "citations"} | {"pmid": sorted(f["pmid"])}
                   for c, f in sorted(fiches.items())},
        "pmid_partages": {p: sorted(cs) for p, cs in sorted(par_pmid.items()) if len(cs) > 1},
    }
    with open(os.path.join(SORTIE, "graphe.json"), "w", encoding="utf-8") as fh:
        json.dump(donnees, fh, ensure_ascii=False, indent=1)

    noeuds = [{"id": c, "titre": f["titre"], "type": f["type"], "cat": f["categorie"], "preuve": f["preuve"],
               "statut": f["statut"], "sv": f["sources_verifiees"], "maj": f["maj"],
               "cibles": f["cibles"], "npmid": len(f["pmid"]), "entrants": len(f["entrants"]), "q": f["dette_q"], "nv": f["dette_nv"]} for c, f in sorted(fiches.items())]
    liens = [{"s": c, "t": d} for c, f in sorted(fiches.items()) for d in f["sortants"]]
    communs = [{"s": a, "t": b, "n": n} for (a, b), n in sorted(paires.items()) if n >= SEUIL_SUGGESTION]
    modele = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "graphe_modele.html"),
                  encoding="utf-8").read()
    data = json.dumps({"noeuds": noeuds, "liens": liens, "communs": communs}, ensure_ascii=False)
    html = modele.replace("/*DONNEES*/null", data.replace("</", "<\\/"))
    with open(os.path.join(SORTIE, "graphe.html"), "w", encoding="utf-8") as fh:
        fh.write(html)
    print(f"{len(noeuds)} fiches, {len(liens)} liens, {len(donnees['pmid_partages'])} PMID partagés, "
          f"{len(communs)} paires à ≥ {SEUIL_SUGGESTION} PMID communs → graphe/graphe.json, graphe/graphe.html, cibles.md")


def main(args):
    fiches = lire()
    par_pmid = index_pmid(fiches)
    paires = partages(fiches, par_pmid)

    if "--fiche" in args:
        for c in trouver(fiches, args[args.index("--fiche") + 1]):
            f = fiches[c]
            print(f"\n== {c} — {f['titre']} [{f['type']}, preuve {f['preuve']}, {f['statut']}, "
                  f"sources {f['sources_verifiees']}, maj {f['maj']}]")
            print("entrants :", ", ".join(f["entrants"]) or "aucun")
            print("sortants :", ", ".join(f["sortants"]) or "aucun")
            voisins = sorted(((n, b if a == c else a) for (a, b), n in paires.items() if c in (a, b)), reverse=True)
            print("PMID communs :", ", ".join(f"{d} ({n})" for n, d in voisins[:12]) or "aucun")
    elif "--cible" in args:
        cible = args[args.index("--cible") + 1]
        res = sorted(c for c, f in fiches.items() if cible in f["cibles"])
        if not res:
            sys.exit(f"Aucune fiche pour la cible « {cible} ».")
        for c in res:
            f = fiches[c]
            print(f"{f['type']:9} [{f['preuve']}] {c} — {f['titre']}  (cibles : {', '.join(f['cibles'])})")
    elif "--pmid" in args:
        p = args[args.index("--pmid") + 1]
        for c in sorted(par_pmid.get(p, [])):
            print(f"\n== {c}")
            for ligne in fiches[c]["citations"].get(p, ["(cité seulement dans Sources)"]):
                print("  ", ligne[:300])
    elif "--suggestions" in args:
        print("PMID communs | fiche A | fiche B   (aucun lien dans un sens ni dans l'autre)")
        for (a, b), n in sorted(paires.items(), key=lambda x: -x[1]):
            if n >= SEUIL_SUGGESTION and b not in fiches[a]["sortants"] and a not in fiches[b]["sortants"]:
                print(f"{n:3} | {a} | {b}")
    elif "--tags" in args:
        for p, cs in sorted(par_pmid.items()):
            lettres = {}
            for c in cs:
                tags = {l for ligne in fiches[c]["citations"].get(p, []) for l, _ in RE_TAG.findall(ligne)} - {"?"}
                if tags:
                    lettres[c] = tags
            if len(lettres) > 1 and not set.intersection(*lettres.values()):
                print(f"PMID {p} : " + " ; ".join(f"{c} {sorted(t)}" for c, t in sorted(lettres.items())))
    else:
        ecrire(fiches, par_pmid, paires)


if __name__ == "__main__":
    main(sys.argv[1:])
