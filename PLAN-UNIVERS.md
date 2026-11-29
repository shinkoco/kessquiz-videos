# Plan « Univers » — Kess Quiz (posé le 29/11/2026, à construire à partir du 30/11)

Objectif (Mathieu) : que presque chaque vidéo soit unique, pour éviter le « contenu répétitif / produit en masse » (YouTube : contenu inauthentique ; TikTok : contenu non original), et surpasser la concurrence. Niveau choisi : « Univers par série » (niveau 3). RIEN n'est lancé en production tant que Mathieu n'a pas validé les rendus.

## Invariants (ne changent jamais)
Kess (silhouette), logo/avatar, violet signature (présent dans chaque univers), minuteur (pastille), zone de sécurité 86 %, crédit « Voix : SIWIS (licence CC-BY) », durée ~59,5–63,5 s, logique A/B/C.

## Les 8 univers (décor, palette, preset musique, costume/accessoire de Kess, jingle, nom de série)
1. Plateau télé « Kess Show » : culture générale
2. Arcade néon : drapeaux, jeux de rapidité
3. École « L'école de Kess » : sciences, histoire
4. Espace « Mission Kess » : espace, sciences
5. Safari : animaux
6. Globe-trotteur : capitales, géographie
7. Enquête : « Kess se trompe », trouve l'intrus
8. Flash actu : actualité légère (règles CARNET.md)
Chaque univers : 1 à 2 mécaniques de jeu. Nouvelles mécaniques à ajouter : « trouve l'intrus », « vrai ou faux » en rafale, image zoomée à deviner, classement à remettre dans l'ordre.

## Variation
Tirage au sort (graine) par vidéo : fond, forme des cartes, transitions, poses de Kess, particules. Pas deux vidéos consécutives avec le même univers ni la même mécanique.

## Technique
- Moteur modulaire : un module Python par univers (décor procédural dessiné en code, palette, style de carte, preset audio, accessoires de Kess). Aucune image récupérée sur internet.
- Validation : planche de contact par univers, validée par Mathieu avant activation dans la rotation.
- La tâche quotidienne (8 h 30) reste stable pendant la construction ; un univers n'entre dans `pick()` qu'une fois validé.

## Garde-fous (anti production de masse)
Faits vérifiés, 2 vidéos/jour max (réduire plutôt que remplir), part éditoriale (actualité, réponses aux commentaires), aucune reprise de contenu tiers, étiquetage IA si TikTok l'exige, bilan hebdomadaire des vues par univers/mécanique.

## Calendrier
J1 (30/11) : moteur modulaire + 2 univers + 2 mécaniques, planches de comparaison. Ensuite 1 univers tous les 2 jours jusqu'aux 8.
