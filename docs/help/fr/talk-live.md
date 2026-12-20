---
title: Parler en direct
area: cards
summary: Une conversation à voix haute avec The Machine au sujet d’une tâche, avec la voix d’OpenAI. Elle se déroule dans le chat de la tâche et n’envoie un brouillon qu’après votre accord.
covers: talk-live
code: talk_live.py, talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: b71a90ec653e27e0
---
## Lancer une conversation

Dans le chat d’une tâche, appuyez sur l’onde à côté du micro et autorisez l’accès au microphone si une demande s’affiche. Quand la barre indique **En direct**, parlez comme lors d’un appel. The Machine vous répond à voix haute. Parlez par-dessus pour l’interrompre.

Elle connaît cette tâche : ses messages, son brouillon et son chat. Elle peut aussi consulter vos autres tâches. Dites « marque ça comme fait », « mets-la en attente jusqu’à demain à 9 h » ou « pas nécessaire », et elle s’en charge. Dites « non, pas ça » juste après pour annuler. Les heures suivent le fuseau horaire défini dans vos [Heures de travail](work-hours.md).

Elle comprend la langue de l’app et celles répertoriées par votre navigateur. Les toux, les bruits et les autres langues n’obtiennent pas de réponse et n’apparaissent pas dans la transcription.

La barre contient les commandes **Couper le micro** et **Terminer**. Dites au revoir pour mettre fin à la conversation. Une conversation dure jusqu’à 10 minutes, avec un compte à rebours pendant la dernière minute. Relancez-la pour continuer.

## Parler de toutes vos tâches

Appuyez sur **Parler** dans la barre latérale, ou dans le menu sur un téléphone. The Machine vous indique le nombre de tâches en attente et traite les tâches de **Pour vous** une par une, dans l’ordre affiché dans votre liste. Elle vous prévient quand une tâche marquée **En préparation…** est prête.

La fonction Parler a sa propre page : la tâche en cours s’affiche en haut, avec son brouillon et **Ouvrir le chat**.

Demandez-lui de lire un brouillon, de le modifier, de le mettre en attente, de le marquer comme fait ou de passer à la tâche suivante. Ce que vous dites au sujet d’une tâche apparaît dans son chat. Elle mentionne les nouvelles tâches lors d’une pause. Dites « ajoute une tâche pour… » pour en ajouter une sans perdre le fil.

Pour trier les spams ou les newsletters, elle nomme chaque e-mail en quelques mots et vous demande quoi en faire. Répondez comme à une personne : « tous en spam », « garde le deuxième » ou « passe » pour le laisser de côté. Elle vous répète vos choix et ne les enregistre qu’après un oui sans équivoque, par exemple en appuyant sur **Enregistrer les choix**. Rien ne change avant cela.

Pour les actions qu’elle ne peut pas effectuer à la voix, comme **Conserver** ou **Annuler** pour des abonnements, une connexion ou un brouillon à copier, elle vous indique qu’il faut passer à l’écran, puis continue. Vous pouvez toujours marquer une tâche comme faite ou la mettre en attente.

Posez une question sur une personne, une organisation, un projet, une réunion ou une promesse : elle effectue une recherche et vous montre le résultat. Elle peut lire les messages qui précèdent ou suivent un message, ou répertorier les messages selon leur expéditeur et leur date. Elle peut aussi écarter, renommer ou rouvrir des tâches, y compris celles dans **Fait / écarté**. Pour toute autre question, elle la transmet au chat d’une nouvelle tâche et vous communique la réponse.

Elle se souvient de vos conversations précédentes. Demandez « qu’est-ce que j’ai décidé pour le séminaire ? » : elle vous répond et vous indique quand vous l’avez dit. Seule la fonction Parler de la barre latérale le permet.

Vous pouvez utiliser d’autres pages entre-temps : la barre reste en bas et **Parler** vous ramène à la conversation. Celle-ci dure jusqu’à 30 minutes. Elle continue en arrière-plan sur les ordinateurs et les appareils Android. Sur iPhone, elle s’arrête lorsque l’app n’est plus à l’écran.

## Sur votre montre

Sur une montre Wear OS jumelée, la commande **Parler** sur l’écran principal, la tuile **Parler** ou le bouton d’assistante de la montre (après ses [réponses instantanées](wear-os.md#instant-answers)) lance la fonction Parler complète de la barre latérale. Elle traite les tâches de **Pour vous** une par une, s’occupe des brouillons, des recherches, des conversations précédentes, des demandes « fais-le » et des signalements de bug. Ouvrir une tâche sur la montre affiche aussi la commande **Parler**, pour cette tâche uniquement.

Le son passe par le micro et le haut-parleur de la montre, ou par les écouteurs Bluetooth connectés, s’il y en a. La session en direct s’exécute dans l’app du téléphone jumelé. Si le téléphone n’est pas connecté, la montre affiche **Téléphone non connecté** et ne démarre pas.

Parler sur la montre ne compte pas comme consulter un brouillon à l’écran. Pour le lire vous-même, ouvrez-le sur votre téléphone ou votre ordinateur.

Les mêmes règles s’appliquent aux envois : les brouillons sont lus en entier, avec chaque Cc, Cci, objet, fichier et texte. Il faut un oui sans équivoque. **Annuler** affiche un compte à rebours sur l’écran de la montre et fonctionne aussi à la voix. Les brouillons trop longs attendent que vous passiez à l’écran. La montre affiche **En direct**, la tâche en cours, **Couper le micro**, **Terminer** et le compte à rebours de la dernière minute. La conversation continue même écran éteint et se termine quand vous dites au revoir. Consultez l’article sur l’[Application Wear OS pour montre](wear-os.md).

## Demander quelque chose et envoyer après confirmation

Demandez quelque chose, par exemple « rédige une réponse pour dire que jeudi me convient », et The Machine transmet votre demande au chat de la tâche, comme si vous l’aviez saisie. Le chat suit ses règles habituelles.

Le chat peut aussi faire des recherches, par exemple sur les horaires d’ouverture d’un magasin. Il indique qu’il effectue une recherche, et vous pouvez continuer à parler. Quand la réponse est prête, The Machine vous la communique et vous indique où elle l’a trouvée.

Pour envoyer un brouillon, dites-le. The Machine le lit à voix haute, en précisant le destinataire, chaque Cc et Cci, l’objet, les fichiers éventuels et le texte, puis vous demande, par exemple : « Envoyer cette réponse par e-mail à Sam ? » Vous pouvez garder votre téléphone dans votre poche. Répondez clairement oui, par exemple « oui, envoie-le », pour envoyer le brouillon.

- Elle envoie exactement le brouillon qu’elle a lu. Si elle a omis une personne, un Cc ou un Cci, un fichier, un montant, une négation ou la destination d’un lien, rien n’est envoyé et elle vous indique ce qu’elle a oublié. Si elle l’oublie deux fois, le brouillon vous attend à l’écran. Si le brouillon change, elle le lit et vous redemande confirmation.
- Les brouillons trop longs à lire à voix haute, soit plus de 4 000 caractères ou plus de 20 personnes, vous attendent à l’écran. Une demande reste valable pendant 3 minutes sans réponse, puis expire.
- Sans oui sans équivoque, rien n’est envoyé.
- Elle ne relit pas un brouillon que vous avez déjà vu ou entendu. Elle demande simplement, par exemple : « Je l’envoie à Pat ? »
- Dites « envoie toutes celles qui sont prêtes » : elle nomme tout le monde dans une seule question. Un seul oui suffit pour tout envoyer.
- Après votre accord, la fonction Parler affiche **Annuler** avec un compte à rebours. Appuyez dessus ou dites « annule » ou « attends ».
- Une fois l’envoi effectué, la fonction Parler dit « Envoyé. » et la tâche affiche **Envoyé à** cette personne avec l’heure. En cas d’échec, la fonction Parler vous en indique la raison. Demandez « est-ce que c’est envoyé ? » à tout moment : elle vérifie et ne devine jamais.

Vous pouvez aussi appuyer sur **Approuver**.

Dites « fais-le » pour lancer The Machine sur la tâche, comme avec **Faire**. Dites « signaler un bug » pour envoyer un rapport de bug, comme avec **Signaler un bug** dans l’aide.

## Choisir une voix

Dans **Paramètres**, sous **Général**, sélectionnez une **Voix** sous **Saisie vocale**, puis appuyez sur Lecture pour l’écouter. **Cedar** est la voix par défaut. La voix Cove de ChatGPT n’est pas disponible.

## Une trace dans le chat

Tout ce qui est dit apparaît dans le chat de la tâche, sous une ligne **Conversation en direct**, pour que vous puissiez le relire plus tard.

**S’entraîner à l’oral** dans un briefing de réunion, une fonctionnalité en avant-première désactivée par défaut, est l’exception : la conversation se fait avec un interlocuteur simulé, rien n’est conservé et aucune recherche ni aucun envoi n’est possible ([Agenda](calendar.md)).

## Ce dont vous avez besoin

La fonction Parler en direct utilise la voix d’OpenAI. Votre Machine doit donc disposer de l’un des éléments suivants :

- Une connexion à ChatGPT : incluse dans les forfaits qui la proposent.
- Une clé API OpenAI : OpenAI vous facture à la minute, et la barre vous l’indique. Si vous disposez des deux, votre Machine utilise la clé.

**Paramètres**, **Général**, **Saisie vocale** indique si la fonction Parler en direct est prête. Sans OpenAI, l’onde ne s’affiche pas. Votre navigateur envoie votre audio directement à OpenAI.

## En cas de problème

- **L’accès au microphone est bloqué** : autorisez l’accès au microphone pour ce site dans les paramètres de votre navigateur.
- **Le microphone est désactivé pour The Machine** : dans l’app de bureau, activez-le dans les réglages de votre ordinateur. Sur Mac : Réglages Système, Confidentialité et sécurité, Microphone.
- **Le microphone n’a pas pu démarrer** : une autre app l’utilise peut-être. Fermez cette app et réessayez.
- **La fonction Parler en direct n’a pas pu démarrer** : vérifiez votre connexion à ChatGPT ou votre clé OpenAI, puis réessayez.
- **Le démarrage de la fonction Parler a pris trop de temps** ou **l’IA de votre Machine ne répond pas** : réessayez dans une minute.
- **La fonction Parler en direct a perdu la connexion** : relancez-la. Ce qui a été dit reste dans le chat.
- Si elle indique qu’elle ne comprend pas vos paroles, vérifiez votre micro ou saisissez votre message dans le chat.
