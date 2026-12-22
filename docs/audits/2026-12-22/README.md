# Contre-vérification du 22 décembre 2026

1. Les valeurs retenues ont été figées dans un commit avant le passage du vérificateur.
2. Le type d'agent `verificateur-protocoles` n'était pas encore chargé dans la session. Son mandat a été confié à un agent `web-fetch`, sans accès aux fichiers du dépôt, avec un modèle différent. Cet agent n'avait pas d'outil de recherche : la recherche de sources contradictoires n'a **pas** été contre-vérifiée.
3. Le relevé brut est extrait sans retouche du journal de l'agent.
4. `scripts/audit/comparer.py` rend les verdicts. Il affiche les conditions d'application sans les juger.

**Résultat : 8 concordants, 0 divergent, 11 non vérifiables.** Les 10 questions sur le règlement européen et celle sur le réfrigérateur ménager restent bloquées.

Le vérificateur n'a pas été relancé : la règle exige une lecture humaine.

Essai du script : trois erreurs introduites dans une copie (valeur, unité, sens d'une réponse) ont été signalées `divergent`. Le test complet du filet est prévu en phase 2, comme le contre-examen des protocoles.
