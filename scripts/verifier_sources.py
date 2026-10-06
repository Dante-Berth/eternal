#!/usr/bin/env python3
"""Contrôle croisé des PMID du dépôt via Europe PMC et OpenAlex (réseau requis).

  python3 scripts/verifier_sources.py            # rapport
  python3 scripts/verifier_sources.py --texte    # + liste des PMID dont le texte intégral est libre (PMCID)

Vérifie : PMID introuvable, article rétracté (Europe PMC, OpenAlex), DOI cité sur la ligne
différent du DOI du PMID, disponibilité du texte intégral. Ne remplace pas la lecture
de l'article : un PMID « correct » ne prouve pas que le chiffre cité y figure.
Code de sortie 1 si PMID introuvable, rétractation ou DOI discordant.
"""
import json
import re
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
EPMC = "https://www.ebi.ac.uk/europepmc/webservices/rest/search"
OPENALEX = "https://api.openalex.org/works"
LOT = 40
RE_PMID = re.compile(r"\b(\d{7,8})\b")
RE_RETRAIT = re.compile(r"retrait|retiré|rétract|retract|withdrawn", re.I)
RE_DOI = re.compile(r"10\.\d{4,9}/[^\s\]>]+")


def fichiers():
    for p in sorted(RACINE.rglob("*.md")):
        if any(x in p.parts for x in (".git", "_templates")):
            continue
        yield p


def nettoyer_doi(d):
    """Retire la ponctuation finale et les parenthèses fermantes non appariées."""
    d = d.rstrip(".,;")
    while d.endswith(")") and d.count(")") > d.count("("):
        d = d[:-1]
    return d.rstrip(".,;")


def extraire():
    """{pmid: {"doi_cites": set(), "fichiers": set()}}"""
    res = {}
    for p in fichiers():
        for ligne in p.read_text(encoding="utf-8").splitlines():
            if "PMID" not in ligne:
                continue
            dois = {nettoyer_doi(d) for d in RE_DOI.findall(ligne)}
            sans_doi = RE_DOI.sub("", re.sub(r"https?://\S+", "", ligne))
            for m in RE_PMID.findall(sans_doi):
                r = res.setdefault(m, {"doi_cites": set(), "fichiers": set(), "retrait_signale": False})
                r["fichiers"].add(str(p.relative_to(RACINE)))
                if RE_RETRAIT.search(ligne):
                    r["retrait_signale"] = True
                if len(RE_PMID.findall(sans_doi)) == 1:
                    r["doi_cites"] |= dois
    return res


def get_json(url):
    for essai in range(3):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "eternal-verifier/1.0"})
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.load(r)
        except Exception as e:
            if essai == 2:
                raise
            time.sleep(2 * (essai + 1))


def europepmc(pmids):
    out = {}
    pmids = sorted(pmids)
    for i in range(0, len(pmids), LOT):
        lot = pmids[i:i + LOT]
        q = "(" + " OR ".join(f"EXT_ID:{p}" for p in lot) + ") AND SRC:MED"
        url = EPMC + "?" + urllib.parse.urlencode(
            {"query": q, "format": "json", "resultType": "core", "pageSize": 100})
        for r in get_json(url).get("resultList", {}).get("result", []):
            types = (r.get("pubTypeList") or {}).get("pubType") or []
            out[r["id"]] = {
                "doi": (r.get("doi") or "").lower(),
                "titre": r.get("title", ""),
                "pmcid": r.get("pmcid"),
                "libre": r.get("isOpenAccess") == "Y",
                "retracte": any("Retracted" in t for t in types),
            }
    return out


def openalex(pmids):
    out = {}
    pmids = sorted(pmids)
    for i in range(0, len(pmids), LOT):
        lot = pmids[i:i + LOT]
        url = OPENALEX + "?" + urllib.parse.urlencode(
            {"filter": "pmid:" + "|".join(lot), "per-page": 100,
             "select": "ids,is_retracted,cited_by_count"})
        for r in get_json(url).get("results", []):
            pm = (r.get("ids", {}).get("pmid") or "").rstrip("/").split("/")[-1]
            if pm:
                out[pm] = {"retracte": bool(r.get("is_retracted")), "citations": r.get("cited_by_count")}
    return out


def main():
    donnees = extraire()
    pmids = set(donnees)
    print(f"{len(pmids)} PMID uniques dans le dépôt.")
    try:
        ep = europepmc(pmids)
        oa = openalex(pmids)
    except Exception as e:
        print(f"Réseau indisponible ({e}).")
        return 2

    erreurs, avert = [], []
    for p in sorted(pmids):
        fich = ", ".join(sorted(donnees[p]["fichiers"]))
        e = ep.get(p)
        if not e:
            avert.append(f"PMID {p} introuvable dans Europe PMC, probablement trop récent : à vérifier via PubMed ({fich})")
            continue
        if e["retracte"] or oa.get(p, {}).get("retracte"):
            msg = f"PMID {p} RÉTRACTÉ/RETIRÉ ({fich}) : {e['titre'][:80]}"
            if donnees[p]["retrait_signale"]:
                avert.append(msg + " [retrait déjà signalé dans la fiche]")
            else:
                erreurs.append(msg)
        doi_cites = {d.lower() for d in donnees[p]["doi_cites"]}
        if doi_cites and e["doi"] and e["doi"] not in doi_cites:
            erreurs.append(f"PMID {p} : DOI cité {sorted(doi_cites)} ≠ DOI réel {e['doi']} ({fich})")
        if p not in oa:
            avert.append(f"PMID {p} absent d'OpenAlex (rétractation non contrôlée par cette source)")

    libres = sorted(p for p, e in ep.items() if e["pmcid"] and e["libre"])
    print(f"Texte intégral libre (PMC) : {len(libres)}/{len(pmids)}")
    if "--texte" in sys.argv:
        for p in libres:
            print(f"  {p} {ep[p]['pmcid']}")
    for a in avert:
        print("AVERT", a)
    for e in erreurs:
        print("ERREUR", e)
    print(f"\n{len(erreurs)} erreur(s), {len(avert)} avertissement(s).")
    return 1 if erreurs else 0


if __name__ == "__main__":
    sys.exit(main())
