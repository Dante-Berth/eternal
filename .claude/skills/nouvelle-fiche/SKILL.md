---
name: nouvelle-fiche
description: Créer une ou plusieurs fiches (condition, actif, produit, protocole, acte) dans ce dépôt santé/anti-âge, de la recherche PubMed au commit. À utiliser dès qu'on demande une nouvelle fiche, un nouveau sujet, un nouveau produit ou un nouveau dossier.
---

# Nouvelle fiche

Les règles 1 à 8 du CLAUDE.md s'appliquent à chaque ligne. Cette procédure dit dans quel ordre travailler.

## 1. Cadrer
- Lire `methodologie.md` et le template `_templates/fiche-<type>.md`.
- Chercher si la molécule ou le levier a déjà une fiche (`grep -ril "<nom>" --include=*.md .`). Si oui : ajouter une section d'indication à la fiche existante, ne pas créer de doublon.
- Repérer les fiches voisines à relier : `python3 scripts/graphe.py --fiche <sujet proche>`.
- Emplacement : `fiches/<type>s/<nom>.md` (section « Où ranger une fiche » du CLAUDE.md). Nom de fichier unique dans `fiches/`, minuscules, tirets, sans accents.
- Cibles : toutes les cibles où l'effet est documenté, favorable ou défavorable (vue holistique) ; famille pour un actif ou un produit (`donnees/vocabulaire.json`).

## 2. Rechercher (ordre de methodologie.md)
1. Preuves de référence : Cochrane, grosses méta-analyses, essais pivots, recommandations (HAS, EADV, ISSN…). MCP PubMed `search_articles` avec filtres `Meta-Analysis[pt]`, `Randomized Controlled Trial[pt]`, tri par pertinence.
2. Publications récentes pour mettre à jour.
3. Réglementaire et produits sur le web : BDPM, ANSM, CosIng, catalogue Novel Food, ANSES, liste AMA de l'année ; pour un produit, site de la marque et au moins 2 vendeurs français (prix, INCI, concentration déclarée).

## 3. Vérifier chaque référence avant de l'écrire
- `get_article_metadata` (MCP PubMed) ou eutils : titre, premier auteur, année, revue, DOI.
- Le chiffre cité doit être dans le résumé. Sinon : texte intégral (`get_full_text_article`) et le préciser, ou ne pas citer le chiffre.
- Noter les conflits d'intérêts visibles (affiliations industrielles, financement fabricant) : ils changent la lecture.
- Référence invérifiable : pas de référence, affirmation taguée [?].

## 3 bis. Checklist avant de rédiger (évite les [?] évitables)
Un [?] est légitime seulement s'il note une vraie absence de donnée (règle 8). Une lacune de recherche se comble avant la rédaction :
- Réglementaire : fichiers ouverts BDPM (CIS_bdpm, CIS_CPD_bdpm, CIS_CIP_bdpm, CIS_HAS_SMR), ANSM, CRAT (grossesse), ANSES (apports, plafonds) ; noter la date. Si une page est inaccessible, l'écrire (« inaccessible le AAAA-MM-JJ »), ne pas la laisser en [?] muet.
- Prix et remboursement : BDPM (CIS_CIP) pour un médicament ; deux vendeurs pour un produit.
- Pour chaque traitement cité : une méta-analyse ou un ECR relu (`Meta-Analysis[pt]`, `Randomized Controlled Trial[pt]`), sinon dire qu'il n'y en a pas.
- Recommandations : au moins une société savante ou la HAS.
- Ne pas écrire une section annexe (mécanisme, compléments, coûts) si on n'a pas de source : mieux vaut une fiche plus courte qu'une ligne [?] de remplissage.
- Un point non lu s'écrit « non lu » ou « non consulté » avec le motif, et compte dans la dette : ne jamais retirer un [?] en reformulant sans avoir comblé la lacune.

## 4. Rédiger
- Frontmatter complet (spécification dans le CLAUDE.md, dont `cibles:`), `derniere_maj` = date du jour.
- `sources_verifiees: true` seulement si toutes les références ont été relues contre leur résumé et qu'il ne reste aucun « non vérifié » ; sinon `partielle`.
- Chaque affirmation d'efficacité taguée ; tag au format `[A]` ou `[B, ECR unique n=…]` (jamais `[A/B]`).
- Faits réglementaires et prix : source officielle ou vendeur + « (consulté le AAAA-MM-JJ) », sans tag.
- Ce qu'on n'a pas cherché ou pas trouvé : l'écrire (« non recherché » / [?]), jamais extrapoler.
- Injectable non autorisé : aucune dose, reconstitution ou voie d'injection ; section « Ce qu'un médecin pourrait évaluer » et alternatives autorisées. Jamais de fiche produit.
- Sections du template dans l'ordre ; pied de page exact en dernière ligne.

## 5. Relier
- Liens croisés : actif ↔ produit ↔ condition ↔ protocole, et depuis les fiches transversales concernées (sommeil, exercice, alimentation…).
- Une étude déjà citée ailleurs (`python3 scripts/graphe.py --pmid <n>`) : reprendre le même chiffre et le même tag, ou expliquer l'écart. `--suggestions` signale les fiches qui partagent ≥ 3 PMID sans lien.
- Les vues par cible et par famille se régénèrent seules (hook). Ajouter la fiche au(x) thème(s) pertinent(s) de `vues/themes/`. Produit : revoir le Top 3 preuve/prix du thème (critères : preuve de l'actif, concentration efficace, prix, tolérance ; une ligne de justification chacun).
- README : mettre à jour « Ce qui marche vraiment » ou « Argent gaspillé » si la fiche change la synthèse, avec la date de l'état.
- Nouveau thème éditorial : `vues/themes/<nom>.md` (apparaît seul dans `vues/index.md`) et lien dans la section Naviguer du README. Nouvelle cible ou famille : `donnees/vocabulaire.json` d'abord.

## 6. Contrôler et livrer
- `python3 scripts/verifier.py` : 0 erreur. Traiter aussi les avertissements introduits (PMID hors Sources, tag hors échelle, fiche orpheline).
- Gros lot de références : `python3 scripts/verifier_sources.py` (rétractations, DOI discordants).
- Commit si demandé, message au format du dépôt : `Thème : ce qui change` (ex. `Peau : fiche niacinamide et produit The Ordinary`).
- Message final : fiches créées, affirmations restées [?], points à approfondir (dont statuts réglementaires non consultés).
