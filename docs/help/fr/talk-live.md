---
title: Parler en direct
area: cards
summary: Une conversation orale avec The Machine au sujet d’une tâche, avec la voix d’OpenAI. Elle se déroule dans le chat de la tâche et n’envoie un brouillon qu’après votre accord.
covers: talk-live
code: talk_live.py, talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: 42f5b9dd6bfcfcf7
---
## Commencer une conversation

Dans le chat d’une tâche, appuyez sur l’onde à côté du micro et autorisez l’accès au micro si la demande s’affiche. Quand la barre indique **En direct**, parlez comme au téléphone. The Machine vous répond à voix haute. Parlez par-dessus pour l’interrompre.

Elle connaît cette tâche : ses messages, son brouillon et son chat. Elle peut aussi consulter vos autres tâches. Dites « marquer cette tâche comme faite », « la mettre en attente jusqu’à demain à 9 h » ou « pas nécessaire » et elle s’en charge. Dites « non, pas ça » juste après pour annuler. Les heures suivent le fuseau horaire de vos [Heures de travail](work-hours.md).

Elle reconnaît la langue de l’application et celles indiquées par votre navigateur. Les toussotements, le bruit et les autres langues n’obtiennent pas de réponse et ne figurent pas dans la transcription.

La barre contient les boutons **Couper le micro** et **Terminer**. Dites au revoir et la conversation se termine toute seule. Une conversation dure jusqu’à 10 minutes, avec un compte à rebours pendant la dernière minute. Recommencez pour continuer.

## Parler de toutes vos tâches

Appuyez sur **Parler** dans la barre latérale, ou dans le menu sur un téléphone. The Machine vous indique le nombre de tâches en attente, puis traite une par une celles de **Pour vous**, dans l’ordre affiché dans votre liste. Elle vous prévient quand une tâche marquée **En préparation…** est prête.

La fonction Parler a sa propre page : la tâche en cours s’affiche en haut, avec son brouillon et **Ouvrir le chat**.

Demandez-lui de lire un brouillon, de le modifier, de le mettre en attente, de le marquer comme fait ou de passer à la tâche suivante. Ce que vous dites au sujet d’une tâche est ajouté à son chat. Elle vous signale les nouvelles tâches pendant une pause. Dites « ajouter une tâche pour… » pour en ajouter une sans perdre votre place.

Posez une question sur une personne, une organisation, un projet, une réunion ou une promesse : elle effectue une recherche et vous montre les résultats. Elle peut lire les messages juste avant et après un message, ou lister les messages selon leur expéditeur et leur date. Elle peut aussi écarter, renommer ou rouvrir des tâches, y compris celles de **Fait / écarté**. Pour toute autre demande, elle transmet la question au chat d’une nouvelle tâche et vous donne la réponse.

Elle se souvient de vos conversations précédentes. Demandez « qu’est-ce que j’ai décidé pour le séminaire ? » et elle vous répond, en précisant quand vous l’avez dit. Cette fonction est disponible uniquement avec Parler dans la barre latérale.

Vous pouvez utiliser d’autres pages entre-temps : la barre reste en bas et **Parler** vous ramène à la conversation. Celle-ci dure jusqu’à 30 minutes. Elle continue en arrière-plan sur les ordinateurs et les appareils Android. Sur iPhone, elle s’arrête quand l’application n’est plus à l’écran.

## Demander quelque chose et envoyer après confirmation

Demandez quelque chose, par exemple « rédige une réponse pour dire que jeudi me convient », et The Machine transmet votre demande au chat de la tâche comme si vous l’aviez saisie. Le chat suit ses règles habituelles.

Le chat peut aussi effectuer des recherches, par exemple sur les horaires d’ouverture d’un magasin. Il vous indique qu’il travaille et vous pouvez continuer à parler. Quand la réponse est prête, The Machine vous la donne et précise où elle l’a trouvée.

Pour envoyer un brouillon, dites-le. The Machine le lit à voix haute, en précisant le destinataire, chaque personne en Cc et Cci, l’objet, les fichiers éventuels et le texte, puis pose une question comme « Envoyer cette réponse à Sam par e-mail ? ». Vous pouvez garder votre téléphone dans votre poche. Répondez clairement oui, par exemple « oui, envoie », et le brouillon est envoyé.

- Elle envoie exactement le brouillon qu’elle a lu. Si elle a oublié une personne, une adresse en Cc ou Cci, un fichier, un montant, une négation ou la destination d’un lien, rien n’est envoyé et elle vous dit ce qu’elle a oublié. Si elle oublie quelque chose deux fois, le brouillon vous attend à l’écran. Si le brouillon change, elle le lit et vous demande à nouveau confirmation.
- Un brouillon trop long à lire à voix haute, soit plus de 4 000 caractères ou plus de 20 personnes, vous attend à l’écran. Une question sans réponse au bout de 3 minutes expire.
- Toute réponse autre qu’un oui clair n’entraîne aucun envoi.
- Un brouillon que vous avez déjà vu ou entendu n’est pas lu une deuxième fois. La question se limite à « l’envoyer à Pat ? », par exemple.
- Dites « envoyer tous ceux qui sont prêts » et elle nomme tout le monde dans une seule question. Un seul oui suffit pour tout envoyer.
- Après votre accord, Parler affiche **Annuler** avec un compte à rebours. Appuyez dessus ou dites « annuler » ou « attends ».
- Une fois l’envoi effectué, Parler dit « Envoyé. » et la tâche indique **Envoyé à** cette personne, avec l’heure. En cas d’échec, Parler vous en indique la raison. Demandez « c’est envoyé ? » à tout moment : elle vérifie au lieu de deviner.

Vous pouvez aussi appuyer sur **Approuver**.

Dites « le faire » pour lancer The Machine sur la tâche, comme avec **Faire**. Dites « signaler un bug » pour envoyer un rapport de bug, comme avec **Signaler un bug** dans l’aide.

## Choisir une voix

Dans **Paramètres**, sous **Général**, dans **Saisie vocale**, choisissez une **Voix**, puis appuyez sur Lecture pour l’écouter. **Cedar** est la voix par défaut. La voix Cove de ChatGPT n’est pas disponible.

## Une trace dans le chat

Tout ce qui est dit est ajouté au chat de la tâche, sous une ligne **Conversation en direct**, pour pouvoir le relire plus tard.

## Prérequis

Parler en direct utilise la voix d’OpenAI. Votre Machine doit donc disposer de l’un des éléments suivants :

- Une connexion à ChatGPT : incluse dans les forfaits qui la proposent.
- Une clé API OpenAI : OpenAI la facture à la minute, comme l’indique la barre. Si vous avez les deux, votre Machine utilise la clé.

Dans **Paramètres**, sous **Général**, **Saisie vocale** indique si Parler en direct est prêt. Sans OpenAI, l’onde ne s’affiche pas. L’audio passe directement de votre navigateur à OpenAI.

## En cas de problème

- **Le micro est bloqué** : autorisez l’accès au micro pour ce site dans les paramètres de votre navigateur.
- **Le micro est désactivé pour The Machine** : dans l’application de bureau, activez-le dans les paramètres de votre ordinateur. Sur Mac : Réglages Système, Confidentialité et sécurité, Microphone.
- **Le micro n’a pas pu démarrer** : une autre application l’utilise peut-être. Fermez-la et réessayez.
- **Parler en direct n’a pas pu démarrer** : vérifiez votre connexion à ChatGPT ou votre clé OpenAI, puis réessayez.
- **Parler a mis trop de temps à démarrer**, ou l’IA de votre Machine **ne répond pas** : réessayez dans une minute.
- **Parler en direct a perdu la connexion** : recommencez. Ce qui a été dit reste dans le chat.
- Si elle dit qu’elle ne comprend pas vos paroles, vérifiez votre micro ou écrivez dans le chat.
