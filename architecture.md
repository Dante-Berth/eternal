# Architecture cible : du dépôt de fiches à une base de connaissances pour une application

Validée le 2026-10-29 ; étapes 0 à 3 réalisées le même jour (voir § 7). Objectif final : une application de suivi médical et d'optimisation qui enregistre les données biologiques d'une personne, et un LLM branché sur ce dépôt qui conseille quoi faire ou quoi améliorer, avec une vue **holistique** (un levier agit sur plusieurs systèmes, et deux objectifs peuvent entrer en conflit).

## 1. Constat mesuré (2026-10-29, `graphe/graphe.json` et scripts ad hoc)

| Mesure | Valeur | Conséquence |
|---|---|---|
| Fiches | 400 (229 actifs, 94 conditions, 58 produits, 10 protocoles, 9 actes) | |
| Liens internes qui traversent deux catégories | 886 sur 2 187 (41 %) | le rangement par catégorie ne reflète pas la structure réelle |
| Fiches à plusieurs cibles | 207 sur 400 (52 %) | aucun rangement par organe ou par cible ne peut être exact non plus |
| `complements/` | cibles principales réparties sur 5 systèmes (muscle-os 28, cœur-métabolisme 17, prévention 11, cerveau 8, santé mentale 6) | le dossier décrit une forme galénique, pas un usage |
| `mode-de-vie/` | 45 fiches à cible principale cœur-métabolisme | idem |
| Fiches avec ≤ 1 lien entrant | 101 | un quart du dépôt est peu atteignable en navigation |
| Biomarqueurs | ~25 fiches typées `condition` (ApoB, HbA1c, Lp(a), TSH, testostérone…) | le futur suivi biologique n'a pas d'entité dédiée |
| Lignes taguées | 8 125, dont 64 % avec le PMID sur la même ligne | une extraction automatique des affirmations est réaliste |
| Titres de section | dérive par rapport aux templates (« TL;DR » / « TL;DR (5 lignes max) », « Formes disponibles et statut » / « … de chacune ») | à harmoniser avant de découper en morceaux pour le LLM |
| Doublons ou recouvrements | `secretagogues-gh` / `secretagogues-de-gh-et-hormone-de-croissance` / `tesamoreline` ; `apob-lipides-et-statines` / `biomarqueur-apob` ; 5 fiches `alimentation.md` + la synthèse ; 2 `protocole-debutant.md` | à fusionner ou renommer (les identifiants doivent être uniques) |

Conclusion : un dossier ne porte qu'une dimension. Le rangement actuel (catégorie) et le plan précédent (rangement par organe) mettent tous les deux une dimension multiple dans un arbre unique. Pour une application, l'arborescence compte peu ; ce qui compte, c'est des **entités identifiées** et des **relations typées**.

## 2. Principes

1. **Trois couches séparées.**
   - *Connaissance* (ce dépôt) : fiches en Markdown pour les humains, frontmatter et fichiers YAML pour les machines. Aucune donnée personnelle, jamais.
   - *Compilation* (`scripts/compiler.py`) : produit une base interrogeable (`build/connaissances.sqlite`), des morceaux pour la recherche du LLM (`build/morceaux.jsonl`) et le graphe.
   - *Application* (dépôt séparé) : profil, mesures, journal, recommandations, interface LLM. Elle consomme la compilation, elle n'édite pas les fiches.
2. **Un seul axe dans les dossiers : le type d'entité.** Les cibles, les familles (complément, médicament, peptide…), les statuts sont des métadonnées. Plus de règle « où ranger » avec exceptions.
3. **L'identifiant d'une fiche est son nom de fichier**, unique dans tout le dépôt et stable. Un renommage passe par `deplacer.py`, qui réécrit les liens.
4. **La prose reste la source de vérité de l'argumentation ; les champs structurés en sont un résumé vérifiable.** Chaque champ chiffré porte son tag et son PMID, comme dans le texte.
5. **Le LLM explique, il ne décide pas seul.** Les règles de sécurité (contre-indications, interactions, seuils d'alerte, règle 7) sont des données déterministes que l'application applique avant tout conseil.

## 3. Le modèle holistique

Le cœur du modèle est une matrice **levier → effet → cible**, où la cible est un biomarqueur, une condition ou un système. Elle permet trois choses que des fiches isolées ne permettent pas :
- **Leviers à large spectre** : classer les leviers par la somme de leurs effets démontrés sur les systèmes qui concernent la personne.
- **Conflits d'objectifs** : afficher qu'un levier aide un système et en pénalise un autre.
- **Pièges d'interprétation** : savoir qu'un levier fausse un biomarqueur sans changer l'organe.

Exemple tiré des fiches existantes (même tag, même PMID) :

| Levier | Effet favorable | Effet défavorable ou piège | Fiche |
|---|---|---|---|
| Entraînement en résistance | force spécifique du muscle chez les 60 ans et plus, SMD 0,65 [A] (PMID 42570706) | | entrainement-en-resistance |
| Créatine | masse maigre ≈ +1,4 kg avec musculation chez l'adulte âgé [A] (PMID 29138605) | créatinine sanguine en hausse, DFG estimé faussement abaissé, DFG mesuré inchangé [A] (PMID 42507286) | creatine |
| Metformine | | gain de masse maigre freiné à la musculation chez les 65 ans et plus [B, ECR n=94] (PMID 31557380) ; gain de VO2 pic plus faible avec exercice [A] (PMID 42051241) | metformine |
| GLP-1 | événements cardiovasculaires HR 0,80 chez des patients à risque [B] (PMID 37952131) | 25 à 39 % du poids perdu en masse maigre, ≈ 17 % avec musculation [A] (PMID 41877354) | semaglutide-et-glp1 |

Les **systèmes** sont les 10 valeurs actuelles de `cibles` (cheveux, peau, cerveau, santé mentale, muscle-os, cœur-métabolisme, hormones-sexualité, sens-bouche, prévention, longévité). Chacun reçoit une page générée qui liste conditions, biomarqueurs et leviers, avec leurs effets croisés.

## 4. Arborescence cible

```text
/
├── README.md               # tableau de bord rédigé à la main (« ce qui marche », « argent gaspillé »)
├── CLAUDE.md, methodologie.md, architecture.md
├── fiches/
│   ├── actifs/             # molécules, compléments, peptides, aliments, comportements (champ famille)
│   ├── conditions/         # états, maladies, objectifs de santé
│   ├── biomarqueurs/       # nouveau type : tout ce qui se mesure (sang, fonctionnel, imagerie)
│   ├── protocoles/
│   ├── produits/
│   └── actes/
├── donnees/
│   ├── vocabulaire.json    # FAIT : types, cibles, familles, mesures, statuts (lu par verifier.py)
│   └── interactions.json   # À FAIRE : paires d'actifs : mécanisme, gravité, conduite, source
├── vues/
│   ├── index.md, cibles/, familles/   # FAIT, GÉNÉRÉ par graphe.py
│   └── themes/             # FAIT : les 13 anciens _index.md, éditoriaux (Top 3, regroupements)
├── _templates/
├── scripts/                # verifier, verifier_sources, deplacer, graphe, compiler, extraire_affirmations
└── build/                  # non versionné : connaissances.sqlite, morceaux.jsonl, graphe
```

Pourquoi `vues/` est généré : avec un rangement à plat, toutes les listes exhaustives se déduisent du frontmatter. Restent écrits à la main : la synthèse du README et les thèmes de `vues/themes/` (regroupements choisis, Top 3).

Choix d'outillage : JSON plutôt que YAML pour `donnees/`, et pas de JSON Schema, parce que les scripts n'utilisent que la bibliothèque standard de Python ; la validation se fait dans `verifier.py` à partir de `vocabulaire.json`.

## 5. Frontmatter étendu (progressif, validé par `verifier.py`)

Champs communs ajoutés : `alias` (noms commerciaux et synonymes, pour la recherche et pour que le LLM reconnaisse « MK-677 » = ibutamoren), `famille` (remplace `categorie` pour les actifs), `contre_indications` et `populations_a_risque` (vocabulaire contrôlé).

Biomarqueur :

```yaml
type: biomarqueur
unite: g/L
conversions: {mg/dL: 100}
plages:
  - {borne: ">", valeur: 1.0, sens: "risque accru", population: "adulte", source: "PMID …", preuve: B}
frequence_suivi: "selon le médecin"     # texte sourcé ou [?]
influence_par:
  - {actif: creatine, biomarqueur_mesure: creatinine, sens: "+", nature: artefact, preuve: A, pmid: 42507286}
alerte: "valeur > X : consulter"        # reprend « Quand consulter »
```

Actif :

```yaml
effets:
  - {cible: masse-maigre, sens: "+", taille: "+1,4 kg", population: "adulte âgé, avec musculation", preuve: A, pmid: 29138605}
  - {cible: creatinine, sens: "+", nature: artefact, preuve: A, pmid: 42507286}
delai_evaluation_semaines: 8           # seulement si sourcé
```

`verifier.py` contrôle que chaque `pmid` d'un champ figure dans les Sources de la fiche, et que chaque `cible` existe comme fiche ou comme système.

## 6. Le LLM et l'application

- **Accès au savoir par outils plutôt que par simple recherche de texte** : `fiche(id)`, `leviers_pour(cible, profil)`, `effets_croises(levier)`, `interactions(liste_actifs)`, `interpreter(biomarqueur, valeur, unite)`. La recherche de texte (morceaux par section, avec le frontmatter en métadonnées) complète pour les questions ouvertes.
- **Règles de réponse** : toute recommandation cite la fiche, le tag et le PMID ; jamais de posologie pour un injectable non autorisé (règle 7) ; un seuil d'alerte déclenche « consulter » avant tout conseil ; une contre-indication du profil bloque le levier.
- **Classement d'un levier pour une personne** : preuve × ampleur × pertinence pour ses systèmes hors cible − risques (contre-indications, interactions avec ses traitements) − coût. Calcul déterministe ; le LLM le commente.
- **Données personnelles** : données de santé au sens du RGPD ; en France, un hébergeur certifié HDS est obligatoire dès qu'on héberge pour autrui. Un logiciel qui produit des recommandations individuelles à partir de données biologiques relève probablement du règlement européen sur les dispositifs médicaux (règle 11) s'il est distribué. Usage strictement personnel : ces contraintes ne s'appliquent pas de la même façon. Points à vérifier avant toute diffusion, non sourcés ici.

## 7. Migration, étape par étape (un commit par étape, `verifier.py` à 0 erreur)

| Étape | Contenu | Risque |
|---|---|---|
| 0. Conventions | FAIT : ce document, `donnees/vocabulaire.json`, validation dans `verifier.py` | nul |
| 1. Hygiène | FAIT pour les titres (171 fiches) et les collisions de noms (9 fiches renommées) ; RESTE la fusion des doublons ; harmoniser les titres de section sur les templates (script), fusionner les doublons, renommer les 2 collisions de noms | faible |
| 2. Biomarqueurs | FAIT (24 fiches, champ `mesure`) ; type `biomarqueur`, template, reclassement des ~25 fiches | faible |
| 3. Rangement à plat | FAIT (400 fiches, 2 187 liens conservés, champ `famille` sur 287 fiches) ; déplacement en lot vers `fiches/<type>/` (logique de `deplacer.py`), `categorie` → `famille`, index générés dans `vues/`, mise à jour de CLAUDE.md et des skills | moyen (tous les liens réécrits ; réversible par git) |
| 4. Champs structurés | biomarqueurs d'abord (unités, plages, `influence_par`) car le suivi en dépend ; puis contre-indications et interactions ; puis `effets` : FAIT en pilote le 2026-11-08 dans `donnees/effets.json` (et non dans le frontmatter, comme `interactions.json`), 8 effets (créatine, tendons) contrôlés par `verifier.py` (valeur et source présentes dans la fiche) ; reste l'extension aux autres fiches, relue à la main | long, incrémental |
| 5. Compilation | `compiler.py` → SQLite + morceaux + tests | faible |
| 6. Application | dépôt séparé, prototype personnel | hors de ce dépôt |

Ce plan remplace l'étape 3 du plan « réorganisation par cible » du 2026-10-08 : la dimension « cible » reste, mais en métadonnée et en vues générées, pas en dossiers.
