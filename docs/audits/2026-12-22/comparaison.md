# Comparaison par script

Généré par `scripts/audit/comparer.py`. Ne pas modifier à la main.

| Id | Paramètre | Retenu | Relevé à l'aveugle | Verdict | Remarque | Conditions relevées |
|---|---|---|---|---|---|---|
| Q01 | `dry.surface_temp` | -0.5 à 3.0 °C | non vérifiable | **non vérifiable** | source non lue par le vérificateur | UE-853 non lu |
| Q02 | `dry.relative_humidity` | max 85 % | non vérifiable | **non vérifiable** | source non lue par le vérificateur | UE-853 non lu |
| Q03 | `dry.air_speed` | 0.2 à 0.5 m/s | non vérifiable | **non vérifiable** | source non lue par le vérificateur | UE-853 non lu |
| Q04 | `dry.duration` | max 35 jours | non vérifiable | **non vérifiable** | source non lue par le vérificateur | UE-853 non lu |
| Q05 | `dry.duration_start` | fin de la période de stabilisation à l'abattage | non vérifiable | **non vérifiable** | source non lue par le vérificateur | UE-853 non lu |
| Q06 | `stabilisation.duration` | non défini | non vérifiable | **non vérifiable** | source non lue par le vérificateur | UE-853 non lu |
| Q07 | `dry.support` | suspendue par l'os ou étagère perforée avec retournement régulier hygiénique | non vérifiable | **non vérifiable** | source non lue par le vérificateur | UE-853 non lu |
| Q08 | `dry.preload` | pas de chargement avant température et humidité atteintes | non vérifiable | **non vérifiable** | source non lue par le vérificateur | UE-853 non lu |
| Q09 | `dry.air_treatment` | air filtré ou traité aux UV | non vérifiable | **non vérifiable** | source non lue par le vérificateur | UE-853 non lu |
| Q10 | `dry.permeable_bag` | inclus dans la définition du règlement | non vérifiable | **non vérifiable** | source non lue par le vérificateur | UE-853 non lu |
| Q11 | `efsa.home_scope` | domicile exclu du périmètre | exclu | **concordant** |  | Périmètre convenu avec la Commission : seuls les cadres commerciaux (ateliers, boucheries, restaurants) sont couverts |
| Q12 | `efsa.bag_scope` | maturation en sac hors périmètre | exclu | **concordant** |  | Qualifiée de pratique non commerciale, bien qu'étudiée dans la littérature |
| Q13 | `efsa.mycotoxin_rh` | 75 à 85 % | 75 à 85 % HR | **concordant** |  | Combinée à une température de surface de -0,5 à 3,0 °C et à un flux d'air de 0,2-0,5 m/s, au moins jusqu'à 35 jours |
| Q14 | `efsa.mycotoxin_certainty` | 60 à 90 % | 60 à 90 % de certitude | **concordant** |  | Valeur de la partie Conclusions ; l'annexe B donne 66-90 % |
| Q15 | `efsa.dry_listeria_temp` | max 3 °C | 3 à 3 °C | **concordant** | valeur ponctuelle dans la source | 35 jours ; pas plus d'accroissement en log10 de L. monocytogenes qu'un accroissement supposé de 2 log10 sur bœuf frais standard ; scénario de pH et aw médians |
| Q16 | `efsa.dry_listeria_certainty` | 80 à 90 % | 80 à 90 % de certitude | **concordant** |  | Exemple 35 jours / 3 °C / 2 log10 |
| Q17 | `efsa.wet_duration` | max 35 jours | 35 à 35 jours | **concordant** | valeur ponctuelle dans la source | Maturation sous vide (wet-ageing) du bœuf ; 2 °C ; référence 2 log10 ; certitude 66-90 % |
| Q18 | `efsa.wet_temp` | max 2 °C | 2 à 2 °C | **concordant** | valeur ponctuelle dans la source | Maturation sous vide du bœuf ; 35 jours ; référence 2 log10 ; certitude 66-90 % |
| Q19 | `home.fridge_temp` | max 4 °C | non vérifiable | **non vérifiable** | source non lue par le vérificateur | PDF téléchargé mais texte illisible (flux compressés) |

Total : concordant 8, non vérifiable 11, sur 19.
