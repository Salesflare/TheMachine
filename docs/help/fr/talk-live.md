---
title: Parler en direct
area: cards
summary: Une conversation orale avec The Machine au sujet d’une tâche, avec la voix d’OpenAI. Elle se déroule dans le chat de la tâche et n’envoie un brouillon qu’après votre accord.
covers: talk-live
code: talk_live.py, talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: 107ec0366c3a16a5
---
## Démarrer une conversation

Dans le chat d’une tâche, touchez l’onde à côté du micro et autorisez l’accès au micro si la demande s’affiche. Quand la barre indique **En direct**, parlez comme au téléphone. The Machine vous répond à voix haute. Parlez par-dessus pour l’interrompre.

Elle connaît cette tâche : ses messages, son brouillon et son chat. Elle peut aussi consulter vos autres tâches. Dites « marque ça comme fait », « mets-la en attente jusqu’à demain à 9 h » ou « pas nécessaire », et elle s’en charge. Pour annuler, dites « non, pas ça » juste après. Les heures suivent le fuseau horaire de vos [Heures de travail](work-hours.md).

Elle reconnaît la langue de l’application et les langues répertoriées par votre navigateur. Les toux, le bruit et les paroles dans d’autres langues ne reçoivent pas de réponse et n’apparaissent pas dans la transcription.

La barre contient **Couper le micro** et **Terminer**. Dites au revoir pour mettre fin à la conversation. Elle dure jusqu’à 10 minutes, avec un compte à rebours pendant la dernière minute. Recommencez pour continuer.

## Parler de toutes vos tâches

Touchez **Parler** dans la barre latérale, ou dans le menu sur un téléphone. The Machine vous indique combien de tâches sont en attente, puis traite une par une celles de la section **Pour vous**, dans l’ordre de votre liste. Elle vous indique quand une tâche marquée **En préparation…** est prête.

La conversation s’affiche sur sa propre page : la tâche en cours apparaît en haut, avec son brouillon et **Ouvrir le chat**.

Demandez-lui de lire un brouillon, de le modifier, de le mettre en attente, de le marquer comme fait ou de passer à la tâche suivante. Ce que vous dites à propos d’une tâche apparaît dans son chat. Elle mentionne les nouvelles tâches lors d’une pause. Dites « ajoute une tâche à… » pour en ajouter une sans perdre votre place.

Pour trier des spams ou des newsletters, elle nomme chaque e-mail en quelques mots et vous demande quoi faire. Répondez comme vous le feriez à une personne : « tout en spam », « garde le deuxième » ou « passe » pour le laisser de côté. Elle récapitule vos choix et ne les enregistre qu’après un oui clair, par exemple **Enregistrer les choix**. Rien ne change avant cela.

Pour une action qu’elle ne peut pas effectuer à la voix, comme Conserver ou Annuler un abonnement, se connecter ou copier un brouillon, elle vous indique qu’il faut passer par l’écran, puis continue. Vous pouvez toujours marquer une tâche comme faite ou la mettre en attente.

Posez une question sur une personne, une organisation, un projet, une réunion ou une promesse : elle fait une recherche et vous montre le résultat. Elle peut lire les messages qui précèdent et suivent un message, ou répertorier les messages par expéditeur et par date. Elle peut aussi écarter, renommer ou rouvrir des tâches, y compris celles marquées **Fait / écarté**. Pour toute autre demande, elle la transmet au chat d’une nouvelle tâche et vous donne la réponse.

Elle se souvient de vos conversations précédentes. Demandez « qu’est-ce que j’avais décidé pour le séminaire ? » : elle vous le rappelle et vous indique quand vous l’avez dit. Cette fonction est disponible uniquement avec **Parler** dans la barre latérale.

Vous pouvez passer sur d’autres pages entre-temps : la barre reste en bas et **Parler** vous ramène à la conversation. Celle-ci dure jusqu’à 30 minutes. Elle continue en arrière-plan sur les ordinateurs et les appareils Android. Sur iPhone, elle s’arrête quand l’application quitte l’écran.

## Sur votre montre

Sur une montre Wear OS jumelée, **Parler** sur l’écran principal, la tuile **Parler** ou le bouton d’assistant de la montre, maintenu enfoncé, lance la conversation complète de la barre latérale. Elle traite les tâches de la section **Pour vous** une par une, les brouillons, les recherches, les conversations précédentes, les demandes « fais-le » et « signale un bug ». Ouvrir une tâche sur la montre propose aussi **Parler** pour cette tâche uniquement.

Le son passe par le micro et le haut-parleur de la montre, ou par les écouteurs Bluetooth connectés, le cas échéant. La session en direct se déroule dans l’application du téléphone jumelé. Si le téléphone n’est pas connecté, la montre indique **Téléphone non connecté** et ne démarre pas.

Parler sur la montre ne compte pas comme consulter un brouillon à l’écran. Pour le lire vous-même, ouvrez-le sur votre téléphone ou votre ordinateur.

L’envoi suit exactement les mêmes règles : les brouillons sont lus en entier, avec chaque destinataire en Cc et Cci, l’objet, les fichiers et le texte. Un oui clair est obligatoire. Le compte à rebours de **Annuler** s’affiche sur l’écran de la montre et est annoncé à voix haute. Les brouillons trop longs attendent que vous passiez par l’écran. La montre affiche **En direct**, la tâche en cours, **Couper le micro**, **Terminer** et le compte à rebours de la dernière minute. La conversation continue même si l’écran est éteint et se termine quand vous dites au revoir. Consultez l’article [Application pour montre Wear OS](wear-os.md).

## Faire des demandes et envoyer après confirmation

Demandez quelque chose, par exemple « rédige une réponse pour dire que jeudi me convient », et The Machine transmet votre demande au chat de la tâche comme si vous l’aviez saisie. Le chat suit ses règles habituelles.

Le chat peut aussi faire des recherches, par exemple sur les horaires d’ouverture d’un magasin. Il vous indique qu’il est en train de chercher, et vous pouvez continuer à parler. Quand la réponse est prête, The Machine vous la donne et vous indique où elle l’a trouvée.

Pour envoyer un brouillon, dites-le. The Machine le lit à voix haute, en indiquant le destinataire, chaque personne en Cc et Cci, l’objet, les fichiers éventuels et le texte, puis vous demande, par exemple : « Envoyer cette réponse à Sam par e-mail ? ». Vous pouvez garder votre téléphone dans votre poche. Dites clairement oui, par exemple « oui, envoie », pour envoyer le brouillon.

- Elle envoie exactement le brouillon qu’elle a lu. Si elle a oublié une personne, une adresse en Cc ou Cci, un fichier, un montant, une négation ou la destination d’un lien, rien n’est envoyé et elle vous dit ce qu’elle a oublié. Si elle l’oublie deux fois, le brouillon attend que vous passiez par l’écran. Si le brouillon change, elle le lit et vous redemande votre accord.
- Si un brouillon est trop long à lire à voix haute, soit plus de 4 000 caractères ou plus de 20 personnes, il attend que vous passiez par l’écran. Une question sans réponse expire au bout de 3 minutes.
- Sans oui clair, rien n’est envoyé.
- Elle ne relit pas un brouillon que vous avez déjà vu ou entendu. Elle demande simplement, par exemple : « L’envoyer à Pat ? ».
- Dites « envoie tous ceux qui sont prêts » : elle nomme toutes les personnes dans une seule question. Un seul oui les envoie tous.
- Après votre accord, Parler affiche **Annuler** avec un compte à rebours. Touchez ce bouton ou dites « annule » ou « attends ».
- Une fois le brouillon envoyé, Parler indique « Envoyé. » et la tâche affiche **Envoyé à** cette personne, avec l’heure. Si l’envoi a échoué, Parler vous en indique la raison. Demandez « est-ce que c’est envoyé ? » à tout moment : elle vérifie et ne devine jamais.

Vous pouvez aussi toucher **Approuver**.

Dites « fais-le » pour lancer The Machine sur la tâche, comme avec **Faire**. Dites « signale un bug » pour envoyer un signalement, comme avec **Signaler un bug** dans Aide.

## Choisir une voix

Dans **Paramètres**, **Général**, sous **Saisie vocale**, choisissez une **Voix** et touchez Lecture pour l’écouter. **Cedar** est la voix par défaut. La voix Cove de ChatGPT n’est pas disponible.

## Une trace dans le chat

Tout ce qui est dit apparaît dans le chat de la tâche, sous une ligne **Conversation en direct**, pour que vous puissiez le relire plus tard.

## Conditions requises

Parler en direct utilise la voix d’OpenAI. Votre Machine doit donc disposer de l’un des éléments suivants :

- Un compte ChatGPT : inclus dans les forfaits qui le proposent.
- Une clé API OpenAI : OpenAI facture l’utilisation à la minute, et la barre vous l’indique. Si vous avez les deux, votre Machine utilise la clé.

**Paramètres**, **Général**, **Saisie vocale** vous indique si Parler en direct est prêt. Sans OpenAI, l’onde ne s’affiche pas. Votre audio est transmis directement de votre navigateur à OpenAI.

## En cas de problème

- **Le micro est bloqué** : autorisez l’accès au micro pour ce site dans les paramètres de votre navigateur.
- **Le micro est désactivé pour The Machine** : dans l’application de bureau, activez-le dans les paramètres de votre ordinateur. Sur Mac : Réglages Système, Confidentialité et sécurité, Microphone.
- **Impossible de démarrer le micro** : une autre application l’utilise peut-être. Fermez cette application et réessayez.
- **Impossible de démarrer Parler en direct** : vérifiez votre connexion à ChatGPT ou votre clé OpenAI, puis réessayez.
- **Le démarrage de Parler a pris trop de temps** ou l’IA de votre Machine **ne répond pas** : réessayez dans une minute.
- **Parler en direct a perdu la connexion** : recommencez. Les paroles déjà prononcées restent dans le chat.
- Si elle indique qu’elle ne comprend pas ce que vous dites, vérifiez votre micro ou écrivez dans le chat.
