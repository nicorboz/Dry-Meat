# MyDryMeat

Application de suivi de maturation de viande bovine. Graphie exacte : MyDryMeat ; identifiant : `mydrymeat`. Interface en français.

**Public : professionnels uniquement** (bouchers, restaurateurs, ateliers), décision du 22 décembre 2026. Les profils « Aguerri » et « Découverte » du brief d'origine sont abandonnés : aucun parcours pour particuliers.

## État
- Phase 0 livrée le 22 décembre 2026, en attente d'accord. Aucun code applicatif avant cet accord.
- Travail par phases, avec un arrêt et un résumé de 10 lignes maximum à la fin de chacune.
- Ouvert : expert référent, titulaire des droits, mention « fins exclusivement personnelles » incompatible avec un public professionnel, conditions d'accès à l'application.

## Règles de sécurité
- Priorité : sécurité sanitaire, puis sources, expérience, fonctionnalités.
- Aucun chiffre sans source ouverte. Jamais de valeur produite par un modèle de langage. Sinon, « Données insuffisantes ».
- Une source B ou C n'élargit jamais une limite A. En cas de contradiction, la plus protectrice s'applique et la divergence est affichée.
- Limites et règles chiffrées : `docs/regles-securite.md`, **à lire avant tout travail sur les protocoles**.
- N'écrire **aucune valeur de protocole dans ce fichier** : il est chargé par les sous-agents et romprait l'aveugle du vérificateur.

## Contre-vérification
- Vérificateur : `.claude/agents/verificateur-protocoles.md`. Lui donner la question et la source, jamais la valeur retenue.
- Figer les valeurs dans un commit avant son passage. Archiver son relevé brut dans `docs/audits/`.
- Verdict par `scripts/audit/comparer.py`. Ne pas modifier un verdict ni relancer jusqu'à obtenir un accord.
- Statut maximal pour l'agent principal : `sourcé`. Seul un humain qualifié passe à `validé`.

## Diffusion
- Dépôt GitHub public, voulu par le propriétaire (22 décembre 2026) : n'y mettre ni secret, ni donnée personnelle, ni document tiers.
- L'application reste en diffusion `privée` : connexion obligatoire, `noindex`. Seul le propriétaire décide de passer à `publique`.

## Accès aux sources
- EUR-Lex bloque les robots : utiliser `publications.europa.eu/resource/celex/…`.
- Anses, MLA et Légifrance refusent l'accès automatisé : lecture humaine, ne pas contourner.
