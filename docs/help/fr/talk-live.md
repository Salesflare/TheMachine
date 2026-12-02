---
title: Parler en direct
area: cards
summary: Une conversation à voix haute avec The Machine au sujet d’une tâche, avec la voix d’OpenAI. Elle se déroule dans le chat de la tâche et n’envoie un brouillon qu’après votre accord.
covers: talk-live
code: talk_live.py, talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: c29de216450f0302
---
## Lancer une conversation

Dans le chat d’une tâche, touchez l’onde à côté du micro et autorisez l’accès au micro si la demande s’affiche. Quand la barre indique **En direct**, parlez comme au téléphone. The Machine vous répond à voix haute. Parlez par-dessus pour l’interrompre.

Elle connaît cette tâche : ses messages, son brouillon et son chat. Elle peut aussi consulter vos autres tâches. Dites « marquer comme fait », « mettre en attente jusqu’à demain à 9 h » ou « pas nécessaire », et elle s’en charge. Dites « non, pas ça » juste après pour annuler. Les heures suivent le fuseau horaire de vos [Heures de travail](work-hours.md).

Elle écoute dans la langue de l’application et dans celles indiquées par votre navigateur. Les toux, le bruit et les autres langues ne reçoivent aucune réponse et n’apparaissent pas dans la transcription.

La barre contient **Couper le micro** et **Terminer**. Dites au revoir pour mettre fin à la conversation. Une conversation dure jusqu’à 10 minutes, avec un compte à rebours pendant la dernière minute. Recommencez pour continuer.

## Parler de toutes vos tâches

Touchez **Parler** dans la barre latérale (ou dans le menu sur un téléphone). The Machine vous indique combien de tâches sont en attente, puis traite une par une celles de la section **Pour vous**, dans l’ordre de la liste. Elle vous prévient lorsqu’une tâche marquée **En préparation…** est prête.

Parler s’ouvre sur sa propre page : la tâche en cours apparaît en haut, avec son brouillon et **Ouvrir le chat**.

Demandez-lui de lire un brouillon, de le modifier, de le mettre en attente, de le marquer comme fait ou de passer à la tâche suivante. Ce que vous dites au sujet d’une tâche apparaît dans son chat. Elle signale les nouvelles tâches pendant une pause. Dites « ajouter une tâche pour… » pour en ajouter une sans perdre votre place.

Posez une question sur une personne, une organisation, un projet, une réunion ou une promesse : elle fera une recherche et vous montrera les résultats. Elle peut aussi écarter, renommer ou rouvrir des tâches, y compris celles de la section **Fait / écarté**. Pour toute autre question, elle la transmet au chat d’une nouvelle tâche et vous donne la réponse.

Elle se souvient de vos conversations précédentes avec elle. Demandez « qu’ai-je décidé au sujet de la rencontre hors site ? » et elle vous répondra, avec la date à laquelle vous l’avez dit. Seule la fonction Parler de la barre latérale le permet.

Vous pouvez consulter d’autres pages pendant ce temps : la barre reste en bas, et **Parler** vous ramène à la conversation. Celle-ci dure jusqu’à 30 minutes. Elle continue en arrière-plan sur les ordinateurs et les appareils Android. Sur iPhone, elle s’arrête lorsque l’application n’est plus à l’écran.

## Demander des choses et envoyer avec votre accord

Demandez quelque chose, par exemple « rédige une réponse pour dire que jeudi me convient », et The Machine transmet votre demande au chat de la tâche comme si vous l’aviez saisie. Le chat suit ses règles habituelles.

Le chat peut aussi faire des recherches, par exemple sur les horaires d’ouverture d’un magasin. Il vous indique qu’il est en train de chercher, et vous pouvez continuer à parler. Quand la réponse est prête, The Machine vous la donne et vous indique où elle l’a trouvée.

Pour envoyer un brouillon, dites-le. The Machine le lit à voix haute (le destinataire, toutes les personnes en Cc et Cci, l’objet, les fichiers et le texte), puis demande, par exemple : « Envoyer cette réponse à Sam par e-mail ? ». Vous pouvez garder votre téléphone dans votre poche. Répondez clairement oui, par exemple « oui, envoie-le », et le brouillon est envoyé.

- Elle envoie exactement le brouillon qu’elle a lu. Si elle a omis une personne, un destinataire en Cc ou Cci, un fichier, un montant, un « pas » ou la destination d’un lien, rien n’est envoyé et elle vous indique ce qui manque. Si elle omet quelque chose deux fois, le brouillon reste à l’écran. Si le brouillon change, elle le lit et vous demande à nouveau votre accord.
- Si un brouillon est trop long à lire à voix haute (plus de 4 000 caractères ou plus de 20 personnes), il reste à l’écran. Une question sans réponse au bout de 3 minutes expire.
- Sans oui clair, rien n’est envoyé.
- Elle ne relit pas un brouillon que vous avez déjà vu ou entendu. Elle demande simplement, par exemple : « L’envoyer à Pat ? ».
- Dites « envoie tous ceux qui sont prêts » et elle nommera tous les destinataires dans une seule question. Un seul oui les envoie tous.
- Après votre accord, Parler affiche **Annuler** avec un compte à rebours. Touchez ce bouton ou dites « annuler » ou « attends ».
- Une fois le message envoyé, Parler indique « Envoyé. » et la tâche affiche **Envoyé à** cette personne, avec l’heure. En cas d’échec, Parler vous en explique la raison. Demandez « est-ce que c’est envoyé ? » à tout moment : elle vérifie et ne devine jamais.

Vous pouvez aussi toucher **Approuver**.

Dites « fais-le » pour lancer The Machine sur la tâche, comme avec **Faire**. Dites « signaler un bug » pour envoyer un rapport de bug, comme avec **Signaler un bug** dans Aide.

## Choisir une voix

Dans **Paramètres**, **Général**, sous **Saisie vocale**, choisissez une **Voix** et touchez Lecture pour l’écouter. **Cedar** est la voix par défaut. La voix Cove de ChatGPT n’est pas disponible.

## Une trace dans le chat

Tout ce qui est dit apparaît dans le chat de la tâche, sous la ligne **Conversation en direct**, pour que vous puissiez le relire plus tard.

## Ce qu’il vous faut

Parler en direct utilise la voix d’OpenAI. Votre Machine doit donc disposer de l’un des éléments suivants :

- Une connexion à ChatGPT : incluse dans les forfaits qui la proposent.
- Une clé API OpenAI : OpenAI facture chaque minute d’utilisation, et la barre vous l’indique. Si vous disposez des deux, votre Machine utilise la clé.

**Paramètres**, **Général**, **Saisie vocale** indique si Parler en direct est prêt. Sans OpenAI, l’onde ne s’affiche pas. L’audio passe directement de votre navigateur à OpenAI.

## En cas de problème

- **Le micro est bloqué** : autorisez l’accès au micro pour ce site dans les paramètres de votre navigateur.
- **Le micro est désactivé pour The Machine** : dans l’application de bureau, activez-le dans les paramètres de votre ordinateur. Sur Mac : Réglages Système, Confidentialité et sécurité, Microphone.
- **Le micro n’a pas pu démarrer** : une autre application l’utilise peut-être. Fermez cette application et réessayez.
- **Parler en direct n’a pas pu démarrer** : vérifiez votre connexion à ChatGPT ou votre clé OpenAI, puis réessayez.
- **Le démarrage de Parler a pris trop de temps** ou **l’IA de votre Machine ne répond pas** : réessayez dans une minute.
- **Parler en direct a perdu la connexion** : recommencez. Ce qui a été dit reste dans le chat.
- Si elle vous dit qu’elle n’arrive pas à comprendre vos paroles, vérifiez votre micro ou écrivez dans le chat.
