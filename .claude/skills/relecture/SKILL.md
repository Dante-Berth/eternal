---
name: relecture
description: Relire et fiabiliser des fiches existantes de ce dépôt santé/anti-âge (contrôle affirmation ↔ résumé, retag, réduction de la dette « non vérifié » et [?], mise à jour réglementaire ou des prix). À utiliser pour « relis », « vérifie », « mets à jour », « réduis la dette » sur une fiche ou un dossier.
---

# Relecture de fiches

## 1. Choisir
- `python3 scripts/verifier.py --dette` classe les fiches par nombre de [?] et de « non vérifié ». Sans cible précise, commencer par les fiches les plus lues (liens entrants nombreux) ou les plus endettées.
- Lire la fiche entière avant de la modifier.

## 2. Contrôler chaque affirmation sourcée
Pour chaque PMID (MCP PubMed `get_article_metadata`, plusieurs PMID par appel) :
- titre, premier auteur, année et revue correspondent à la ligne Sources ;
- le chiffre cité est dans le résumé (sinon : texte intégral, le préciser) ;
- le tag correspond au type d'étude (méta-analyse d'ECR = A ; ECR unique = `[B, ECR unique n=…]` ; cohorte = B ; animal = C ; in vitro = D) ;
- l'étude dit bien ce que la phrase lui fait dire (population, dose, critère principal vs secondaire, association vs causalité).

Une étude citée dans d'autres fiches (`python3 scripts/graphe.py --pmid <n>`) : vérifier que chiffre et tag concordent partout. `--tags` liste les écarts de tag entre fiches.

Corriger sur place : chiffre faux → chiffre du résumé ; PMID qui ne correspond pas → chercher la bonne étude, sinon supprimer la référence et retaguer [?].

## 3. Réduire la dette
- « non vérifié » réglementaire : BDPM, ANSM, CosIng, Novel Food, liste AMA de l'année, avec date de consultation.
- [?] : une recherche ciblée ; si rien, garder [?] et écrire ce qui a été cherché.
- Prix d'un produit : 2 vendeurs français, fourchette, `prix_date`.
- `python3 scripts/verifier_sources.py` après une série de PMID (rétractations, DOI discordants).

## 4. Clore
- `derniere_maj` = date du jour ; `sources_verifiees: true` seulement si plus aucun « non vérifié » ni référence non relue.
- Répercuter les changements de conclusion dans les fiches liées (`python3 scripts/graphe.py --fiche <nom>` : liens entrants), les thèmes de `vues/themes/` (Top 3) et le README.
- `python3 scripts/verifier.py` : 0 erreur, puis commit si demandé (`Thème : relecture …`).
- Message final : corrections faites (avec les PMID concernés), références supprimées, [?] restants.
