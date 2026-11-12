---
titre: "Biomarqueur : NFS et anémie (hémoglobine, VGM, leucocytes, plaquettes)"
type: biomarqueur
cibles: [prevention, longevite]
mesure: sang
marqueurs: [hemoglobine, vgm, neutrophiles, plaquettes, leucocytes]
unite: ""
preuve_globale: B
statut_fr: acte_medical
derniere_maj: 2026-11-12
sources_verifiees: partielle
---
# Biomarqueur : NFS et anémie (hémoglobine, VGM, leucocytes, plaquettes)

Fiche « examen ». La numération formule sanguine (NFS, ou hémogramme) mesure plusieurs marqueurs d'un seul prélèvement. Cette fiche donne les seuils de l'**hémoglobine** (OMS 2024, par sexe et grossesse) et ce qu'on sait des seuils des **autres lignées** (VGM, leucocytes, plaquettes). L'indice RDW a sa propre fiche : [RDW](biomarqueur-rdw-hemogramme.md). Le ratio neutrophiles/lymphocytes : [NLR](biomarqueurs-inflammation-ratio-neutrophiles-lymphocytes-nlr.md). Causes de carence : [fer et ferritine](../actifs/fer-et-ferritine.md), [fiche examen fer](biomarqueur-fer-ferritine-transferrine.md), [B12 et folates](biomarqueur-vitamine-b12-folates.md).

## TL;DR
- **Seuils OMS 2024 de l'anémie (hémoglobine, g/L)** : < 130 chez l'homme adulte, < 120 chez la femme non enceinte, < 110 au 1er et 3e trimestre de grossesse, < 105 au 2e trimestre. Ces seuils sont des **5e centiles statistiques d'une population saine**, pas des seuils cliniques de symptômes : 5 % des gens sains sont étiquetés « anémiques » par construction (PMID 38910369, PMID 38432242).
- Aucun ajustement de l'hémoglobine pour l'inflammation, l'infection ni l'origine ; ajustement obligatoire pour l'**altitude** (PMID 38910369).
- Le **VGM n'identifie pas la cause à lui seul** : dans une cohorte mexicaine de 270 adultes carencés en B12, la médiane du VGM des carences non liées à une maladie de Biermer était dans la zone normocytaire [B, cohorte rétrospective] (PMID 42184486).
- **Plaquettes > 400 G/L chez ≥ 40 ans** : cancer diagnostiqué dans l'année chez 11,6 % des hommes et 6,2 % des femmes (contre 4,1 % et 2,2 % si plaquettes normales), 18,1 % et 10,1 % si le chiffre élevé est retrouvé deux fois en 6 mois [B, cohorte prospective] (PMID 28533199). Cela justifie un contrôle, pas la panique : plus de 88 % n'ont pas de cancer dans l'année.
- **Neutropénie** adulte : polynucléaires neutrophiles < 1,8 G/L ; < 1,5 G/L sans symptôme est fréquent dans le phénotype Duffy-null, qui n'est pas une maladie (PMID 41226891).
- **Microcytose** : l'étude NHANES de Hou (n = 3 991 femmes de 18 à 49 ans) la définit par un VGM < 80 fL ; parmi les 507 femmes microcytaires, 40,8 % (IC 95 % 35,5–46,2) n'étaient pas carencées en fer (ferritine ≥ 15 ng/mL) [B, étude transversale] (PMID 42591029). Pour les plaquettes et les leucocytes totaux, aucune borne officielle retrouvée : non écrites comme seuils (recherches PubMed et web du 2026-11-12) [?].

## Ce que mesure l'examen
Un automate compte les globules rouges, les leucocytes (avec formule) et les plaquettes, dose l'hémoglobine, et calcule le volume globulaire moyen (VGM). Le VGM est dérivé de l'hématocrite et du nombre de globules rouges (VGM = hématocrite × 10 / globules rouges), d'après une revue des anémies macrocytaires (PMID 29264027). L'examen est fait sur sang veineux ; l'hémoglobine d'un prélèvement capillaire diffère de celle du sang veineux et la norme OMS demande des automates de laboratoire pour le diagnostic (PMID 38910369).

## Valeurs, unités et seuils (avec la source de chaque seuil)
Conversions : 1 g/dL = 10 g/L ; 1 G/L = 10⁹/L = 10³/µL (« 4 000/mm³ » = 4 G/L) ; VGM en fL (femtolitres). Les lignes « OMS 2024 » reprennent le tableau du résumé de Khurana (Indian Pediatr, PMID 38910369), car le PDF de l'OMS n'était pas téléchargeable depuis ce poste le 2026-11-01 ; le tableau y est étiqueté g/dL mais ses valeurs sont en g/L. À recontrôler contre le texte OMS.

| Marqueur | Unité | Borne | Signification | Population | Source |
|---|---|---|---|---|---|
| Hémoglobine | g/L | < 130 | anémie (tout degré) | Homme adulte (15–65 ans) | OMS 2024, via Khurana (PMID 38910369), consulté le 2026-11-01 |
| Hémoglobine | g/L | 110–129 | anémie légère | Homme adulte | idem |
| Hémoglobine | g/L | 80–109 | anémie modérée | Homme adulte | idem |
| Hémoglobine | g/L | < 80 | anémie sévère | Homme adulte | idem |
| Hémoglobine | g/L | < 120 | anémie (tout degré) | Femme adulte non enceinte (15–65 ans) | OMS 2024, via Khurana (PMID 38910369), consulté le 2026-11-01 |
| Hémoglobine | g/L | 110–119 | anémie légère | Femme non enceinte | idem |
| Hémoglobine | g/L | 80–109 | anémie modérée | Femme non enceinte | idem |
| Hémoglobine | g/L | < 80 | anémie sévère | Femme non enceinte | idem |
| Hémoglobine | g/L | < 110 | anémie (tout degré) | Grossesse, 1er trimestre | OMS 2024, via Khurana (PMID 38910369), consulté le 2026-11-01 |
| Hémoglobine | g/L | 100–109 / 70–99 / < 70 | légère / modérée / sévère | Grossesse, 1er trimestre | idem |
| Hémoglobine | g/L | < 105 | anémie (tout degré) | Grossesse, 2e trimestre | idem |
| Hémoglobine | g/L | 95–104 / 70–94 / < 70 | légère / modérée / sévère | Grossesse, 2e trimestre | idem |
| Hémoglobine | g/L | < 110 | anémie (tout degré) | Grossesse, 3e trimestre | idem |
| Hémoglobine | g/L | 100–109 / 70–99 / < 70 | légère / modérée / sévère | Grossesse, 3e trimestre | idem |
| Hémoglobine | g/L | 119,7 (IC 90 % 119,1–120,3) | 5e centile d'une population saine, base statistique du seuil | Femme 18–65 ans non enceinte, n = 3 640 | Braat, Lancet Haematol 2024 (PMID 38432242) |
| Hémoglobine | g/L | 134,9 (IC 90 % 134,2–135,6) | 5e centile d'une population saine | Homme 18–65 ans, n = 2 377 | idem |
| Hémoglobine | g/L | 110,3 (109,5–111,0) ; 105,9 (104,0–107,7) | 5e centiles d'une population saine | Grossesse 1er trimestre (n = 772) ; 2e trimestre (n = 111) | idem ; données insuffisantes au 3e trimestre et au-delà de 65 ans |
| Hémoglobine | g/L | + 4 à + 33 (selon l'altitude) | valeur à ajouter au seuil (ou à retrancher de la mesure) : 500–999 m + 4 ; 1 000–1 499 m + 8 ; 1 500–1 999 m + 11 ; 2 000–2 499 m + 14 ; 2 500–2 999 m + 18 ; 3 000–3 499 m + 21 ; 3 500–3 999 m + 25 ; 4 000–4 499 m + 29 ; 4 500–4 999 m + 33 | Tous | OMS 2024, via Khurana (PMID 38910369) |
| VGM | fL | > 100 | macrocytose (adulte) | Adulte | Nagao, J Gen Fam Med 2017 (PMID 29264027) |
| VGM | fL | < 80 | microcytose (définition de l'étude, pas une recommandation officielle) | Femmes 18–49 ans, NHANES | Hou, Int J Lab Hematol 2026 (PMID 42591029), [B] |
| Polynucléaires neutrophiles | G/L | < 1,8 | neutropénie (adulte) | Adulte | Njue, J Clin Med 2025 (PMID 41226891) |
| Polynucléaires neutrophiles | G/L | 1,0–< 1,8 / 0,5–< 1,0 / < 0,5 | neutropénie légère / modérée / sévère | Adulte | idem |
| Polynucléaires neutrophiles | G/L | < 1,5 sans autre cause | Duffy-null associé (ex-« neutropénie ethnique bénigne »), non pathologique | Surtout Afrique subsaharienne (80–100 %), Arabes (50–70 %) | idem |
| Plaquettes | G/L | > 400 | thrombocytose (définition de l'étude) ; cible de contrôle, pas de diagnostic | ≥ 40 ans | Bailey, Br J Gen Pract 2017 (PMID 28533199), seuil pronostique [B] |
| Plaquettes | G/L | seuil bas (thrombopénie) | non retrouvé (voir TL;DR) | Adulte | — |
| Leucocytes totaux | G/L | bornes usuelles | non retrouvé (voir TL;DR) | Adulte | — |

Les bornes de référence sont celles du laboratoire qui rend le résultat (automates et populations de référence différents) ; en cas d'écart, celles du compte rendu priment pour la décision médicale.

## Ce que dit la preuve (valeur prédictive, utilité clinique)
| Question | Résultat | Preuve |
|---|---|---|
| D'où viennent les seuils d'anémie | 5e centiles de populations saines (1998–2020, 8 pays) ; faute de données reliant l'hémoglobine à des symptômes ou à la morbidité, l'OMS n'a pas pu définir de seuils cliniques | [B, analyse de données de populations] (PMID 38432242, PMID 38910369) |
| Seuils selon l'origine | Pas de preuve que les seuils doivent différer selon l'ascendance ; les variantes génétiques de l'hémoglobine n'ont pas montré de signal propre | [B] (PMID 38432242) |
| Thrombocytose et cancer en médecine générale | Voir TL;DR : 11,6 % (hommes) et 6,2 % (femmes) de cancers en 1 an, surtout poumon et colorectal ; un tiers des cancers poumon/colon avec thrombocytose n'avait aucun autre symptôme évocateur | [B, cohorte prospective de 40 000 patients ≥ 40 ans vs 10 000 témoins] (PMID 28533199) |
| Macrocytose sous médicament | Sous inhibiteurs de CDK4/6 (cancer du sein) : macrocytose chez 45,8 % des patients à un moment du suivi, associée à la survie dans cette série rétrospective de 133 patients | [B, rétrospectif] (PMID 39405594) |
| VGM et carence en B12 | Dans la maladie de Biermer, le VGM est plus haut ; mais dans les carences en B12 d'autres causes, le VGM médian est normocytaire | [B, cohorte rétrospective, n = 270] (PMID 42184486) |
| Supplémenter en fer dans l'anémie | Chez la femme réglée, le fer quotidien réduit l'anémie (RR 0,39) | [A] (PMID 27087396) ; voir [fer et ferritine](../actifs/fer-et-ferritine.md) |

## Ce qui fait varier le résultat (leviers, médicaments, compléments, conditions de prélèvement)
- **Grossesse** : au 2e trimestre, l'expansion du volume plasmatique dépasse celle de la masse globulaire (hémodilution), d'où un seuil plus bas (PMID 38910369).
- **Altitude** : seuils à relever (tableau ci-dessus) ; la mesure est à corriger au-dessus de 500 m (PMID 38910369).
- **Inflammation, infection** : aucun ajustement de l'hémoglobine recommandé ; un fer ou une ferritine « normal » peut cacher une carence (voir la [fiche fer](biomarqueur-fer-ferritine-transferrine.md)).
- **Mode de prélèvement** : capillaire et veineux ne sont pas interchangeables (PMID 38910369).
- **Médicaments** : les inhibiteurs de CDK4/6 augmentent le VGM (PMID 39405594) ; la metformine peut provoquer une carence en B12 donc une macrocytose tardive (voir [B12 et folates](biomarqueur-vitamine-b12-folates.md)). Pour les autres médicaments (chimiothérapies, antiviraux, hydroxyurée…) : seule une revue ancienne de 1980 sur les anomalies mégaloblastiques induites par des médicaments a été retrouvée, non relue (recherche PubMed du 2026-11-12) [?].
- **Sportifs d'endurance** : après un ultra-marathon de 166 km (n = 19–22), la baisse apparente d'hémoglobine vient d'une expansion du volume plasmatique ; la masse d'hémoglobine totale et le volume globulaire sont inchangés [B] (PMID 22672635).
- **Hydratation** : 500 mL d'eau bus 1 h avant le prélèvement modifient statistiquement hémoglobine, leucocytes et plaquettes chez 33 adultes sains, mais seule la variation des lymphocytes dépasse la variation clinique significative [B, étude transversale] (PMID 42487942). Posture et heure de prélèvement : aucune étude trouvée (recherche PubMed du 2026-11-12) [?].
- **Origine** : le phénotype Duffy-null abaisse les neutrophiles sans risque d'infection accru (PMID 41226891) ; il ne modifie pas le seuil d'hémoglobine (PMID 38432242).

## Que faire d'un résultat anormal
- **Anémie** : ne pas supplémenter à l'aveugle ; trouver la cause. Le VGM sert de première orientation, avec ses limites : 40,8 % des femmes microcytaires de la cohorte NHANES n'étaient pas carencées en fer, et les indices de l'hémogramme ont une bonne sensibilité (92,9–97,6 %) mais une spécificité faible (6,7–35,3 %) pour distinguer la carence en fer (PMID 42591029) ; en cas de microcytose avec hypochromie chez une personne d'origine concernée, l'électrophorèse de l'hémoglobine évite des explorations digestives inutiles (recommandation BSG, PMID 21561874). Microcytose : penser carence en fer ([fiche fer](biomarqueur-fer-ferritine-transferrine.md)) ; macrocytose, penser carence en B12/folates, alcool, foie, hypothyroïdie, médicaments ou syndrome myélodysplasique (PMID 29264027) ; normocytose, la B12 reste possible (PMID 42184486).
- **Macrocytose isolée sans anémie** : vérifier B12, folates, alcool, TSH, fonction hépatique (PMID 29264027).
- **Plaquettes > 400 G/L** : contrôle à distance, ferritine (la thrombocytose est un signe classique des réserves en fer très basses, d'après une revue de Brissot [B, revue narrative] (PMID 33844865)), CRP, examen clinique ; si persistant ou si symptômes, avis médical (PMID 28533199 : le risque de cancer monte quand le chiffre est confirmé).
- **Neutropénie** : contrôler à distance, chercher les médicaments et une infection virale ; si < 1,5 G/L chez une personne d'ascendance concernée, sans antécédent d'infection, évoquer le Duffy-null (PMID 41226891).
- Les conduites thérapeutiques (fer, B12) se décident avec un médecin, après la cause.

## Qui, quand, comment (fréquence, remboursement)
- Prélèvement veineux. Aucune recommandation de jeûne trouvée pour la NFS ; une étude chinoise de 71 adultes montre que boire 500 mL d'eau n'a pas d'effet cliniquement notable sauf sur les lymphocytes (PMID 42487942). Dosage prescrit par un médecin ; fréquence « utile » en bilan de santé général : aucune source trouvée (recherche PubMed du 2026-11-12) [?].
- Cotation NABM (acte 1104, hémogramme y compris plaquettes) et remboursement : pas de table ameli ou Légifrance lisible ; seules des reproductions non officielles du JO (cotation B 24 au 1er avril 2021) ont été retrouvées, valeur actuelle non confirmée (recherches web du 2026-11-11 et 2026-11-12) [?].
- La NFS est incluse dans la plupart des bilans biologiques standard ([bilans biologiques](../conditions/bilans-biologiques.md)).

## Statut réglementaire (France/UE)
Acte de biologie médicale (laboratoire de biologie médicale) sur prescription. Cotation et remboursement : voir la section précédente. Seuils OMS : recommandation (WHO, « Guideline on haemoglobin cutoffs to define anaemia in individuals and populations », 5 mars 2024, page de publication consultée le 2026-11-01 ; tableau lu via Khurana).

## Erreurs fréquentes
- Traiter un chiffre à 118 g/L chez une femme en bonne santé comme une maladie : le seuil de 120 est un 5e centile.
- Prendre du fer parce que « l'hémoglobine est limite » sans ferritine : risque de surcharge inutile (voir [fiche fer](biomarqueur-fer-ferritine-transferrine.md)).
- Se fier au VGM pour exclure une carence en B12.
- Comparer des résultats entre deux laboratoires, deux automates ou un capillaire et un veineux.
- Ignorer l'altitude (déménagement en montagne) ou la grossesse (hémodilution) en lisant le chiffre.

## Mythes marketing démontés
- **« Une hémoglobine optimale pour la longévité »** : aucun essai ni cohorte relus ne définissent une hémoglobine « optimale » au-dessus du seuil de normalité (recherches PubMed du 2026-11-12 sans étude pertinente) [?].
- **« Normal au laboratoire = tout va bien »** : une hémoglobine normale n'exclut pas une carence en fer (stade sans anémie) ni en B12 (PMID 42184486).
- **« Booster ses globules rouges avec des compléments »** : sans carence prouvée, aucune donnée relue ; le fer en excès est un risque (voir [fer et ferritine](../actifs/fer-et-ferritine.md)).

## Ce que peu de gens savent (sourcé uniquement)
- L'OMS 2024 a gardé 130 g/L pour les hommes alors que le 5e centile de la population saine analysée est de 134,9 g/L : le seuil officiel est plus bas que le 5e centile mesuré (PMID 38910369, PMID 38432242).
- Le seuil de la grossesse au 2e trimestre (105 g/L) est une nouveauté de 2024 : auparavant un seul seuil de 110 g/L couvrait toute la grossesse (PMID 38910369).
- Le « Duffy-null » concerne 80 à 100 % des personnes d'Afrique subsaharienne : leur neutropénie apparente n'est pas un signe de maladie (PMID 41226891).

## Quand consulter
Hémoglobine < 120 g/L (femme) ou < 130 g/L (homme) confirmée, surtout avec fatigue inhabituelle, essoufflement, palpitations, pâleur, saignement (règles abondantes, selles noires ou sanglantes) ; anémie en grossesse ; plaquettes > 400 G/L confirmées ; neutropénie < 1,0 G/L ou avec fièvre ; macrocytose avec symptômes neurologiques (fourmillements, troubles de l'équilibre).

## Sources
- PMID 38910369 — Khurana R, Kanvinde P, Mudaliar S, Revised WHO Guidelines on Hemoglobin Cutoffs to Define Anemia in Individuals and Populations. *Indian Pediatr* 2024. Résumé relu ; tableaux lus dans le PDF en accès libre. Secondaire : l'original est WHO, Guideline on haemoglobin cutoffs to define anaemia in individuals and populations, 2024 (non téléchargeable le 2026-11-01).
- PMID 38432242 — Braat S et al., Haemoglobin thresholds to define anaemia from age 6 months to 65 years: estimates from international data sources. *Lancet Haematol* 2024. doi:10.1016/S2352-3026(24)00030-9
- PMID 29264027 — Nagao T, Hirokawa M, Diagnosis and treatment of macrocytic anemias in adults. *J Gen Fam Med* 2017. doi:10.1002/jgf2.31
- PMID 41226891 — Njue L et al., Isolated Chronic Neutropenia in Adults: Causes, Diagnostic Work-Up, and Management. *J Clin Med* 2025. doi:10.3390/jcm14217495
- PMID 28533199 — Bailey SE et al., Clinical relevance of thrombocytosis in primary care: a prospective cohort study of cancer incidence. *Br J Gen Pract* 2017. doi:10.3399/bjgp17X691109
- PMID 42184486 — Moreno-Mirón JM et al., Pernicious anemia predominates among Mexican adults with vitamin B12 deficiency. *Rev Invest Clin* 2026. doi:10.1016/j.ric.2026.100041
- PMID 39405594 — Gültürk I et al., Could macrocytosis predict survival in advanced breast cancer patients treated with CDK 4-6 inhibitors? *Breast* 2024. doi:10.1016/j.breast.2024.103820
- PMID 42591029 — Hou J et al., Diagnostic Utility of Complete Blood Count Indices in Ferritin-Defined Microcytosis Among United States Women Aged 18-49 Years. *Int J Lab Hematol* 2026. doi:10.1111/ijlh.70219
- PMID 33844865 — Brissot E et al., Iron and platelets: A subtle, under-recognized relationship. *Am J Hematol* 2021. doi:10.1002/ajh.26189
- PMID 22672635 — Robach P et al., Hemolysis induced by an extreme mountain ultra-marathon is not associated with a decrease in total red blood cell volume. *Scand J Med Sci Sports* 2014. doi:10.1111/j.1600-0838.2012.01481.x
- PMID 42487942 — Zhai ZZ et al., Effect of water intake on routine laboratory test parameters in healthy adults: a cross-sectional study. *Front Med (Lausanne)* 2026. doi:10.3389/fmed.2026.1884690
- PMID 21561874 — Goddard AF et al., Guidelines for the management of iron deficiency anaemia. *Gut* 2011. doi:10.1136/gut.2010.228874
- PMID 27087396 — Low MS et al., Daily iron supplementation for improving anaemia, iron status and health in menstruating women. *Cochrane Database Syst Rev* 2016. doi:10.1002/14651858.CD009747.pub2

Fiche éducative à usage personnel. Pas un avis médical. Consulter un médecin ou un dermatologue avant tout traitement.
