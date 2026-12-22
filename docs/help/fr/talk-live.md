---
title: Parler en direct
area: cards
summary: Une conversation orale avec The Machine au sujet d’une tâche, avec la voix d’OpenAI. Elle se déroule dans le chat de la tâche et n’envoie un brouillon qu’après votre accord.
covers: talk-live
code: talk_live.py, helpers/talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: 6c7c88a4d73e144d
---
## Commencer une conversation

Dans le chat d’une tâche, appuyez sur l’onde à côté du micro et autorisez l’accès au micro si nécessaire. Quand la barre affiche **En direct**, parlez comme lors d’un appel. The Machine vous répond à voix haute. Parlez par-dessus pour l’interrompre.

Elle connaît cette tâche : ses messages, son brouillon et son chat, et peut consulter vos autres tâches. Dites « marquer comme fait », « mettre en attente jusqu’à demain à 9 h » ou « pas nécessaire » et elle s’en charge. Dites « non, pas ça » juste après pour annuler. Les horaires suivent le fuseau horaire de vos [Heures de travail](work-hours.md).

Elle comprend la langue de l’application et celles indiquées par votre navigateur. Les toux, le bruit et les autres langues ne déclenchent aucune réponse et n’apparaissent pas dans la transcription.

La barre comporte **Couper le micro** et **Terminer**. Dites au revoir et la conversation se termine toute seule. Elle dure jusqu’à 10 minutes, avec un compte à rebours pendant la dernière minute. Recommencez pour continuer.

## Parler de toutes vos tâches

Appuyez sur **Parler** dans la barre latérale (dans le menu sur téléphone). The Machine vous indique combien de tâches sont en attente, puis parcourt les tâches **Pour vous** une par une, dans l’ordre de votre liste. Elle vous prévient quand une tâche marquée **En préparation…** est prête.

La fonction Parler a sa propre page : la tâche en cours est affichée en haut, avec son brouillon et **Ouvrir le chat**.

Demandez-lui de lire un brouillon, de le modifier, de le mettre en attente, de le marquer comme fait ou de passer au suivant. Ce que vous dites à propos d’une tâche est ajouté à son chat. Elle mentionne les nouvelles tâches pendant une pause. Dites « ajouter une tâche pour… » pour en ajouter une sans perdre votre place.

Pour nettoyer les spams ou les newsletters, elle résume chaque e-mail en quelques mots et vous demande quoi en faire. Répondez comme vous le feriez à une personne : « tous les spams », « garder le deuxième » ou « passer » pour le laisser de côté. Elle vous relit vos choix et ne les enregistre qu’après un oui explicite, par exemple en appuyant sur **Enregistrer les choix**. Rien ne change avant cela.

Pour une étape qu’elle ne peut pas effectuer à voix haute, comme Conserver ou Annuler un abonnement, une connexion ou un brouillon à copier, elle vous indique qu’il faut passer à l’écran et continue. Le marquage comme fait et la mise en attente restent possibles.

Posez une question sur une personne, une organisation, un projet, une réunion ou une promesse : elle fait une recherche et vous montre le résultat. Elle peut lire ce qui précède et suit un message, ou répertorier les messages selon leur expéditeur et leur date. Elle peut aussi écarter, renommer ou rouvrir des tâches, y compris celles marquées **Fait / écarté**. Pour toute autre demande, elle la transmet au chat d’une nouvelle tâche et vous donne la réponse.

Elle se souvient de vos conversations précédentes. Demandez « qu’est-ce que j’ai décidé pour le séminaire hors site ? » : elle vous le dira, ainsi que la date à laquelle vous l’avez dit. Seule la fonction Parler de la barre latérale peut le faire.

Vous pouvez utiliser d’autres pages pendant ce temps : la barre reste en bas et **Parler** vous y ramène. Cette conversation dure jusqu’à 30 minutes. Elle continue en arrière-plan sur ordinateur et Android. Sur iPhone, elle s’arrête quand l’application quitte l’écran.

## Sur votre montre

Sur une montre Wear OS associée, **Parler** sur l’écran principal, la tuile **Parler** ou le bouton d’assistant de la montre (après ses [réponses instantanées](wear-os.md#instant-answers)) lance la fonction Parler complète de la barre latérale : elle parcourt les tâches **Pour vous** une par une, traite les brouillons, les recherches, les conversations précédentes, les demandes « faire » et « signaler un bug ». Ouvrir une tâche sur la montre propose aussi **Parler**, uniquement pour cette tâche.

Le son passe par le micro et le haut-parleur de la montre, ou par les écouteurs Bluetooth connectés s’il y en a. La session en direct fonctionne dans l’application du téléphone associé. Si le téléphone n’est pas connecté, la montre affiche **Téléphone non connecté** et ne démarre pas.

Parler sur la montre ne compte pas comme la consultation d’un brouillon à l’écran. Pour le lire vous-même, ouvrez-le sur votre téléphone ou votre ordinateur.

L’envoi suit exactement les mêmes règles : les brouillons sont lus en entier, avec chaque destinataire en Cc et Cci, l’objet, les fichiers et le texte. Un oui explicite est nécessaire. Le compte à rebours d’**Annuler** s’affiche sur l’écran de la montre et peut aussi être commandé à voix haute. Les brouillons trop longs attendent que vous passiez à l’écran. La montre affiche **En direct**, la tâche en cours, **Couper le micro**, **Terminer** et le compte à rebours de la dernière minute. La conversation continue même écran éteint et se termine quand vous dites au revoir. Consultez l’[Application Wear OS pour montre](wear-os.md).

## Demander des choses et envoyer après confirmation

Demandez quelque chose, par exemple « rédige une réponse pour dire que jeudi me convient », et The Machine transmet votre demande au chat de la tâche comme si vous l’aviez saisie. Le chat suit ses règles habituelles.

Le chat peut aussi rechercher des informations, comme les horaires d’ouverture d’un magasin. Il vous indique qu’il effectue une recherche et vous pouvez continuer à parler. Quand la réponse est prête, The Machine vous la donne et vous indique où elle l’a trouvée.

Pour envoyer un brouillon, dites-le. The Machine le lit à voix haute (les destinataires, chaque Cc et Cci, l’objet, les fichiers éventuels et le texte), puis vous demande, par exemple : « Envoyer cette réponse à Sam par e-mail ? ». Vous pouvez garder votre téléphone dans votre poche. Répondez clairement oui, par exemple « oui, envoie-le », et le brouillon est envoyé.

- Elle envoie exactement le brouillon qu’elle a lu. Si elle a oublié une personne, un destinataire en Cc ou Cci, un fichier, un montant, une négation ou la destination d’un lien, rien n’est envoyé et elle vous indique ce qu’elle a oublié. Si elle oublie quelque chose deux fois, le brouillon vous attend à l’écran. Si le brouillon change, elle le lit et vous redemande confirmation.
- Un brouillon trop long pour être lu à voix haute (plus de 4 000 caractères ou plus de 20 personnes) vous attend à l’écran. Une question reste valable 3 minutes. Passé ce délai, elle expire.
- Sans oui explicite, rien n’est envoyé.
- Un brouillon que vous avez déjà vu ou entendu n’est pas relu. The Machine vous demande simplement, par exemple : « L’envoyer à Pat ? ».
- Dites « envoyer tous ceux qui sont prêts » et elle nomme tout le monde dans une seule question. Un seul oui suffit pour tout envoyer.
- Après votre accord, la fonction Parler affiche **Annuler** avec un compte à rebours. Appuyez dessus, ou dites « annuler » ou « attendre ».
- Une fois le brouillon envoyé, la fonction Parler indique « Envoyé. » et la tâche affiche **Envoyé à** cette personne, avec l’heure. En cas d’échec, elle vous en indique la raison. Demandez « est-ce envoyé ? » à tout moment : elle vérifie et ne devine jamais.

Vous pouvez aussi appuyer sur **Approuver**.

Dites « faire » pour lancer The Machine sur la tâche, comme avec **Faire**. Dites « signaler un bug » pour envoyer un rapport de bug, comme avec **Signaler un bug** dans l’aide.

## Choisir une voix

Dans **Paramètres**, **Général**, sous **Saisie vocale**, choisissez une **Voix**, puis appuyez sur Lecture pour l’écouter. **Cedar** est la voix par défaut. La voix Cove de ChatGPT n’est pas disponible.

## Un historique dans le chat

Tout ce qui est dit est ajouté au chat de la tâche, sous une ligne **Conversation en direct**, pour que vous puissiez le relire plus tard.

**S’entraîner à l’oral** dans un briefing de réunion (aperçu préliminaire, désactivé par défaut) est une exception : vous vous entraînez avec un interlocuteur simulé. Rien n’est conservé et aucune recherche ni aucun envoi n’est possible ([Agenda](calendar.md)).

## Ce qu’il vous faut

La fonction Parler en direct utilise la voix d’OpenAI. Votre Machine a donc besoin de l’un des éléments suivants :

- Une connexion à ChatGPT : incluse dans les forfaits qui le proposent.
- Une clé API OpenAI : OpenAI facture à la minute et la barre vous l’indique. Si votre Machine dispose des deux, elle utilise la clé.

**Paramètres**, **Général**, **Saisie vocale** indique si la fonction Parler en direct est prête. Sans OpenAI, l’onde ne s’affiche pas. Le son de votre navigateur est envoyé directement à OpenAI.

## En cas de problème

- **Le micro est bloqué** : autorisez l’accès au micro pour ce site dans les paramètres de votre navigateur.
- **Le micro est désactivé pour The Machine** : dans l’application de bureau, activez-le dans les paramètres de votre ordinateur. Sur Mac : Réglages Système, Confidentialité et sécurité, Microphone.
- **Le micro n’a pas pu démarrer** : une autre application l’utilise peut-être. Fermez-la et réessayez.
- **La fonction Parler en direct n’a pas pu démarrer** : vérifiez votre connexion à ChatGPT ou votre clé OpenAI, puis réessayez.
- **Le démarrage de la fonction Parler a pris trop de temps** ou **l’IA de votre Machine ne répond pas** : réessayez dans une minute.
- **La fonction Parler en direct a perdu la connexion** : relancez-la. Ce qui a été dit reste dans le chat.
- Elle indique qu’elle ne comprend pas ce que vous dites : vérifiez votre micro ou écrivez dans le chat.
