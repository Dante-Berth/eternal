CLAUDE.md — Repository Santé, Peptides & Anti-âge
Contexte

Repository personnel de fiches Markdown sur la santé, les peptides (topiques, oraux, injectables) et l'anti-âge. Objectif : savoir ce qui marche vraiment, avec quel niveau de preuve, et éviter les pièges marketing. Langue : français. Ton : direct, sceptique, sans filtre.

Règles non négociables
1. Niveau de preuve obligatoire

Chaque affirmation d'efficacité est taguée :

Tag	Signification
[A]	Méta-analyse ou plusieurs essais randomisés contrôlés humains
[B]	Petits essais humains, études ouvertes, séries de cas
[C]	Études animales
[D]	In vitro uniquement
[M]	Marketing / allégation fabricant sans étude
[?]	Aucune donnée trouvée

Une affirmation sans tag est interdite.

2. Vérification des sources (CRITIQUE)
Ne JAMAIS citer un PMID, DOI ou titre d'étude de mémoire.
Avant d'écrire une référence, la vérifier via l'API PubMed : curl "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id=PMID&retmode=json" et contrôler que le titre et les auteurs correspondent à l'affirmation.
Si un MCP PubMed est disponible, l'utiliser en priorité.
Une référence non vérifiable est supprimée, et l'affirmation est retaguée [?].
Sources exclues comme preuve : sites de marques, revendeurs, blogs, forums, avis clients.
3. Contradictions

Signaler explicitement quand un actif est vendu pour un effet alors que des études suggèrent l'inverse (ex. gingembre vendu "anti-chute" alors que le 6-gingérol inhibe la pousse du cheveu en préclinique). Section dédiée : ## Mythes marketing démontés.

4. Statut réglementaire

Pour chaque actif/produit : statut en France/UE (cosmétique, médicament sur ordonnance, non autorisé), ANSM si pertinent, et statut AMA/WADA pour les substances concernées.

5. Sécurité

Toujours documenter : effets secondaires connus, interactions, incompatibilités entre actifs (ex. GHK-Cu avec vitamine C pure ou acides AHA/BHA), contre-indications, populations à risque.

6. Avis consommateurs

Utilisables seulement comme indicateur secondaire (tolérance, texture, odeur). Jamais comme preuve d'efficacité.

7. Injectables et substances non autorisées

Documenter : mécanisme proposé, état réel des preuves (préciser animal vs humain), risques connus et inconnus, statut légal, risques liés à la qualité des produits du marché gris (sous-dosage, mauvaise molécule, contamination, endotoxines). Ne pas rédiger de protocole de dosage, de reconstitution ou d'auto-injection. À la place : ce qu'un médecin pourrait évaluer, et les alternatives autorisées avec de meilleures preuves.

8. Honnêteté

Si les données manquent, l'écrire. Ne jamais combler un vide par une extrapolation présentée comme un fait.

Arborescence
/
├── CLAUDE.md
├── README.md                 # index général + liens vers toutes les fiches
├── methodologie.md           # explication de l'échelle de preuves
├── cheveux/
│   ├── _index.md
│   ├── conditions/           # alopecie-androgenetique.md, effluvium-telogene.md…
│   ├── actifs/               # minoxidil.md, ketoconazole.md, ghk-cu.md…
│   ├── produits/             # kerastase-genesis-bain-de-force.md…
│   └── protocoles/           # protocole-debutant.md, protocole-avance.md…
├── peau/                     # même structure
├── peptides/
│   ├── topiques/
│   ├── oraux/
│   └── injectables/
├── longevite/
└── _templates/               # fiche-condition.md, fiche-actif.md, fiche-produit.md

Noms de fichiers : minuscules, tirets, sans accents (alopecie-androgenetique.md).

Frontmatter YAML (toutes les fiches)
yaml
---
titre: "GHK-Cu"
type: actif            # condition | actif | produit | protocole
categorie: cheveux
preuve_globale: C      # meilleur niveau de preuve disponible
statut_fr: cosmetique
derniere_maj: 2026-10-03
sources_verifiees: true
---
Templates
Fiche condition (ex. alopécie androgénétique)
# [Condition]
## TL;DR (5 lignes max)
## Mécanismes
## Traitements classés par niveau de preuve
| Actif | Mécanisme | Preuve | Statut FR | Coût/mois |
## Protocoles : débutant / intermédiaire / avancé
## Erreurs fréquentes
## Mythes marketing démontés
## Ce que peu de gens savent (sourcé uniquement)
## Quand consulter
## Sources
Fiche actif (ex. GHK-Cu)
# [Actif]
## TL;DR
## Mécanisme
## Preuves par indication (cheveux, peau, cicatrisation…) avec tags
## Concentrations étudiées vs concentrations vendues
## Formes disponibles (topique, oral, injectable) et statut de chacune
## Sécurité, interactions, incompatibilités
## Produits notables (liens vers /produits)
## Sources
Fiche produit (ex. Kérastase Genesis Bain de Force)
# [Produit]
## Verdict en une phrase
## Composition : actifs clés + concentration si connue + preuve de chaque actif
## Ce que dit la marque vs ce que disent les études
## Mode d'application
## Rapport preuve/prix + alternative moins chère à preuve équivalente ou supérieure
## Retours utilisateurs (tolérance/texture uniquement)
## Sources
Top 3

Critères, dans cet ordre : 1) preuve de l'actif principal, 2) concentration efficace, 3) prix, 4) tolérance. Justifier chaque classement en une ligne.

Workflow pour chaque nouvelle fiche
Lire methodologie.md et le template correspondant.
Rechercher les études (PubMed d'abord, puis web pour statut réglementaire et produits).
Vérifier chaque référence (règle 2).
Rédiger la fiche avec le frontmatter.
Mettre à jour les liens croisés (actif ↔ produit ↔ condition ↔ protocole).
Mettre à jour README.md et le _index.md de la catégorie.
Terminer par un récapitulatif : affirmations taguées [?] et points à approfondir.
Pied de page de chaque fiche

Fiche éducative à usage personnel. Pas un avis médical. Consulter un médecin ou un dermatologue avant tout traitement.