# Contre-vérification du 22 décembre 2026

1. Les valeurs retenues ont été figées dans un commit avant le passage du vérificateur.
2. Le type d'agent `verificateur-protocoles` n'était pas encore chargé dans la session. Son mandat a été confié à un agent `web-fetch`, sans accès aux fichiers du dépôt, avec un modèle différent. Cet agent n'avait pas d'outil de recherche : la recherche de sources contradictoires n'a **pas** été contre-vérifiée.
3. Le relevé brut est extrait sans retouche du journal de l'agent.
4. `scripts/audit/comparer.py` rend les verdicts. Il affiche les conditions d'application sans les juger.

## Premier passage

**Résultat : 8 concordants, 0 divergent, 11 non vérifiables.** Les 10 questions sur le règlement européen et celle sur le réfrigérateur ménager restent bloquées.

## Second passage

Le propriétaire ne pouvant pas lire les documents, il a demandé une relecture. Les 10 questions sur le règlement, jamais lues au premier passage, ont été reposées une seule fois à l'agent `verificateur-protocoles` avec une adresse officielle lisible. Voir le [relevé brut](releve-2-verificateur-brut.md) et la [comparaison](comparaison-2.md).

**Résultat du script : 10 concordants sur 10, dont 3 non retenus.** Le fichier `CLAUDE.md`, chargé automatiquement dans le contexte du vérificateur, contenait déjà la durée maximale, le départ du compte et le lieu de mesure de la température. **Q01, Q04 et Q05 n'ont donc pas été lues à l'aveugle** et restent à confirmer par l'expert. Q02, Q03 et Q06 à Q10 ne figuraient pas dans ce fichier.

Correction : les valeurs ont été déplacées dans `docs/regles-securite.md`, que le vérificateur ne peut pas ouvrir. Q19 est sans objet depuis le passage à un public professionnel.

Essai du script : trois erreurs introduites dans une copie (valeur, unité, sens d'une réponse) ont été signalées `divergent`. Le test complet du filet est prévu en phase 2, comme le contre-examen des protocoles.
