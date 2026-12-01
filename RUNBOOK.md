# Kess Quiz — routine quotidienne

## OUTIL DE PUBLICATION : BUFFER (depuis le 30/11/2026 à 14:00, décision de Mathieu) — REMPLACE ZERNIO PARTOUT CI-DESSOUS
- Le TikTok @kessquiz n'est PLUS sur Zernio : il est sur BUFFER, canal « kessquiz » (channelId 6b0d73d38541f09ecbf5a29e, organisation 6afa0ec6b734c24f5af94d04). Partout où ce fichier dit « Zernio » (étape 0, étape 6, accountId 6b0727f75db4256264895cd7, stats, abonnés), lire « Buffer » et ne plus toucher à Zernio pour Kess. Ne JAMAIS toucher aux autres canaux Buffer (Tamko Arcade, Partners in Vice) ni aux comptes Zernio des autres chaînes.
- Étape 0 : lister les posts du canal avec Buffer list_posts (channelIds [6b0d73d38541f09ecbf5a29e], statuts scheduled et sent) ; les créneaux 12:30 et 17:00 du jour sont « faits » s'ils existent. Ne rien doubler.
- Étape 6 : Buffer create_post : channelId 6b0d73d38541f09ecbf5a29e, schedulingType "automatic" (JAMAIS « notification », JAMAIS saveToDraft), mode "customScheduled", dueAt avec offset Paris (+01:00 l'hiver, +02:00 l'été) à 12:30 et 17:00, text = la légende complète du manifest (hashtags compris, telle quelle : daily.py ajoute lui-même la ligne « Voix : SIWIS (licence CC-BY) » uniquement si la voix de repli Siwis a servi), assets [{"video":{"url":"https://raw.githubusercontent.com/shinkoco/kessquiz-videos/main/videos/<fichier>"}}]. Vérifier status « scheduled » dans la réponse. Attendre que l'URL raw réponde 200 avant d'envoyer. Buffer plafonne à 10 posts programmés par canal : ne programmer que le jour courant (ou le prochain jour libre).
- Limite TikTok côté Buffer : 25 posts par 24 h (sans effet pour 2 par jour). La publication automatique TikTok exige l'audio d'origine de la vidéo (c'est le cas : voix et musique générées dans le fichier).
- Stats : Buffer list_posts avec includeMetrics true (vues, likes, commentaires) sur le canal kessquiz ; pas de temps de visionnage ni de fin de visionnage (Buffer ne les donne pas). Abonnés : Buffer get_channel si disponible, sinon laisser la valeur précédente et l'écrire dans notes. Dans hub/kess.json, remplir channel.videos (une entrée par vidéo : date ISO Z, platform "TikTok", title, duration, type "vidéo", views, likes, comments, shares/saves/watch/completion = null) pour que l'onglet ANALYSES ait des chiffres.
- Les posts du 30/11 : le 12:30 était déjà parti ; le 17:00 a été recréé sur Buffer (kq_20261130_2_qcm_actu.mp4).

## COMMUNICATION ALLÉGÉE (depuis le 30/11/2026, décision de Mathieu) — FAIT FOI
- AUCUN récapitulatif dans la conversation de la tâche. Mathieu ne le lit pas. Réponse finale : le seul mot « OK » si tout s'est bien passé. En cas d'erreur ou de GROS blocage uniquement : 3 lignes maximum (quoi, pourquoi, ce qui est déjà tenté).
- TOUT va dans le hub (hub/kess.json) : `notes` = journal court du jour (questions ajoutées et thèmes, vidéos générées, IDs et heures des posts), jamais de bruit ; `alerts` (racine) = UNIQUEMENT erreurs et gros blocages, liste vide = « TOUT EST OK ».
- Les analyses vont dans l'onglet ANALYSES du hub : `channel.analyses` = liste d'entrées {date "AAAA-MM-JJ", title, tag, summary, points [..], decisions [..]}. Une analyse par semaine (le lundi, sur les 7 derniers jours : vues par thème, format, jeu de hashtags, voix ; meilleure et pire vidéo ; UNE décision proposée), sans inventer de chiffre (null si inconnu). Premier bilan : lundi 07/12/2026. Garder les entrées précédentes.
- Le moins de production possible, le plus de qualité : pas d'appels inutiles.

## TIKTOK UNIQUEMENT (depuis le 29/11/2026, décision de Mathieu) — YouTube Shorts ARRÊTÉS
Plus aucun Short YouTube pour Kess Quiz (le canal Buffer de Kess est TikTok, voir « OUTIL DE PUBLICATION »). Ignorer les champs yt_title / yt_desc du manifest. Le hub ne mentionne plus YouTube (today = lignes TikTok uniquement). Ne pas toucher aux chaînes Buffer des autres projets.

## TOUT EN AUTOMATIQUE (depuis le 28/11/2026, décision de Mathieu) — FAIT FOI, plus AUCUN brouillon jusqu'à nouvel ordre
TikTok publie EN DIRECT, comme les autres chaînes : posts PROGRAMMÉS via BUFFER (depuis le 30/11), jamais de brouillon (jamais `saveToDraft`, jamais `schedulingType: notification`).
- Heures de publication : vidéo 1 → 12:30, vidéo 2 → 17:00 (heure de Paris), `scheduled_for` = l'heure de publication elle-même (plus d'envoi 45 min avant). `content` = la légende complète du manifest.
- Plus de `channel.drafts` dans hub/kess.json : mettre `drafts: []` (ou supprimer la clé). Ne jamais demander à Mathieu de publier ou copier-coller à la main.
- Si une publication échoue : réessayer, ne JAMAIS se rabattre sur un brouillon, le signaler dans `alerts` (« Kess Quiz : … »).
- Étape 0 : les créneaux du jour sont « déjà faits » s'il existe des posts @kessquiz programmés ou publiés aujourd'hui à 12:30 et 17:00. Ne jamais envoyer deux fois la même vidéo. Si une heure est passée ou à moins de 20 min : maintenant + 30 min (3 h minimum entre les deux).
- Avant l'envoi d'une nouvelle vidéo : durée 59-64 s (ffprobe) et une planche d'images (ffmpeg) à regarder (aucun texte qui déborde).
- Ne plus ajouter d'alerte « 7 jours de brouillons atteints » : la phase brouillon est terminée.

Compte TikTok @kessquiz (canal Buffer `6b0d73d38541f09ecbf5a29e` ; l'ancien compte Zernio 6b0727f75db4256264895cd7 est déconnecté, ne plus l'utiliser). Vidéos ~61 s, générées 100 % en code.

1. Cloner : `git clone --depth 1 https://github.com/shinkoco/kessquiz-videos /home/claude/kessquiz-videos`.
2. Outils : `pip install --break-system-packages numpy pillow scipy piper-tts soundfile` si besoin, `which ffmpeg`.
   VOIX PRINCIPALES (depuis le 01/12) : Qwen3-TTS (Apache 2.0, aucun crédit à afficher), 4 voix (aiden, eric, ono_anna, vivian) attribuées par univers dans daily.py (UNIV_VOICE). Installer : `pip install --break-system-packages qwen-tts` (le modèle Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice se télécharge seul au 1er appel, CPU, compter ~8 min par vidéo, donc ~16 min pour 2 ; timeout généreux). Si l'installation ou le modèle échoue : ne PAS bloquer, daily.py bascule seul sur Piper Siwis (repli) et ajoute alors le crédit Siwis dans la légende ; noter le repli dans les notes du hub.
   Voix de repli Siwis (CC-BY) à télécharger quand même (sert de filet de sécurité) :
   `mkdir -p /tmp/voices && curl -sL -o /tmp/voices/fr.onnx https://huggingface.co/rhasspy/piper-voices/resolve/main/fr/fr_FR/siwis/medium/fr_FR-siwis-medium.onnx && curl -sL -o /tmp/voices/fr.onnx.json https://huggingface.co/rhasspy/piper-voices/resolve/main/fr/fr_FR/siwis/medium/fr_FR-siwis-medium.onnx.json`
   Police Poppins : `/usr/share/fonts/truetype/google-fonts/Poppins-*.ttf` (sinon la télécharger depuis github.com/google/fonts, dossier ofl/poppins).
0. Vérifier d'abord dans Buffer (list_posts du canal kessquiz, voir « OUTIL DE PUBLICATION ») si les 2 posts du jour sont déjà programmés ou publiés pour @kessquiz : si oui, ne rien générer (enrichir quand même la banque) et passer à la mise à jour du hub.
3. Générer : `cd engine && python3 daily.py ../videos 2` → vidéo + `../videos/manifest.json` (file, kind, theme, n, duration, caption) ; `engine/history.json` mis à jour (questions déjà publiées).
   Forcer un format : `KQ_FORMAT=qcm:animaux` / `drapeaux:drapeaux` / `trompe:trompe`.
4. Nettoyer : supprimer les `videos/kq_*.mp4` de plus de 3 jours.
5. Commit + push sur `main` (vidéo, manifest, history.json).
6. Publier sur TikTok via BUFFER (`create_post`) :
```json
{"channelId":"6b0d73d38541f09ecbf5a29e","schedulingType":"automatic","mode":"customScheduled","dueAt":"<AAAA-MM-JJThh:mm:00+01:00>",
 "text":"<caption complète du manifest>",
 "assets":[{"video":{"url":"https://raw.githubusercontent.com/shinkoco/kessquiz-videos/main/videos/<file>"}}]}
```
   Créneaux (heure de Paris) : vidéo 1 → 12:30, vidéo 2 → 17:00 (pic d'audience vers 18 h). draft toujours false. Si un créneau est déjà passé ou à moins de 20 min : maintenant + 30 min (3 h minimum entre les deux).
7. Journal : écrire dans hub/kess.json → channel.notes (fichier, format/thème, nombre de questions, durée, ID du post Buffer). Aucun message récapitulatif (voir « Communication allégée »).

## Règles éditoriales
- Durée visée 59,5–63,5 s : `fit()` choisit seul le nombre de questions et d'anecdotes. Jamais de remplissage.
- Rotation : pas le même thème que les 4 dernières vidéos, pas le même format deux fois d'affilée.
- Une question n'est republiée qu'une fois toute la banque du thème épuisée.
- Toute nouvelle question ajoutée à `engine/bank.py` doit être vérifiée (source fiable) AVANT ajout. Rien d'approximatif.
- Pas de faux boutons, pas de faux menus, pas d'images récupérées sur internet.

## Enrichissement de la banque (à chaque passage, AVANT de générer)
Lire d'abord `CARNET.md` (thèmes, idées, règles actualité) et y piocher.
Objectif : la banque doit toujours couvrir au moins 2 semaines de vidéos (2/jour, ~6 questions/vidéo).
- Ajouter 8 questions nouvelles (pas plus) dans `engine/bank.py` (QCM thématiques et/ou TROMPE), sur les thèmes existants ou de nouveaux thèmes (sport, corps humain, cuisine, records, espace, langues…). Pour un nouveau thème, l'ajouter aussi dans `THEMES` (libellé + couleur lisible sur fond clair) et dans `caption()` (hashtags) et dans `pick()`.
- Chaque fait est vérifié par une recherche web (source fiable : encyclopédie, site officiel, média reconnu) AVANT ajout. En cas de doute ou de sources contradictoires : ne pas ajouter.
- Pas de sujets sensibles (politique, religion, drames, personnes privées). Réponses courtes (< 22 caractères), 3 options plausibles, une seule bonne réponse indiscutable.
- Les identifiants sont uniques (préfixe du thème). Tester `python3 -c "exec(open('engine/bank.py').read())"` après modification.

## HUB (studiomgi.github.io, onglet KESS)
Après avoir programmé les posts, écrire `hub/kess.json` dans CE dépôt (la page le lit en direct), puis commit + push :
{"updated": ISO+01:00, "date_label": "Jeudi 26 novembre", "alerts": ["Kess Quiz : …"] (vide si rien), "channel": {...}}
`channel` : name "Kess Quiz" ; headline [début, fin en gras] ; summary 1-2 phrases ; kpis [{platform "TikTok", label "Meilleure vidéo", detail, value (vues ou null), unit "vues", bar 0-1}] ;
followers {label "Abonnés TikTok", value (Buffer get_channel si disponible, sinon valeur précédente et le noter dans notes), goal 1000} ; today [{time, platform "TikTok", title (ex. « Spécial animaux »), status programmé|publié|échec}] ;
upcoming [{day, text}] ; trend {labels 7 derniers jours "dd/mm", series {"TikTok": vues/jour via analytics_get_daily_metrics}} ; engagement {likes, comments, shares, followers_gain} ; best_time.
Ne JAMAIS inventer un chiffre : null si inconnu. Un seul appel par source et par jour.

## Titres, emojis, hashtags (mis à jour le 30/11/2026, analyse mots-clés dans SEO-MOTS-CLES.md)
- Emojis choisis selon le thème (EMO dans daily.py), différents d'une vidéo à l'autre.
- Hashtags TikTok : 5 par vidéo, gérés par daily.py : #kessquiz (marque, toujours) + 2 hashtags de THÈME (THEMETAGS) + 1 hashtag socle tournant (#quizfr, #culturegenerale, #questionreponse, #jeudeculturegenerale) + 1 hashtag d'intention (#defiquiz, #quizdujour, #testdeconnaissances). JAMAIS un hashtag d'un autre thème (pas de #quizsport sur une vidéo de sciences). Pas de #fyp, pas d'accents, jamais 15 hashtags.
- Mot-clé dans la première phrase de la légende (« Quiz drapeaux du monde : … », « Questions pièges : … ») : le texte compte plus que les hashtags pour la recherche TikTok.
- Les hashtags de thèmes absents de l'analyse (animaux, histoire, corps, actu) sont des propositions à valider avec les chiffres du bilan hebdomadaire.
- Voix : Qwen3-TTS par défaut (pas de crédit). Le crédit « Voix : SIWIS (licence CC-BY) » n'apparaît dans la légende que si la voix de repli Siwis a servi (ajouté automatiquement par daily.py).
- UNIVERS (depuis le 01/12) : daily.py choisit seul l'univers de chaque vidéo parmi 8 (arcade, show, ecole, espace, safari, globe, enquete, flash), jamais le même dans les 3 dernières vidéos ; chaque univers a son décor, le costume de Kess, sa palette et sa voix. Variantes validées par Mathieu le 01/12 : Arcade A, Show B, École B, Espace A, Safari C, Globe B, Enquête B, Flash C (engine/universes.py, CHOSEN). L'univers est enregistré dans history.json (champ univ). Ne rien changer à la main.

- FORMATS (depuis le 01/12) : drapeaux, qcm (par thème), trompe (Kess se trompe), + 3 nouvelles mécaniques : « intrus » (Trouve l'intrus), « vf » (Vrai ou faux), « zoom » (drapeau qui se dézoome pendant les 3 s). Choisis seuls par daily.py (jamais le même format deux fois de suite). Banques : INTRUS (17) et VF (22) dans engine/bank.py ; les faits y sont vérifiés, en ajouter = lignes avec id unique. Test : KQ_FORMAT=intrus:intrus.
