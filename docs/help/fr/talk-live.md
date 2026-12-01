---
title: Parler en direct
area: cards
summary: Une conversation orale avec The Machine au sujet d’une tâche, grâce à la voix d’OpenAI. Elle se déroule dans le chat de la tâche et n’envoie un brouillon qu’après votre accord.
covers: talk-live
code: talk_live.py, talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: eff30f82125089cc
---
## Commencer une conversation

Dans le chat d’une tâche, appuyez sur l’onde à côté du micro et autorisez l’accès au micro si vous y êtes invité. Quand la barre affiche **En direct**, parlez comme au téléphone. The Machine vous répond à voix haute. Parlez en même temps pour l’interrompre.

Elle connaît cette tâche : ses messages, son brouillon et son chat. Elle peut aussi consulter vos autres tâches. Dites « marque cette tâche comme faite », « mets-la en attente jusqu’à demain à 9 h » ou « pas nécessaire », et elle s’en charge. Dites « non, pas ça » juste après pour annuler l’action. Les heures suivent le fuseau horaire de vos [Heures de travail](work-hours.md).

Elle écoute dans la langue de l’application et dans celles indiquées par votre navigateur. Les toux, le bruit et les autres langues ne reçoivent aucune réponse et ne figurent pas dans la transcription.

La barre contient les options **Couper le micro** et **Terminer**. Dites au revoir et la conversation se termine automatiquement. Une conversation dure jusqu’à 10 minutes, avec un compte à rebours pendant la dernière minute. Recommencez pour continuer.

## Parcourir toutes vos tâches à l’oral

Appuyez sur **Parler** dans la barre latérale (dans le menu sur téléphone). The Machine vous indique combien de tâches sont en attente, puis parcourt une par une celles de **Pour vous**, dans l’ordre de votre liste. Elle vous prévient quand une tâche marquée **En préparation…** est prête.

La fonction Parler a sa propre page : la tâche en cours s’affiche en haut, avec son brouillon et l’option **Ouvrir le chat**.

Demandez-lui de lire un brouillon, de le modifier, de mettre la tâche en attente, de la marquer comme faite ou de passer à la suivante. Ce que vous dites au sujet d’une tâche est ajouté à son chat. Elle vous signale les nouvelles tâches pendant une pause. Dites « ajoute une tâche pour… » pour en ajouter une sans perdre votre place.

Posez une question sur une personne, une organisation, un projet, une réunion ou une promesse : elle cherche l’information et vous l’affiche. Elle peut aussi écarter, renommer ou rouvrir des tâches, y compris celles marquées **Fait / écarté**. Pour toute autre demande, elle transmet la question au chat d’une nouvelle tâche et vous donne la réponse.

Elle se souvient de vos conversations précédentes avec elle. Demandez « qu’est-ce que j’ai décidé pour la rencontre hors site ? » : elle vous répond et vous indique quand vous l’avez dit. Cette fonction est disponible uniquement avec Parler dans la barre latérale.

Vous pouvez consulter d’autres pages pendant ce temps : la barre reste en bas, et **Parler** vous ramène à la conversation. Celle-ci dure jusqu’à 30 minutes. Elle continue en arrière-plan sur ordinateur et sur Android. Sur iPhone, elle s’arrête quand l’application quitte l’écran.

## Faire des demandes et envoyer avec votre accord

Demandez quelque chose, par exemple « rédige une réponse pour dire que jeudi me convient », et The Machine transmet votre demande au chat de la tâche, comme si vous l’aviez saisie. Le chat suit ses règles habituelles.

Le chat peut aussi chercher des informations, comme les horaires d’ouverture d’un magasin. Il vous indique qu’il cherche et vous pouvez continuer à parler. Quand la réponse est prête, The Machine vous la donne et vous indique où elle l’a trouvée.

Pour envoyer un brouillon, dites-le. The Machine le lit à voix haute (le destinataire, l’objet et le texte), puis vous demande, par exemple : « Envoyer cette réponse à Sam par e-mail ? ». Vous pouvez garder votre téléphone dans votre poche. Répondez clairement oui, par exemple « oui, envoie-la », et le brouillon est envoyé.

- The Machine envoie exactement le brouillon qu’elle a lu. Si le brouillon change, elle le relit et vous redemande votre accord. Une question sans réponse expire au bout de 3 minutes.
- Sans oui clair, rien n’est envoyé.
- Elle ne relit pas un brouillon que vous avez déjà vu ou entendu. Elle demande seulement, par exemple : « L’envoyer à Pat ? ».
- Dites « envoie toutes celles qui sont prêtes » : elle nomme tout le monde dans une seule question. Un seul oui les envoie toutes.
- Après votre accord, Parler affiche **Annuler** avec un compte à rebours. Appuyez dessus, ou dites « annule » ou « attends ».
- Une fois le brouillon envoyé, Parler dit « Envoyé. » et la tâche indique **Envoyé à** cette personne, avec l’heure. Si l’envoi a échoué, Parler vous en explique la raison. Demandez « c’est envoyé ? » quand vous le souhaitez : la fonction vérifie, elle ne devine jamais.

Vous pouvez aussi appuyer sur **Approuver**.

Dites « fais-le » pour lancer The Machine sur la tâche, comme avec **Faire**. Dites « signaler un bug » pour envoyer un rapport de bug, comme avec **Signaler un bug** dans Aide.

## Choisir une voix

Dans **Paramètres**, puis **Général**, sous **Saisie vocale**, choisissez une **Voix** et appuyez sur Lecture pour l’écouter. **Cedar** est la voix par défaut. La voix Cove de ChatGPT n’est pas disponible.

## Une trace dans le chat

Tout ce qui est dit est ajouté au chat de la tâche, sous une ligne **Conversation en direct**, pour que vous puissiez le relire plus tard.

## Conditions requises

Parler en direct utilise la voix d’OpenAI. Votre Machine doit donc disposer de l’un des éléments suivants :

- Une connexion à ChatGPT : incluse dans les forfaits qui la proposent.
- Une clé API OpenAI : OpenAI facture à la minute, et la barre vous l’indique. Si votre Machine dispose des deux, elle utilise la clé.

**Paramètres**, **Général**, **Saisie vocale** vous indique si Parler en direct est prêt. Sans OpenAI, l’icône onde n’apparaît pas. L’audio passe directement de votre navigateur à OpenAI.

## En cas de problème

- **Le micro est bloqué** : autorisez l’accès au micro pour ce site dans les paramètres de votre navigateur.
- **Le micro est désactivé pour The Machine** : dans l’application de bureau, activez-le dans les paramètres de votre ordinateur. Sur Mac : Réglages Système, Confidentialité et sécurité, Microphone.
- **Le micro n’a pas pu démarrer** : une autre application l’utilise peut-être. Fermez cette application et réessayez.
- **Parler en direct n’a pas pu démarrer** : vérifiez votre connexion à ChatGPT ou votre clé OpenAI, puis réessayez.
- **Le démarrage de Parler a pris trop de temps** ou l’IA de votre Machine **ne répond pas** : réessayez dans une minute.
- **Parler en direct a perdu la connexion** : recommencez. Ce qui a été dit reste dans le chat.
- Si la fonction indique qu’elle ne comprend pas vos paroles, vérifiez votre micro ou saisissez votre message dans le chat.
