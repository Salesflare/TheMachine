---
title: Parler en direct
area: cards
summary: Une conversation à voix haute avec The Machine au sujet d’une tâche, avec la voix d’OpenAI. Elle se déroule dans le chat de la tâche et n’envoie un brouillon qu’après votre confirmation.
covers: talk-live
code: talk_live.py, talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: 99c9722a23f544dd
---
## Démarrer une conversation

Dans le chat d’une tâche, appuyez sur l’onde à côté du micro et autorisez l’accès au micro si vous y êtes invité. Quand la barre affiche **En direct**, parlez comme lors d’un appel. The Machine vous répond à voix haute. Parlez par-dessus pour l’interrompre.

Elle connaît cette tâche : ses messages, son brouillon et son chat. Elle peut aussi consulter vos autres tâches. Dites « marquez cette tâche comme faite », « mettez-la en attente jusqu’à demain à 9 h » ou « pas nécessaire », et elle s’en charge. Dites « non, pas ça » juste après pour annuler. Les heures suivent le fuseau horaire de vos [Heures de travail](work-hours.md).

Elle comprend la langue de l’application et celles indiquées par votre navigateur. Les toux, le bruit et les autres langues ne reçoivent pas de réponse et n’apparaissent pas dans la transcription.

La barre contient **Couper le micro** et **Terminer**. Dites au revoir pour mettre fin à la conversation. Une conversation dure jusqu’à 10 minutes, avec un compte à rebours pendant la dernière minute. Recommencez pour continuer.

## Parler de toutes vos tâches

Appuyez sur **Parler** dans la barre latérale, ou dans le menu sur un téléphone. The Machine vous indique combien de tâches sont en attente et passe en revue celles de **Pour vous**, une par une, dans l’ordre affiché dans votre liste. Elle vous prévient quand une tâche marquée **En préparation…** est prête.

Parler a sa propre page : la tâche en cours s’affiche en haut, avec son brouillon et **Ouvrir le chat**.

Demandez-lui de lire un brouillon, de le modifier, de le mettre en attente, de le marquer comme fait ou de passer à la tâche suivante. Ce que vous dites au sujet d’une tâche est ajouté à son chat. Elle vous signale les nouvelles tâches pendant une pause. Dites « ajoutez une tâche pour… » pour en ajouter une sans perdre votre place.

Lorsqu’elle trie des spams ou des newsletters, elle nomme chaque e-mail en quelques mots et vous demande quoi en faire. Répondez comme vous le feriez à quelqu’un : « tous les spams », « gardez le deuxième » ou « passer » pour le laisser de côté. Elle vous relit vos choix et ne les enregistre qu’après une confirmation claire, par exemple **Enregistrer les choix**. Rien ne change avant cela.

Pour une action qu’elle ne peut pas effectuer à la voix, comme Conserver ou Annuler pour des abonnements, une connexion ou un brouillon à copier, elle vous indique qu’il faut passer à l’écran, puis continue. Vous pouvez toujours marquer une tâche comme faite ou la mettre en attente.

Posez une question sur une personne, une organisation, un projet, une réunion ou une promesse : elle fait une recherche et vous montre le résultat. Elle peut lire ce qui précède et suit un message, ou répertorier les messages selon leur expéditeur et leur date. Elle peut aussi écarter, renommer ou rouvrir des tâches, y compris celles marquées **Fait / écarté**. Pour toute autre demande, elle la transmet au chat d’une nouvelle tâche et vous donne la réponse.

Elle se souvient de vos conversations précédentes. Demandez « qu’est-ce que j’ai décidé pour le séminaire ? » : elle vous répond et vous indique quand vous l’avez dit. Seule la fonction Parler de la barre latérale le permet.

Vous pouvez utiliser d’autres pages en attendant : la barre reste en bas et **Parler** vous y ramène. Cette conversation dure jusqu’à 30 minutes. Elle continue en arrière-plan sur les ordinateurs et les appareils Android. Sur iPhone, elle s’arrête lorsque l’application n’est plus affichée à l’écran.

## Sur votre montre

Sur une montre Wear OS associée, **Parler** sur l’écran principal, la tuile **Parler** ou le bouton d’assistant de la montre, activé par un appui prolongé, lance la fonction Parler complète de la barre latérale. Elle passe en revue les tâches de **Pour vous** une par une, gère les brouillons, les recherches, les conversations précédentes, les demandes « faites-le » et « signalez un bug ». Ouvrez une tâche sur la montre pour accéder à **Parler** uniquement pour cette tâche.

Le son passe par le micro et le haut-parleur de la montre, ou par les écouteurs Bluetooth connectés, le cas échéant. La session en direct s’exécute dans l’application de la montre associée au téléphone. Si le téléphone n’est pas connecté, la montre affiche **Téléphone non connecté** et ne démarre pas.

L’envoi suit exactement les mêmes règles : les brouillons sont lus en entier, avec chaque Cc, Cci, objet, fichier et texte. Une confirmation claire est obligatoire. Le compte à rebours d’**Annuler** s’affiche sur l’écran de la montre et se fait aussi entendre. Les brouillons trop longs doivent être traités à l’écran. La montre affiche **En direct**, la tâche en cours, **Couper le micro**, **Terminer** et le compte à rebours de la dernière minute. La conversation continue écran éteint et prend fin quand vous dites au revoir. Consultez l’article [Application pour montre Wear OS](wear-os.md).

## Faire une demande et envoyer après confirmation

Demandez quelque chose, par exemple « rédigez une réponse pour dire que jeudi me convient », et The Machine transmet votre demande au chat de la tâche, comme si vous l’aviez saisie. Le chat suit ses règles habituelles.

Le chat peut aussi faire des recherches, par exemple sur les heures d’ouverture d’un magasin. Il vous indique qu’il est en train de chercher et vous pouvez continuer à parler. Quand la réponse est prête, The Machine vous la donne et indique où elle l’a trouvée.

Pour envoyer un brouillon, dites-le. The Machine le lit à voix haute, en précisant les destinataires, chaque Cc et Cci, l’objet, les fichiers éventuels et le texte, puis vous demande, par exemple : « Envoyer cette réponse à Sam par e-mail ? » Vous pouvez garder votre téléphone dans votre poche. Donnez une confirmation claire, par exemple « oui, envoyez-le », et le brouillon est envoyé.

- Elle envoie exactement le brouillon qu’elle a lu. Si elle a oublié une personne, un Cc ou un Cci, un fichier, un montant, une négation ou la destination d’un lien, rien n’est envoyé et elle vous indique ce qu’elle a oublié. Si elle oublie un élément deux fois, le brouillon reste à l’écran. Si le brouillon change, elle le lit et vous demande à nouveau votre accord.
- Si un brouillon est trop long à lire à voix haute, plus de 4 000 caractères ou plus de 20 personnes, il reste à l’écran. Une question sans réponse expire au bout de 3 minutes.
- Sans confirmation claire, rien n’est envoyé.
- Si vous avez déjà vu ou entendu un brouillon, elle ne le relit pas. Elle demande simplement, par exemple : « L’envoyer à Pat ? »
- Dites « envoyez tous ceux qui sont prêts » : elle nomme tout le monde dans une seule question. Une confirmation suffit pour tout envoyer.
- Après votre confirmation, Parler affiche **Annuler** avec un compte à rebours. Appuyez dessus ou dites « annuler » ou « attendez ».
- Une fois le message envoyé, Parler dit « Envoyé. » et la tâche indique **Envoyé à** cette personne, avec l’heure. En cas d’échec, Parler vous en indique la raison. Demandez « est-ce envoyé ? » à tout moment : elle vérifie au lieu de deviner.

Vous pouvez aussi appuyer sur **Approuver**.

Dites « faites-le » pour lancer The Machine sur la tâche, comme avec **Faire**. Dites « signalez un bug » pour envoyer un rapport de bug, comme avec **Signaler un bug** dans Aide.

## Choisir une voix

Dans **Paramètres**, sous **Général**, ouvrez **Saisie vocale**, choisissez une **Voix** et appuyez sur Lecture pour l’écouter. Cedar est la voix par défaut. La voix Cove de ChatGPT n’est pas disponible.

## Une trace dans le chat

Tout ce qui est dit est ajouté au chat de la tâche, sous une ligne **Conversation en direct**, pour que vous puissiez le relire plus tard.

## Conditions requises

Parler en direct utilise la voix d’OpenAI. Votre Machine doit donc disposer de l’un des éléments suivants :

- Une connexion à ChatGPT : incluse dans les forfaits qui la proposent.
- Une clé API OpenAI : OpenAI vous facture à la minute, et la barre l’indique. Si vous avez les deux, votre Machine utilise la clé.

**Paramètres**, **Général**, **Saisie vocale** indique si Parler en direct est prêt. Sans OpenAI, l’onde ne s’affiche pas. Votre audio est envoyé directement de votre navigateur à OpenAI.

## En cas de problème

- **Le micro est bloqué** : autorisez l’accès au micro pour ce site dans les paramètres de votre navigateur.
- **Le micro est désactivé pour The Machine** : dans l’application pour ordinateur, activez-le dans les paramètres de votre ordinateur. Sur Mac : Réglages Système, Confidentialité et sécurité, Microphone.
- **Impossible de démarrer le micro** : une autre application l’utilise peut-être. Fermez cette application et réessayez.
- **Impossible de démarrer Parler en direct** : vérifiez votre connexion à ChatGPT ou votre clé OpenAI, puis réessayez.
- **Le démarrage de Parler a pris trop de temps** ou **l’IA de votre Machine ne répond pas** : réessayez dans une minute.
- **Parler en direct a perdu la connexion** : recommencez. Ce qui a été dit reste dans le chat.
- Si elle vous dit qu’elle ne comprend pas ce que vous dites, vérifiez votre micro ou écrivez dans le chat.
