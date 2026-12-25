---
title: Parler en direct
area: cards
summary: Une conversation orale avec The Machine au sujet d’une tâche, avec la voix d’OpenAI. Elle se déroule dans le chat de la tâche et n’envoie un brouillon qu’après votre accord.
covers: talk-live
code: machine/talk_live.py, machine/gpt_live.py, helpers/talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: 8338f471c129780a
---
## Commencer une conversation

Dans le chat d’une tâche, appuyez sur l’onde à côté du micro et autorisez l’accès au microphone si nécessaire. Quand la barre affiche **En direct**, parlez comme au téléphone. The Machine vous répond à voix haute. Parlez par-dessus elle pour l’interrompre.

Elle connaît cette tâche : ses messages, son brouillon et son chat. Elle peut aussi consulter vos autres tâches. Dites « marque ça comme fait », « mets-le en attente jusqu’à demain à 9 h » ou « pas nécessaire », et elle s’en charge. Dites « non, pas ça » juste après pour annuler. Les heures suivent le fuseau horaire de vos [Heures de travail](work-hours.md).

Elle écoute dans la langue de l’application et dans les langues indiquées par votre navigateur. Sur une Machine hébergée avec la nouvelle voix, elle parle une seule langue : celle définie pour la Saisie vocale, ou celle de l’application si aucune n’est définie. Demandez-lui de parler une autre langue et elle changera. Les toux, les bruits et les autres langues n’obtiennent aucune réponse et ne figurent pas dans la transcription.

La barre contient les boutons **Couper le micro** et **Terminer**. Dites au revoir pour terminer automatiquement. Une conversation dure jusqu’à 10 minutes, avec un compte à rebours pendant la dernière minute. Recommencez pour continuer.

## Parcourir toutes vos tâches à l’oral

Appuyez sur **Parler** dans la barre latérale, ou dans le menu sur un téléphone. The Machine vous indique combien de tâches sont en attente, puis parcourt les tâches de **Pour vous** une par une, dans l’ordre de votre liste. Elle vous indique quand une tâche **En préparation…** est prête.

La conversation a sa propre page : la tâche en cours s’affiche en haut, avec son brouillon et **Ouvrir le chat**. Pendant que votre Machine travaille sur cette tâche, le robot l’affiche en bas, avec ce qu’elle fait juste dessous, par exemple « Rédaction du brouillon ».

Demandez-lui de lire un brouillon, de le modifier, de le mettre en attente, de le marquer comme fait ou de passer à la tâche suivante. Ce que vous dites au sujet d’une tâche est ajouté à son chat. Elle mentionne les nouvelles tâches pendant une pause. Dites « ajoute une tâche pour… » pour en ajouter une sans perdre votre place.

Lors du nettoyage des spams ou des newsletters, elle nomme chaque e-mail en quelques mots et vous demande quoi faire. Répondez comme à une personne : « tous les spams », « garde le deuxième » ou « passer » pour le laisser de côté. Elle vous répète vos choix et ne les enregistre qu’après un oui sans équivoque, par exemple en appuyant sur **Enregistrer les choix**. Rien ne change avant cela.

Pour une étape qu’elle ne peut pas effectuer à l’oral, comme Conserver ou Annuler un abonnement, se connecter ou copier un brouillon, elle vous indique qu’il faut passer par l’écran, puis continue. Vous pouvez toujours marquer une tâche comme faite ou la mettre en attente.

Posez une question sur une personne, une organisation, un projet, une réunion ou une promesse : elle recherche l’information et vous l’affiche. Elle peut lire les messages qui précèdent et suivent un message, ou répertorier les messages selon leur expéditeur et leur date. Elle peut aussi écarter, renommer ou rouvrir des tâches, y compris celles qui se trouvent dans **Fait / écarté**. Pour toute autre question, elle la transmet au chat d’une nouvelle tâche et vous communique la réponse.

Elle se souvient de vos conversations précédentes avec elle. Demandez « qu’est-ce que j’ai décidé pour le séminaire ? » et elle vous répond, en vous indiquant quand vous l’avez dit. Seule la fonction Parler de la barre latérale permet de le faire.

Vous pouvez utiliser les autres pages entre-temps : la barre reste en bas et **Parler** vous ramène à la conversation. Celle-ci dure jusqu’à 30 minutes. Elle continue en arrière-plan sur les ordinateurs et les appareils Android. Sur iPhone, elle s’arrête quand l’application n’est plus à l’écran.

Actualiser la page ou la fermer met fin à la conversation. Si elle est encore ouverte sur un autre appareil, choisissez **L’arrêter et commencer ici**.

## Sur votre montre

Sur une montre Wear OS associée, **Parler** sur l’écran principal, la tuile **Parler** ou le bouton d’assistant de la montre maintenu enfoncé (après ses [réponses instantanées](wear-os.md#instant-answers)) lance la fonction Parler complète de la barre latérale. Elle parcourt **Pour vous** une tâche après l’autre et gère les brouillons, les recherches, les conversations précédentes, les commandes « faire » et « signaler un bug ». Ouvrir une tâche sur la montre propose aussi **Parler**, pour cette tâche uniquement.

Le son passe par le micro et le haut-parleur de la montre, ou par des écouteurs Bluetooth connectés, le cas échéant. La session en direct fonctionne dans l’application du téléphone associé. Si le téléphone n’est pas connecté, la montre affiche **Téléphone non connecté** et ne démarre pas.

Parler sur la montre ne compte pas comme la consultation d’un brouillon à l’écran. Pour le lire vous-même, ouvrez-le sur votre téléphone ou votre ordinateur.

L’envoi suit exactement les mêmes règles : les brouillons sont lus en entier, avec chaque Cc, Cci, objet, fichier et texte. Votre accord explicite est nécessaire. Le compte à rebours d’**Annuler** s’affiche sur l’écran de la montre et peut aussi être commandé à la voix. Les brouillons trop longs doivent être consultés à l’écran. La montre affiche **En direct**, la tâche en cours, **Couper le micro**, **Terminer** et le compte à rebours de la dernière minute. La conversation continue même écran éteint et se termine quand vous dites au revoir. Consultez l’[Application pour montre Wear OS](wear-os.md).

## Demander des choses et envoyer avec votre accord

Demandez quelque chose, par exemple « rédige une réponse pour dire que jeudi me convient », et The Machine transmet votre demande au chat de la tâche comme si vous l’aviez saisie. Le chat suit ses règles habituelles.

Le chat peut aussi faire des recherches, par exemple sur les horaires d’ouverture d’un magasin. Il indique qu’il effectue une recherche et vous pouvez continuer à parler. Quand la réponse est prête, The Machine vous la communique et vous indique où elle l’a trouvée.

Pour envoyer un brouillon, dites-le. The Machine le lit à voix haute, en précisant le destinataire, chaque Cc et Cci, l’objet, les fichiers éventuels et le texte, puis vous demande par exemple : « Envoyer cette réponse à Sam par e-mail ? ». Vous pouvez garder votre téléphone dans votre poche. Donnez un accord explicite, par exemple « oui, envoie-le », pour envoyer le brouillon.

- Elle envoie exactement le brouillon qu’elle a lu. Si elle a omis une personne, un Cc ou un Cci, un fichier, un montant, une négation ou la destination d’un lien, rien n’est envoyé et elle vous indique ce qui manquait. Après deux omissions, le brouillon vous attend à l’écran. Si le brouillon change, elle le lit et vous demande à nouveau votre accord.
- Un brouillon trop long pour être lu à voix haute, soit plus de 4 000 caractères ou plus de 20 personnes, vous attend à l’écran. Une demande à laquelle vous ne répondez pas dans les 3 minutes expire.
- Sans accord explicite, rien n’est envoyé.
- Un brouillon que vous avez déjà vu ou entendu n’est pas lu une nouvelle fois. Elle demande simplement, par exemple : « L’envoyer à Pat ? ».
- La même règle s’applique aux autres étapes d’une tâche : ajouter des événements, inviter des personnes ou modifier une demande Linear. Parler vous indique ce qui va se passer et un seul accord peut en couvrir plusieurs.
- Demandez « qu’est-ce que j’ai envoyé ? » pour entendre le message envoyé.
- Certaines actions nécessitent toujours l’écran, comme se connecter, envoyer un formulaire ou transmettre quelque chose à un collègue. Parler vous le signale d’abord et le bouton se trouve sur la carte correspondante.
- Dites « envoie tous ceux qui sont prêts » et elle nomme tout le monde dans une seule question. Un seul accord suffit pour les envoyer tous.
- Après votre accord, Parler affiche **Annuler** avec un compte à rebours. Appuyez dessus ou dites « annuler » ou « attends ».
- Une fois le message envoyé, Parler dit « Envoyé. » et la tâche indique **Envoyé à**, avec le destinataire et l’heure. En cas d’échec, Parler vous en indique la raison. Demandez « est-ce envoyé ? » à tout moment : elle vérifie et ne devine jamais.

Vous pouvez aussi appuyer sur **Approuver**.

Dites « fais-le » pour lancer The Machine sur la tâche, comme avec **Faire**. Dites « signaler un bug » pour envoyer un rapport de bug, comme avec **Signaler un bug** dans l’aide.

## Choisir une voix

Dans **Paramètres**, **Général**, sous **Saisie vocale**, choisissez une **Voix** et appuyez sur lecture pour l’écouter. **Cedar** est la voix par défaut. La voix Cove de ChatGPT n’est pas disponible.

## Une trace dans le chat

Tout ce qui est dit apparaît dans le chat de la tâche, sous une ligne **Conversation en direct**, pour que vous puissiez le relire plus tard.

**S’entraîner à l’oral** sur un briefing de réunion (une version préliminaire, désactivée par défaut) permet de répéter avec un interlocuteur simulé. Rien n’est conservé et la fonction ne peut ni faire de recherche ni envoyer de message ([Agenda](calendar.md)).

## Conditions nécessaires

Parler en direct utilise la voix d’OpenAI. Votre Machine doit donc disposer de l’un des éléments suivants :

- Un compte ChatGPT : inclus dans les forfaits qui le proposent.
- Une clé API OpenAI : OpenAI vous facture à la minute, et la barre vous l’indique. Si les deux sont disponibles, votre Machine utilise la clé.

**Paramètres**, **Général**, **Saisie vocale** indique si Parler en direct est prêt. Sans OpenAI, l’onde ne s’affiche pas. Après un redémarrage ou une nouvelle connexion, le retour de la fonction peut prendre une ou deux minutes. L’audio passe directement de votre navigateur à OpenAI.

## En cas de problème

- **Le microphone est bloqué** : autorisez l’accès au microphone pour ce site dans les paramètres de votre navigateur.
- **Le microphone est désactivé pour The Machine** : dans l’application de bureau, activez-le dans les paramètres de votre ordinateur. Sur Mac : Réglages Système, Confidentialité et sécurité, Microphone.
- **Le microphone n’a pas pu démarrer** : une autre application l’utilise peut-être. Fermez cette application et réessayez.
- **Parler en direct n’a pas pu démarrer** : vérifiez votre connexion à ChatGPT ou votre clé OpenAI, puis réessayez.
- **Le démarrage de Parler a pris trop de temps** ou l’IA de votre Machine **ne répond pas** : réessayez dans une minute.
- **Parler en direct a perdu la connexion** : recommencez. Ce qui a été dit reste dans le chat.
- Elle indique qu’elle ne comprend pas ce que vous dites : vérifiez votre microphone ou écrivez dans le chat.
