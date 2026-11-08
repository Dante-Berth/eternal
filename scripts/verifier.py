#!/usr/bin/env python3
"""Contrôles de cohérence du repo (bibliothèque standard uniquement).

Usage :
  python3 scripts/verifier.py           # erreurs, avertissements, résumé de la dette
  python3 scripts/verifier.py --dette   # + tableau de dette par fiche
  python3 scripts/verifier.py --pmid    # + vérification des PMID via l'API eutils (réseau requis)

Code de sortie 1 en cas d'erreur (liens, frontmatter, noms de fichiers, pied de page, Sources,
fiche hors de fiches/<type>/, identifiant en double).
Arborescence : fiches/<type>/<id>.md ; vues/ (pages générées par graphe.py, et vues/themes/ éditoriales).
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

VOCAB = json.load(open(os.path.join(RACINE, "donnees", "vocabulaire.json"), encoding="utf-8"))
CLES = ["titre", "type", "cibles", "preuve_globale", "statut_fr", "derniere_maj", "sources_verifiees"]
CLES_TYPE = {
    "actif": ["famille"],
    "produit": ["famille", "actif_principal", "concentration", "prix_mois_eur", "prix_date"],
    "acte": ["cout_eur", "prix_date"],
    "biomarqueur": ["mesure", "marqueurs"],
}
MARQUEURS = json.load(open(os.path.join(RACINE, "donnees", "marqueurs.json"), encoding="utf-8"))["marqueurs"]
def _json_optionnel(nom):
    chemin = os.path.join(RACINE, "donnees", nom)
    return json.load(open(chemin, encoding="utf-8")) if os.path.exists(chemin) else {}


HABITUDES = _json_optionnel("habitudes.json").get("habitudes", [])
INTERACTIONS = _json_optionnel("interactions.json")
EFFETS = _json_optionnel("effets.json").get("effets", [])
CIBLES = set(VOCAB["cibles"])
ENUMS = {k: set(VOCAB[k]) for k in ("type", "famille", "mesure", "preuve_globale", "sources_verifiees", "statut_fr")}
DOSSIER_TYPE = {"conditions": "condition", "biomarqueurs": "biomarqueur", "actifs": "actif",
                "produits": "produit", "protocoles": "protocole", "actes": "acte"}
# Dossiers autorisés pour un .md hors racine ; vues/ hors themes/ est généré (exclu du calcul des orphelines)
DOSSIERS_MD = ("fiches", "vues", "_templates")
GENERE = ("vues/cibles/", "vues/familles/", "vues/index.md")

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
    return len(parties) == 3 and parties[0] == "fiches" and not parties[-1].startswith("_")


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


def liste_fm(valeur):
    return [x.strip() for x in valeur.strip("[]").split(",") if x.strip()]


def verifier_marqueurs(fiches_fm):
    """donnees/marqueurs.json : identifiants, unités, conversions ; cohérence avec `marqueurs:` des fiches."""
    erreurs, ids = [], set()
    for x in MARQUEURS:
        mid = x.get("id", "")
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", mid):
            erreurs.append(f"marqueurs.json : identifiant invalide '{mid}'")
        if mid in ids:
            erreurs.append(f"marqueurs.json : identifiant en double '{mid}'")
        ids.add(mid)
        for k in ("nom", "fiche", "unite"):
            if not x.get(k):
                erreurs.append(f"marqueurs.json : {mid} : '{k}' absent")
        fm = fiches_fm.get(x.get("fiche"))
        if fm is None:
            erreurs.append(f"marqueurs.json : {mid} : fiche '{x.get('fiche')}' introuvable")
        elif fm.get("type") != "biomarqueur":
            erreurs.append(f"marqueurs.json : {mid} : la fiche '{x['fiche']}' n'est pas un biomarqueur")
        elif mid not in liste_fm(fm.get("marqueurs", "")):
            erreurs.append(f"marqueurs.json : {mid} : absent de `marqueurs:` de la fiche '{x['fiche']}'")
        if x.get("forme", "paire") != "paire":
            erreurs.append(f"marqueurs.json : {mid} : forme '{x['forme']}' inconnue (seule 'paire' existe)")
        vues = {x.get("unite")}
        for cv in x.get("conversions", []):
            if not cv.get("unite") or cv["unite"] in vues:
                erreurs.append(f"marqueurs.json : {mid} : conversion sans unité ou en double ({cv.get('unite')})")
            vues.add(cv.get("unite"))
            if not isinstance(cv.get("facteur"), (int, float)) or cv["facteur"] <= 0 or \
                    not isinstance(cv.get("decalage", 0), (int, float)):
                erreurs.append(f"marqueurs.json : {mid} : facteur/décalage invalide ({cv.get('unite')})")
    for fid, fm in fiches_fm.items():
        for mid in liste_fm(fm.get("marqueurs", "")):
            if mid not in ids:
                erreurs.append(f"{fid} : marqueur '{mid}' absent de donnees/marqueurs.json")
        if fm.get("type") == "biomarqueur" and liste_fm(fm.get("marqueurs", "")):
            principaux = [x["id"] for x in MARQUEURS if x["fiche"] == fid]
            if not principaux:
                erreurs.append(f"{fid} : liste des marqueurs mais aucun n'a cette fiche pour fiche principale")
    return erreurs


STATUTS_INTERACTION = {"documente", "plausible", "non_demontre", "aucune_donnee"}
MECANISMES = {"pharmacocinetique", "pharmacodynamique", "additif", "chimique", "inconnu"}
GRAVITES = {"inconnue", "mineure", "moderee", "majeure"}
SLUG = r"[a-z0-9]+(-[a-z0-9]+)*"


def verifier_interactions(fiches_fm, tous_pmid):
    """donnees/habitudes.json et donnees/interactions.json : références existantes, statuts permis, sources réelles."""
    erreurs, hab_ids = [], set()
    for h in HABITUDES:
        hid = h.get("id", "")
        if not re.fullmatch(SLUG, hid) or hid in hab_ids:
            erreurs.append(f"habitudes.json : identifiant invalide ou en double '{hid}'")
        hab_ids.add(hid)
        if not h.get("nom"):
            erreurs.append(f"habitudes.json : {hid} : 'nom' absent")
        if h.get("fiche") and h["fiche"] not in fiches_fm:
            erreurs.append(f"habitudes.json : {hid} : fiche '{h['fiche']}' introuvable")
    substances = INTERACTIONS.get("substances", {})
    for sid, s in substances.items():
        if not re.fullmatch(SLUG, sid) or not s.get("nom"):
            erreurs.append(f"interactions.json : substance '{sid}' invalide")
        for inclus in s.get("inclut", []):
            if inclus not in substances:
                erreurs.append(f"interactions.json : substance '{sid}' inclut '{inclus}' inconnue")
    vus = set()
    for x in INTERACTIONS.get("interactions", []):
        iid = x.get("id", "")
        if iid in vus or not re.fullmatch(SLUG + "(--" + SLUG + ")?", iid):
            erreurs.append(f"interactions.json : identifiant invalide ou en double '{iid}'")
        vus.add(iid)
        for cote in ("a", "b"):
            ref = x.get(cote, {})
            if len(ref) != 1 or next(iter(ref), None) not in ("fiche", "substance", "habitude"):
                erreurs.append(f"interactions.json : {iid} : côté {cote} doit avoir exactement une clé fiche, substance ou habitude")
                continue
            genre, cible = next(iter(ref.items()))
            existe = {"fiche": cible in fiches_fm, "substance": cible in substances, "habitude": cible in hab_ids}[genre]
            if not existe:
                erreurs.append(f"interactions.json : {iid} : {genre} '{cible}' introuvable")
        for cle, permis in (("statut", STATUTS_INTERACTION), ("mecanisme", MECANISMES), ("gravite", GRAVITES),
                            ("preuve", set(VOCAB["preuve_globale"]))):
            if x.get(cle) not in permis:
                erreurs.append(f"interactions.json : {iid} : {cle} = '{x.get(cle)}' hors liste")
        if not x.get("effet"):
            erreurs.append(f"interactions.json : {iid} : 'effet' absent")
        sources = x.get("sources", [])
        if x.get("statut") in ("documente", "plausible", "non_demontre") and not sources:
            erreurs.append(f"interactions.json : {iid} : statut {x.get('statut')} sans source")
        for s in sources:
            if "pmid" in s:
                if s["pmid"] not in tous_pmid:
                    erreurs.append(f"interactions.json : {iid} : PMID {s['pmid']} absent de toutes les fiches (l'ajouter d'abord à la fiche, vérifié)")
            elif not s.get("texte"):
                erreurs.append(f"interactions.json : {iid} : source sans pmid ni texte")
        if x.get("conduite") and not any("texte" in s for s in sources):
            erreurs.append(f"interactions.json : {iid} : conduite sans texte officiel en source")
    return erreurs


def verifier_effets(fiches_fm, textes):
    """donnees/effets.json : fiche d'actif existante, vocabulaire, valeur et source présentes dans la fiche."""
    erreurs, vus = [], set()
    parc = {os.path.basename(c)[:-3]: t for c, t in textes.items() if est_fiche(c)}
    for x in EFFETS:
        eid = x.get("id", "")
        if eid in vus or not re.fullmatch(SLUG + "--" + SLUG, eid):
            erreurs.append(f"effets.json : identifiant invalide ou en double '{eid}'")
        vus.add(eid)
        fiche = x.get("fiche")
        if fiche not in fiches_fm:
            erreurs.append(f"effets.json : {eid} : fiche '{fiche}' introuvable")
            continue
        if fiches_fm[fiche].get("type") != "actif":
            erreurs.append(f"effets.json : {eid} : la fiche '{fiche}' n'est pas un actif")
        for cle, permis in (("resultat", VOCAB["resultats"]), ("mesure", VOCAB["mesures_effet"]),
                            ("sens", VOCAB["sens_effet"]), ("critere", VOCAB["criteres_effet"]),
                            ("preuve", ["A", "B", "C", "D"])):
            if x.get(cle) not in permis:
                erreurs.append(f"effets.json : {eid} : {cle} = '{x.get(cle)}' hors liste")
        if not x.get("indication") or not x.get("population"):
            erreurs.append(f"effets.json : {eid} : 'indication' ou 'population' absente")
        v = x.get("valeur")
        if not isinstance(v, (int, float)) or isinstance(v, bool):
            erreurs.append(f"effets.json : {eid} : valeur non numérique")
        else:
            ic = x.get("ic")
            if ic is not None and not (isinstance(ic, list) and len(ic) == 2 and ic[0] <= ic[1]):
                erreurs.append(f"effets.json : {eid} : ic doit être [bas, haut] ou null")
            texte = parc.get(fiche, "")
            fr = lambda n: str(n).replace(".", ",")
            if fr(abs(v)) not in texte and fr(abs(v)).rstrip("0").rstrip(",") not in texte:
                erreurs.append(f"effets.json : {eid} : la valeur {fr(abs(v))} ne figure pas dans la fiche '{fiche}'")
        sources = x.get("sources", [])
        if not sources:
            erreurs.append(f"effets.json : {eid} : aucune source")
        for s in sources:
            texte = parc.get(fiche, "")
            if "pmid" in s:
                if s["pmid"] not in pmids(texte):
                    erreurs.append(f"effets.json : {eid} : PMID {s['pmid']} absent des Sources de la fiche '{fiche}'")
            elif "doi" in s:
                if s["doi"] not in texte:
                    erreurs.append(f"effets.json : {eid} : DOI {s['doi']} absent de la fiche '{fiche}'")
            else:
                erreurs.append(f"effets.json : {eid} : source sans pmid ni doi")
    return erreurs


def main():
    erreurs, avert, dette, cibles = [], [], [], defaultdict(int)
    textes = {c: open(os.path.join(RACINE, c), encoding="utf-8").read() for c in fichiers_md()}
    tous_pmid, fiches_fm = set(), {}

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
            cibles[dest] += dest != c and not c.startswith(GENERE)
            if ancre and dest.endswith(".md") and ancre not in ancres(textes.get(dest, "")):
                erreurs.append(f"{c} : ancre absente → {cible}")
        if os.sep in c and c.split(os.sep)[0] not in DOSSIERS_MD:
            erreurs.append(f"{c} : hors arborescence (fiches/<type>/, vues/ ou _templates/)")
        if not est_fiche(c):
            continue
        # Frontmatter
        fm = frontmatter(t)
        if fm is None:
            erreurs.append(f"{c} : frontmatter absent")
            continue
        fiches_fm[os.path.basename(c)[:-3]] = fm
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
        attendu = DOSSIER_TYPE.get(c.split(os.sep)[1])
        if fm.get("type") != attendu:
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

    # Identifiant = nom de fichier, unique dans tout fiches/
    par_nom = defaultdict(list)
    for c in textes:
        if est_fiche(c):
            par_nom[os.path.basename(c)].append(c)
    for nom, cs in par_nom.items():
        if len(cs) > 1:
            erreurs.append(f"identifiant {nom[:-3]} en double : {', '.join(cs)}")

    erreurs += verifier_marqueurs(fiches_fm)
    erreurs += verifier_interactions(fiches_fm, tous_pmid)
    erreurs += verifier_effets(fiches_fm, textes)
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
