---
titre: "Biomarqueur : fréquence cardiaque de repos et variabilité (HRV)"
type: biomarqueur
cibles: [coeur-metabolisme, longevite, prevention]
mesure: fonctionnel
marqueurs: [fc-repos, sdnn, rmssd]
unite: ""
preuve_globale: B
statut_fr: acte_medical
derniere_maj: 2026-11-25
sources_verifiees: partielle
---
# Biomarqueur : fréquence cardiaque de repos et variabilité de la fréquence cardiaque (HRV)

Fiche « mesure ». Elle porte sur deux chiffres que les montres affichent en continu. La fréquence de repos a des associations pronostiques solides en population ; la HRV n'a, dans les sources lues, aucune plage de référence ni aucun seuil pour l'adulte sain. Le seuil de risque trouvé concerne les patients après infarctus.

## TL;DR
- Chaque tranche de 10 battements/min de fréquence de repos en plus est associée à +17 % de mortalité toutes causes (RR 1,17, IC 1,14–1,19) et +15 % de maladie cardiovasculaire (RR 1,15) [B, méta-analyse de 87 études de cohortes, forte hétérogénéité] (PMID 28552551). Association, pas essai. Chez le coronarien stable, une revue narrative conclut que l'effet d'une baisse pharmacologique de la fréquence (bêtabloquant hors insuffisance cardiaque ou post-infarctus, ivabradine) sur la survie est « faible au mieux », bien qu'une fréquence physiologiquement basse soit associée à une meilleure survie (PMID 30676481) [B, revue narrative, patients coronariens]. Chez le sujet sain, aucun essai de ce type n'est cité (je n'en cite aucun).
- Par catégories : au-dessus de 80 battements/min, maladie coronaire RR 1,30 et maladies non cardiovasculaires RR 1,57, contre moins de 60 [B, méta-analyse de 45 cohortes] (PMID 27551034).
- HRV : pas de valeur de référence adulte sain fiable dans les sources lues. La revue de 44 études (21 438 sujets) trouve de grandes variations entre individus et des méthodes disparates, et appelle à de nouvelles données de population [B, revue systématique] (PMID 20663071).
- Le seul seuil pronostique retrouvé vient de patients : après infarctus, un SDNN de 24 h < 50 ms contre > 100 ms multiplie par 5,3 le risque de décès [B, cohorte n=808] (PMID 3812275). Ne s'applique pas à une montre ni à un sujet sain.
- Les capteurs optiques (montres) mesurent la fréquence correctement au repos mais la HRV moins bien, surtout si l'on bouge (PMID 39905563).

## Ce que mesure l'examen
- **Fréquence cardiaque de repos (FCR)** : nombre de battements par minute au repos (pouls ou ECG). Unité : battements/min (bpm). FC (bpm) = 60 000 / intervalle RR (ms).
- **HRV** : variation d'un battement à l'autre de l'intervalle RR. Indices usuels : SDNN (écart-type de tous les intervalles, en ms), RMSSD (variation entre battements successifs, en ms). La norme de mesure est le rapport d'un groupe de travail de l'ESC et de la société nord-américaine de rythmologie (Circulation 1996, PMID 8598068), dont le résumé PubMed est vide : définitions non relues ici [?].
- **Mesure** : ECG, Holter, ceinture thoracique, montre ou bague à capteur optique (photopléthysmographie). Les valeurs de HRV dépendent de la durée d'enregistrement, de la posture, du filtrage des battements ectopiques (PMID 20663071).
- Voir pour le rythme irrégulier et les montres : [dépistage de la fibrillation atriale par montre](../conditions/depistage-fibrillation-atriale-montres-connectees.md).

## Valeurs, unités et seuils (avec la source de chaque seuil)
Conversion : FC (bpm) = 60 000 / RR (ms) ; 1 s = 1 000 ms. Aucune référence de laboratoire ou recommandation officielle (HAS, ESC, OMS) de plage « normale » de FCR ou de HRV n'a été retrouvée dans les sources lues : ligne marquée [?]. Les lignes pronostiques viennent d'études (tag + PMID) et ne sont pas des seuils diagnostiques.

| Marqueur | Unité | Borne | Signification | Population | Source |
|---|---|---|---|---|---|
| FC de repos | bpm | plage « normale » officielle | non retrouvée dans les sources lues | adulte | [?] |
| FC de repos | bpm | < 60 | catégorie de référence des méta-analyses | adultes, population générale et patients | [B, méta-analyse de cohortes] (PMID 27551034) |
| FC de repos | bpm | 60–70 | maladie coronaire RR 0,99 (0,93–1,04), non significatif ; maladies non cardiovasculaires RR 1,17 (0,94–1,46), non significatif ; vs < 60 | adultes | [B] (PMID 27551034) |
| FC de repos | bpm | 70–80 | coronaire RR 1,08 (1,01–1,16) ; maladies non cardiovasculaires RR 1,31 (1,12–1,54) | adultes | [B] (PMID 27551034) |
| FC de repos | bpm | > 80 | coronaire RR 1,30 (1,19–1,43) ; non cardiovasculaire RR 1,57 (1,39–1,77) ; mortalité cardiovasculaire RR 1,49 (1,24–1,79) (autre méta-analyse de 20 études) | adultes | [B] (PMID 27551034, 26629022) |
| FC de repos | bpm | +10 | mortalité toutes causes RR 1,17 (1,14–1,19) ; cardiovasculaire RR 1,15 (1,11–1,18) ; cancer total RR 1,14 (1,06–1,23) ; relation en J pour la fibrillation atriale (pas d'excès) | adultes | [B, 87 études] (PMID 28552551) |
| SDNN sur 24 h (Holter) | ms | < 50 | mortalité × 5,3 vs > 100 ms (suivi moyen 31 mois) | patients 11 ± 3 jours après un infarctus | [B, cohorte n=808] (PMID 3812275) |
| SDNN sur 24 h (Holter) | ms | > 100 | groupe de référence | patients après infarctus | [B] (PMID 3812275) |
| HRV (SDNN, RMSSD) | ms | valeurs de référence adulte sain | pas de norme unique : SDNN moyen 27 ms chez 417 jeunes hommes japonais (PMID 22738348) contre 48 ± 35 ms chez 840 adultes jeunes nigérians de 15 à 40 ans (PMID 39340793) ; norme de population indienne (n=249, 2026) établie mais différente des valeurs internationales (PMID 42389362) ; pas de plage officielle retrouvée | adulte sain, populations non européennes | [B, études transversales] (PMID 22738348, 39340793, 42389362) ; synthèse de référence : [B] (PMID 20663071) |
| HRV, patients avec maladie cardiovasculaire | rapport | HRV basse vs haute | décès toutes causes HR 2,27 (1,72–3,00) ; événements cardiovasculaires HR 1,41 (1,16–1,72) ; 28 cohortes, 3 094 sujets | patients cardiovasculaires, suivi ≥ 1 an | [B, méta-analyse de cohortes] (PMID 31558032) |

## Ce que dit la preuve (valeur prédictive, utilité clinique)
| Question | Résultat | Preuve |
|---|---|---|
| FCR et mortalité toutes causes | RR 1,17 par +10 bpm ; 48 études ; hétérogénéité I² 94 % | [B, méta-analyse] (PMID 28552551) |
| FCR et maladie coronaire | RR 1,12 (1,09–1,14) par +10 bpm (45 études) ; relation linéaire ; stroke RR 1,05 (1,01–1,08) ; mort subite RR 1,12 (1,02–1,24), sans association dans les populations générales seules | [B, méta-analyse] (PMID 27551034) |
| FCR et mortalité cardiovasculaire | plus haut vs plus bas niveau RR 1,69 (1,42–2,00), I² 87,5 % | [B, méta-analyse de 20 études] (PMID 26629022) |
| FCR et cancer | positive : résultat de revue systématique sur 12 études en méta-analyse | [B] (PMID 33806038) |
| FCR et insuffisance cardiaque à fraction d'éjection préservée | +10 bpm : décès toutes causes HR 1,04 (1,02–1,06), pas d'association en fibrillation atriale | [B, méta-analyse de 6 études] (PMID 29069045) |
| HRV et pronostic après infarctus | SDNN 24 h < 50 ms vs > 100 ms : risque de décès × 5,3, indépendant de la fraction d'éjection | [B, cohorte n=808] (PMID 3812275) |
| HRV et pronostic dans les maladies cardiovasculaires | HR 2,27 de décès pour la HRV la plus basse | [B, méta-analyse de 28 cohortes] (PMID 31558032) |
| HRV chez le sujet sain, utilité de suivi individuel | reproductibilité jour à jour modérée : coefficient intraclasse ≈ 0,5 à 0,6 pour la plupart des indices, chez de jeunes hommes japonais (PMID 22738348) ; suivi quotidien de 14 jours par ceinture Polar H10 (41 adultes) : RMSSD plus haut associé à un meilleur sommeil, moins de fatigue et moins de stress, effets modestes (PMID 40732543) ; pas d'étude de suivi d'une montre retrouvée [?] | [B, transversale ; B, observationnelle n=41] |

Limites : tous ces résultats viennent de cohortes. La FCR reflète le tonus autonome, la condition physique, la forme physique (voir [VO2max](vo2max-et-aptitude-cardio-respiratoire.md)), l'état inflammatoire et la maladie sous-jacente : le sens de la causalité n'est pas établi.

## Ce qui fait varier le résultat (leviers, médicaments, compléments, conditions de prélèvement)
- **Entraînement d'endurance** : chaque 30 minutes par semaine d'exercice aérobie baisse la FCR de 1,08 bpm (IC −1,46 à −0,71) chez des hypertendus, 23 essais [A, certitude faible] (PMID 37872373). Voir [exercice physique](../actifs/exercice-physique.md), [zone 2 et endurance](../actifs/zone-2-et-endurance.md), [HIIT et VO2max](../actifs/hiit-et-zone-5-vo2max.md). Effet sur la HRV : méta-analyse de 16 essais randomisés (623 adultes sains), l'entraînement augmente le SDNN (SMD 0,58 ; IC 0,16–1,00), le RMSSD (SMD 0,84 ; 0,36–1,31) et la puissance HF (SMD 0,89 ; 0,27–1,51) vs témoins, avec peu d'essais et un effet modulé par le sexe, l'âge et le type d'exercice [A, peu d'essais] (PMID 39015867). Chez l'enfant prépubère, 2 essais seulement, sans effet démontré (PMID 24722980) [A, 2 essais, n=57].
- **Caféine** : pas de méta-analyse trouvée sur la caféine seule et la FCR au repos [?] (recherche PubMed du 2026-11-11, « caffeine resting heart rate meta-analysis randomized » : seule la méta-analyse sur boissons énergisantes est sortie ; voir [fiche caféine](../actifs/cafeine.md)). Pour la récupération de la HRV après effort : revue systématique d'essais randomisés chez des adultes actifs, la caféine (100-400 mg) n'a pas modifié la récupération vagale après exercice [A, revue systématique de RCT] (PMID 35272883). Boissons énergisantes (caféine + autres ingrédients) : méta-analyse de 17 essais randomisés chez l'adulte sain, après une prise aiguë, la FC de repos ne varie pas de façon significative (PMID 37695306) [A, effet aigu ; certitude non notée pour la FC]. Revue de 43 études prospectives : FC de repos en hausse dans 71 % des études, significative dans 38 % seulement (PMID 33631440) [B].
- **Hyperthyroïdie** : méta-analyse de 22 études (10 811 sujets dont 1 002 hyperthyroïdiens non traités) : HRV plus basse (SDNN, RMSSD, pNN50, puissance totale, HF) et rapport LF/HF plus élevé ; effets environ deux fois plus grands en hyperthyroïdie franche qu'en subclinique ; hormones thyroïdiennes plus hautes et TSH plus basse associées à des intervalles RR plus courts [A, méta-analyse d'études observationnelles] (PMID 35329294). Une HRV basse et une FCR haute persistantes sans cause évidente peuvent justifier un avis médical et un dosage de TSH (déduction, non testée comme stratégie de dépistage). Médicaments (bêtabloquants, stimulants, thyroxine), anémie, fièvre, fibrillation atriale : non recherchés [?]. Voir [thyroïde](biomarqueur-thyroide-tsh-t4-anti-tpo.md).
- **Conditions de mesure** : l'effet de la posture, du moment de la journée, du sommeil et du stress n'a pas été quantifié dans les sources lues [?]. Alcool : une revue de 2011 note que la HRV est plus sensible que la FC de repos à une consommation aiguë, sans mécanisme ni ampleur établis [B, revue narrative] (PMID 21332532). La revue de Nunan cite comme sources de valeurs disparates le traitement des données RR (reconnaissance et édition des battements) (PMID 20663071). Comparer toujours sur la même condition (réveil, couché, même appareil).
- **Capteur** : la FC d'un poignet est proche de l'ECG : écart moyen −1,80 bpm (Apple Watch 3) et −3,47 bpm (Fitbit Charge 2) sur 24 h, un seul sujet [B, étude à sujet unique] (PMID 30855232). La HRV d'un capteur optique est moins fidèle, y compris sur du matériel de recherche, dès que l'on bouge (PMID 39905563) [B, 40 sujets, 4 appareils]. Pendant le sommeil, une montre au poignet (Samsung Gear Sport) corrèle de façon significative avec un ECG pour la FC, la HRV temporelle, le LF et le HF, et de façon modérée pour le LF/HF : étude de validation technique, pas un suivi d'effet clinique [B, étude de validation] (PMID 36480505).

## Que faire d'un résultat anormal
- Aucune conduite officielle sur un chiffre de montre n'a été retrouvée [?].
- FC de repos durablement élevée sans cause évidente (fièvre, café, anxiété, manque de sommeil) ou changement net de ses valeurs habituelles : en parler à un médecin ; bilan à discuter selon contexte (ECG, thyroïde, hémogramme : voir [thyroïde](biomarqueur-thyroide-tsh-t4-anti-tpo.md), [bilans biologiques](../conditions/bilans-biologiques.md)).
- Palpitations, malaise, douleur thoracique, essoufflement : consulter (pas un chiffre à interpréter seul).
- HRV basse sur une montre : ne justifie ni test ni traitement en l'état des données lues ; ne pas utiliser le seuil post-infarctus.

## Qui, quand, comment (fréquence, remboursement)
- FCR : pouls ou tensiomètre (la HAS demande de relever la FC pendant la mesure de la tension, fiche mémo 2016, voir [biomarqueur tension artérielle](biomarqueur-tension-arterielle.md)).
- HRV médicale : analyse d'un Holter ou d'un ECG de longue durée par un cardiologue. Le Holter ECG est l'acte CCAM DEQP005, tarif conventionnel 77,01 € (annexe 24 de la convention médicale, évolution 2024-2026, ameli.fr, PDF lu, consulté le 2026-11-11) ; conditions de remboursement et indications : non relevées dans cette annexe [?].
- Pour un suivi personnel : même heure, même posture, même appareil, plusieurs jours de suite ; la tendance sur quelques semaines compte plus qu'une valeur.

## Statut réglementaire (France/UE)
- Mesure par ECG ou Holter : acte médical, inscrit à la CCAM (Holter ECG : DEQP005, 77,01 €, ameli.fr, annexe 24 de la convention médicale 2024-2026, consulté le 2026-11-11).
- **Précision des montres** : photopléthysmographie de poignet vs ECG haute résolution sur 30 min au repos (Garmin vivoactive 4 ; 104 infarctus, 129 AVC ischémiques, 30 témoins) : concordance excellente pour la FC moyenne (ρc 0,9998), SDANN (0,96) et la puissance VLF (0,96), seulement modérée pour le RMSSD (0,66) et le DFA α1 (0,59) : les indices de variabilité à court terme, ceux que les applications de « récupération » utilisent, sont les moins fiables [B, n=263, patients cardiaques, un seul modèle] (PMID 37265873). Méta-analyse sur l'Apple Watch (56 études) : FC biais moyen −0,12 bpm, limites d'accord −11,1 à +10,8 bpm, donc correcte en moyenne mais avec une erreur individuelle de ±11 bpm ; dépense énergétique hors tolérance [A] (PMID 40199339). Aucune étude trouvée sur la précision du RMSSD de montre chez le sujet sain au repos nocturne [?].
- Montres, bagues, ceintures : produits grand public, bien-être ou dispositif médical selon la revendication ; certaines fonctions (ECG, détection de fibrillation) peuvent être des dispositifs médicaux. Statut des marques non consulté [?].
- Aucune recommandation officielle (HAS, ESC) sur la HRV d'une montre retrouvée [?].

## Erreurs fréquentes
- Comparer la HRV de deux appareils ou de deux marques : les algorithmes et les indices (SDNN, RMSSD) diffèrent ; la littérature relève une hétérogénéité des méthodes (PMID 20663071).
- Interpréter la HRV mesurée en mouvement ou pendant l'effort avec une montre optique : l'accord avec l'ECG se dégrade (PMID 39905563).
- Appliquer à un sujet sain le seuil de 50 ms de SDNN validé après infarctus (PMID 3812275).
- Faire de la FC de repos un score de longévité individuel : les méta-analyses sont hétérogènes (I² jusqu'à 94 %) et observationnelles (PMID 28552551).
- Se comparer à des « moyennes par âge » sans source : les valeurs de référence varient selon la population et la méthode (PMID 22738348, 39340793, 42389362).

## Mythes marketing démontés
- « Votre score de récupération (HRV) dit si vous êtes prêt à vous entraîner » : piloter l'entraînement d'endurance sur la HRV, comparé à un plan fixe, améliore les indices vagaux de la HRV (SMD 0,50 ; IC 0,09–0,91) mais pas la FC de repos (SMD 0,04), et seulement d'une marge petite et non significative la VO2max (SMD 0,20 ; −0,07 à 0,47) et la performance (SMD 0,20 ; −0,09 à 0,48) [A, petits essais, effet faible ou nul] (PMID 34639599) ; 8 études (198 sujets) : effet moyen sur des paramètres sous-maximaux (g 0,296 ; IC 0,031–0,562), non significatif sur la performance et la VO2peak [A, 8 études] (PMID 34489178). Aucun essai sur les blessures retrouvé [?] ; la valeur du capteur dépend de l'appareil et du mouvement (PMID 39905563).
- « Une HRV haute est toujours saine » : après infarctus, un SDNN bas est un facteur de risque, mais cela ne se transpose pas à une HRV haute mesurée par montre ; aucune preuve retrouvée chez le sujet sain [?].
- « La fréquence de repos de 50 bpm, c'est la meilleure » : les catégories de risque comparent à < 60 bpm ; un seuil de bénéfice n'est pas défini [?].
- « La montre vous donne une HRV comme un ECG » : voir plus haut (PMID 39905563).

## Ce que peu de gens savent (sourcé uniquement)
- Dans la méta-analyse de 87 études, la relation entre FCR et fibrillation atriale est en J : pas d'excès de risque avec une FCR plus élevée (RR 0,97, IC 0,92–1,02) [B] (PMID 28552551).
- La FCR n'est pas associée à la mort subite quand l'analyse se limite aux populations générales (association présente en incluant les patients hypertendus ou diabétiques) [B] (PMID 27551034).
- Les valeurs de HRV de la littérature récente sont plus basses que celles du rapport de 1996 [B] (PMID 20663071).
- En fibrillation atriale, la FC n'est pas associée au pronostic dans l'insuffisance cardiaque à FE préservée [B] (PMID 29069045).

## Quand consulter
- Palpitations, syncope, essoufflement, douleur thoracique.
- FCR > 100 bpm au repos persistante ou changement net par rapport à ses valeurs : demander un avis (seuil de 100 bpm cité couramment mais source officielle non retrouvée [?]).
- Montre signalant un rythme irrégulier : voir [fibrillation atriale et montres](../conditions/depistage-fibrillation-atriale-montres-connectees.md).

## Sources
- PMID 35272883, Porto AA et al., Nutr Metab Cardiovasc Dis 2022 (revue systématique de RCT, caféine et récupération de la HRV ; titre et auteurs vérifiés sur PubMed le 2026-11-20).
- PMID 36480505, Samsung Gear Sport, PLoS One 2022 (validation de la HRV pendant le sommeil ; vérifié sur PubMed le 2026-11-20).
- PMID 30676481, Tanna, Messerli, Bangalore, J Hypertens 2019, doi:10.1097/HJH.0000000000002041 (résumé relu).
- Ameli, annexe 24 de la convention médicale, tarifs CCAM 2024-2026 (PDF lu, ligne DEQP005, consulté le 2026-11-11).
- PMID 28552551, Aune et al., Nutr Metab Cardiovasc Dis 2017, doi:10.1016/j.numecd.2017.04.004 (résumé relu).
- PMID 27551034, Zhang et al., CMAJ 2016, doi:10.1503/cmaj.160050 (résumé relu).
- PMID 26629022, Li et al., Int J Clin Exp Med 2015 (résumé relu).
- PMID 33806038, RHR et mortalité par cancer, J Clin Med 2021, doi:10.3390/jcm10071354 (résumé relu).
- PMID 29069045, HFpEF, Medicine 2017, doi:10.1097/MD.0000000000008431 (résumé relu).
- PMID 3812275, Kleiger et al., Am J Cardiol 1987 (résumé relu).
- PMID 31558032, Fang et al., Biol Res Nurs 2020 (résumé relu).
- PMID 20663071, Nunan et al., Pacing Clin Electrophysiol 2010 (résumé relu).
- PMID 8598068, Task Force ESC/NASPE, Circulation 1996 (titre et revue vérifiés ; résumé PubMed vide, définitions non relues).
- PMID 37695306, Gualberto et al., Nutr Rev 2024 (résumé relu ; boissons énergisantes, pas la caféine seule).
- PMID 33631440, Lasheras et al., J Electrocardiol 2021 (résumé relu ; 43 études, p-values agrégées et non un effet agrégé).
- PMID 37872373, Jabbarzadeh Ganjeh et al., Hypertens Res 2024 (résumé relu).
- PMID 30855232, Nelson et al., JMIR Mhealth Uhealth 2019 (résumé relu ; étude à un seul sujet, premier auteur = participant).
- PMID 39015867, Amekran et al., Cureus 2024 (résumé relu ; 16 essais, 623 adultes sains).
- PMID 24722980, da Silva et al., Pediatr Exerc Sci 2014 (résumé relu ; 2 essais seulement).
- PMID 34639599, Manresa-Rocamora et al., Int J Environ Res Public Health 2021, doi:10.3390/ijerph181910299 (résumé relu).
- PMID 34489178, Düking et al., J Sci Med Sport 2021, doi:10.1016/j.jsams.2021.04.012 (résumé relu).
- PMID 39905563, Sinichi et al., Psychophysiology 2025 (résumé relu).
- Fiches liées : [Tension artérielle (marqueur)](biomarqueur-tension-arterielle.md), [VO2max](vo2max-et-aptitude-cardio-respiratoire.md), [Exercice physique](../actifs/exercice-physique.md), [Caféine](../actifs/cafeine.md).
- PMID 21332532, Romanowicz et al., Alcohol Clin Exp Res 2011, doi:10.1111/j.1530-0277.2011.01442.x
- PMID 35329294, Brusseau V et al., Int J Environ Res Public Health 2022, doi:10.3390/ijerph19063606 (résumé relu).
- PMID 37265873, Theurl F et al., Eur Heart J Digit Health 2023, doi:10.1093/ehjdh/ztad022 (résumé relu).
- PMID 40199339, Choe JP, Kang M, Physiol Meas 2025, doi:10.1088/1361-6579/adca82 (résumé relu).
- PMID 22738348, Kobayashi H et al., J Physiol Anthropol 2012, doi:10.1186/1880-6805-31-9 (résumé relu ; SDNN moyen 27,17 ms, reproductibilité ICC).
- PMID 39340793, Adamu DB et al., West Afr J Med 2024 (résumé relu ; n=840, 15 à 40 ans).
- PMID 42389362, Singhal A et al., Ann Neurosci 2026, doi:10.1177/09727531261454450 (résumé relu).
- PMID 40732543, Hannon J et al., Sensors 2025, doi:10.3390/s25144415 (résumé relu ; ceinture Polar H10, pas une montre).

Fiche éducative à usage personnel. Pas un avis médical. Consulter un médecin ou un dermatologue avant tout traitement.
