---
title: Parler en direct
area: cards
summary: Une conversation orale avec The Machine au sujet d’une tâche, avec la voix d’OpenAI. Elle se déroule dans le chat de la tâche et n’envoie un brouillon qu’après votre accord.
covers: talk-live
code: machine/talk_live.py, machine/gpt_live.py, helpers/talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: a190d5f07f092db7
---
## Démarrer une conversation

Dans le chat d’une tâche, appuyez sur l’onde à côté du micro et autorisez l’accès au microphone si la demande apparaît. Quand la barre affiche **En direct**, parlez comme lors d’un appel. The Machine vous répond à voix haute. Parlez par-dessus pour l’interrompre.

Elle connaît cette tâche : ses messages, son brouillon et son chat. Elle peut aussi consulter vos autres tâches. Dites « marquer comme fait », « mettre en attente jusqu’à demain à 9 h » ou « pas nécessaire » et elle le fait. Dites « non, pas ça » juste après pour annuler. « Demain », c’est le lendemain, même si c’est un week-end, et elle vous indique le jour où la tâche réapparaît. Les heures suivent le fuseau horaire de vos [Heures de travail](work-hours.md).

Elle écoute dans la langue de l’app et dans celles répertoriées par votre navigateur. Sur une Machine hébergée utilisant la nouvelle voix, elle parle une seule langue : celle définie dans **Saisie vocale**, ou celle de l’app si aucune n’est définie. Demandez une autre langue et elle change. Les toux, le bruit et les autres langues ne reçoivent pas de réponse et n’apparaissent pas dans la transcription.

La barre contient **Couper le micro** et **Terminer**. Dites au revoir et la conversation se termine automatiquement. Elle peut durer jusqu’à 10 minutes, avec un compte à rebours pendant la dernière minute. Recommencez pour continuer.

## Parler de toutes vos tâches

Appuyez sur **Parler** dans la barre latérale, ou dans le menu sur un téléphone. The Machine vous indique combien de tâches vous attendent et parcourt celles de **Pour vous** une par une, dans l’ordre de votre liste. Elle vous prévient lorsqu’une tâche **En préparation…** est prête.

Parler s’ouvre sur une page dédiée : la tâche en cours s’affiche en haut, avec son brouillon et **Ouvrir le chat**. Pendant que votre Machine travaille sur cette tâche, le robot apparaît en bas, avec l’action en cours affichée en dessous, par exemple « Rédaction du brouillon ».

Demandez-lui de lire un brouillon, de le modifier, de le mettre en attente, de le marquer comme fait ou de passer au suivant. Ce que vous dites au sujet d’une tâche apparaît dans son chat. Elle mentionne les nouvelles tâches pendant une pause. Dites « ajouter une tâche pour… » pour en ajouter une sans perdre votre place.

Lors d’un nettoyage de spams ou de newsletters, elle nomme chaque e-mail en quelques mots et vous demande quoi faire. Répondez comme vous le feriez à quelqu’un : « tous les spams », « garder le deuxième » ou « passer » pour le laisser de côté. Elle récapitule vos choix et ne les enregistre qu’après un oui explicite, par exemple **Enregistrer les choix**. Rien ne change avant cela.

Pour une étape qu’elle ne peut pas effectuer à la voix, comme Conserver ou Annuler pour un abonnement, une connexion ou un brouillon à copier, elle vous indique qu’il faut utiliser l’écran et passe à la suite. Vous pouvez toujours marquer une tâche comme faite ou la mettre en attente.

Posez une question sur une personne, une organisation, un projet, une réunion ou une promesse : elle fait une recherche et vous montre le résultat. Elle peut lire les messages précédant ou suivant un message, ou lister les messages par expéditeur et par date. Elle peut aussi écarter, renommer ou rouvrir des tâches, y compris celles marquées **Fait / écarté**. Pour toute autre demande, elle la transmet au chat d’une nouvelle tâche et vous donne la réponse.

Elle se souvient de vos conversations précédentes. Demandez « qu’ai-je décidé au sujet du séminaire hors site ? » et elle vous répond, en précisant quand vous l’avez dit. Cette fonction est disponible uniquement avec Parler dans la barre latérale.

Vous pouvez consulter d’autres pages pendant ce temps : la barre reste en bas et **Parler** vous ramène à la conversation. Celle-ci peut durer jusqu’à 30 minutes. Elle continue en arrière-plan sur les ordinateurs et les appareils Android. Sur iPhone, elle s’arrête lorsque l’app n’est plus à l’écran.

Actualiser ou fermer la page met fin à Parler. Si la conversation est toujours ouverte sur un autre appareil, choisissez **L’arrêter et commencer ici**.

## Sur votre montre

Sur une montre Wear OS associée, **Parler** sur l’écran principal, la tuile **Parler** ou le bouton d’assistant de la montre maintenu enfoncé (après ses [réponses instantanées](wear-os.md#instant-answers)) démarre la fonction Parler complète de la barre latérale : elle parcourt les tâches de **Pour vous** une par une, s’occupe des brouillons, des recherches et des conversations précédentes, exécute « faire » et « signaler un bug ». Ouvrir une tâche sur la montre propose aussi **Parler** pour cette tâche uniquement.

Le son passe par le micro et le haut-parleur de la montre, ou par les écouteurs Bluetooth connectés s’il y en a. La session en direct s’exécute dans l’app du téléphone associé. Si le téléphone n’est pas connecté, la montre affiche **Téléphone non connecté** et ne démarre pas.

Parler sur la montre ne compte pas comme la consultation d’un brouillon à l’écran. Pour le lire vous-même, ouvrez-le sur votre téléphone ou votre ordinateur.

Les règles d’envoi sont exactement les mêmes : les brouillons sont lus en entier, avec chaque destinataire en Cc ou Cci, l’objet, les fichiers et le texte. Un oui explicite est obligatoire. Le compte à rebours d’**Annuler** s’affiche sur l’écran de la montre et peut aussi être annoncé à la voix. Les brouillons trop longs attendent que vous utilisiez l’écran. La montre affiche **En direct**, la tâche en cours, **Couper le micro**, **Terminer** et le compte à rebours de la dernière minute. La conversation continue même écran éteint et se termine quand vous dites au revoir. Consultez l’article [Application pour montre Wear OS](wear-os.md).

## Demander des choses et envoyer après accord

Demandez quelque chose, par exemple « rédige une réponse pour dire que jeudi me convient », et The Machine transmet votre demande au chat de la tâche comme si vous l’aviez écrite. Le chat applique ses règles habituelles.

Le chat peut aussi faire des recherches, par exemple sur les horaires d’ouverture d’un magasin. Il vous indique qu’il travaille et vous pouvez continuer à parler. Quand la réponse est prête, The Machine vous la communique et vous indique où elle l’a trouvée.

Pour envoyer un brouillon, dites-le. The Machine le lit à voix haute, en précisant les destinataires, chaque personne en Cc et Cci, l’objet, les fichiers éventuels et le texte, puis vous demande, par exemple : « Envoyer cette réponse à Sam par e-mail ? ». Vous pouvez garder votre téléphone dans votre poche. Répondez clairement oui, par exemple « oui, envoie-la », et le brouillon est envoyé.

- Elle envoie exactement le brouillon qu’elle a lu. Si elle a omis une personne, un destinataire en Cc ou Cci, un fichier, un montant, une négation ou la destination d’un lien, rien n’est envoyé et elle vous indique ce qui manque. Si elle omet des éléments deux fois, le brouillon attend que vous utilisiez l’écran. Si le brouillon change, elle le lit et vous redemande votre accord.
- Un brouillon trop long pour être lu à voix haute, soit plus de 4 000 caractères ou plus de 20 personnes, attend que vous utilisiez l’écran. Une demande à laquelle vous ne répondez pas dans les 3 minutes expire.
- Sans oui explicite, rien n’est envoyé. Votre oui doit répondre à la question sur l’envoi : répondre oui à « Voulez-vous que je le relise ? » ne l’envoie pas.
- Un brouillon que vous avez déjà vu ou entendu n’est pas relu. Elle vous demande simplement, par exemple : « L’envoyer à Pat ? ».
- Le même fonctionnement s’applique aux autres étapes d’une tâche : ajouter des événements, inviter des personnes, modifier un ticket Linear. Parler vous indique ce qui va se passer, et un seul oui peut suffire pour plusieurs actions.
- « Qu’est-ce que j’ai envoyé ? » lui fait lire le message envoyé.
- Certaines actions nécessitent toujours l’écran, comme se connecter, envoyer un formulaire ou transmettre une tâche à un collègue. Parler vous le signale d’abord, et le bouton se trouve sur sa fiche.
- Dites « envoyer tous ceux qui sont prêts » et elle nomme tout le monde dans une seule question. Un oui suffit pour tout envoyer.
- Après votre accord, Parler affiche **Annuler** avec un compte à rebours. Appuyez dessus, ou dites « annuler » ou « attendez ».
- Une fois le message envoyé, Parler affiche « Envoyé. » et la tâche indique **Envoyé à** cette personne, avec l’heure. En cas d’échec, Parler vous en indique la raison. Demandez « est-ce envoyé ? » à tout moment : elle vérifie au lieu de deviner.

Vous pouvez aussi appuyer sur **Approuver**.

Dites « faire » pour lancer The Machine sur la tâche, comme avec **Faire**. Dites « signaler un bug » pour envoyer un rapport de bug, comme avec **Signaler un bug** dans Aide.

## Choisir une voix

Dans **Paramètres**, **Général**, sous **Saisie vocale**, choisissez une **Voix**, puis appuyez sur Lecture pour l’écouter. **Cedar** est la voix par défaut. La voix Cove de ChatGPT n’est pas disponible.

## Une trace dans le chat

Tout ce qui est dit apparaît dans le chat de la tâche, sous une ligne **Conversation en direct**, pour pouvoir le relire plus tard.

**S’entraîner à l’oral** sur le briefing d’une réunion, une version préliminaire désactivée par défaut, permet de répéter avec un interlocuteur simulé. Rien n’est conservé, aucune recherche n’est possible et rien ne peut être envoyé ([Agenda](calendar.md)).

## Conditions requises

Sur une Machine hébergée par nos soins, Parler en direct fonctionne avec n’importe quelle IA et inclut 60 minutes par mois.

- La première fois, l’app vous demande si votre voix peut être envoyée à Microsoft Azure.
- **Paramètres**, **Général**, **Saisie vocale** affiche le nombre de minutes restantes. Parler vous prévient lorsqu’il en reste 10.
- Les minutes sont renouvelées le 1er. D’ici là, vous pouvez toujours utiliser le microphone dans un chat.
- Si vous utilisez votre propre clé d’API OpenAI, Parler continue avec cette clé une fois les minutes épuisées. OpenAI vous facture à la minute et la barre vous l’indique.

Sur votre propre ordinateur, votre Machine doit disposer de l’un des éléments suivants :

- Une connexion à ChatGPT : incluse dans les forfaits qui le proposent.
- Une clé d’API OpenAI : OpenAI vous facture à la minute et la barre vous l’indique. Si vous avez les deux, votre Machine utilise la clé.

**Paramètres**, **Général**, **Saisie vocale** indique si Parler en direct est prêt. Sans OpenAI, l’onde n’apparaît pas. Après un redémarrage ou une nouvelle connexion, il peut falloir une ou deux minutes pour qu’elle réapparaisse. Votre audio passe directement de votre navigateur à OpenAI, ou à Microsoft Azure pour les minutes incluses.

## En cas de problème

- **Le microphone est bloqué** : autorisez l’accès au microphone pour ce site dans les paramètres de votre navigateur.
- **Le microphone est désactivé pour The Machine** : dans l’app de bureau, activez-le dans les paramètres de votre ordinateur. Sur Mac : Réglages Système, Confidentialité et sécurité, Microphone.
- **Impossible de démarrer le microphone** : une autre app l’utilise peut-être. Fermez cette app et réessayez.
- **Impossible de démarrer Parler en direct** : vérifiez votre connexion à ChatGPT ou votre clé OpenAI, puis réessayez.
- **Le démarrage de Parler a pris trop de temps** ou l’IA de votre Machine **ne répond pas** : réessayez dans une minute.
- **Parler en direct a perdu la connexion** : recommencez. Les propos échangés restent dans le chat.
- Si elle indique qu’elle ne comprend pas ce que vous dites, vérifiez votre microphone ou écrivez dans le chat.
