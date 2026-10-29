#!/usr/bin/env python3
"""Graphe des fiches : liens, frontmatter et PMID partagés (bibliothèque standard uniquement).

Usage :
  python3 scripts/graphe.py                    # écrit graphe/ (json, html) et les vues générées de vues/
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
from verifier import RACINE, RE_DETTE, RE_LIEN, RE_TAG, VOCAB, est_fiche, fichiers_md, frontmatter, pmids  # noqa: E402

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
            "titre": fm.get("titre", c), "type": fm.get("type", ""), "famille": fm.get("famille", ""),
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


ORDRE_TYPES = [("condition", "Conditions"), ("biomarqueur", "Biomarqueurs"), ("actif", "Actifs"),
               ("produit", "Produits"), ("acte", "Actes"), ("protocole", "Protocoles")]
VUES = os.path.join(RACINE, "vues")
AVERT_GENERE = "Page générée par `python3 scripts/graphe.py` à partir du frontmatter : ne pas l'éditer à la main."


def _lien(fiches, c, depuis, autres=None):
    f = fiches[c]
    rel = os.path.relpath(os.path.join(RACINE, c), depuis)
    txt = f"[{f['titre']}]({rel}) [{f['preuve']}]"
    if autres:
        reste = [x for x in f["cibles"] if x != autres]
        if reste:
            txt += f" (aussi : {', '.join(reste)})"
    return txt


def _ecrire(chemin, lignes):
    os.makedirs(os.path.dirname(chemin), exist_ok=True)
    with open(chemin, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lignes).rstrip() + "\n")


def ecrire_vues(fiches):
    """vues/index.md, vues/cibles/<cible>.md, vues/familles/<famille>.md (supprime les pages obsolètes)."""
    tri = lambda cs: sorted(cs, key=lambda c: fiches[c]["titre"].lower())  # noqa: E731
    for sous in ("cibles", "familles"):
        d = os.path.join(VUES, sous)
        if os.path.isdir(d):
            for n in os.listdir(d):
                os.remove(os.path.join(d, n))
    # Une page par cible : chaque fiche sous chacune de ses cibles, avec ses autres cibles (vue holistique)
    d = os.path.join(VUES, "cibles")
    for cible, desc in VOCAB["cibles"].items():
        cs = [c for c, f in fiches.items() if cible in f["cibles"]]
        lignes = [f"# Cible : {cible}", "", f"{desc.capitalize()}. {len(cs)} fiches. {AVERT_GENERE} "
                  "« aussi : » signale les autres systèmes touchés par la même fiche.", ""]
        for t, titre in ORDRE_TYPES:
            ft = [c for c in cs if fiches[c]["type"] == t]
            if not ft:
                continue
            lignes += [f"## {titre} ({len(ft)})", ""]
            if t in ("actif", "produit"):
                for fam in VOCAB["famille"]:
                    ff = tri(c for c in ft if fiches[c]["famille"] == fam)
                    if ff:
                        lignes += [f"**{fam}** : " + " · ".join(_lien(fiches, c, d, cible) for c in ff), ""]
            else:
                lignes += [" · ".join(_lien(fiches, c, d, cible) for c in tri(ft)), ""]
        _ecrire(os.path.join(d, f"{cible}.md"), lignes)
    # Une page par famille (actifs et produits)
    d = os.path.join(VUES, "familles")
    for fam, desc in VOCAB["famille"].items():
        cs = [c for c, f in fiches.items() if f["famille"] == fam]
        lignes = [f"# Famille : {fam}", "", f"{desc.capitalize()}. {len(cs)} fiches. {AVERT_GENERE}", ""]
        for t, titre in ORDRE_TYPES:
            ft = tri(c for c in cs if fiches[c]["type"] == t)
            if ft:
                lignes += [f"## {titre} ({len(ft)})", ""] + [f"- {_lien(fiches, c, d)} — {', '.join(fiches[c]['cibles'])}" for c in ft] + [""]
        _ecrire(os.path.join(d, f"{fam}.md"), lignes)
    # Index des vues
    themes = sorted(n[:-3] for n in os.listdir(os.path.join(VUES, "themes")) if n.endswith(".md")) \
        if os.path.isdir(os.path.join(VUES, "themes")) else []
    compte = defaultdict(int)
    for f in fiches.values():
        compte[f["type"]] += 1
    lignes = ["# Vues du dépôt", "", AVERT_GENERE, "",
              f"{len(fiches)} fiches dans `fiches/` : " + ", ".join(f"{compte[t]} {titre.lower()}" for t, titre in ORDRE_TYPES) + ".", "",
              "## Par cible (système du corps)", ""]
    for cible, desc in VOCAB["cibles"].items():
        n = sum(cible in f["cibles"] for f in fiches.values())
        lignes.append(f"- [{cible}](cibles/{cible}.md) — {desc} ({n})")
    lignes += ["", "## Par famille (actifs et produits)", ""]
    for fam, desc in VOCAB["famille"].items():
        n = sum(f["famille"] == fam for f in fiches.values())
        lignes.append(f"- [{fam}](familles/{fam}.md) — {desc} ({n})")
    lignes += ["", "## Thèmes (pages éditoriales : regroupements, Top 3, fiches transversales)", ""]
    lignes += [f"- [{t}](themes/{t}.md)" for t in themes]
    _ecrire(os.path.join(VUES, "index.md"), lignes)


def ecrire(fiches, par_pmid, paires):
    ecrire_vues(fiches)
    os.makedirs(SORTIE, exist_ok=True)
    donnees = {
        "fiches": {c: {k: v for k, v in f.items() if k != "citations"} | {"pmid": sorted(f["pmid"])}
                   for c, f in sorted(fiches.items())},
        "pmid_partages": {p: sorted(cs) for p, cs in sorted(par_pmid.items()) if len(cs) > 1},
    }
    with open(os.path.join(SORTIE, "graphe.json"), "w", encoding="utf-8") as fh:
        json.dump(donnees, fh, ensure_ascii=False, indent=1)

    noeuds = [{"id": c, "titre": f["titre"], "type": f["type"], "cat": f["famille"] or f["type"], "preuve": f["preuve"],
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
          f"{len(communs)} paires à ≥ {SEUIL_SUGGESTION} PMID communs → graphe/graphe.json, graphe/graphe.html, vues/")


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
