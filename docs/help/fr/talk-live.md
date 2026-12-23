---
title: Parler en direct
area: cards
summary: Une conversation orale avec The Machine au sujet d’une tâche, avec la voix d’OpenAI. Elle se déroule dans le chat de la tâche et n’envoie un brouillon qu’après votre accord.
covers: talk-live
code: talk_live.py, machine/gpt_live.py, helpers/talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: 73673ff2f439578c
---
## Commencer une conversation

Dans le chat d’une tâche, appuyez sur l’onde à côté du micro et autorisez l’accès au micro si demandé. Quand la barre affiche **En direct**, parlez comme au téléphone. The Machine vous répond à voix haute. Parlez par-dessus pour l’interrompre.

Elle connaît cette tâche : ses messages, son brouillon et son chat. Elle peut aussi consulter vos autres tâches. Dites « marque ça comme fait », « mets-la en attente jusqu’à demain à 9 h » ou « pas nécessaire », et elle s’en charge. Dites « non, pas ça » juste après pour annuler. Les horaires suivent le fuseau horaire de vos [Heures de travail](work-hours.md).

Elle écoute dans la langue de l’application et dans celles répertoriées par votre navigateur. Les toux, le bruit et les autres langues ne reçoivent pas de réponse et ne figurent pas dans la transcription.

La barre contient les options **Couper le micro** et **Terminer**. Dites au revoir pour mettre fin à la conversation. Elle dure jusqu’à 10 minutes, avec un compte à rebours pendant la dernière minute. Recommencez pour continuer.

## Parler de toutes vos tâches

Appuyez sur **Parler** dans la barre latérale, ou dans le menu sur un téléphone. The Machine vous indique le nombre de tâches en attente, puis passe en revue les tâches **Pour vous** une par une, dans l’ordre de votre liste. Elle vous avertit quand une tâche marquée **En préparation…** est prête.

Parler a sa propre page : la tâche en cours apparaît en haut, avec son brouillon et l’option **Ouvrir le chat**.

Demandez-lui de lire un brouillon, de le modifier, de le mettre en attente, de le marquer comme fait ou de passer à la tâche suivante. Ce que vous dites au sujet d’une tâche est ajouté à son chat. Elle signale les nouvelles tâches pendant une pause. Dites « ajoute une tâche pour… » pour en ajouter une sans perdre votre place.

Pour trier des spams ou des newsletters, elle nomme chaque e-mail en quelques mots et vous demande quoi en faire. Répondez comme vous le feriez à quelqu’un : « tout en spam », « garde le deuxième » ou « passer » pour le laisser de côté. Elle relit vos choix et ne les enregistre qu’après un oui clair, par exemple en appuyant sur **Enregistrer les choix**. Rien ne change avant cela.

Pour les actions qu’elle ne peut pas effectuer à l’oral, comme garder ou annuler des abonnements, se connecter ou copier un brouillon, elle vous indique que vous devez passer par l’écran, puis continue. Marquer comme fait et mettre en attente restent possibles.

Posez une question sur une personne, une organisation, un projet, une réunion ou une promesse : elle fait une recherche et vous montre le résultat. Elle peut lire ce qui précède et suit un message, ou répertorier les messages par expéditeur et par date. Elle peut aussi écarter, renommer ou rouvrir des tâches, y compris celles dans **Fait / écarté**. Pour toute autre question, elle la transmet au chat d’une nouvelle tâche et vous donne la réponse.

Elle se souvient de vos conversations précédentes. Demandez « qu’est-ce que j’ai décidé pour le séminaire hors site ? » : elle vous répond et vous indique quand vous l’avez dit. Seule l’option Parler de la barre latérale le permet.

Vous pouvez consulter d’autres pages en attendant : la barre reste en bas et **Parler** vous ramène à la conversation. Celle-ci dure jusqu’à 30 minutes. Elle continue en arrière-plan sur ordinateur et sur Android. Sur iPhone, elle s’arrête lorsque l’application n’est plus à l’écran.

## Sur votre montre

Sur une montre Wear OS jumelée, l’option **Parler** de l’écran principal, la tuile **Parler** ou le bouton d’assistant à appui long de la montre (après ses [réponses instantanées](wear-os.md#instant-answers)) lance la fonction Parler complète de la barre latérale. Elle passe en revue les tâches **Pour vous** une par une, gère les brouillons et les recherches, se souvient des conversations précédentes et répond aux demandes « fais-le » et « signale un bug ». Ouvrir une tâche sur la montre permet aussi de lancer **Parler** pour cette tâche uniquement.

Le son passe par le micro et le haut-parleur de la montre, ou par les écouteurs Bluetooth connectés, le cas échéant. La session en direct s’exécute dans l’application du téléphone jumelé. Si le téléphone n’est pas connecté, la montre affiche **Téléphone non connecté** et ne démarre pas.

Parler sur la montre ne compte pas comme la consultation d’un brouillon à l’écran. Pour le lire vous-même, ouvrez-le sur votre téléphone ou votre ordinateur.

L’envoi suit exactement les mêmes règles : les brouillons sont lus en entier, avec chaque Cc, Cci, objet, fichier et texte. Un oui clair est nécessaire. Le compte à rebours de l’option **Annuler** s’affiche sur l’écran de la montre et peut aussi être commandé à la voix. Les brouillons trop longs doivent être traités à l’écran. La montre affiche **En direct**, la tâche en cours, les options **Couper le micro** et **Terminer**, ainsi que le compte à rebours de la dernière minute. La conversation continue lorsque l’écran est éteint et prend fin quand vous dites au revoir. Consultez l’[Application Wear OS pour montre](wear-os.md).

## Faire une demande et envoyer après confirmation

Demandez quelque chose, par exemple « rédige une réponse pour dire que jeudi me convient », et The Machine transmet votre demande au chat de la tâche comme si vous l’aviez saisie. Le chat suit ses règles habituelles.

Le chat peut aussi faire des recherches, par exemple sur les horaires d’ouverture d’un magasin. Il indique qu’il effectue une recherche, et vous pouvez continuer à parler. Quand la réponse est prête, The Machine vous la donne et vous indique où elle l’a trouvée.

Pour envoyer un brouillon, dites-le. The Machine le lit à voix haute (destinataire, chaque Cc et Cci, objet, fichiers éventuels et texte), puis vous demande, par exemple : « Envoyer cette réponse à Sam par e-mail ? ». Votre téléphone peut rester dans votre poche. Répondez clairement oui, par exemple « oui, envoie », et le brouillon est envoyé.

- Elle envoie exactement le brouillon qu’elle a lu. Si elle a oublié une personne, un Cc ou un Cci, un fichier, un montant, une négation ou la destination d’un lien, rien n’est envoyé et elle vous indique ce qui manque. Si elle oublie un élément deux fois, le brouillon vous attend à l’écran. Si le brouillon change, elle le relit et vous redemande confirmation.
- Les brouillons trop longs pour être lus à voix haute, soit plus de 4 000 caractères ou plus de 20 personnes, vous attendent à l’écran. Une question sans réponse au bout de 3 minutes expire.
- Sans oui clair, rien n’est envoyé.
- Un brouillon que vous avez déjà vu ou entendu n’est pas relu. Elle demande seulement, par exemple : « L’envoyer à Pat ? ».
- Dites « envoie tous ceux qui sont prêts » : elle nomme tout le monde dans une seule question. Un seul oui suffit pour tout envoyer.
- Après votre confirmation, Parler affiche **Annuler** avec un compte à rebours. Appuyez dessus, ou dites « annule » ou « attends ».
- Une fois l’envoi effectué, Parler dit « Envoyé. » et la tâche indique **Envoyé à** cette personne, avec l’heure. En cas d’échec, Parler vous en indique la raison. Demandez « est-ce envoyé ? » à tout moment : elle vérifie et ne fait jamais de supposition.

Vous pouvez aussi appuyer sur **Approuver**.

Dites « fais-le » pour lancer The Machine sur la tâche, comme avec **Faire**. Dites « signale un bug » pour envoyer un rapport de bug, comme avec **Signaler un bug** dans Aide.

## Choisir une voix

Dans **Paramètres**, sous **Général**, puis **Saisie vocale**, choisissez une **Voix** et appuyez sur Lecture pour l’écouter. **Cedar** est la voix par défaut. La voix Cove de ChatGPT n’est pas disponible.

## Une trace dans le chat

Tout ce qui est dit est ajouté au chat de la tâche, sous une ligne **Conversation en direct**, pour que vous puissiez le relire plus tard.

L’option **S’entraîner à l’oral** d’un briefing de réunion (en avant-première, désactivée par défaut) fait exception : elle vous entraîne avec une autre personne simulée, ne conserve rien et ne peut ni faire de recherche ni envoyer de message ([Agenda](calendar.md)).

## Ce qu’il vous faut

Parler en direct utilise la voix d’OpenAI. Votre Machine doit donc disposer de l’un des éléments suivants :

- Une connexion à ChatGPT : incluse dans les offres qui la proposent.
- Une clé API OpenAI : OpenAI facture à la minute, comme indiqué dans la barre. Si votre Machine dispose des deux, elle utilise la clé.

**Paramètres**, **Général**, **Saisie vocale** vous indique si Parler en direct est prêt. Sans OpenAI, l’icône en forme d’onde ne s’affiche pas. Votre audio passe directement de votre navigateur à OpenAI.

## En cas de problème

- **Le micro est bloqué** : autorisez l’accès au micro pour ce site dans les paramètres de votre navigateur.
- **Le micro est désactivé pour The Machine** : dans l’application de bureau, activez-le dans les paramètres de votre ordinateur. Sur Mac : Réglages Système, Confidentialité et sécurité, Microphone.
- **Impossible de démarrer le micro** : une autre application l’utilise peut-être. Fermez-la, puis réessayez.
- **Impossible de démarrer Parler en direct** : vérifiez votre connexion à ChatGPT ou votre clé OpenAI, puis réessayez.
- **Le démarrage de Parler a pris trop de temps** ou **l’IA de votre Machine ne répond pas** : réessayez dans une minute.
- **Parler en direct a perdu la connexion** : recommencez. Ce qui a été dit reste dans le chat.
- Si elle indique qu’elle ne comprend pas ce que vous dites, vérifiez votre micro ou écrivez dans le chat.
