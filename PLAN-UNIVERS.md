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

## Voix (décidé le 29/11/2026)
- Moteur : Qwen3-TTS 0.6B CustomVoice (Apache 2.0, ~6x temps réel sur CPU : une vidéo = 5 à 8 min de génération). Remplace Piper/Siwis : plus de crédit « Voix : SIWIS » à terme (à retirer de daily.py CREDIT au moment du basculement ; vérifier l'étiquetage IA TikTok).
- Voix gardées (transcrites sans erreur par Whisper) : aiden, eric, ono_anna, vivian. Écartées : dylan (intonation refusée par Mathieu), ryan et serena (mots mal lus).
- Une voix par univers, en rotation ; générer avec language="French", speaker=<nom>. Contrôle systématique par transcription Whisper (faster-whisper small) : si la transcription s'écarte du texte (nombres, A/B/C, noms propres), régénérer avec une autre voix.
- Piper/Kokoro/MLS : écartés (voix MLS inintelligibles, Tom/Gilles refusés).
- La tâche quotidienne passe à ~4 h 37 (heure de Paris) pour laisser le temps de générer ; les posts TikTok restent programmés à 12:30 et 17:00.


## ÉTAT 01/12/2026 : FAIT
Les 8 univers sont construits et branchés (variantes validées : Arcade A, Show B, École B, Espace A, Safari C, Globe B, Enquête B, Flash C), voix Qwen3-TTS par univers, 3 nouvelles mécaniques (intrus, vf, zoom), rotation automatique dans daily.py. Reste : surveiller le 1er passage planifié (02/12), puis musiques/jingles propres à chaque univers (optionnel) et enrichir les banques INTRUS/VF.
