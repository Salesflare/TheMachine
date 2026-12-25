---
title: Parler en direct
area: cards
summary: Une conversation orale avec The Machine à propos d’une tâche, avec la voix d’OpenAI. Elle fonctionne dans le chat de la tâche et n’envoie un brouillon qu’après votre accord.
covers: talk-live
code: machine/talk_live.py, machine/gpt_live.py, helpers/talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: 2a4d5d30276a673f
---
## Commencer une conversation

Dans le chat d’une tâche, touchez l’onde à côté du micro et autorisez l’accès au micro si la demande s’affiche. Quand la barre indique **En direct**, parlez comme au téléphone. The Machine vous répond à voix haute. Parlez par-dessus pour l’interrompre.

Elle connaît cette tâche : ses messages, son brouillon et son chat. Elle peut aussi consulter vos autres tâches. Dites « marque ça comme fait », « mets-la en attente jusqu’à demain à 9 h » ou « pas nécessaire » pour qu’elle le fasse. Dites « non, pas ça » juste après pour annuler. Les heures suivent le fuseau horaire de vos [Heures de travail](work-hours.md).

Elle vous écoute dans la langue de l’application et dans les langues répertoriées par votre navigateur. Sur une Machine hébergée avec la nouvelle voix, elle parle une seule langue, celle définie dans Saisie vocale ou, à défaut, celle de l’application. Demandez-lui de parler une autre langue et elle changera. Les toux, le bruit et les autres langues ne reçoivent pas de réponse et n’apparaissent pas dans la transcription.

La barre contient **Couper le micro** et **Terminer**. Dites au revoir pour mettre fin à la conversation. Elle dure jusqu’à 10 minutes, avec un compte à rebours pendant la dernière minute. Recommencez pour continuer.

## Parler de toutes vos tâches

Touchez **Parler** dans la barre latérale (dans le menu sur un téléphone). The Machine vous indique le nombre de tâches en attente, puis traite une par une celles de **Pour vous**, dans l’ordre affiché dans votre liste. Elle vous prévient quand une tâche marquée **En préparation…** est prête.

Parler a sa propre page : la tâche en cours s’affiche en haut, avec son brouillon et **Ouvrir le chat**. Pendant que votre Machine travaille sur cette tâche, le robot l’affiche en bas, avec l’action en cours juste dessous, par exemple « Rédaction du brouillon ».

Demandez-lui de lire un brouillon, de le modifier, de le mettre en attente, de le marquer comme fait ou de passer à la tâche suivante. Ce que vous dites à propos d’une tâche est ajouté à son chat. Elle mentionne les nouvelles tâches pendant une pause. Dites « ajoute une tâche pour… » pour en ajouter une sans perdre votre place.

Lors du nettoyage de courriers indésirables ou de newsletters, elle nomme chaque e-mail en quelques mots et vous demande quoi faire. Répondez comme vous le feriez à une personne : « tous les indésirables », « garde le deuxième » ou « passer » pour le laisser de côté. Elle répète vos choix et ne les enregistre qu’après un oui sans ambiguïté, par exemple **Enregistrer les choix**. Rien ne change avant cela.

Pour une étape qu’elle ne peut pas effectuer à la voix, comme Conserver ou Annuler pour des abonnements, une connexion ou un brouillon à copier, elle vous indique qu’il faut passer par l’écran, puis continue. Vous pouvez toujours marquer une tâche comme faite ou la mettre en attente.

Posez une question sur une personne, une organisation, un projet, une réunion ou une promesse : elle fait une recherche et vous montre le résultat. Elle peut lire ce qui précède et suit immédiatement un message, ou lister les messages selon leur expéditeur et leur date. Elle peut aussi écarter, renommer ou rouvrir des tâches, y compris celles qui se trouvent dans **Fait / écarté**. Pour toute autre question, elle la transmet au chat d’une nouvelle tâche et vous donne la réponse.

Elle se souvient de vos conversations précédentes. Demandez « qu’est-ce que j’ai décidé pour le séminaire hors site ? » : elle vous répond et vous indique quand vous l’avez dit. Seule la fonction Parler de la barre latérale le permet.

Vous pouvez utiliser d’autres pages en attendant : la barre reste en bas et **Parler** vous ramène à cette page. Cette conversation dure jusqu’à 30 minutes. Elle continue en arrière-plan sur les ordinateurs et les appareils Android. Sur iPhone, elle s’arrête quand vous quittez l’application.

Actualiser ou fermer la page met fin à la conversation. Si elle est toujours ouverte sur un autre appareil, choisissez **L’arrêter et commencer ici**.

## Sur votre montre

Sur une montre Wear OS jumelée, **Parler** sur l’écran principal, la tuile **Parler** ou le bouton de l’assistant de la montre (après ses [réponses instantanées](wear-os.md#instant-answers)) lance la fonction Parler complète de la barre latérale. Elle traite les tâches de **Pour vous** une par une, s’occupe des brouillons, des recherches, des conversations précédentes, des demandes « fais-le » et des signalements de bug. Ouvrir une tâche sur la montre permet aussi de choisir **Parler** pour cette tâche uniquement.

Le son passe par le micro et le haut-parleur de la montre, ou par les écouteurs Bluetooth connectés, le cas échéant. La session en direct fonctionne dans l’application du téléphone jumelé. Si le téléphone n’est pas connecté, la montre affiche **Téléphone non connecté** et ne démarre pas.

Parler sur la montre ne compte pas comme l’affichage d’un brouillon à l’écran. Pour le lire vous-même, ouvrez-le sur votre téléphone ou votre ordinateur.

Les mêmes règles s’appliquent aux envois : les brouillons sont lus en entier, avec chaque destinataire en Cc ou Cci, l’objet, les fichiers et le texte. Votre accord explicite est requis. Le compte à rebours **Annuler** s’affiche sur l’écran de la montre et peut aussi être commandé à la voix. Les brouillons trop longs doivent être traités à l’écran. La montre affiche **En direct**, la tâche en cours, **Couper le micro**, **Terminer** et le compte à rebours de la dernière minute. La conversation continue même lorsque l’écran est éteint et prend fin quand vous dites au revoir. Consultez [Application pour montre Wear OS](wear-os.md).

## Demander des choses et envoyer après confirmation

Demandez quelque chose, par exemple « rédige une réponse pour dire que jeudi me convient », et The Machine transmet votre demande au chat de la tâche comme si vous l’aviez saisie. Le chat applique ses règles habituelles.

Le chat peut aussi chercher des informations, par exemple les horaires d’ouverture d’un magasin. Il vous indique qu’il effectue une recherche, et vous pouvez continuer à parler. Quand la réponse est prête, The Machine vous la donne et vous indique où elle l’a trouvée.

Pour envoyer un brouillon, dites-le. The Machine le lit à voix haute (le destinataire, chaque personne en Cc ou Cci, l’objet, les fichiers et le texte), puis vous demande, par exemple : « Envoyer cette réponse à Sam par e-mail ? ». Vous pouvez garder votre téléphone dans votre poche. Donnez un accord explicite, par exemple « oui, envoie-le », et le brouillon est envoyé.

- Le brouillon envoyé est exactement celui qui a été lu. Si un destinataire, une personne en Cc ou Cci, un fichier, un montant, une négation ou la destination d’un lien a été oublié, rien n’est envoyé et The Machine vous indique ce qui manque. Si elle oublie deux fois, le brouillon vous attend à l’écran. Si le brouillon change, elle le lit et vous redemande votre accord.
- Un brouillon trop long pour être lu à voix haute (plus de 4 000 caractères ou plus de 20 personnes) vous attend à l’écran. Une demande à laquelle vous ne répondez pas dans les 3 minutes expire.
- Sans accord explicite, rien n’est envoyé.
- Un brouillon que vous avez déjà vu ou entendu n’est pas lu une deuxième fois. The Machine vous demande simplement, par exemple : « L’envoyer à Pat ? ».
- Le même fonctionnement s’applique aux autres étapes d’une tâche : ajouter des événements, inviter des personnes ou modifier une tâche Linear. Parler vous indique ce qui va se passer, et un seul oui peut valider plusieurs actions.
- « Qu’est-ce que j’ai envoyé ? » permet d’entendre le message envoyé.
- Certaines opérations nécessitent toujours l’écran, comme se connecter, envoyer un formulaire ou transmettre une tâche à un collègue. Parler vous le dit d’abord et le bouton se trouve sur la carte correspondante.
- Dites « envoie toutes celles qui sont prêtes » : The Machine nomme tous les destinataires dans une seule question. Un seul oui les envoie toutes.
- Après votre accord, Parler affiche **Annuler** avec un compte à rebours. Touchez ce bouton ou dites « annuler » ou « attends ».
- Une fois l’envoi effectué, Parler dit « Envoyé. » et la tâche affiche **Envoyé à** cette personne, avec l’heure. En cas d’échec, Parler vous en indique la raison. Demandez « est-ce que c’est envoyé ? » à tout moment : la réponse est vérifiée, jamais devinée.

Vous pouvez aussi toucher **Approuver**.

Dites « fais-le » pour lancer The Machine sur la tâche, comme avec **Faire**. Dites « signaler un bug » pour envoyer un rapport de bug, comme avec **Signaler un bug** dans Aide.

## Choisir une voix

Dans **Paramètres**, **Général**, sous **Saisie vocale**, choisissez une **Voix** et touchez Lecture pour l’écouter. **Cedar** est la voix par défaut. La voix Cove de ChatGPT n’est pas disponible.

## Une trace dans le chat

Tout ce qui est dit est ajouté au chat de la tâche, sous une ligne **Conversation en direct**, pour pouvoir le relire plus tard.

**S’entraîner à l’oral** sur un briefing de réunion (une préversion précoce, désactivée par défaut) permet de s’exercer avec un interlocuteur simulé. Rien n’est conservé et aucune recherche ni aucun envoi n’est possible ([Agenda](calendar.md)).

## Ce qu’il vous faut

Parler en direct utilise la voix d’OpenAI. Votre Machine doit donc disposer de l’un des éléments suivants :

- Une connexion à ChatGPT : incluse dans les forfaits qui la proposent.
- Une clé API OpenAI : OpenAI vous facture à la minute et la barre vous l’indique. Si vous disposez des deux, votre Machine utilise la clé.

**Paramètres**, **Général**, **Saisie vocale** indique si Parler en direct est prêt. Sans OpenAI, l’icône en forme d’onde ne s’affiche pas. Le son passe directement de votre navigateur à OpenAI.

## En cas de problème

- **Le micro est bloqué** : autorisez l’accès au micro pour ce site dans les paramètres de votre navigateur.
- **Le micro est désactivé pour The Machine** : dans l’application de bureau, activez-le dans les paramètres de votre ordinateur. Sur Mac : Réglages Système, Confidentialité et sécurité, Microphone.
- **Impossible de démarrer le micro** : une autre application l’utilise peut-être. Fermez cette application et réessayez.
- **Impossible de lancer Parler en direct** : vérifiez votre connexion à ChatGPT ou votre clé OpenAI, puis réessayez.
- **Le démarrage de Parler a pris trop de temps**, ou l’IA de votre Machine **ne répond pas** : réessayez dans une minute.
- **La connexion à Parler en direct a été perdue** : recommencez. Ce qui a été dit reste dans le chat.
- Si elle indique qu’elle ne comprend pas ce que vous dites, vérifiez votre micro ou écrivez dans le chat.
