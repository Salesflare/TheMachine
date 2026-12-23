---
title: Parler en direct
area: cards
summary: Une conversation orale avec The Machine au sujet d’une tâche, grâce à la voix d’OpenAI. Elle se déroule dans le chat de la tâche et n’envoie un brouillon qu’après votre accord.
covers: talk-live
code: talk_live.py, machine/gpt_live.py, helpers/talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: bd93e33210c14fbd
---
## Lancer une conversation

Dans le chat d’une tâche, touchez l’onde à côté du micro et autorisez l’accès au micro si le navigateur le demande. Quand la barre affiche **En direct**, parlez comme au téléphone. The Machine vous répond à voix haute. Parlez par-dessus pour l’interrompre.

Elle connaît cette tâche : ses messages, son brouillon et son chat. Elle peut aussi consulter vos autres tâches. Dites « marque ça comme fait », « mets-la en attente jusqu’à demain à 9 h » ou « pas nécessaire » et elle s’en charge. Dites « non, pas ça » juste après pour annuler. Les heures suivent le fuseau horaire de vos [Heures de travail](work-hours.md).

Elle comprend la langue de l’application et les langues répertoriées par votre navigateur. Les toux, le bruit et les autres langues ne reçoivent pas de réponse et ne figurent pas dans la transcription.

La barre contient les commandes **Couper le micro** et **Terminer**. Dites au revoir pour mettre fin à la conversation. Elle dure jusqu’à 10 minutes, avec un compte à rebours pendant la dernière minute. Relancez-la pour continuer.

## Parler de toutes vos tâches

Touchez **Parler** dans la barre latérale, ou dans le menu sur un téléphone. The Machine vous indique le nombre de tâches en attente, puis traite une par une celles de **Pour vous**, dans l’ordre où elles apparaissent dans votre liste. Elle vous prévient lorsqu’une tâche marquée **En préparation…** est prête.

Parler a sa propre page : la tâche en cours s’affiche en haut, avec son brouillon et **Ouvrir le chat**.

Demandez-lui de lire un brouillon, de le modifier, de le mettre en attente, de le marquer comme fait ou de passer à la tâche suivante. Ce que vous dites au sujet d’une tâche est ajouté à son chat. Elle mentionne les nouvelles tâches pendant une pause. Dites « ajoute une tâche pour… » pour en ajouter une sans perdre votre place.

Pour trier des spams ou des newsletters, elle nomme chaque e-mail en quelques mots et vous demande quoi faire. Répondez comme vous le feriez à quelqu’un : « tous les spams », « garde le deuxième » ou « passer » pour le laisser de côté. Elle vous relit vos choix et ne les enregistre qu’après un oui sans équivoque, par exemple en touchant **Enregistrer les choix**. Rien ne change avant cela.

Pour une action impossible à effectuer à la voix, comme Conserver ou Annuler pour un abonnement, se connecter ou copier un brouillon, elle vous indique qu’il faut passer par l’écran, puis continue. Vous pouvez toujours marquer une tâche comme faite ou la mettre en attente.

Posez une question sur une personne, une organisation, un projet, une réunion ou une promesse : elle fait une recherche et vous montre le résultat. Elle peut lire les messages qui précèdent ou suivent un message, ou répertorier les messages par expéditeur et par date. Elle peut aussi écarter, renommer ou rouvrir des tâches, y compris celles qui figurent dans **Fait / écarté**. Pour toute autre question, elle la transmet au chat d’une nouvelle tâche et vous donne la réponse.

Elle se souvient de vos conversations précédentes. Demandez « qu’est-ce que j’ai décidé pour le séminaire ? » : elle vous répond et vous indique quand vous l’avez dit. Seule la fonction Parler de la barre latérale permet de le faire.

Vous pouvez consulter d’autres pages en attendant : la barre reste en bas et **Parler** vous ramène à la conversation. Celle-ci dure jusqu’à 30 minutes. Elle continue en arrière-plan sur les ordinateurs et les appareils Android. Sur iPhone, elle s’arrête lorsque vous quittez l’application.

Actualiser ou fermer la page met fin à la conversation. Si elle est toujours ouverte sur un autre appareil, choisissez **L’arrêter et commencer ici**.

## Sur votre montre

Sur une montre Wear OS jumelée, **Parler** sur l’écran principal, la tuile **Parler** ou le bouton d’assistante de la montre, après un appui prolongé (après ses [réponses instantanées](wear-os.md#instant-answers)), lance la fonction Parler complète de la barre latérale. Elle parcourt **Pour vous** tâche par tâche et gère les brouillons, les recherches, les conversations précédentes, les demandes « fais-le » et les signalements de bug. Ouvrir une tâche sur la montre propose aussi **Parler**, pour cette tâche uniquement.

Le son passe par le micro et le haut-parleur de la montre, ou par les écouteurs Bluetooth connectés, s’il y en a. La session en direct fonctionne dans l’application du téléphone jumelé. Si le téléphone n’est pas connecté, la montre affiche **Téléphone non connecté** et ne démarre pas.

Parler sur la montre ne compte pas comme une consultation d’un brouillon à l’écran. Pour lire un brouillon vous-même, ouvrez-le sur votre téléphone ou votre ordinateur.

L’envoi suit exactement les mêmes règles : les brouillons sont lus en entier, avec chaque destinataire en Cc et Cci, l’objet, les fichiers et le texte. Un oui sans équivoque est nécessaire. **Annuler** affiche un compte à rebours sur l’écran de la montre et à la voix, et les brouillons trop longs doivent être traités à l’écran. La montre affiche **En direct**, la tâche en cours, **Couper le micro**, **Terminer** et le compte à rebours de la dernière minute. La conversation continue même lorsque l’écran est éteint et se termine quand vous dites au revoir. Consultez [Application Wear OS pour montre](wear-os.md).

## Demander quelque chose et envoyer après confirmation

Demandez quelque chose, par exemple « rédige une réponse pour dire que jeudi me convient », et The Machine transmet votre demande au chat de la tâche comme si vous l’aviez saisie. Le chat suit ses règles habituelles.

Le chat peut aussi rechercher des informations, comme les horaires d’ouverture d’un magasin. Il vous indique qu’il effectue une recherche, et vous pouvez continuer à parler. Quand la réponse est prête, The Machine vous la donne et vous indique où elle l’a trouvée.

Pour envoyer un brouillon, dites-le. The Machine le lit à voix haute, avec le destinataire, chaque destinataire en Cc et Cci, l’objet, les fichiers et le texte, puis vous demande, par exemple : « Envoyer cette réponse par e-mail à Sam ? ». Vous pouvez garder votre téléphone dans votre poche. Répondez clairement oui, par exemple « oui, envoie-la », et le brouillon est envoyé.

- Elle envoie exactement le brouillon qu’elle a lu. Si elle a oublié une personne, un destinataire en Cc ou Cci, un fichier, un montant, une négation ou la destination d’un lien, rien n’est envoyé et elle vous indique ce qui manquait. Après deux tentatives infructueuses, le brouillon vous attend à l’écran. Si le brouillon change, elle le lit et vous redemande votre accord.
- Si un brouillon est trop long pour être lu à voix haute (plus de 4 000 caractères ou plus de 20 personnes), il vous attend à l’écran. Une question à laquelle vous ne répondez pas dans les 3 minutes expire.
- Sans oui sans équivoque, rien n’est envoyé.
- Un brouillon que vous avez déjà vu ou entendu n’est pas relu. Elle vous demande simplement, par exemple : « L’envoyer à Pat ? ».
- Le même fonctionnement s’applique aux autres étapes d’une tâche : ajouter des événements, inviter des personnes, modifier une tâche Linear. Parler vous indique ce qui va se passer, et un seul oui peut en confirmer plusieurs.
- Demandez « qu’est-ce que j’ai envoyé ? » pour entendre le message envoyé.
- Certaines actions nécessitent toujours l’écran, comme se connecter, envoyer un formulaire ou transmettre une tâche à un collègue. Parler vous le dit d’abord, et le bouton se trouve sur la carte correspondante.
- Dites « envoie tous ceux qui sont prêts » : elle nomme tout le monde dans une seule question. Un oui les envoie tous.
- Après votre accord, Parler affiche **Annuler** avec un compte à rebours. Touchez ce bouton ou dites « annuler » ou « attends ».
- Une fois l’envoi effectué, Parler indique « Envoyé. » et la tâche affiche **Envoyé à** cette personne, avec l’heure. En cas d’échec, Parler vous en indique la raison. Demandez « est-ce que c’est envoyé ? » à tout moment : elle vérifie, elle ne devine jamais.

Vous pouvez aussi toucher **Approuver**.

Dites « fais-le » pour lancer The Machine sur la tâche, comme avec **Faire**. Dites « signaler un bug » pour envoyer un rapport de bug, comme avec **Signaler un bug** dans l’aide.

## Choisir une voix

Dans **Paramètres**, sous **Général**, dans **Saisie vocale**, choisissez une **Voix** et touchez le bouton de lecture pour l’écouter. **Cedar** est la voix par défaut. La voix Cove de ChatGPT n’est pas disponible.

## Une trace dans le chat

Tout ce qui est dit est ajouté au chat de la tâche, sous une ligne **Conversation en direct**, pour que vous puissiez le relire plus tard.

**S’entraîner à l’oral** sur un briefing de réunion, une fonctionnalité en avant-première désactivée par défaut, est une exception : l’exercice simule un échange avec un interlocuteur, ne conserve rien et ne peut effectuer aucune recherche ni rien envoyer ([Agenda](calendar.md)).

## Ce dont vous avez besoin

Parler en direct utilise la voix d’OpenAI. Votre Machine doit donc disposer de l’un des éléments suivants :

- Un compte ChatGPT : inclus dans les forfaits qui le proposent.
- Une clé API OpenAI : OpenAI vous facture à la minute et la barre vous l’indique. Si vous avez les deux, votre Machine utilise la clé.

Dans **Paramètres**, **Général**, **Saisie vocale** indique si Parler en direct est prêt. Sans OpenAI, l’onde ne s’affiche pas. L’audio passe directement de votre navigateur à OpenAI.

## En cas de problème

- **Le micro est bloqué** : autorisez l’accès au micro pour ce site dans les paramètres de votre navigateur.
- **Le micro est désactivé pour The Machine** : dans l’application de bureau, activez-le dans les paramètres de votre ordinateur. Sur Mac : Réglages Système, Confidentialité et sécurité, Microphone.
- **Impossible de démarrer le micro** : une autre application l’utilise peut-être. Fermez-la et réessayez.
- **Impossible de lancer Parler en direct** : vérifiez votre connexion à ChatGPT ou votre clé OpenAI, puis réessayez.
- **Le démarrage de Parler a pris trop de temps** ou l’IA de votre Machine **ne répond pas** : réessayez dans une minute.
- **Parler en direct a perdu la connexion** : relancez la conversation. Les paroles échangées restent dans le chat.
- Si elle indique qu’elle ne comprend pas ce que vous dites, vérifiez votre micro ou saisissez votre message dans le chat.
