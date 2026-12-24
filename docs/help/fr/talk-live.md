---
title: Parler en direct
area: cards
summary: Une conversation vocale avec The Machine au sujet d’une tâche, avec la voix d’OpenAI. Elle se déroule dans le chat de la tâche et n’envoie un brouillon qu’après votre accord.
covers: talk-live
code: machine/talk_live.py, machine/gpt_live.py, helpers/talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: 30b3d0a0ded33ef8
---
## Lancer une conversation

Dans le chat d’une tâche, appuyez sur l’onde à côté du micro et autorisez l’accès au micro si demandé. Quand la barre affiche **En direct**, parlez comme au téléphone. The Machine vous répond à voix haute. Parlez par-dessus pour l’interrompre.

Elle connaît cette tâche : ses messages, son brouillon et son chat. Elle peut aussi consulter vos autres tâches. Dites « marquer comme fait », « mettre en attente jusqu’à demain, 9 h » ou « pas nécessaire », et elle le fait. Dites « non, pas ça » juste après pour annuler. Les heures suivent le fuseau horaire défini dans vos [Heures de travail](work-hours.md).

Elle écoute dans la langue de l’application et dans celles indiquées par votre navigateur. Les toux, les bruits et les autres langues ne reçoivent pas de réponse et ne figurent pas dans la transcription.

La barre contient **Couper le micro** et **Terminer**. Dites au revoir pour mettre fin à la conversation. Elle dure jusqu’à 10 minutes, avec un compte à rebours pendant la dernière minute. Recommencez pour continuer.

## Parcourir toutes vos tâches à l’oral

Appuyez sur **Parler** dans la barre latérale, ou dans le menu sur un téléphone. The Machine vous indique combien de tâches sont en attente, puis traite les tâches **Pour vous** une par une, dans l’ordre de votre liste. Elle vous prévient quand une tâche marquée **En préparation…** est prête.

Parler s’ouvre sur sa propre page : la tâche en cours s’affiche en haut, avec son brouillon et **Ouvrir le chat**.

Demandez-lui de lire un brouillon, de le modifier, de le mettre en attente, de le marquer comme fait ou de passer à la tâche suivante. Ce que vous dites à propos d’une tâche est ajouté à son chat. Elle mentionne les nouvelles tâches à la prochaine pause. Dites « ajouter une tâche pour… » pour en ajouter une sans perdre votre place.

Pour trier des spams ou des newsletters, elle résume chaque e-mail en quelques mots et vous demande quoi faire. Répondez comme à une personne : « tous en spam », « garder le deuxième » ou « passer » pour le laisser de côté. Elle récapitule vos choix et ne les enregistre qu’après un oui clair, par exemple **Enregistrer les choix**. Rien ne change avant cela.

Pour une étape qu’elle ne peut pas effectuer à l’oral, comme Conserver ou Annuler pour des abonnements, se connecter ou copier un brouillon, elle vous indique qu’il faut passer par l’écran, puis continue. Marquer comme fait et mettre en attente restent possibles.

Posez une question sur une personne, une organisation, un projet, une réunion ou une promesse : elle cherche l’information et vous l’affiche. Elle peut lire ce qui précède et suit un message, ou lister des messages par expéditeur et par date. Elle peut aussi écarter, renommer ou rouvrir des tâches, y compris celles marquées **Fait / écarté**. Pour toute autre demande, elle la transmet au chat d’une nouvelle tâche et vous donne la réponse.

Elle se souvient de vos conversations précédentes. Demandez « qu’avais-je décidé pour la rencontre hors site ? » : elle vous répond et vous indique quand vous l’avez dit. Seule la fonction Parler dans la barre latérale le permet.

Vous pouvez consulter d’autres pages entre-temps : la barre reste en bas, et **Parler** vous ramène à la conversation. Celle-ci dure jusqu’à 30 minutes. Elle continue en arrière-plan sur ordinateur et Android. Sur iPhone, elle s’arrête quand l’application n’est plus à l’écran.

Actualiser ou fermer la page met fin à la conversation. Si elle est toujours ouverte sur un autre appareil, choisissez **L’arrêter et commencer ici**.

## Sur votre montre

Sur une montre Wear OS jumelée, **Parler** sur l’écran principal, la vignette **Parler** ou le bouton assistant de la montre (après ses [réponses instantanées](wear-os.md#instant-answers)) lance la fonction Parler complète de la barre latérale. Elle parcourt les tâches **Pour vous** une par une, gère les brouillons, les recherches, les conversations précédentes, les demandes « fais-le » et « signaler un bug ». Ouvrir une tâche sur la montre propose aussi **Parler**, uniquement pour cette tâche.

Le son passe par le micro et le haut-parleur de la montre, ou par les écouteurs Bluetooth connectés, s’il y en a. La session en direct fonctionne dans l’application du téléphone jumelé. Si le téléphone n’est pas connecté, la montre affiche **Téléphone non connecté** et ne démarre pas.

Parler sur la montre ne compte pas comme la consultation d’un brouillon à l’écran. Pour en lire un vous-même, ouvrez-le sur votre téléphone ou votre ordinateur.

Les règles d’envoi sont exactement les mêmes : les brouillons sont lus en entier, avec chaque Cc, Bcc, objet, fichier et texte. Un oui clair est nécessaire, **Annuler** affiche un compte à rebours sur l’écran de la montre et à l’oral, et les brouillons trop longs doivent être traités à l’écran. La montre affiche **En direct**, la tâche en cours, **Couper le micro**, **Terminer** et le compte à rebours de la dernière minute. La conversation continue écran éteint et se termine quand vous dites au revoir. Consultez l’article sur l’[Application pour montre Wear OS](wear-os.md).

## Faire des demandes et envoyer après accord

Demandez quelque chose, par exemple « rédige une réponse pour dire que jeudi me convient », et The Machine transmet votre demande au chat de la tâche, comme si vous l’aviez saisie. Le chat suit ses règles habituelles.

Le chat peut aussi chercher des informations, comme les horaires d’ouverture d’un magasin. Il indique qu’il est en train de chercher et vous pouvez continuer à parler. Quand la réponse est prête, The Machine vous la donne et vous indique où elle l’a trouvée.

Pour envoyer un brouillon, dites-le. The Machine le lit à voix haute (destinataire, chaque Cc et Bcc, objet, fichiers et texte), puis vous demande, par exemple : « Envoyer cette réponse à Sam par e-mail ? ». Vous pouvez garder votre téléphone dans votre poche. Donnez un accord clair, par exemple « oui, envoie », et le brouillon est envoyé.

- Elle envoie exactement le brouillon qu’elle a lu. Si elle a oublié une personne, un Cc ou un Bcc, un fichier, un montant, un « ne… pas » ou la destination d’un lien, rien n’est envoyé et elle vous indique ce qui manque. Après deux oublis, le brouillon reste à l’écran. Si le brouillon change, elle le relit et vous redemande votre accord.
- Si un brouillon est trop long à lire à voix haute (plus de 4 000 caractères ou plus de 20 personnes), il reste à l’écran. Une question sans réponse après 3 minutes expire.
- Sans oui clair, rien n’est envoyé.
- Si vous avez déjà vu ou entendu un brouillon, elle ne le relit pas. Elle demande simplement, par exemple : « L’envoyer à Pat ? ».
- La même règle s’applique aux autres étapes d’une tâche : ajouter des événements, inviter des personnes ou modifier un ticket Linear. Parler vous indique ce qui va se passer, et un seul oui peut confirmer plusieurs actions.
- Demandez « qu’est-ce que j’ai envoyé ? » pour entendre le message envoyé.
- Certaines actions nécessitent encore l’écran, comme se connecter, envoyer un formulaire ou transmettre une tâche à un collègue. Parler vous le signale d’abord, et le bouton se trouve sur la carte de la tâche.
- Dites « envoie tous ceux qui sont prêts » : elle nomme tous les destinataires dans une seule question. Un oui les envoie tous.
- Après votre accord, Parler affiche **Annuler** avec un compte à rebours. Appuyez dessus ou dites « annuler » ou « attendez ».
- Une fois le message envoyé, Parler dit « Envoyé. » et la tâche affiche **Envoyé à** cette personne, avec l’heure. Si l’envoi a échoué, Parler vous en donne la raison. Demandez « est-ce envoyé ? » à tout moment : elle vérifie et ne devine jamais.

Vous pouvez aussi appuyer sur **Approuver**.

Dites « fais-le » pour lancer The Machine sur la tâche, comme avec **Faire**. Dites « signaler un bug » pour envoyer un rapport de bug, comme avec **Signaler un bug** dans l’aide.

## Choisir une voix

Dans **Paramètres**, **Général**, sous **Saisie vocale**, choisissez une **Voix** et appuyez sur lecture pour l’écouter. **Cedar** est la voix par défaut. La voix Cove de ChatGPT n’est pas disponible.

## Une trace dans le chat

Tout ce qui est dit est ajouté au chat de la tâche, sous une ligne **Conversation en direct**, pour que vous puissiez le relire plus tard.

**S’entraîner à l’oral** sur un briefing de réunion (une version préliminaire, désactivée par défaut) permet de s’exercer avec un interlocuteur simulé. Rien n’est conservé et la fonction ne peut ni faire de recherches ni envoyer de messages ([Agenda](calendar.md)).

## Ce qu’il vous faut

Parler en direct utilise la voix d’OpenAI. Votre Machine doit donc disposer de l’un des éléments suivants :

- Un compte ChatGPT : inclus dans les offres qui le proposent.
- Une clé API OpenAI : OpenAI facture à la minute, et la barre vous l’indique. Si vous disposez des deux, votre Machine utilise la clé.

Dans **Paramètres**, **Général**, **Saisie vocale**, vous pouvez vérifier si Parler en direct est prêt. Sans OpenAI, l’onde ne s’affiche pas. Le son est transmis directement de votre navigateur à OpenAI.

## En cas de problème

- **Le micro est bloqué** : autorisez le micro pour ce site dans les paramètres de votre navigateur.
- **Le micro est désactivé pour The Machine** : dans l’application de bureau, activez-le dans les paramètres de votre ordinateur. Sur Mac : Réglages Système, Confidentialité et sécurité, Microphone.
- **Impossible de démarrer le micro** : une autre application l’utilise peut-être. Fermez-la et réessayez.
- **Impossible de démarrer Parler en direct** : vérifiez votre connexion à ChatGPT ou votre clé OpenAI, puis réessayez.
- **Le démarrage de Parler prend trop de temps** ou **l’IA de votre Machine ne répond pas** : réessayez dans une minute.
- **Parler en direct a perdu la connexion** : relancez la conversation. Ce qui a été dit reste dans le chat.
- Si elle indique qu’elle ne comprend pas ce que vous dites, vérifiez votre micro ou écrivez dans le chat.
