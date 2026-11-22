# Méthodologie — échelle de preuves

| Tag | Signification |
|---|---|
| [A] | Méta-analyse ou plusieurs essais randomisés contrôlés humains |
| [B] | Petits essais humains, études ouvertes, séries de cas |
| [C] | Études animales |
| [D] | In vitro uniquement |
| [M] | Marketing / allégation fabricant sans étude |
| [?] | Aucune donnée trouvée |

## Règles
- Toute affirmation d'efficacité porte un tag. Sans tag = interdit.
- Références vérifiées via PubMed (MCP ou eutils) avant écriture ; sinon suppression et retag [?].
- Sources exclues comme preuve : marques, revendeurs, blogs, forums, avis clients.
- Un tag [A] ne dit pas que l'effet est grand : une méta-analyse peut agréger des essais hétérogènes, courts ou à fort risque de biais. Le signaler dans la fiche.
- Les classements SUCRA des méta-analyses en réseau sont des probabilités de rang, pas des effets mesurés.

## Écrire un tag
- Une seule lettre de l'échelle, éventuellement suivie d'un qualificatif après une virgule : `[A, faible certitude]`, `[A, contradictoire]`, `[B, ECR unique n=903]`.
- Pas de tag composite (`[A/B]`, `[A→B]`, `[C-anat.]`) : si une affirmation mélange plusieurs niveaux, la découper, ou prendre le niveau le plus bas.
- Un seul grand essai randomisé bien conduit : `[B, ECR unique n=…]`. La lettre reste B, car l'échelle demande plusieurs essais pour A ; le qualificatif signale la robustesse.
- Les faits réglementaires (statut FR/UE, AMM, liste AMA) ne portent pas de tag : ils citent une source officielle et leur date de consultation.

## Vérifier une référence
- PubMed d'abord (MCP en priorité, sinon eutils) : le titre, les auteurs **et le chiffre cité** doivent correspondre au résumé. Un chiffre tiré du texte intégral le précise.
- `sources_verifiees` dans le frontmatter :
  - `true` : toutes les références relues contre leur résumé, et aucun fait réglementaire ou de sécurité laissé « non vérifié » ;
  - `partielle` : tout le reste ;
  - `false` : références non contrôlées.
- `python3 scripts/verifier.py` avant chaque commit ; `--dette` liste les fiches à compléter, `--pmid` interroge PubMed.
- Statut réglementaire en France sans passer par le site de la BDPM (pages dynamiques, résultats vides pour un robot) : les fichiers plats sont téléchargeables, par exemple `https://base-donnees-publique.medicaments.gouv.fr/download/file/CIS_bdpm.txt` (aussi `CIS_COMPO_bdpm.txt`, `CIS_CPD_bdpm.txt` pour les conditions de prescription et `CIS_CIP_bdpm.txt` pour le taux de remboursement et le prix). Séparateur tabulation, encodage ISO-8859-1 pour `CIS_COMPO`. Chercher la substance **avec ses accents** (« fébuxostat », pas « febuxostat »). Ces fichiers donnent l'existence, la liste de prescription et le remboursement d'une spécialité, **pas ses indications** : ne pas conclure sur l'indication. Une absence est un fait daté (« aucune spécialité de X, fichiers téléchargés le AAAA-MM-JJ »). Une recherche par sous-chaîne peut ramener des substances voisines (« sirolimus » trouve aussi le temsirolimus).
- `python3 scripts/verifier_sources.py` (réseau) : contrôle croisé des PMID via Europe PMC et OpenAlex (PMID introuvable, article rétracté ou retiré, DOI discordant, texte intégral libre ; `--texte` liste les PMCID). À lancer avant un gros commit de références ; ne prouve pas que le chiffre cité figure dans l'article.

## Ordre de recherche
1. Les preuves de référence d'abord : revues Cochrane, plus grosses méta-analyses, essais pivots (ceux qui ont servi aux AMM), recommandations (HAS, SFD, EADV, ISSN…).
2. Les publications récentes ensuite, pour mettre à jour.
3. PubMed trié par pertinence, avec des filtres de type (`Meta-Analysis[pt]`, `Randomized Controlled Trial[pt]`). Trier par date fait remonter des revues récentes de qualité variable et fait manquer les essais fondateurs.

## Sources acceptées
| Usage | Accepté | Exclu |
|---|---|---|
| Efficacité, sécurité | PubMed (essais, méta-analyses, revues), recommandations officielles | marques, revendeurs, blogs, forums, avis clients |
| Statut réglementaire | BDPM (base-donnees-publique.medicaments.gouv.fr), ANSM, CosIng (UE), catalogue Novel Food (UE), DGCCRF, ANSES, liste des interdictions AMA de l'année | tout le reste |
| Composition, concentration, prix, allégations d'un produit | site de la marque, pharmacies, revendeurs | jamais comme preuve d'efficacité |
| Tolérance, texture, odeur | avis consommateurs, comme indicateur secondaire | jamais pour l'efficacité |

Un fait réglementaire ou un prix porte sa date : « (BDPM, consulté le 2026-10-03) ».

## Prix par mois
Prix ÷ nombre de mois d'utilisation selon la posologie de l'étiquette. Relever au moins 2 vendeurs français, noter la fourchette et la date. Pour un acte : coût par séance, nombre de séances, durée de l'effet, avec la source.

## Fiche terminée
- Toutes les sections du template sont remplies, ou marquées [?] avec ce qui a été cherché.
- Statut FR/UE (et AMA si pertinent) sourcé et daté.
- Sécurité sourcée : effets indésirables, contre-indications, grossesse, interactions.
- Toutes les références relues contre leur résumé : `sources_verifiees: true`.
- Liens croisés à jour (actif ↔ produit ↔ condition ↔ protocole), fiche liée depuis au moins un thème de `vues/themes/`, et `scripts/verifier.py` sans erreur.

Fiche éducative à usage personnel. Pas un avis médical. Consulter un médecin ou un dermatologue avant tout traitement.
