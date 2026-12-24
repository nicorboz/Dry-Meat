# Phase 1 : produit et design

23 décembre 2026. En attente du choix d'une direction artistique (sections 6 et 7).

Aucun entretien ni test utilisateur n'a été mené : les parcours ci-dessous sont des **hypothèses** tirées du brief, à confronter à l'usage dans l'établissement.

## 1. Public et rôles

Un seul public : les professionnels. L'application sert à l'établissement du propriétaire. Deux rôles proposés :

| Rôle | Peut faire |
|---|---|
| Responsable | Tout : créer un lot, suspendre, clore, exporter, gérer les accès |
| Équipe | Saisir les relevés, consulter le protocole, signaler un écart |

Seul le responsable traite un lot suspendu. L'application n'efface jamais l'écart et ne déclare jamais la pièce saine.

## 2. Parcours

**Première ouverture** : connexion → confirmation d'accès → déclaration de l'équipement → première maturation.

**Nouvelle maturation** (moins de deux minutes, une décision par écran) :

1. Méthode : à sec ou sous vide.
2. Pièce. Une pièce déjà tranchée est refusée.
3. Race et animal. « Race inconnue » mène au protocole général.
4. Gras de couverture, avec repères visuels. Présentés comme des repères, pas comme un seuil sourcé.
5. Date d'abattage et numéro de lot. Date inconnue : refus, avec explication.
6. Équipement. Réfrigérateur ménager ou sonde absente : refus.
7. Récapitulatif, puis mise en place une fois température et humidité atteintes.

**Relevé quotidien** (une main, avec des gants) : ouvrir le lot, saisir température de surface, humidité, circulation d'air et poids, enregistrer. Fonctionne hors ligne ; l'heure est celle de la saisie.

**Écart** : protocole suspendu dès la première valeur hors limites. L'écran indique la valeur, la limite et la conduite à tenir : isoler la pièce et consulter un professionnel de l'hygiène. Aucun bouton « ignorer ».

**Fin** : parage, découpe, dégustation, clôture, export PDF pour le plan de maîtrise sanitaire. Au jour 35, sortie obligatoire.

## 3. Confirmation d'accès

Texte proposé, version 1. À relire par l'avocat. Les quatre cases ne sont jamais précochées.

> **Avant de commencer**
>
> MyDryMeat accompagne la maturation de viande bovine dans un cadre professionnel. Confirmez chaque point.
>
> ☐ J'utilise MyDryMeat dans le cadre d'une activité professionnelle déclarée, et je reste responsable du respect des règles qui s'y appliquent.
>
> ☐ Je comprends que les protocoles s'appuient sur des règles professionnelles et des sources scientifiques consultables dans l'application.
>
> ☐ Je dispose d'un équipement réservé à la maturation : température et humidité réglées et mesurées, air ventilé, filtré ou traité aux UV.
>
> ☐ Je comprends que MyDryMeat ne contrôle ni la viande, ni l'équipement, ni les gestes, et qu'un protocole bien suivi ne supprime pas tout risque.
>
> **Confirmer et continuer**

- Bouton inactif tant qu'il manque une case ; un message dit laquelle.
- Preuve conservée : version du texte, date, réponses, compte.
- Toute modification du texte redemande la confirmation.
- Contrôle côté serveur : sans confirmation valable, un lien direct ou un appel à l'API est refusé.
- Rappel court au chargement, en cas d'écart, au parage et à la dégustation.
- La mention « à des fins exclusivement personnelles » du brief est retirée : elle contredit l'usage professionnel. **Le propriétaire doit encore confirmer ce retrait.**

## 4. Arborescence

Quatre entrées de navigation, en bas de l'écran :

- **En cours** : lots, jour de chacun, relevés à faire, alertes. Bouton « Nouvelle maturation ».
  - Lot : Protocole · Suivi (courbes, poids, photos, notes) · Parage et découpe · Dégustation · Export PDF
- **Historique** : lots clos, recherche par numéro de lot.
- **Références** : atlas des races avec niveau de preuve, bibliothèque des sources.
- **Établissement** : équipement, équipe, confirmation d'accès, espace expert, À propos et droits.

Les alertes n'ont pas d'entrée à part : elles s'affichent en tête de « En cours » et sur le lot concerné.

## 5. États des écrans

| État | Règle | Exemple |
|---|---|---|
| Vide | Dit quoi faire | « Aucune maturation en cours. Préparez votre première pièce. » |
| Chargement | Garde la structure ; jamais de valeur provisoire | Emplacements neutres |
| Erreur | Dit ce qui s'est passé et comment repartir | « Relevé non enregistré. Il reste sur cet appareil. Réessayez. » |
| Hors ligne | La saisie reste possible | « Hors ligne. 2 relevés seront envoyés au retour du réseau. » |
| Données insuffisantes | Aucun chiffre de remplacement | « Données insuffisantes : aucune source fiable sur ce point. » |
| Suspendu | Domine l'écran, ne se ferme pas | « Protocole suspendu. Surface au-dessus de la limite. » |

## 6. Trois directions, même écran

**Écartées le 24 décembre 2026** par le propriétaire : « plus profond et plus détaillé » demandé. Voir la section 7.

| | A. Le cadran | B. La coupe | C. L'estampille |
|---|---|---|---|
| Idée | Un instrument d'horloger | La matière de la pièce | Le tampon et le papier du boucher |
| Couleurs | Gris-bleu minéral, bleu d'acier | Prune sombre, ivoire de gras | Papier rosé, encre violette |
| Titres | Bodoni Moda | Young Serif | Barlow Condensed |
| Texte et valeurs | Hanken Grotesk | Instrument Sans | Barlow |
| Temps qui passe | Aiguille sur 35 graduations | Croûte qui s'épaissit | Un tampon par jour, cinq semaines |
| Force | Calme, précis | La plus mémorable | La plus lisible avec des gants |
| Limite | Titres fins, moins lisibles de loin | Le dessin peut passer pour une mesure : mention obligatoire | La moins « grande maison » |

**Recommandation : A**, la plus fidèle au brief (« le calme d'un atelier d'horloger »), en gardant les valeurs dans une police épaisse. Si la rapidité de lecture en chambre froide passe avant tout, choisir C.

Les maquettes utilisent un lot et des relevés fictifs, signalés comme tels. Les logotypes et icônes n'ont fait l'objet d'aucune recherche d'antériorité : à faire avant tout dépôt de marque.

## 7. Deuxième proposition

24 décembre 2026. Même écran, contenu enrichi : relevés sur 18 jours, poids, gestes du jour, étapes, sources consultables. Images de synthèse calculées pour MyDryMeat, sans photo ni image tierce.

| | D. La complication | E. La chambre |
|---|---|---|
| Idée | Un cadran guilloché sous émail | La pièce dans la pénombre de la chambre |
| Couleurs | Pétrole profond, acier, cuivre | Noir froid, ivoire, rose de chair, bleu de givre |
| Titres et texte | Marcellus, Figtree | Gloock, Schibsted Grotesk |
| Temps qui passe | Aiguille : dix degrés par jour ; trois compteurs pour les relevés | La pièce fonce et sa croûte se marque, du jour 1 au jour 35 |
| Force | Tout se lit sur un seul objet | La plus immédiate, la plus proche du métier |
| Limite | Le cadran demande un court apprentissage | L'image ne représente qu'une pièce : il en faudra une par type de pièce |

L'image de la direction E illustre le temps. Elle ne montre ni l'état réel de la pièce, ni une race, et la mention doit rester à l'écran.

**Recommandation : E.**
