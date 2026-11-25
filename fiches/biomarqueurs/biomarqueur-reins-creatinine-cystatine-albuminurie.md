---
titre: "Biomarqueur : fonction rénale (créatinine, cystatine C, eGFR, albuminurie)"
type: biomarqueur
cibles: [coeur-metabolisme, prevention, longevite]
mesure: mixte
marqueurs: [egfr, rac, creatinine, cystatine-c]
unite: ""                # plusieurs marqueurs (mL/min/1,73 m², mg/g, µmol/L, mg/L)
preuve_globale: A
statut_fr: acte_medical
derniere_maj: 2026-11-25
sources_verifiees: partielle
---
# Biomarqueur : fonction rénale (créatinine, cystatine C, eGFR, albuminurie)

Fiche « examen ». Le rein est un marqueur de risque cardiovasculaire et de mortalité, pas seulement un organe à surveiller. Prévention : [maladie rénale chronique](../conditions/prevention-maladie-renale-chronique.md). Voisines : [tension artérielle](../conditions/tension-arterielle.md), [glycémie et prédiabète](../conditions/glycemie-et-prediabete.md), [HbA1c](biomarqueur-hba1c.md), [CRP](biomarqueur-crp-hscrp.md).

## TL;DR
- **Deux mesures indépendantes, à demander ensemble : eGFR (filtration) et albuminurie (RAC, rapport albumine/créatinine urinaire).** Dans 14 cohortes de population générale (105 872 sujets avec RAC), la mortalité est stable entre eGFR 75 et 105 puis monte : HR toutes causes 1,18 à eGFR 60, 1,57 à 45, 3,14 à 15 (vs eGFR 95) ; la RAC est liée à la mortalité de façon log-linéaire sans seuil, et eGFR et RAC se multiplient sans interaction [A, méta-analyse de cohortes] (PMID 20483451).
- **L'albuminurie prédit mieux le risque cardiovasculaire que l'eGFR** : ajoutée aux facteurs classiques (637 315 sujets, 24 cohortes), la RAC améliore le C-statistic de 0,0139 pour la mortalité cardiovasculaire contre 0,0065 pour l'eGFR ; 0,0196 contre 0,0109 pour l'insuffisance cardiaque [A, méta-analyse de données individuelles ; gains absolus faibles] (PMID 26028594).
- **Créatinine seule = eGFR imprécis.** La créatinine dépend de la masse musculaire (voir pièges). Ajouter la cystatine C améliore précision et exactitude : 8,5 % des estimations s'écartent de plus de 30 % du GFR mesuré avec l'équation combinée contre 12,8 % (créatinine) et 14,1 % (cystatine C) [B, développement/validation d'équations] (PMID 22762315).
- **Reclassement par cystatine C = meilleur pronostic.** Cystatine C vs créatinine : NRI 0,23 pour la mort toutes causes ; eGFR < 60 chez 13,7 % vs 9,7 % de la population générale [A, méta-analyse de 16 études] (PMID 24004120).
- **Aucun complément ni traitement n'a ici de preuve pour « améliorer sa fonction rénale » chez un sujet sain** : recherche PubMed faite le 2026-11-11 (exercice, compléments, régime), seuls des essais chez des patients atteints de maladie rénale chronique ont été trouvés (voir « Que faire d'un résultat anormal ») ; chez le sujet sain [?].

## Ce que mesure chaque test
| Test | Ce qu'il reflète | Limite principale | Source |
|---|---|---|---|
| Créatinine sérique → eGFR | Filtration glomérulaire estimée (équation CKD-EPI 2021 sans variable « race ») | Dépend de la masse musculaire, de la viande cuite et de la créatine ingérée (voir ci-dessous) | PMID 34554658 |
| Cystatine C → eGFR | Filtration, moins dépendante du muscle | Influencée par d'autres facteurs (inflammation, obésité, tabac, thyroïde) : Après ajustement sur le GFR mesuré (3 418 patients, cross-sectionnel), la cystatine C est 9,2 % plus basse chez la femme, 4,3 % plus basse par tranche de 20 ans, 8,5 % plus haute avec un diabète, et plus haute avec CRP et leucocytes élevés [B, transversale] (PMID 19119287). Obésité, tabac, thyroïde : non retrouvés dans le résumé [?] | PMID 22762315, PMID 19119287 |
| RAC urinaire (albumine/créatinine) | Atteinte de la barrière glomérulaire ; risque CV | Hausse transitoire possible lors d'infection urinaire, fièvre, insuffisance cardiaque, effort intense < 24 h, règles, AINS, alimentation riche en protéines ; conserver la même technique d'une année à l'autre (HAS, avis 2023.0034, consulté le 2026-11-11). Variabilité intra-individuelle chiffrée de la RAC : la méta-analyse de variation biologique (PMID 39515634) n'a trouvé aucune étude éligible pour l'albumine et la RAC [?] | PMID 20483451 |

Équation 2021 : l'équation créatinine sans « race » sous-estime le GFR mesuré chez les Noirs (médiane -3,6 mL/min/1,73 m²) et le surestime chez les non-Noirs (+3,9) ; l'équation créatinine-cystatine C sans race est plus exacte et réduit l'écart entre groupes [B, développement/validation] (PMID 34554658).

## Valeurs, unités et seuils (avec la source de chaque seuil)
Conversions : créatinine 1 mg/dL = 88,4 µmol/L (unité française usuelle : µmol/L) ; RAC 1 mg/g = 0,113 mg/mmol, soit 30 mg/g ≈ 3 mg/mmol (KDIGO 2024, tableau de conversion). Cystatine C : mg/L. eGFR : mL/min/1,73 m².

Seuils diagnostiques (recommandation officielle, sans tag de preuve). La maladie rénale chronique est définie par des anomalies de structure ou de fonction rénale présentes depuis au moins 3 mois ; une valeur isolée ne suffit pas (KDIGO 2024, nomenclature et Practice Point 1.1.3.2). Un eGFR < 60 ou une RAC ≥ 30 mg/g sont les marqueurs de l'atteinte rénale (KDIGO 2024, tableau 3).

| Marqueur | Unité | Borne | Signification | Population | Source |
|---|---|---|---|---|---|
| eGFR | mL/min/1,73 m² | ≥ 90 | G1 : normal ou élevé (maladie rénale seulement si autre marqueur d'atteinte) | Adulte | KDIGO 2024, consulté le 2026-11-01 |
| eGFR | mL/min/1,73 m² | 60–89 | G2 : légèrement diminué (idem) | Adulte | KDIGO 2024, consulté le 2026-11-01 |
| eGFR | mL/min/1,73 m² | 45–59 | G3a : légèrement à modérément diminué | Adulte | KDIGO 2024, consulté le 2026-11-01 |
| eGFR | mL/min/1,73 m² | 30–44 | G3b : modérément à sévèrement diminué | Adulte | KDIGO 2024, consulté le 2026-11-01 |
| eGFR | mL/min/1,73 m² | 15–29 | G4 : sévèrement diminué | Adulte | KDIGO 2024, consulté le 2026-11-01 |
| eGFR | mL/min/1,73 m² | < 15 | G5 : insuffisance rénale (défaillance) | Adulte | KDIGO 2024, consulté le 2026-11-01 |
| RAC urinaire | mg/g | < 30 | A1 : normale à légèrement augmentée (< 3 mg/mmol ; excrétion < 30 mg/24 h) | Adulte | KDIGO 2024, consulté le 2026-11-01 |
| RAC urinaire | mg/g | 30–300 | A2 : modérément augmentée (3–30 mg/mmol ; 30–300 mg/24 h) | Adulte | KDIGO 2024, consulté le 2026-11-01 |
| RAC urinaire | mg/g | > 300 | A3 : sévèrement augmentée (> 30 mg/mmol ; > 300 mg/24 h) | Adulte | KDIGO 2024, consulté le 2026-11-01 |
| Créatinine sérique | µmol/L | non retrouvé [?] | Intervalle de référence par sexe : les sites grand public consultés donnent des bornes discordantes (p. ex. femme 45–90 à 60–107, homme 60–110 à 80–115) ; une étude de référence existe : CHMS-CALIPER, environ 12 000 Canadiens de 3 à 79 ans, intervalles par âge et par sexe (PMID 26044506, *Clin Chem* 2015) ; les valeurs chiffrées ne sont pas dans le résumé et restent à relire en texte intégral. Utiliser l'intervalle imprimé sur le compte rendu du laboratoire | Femme / homme | non retrouvé [?] |
| Cystatine C | mg/L | non retrouvé [?] | Intervalle de référence : dépend du réactif et du laboratoire, non sourcé ici | Adulte | non retrouvé [?] |

Seuils pronostiques issus d'études (tag + PMID) : mortalité stable entre eGFR 75 et 105, HR 1,18 à eGFR 60 (vs eGFR 95), puis en hausse ; RAC liée à la mortalité sans seuil [A, méta-analyse de cohortes] (PMID 20483451). Fréquence de suivi par stade : KDIGO 2024, figure 13 (non détaillée ici ; figure graphique non extraite le 2026-11-11) [?].

Équation CKD-EPI 2021 (créatinine, sans variable race), créatinine Scr en mg/dL : eGFR = 142 × min(Scr/κ, 1)^α × max(Scr/κ, 1)^−1,200 × 0,9938^âge × 1,012 (si femme) ; κ = 0,7 (femme) ou 0,9 (homme) ; α = −0,241 (femme) ou −0,302 (homme). Les constantes sont tirées du tableau 2 du texte intégral (PMC8822996), relu le 2026-11-01 [B, développement/validation] (PMID 34554658). Une même créatinine donne donc un eGFR différent selon le sexe. L'équation combinée créatinine-cystatine C 2021 (intercept 135, âge 0,9961, femme 0,963) sert à affiner l'estimation ; KDIGO 2024 la recommande si la cystatine C est disponible (Recommandation 1.1.2.1, grade 1B) et quand l'eGFR créatinine est moins exact et que le GFR conditionne une décision (Recommandation 1.2.2.1, 1C). KDIGO 2024 déconseille d'utiliser la race dans le calcul (Practice Point 1.2.4.2).

## Ce que dit la preuve
| Question | Résultat | Preuve |
|---|---|---|
| eGFR bas + RAC élevée → mortalité | Voir TL;DR, gradient dose-réponse | [A, cohortes] (PMID 20483451) |
| eGFR (créat.), eGFR (créat.+cyst. C), RAC → 10 événements (insuffisance rénale terminale, mortalité, CV, hospitalisation…) | Chaque marqueur associé à plus de risque, y compris aux stades les plus légers ; ex. avec RAC < 10 mg/g, eGFR 45-59 vs 90-104 : HR hospitalisation 1,3 (161 vs 79 événements/1000 pers.-an) | [A, méta-analyse de données individuelles, 27,5 M de sujets pour la créatinine, 0,72 M pour créat.+cyst. C] (PMID 37787795) |
| Valeur ajoutée à la prédiction CV | RAC > eGFR, gains modestes | [A] (PMID 26028594) |
| Cystatine C ajoutée à la créatinine | Meilleur reclassement du risque de décès et d'IRT | [A] (PMID 24004120) |

Lecture : association pronostique (observationnelle), pas démonstration qu'agir sur le marqueur réduit le risque. Le lien entre baisse de l'albuminurie par un traitement et bénéfice clinique est testé au niveau des essais : sur 41 comparaisons randomisées (29 979 participants, 71 % diabétiques), chaque baisse de 30 % de l'albuminurie par le traitement va avec un hazard ratio moyen de 0,73 (-27 %) pour le critère rénal composite, avec un IC bayésien large (5 à 45 %) et un R² médian de 0,47 ; l'association est plus nette si l'albuminurie initiale dépasse 30 mg/g [A, méta-analyse d'ECR, surrogate imparfait ; patients avec maladie rénale surtout] (PMID 30635226). Chez le sujet sans maladie rénale : [?].

## Qui, quand, comment
- Recommandation de référence : KDIGO 2024 sur l'évaluation et la prise en charge de la maladie rénale chronique (PMID 38490803, pas de résumé sur PubMed ; seuils et recommandations cystatine C relus dans le texte intégral, voir plus haut ; fréquence de suivi par stade non extraite [?]).
- France (HAS, avis n° 2023.0034/AC/SEAP du 27 septembre 2023, consulté le 2026-11-11) : dépistage ciblé annuel de la maladie rénale chronique chez l'adulte présentant un facteur de risque (diabète, hypertension traitée ou non, maladie cardiovasculaire athéromateuse, insuffisance cardiaque, obésité IMC > 30, maladies auto-immunes ou de système, affections urologiques, antécédents familiaux, néphropathie aiguë antérieure, traitements néphrotoxiques dont AINS, produits de contraste iodés, toxiques professionnels plomb/cadmium/mercure), par créatininémie (méthode enzymatique, DFG par CKD-EPI) et RAC sur urine prélevée à toute heure, de préférence le matin. Chez l'adulte sans facteur de risque, aucun dépistage annuel n'est recommandé dans ce texte ; périodicité hors facteur de risque : non retrouvée [?].
- Valeur ajoutée à la prédiction CV : diabète et hypertension sont les populations où l'eGFR et la RAC améliorent le plus la prédiction (PMID 26028594).

## Pièges d'interprétation
- **Muscle et créatine** : un sportif musclé ou un utilisateur de créatine peut avoir une créatinine plus haute donc un eGFR « bas » sans maladie rénale. Mesurer la cystatine C est l'arbitrage logique ; l'effet de la créatine sur la créatinine est traité dans la [fiche créatine](../actifs/creatine.md). Méta-analyse d'ECR (19 essais) : la créatine augmente la créatinine sérique de 0,13 mg/dL (IC 95 % 0,07 à 0,18), sans différence significative sur l'urée (-0,60 mg/dL) ni sur l'eGFR (-5,20 mL/min/1,73 m², IC -15,00 à 4,60, 8 essais) ; durée supérieure à 1 an non étudiée [A, ECR courts] (PMID 42035842). Une créatinine plus haute sous créatine ne prouve donc pas une baisse du GFR ; l'arbitrage reste la cystatine C.
- **Sarcopénie, grand âge, régime pauvre en viande** : créatinine basse donc eGFR surestimé. Chez 425 patients âgés hospitalisés pour fracture (âge moyen 84 ans), la créatinine baisse après l'opération et l'eGFR créatinine < 60 passe de 29-30 % à 17 %, alors que les équations incluant la cystatine C classent la moitié à trois quarts de l'échantillon sous 60 à tous les temps [B, cohorte prospective] (PMID 32718879). Effet d'un régime végétarien : non retrouvé [?].
- **Repas de viande cuite** : chez 32 sujets, la créatinine (Jaffé) passe de 80,5 à 101,0 µmol/L 1-2 h après un repas de viande cuite et l'eGFR de 84,0 à 59,5 mL/min/1,73 m² ; la cystatine C n'est généralement pas influencée par le repas [B, petit essai croisé] (PMID 17270090). Chez 80 sujets avec diabète et maladie rénale, 6 patients sur 16 en stade G3a ont été classés G3b ; l'effet disparaît après 12 h de jeûne [B, essai croisé] (PMID 24062331).
- **Une seule valeur ne fait pas le diagnostic** : durée d'au moins 3 mois dans la définition de la maladie rénale chronique (KDIGO 2024, voir « Valeurs, unités et seuils »).
- **NfL** (marqueur de dégâts neuronaux) : la randomisation mendélienne suggère qu'une fonction rénale plus basse augmente le NfL sanguin ; à lire avec l'eGFR en main : [biomarqueurs plasmatiques d'Alzheimer](biomarqueurs-alzheimer-ptau217-nfl.md) [B, GWAS + randomisation mendélienne] (PMID 39251807).

## Que faire d'un résultat anormal
- Pas de protocole ici : confirmation, recherche de cause (diabète, hypertension, médicaments, obstruction) et traitement relèvent du médecin / néphrologue.
- Leviers du risque global : tension, glycémie, lipides ([ApoB](biomarqueur-apob.md)), poids, tabac, activité ([exercice](../actifs/exercice-physique.md)). Effet propre sur l'eGFR : chez des patients en maladie rénale stade 3-4, l'entraînement aérobie (11 ECR, 362 participants, 35 semaines en moyenne) améliore l'eGFR de +2,16 mL/min/1,73 m² (IC 95 % 0,18 à 4,13) [A, petits essais, effet modeste] (PMID 30204785) ; chez le sujet sans maladie rénale, effet sur l'eGFR ou la RAC non retrouvé [?].
- Médicaments néphrotoxiques : la HAS cite les AINS (et chimiothérapie, produits de contraste iodés) parmi les facteurs de risque justifiant le dépistage annuel (avis 2023.0034). Compléments néphrotoxiques : analyse de pharmacovigilance FAERS (2004-2021) : 231 couples événement rénal-produit naturel signalés, mais seulement 3 signaux significatifs sur 15 cas : gingembre (11 cas, ROR 6,21 ; IC 95 % 3,85–10), fragon petit houx (butcher's broom, 2 cas, ROR 7,99) et valériane (2 cas, ROR 2,03) ; les auteurs précisent qu'une association causale ne peut pas être établie [B, signal de pharmacovigilance, causalité non démontrée] (PMID 42274044). Pas de liste fiable de compléments néphrotoxiques chez le sujet sain retrouvée ; en cas d'eGFR bas ou d'albuminurie, informer le médecin de tout complément pris [?].

## Statut réglementaire (France/UE)
Examens de biologie médicale prescrits. Créatininémie (acte 0592), albuminurie (1133) et créatininurie (0627, associées l'une à l'autre) : avis favorable de la HAS, service attendu suffisant, ASA de niveau II, pour le dépistage ciblé annuel de la MRC chez l'adulte à risque (avis n° 2023.0034/AC/SEAP du 27 septembre 2023, consulté le 2026-11-11). Cystatine C : aucun texte HAS ni cotation NABM retrouvés (recherche web du 2026-11-11, le seul avis d'agence trouvé est québécois, INESSS 2018) ; conditions de remboursement en France [?].

## Erreurs fréquentes
- Se fier à la créatinine seule chez un sportif, un sujet très âgé ou très mince.
- Doser l'eGFR sans RAC : on perd le meilleur prédicteur CV des deux (PMID 26028594).
- Interpréter un eGFR de 85-95 comme « rein moyen » : le risque est plat entre 75 et 105 (PMID 20483451).
- Penser que la RAC « normale-haute » est sans risque : pas de seuil dans la relation avec la mortalité (PMID 20483451).

## Mythes marketing démontés
- **« Détox rénale », « cure de reins » par compléments** : aucune donnée retrouvée (PubMed, 2026-11-11) [?] ; la fonction rénale est un marqueur de risque, pas une cible de cure grand public.
- **« Mon eGFR est bas donc j'ai une maladie rénale »** (sportif / créatine) : peut être un artefact créatinine ; la cystatine C est l'examen qui tranche (PMID 22762315).

## Ce que peu de gens savent (sourcé uniquement)
- L'eGFR combinant créatinine et cystatine C n'a été étudiée que sur 20 cohortes (720 736 sujets) contre 114 cohortes (27,5 M) pour la créatinine seule (PMID 37787795) : la preuve pronostique de la cystatine C est plus mince.
- Le retrait de la variable « race » a un coût : l'équation créatinine seule sous-estime le GFR chez les Noirs (PMID 34554658).

## Quand consulter
eGFR < 60, RAC ≥ 10 mg/g (limite à partir de laquelle le risque monte dans PMID 20483451), ou baisse rapide : avis médical. Seuils d'action officiels : le dépistage ciblé annuel et les classes A1/A2/A3 de la HAS (avis 2023.0034) recoupent les seuils KDIGO ci-dessus ; conduite à tenir par stade : médecin.

## Sources
- PMID 20483451 — Matsushita K et al., eGFR and albuminuria with all-cause and cardiovascular mortality in general population cohorts. *Lancet* 2010. doi:10.1016/S0140-6736(10)60674-5
- PMID 26028594 — Matsushita K et al., eGFR and albuminuria for prediction of cardiovascular outcomes (IPD meta-analysis). *Lancet Diabetes Endocrinol* 2015. doi:10.1016/S2213-8587(15)00040-6
- PMID 37787795 — CKD Prognosis Consortium, eGFR, albuminuria and adverse outcomes: IPD meta-analysis. *JAMA* 2023. doi:10.1001/jama.2023.17002
- PMID 26044506 — Adeli K et al., Biochemical marker reference values across pediatric, adult, and geriatric ages (CHMS-CALIPER). *Clin Chem* 2015. doi:10.1373/clinchem.2015.240515
- PMID 24004120 — Shlipak MG et al., Cystatin C versus creatinine in determining risk based on kidney function. *N Engl J Med* 2013. doi:10.1056/NEJMoa1214234
- PMID 22762315 — Inker LA et al., Estimating GFR from serum creatinine and cystatin C. *N Engl J Med* 2012. doi:10.1056/NEJMoa1114248
- PMID 34554658 — Inker LA et al., New creatinine- and cystatin C-based equations to estimate GFR without race. *N Engl J Med* 2021. doi:10.1056/NEJMoa2102953
- KDIGO 2024 CKD Guideline, texte intégral, *Kidney Int* 2024;105(4S):S117-S314 (kdigo.org, consulté le 2026-11-01), même document que PMID 38490803 ci-dessous.
- PMID 19119287 — Stevens LA et al., Factors other than glomerular filtration rate affect serum cystatin C levels. *Kidney Int* 2009. doi:10.1038/ki.2008.638
- PMID 39515634 — Aslan B et al., Systematic review and meta-analysis of biological variation data of urine albumin, ACR and other markers in urine. *Clin Chim Acta* 2024. doi:10.1016/j.cca.2024.120032
- PMID 30635226 — Heerspink HJL et al., Change in albuminuria as a surrogate endpoint for progression of kidney disease: meta-analysis of treatment effects in RCTs. *Lancet Diabetes Endocrinol* 2020. doi:10.1016/S2213-8587(18)30314-0
- PMID 42035842 — Tsiaras A et al., Effect of creatine supplementation on kidney function: systematic review and meta-analysis of RCTs. *J Ren Nutr* 2026. doi:10.1053/j.jrn.2026.04.010
- PMID 30204785 — Vanden Wyngaert K et al., Effects of aerobic exercise on eGFR, blood pressure and VO2peak in CKD stages 3-4: systematic review and meta-analysis. *PLoS One* 2019. doi:10.1371/journal.pone.0203662
- PMID 17270090 — Preiss DJ et al., The influence of a cooked-meat meal on estimated glomerular filtration rate. *Ann Clin Biochem* 2007. doi:10.1258/000456307779595995
- PMID 24062331 — Nair S et al., Effect of a cooked meat meal on serum creatinine and eGFR in diabetes-related kidney disease. *Diabetes Care* 2014. doi:10.2337/dc13-1770
- PMID 32718879 — Iacomelli I et al., Low creatinine potentially overestimates GFR in older fracture patients. *Eur J Intern Med* 2021. doi:10.1016/j.ejim.2020.06.016
- HAS, avis n° 2023.0034/AC/SEAP du 27 septembre 2023 relatif au dépistage ciblé annuel de la MRC chez l'adulte (has-sante.fr, consulté le 2026-11-11).
- PMID 38490803 — KDIGO 2024 Clinical Practice Guideline for CKD. *Kidney Int* 2024 (résumé non disponible). doi:10.1016/j.kint.2023.10.018
- PMID 39251807 — Ahmad S et al., GWAS meta-analysis of blood NfL. *Commun Biol* 2024. doi:10.1038/s42003-024-06804-3
- PMID 42274044 — Lukan CJ et al., Pharmacovigilance disproportionality analysis of nephrotoxicity and natural products (FAERS). *J Integr Complement Med* 2026. doi:10.1177/27683605261456017 (résumé relu)

Fiche éducative à usage personnel. Pas un avis médical. Consulter un médecin ou un dermatologue avant tout traitement.
