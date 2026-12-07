---
title: Parler en direct
area: cards
summary: Une conversation orale avec The Machine au sujet d’une tâche, avec la voix d’OpenAI. Elle se déroule dans le chat de la tâche et n’envoie un brouillon qu’après votre accord.
covers: talk-live
code: talk_live.py, talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: 31683e45e9bfc9bc
---
## Commencer une conversation

Dans le chat d’une tâche, touchez l’onde à côté du micro et autorisez l’accès au micro si l’application vous le demande. Quand la barre affiche **En direct**, parlez comme au téléphone. The Machine vous répond à voix haute. Parlez par-dessus pour l’interrompre.

Elle connaît cette tâche : ses messages, son brouillon et son chat, et peut consulter vos autres tâches. Dites « marque cette tâche comme faite », « mets-la en attente jusqu’à demain à 9 h » ou « pas nécessaire », et elle s’en charge. Dites « non, pas ça » juste après pour annuler. Les heures suivent le fuseau horaire de vos [Heures de travail](work-hours.md).

Elle écoute dans la langue de l’application et celles indiquées par votre navigateur. Les toux, le bruit et les autres langues n’obtiennent pas de réponse et n’apparaissent pas dans la transcription.

La barre contient **Couper le micro** et **Terminer**. Dites au revoir pour mettre fin à la conversation. Une conversation dure jusqu’à 10 minutes, avec un compte à rebours pendant la dernière minute. Recommencez pour continuer.

## Parler de toutes vos tâches

Touchez **Parler** dans la barre latérale, ou dans le menu sur un téléphone. The Machine vous indique combien de tâches sont en attente, puis traite une par une celles de **Pour vous**, dans l’ordre affiché dans votre liste. Elle vous prévient quand une tâche marquée **En préparation…** est prête.

Parler a sa propre page : la tâche en cours s’affiche en haut, avec son brouillon et **Ouvrir le chat**.

Demandez-lui de lire un brouillon, de le modifier, de le mettre en attente, de le marquer comme fait ou de passer à la tâche suivante. Ce que vous dites au sujet d’une tâche apparaît dans son chat. Elle vous signale les nouvelles tâches pendant une pause. Dites « ajoute une tâche à… » pour en ajouter une sans perdre votre place.

Posez une question sur une personne, une organisation, un projet, une réunion ou une promesse : elle fait une recherche et vous montre le résultat. Elle peut lire les messages qui précèdent et suivent un message, ou lister les messages selon leur expéditeur et leur date. Elle peut aussi écarter, renommer ou rouvrir des tâches, y compris celles dans **Fait / écarté**. Pour toute autre question, elle la transmet au chat d’une nouvelle tâche et vous donne la réponse.

Elle se souvient de vos conversations précédentes. Demandez « qu’est-ce que j’ai décidé pour le séminaire ? » et elle vous répond, en précisant quand vous l’avez dit. Seule la fonction Parler de la barre latérale le permet.

Vous pouvez utiliser d’autres pages en attendant : la barre reste en bas et **Parler** vous ramène à la conversation. Celle-ci dure jusqu’à 30 minutes. Elle continue en arrière-plan sur les ordinateurs et les appareils Android. Sur iPhone, elle s’arrête quand l’application quitte l’écran.

## Sur votre montre

Sur une montre Wear OS associée, **Parler** sur l’écran principal, la tuile **Parler** ou le bouton assistant de la montre, maintenu enfoncé, lance la fonction Parler complète de la barre latérale. Elle traite les tâches de **Pour vous** une par une, gère les brouillons, les recherches et les conversations précédentes, exécute les demandes « faites-le » et « signaler un bug ». Ouvrir une tâche sur la montre permet aussi de lancer **Parler** pour cette tâche uniquement.

Le son passe par le micro et le haut-parleur de la montre, ou par les écouteurs Bluetooth connectés, le cas échéant. La session en direct s’exécute dans l’application du téléphone associé. Si le téléphone n’est pas connecté, la montre affiche **Téléphone non connecté** et ne lance pas la session.

L’envoi suit exactement les mêmes règles : les brouillons sont lus en entier, avec chaque Cc, Cci, objet, fichier et texte. Un oui clair est nécessaire. Le compte à rebours de **Annuler** s’affiche sur l’écran de la montre et est annoncé à voix haute. Les brouillons trop longs attendent que vous consultiez l’écran. La montre affiche **En direct**, la tâche en cours, **Couper le micro**, **Terminer** et le compte à rebours de la dernière minute. La conversation continue quand l’écran est éteint et se termine quand vous dites au revoir. Consultez l’article [Application The Machine pour montre Wear OS](wear-os.md).

## Demander quelque chose et envoyer après confirmation

Demandez quelque chose, par exemple « rédige une réponse pour dire que jeudi me convient », et The Machine transmet votre demande au chat de la tâche, comme si vous l’aviez saisie. Le chat suit ses règles habituelles.

Le chat peut aussi faire des recherches, par exemple sur les horaires d’ouverture d’un magasin. Il vous indique qu’il est en train de chercher et vous pouvez continuer à parler. Quand la réponse est prête, The Machine vous la donne et vous indique où elle l’a trouvée.

Pour envoyer un brouillon, dites-le. The Machine le lit à voix haute (les destinataires, chaque Cc et Cci, l’objet, les fichiers éventuels et le texte), puis vous demande, par exemple : « Envoyer cette réponse à Sam par e-mail ? ». Vous pouvez garder votre téléphone dans votre poche. Dites clairement oui, par exemple « oui, envoyez-le », pour envoyer le brouillon.

- Elle envoie exactement le brouillon qu’elle a lu. Si elle a oublié un destinataire, un Cc ou un Cci, un fichier, un montant, une négation ou la destination d’un lien, rien n’est envoyé et elle vous indique ce qui manque. Si elle oublie un élément deux fois, le brouillon attend que vous consultiez l’écran. Si le brouillon change, elle le relit et vous demande à nouveau votre accord.
- Un brouillon trop long pour être lu à voix haute (plus de 4 000 caractères ou plus de 20 personnes) attend que vous consultiez l’écran. Une question laissée sans réponse pendant 3 minutes expire.
- Toute réponse autre qu’un oui clair n’entraîne aucun envoi.
- Un brouillon que vous avez déjà vu ou entendu n’est pas relu. Elle demande seulement, par exemple : « L’envoyer à Pat ? ».
- Dites « envoyez tous ceux qui sont prêts » et elle nomme tout le monde dans une seule question. Un seul oui suffit pour tout envoyer.
- Après votre accord, Parler affiche **Annuler** avec un compte à rebours. Touchez ce bouton ou dites « annuler » ou « attendez ».
- Une fois le brouillon envoyé, Parler dit « Envoyé. » et la tâche indique **Envoyé à** cette personne, avec l’heure. En cas d’échec, Parler vous en donne la raison. Demandez « est-ce envoyé ? » à tout moment : elle vérifie et ne devine jamais.

Vous pouvez aussi toucher **Approuver**.

Dites « faites-le » pour lancer The Machine sur la tâche, comme avec **Faire**. Dites « signaler un bug » pour envoyer un rapport de bug, comme avec **Signaler un bug** dans l’aide.

## Choisir une voix

Dans **Paramètres**, **Général**, sous **Saisie vocale**, choisissez une **Voix**, puis touchez Lecture pour l’écouter. **Cedar** est la voix par défaut. La voix Cove de ChatGPT n’est pas disponible.

## Une trace dans le chat

Tout ce qui est dit apparaît dans le chat de la tâche, sous une ligne **Conversation en direct**, pour que vous puissiez le relire plus tard.

## Ce qu’il vous faut

Parler en direct utilise la voix d’OpenAI. Votre Machine a donc besoin de l’un des éléments suivants :

- Un compte ChatGPT : inclus dans les offres qui le proposent.
- Une clé API OpenAI : OpenAI vous facture à la minute, et la barre l’indique. Si vous avez les deux, votre Machine utilise la clé.

**Paramètres**, **Général**, **Saisie vocale** indique si Parler en direct est prêt. Sans OpenAI, l’onde ne s’affiche pas. Le son passe directement de votre navigateur à OpenAI.

## En cas de problème

- **Le micro est bloqué** : autorisez l’accès au micro pour ce site dans les paramètres de votre navigateur.
- **Le micro est désactivé pour The Machine** : dans l’application de bureau, activez-le dans les paramètres de votre ordinateur. Sur Mac : Réglages Système, Confidentialité et sécurité, Microphone.
- **Le micro n’a pas pu démarrer** : une autre application l’utilise peut-être. Fermez cette application et réessayez.
- **Parler en direct n’a pas pu démarrer** : vérifiez votre connexion à ChatGPT ou votre clé OpenAI, puis réessayez.
- **Le démarrage de Parler a pris trop de temps** ou l’IA de votre Machine **ne répond pas** : réessayez dans une minute.
- **Parler en direct a perdu la connexion** : relancez la conversation. Ce qui a été dit reste dans le chat.
- Si elle indique qu’elle ne comprend pas ce que vous dites, vérifiez votre micro ou écrivez dans le chat.
