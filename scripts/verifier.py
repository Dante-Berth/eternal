#!/usr/bin/env python3
"""Contrôles de cohérence du repo (bibliothèque standard uniquement).

Usage :
  python3 scripts/verifier.py           # erreurs, avertissements, résumé de la dette
  python3 scripts/verifier.py --dette   # + tableau de dette par fiche
  python3 scripts/verifier.py --pmid    # + vérification des PMID via l'API eutils (réseau requis)

Code de sortie 1 en cas d'erreur (liens, frontmatter, noms de fichiers, pied de page, Sources,
fiche absente du _index.md de sa catégorie, catégorie absente du README).
Une catégorie = un dossier de premier niveau qui contient un _index.md.
"""
import json
import os
import re
import sys
import urllib.request
from collections import defaultdict

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PIED = ("Fiche éducative à usage personnel. Pas un avis médical. "
        "Consulter un médecin ou un dermatologue avant tout traitement.")

CLES = ["titre", "type", "categorie", "cibles", "preuve_globale", "statut_fr", "derniere_maj", "sources_verifiees"]
CLES_TYPE = {
    "produit": ["actif_principal", "concentration", "prix_mois_eur", "prix_date"],
    "acte": ["cout_eur", "prix_date"],
    "biomarqueur": ["mesure"],
}
CIBLES = {"cheveux", "peau", "cerveau", "sante-mentale", "muscle-os", "coeur-metabolisme",
          "hormones-sexualite", "sens-bouche", "prevention", "longevite"}
ENUMS = {
    "type": {"condition", "actif", "produit", "protocole", "acte", "biomarqueur"},
    "categorie": {d for d in os.listdir(RACINE) if os.path.isfile(os.path.join(RACINE, d, "_index.md"))},
    "preuve_globale": {"A", "B", "C", "D", "M", "?"},
    "sources_verifiees": {"true", "partielle", "false"},
    "statut_fr": {"cosmetique", "complement_alimentaire", "aliment", "medicament_sans_ordonnance",
                  "medicament_ordonnance", "hors_amm", "dispositif_medical", "acte_medical",
                  "non_autorise", "non_applicable", "mixte"},
    "mesure": {"sang", "urine", "fonctionnel", "imagerie", "genetique", "mixte"},
}
DOSSIER_TYPE = {"conditions": "condition", "actifs": "actif", "produits": "produit",
                "protocoles": "protocole", "actes": "acte", "biomarqueurs": "biomarqueur", "topiques": "actif", "injectables": "actif"}

RE_LIEN = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
RE_TAG = re.compile(r"\[([ABCDM?])([^\]]*)\](?!\()")
RE_DETTE = re.compile(r"non (?:re)?vérifi|à vérifier|non sourc|non extrai|non lu", re.I)


def slug(titre):
    titre = re.sub(r"[^\w\- ]", "", titre.strip().lower())
    return titre.replace(" ", "-")


def ancres(texte):
    vues, res = defaultdict(int), set()
    for h in re.findall(r"^#{1,6}\s+(.+?)\s*$", texte, re.M):
        s = slug(h)
        res.add(s if vues[s] == 0 else f"{s}-{vues[s]}")
        vues[s] += 1
    return res


def frontmatter(texte):
    m = re.match(r"^---\n(.*?)\n---\n", texte, re.S)
    if not m:
        return None
    fm = {}
    for ligne in m.group(1).splitlines():
        if ":" in ligne:
            k, v = ligne.split(":", 1)
            fm[k.strip()] = v.split("#")[0].strip().strip('"').strip("'")
    return fm


def pmids(texte):
    """PMID = nombre de 7-8 chiffres sur une ligne qui contient « PMID » (DOI et URL retirés)."""
    res = set()
    for ligne in texte.splitlines():
        if "PMID" in ligne:
            ligne = re.sub(r"(doi:|https?://)\S+|10\.\d{4,9}/\S+", "", ligne)
            res.update(re.findall(r"\b\d{7,8}\b", ligne))
    return res


def liens_de(c, texte):
    """Chemins (relatifs à la racine) des fichiers liés depuis c."""
    return {os.path.normpath(os.path.join(os.path.dirname(c), l.partition("#")[0]))
            for l in RE_LIEN.findall(texte) if not re.match(r"[a-z]+:|#", l)}


def fichiers_md():
    for dossier, sous, noms in os.walk(RACINE):
        sous[:] = sorted(d for d in sous if not d.startswith(".") and d != "scripts")
        for n in sorted(noms):
            if n.endswith(".md"):
                yield os.path.relpath(os.path.join(dossier, n), RACINE)


def est_fiche(chemin):
    parties = chemin.split(os.sep)
    return (len(parties) >= 2 and parties[0] != "_templates"
            and not parties[-1].startswith("_") and parties[-1] != "CLAUDE.md")


def verifier_pmid(liste):
    liste = sorted(liste)
    print(f"\n== Vérification de {len(liste)} PMID via eutils ==")
    for i in range(0, len(liste), 200):
        url = ("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&retmode=json&id="
               + ",".join(liste[i:i + 200]))
        try:
            with urllib.request.urlopen(url, timeout=30) as r:
                res = json.load(r)["result"]
        except Exception as e:  # réseau bloqué : passer par le MCP PubMed
            print(f"Réseau indisponible ({e}). Vérifier les PMID via le MCP PubMed.")
            return 0
        for p in liste[i:i + 200]:
            x = res.get(p, {})
            if not x or "error" in x:
                print(f"ERREUR PMID {p} introuvable")
                continue
            auteur = (x.get("authors") or [{"name": "?"}])[0]["name"]
            print(f"{p} | {auteur} | {x.get('pubdate', '')[:4]} | {x.get('title', '')[:110]}")
    return 0


def main():
    erreurs, avert, dette, cibles = [], [], [], defaultdict(int)
    textes = {c: open(os.path.join(RACINE, c), encoding="utf-8").read() for c in fichiers_md()}
    tous_pmid = set()

    for c, t in textes.items():
        nom = os.path.basename(c)
        for partie in c.split(os.sep):
            if partie not in ("_templates", "_index.md", "README.md", "CLAUDE.md") and \
                    not re.fullmatch(r"[a-z0-9-]+(\.md)?", partie):
                erreurs.append(f"{c} : nom non conforme ({partie})")
        # Liens internes et ancres
        for cible in RE_LIEN.findall(t):
            if re.match(r"[a-z]+:", cible):
                continue
            chemin, _, ancre = cible.partition("#")
            dest = os.path.normpath(os.path.join(os.path.dirname(c), chemin)) if chemin else c
            if not os.path.exists(os.path.join(RACINE, dest)):
                erreurs.append(f"{c} : lien cassé → {cible}")
                continue
            cibles[dest] += dest != c
            if ancre and dest.endswith(".md") and ancre not in ancres(textes.get(dest, "")):
                erreurs.append(f"{c} : ancre absente → {cible}")
        if not est_fiche(c):
            continue
        # Frontmatter
        fm = frontmatter(t)
        if fm is None:
            erreurs.append(f"{c} : frontmatter absent")
            continue
        for k in CLES + CLES_TYPE.get(fm.get("type"), []):
            if not fm.get(k):
                erreurs.append(f"{c} : clé '{k}' absente ou vide")
        for k, valeurs in ENUMS.items():
            if fm.get(k) and fm[k] not in valeurs:
                erreurs.append(f"{c} : {k} = '{fm[k]}' hors liste")
        if fm.get("cibles"):
            liste = [x.strip() for x in fm["cibles"].strip("[]").split(",") if x.strip()]
            hors = [x for x in liste if x not in CIBLES]
            if not liste or hors or len(set(liste)) != len(liste):
                erreurs.append(f"{c} : cibles invalides ({fm['cibles']}) ; valeurs permises : {', '.join(sorted(CIBLES))}")
        if fm.get("derniere_maj") and not re.fullmatch(r"\d{4}-\d{2}-\d{2}", fm["derniere_maj"]):
            erreurs.append(f"{c} : derniere_maj au mauvais format")
        if fm.get("categorie") and fm["categorie"] != c.split(os.sep)[0]:
            erreurs.append(f"{c} : categorie '{fm['categorie']}' ≠ dossier '{c.split(os.sep)[0]}'")
        attendu = DOSSIER_TYPE.get(c.split(os.sep)[-2])
        if attendu and fm.get("type") != attendu:
            erreurs.append(f"{c} : type '{fm.get('type')}' alors que le dossier attend '{attendu}'")
        # Pied de page
        lignes = [l.strip() for l in t.strip().splitlines() if l.strip()]
        if not lignes or lignes[-1] != PIED:
            erreurs.append(f"{c} : pied de page absent ou modifié (dernière ligne)")
        # Sources et PMID
        corps, _, sources = t.partition("\n## Sources")
        if not _:
            (avert if fm.get("type") == "protocole" else erreurs).append(f"{c} : section '## Sources' absente")
        cites = pmids(t)
        tous_pmid |= cites
        manquants = pmids(corps) - pmids(sources)
        if _ and manquants:
            avert.append(f"{c} : PMID cités hors Sources : {', '.join(sorted(manquants))}")
        # Tags hors échelle (une lettre, puis éventuellement ', qualificatif')
        for lettre, reste in RE_TAG.findall(t):
            if reste and not reste.startswith(", "):
                avert.append(f"{c} : tag hors échelle [{lettre}{reste}]")
        if fm.get("sources_verifiees") == "true" and RE_DETTE.search(t):
            avert.append(f"{c} : sources_verifiees: true alors que la fiche contient du « non vérifié »")
        dette.append((len(re.findall(r"\[\?\]", t)), len(RE_DETTE.findall(t)), c))

    for c in textes:
        if est_fiche(c) and cibles[c] == 0:
            avert.append(f"{c} : fiche orpheline (aucun lien entrant)")

    # Rangement : chaque fiche dans l'index de sa catégorie, chaque catégorie dans le README
    for cat in sorted(ENUMS["categorie"]):
        index = os.path.join(cat, "_index.md")
        lies = liens_de(index, textes.get(index, ""))
        for c in textes:
            if est_fiche(c) and c.split(os.sep)[0] == cat and c not in lies:
                erreurs.append(f"{c} : absente de {index}")
        if index not in liens_de("README.md", textes.get("README.md", "")):
            erreurs.append(f"README.md : catégorie {cat} non liée")

    for e in erreurs:
        print("ERREUR", e)
    for a in avert:
        print("AVERT ", a)
    print(f"\n{len(erreurs)} erreur(s), {len(avert)} avertissement(s), {len(dette)} fiches, "
          f"{len(tous_pmid)} PMID uniques.")
    print(f"Dette : {sum(d[0] for d in dette)} [?] et {sum(d[1] for d in dette)} mentions « non vérifié ».")
    if "--dette" in sys.argv:
        print("\n[?] | non vérifié | fiche")
        for q, nv, c in sorted(dette, reverse=True):
            print(f"{q:3} | {nv:3} | {c}")
    if "--pmid" in sys.argv:
        verifier_pmid(tous_pmid)
    return 1 if erreurs else 0


if __name__ == "__main__":
    sys.exit(main())
