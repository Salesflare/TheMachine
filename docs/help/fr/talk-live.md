---
title: Parler en direct
area: cards
summary: Discutez à voix haute avec The Machine d’une tâche, avec la voix d’OpenAI. La conversation se déroule dans le chat de la tâche, et un brouillon n’est envoyé qu’après votre accord.
covers: talk-live
code: talk_live.py, machine/gpt_live.py, helpers/talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: 78ab1884e9dba467
---
## Commencer une conversation

Dans le chat d’une tâche, touchez l’onde à côté du micro et autorisez l’accès au micro si une demande s’affiche. Quand la barre indique **En direct**, parlez comme au téléphone. The Machine vous répond à voix haute. Parlez par-dessus pour l’interrompre.

Elle connaît cette tâche : ses messages, son brouillon et son chat. Elle peut aussi consulter vos autres tâches. Dites « marque ça comme fait », « mets-la en attente jusqu’à demain à 9 h » ou « pas nécessaire », et elle s’en occupe. Dites « non, pas ça » juste après pour annuler. Les horaires suivent le fuseau horaire de vos [Heures de travail](work-hours.md).

Elle écoute dans la langue de l’application et dans celles répertoriées par votre navigateur. Les toux, le bruit et les autres langues ne reçoivent pas de réponse et n’apparaissent pas dans la transcription.

La barre propose **Couper le micro** et **Terminer**. Dites au revoir pour mettre fin à la conversation. Elle dure jusqu’à 10 minutes, avec un compte à rebours pendant la dernière minute. Recommencez pour continuer.

## Parler de toutes vos tâches

Touchez **Parler** dans la barre latérale (dans le menu sur un téléphone). The Machine indique le nombre de tâches en attente, puis traite une par une celles de **Pour vous**, dans l’ordre affiché dans votre liste. Elle vous indique quand une tâche marquée **En préparation…** est prête.

La conversation a sa propre page : la tâche en cours s’affiche en haut, avec son brouillon et **Ouvrir le chat**.

Demandez-lui de lire un brouillon, de le modifier, de le mettre en attente, de le marquer comme fait ou de passer à la tâche suivante. Ce que vous dites à propos d’une tâche apparaît dans son chat. Elle mentionne les nouvelles tâches lorsqu’il y a une pause. Dites « ajoute une tâche pour… » pour en ajouter une sans perdre votre place.

Pour supprimer des spams ou des newsletters, elle nomme chaque e-mail en quelques mots et vous demande quoi faire. Répondez comme vous le feriez à quelqu’un : « tous les spams », « garde le deuxième » ou « passer » pour le laisser de côté. Elle répète vos choix et ne les enregistre qu’après un oui clair, par exemple en touchant **Enregistrer les choix**. Rien ne change avant ça.

Pour une étape qu’elle ne peut pas effectuer à la voix, comme Conserver ou Annuler un abonnement, une connexion ou un brouillon à copier, elle vous dit qu’il faut passer par l’écran et continue. Vous pouvez quand même marquer une tâche comme faite ou la mettre en attente.

Posez une question sur une personne, une organisation, un projet, une réunion ou une promesse : elle cherche l’information et vous l’affiche. Elle peut lire les messages juste avant et après un message, ou répertorier les messages par expéditeur et par date. Elle peut aussi écarter, renommer ou rouvrir des tâches, y compris celles qui sont dans **Fait / écarté**. Pour toute autre demande, elle la transmet au chat d’une nouvelle tâche et vous donne la réponse.

Elle se souvient de vos conversations précédentes. Demandez « qu’est-ce que j’ai décidé pour le séminaire ? » : elle vous répond et vous indique quand vous l’avez dit. Seule la fonction **Parler** de la barre latérale le permet.

Vous pouvez utiliser d’autres pages entre-temps : la barre reste en bas, et **Parler** vous ramène à la conversation. Celle-ci dure jusqu’à 30 minutes. Elle continue en arrière-plan sur ordinateur et sur Android. Sur iPhone, elle s’arrête quand l’application n’est plus à l’écran.

Actualiser ou fermer la page met fin à la conversation. Si elle est toujours ouverte sur un autre appareil, choisissez **L’arrêter et commencer ici**.

## Sur votre montre

Sur une montre Wear OS associée, **Parler** sur l’écran principal, la tuile **Parler** ou le bouton d’assistant à pression prolongée de la montre (après ses [réponses instantanées](wear-os.md#instant-answers)) lance la fonction Parler complète de la barre latérale. Elle traite les tâches **Pour vous** une par une, gère les brouillons, les recherches, les conversations précédentes, les demandes « fais-le » et « signale un bug ». Ouvrez une tâche sur la montre pour lancer **Parler** à propos de cette tâche uniquement.

Le son passe par le micro et le haut-parleur de la montre, ou par les écouteurs Bluetooth connectés, le cas échéant. La session en direct fonctionne dans l’application du téléphone associé. Si le téléphone n’est pas connecté, la montre affiche **Téléphone non connecté** et ne démarre pas.

Parler sur la montre ne compte pas comme consulter un brouillon à l’écran. Pour le lire vous-même, ouvrez-le sur votre téléphone ou votre ordinateur.

L’envoi suit exactement les mêmes règles : les brouillons sont lus en entier, avec chaque destinataire en Cc et en Cci, l’objet, les fichiers et le texte. Un oui clair est obligatoire. Le compte à rebours **Annuler** s’affiche sur l’écran de la montre et peut aussi être commandé à la voix. Les brouillons trop longs doivent être traités à l’écran. La montre affiche **En direct**, la tâche en cours, **Couper le micro**, **Terminer** et le compte à rebours de la dernière minute. La conversation continue même si l’écran est éteint et prend fin quand vous dites au revoir. Consultez l’[Application Wear OS pour montre](wear-os.md).

## Demander quelque chose et confirmer l’envoi

Demandez quelque chose, par exemple « rédige une réponse pour dire que jeudi me convient », et The Machine transmet votre demande au chat de la tâche comme si vous l’aviez saisie. Le chat suit ses règles habituelles.

Le chat peut aussi rechercher des informations, comme les heures d’ouverture d’un magasin. Il indique qu’il effectue une recherche, et vous pouvez continuer à parler. Quand la réponse est prête, The Machine vous la donne et vous indique où elle l’a trouvée.

Pour envoyer un brouillon, dites-le. The Machine le lit à voix haute (destinataire, chaque personne en Cc et en Cci, objet, fichiers et texte), puis vous demande, par exemple : « Envoyer cette réponse à Sam par e-mail ? ». Vous pouvez garder votre téléphone dans votre poche. Répondez clairement oui, par exemple « oui, envoie-la », pour envoyer le brouillon.

- Elle envoie exactement le brouillon qu’elle a lu. Si elle a omis une personne, un destinataire en Cc ou en Cci, un fichier, un montant, une négation ou la destination d’un lien, rien n’est envoyé et elle vous indique ce qui manque. Si elle omet quelque chose deux fois, le brouillon vous attend à l’écran. Si le brouillon change, elle le relit et vous redemande votre accord.
- Si un brouillon est trop long pour être lu à voix haute (plus de 4,000 caractères ou plus de 20 personnes), il vous attend à l’écran. Une demande à laquelle vous ne répondez pas dans les 3 minutes expire.
- Sans oui clair, rien n’est envoyé.
- Si vous avez déjà vu ou entendu un brouillon, elle ne le relit pas. Elle demande seulement, par exemple : « L’envoyer à Pat ? ».
- La même règle s’applique aux autres étapes d’une tâche : ajouter des événements, inviter des personnes ou envoyer un formulaire. Parler indique ce qui va se passer, et un seul oui peut suffire pour plusieurs actions.
- Demandez « qu’est-ce que j’ai envoyé ? » pour entendre le message envoyé.
- Certaines actions nécessitent encore l’écran, comme se connecter ou transmettre une tâche à un collègue. Parler vous le dit d’abord, et le bouton se trouve sur la carte de la tâche.
- Dites « envoie tous ceux qui sont prêts » : elle nomme tous les destinataires dans une seule question. Un oui suffit pour tout envoyer.
- Après votre accord, Parler affiche **Annuler** avec un compte à rebours. Touchez le bouton, ou dites « annule » ou « attends ».
- Une fois le message envoyé, Parler dit « Envoyé. » et la tâche affiche **Envoyé à**, avec le nom de la personne et l’heure. En cas d’échec, Parler vous en donne la raison. Demandez « est-ce envoyé ? » à tout moment : elle vérifie et ne devine jamais.

Vous pouvez aussi toucher **Approuver**.

Dites « fais-le » pour lancer The Machine sur la tâche, comme avec **Faire**. Dites « signale un bug » pour envoyer un rapport de bug, comme avec **Signaler un bug** dans l’aide.

## Choisir une voix

Dans **Paramètres**, sous **Général**, touchez **Saisie vocale**, choisissez une **Voix**, puis touchez Lecture pour l’écouter. **Cedar** est la voix par défaut. La voix Cove de ChatGPT n’est pas disponible.

## Une trace dans le chat

Tout ce qui est dit apparaît dans le chat de la tâche, sous une ligne **Conversation en direct**, pour pouvoir le relire plus tard.

**S’entraîner à l’oral** sur un briefing de réunion (une version préliminaire, désactivée par défaut) est une exception : la fonction simule l’autre personne, ne conserve rien et ne peut rien rechercher ni envoyer ([Agenda](calendar.md)).

## Conditions requises

Parler en direct utilise la voix d’OpenAI. Votre Machine doit donc disposer de l’un des éléments suivants :

- Une connexion à ChatGPT : incluse dans les offres qui la proposent.
- Une clé API OpenAI : OpenAI facture à la minute, et la barre vous l’indique. Si vous disposez des deux, votre Machine utilise la clé.

Dans **Paramètres**, **Général**, **Saisie vocale** indique si Parler en direct est prêt. Sans OpenAI, l’onde ne s’affiche pas. Le son est envoyé directement de votre navigateur à OpenAI.

## En cas de problème

- **L’accès au micro est bloqué** : autorisez l’accès au micro pour ce site dans les paramètres de votre navigateur.
- **Le micro est désactivé pour The Machine** : dans l’application de bureau, activez-le dans les réglages de votre ordinateur. Sur Mac : Réglages Système, Confidentialité et sécurité, Microphone.
- **Le micro n’a pas pu démarrer** : une autre application l’utilise peut-être. Fermez-la et réessayez.
- **Parler en direct n’a pas pu démarrer** : vérifiez votre connexion à ChatGPT ou votre clé OpenAI, puis réessayez.
- **Parler a mis trop longtemps à démarrer**, ou l’IA de votre Machine **ne répond pas** : réessayez dans une minute.
- **Parler en direct a perdu la connexion** : relancez la conversation. Les propos échangés restent dans le chat.
- Si elle indique qu’elle ne comprend pas ce que vous dites, vérifiez votre micro ou écrivez dans le chat.
