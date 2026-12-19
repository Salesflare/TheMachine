---
title: Parler en direct
area: cards
summary: Une conversation vocale avec The Machine au sujet d’une tâche, avec la voix d’OpenAI. Elle se déroule dans le chat de la tâche et n’envoie un brouillon qu’après votre accord.
covers: talk-live
code: talk_live.py, talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: cfbde93b139101d7
---
## Lancer une conversation

Dans le chat d’une tâche, appuyez sur l’onde à côté du micro et autorisez l’accès au microphone si nécessaire. Quand la barre affiche **En direct**, parlez comme au téléphone. The Machine vous répond à voix haute. Parlez par-dessus pour l’interrompre.

Elle connaît cette tâche : ses messages, son brouillon et son chat. Elle peut aussi consulter vos autres tâches. Dites « marque cette tâche comme faite », « mets-la en attente jusqu’à demain à 9 h » ou « pas nécessaire », et elle s’en charge. Dites « non, pas ça » juste après pour annuler. Les heures suivent le fuseau horaire de vos [Heures de travail](work-hours.md).

Elle écoute dans la langue de l’application et dans celles répertoriées par votre navigateur. Les toux, le bruit et les autres langues ne reçoivent pas de réponse et n’apparaissent pas dans la transcription.

La barre propose **Couper le micro** et **Terminer**. Dites au revoir et la conversation se termine automatiquement. Une conversation dure jusqu’à 10 minutes, avec un compte à rebours pendant la dernière minute. Recommencez pour continuer.

## Parler avec toutes vos tâches

Appuyez sur **Parler** dans la barre latérale, ou dans le menu sur un téléphone. The Machine vous indique le nombre de tâches en attente et traite celles de **Pour vous** une par une, dans l’ordre affiché dans votre liste. Elle vous prévient quand une tâche marquée **En préparation…** est prête.

La fonction Parler a sa propre page : la tâche en cours s’affiche en haut, avec son brouillon et **Ouvrir le chat**.

Demandez-lui de lire un brouillon, de le modifier, de le mettre en attente, de le marquer comme fait ou de passer à la tâche suivante. Ce que vous dites au sujet d’une tâche est ajouté à son chat. Elle vous signale les nouvelles tâches pendant une pause. Dites « ajoute une tâche pour… » pour en ajouter une sans perdre votre place.

Lors du nettoyage des spams ou des newsletters, elle résume chaque e-mail en quelques mots et vous demande quoi faire. Répondez comme vous le feriez à quelqu’un : « tous les spams », « garde le deuxième » ou « passer » pour le laisser de côté. Elle vous relit vos choix et ne les enregistre qu’après un oui explicite, par exemple en appuyant sur **Enregistrer les choix**. Rien ne change avant cela.

Pour les étapes qu’elle ne peut pas effectuer à la voix, comme les actions Conserver ou Annuler sur des abonnements, une connexion ou un brouillon à copier, elle vous indique qu’il faut passer par l’écran, puis continue. Vous pouvez toujours marquer les tâches comme faites ou les mettre en attente.

Posez une question sur une personne, une organisation, un projet, une réunion ou une promesse : elle effectue une recherche et vous en montre le résultat. Elle peut lire les messages qui précèdent ou suivent un message, ou lister les messages selon leur expéditeur et leur date. Elle peut aussi écarter, renommer ou rouvrir des tâches, y compris celles dans **Fait / écarté**. Pour toute autre demande, elle transmet la question au chat d’une nouvelle tâche et vous communique la réponse.

Elle se souvient de vos conversations précédentes. Demandez « qu’est-ce que j’ai décidé pour le séminaire ? » et elle vous répond en indiquant quand vous l’avez dit. Seule la fonction Parler de la barre latérale peut faire cela.

Vous pouvez utiliser d’autres pages entre-temps : la barre reste en bas et **Parler** vous y ramène. Cette conversation dure jusqu’à 30 minutes. Elle continue en arrière-plan sur les ordinateurs et les appareils Android. Sur iPhone, elle s’arrête quand l’application quitte l’écran.

## Sur votre montre

Sur une montre Wear OS associée, **Parler** sur l’écran principal, la vignette **Parler** ou le bouton de l’assistante de la montre, après ses [réponses instantanées](wear-os.md#instant-answers), lance la fonction Parler complète de la barre latérale. Elle parcourt les tâches de **Pour vous** une par une, gère les brouillons, les recherches, les conversations précédentes, les demandes « fais-le » et les signalements de bugs. L’ouverture d’une tâche sur la montre propose aussi **Parler** pour cette tâche uniquement.

Le son passe par le micro et le haut-parleur de la montre, ou par les écouteurs Bluetooth connectés, le cas échéant. La session en direct s’exécute dans l’application du téléphone associé. Si le téléphone n’est pas connecté, la montre affiche **Téléphone non connecté** et ne démarre pas.

Parler sur la montre ne compte pas comme la consultation d’un brouillon à l’écran. Pour en lire un vous-même, ouvrez-le sur votre téléphone ou votre ordinateur.

L’envoi suit exactement les mêmes règles : les brouillons sont lus en entier, avec chaque destinataire en Cc ou Cci, l’objet, les fichiers et le texte. Un oui explicite est nécessaire. Le compte à rebours d’**Annuler** s’affiche sur l’écran de la montre et peut aussi être déclenché à la voix. Les brouillons trop longs attendent que vous passiez par l’écran. La montre affiche **En direct**, la tâche en cours, **Couper le micro**, **Terminer** et le compte à rebours de la dernière minute. La conversation continue même écran éteint et se termine quand vous dites au revoir. Consultez [Application Wear OS pour montre](wear-os.md).

## Faire une demande et envoyer après confirmation

Demandez quelque chose, par exemple « rédige une réponse pour dire que jeudi me convient », et The Machine transmet votre demande au chat de la tâche comme si vous l’aviez saisie. Le chat suit ses règles habituelles.

Le chat peut aussi rechercher des informations, comme les horaires d’ouverture d’un magasin. Il indique qu’il effectue une recherche et vous pouvez continuer à parler. Quand la réponse est prête, The Machine vous la donne et vous indique où elle l’a trouvée.

Pour envoyer un brouillon, dites-le. The Machine le lit à voix haute, en indiquant les destinataires, chaque destinataire en Cc ou Cci, l’objet, les fichiers éventuels et le texte, puis vous demande, par exemple : « Envoyer cette réponse à Sam par e-mail ? ». Vous pouvez garder votre téléphone dans votre poche. Répondez clairement oui, par exemple « oui, envoie », et le brouillon est envoyé.

- Elle envoie exactement le brouillon qu’elle a lu. Si elle a oublié une personne, un destinataire en Cc ou Cci, un fichier, un montant, une négation ou la destination d’un lien, rien n’est envoyé et elle vous indique ce qui manque. Si elle oublie quelque chose deux fois, le brouillon attend que vous passiez par l’écran. Si le brouillon change, elle le relit et vous redemande confirmation.
- Un brouillon trop long pour être lu à voix haute, soit plus de 4 000 caractères ou plus de 20 personnes, attend que vous passiez par l’écran. Une question sans réponse au bout de 3 minutes expire.
- Sans oui explicite, rien n’est envoyé.
- Un brouillon que vous avez déjà vu ou entendu n’est pas relu. Elle vous demande simplement, par exemple : « L’envoyer à Pat ? ».
- Dites « envoie tous ceux qui sont prêts » et elle nomme tout le monde dans une seule question. Un oui les envoie tous.
- Après votre accord, Parler affiche **Annuler** avec un compte à rebours. Appuyez dessus ou dites « annuler » ou « attends ».
- Une fois l’envoi effectué, Parler indique « Envoyé ». La tâche affiche **Envoyé à**, le nom de la personne et l’heure. En cas d’échec, Parler vous en indique la raison. Demandez « est-ce que c’est envoyé ? » à tout moment : elle vérifie et ne devine jamais.

Vous pouvez aussi appuyer sur **Approuver**.

Dites « fais-le » pour lancer The Machine sur la tâche, comme avec **Faire**. Dites « signaler un bug » pour envoyer un rapport de bug, comme avec **Signaler un bug** dans l’aide.

## Choisir une voix

Dans **Paramètres**, **Général**, sous **Saisie vocale**, choisissez une **Voix** et appuyez sur Lecture pour l’écouter. **Cedar** est la voix par défaut. La voix Cove de ChatGPT n’est pas disponible.

## Une trace dans le chat

Tout ce qui est dit est ajouté au chat de la tâche, sous une ligne **Conversation en direct**, pour que vous puissiez le relire plus tard.

## Ce dont vous avez besoin

Parler en direct utilise la voix d’OpenAI. Votre Machine doit donc disposer de l’un des éléments suivants :

- Une connexion à ChatGPT : incluse dans les forfaits qui la proposent.
- Une clé API OpenAI : OpenAI la facture à la minute, ce que la barre indique. Si vous avez les deux, votre Machine utilise la clé.

**Paramètres**, **Général**, **Saisie vocale** indique si Parler en direct est prêt. Sans OpenAI, l’onde ne s’affiche pas. Le son est envoyé directement de votre navigateur à OpenAI.

## En cas de problème

- **Le microphone est bloqué** : autorisez l’accès au microphone pour ce site dans les paramètres de votre navigateur.
- **Le microphone est désactivé pour The Machine** : dans l’application pour ordinateur, activez-le dans les paramètres de votre ordinateur. Sur Mac : Réglages Système, Confidentialité et sécurité, Microphone.
- **Le microphone n’a pas pu démarrer** : une autre application l’utilise peut-être. Fermez cette application et réessayez.
- **Parler en direct n’a pas pu démarrer** : vérifiez votre connexion à ChatGPT ou votre clé OpenAI, puis réessayez.
- **Le démarrage de Parler a pris trop de temps** ou **l’IA de votre Machine ne répond pas** : réessayez dans une minute.
- **Parler en direct a perdu la connexion** : relancez la conversation. Ce qui a été dit reste dans le chat.
- Si elle indique qu’elle ne comprend pas vos paroles, vérifiez votre microphone ou écrivez dans le chat.
