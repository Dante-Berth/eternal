---
titre: "Biomarqueur : foie (ALAT, GGT, FIB-4, élastométrie / Fibroscan)"
type: biomarqueur
cibles: [coeur-metabolisme, prevention, longevite]
mesure: mixte
marqueurs: [alat, asat, ggt, pal, bilirubine, fib4, elastometrie]
unite: ""                # plusieurs marqueurs (UI/L, µmol/L, kPa, FIB-4 sans unité)
preuve_globale: A
statut_fr: acte_medical
derniere_maj: 2026-11-12
sources_verifiees: partielle
---
# Biomarqueur : foie (ALAT, GGT, FIB-4, élastométrie / Fibroscan)

Fiche « examen ». Les transaminases disent s'il y a une agression du foie ; elles ne disent **pas** s'il y a de la fibrose, qui est ce qui fait le pronostic. Maladie correspondante : [stéatose hépatique métabolique (MASLD)](../conditions/steatose-hepatique-metabolique-masld.md). Voisines : [HbA1c](biomarqueur-hba1c.md), [glycémie et prédiabète](../conditions/glycemie-et-prediabete.md), [alcool](../conditions/tabac-et-alcool.md), [cancer du foie](../conditions/cancer-foie-carcinome-hepatocellulaire.md).

## TL;DR
- **FIB-4 = test de première ligne bon marché pour exclure la fibrose avancée**, calculé à partir de l'âge, ASAT, ALAT et plaquettes : âge × ASAT / (plaquettes × √ALAT). Méta-analyse de 36 études, 14 992 patients NAFLD sur biopsie : à son seuil bas, sensibilité 69 %, spécificité 64 %, AUC 0,76 pour la fibrose ≥ F3 [A, méta-analyse, précision moyenne] (PMID 35193993).
- **Chez le diabétique de type 2, le seuil bas est moins fiable** : sensibilité 0,74, spécificité 0,62, VPN 0,82 au seuil bas (1,3-1,67) ; la VPN passe sous 0,90 si la prévalence de fibrose avancée dépasse 30 % [A, méta-analyse de 12 études, n=5 624, hétérogène] (PMID 39048521).
- **FIB-4 et élastométrie (LSM-VCTE) prédisent aussi les événements** : sur 2 518 patients NAFLD sur biopsie (25 études, suivi médian 57 mois, 5,8 % d'événements), l'AUC temporelle à 5 ans est de 0,76 pour la LSM, 0,74 pour le FIB-4, 0,70 pour le NFS et 0,72 pour la fibrose histologique [A, méta-analyse de données individuelles] (PMID 37290471). Des tests simples valent la biopsie pour le pronostic dans cette population.
- **GGT : marqueur de risque cardiovasculaire, pas seulement du foie.** Méta-analyse dose-réponse (23 études, 1 067 922 sujets) : GGT élevée → mortalité CV HR 1,62 (1,47-1,78) ; ALAT → HR 0,87 (0,73-1,07), non significatif [A, méta-analyse d'études de cohorte] (PMID 30614883).
- **ALAT normale ≠ foie sain** : un score de fibrose peut être élevé avec des transaminases normales (le FIB-4 intègre l'ALAT au dénominateur) ; l'AASLD 2023 note que l'ASAT peut être normale en cas de diabète, de NASH et de fibrose avancée, et que l'ALAT « vraiment normale » est de 29–33 UI/L chez l'homme, 19–25 chez la femme (texte intégral PMC10735173, lu le 2026-11-12). Prévalence chiffrée de fibrose avancée à ALAT normale : aucune méta-analyse retrouvée (PubMed, 2026-11-12, « normal ALT advanced fibrosis prevalence NAFLD ») [?].
- Aucun complément « protecteur du foie » n'a de bénéfice histologique reconnu : la silymarine abaisse l'ALAT en méta-analyse de 26 ECR (2 375 patients ; ALAT −12,39, IC −19,69 à −5,08) [A, qualité non évaluée ici] (PMID 38579127), mais l'AASLD 2023 dit qu'elle ne doit pas être utilisée comme traitement de la NASH faute de bénéfice histologique significatif (texte intégral PMC10735173, lu le 2026-11-12).

## Ce que mesure chaque test
| Test | Ce qu'il reflète | Limite principale | Source |
|---|---|---|---|
| ALAT / ASAT | Souffrance des hépatocytes (ALAT plus spécifique du foie) | Pas de fibrose ; seuil « normal » variable selon le labo | PMID 30614883 |
| GGT | Foie / voies biliaires, alcool, médicaments, stress oxydatif | Peu spécifique ; associée à la mortalité CV | PMID 30614883 |
| FIB-4 | Probabilité de fibrose avancée (âge, ASAT, ALAT, plaquettes) | Zone grise entre seuils ; performances moindres au grand âge et chez le diabétique | PMID 35193993, 39048521 |
| Élastométrie (VCTE, Fibroscan) | Rigidité du foie (kPa), reflet de la fibrose | Obésité : échec de mesure ≈ 5 % et résultats non fiables ≈ 15 % avec la sonde M, surtout à cause de l'obésité ; la sonde XL réduit l'échec (1,1 % vs 16 %) [B, étude multicentrique de 276 patients] (PMID 21898479) ; la rigidité monte aussi avec congestion passive, inflammation marquée et maladies infiltratives (AASLD 2023) | PMID 37290471, 21898479 |

Définition du FIB-4 : développé à l'origine pour la fibrose chez des patients VIH/VHC (832 patients, AUC 0,765 pour les stades Ishak 4-6, seuils 1,45 et 3,25) [B, étude de développement, population différente] (PMID 16729309) ; son usage en MASLD est une extension validée par les méta-analyses ci-dessus.

## Valeurs, unités et seuils (avec la source de chaque seuil)
Conversions : enzymes en UI/L (= U/L) ; bilirubine 1 mg/dL = 17,1 µmol/L (1,2 mg/dL ≈ 20 µmol/L) ; Fibroscan en kPa ; plaquettes en G/L (= 10⁹/L) dans le FIB-4. Le « normal » de laboratoire varie selon le réactif, le sexe et l'âge : l'intervalle imprimé sur le compte rendu prime.

Deux familles de seuils, à ne pas mélanger : l'intervalle de référence des laboratoires (large, bâti sur une population générale qui inclut des stéatoses) et la valeur « vraiment normale » des sociétés savantes (plus basse).

| Marqueur | Unité | Borne | Signification | Population | Source |
|---|---|---|---|---|---|
| ALAT | UI/L | 29–33 | ALAT « vraiment normale » : au-dessus, à explorer (limite haute) | Homme | ACG 2016 (PMID 27995906), AASLD 2023 (PMC10735173), consultés le 2026-11-01 |
| ALAT | UI/L | 19–25 | ALAT « vraiment normale » : au-dessus, à explorer (limite haute) | Femme | ACG 2016 (PMID 27995906), AASLD 2023 (PMC10735173), consultés le 2026-11-01 |
| ALAT | UI/L | < 50 (3 laboratoires sur 6), < 46 ou < 41 (1 chacun) | Limite haute de laboratoire | Homme | Conseil scientifique du Luxembourg, 2024-11-13, 6 laboratoires, à titre indicatif ; consulté le 2026-11-01 |
| ALAT | UI/L | < 35 (3 sur 6), < 29 ou < 33 (1 chacun) | Limite haute de laboratoire | Femme | Idem |
| ASAT | UI/L | < 50 (3 laboratoires sur 6), < 33 ou < 40 | Limite haute de laboratoire | Homme | Idem |
| ASAT | UI/L | < 35 (3 sur 6), < 27 ou < 32 | Limite haute de laboratoire | Femme | Idem |
| ALAT | × limite haute du laboratoire | < 2 / 2–5 / 5–15 / > 15 | Perturbation limite / très modérée / modérée / sévère | Adulte | Conseil scientifique du Luxembourg 2024 (reprend DynaMed 2019, non relu) |
| GGT | UI/L | < 60 (3 laboratoires), < 45–71 selon labo | Limite haute de laboratoire | Homme | Conseil scientifique du Luxembourg 2024, à titre indicatif |
| GGT | UI/L | < 40 (3 laboratoires), < 36–42 selon labo | Limite haute de laboratoire | Femme | Idem |
| Phosphatases alcalines | UI/L | 40–129 (5 laboratoires sur 6), 40–150 (1) | Intervalle de laboratoire | Homme | Idem |
| Phosphatases alcalines | UI/L | 35–104 (5 laboratoires sur 6), 40–150 (1) | Intervalle de laboratoire | Femme | Idem |
| Bilirubine totale | mg/dL | < 1,2 (4 laboratoires sur 6), < 24 µmol/L (1) | Limite haute de laboratoire | Adulte | Idem |
| FIB-4 | sans unité | < 1,3 | Faible risque de fibrose avancée : suivi en soins primaires, réévaluation périodique | Adulte < 65 ans | AASLD 2023 (PMC10735173), figure 2 et tableau 5, consulté le 2026-11-01 |
| FIB-4 | sans unité | 1,3–2,67 | Risque intermédiaire : examen secondaire (élastométrie ou test sanguin spécialisé) | Adulte < 65 ans | Idem |
| FIB-4 | sans unité | > 2,67 | Risque élevé : orientation hépatologue envisagée | Adulte < 65 ans | Idem (le texte dit « > 2,67 », le tableau 5 « ≥ 2,67 ») |
| FIB-4 | sans unité | < 2,0 (seuil bas) | Seuil à utiliser à la place de 1,3 après 65 ans | Adulte ≥ 65 ans | AASLD 2023, figure 2 |
| FIB-4 | sans unité | – | Faible exactitude avant 35 ans | Adulte < 35 ans | AASLD 2023, figure 2 et tableau 5 |
| Élastométrie (VCTE) | kPa | < 8 | Fibrose avancée improbable | MASLD | AASLD 2023, section élastographie et tableau 5 |
| Élastométrie (VCTE) | kPa | 8–12 | Zone grise, NASH fibrosante possible | MASLD | Idem |
| Élastométrie (VCTE) | kPa | > 12 | Fibrose avancée probable | MASLD | Idem |
| Élastométrie (VCTE) | kPa | ≥ 20 | Cirrhose probable | MASLD | AASLD 2023, tableau 5 |

Seuils pronostiques issus d'études (tag + PMID) : FIB-4 < 1,3 / 1,3–2,67 / > 2,67 et VCTE < 10 / 10 à < 20 / ≥ 20 kPa pour prédire les événements hépatiques sur 2 518 patients [A, méta-analyse de données individuelles] (PMID 37290471) ; le seuil bas du FIB-4 varie de 1,3 à 1,67 selon les études (PMID 39048521). Combinaison séquentielle (37 études, n=5 735) : FIB-4 (< 1,3 ; ≥ 2,67) puis VCTE (< 8,0 ; ≥ 10,0 kPa) : sensibilité 66 %, spécificité 86 %, 33 % des patients restent à biopsier [A, méta-analyse de données individuelles] (PMID 34001645). Seuils EASL 2021 (PMID 34166721) : résumé sans chiffres, texte intégral inaccessible (HTTP 403, 2026-11-12) [?]. Les valeurs de laboratoire ci-dessus viennent de 6 laboratoires luxembourgeois, pas de laboratoires français : à confirmer sur le compte rendu. Recommandation française (HAS) sur le bilan hépatique : non retrouvée sur has-sante.fr (recherche web 2026-11-12 ; seuls des articles de presse médicale résument l'AFEF) [?]. GGT et bilirubine : seuils de décision non retrouvés (PubMed et web, 2026-11-12) [?]. Une fiche à part pour ASAT, phosphatases alcalines et bilirubine n'est pas justifiée : sources de seuils uniquement de laboratoire.

## Ce que dit la preuve
| Question | Résultat | Preuve |
|---|---|---|
| FIB-4 pour la fibrose avancée en NAFLD (biopsie) | AUC 0,76 (≥ F3), sens. 69 %, spéc. 64 % au seuil bas | [A] (PMID 35193993) |
| Idem chez le diabétique T2 | Précision moyenne, VPN insuffisante si prévalence > 30 % | [A, hétérogène] (PMID 39048521) |
| Autre méta-analyse (86 études, 46 514 sujets MASLD) | FIB-4 AUC 0,81 pour la fibrose avancée, 0,83 pour la cirrhose ; ELF 0,87 ; FibroMeter 0,84 | [A, qualité hétérogène, AUC poolées] (PMID 38419854) |
| Prédiction d'événements hépatiques et mortalité | LSM-VCTE 0,76, FIB-4 0,74, NFS 0,70, histologie 0,72 (AUC à 5 ans) | [A, IPD] (PMID 37290471) |
| GGT et mortalité CV | HR 1,62 | [A, cohortes] (PMID 30614883) |
| GGT et mortalité cardiovasculaire en coronariens | RR 2,04 (CV) ; 1,49 (toutes causes) | [A, méta-analyse d'études observationnelles] (PMID 31122026) |

Lecture : toutes ces relations sont des associations pronostiques ou des performances diagnostiques, pas la preuve qu'un changement du marqueur change l'évolution.

## Qui, quand, comment
- Qui : personnes avec facteurs de risque métaboliques (diabète, obésité, stéatose), consommation d'alcool à risque, hépatite connue. Indications précises (ex. fréquence de contrôle, FIB-4 puis élastométrie séquentiel) : l'AASLD 2023 (PMID 36727674 ; texte intégral PMC10735173, lu le 2026-11-12) propose de dépister le diabète de type 2, l'obésité compliquée, la NAFLD avec consommation modérée d'alcool et les apparentés au premier degré d'un cirrhotique NAFLD/NASH. Suivi : FIB-4 tous les 1–2 ans si prédiabète/diabète ou ≥ 2 facteurs de risque métaboliques ; tous les 2–3 ans si FIB-4 < 1,3 avec 1–2 facteurs.
- Parcours : FIB-4 en première ligne → élastométrie si valeur intermédiaire ou élevée → avis hépatologue. AASLD 2023 : FIB-4 ≥ 1,3 → VCTE ou méthode ultrasonore (préférées à l'IRM-élastographie en soins primaires) ; si risque toujours intermédiaire ou élevé → hépatologue ; adressage direct à envisager si FIB-4 > 2,67.
- Suivi de l'élastométrie : une hausse de rigidité de 20 % en VCTE ou IRM-élastographie peut traduire une progression (AASLD 2023). Valeur du suivi sous perte de poids : aucune étude retrouvée (PubMed, 2026-11-12) [?].

## Que faire d'un résultat anormal
- ALAT/GGT élevées : chercher alcool, médicaments, compléments (extraits concentrés, etc.), stéatose, hépatite virale : bilan médical ; aucune cure maison.
- FIB-4 intermédiaire/élevé : élastométrie puis avis spécialisé.
- Leviers de la stéatose (poids, activité, alimentation) : [exercice](../actifs/exercice-physique.md), [alimentation](../actifs/alimentation.md) ; méta-analyse de 30 ECR : l'association exercice + alimentation baisse davantage l'ALAT (−13,27 UI/L ; −21,39 à −5,16) et l'ASAT (−7,02) que l'alimentation seule (ALAT −4,48) [A] (PMID 35176096) ; effet sur la fibrose non extrait. Voir [MASLD](../conditions/steatose-hepatique-metabolique-masld.md).

## Statut réglementaire (France/UE)
Examens de biologie (ALAT, ASAT, GGT, NFS plaquettes) prescrits ; FIB-4 se calcule sans examen supplémentaire. Élastométrie (Fibroscan) : acte médical. Remboursement : actes de biologie cotés B remboursés à 60 % par le régime général (ameli, page du 2026-09-30, consultée le 2026-11-12). Élastométrie : cotation CCAM, remboursement actuel et indications HAS non retrouvés sur sources officielles (recherche web 2026-11-12 ; seuls des documents anciens ou grand public) [?].

## Erreurs fréquentes
- Se rassurer avec des ALAT « normales » : elles ne détectent pas la fibrose.
- Appliquer le FIB-4 sans tenir compte de l'âge et du diabète : la VPN baisse quand la prévalence de fibrose avancée dépasse 30 % (PMID 39048521).
- Interpréter une GGT isolée comme une maladie du foie : elle prédit aussi le risque CV (PMID 30614883).
- Croire que l'élastométrie remplace tout : en méta-analyse de 82 études (14 609 patients NAFLD), l'aire sous la courbe de la VCTE est 0,85 pour la fibrose avancée et 0,89 pour la cirrhose (IRM-élastographie 0,92 et 0,90) [A] (PMID 33991635) : bonne, pas parfaite ; la VPP > 12 kPa est basse (0,34–0,71, AASLD 2023).

## Mythes marketing démontés
- **« Détox du foie » / « cure hépatoprotectrice » sans suivi** : aucune étude de la « détox » retrouvée (PubMed, 2026-11-12) [?]. La silymarine n'a pas de bénéfice histologique reconnu (voir TL;DR). Les compléments à base de plantes peuvent eux-mêmes léser le foie : revue de 446 références (936 cas, 79 plantes ou composés dont thé vert en extrait, kava, Herbalife, garcinia), guérison complète 82,8 %, transplantation 6,6 % [B, séries de cas] (PMID 34307603).
- **« Mes transaminases sont normales donc mon foie est en bonne santé »** : non démontré ; le FIB-4 ou l'élastométrie voient la fibrose, pas l'ALAT seule (PMID 37290471).

## Ce que peu de gens savent (sourcé uniquement)
- Dans l'IPD de 25 études, le FIB-4 (simple, sans coût) et la LSM-VCTE ont prédit les événements aussi bien que la fibrose histologique (PMID 37290471). Mais l'étude est financée par l'Innovative Medicines Initiative, avec des co-auteurs de l'industrie (Echosens, Novartis, Pfizer) : à lire en connaissance de cause.
- Le FIB-4 a été conçu pour une autre maladie (VIH/VHC) avant d'être appliqué à la MASLD (PMID 16729309).

## Quand consulter
FIB-4 en zone intermédiaire ou haute, LSM élevée, ALAT/GGT durablement élevées, ou diabète avec stéatose : avis hépatologue / médecin. Seuils d'orientation FIB-4 et kPa : voir le tableau (AASLD 2023).

## Sources
- PMID 35193993 — Han S et al., Accuracy of noninvasive scoring systems in NAFLD: meta-analysis. *Gut Liver* 2022. doi:10.5009/gnl210391
- PMID 39048521 — Han JW et al., FIB-4 in NAFLD with type 2 diabetes. *Clin Mol Hepatol* 2024. doi:10.3350/cmh.2024.0330
- PMID 38419854 — López Tórrez SM et al., serological biomarkers for fibrosis in MASLD. *Front Nutr* 2024. doi:10.3389/fnut.2024.1284509
- PMID 37290471 — Mózes FE et al., non-invasive tests and histology for outcomes in NAFLD: IPD meta-analysis. *Lancet Gastroenterol Hepatol* 2023. doi:10.1016/S2468-1253(23)00141-3
- PMID 30614883 — Rahmani J et al., Elevated liver enzymes and cardiovascular mortality. *Eur J Gastroenterol Hepatol* 2019. doi:10.1097/MEG.0000000000001353
- PMID 31122026 — Yang P et al., GGT and mortality in coronary artery disease. *Angiology* 2019. doi:10.1177/0003319719850058
- PMID 16729309 — Sterling RK et al., FIB-4 development in HIV/HCV coinfection. *Hepatology* 2006. doi:10.1002/hep.21178
- PMID 34001645 — Mózes FE et al., Diagnostic accuracy of non-invasive tests for advanced fibrosis in NAFLD: individual patient data meta-analysis. *Gut* 2022.
- PMID 33991635 — Selvaraj EA et al., Diagnostic accuracy of elastography and MRI in NAFLD: systematic review and meta-analysis. *J Hepatol* 2021.
- PMID 21898479 — Myers RP et al., Feasibility and diagnostic performance of the FibroScan XL probe in overweight and obese patients. *Hepatology* 2012.
- PMID 38579127 — Li S et al., Administration of silymarin in NAFLD/NASH: systematic review and meta-analysis. *Ann Hepatol* 2024.
- PMID 35176096 — Fernández T et al., Lifestyle changes in patients with NAFLD: systematic review and meta-analysis. *PLoS One* 2022.
- PMID 34307603 — Ballotin VR et al., Herb-induced liver injury: systematic review and meta-analysis. *World J Clin Cases* 2021.
- PMID 36727674 — Rinella ME et al., AASLD Practice Guidance on NAFLD. *Hepatology* 2023 (résumé non disponible ; texte intégral PMC10735173 lu en partie, premiers 100 000 caractères, le 2026-11-01). doi:10.1097/HEP.0000000000000323
- PMID 27995906 — Kwo PY et al., ACG Clinical Guideline: Evaluation of Abnormal Liver Chemistries. *Am J Gastroenterol* 2017. doi:10.1038/ajg.2016.517
- Conseil scientifique du domaine de la santé (Luxembourg), « Le bilan biologique hépato-biliaire en médecine générale », version longue, mise à jour du 2024-11-13 (conseil-scientifique.public.lu, consulté le 2026-11-01).
- PMID 34166721 — EASL Clinical Practice Guidelines on non-invasive tests, 2021 update. *J Hepatol* 2021. doi:10.1016/j.jhep.2021.05.025

Fiche éducative à usage personnel. Pas un avis médical. Consulter un médecin ou un dermatologue avant tout traitement.
