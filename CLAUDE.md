# CLAUDE.md — Santé, Peptides & Anti-âge

Repository personnel de fiches Markdown sur la santé, les peptides (topiques, oraux, injectables) et l'anti-âge. Objectif : savoir ce qui marche vraiment, avec quel niveau de preuve, et éviter les pièges marketing. Langue : français. Ton : direct, sceptique, sans filtre.

Procédures pas à pas (skills du projet, dans `.claude/skills/`) :
- `/nouvelle-fiche` : créer une fiche ou un dossier, de la recherche au commit.
- `/relecture` : relire des fiches existantes, réduire la dette [?] et « non vérifié ».

## Règles non négociables

### 1. Niveau de preuve obligatoire
Chaque affirmation d'efficacité est taguée. Une affirmation sans tag est interdite.

| Tag | Signification |
|---|---|
| [A] | Méta-analyse ou plusieurs essais randomisés contrôlés humains |
| [B] | Petits essais humains, études ouvertes, séries de cas |
| [C] | Études animales |
| [D] | In vitro uniquement |
| [M] | Marketing / allégation fabricant sans étude |
| [?] | Aucune donnée trouvée |

Format d'écriture (une lettre + qualificatif éventuel, pas de `[A/B]`) : voir [methodologie.md](methodologie.md).

### 2. Vérification des sources (CRITIQUE)
- Ne JAMAIS citer un PMID, DOI ou titre d'étude de mémoire.
- Avant d'écrire une référence, la vérifier : MCP PubMed en priorité (`get_article_metadata`), sinon `curl "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id=PMID&retmode=json"`. Le titre et les auteurs doivent correspondre à l'affirmation.
- Le chiffre cité doit figurer dans le résumé (ou dans le texte intégral, à préciser).
- Une référence non vérifiable est supprimée, et l'affirmation est retaguée [?].
- Sources exclues comme preuve : sites de marques, revendeurs, blogs, forums, avis clients.
- Exception : pour la composition (INCI), la concentration déclarée, le prix et les allégations d'un produit, les sites de marques et de revendeurs sont acceptés comme source de fait, jamais comme preuve d'efficacité.

### 3. Contradictions
Signaler explicitement quand un actif est vendu pour un effet alors que des études suggèrent l'inverse (ex. gingembre vendu « anti-chute » alors que le 6-gingérol inhibe la pousse du cheveu en préclinique). Section dédiée : `## Mythes marketing démontés`.

### 4. Statut réglementaire
Pour chaque actif/produit : statut en France/UE (cosmétique, médicament sur ordonnance, non autorisé…), ANSM si pertinent, statut AMA/WADA pour les substances concernées. Un fait réglementaire cite une source officielle (BDPM, ANSM, CosIng, liste AMA de l'année) avec sa date de consultation ; il ne porte pas de tag de preuve.

### 5. Sécurité
Toujours documenter : effets secondaires connus, interactions, incompatibilités entre actifs (ex. GHK-Cu avec vitamine C pure ou acides AHA/BHA), contre-indications, populations à risque.

### 6. Avis consommateurs
Indicateur secondaire seulement (tolérance, texture, odeur). Jamais comme preuve d'efficacité.

### 7. Injectables et substances non autorisées
Documenter : mécanisme proposé, état réel des preuves (animal vs humain), risques connus et inconnus, statut légal, risques du marché gris (sous-dosage, mauvaise molécule, contamination, endotoxines). Ne pas rédiger de protocole de dosage, de reconstitution ou d'auto-injection, ni de fiche produit. À la place : ce qu'un médecin pourrait évaluer, et les alternatives autorisées avec de meilleures preuves.

### 8. Honnêteté
Si les données manquent, l'écrire. Ne jamais combler un vide par une extrapolation présentée comme un fait.

## Arborescence

Le dépôt est la base de connaissances d'une future application de suivi et d'optimisation (finalité et étapes : [architecture.md](architecture.md)). Un seul axe dans les dossiers, le **type** ; tout le reste (cible, famille, statut) est dans le frontmatter.

```text
/
├── CLAUDE.md, README.md (tableau de bord « ce qui marche »), methodologie.md, architecture.md
├── fiches/
│   ├── conditions/        # états, maladies, objectifs de santé
│   ├── biomarqueurs/      # ce qui se mesure (sang, test fonctionnel, imagerie…)
│   ├── actifs/            # leviers : médicaments, compléments, peptides, aliments, comportements
│   ├── produits/          # produits commerciaux (jamais d'injectable non autorisé)
│   ├── protocoles/
│   └── actes/
├── vues/
│   ├── index.md, cibles/, familles/   # GÉNÉRÉS par graphe.py (hook de pré-commit) : ne pas éditer
│   └── themes/            # pages éditoriales : regroupements, Top 3, fiches transversales
├── donnees/vocabulaire.json  # valeurs permises du frontmatter (types, cibles, familles, mesures, statuts)
├── donnees/marqueurs.json    # identifiants stables des marqueurs, unité usuelle, conversions (lu par verifier.py et l'app)
├── _templates/            # fiche-<type>.md
├── .claude/skills/        # nouvelle-fiche, relecture
└── scripts/
    ├── verifier.py        # liens, frontmatter, vocabulaire, pied de page, Sources, arborescence ; --dette, --pmid
    ├── verifier_sources.py # PMID croisés Europe PMC / OpenAlex (rétractations, DOI)
    ├── deplacer.py        # renommer une fiche en réécrivant tous les liens
    └── graphe.py          # vues/ + graphe/ (non versionné) ; --fiche, --cible, --pmid, --suggestions, --tags
```

`verifier.py` refuse un `.md` hors de `fiches/<type>/`, `vues/` ou `_templates/`, un type qui ne correspond pas au dossier, et un identifiant (nom de fichier) en double.

## Carte du dépôt (graphe)
`python3 scripts/graphe.py` génère les vues, `graphe/graphe.json` (par fiche : frontmatter, liens entrants et sortants, PMID) et `graphe/graphe.html` (carte interactive). Le graphe ne contient que les liens, le frontmatter et les PMID écrits dans les fiches : aucune relation déduite.
- Avant d'explorer le dépôt à la main : `--fiche <nom>` donne les voisins d'une fiche, `--pmid <n>` les fiches et les lignes qui citent une étude.
- Quand une conclusion change : mettre à jour les fiches listées en liens entrants, et les autres fiches qui citent le même PMID.
- `--suggestions` : fiches qui partagent ≥ 3 PMID sans lien entre elles (liens croisés probablement manquants). `--tags` : même PMID tagué sans lettre commune d'une fiche à l'autre (à examiner, pas forcément une erreur).

## Cibles et familles
- `cibles:` (obligatoire) : les systèmes du corps que la fiche sert ; la première est la principale. Valeurs et définitions : `donnees/vocabulaire.json` (`cheveux`, `peau`, `cerveau`, `sante-mentale`, `muscle-os`, `coeur-metabolisme`, `hormones-sexualite`, `sens-bouche`, `prevention`, `longevite`). Mettre **toutes** les cibles où la fiche a un effet documenté, favorable ou défavorable : c'est la base de la vue holistique (`vues/cibles/<cible>.md` affiche, pour chaque fiche, les autres systèmes touchés).
- `famille:` (actifs et produits) : `medicament`, `complement`, `peptide`, `cosmetique`, `alimentation`, `comportement`, `dispositif`. Un cas mixte (ginkgo complément et médicament) prend la famille de l'usage principal ; le détail va dans `statut_fr` et le corps.
- Ajouter une valeur : d'abord dans `donnees/vocabulaire.json`, puis dans les fiches.

## Où ranger une fiche
- Dossier = type : `fiches/<type>s/<nom>.md`. Le nom de fichier est l'identifiant, unique dans tout `fiches/` (minuscules, tirets, sans accents : `alopecie-androgenetique.md`).
- Une molécule ou un levier = une seule fiche, avec une section par indication et toutes ses cibles. Avant de créer : `ls fiches/*/ | grep <mot>` et `grep -ril "<nom>" fiches`.
- Une fiche nouvelle apparaît seule dans les vues générées ; l'ajouter aussi au(x) thème(s) éditorial(aux) pertinent(s) de `vues/themes/` (sinon elle risque d'être orpheline : aucun lien entrant).
- Exception assumée : l'alimentation a une fiche par système (`alimentation-cerveau.md`, `alimentation-peau.md`…) plus la synthèse `alimentation.md`, qui renvoie à chacune.
- Renommer une fiche : `python3 scripts/deplacer.py ancien.md nouveau.md` (réécrit tous les liens).

## Frontmatter YAML (toutes les fiches)

```yaml
---
titre: "GHK-Cu"
type: actif            # condition | biomarqueur | actif | produit | protocole | acte
famille: peptide       # actifs et produits : medicament | complement | peptide | cosmetique | alimentation | comportement | dispositif
cibles: [peau]         # une ou plusieurs (voir « Cibles ») ; la première est la principale
preuve_globale: C      # meilleur niveau de preuve disponible : A | B | C | D | M | ?
statut_fr: cosmetique  # cosmetique | complement_alimentaire | aliment | medicament_sans_ordonnance | medicament_ordonnance | hors_amm | dispositif_medical | acte_medical | non_autorise | non_applicable | mixte (détail dans le corps)
derniere_maj: 2026-10-03
sources_verifiees: true   # true | partielle | false (définitions dans methodologie.md)
---
```

Biomarqueurs : `marqueurs: [id, …]` (identifiants de `donnees/marqueurs.json`, `[]` si aucun marqueur chiffré). Chaque marqueur a une fiche principale (`fiche` dans marqueurs.json) qui le liste ; une autre fiche peut le lister aussi. Ajouter un marqueur : d’abord dans `marqueurs.json` (unité usuelle, conversions), puis dans la fiche.

Produits : ajouter `actif_principal`, `concentration`, `prix_mois_eur`, `prix_date`. Actes : ajouter `cout_eur`, `prix_date`. Biomarqueurs : ajouter `mesure` (sang | urine | fonctionnel | imagerie | genetique | mixte) et, si un seul marqueur, `unite`.

## Templates
Sections obligatoires, dans l'ordre : `_templates/fiche-<type>.md` (condition, biomarqueur, actif, produit, acte, protocole). Les templates font foi ; ne pas les recopier ici.

## Top 3 (thèmes éditoriaux)
Critères, dans cet ordre : 1) preuve de l'actif principal, 2) concentration efficace, 3) prix, 4) tolérance. Justifier chaque classement en une ligne.

## Avant tout commit
- `python3 scripts/verifier.py` : 0 erreur.
- Un hook git (`.githooks/pre-commit`) refuse le commit s'il y a une erreur. Après un clone : `git config core.hooksPath .githooks`.
- Message de commit : `Thème : ce qui change` (ex. `Longévité : relecture télomères`, `Structure : …` pour l'organisation du dépôt).
- Terminer par un récapitulatif : affirmations taguées [?] et points à approfondir.

## Pied de page de chaque fiche (dernière ligne, exacte)

Fiche éducative à usage personnel. Pas un avis médical. Consulter un médecin ou un dermatologue avant tout traitement.
