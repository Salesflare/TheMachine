---
title: Parler en direct
area: cards
summary: Une conversation orale avec The Machine au sujet d’une tâche, avec la voix d’OpenAI. Elle se déroule dans le chat de la tâche et n’envoie un brouillon qu’après votre accord.
covers: talk-live
code: machine/talk_live.py, machine/gpt_live.py, machine/voice/codex_voice.py, helpers/talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: c879fb8c2c9be8b5
---
## Lancer une conversation

Dans le chat d’une tâche, touchez l’onde à côté du micro et autorisez l’accès au microphone si vous y êtes invité. Quand le micro et **×** s’affichent à côté de la zone de message, parlez comme au téléphone. The Machine vous répond à voix haute. Parlez en même temps pour l’interrompre.

Elle connaît cette tâche : ses messages, son brouillon et son chat. Elle peut aussi consulter vos autres tâches. Dites « marque ça comme fait », « mets-la en attente jusqu’à demain à 9 h » ou « pas nécessaire » et elle s’en charge. Dites « non, pas ça » juste après pour annuler. « Demain », c’est bien le lendemain, même si c’est un week-end, et elle vous indique le jour où la tâche réapparaît. Les heures suivent le fuseau horaire de vos [Heures de travail](work-hours.md).

Elle écoute dans la langue de l’application, celles répertoriées par votre navigateur et celles dans lesquelles vous écrivez vos messages, trois au maximum. Sur une Machine hébergée chez nous avec la nouvelle voix, elle parle une seule langue : celle définie dans **Saisie vocale** ou, à défaut, celle de l’application. Demandez-lui de passer à une autre langue et elle change. Les toux, le bruit et les autres langues n’obtiennent aucune réponse et ne figurent pas dans la transcription.

Pendant qu’elle effectue une recherche, une petite pastille sous l’icône du robot indique ce qu’elle fait, par exemple « Recherche dans vos messages ». Elle disparaît quand la réponse arrive. La même pastille indique qu’elle se connecte, qu’elle attend votre confirmation ou que le temps est presque écoulé.

Le robot l’indique aussi. Il écoute pendant que vous parlez, parle quand The Machine vous répond, et lit ou réfléchit pendant qu’elle fait une recherche. Il lève le pouce quand il a entendu votre oui, tient une clé à molette quand il s’occupe d’une tâche que vous lui avez confiée, et montre une coche quand c’est terminé. Il reste immobile si votre appareil demande moins d’animations.

À côté de la zone de message, le micro permet de couper le son et **×** met fin à la conversation. Si vous y mettez fin pendant qu’elle effectue une recherche avec votre forfait ChatGPT, la réponse apparaît dans le chat sous forme de texte. Dites au revoir pour mettre fin à la conversation. Elle dure jusqu’à 10 minutes, avec un compte à rebours pendant la dernière minute. Relancez une conversation pour reprendre.

## Parcourir toutes vos tâches à l’oral

Ouvrez [Chat](main-chat.md#talk-with-it) dans le menu et touchez l’onde dans la zone de message. The Machine indique combien de tâches vous attendent, puis s’occupe une à une de celles de **Pour vous**, dans l’ordre de votre liste. Elle vous prévient lorsqu’une tâche marquée **En préparation…** est prête.

Tout ce que vous dites, vous et The Machine, apparaît dans **Chat** et y reste. La tâche concernée s’affiche sous forme de carte avec son brouillon.

Demandez-lui de lire un brouillon, de le modifier, de le mettre en attente, de le marquer comme fait ou de passer à la tâche suivante. Le chat de la tâche indique seulement que vous en avez parlé. Elle signale les nouvelles tâches pendant une pause. Dites « ajoute une tâche à… » pour en ajouter une sans perdre où vous en êtes.

Lors du nettoyage des spams ou des newsletters, elle décrit chaque e-mail en quelques mots et vous demande quoi faire. Répondez comme à une personne : « tout est du spam », « garde le deuxième » ou « passe » pour le laisser de côté. Elle vous relit vos choix et ne les enregistre qu’après un oui clair, comme le fait **Enregistrer les choix**. Rien ne change dans la tâche avant cela.

Pour une étape qu’elle ne peut pas effectuer à l’oral, comme Garder ou Annuler pour des abonnements, une connexion ou un brouillon à copier, elle vous indique qu’il faut passer à l’écran, puis continue. Vous pouvez toujours marquer la tâche comme faite ou la mettre en attente.

Posez une question sur une personne, une organisation, un projet, une réunion ou une promesse. Elle fait une recherche et vous montre le résultat. Elle peut lire ce qui précède et suit un message, ou répertorier les messages selon leur expéditeur et leur date. Elle peut aussi écarter, renommer ou rouvrir des tâches, y compris celles qui sont dans **Fait / écarté**. Pour toute autre demande, elle transmet la question au chat d’une nouvelle tâche et vous donne la réponse.

Si la réponse concerne l’une de vos tâches, celle-ci s’ouvre. Vous pouvez changer de langue à tout moment en formulant une phrase complète.

Elle se souvient de vos conversations précédentes. Demandez-lui : « Qu’est-ce que j’avais décidé pour le séminaire d’équipe ? » Elle vous répond et vous indique quand vous l’avez dit. Seule la fonction **Parler** dans **Chat** le permet.

Vous pouvez ouvrir d’autres pages pendant ce temps : la barre reste en bas, et **Chat** vous ramène à la conversation. Elle dure jusqu’à 30 minutes. Elle continue en arrière-plan sur ordinateur et sur Android. Sur iPhone, elle s’arrête dès que l’application n’est plus à l’écran.

Actualiser ou fermer la page met fin à la conversation. Si elle est toujours ouverte sur un autre appareil, choisissez **L’arrêter et commencer ici**.

## Sur votre montre

Sur une montre Wear OS associée, **Parler** depuis l’écran principal, la tuile **Parler** ou le bouton de l’assistant activé par un appui long (après ses [réponses instantanées](wear-os.md#instant-answers)) lance la même conversation : elle parcourt les tâches de **Pour vous** une à une et peut traiter les brouillons, faire des recherches, reprendre les échanges précédents, « faire » et « signaler un bug ». Ouvrir une tâche sur la montre propose aussi **Parler**, pour cette tâche uniquement.

Le son passe par le micro et le haut-parleur de la montre, ou par les écouteurs Bluetooth connectés, le cas échéant. La session en direct se déroule dans l’application du téléphone associé. Si le téléphone n’est pas connecté, la montre affiche **Téléphone non connecté** et ne démarre pas.

Parler sur la montre ne compte pas comme la consultation d’un brouillon à l’écran. Pour en lire un vous-même, ouvrez-le sur votre téléphone ou votre ordinateur.

Les envois suivent exactement les mêmes règles : les brouillons sont lus intégralement, avec chaque destinataire en Cc et Cci, l’objet, les fichiers et le texte. Un oui clair est nécessaire. Le compte à rebours d’**Annuler** s’affiche sur l’écran de la montre et est annoncé à l’oral. Les brouillons trop longs doivent être traités à l’écran. La montre affiche **En direct**, la tâche en cours, **Couper le micro**, **Terminer** et le compte à rebours de la dernière minute. La conversation continue écran éteint et prend fin quand vous dites au revoir. Consultez l’article [Application pour montre Wear OS](wear-os.md).

## Demander quelque chose et confirmer l’envoi

Demandez quelque chose, par exemple « rédige une réponse pour dire que jeudi me convient », et The Machine transmet la demande au chat de la tâche comme si vous l’aviez saisie. Le chat applique ses règles habituelles.

Le chat peut aussi faire des recherches, par exemple sur les horaires d’ouverture d’un magasin. Il vous indique qu’il est en train de chercher, et vous pouvez continuer à parler. Quand la réponse est prête, The Machine vous la donne et vous indique où elle l’a trouvée.

Pour envoyer un brouillon, dites-le. The Machine le lit à voix haute (les destinataires, chaque destinataire en Cc et Cci, l’objet, les fichiers et le texte), puis vous demande, par exemple : « Envoyer cette réponse par e-mail à Sam ? » Vous pouvez garder votre téléphone dans votre poche. Répondez clairement oui, par exemple « oui, envoie-le », et le brouillon est envoyé.

- Elle envoie exactement le brouillon qu’elle a lu. Si elle a omis une personne, un destinataire en Cc ou Cci, un fichier, un montant, une négation ou la destination d’un lien, rien n’est envoyé et elle vous indique ce qu’elle a omis. Après deux omissions, le brouillon vous attend à l’écran. Si le brouillon change, elle le relit et vous redemande confirmation.
- Les brouillons trop longs à lire à voix haute (plus de 4 000 caractères ou plus de 20 personnes) vous attendent à l’écran. Une question sans réponse au bout de 3 minutes expire.
- Sans oui clair, rien n’est envoyé. Votre oui doit répondre à la question sur l’envoi, l’événement ou le ticket. Répondre oui à « Voulez-vous que je le relise ? » ne fait rien.
- Un brouillon que vous avez déjà vu ou entendu n’est pas relu. Elle demande seulement, par exemple : « L’envoyer à Pat ? »
- La même règle s’applique aux autres étapes d’une tâche : ajouter des événements, inviter des personnes ou modifier un ticket Linear. Parler vous indique ce qui va se passer, et un seul oui peut confirmer plusieurs actions.
- Demandez « qu’est-ce que j’ai envoyé ? » pour entendre le message envoyé.
- Certaines actions nécessitent l’écran : la dernière étape sur un site (envoyer un formulaire, réserver, payer ou accepter des conditions), se connecter ou transmettre une tâche à un collègue. Parler vous le signale et le bouton se trouve sur la carte correspondante. Demandez pourquoi pour avoir une explication.
- Inviter des personnes avec une note plus longue, ou ajouter plus de six événements à la fois, nécessite d’abord de passer à l’écran. Ensuite, un oui suffit.
- Les événements et les tickets peuvent être traités à l’oral avec la nouvelle voix. Un événement situé dans un fuseau horaire qui lui est propre doit être traité à l’écran. Tous les autres horaires sont indiqués selon votre fuseau.
- Pour un événement ou un ticket, elle pose une seule question courte : quoi, quand et qui. Dites oui dès que vous savez de quoi il s’agit, avec vos propres mots. Si une information n’a pas encore été donnée, comme une deuxième personne invitée, elle vous interroge uniquement sur ce point. « Oui, mais jusqu’à 1 h » modifie d’abord l’heure. Si elle ne reçoit pas de oui après deux essais, elle vous indique sur quel bouton appuyer et ouvre l’écran correspondant.
- Dites « envoie tous ceux qui sont prêts » et elle nomme tout le monde dans une seule question. Un oui les envoie tous.
- Après un oui, **Parler** affiche **Annuler** avec un compte à rebours. Touchez le bouton ou dites « annule », « attends » ou « n’envoie pas ». En cas de doute, l’envoi est annulé. Parler vous indique « Annulé » une fois que c’est certain, ou vous prévient qu’il est trop tard.
- Si l’appel se termine avant que Parler sache si un élément a été envoyé, elle vous le signale. La tâche l’indique.
- Après l’envoi, Parler dit « Envoyé. » et la tâche indique **Envoyé à** la personne, avec l’heure. En cas d’échec, Parler vous en explique la raison. Demandez « est-ce envoyé ? » à tout moment : elle vérifie au lieu de deviner.

Vous pouvez aussi toucher **Approuver**.

Dites « fais-le » pour lancer The Machine sur la tâche, comme avec **Faire**. Dites « signale un bug » pour envoyer un rapport de bug, comme avec **Signaler un bug** dans Aide.

## Choisir une voix

Dans **Paramètres**, **Général**, sous **Saisie vocale**, choisissez une **Voix**, puis touchez le bouton de lecture pour l’écouter. **Cedar** est la voix par défaut. Les voix propres à ChatGPT, comme Cove, sont disponibles uniquement si vous [parlez avec votre forfait ChatGPT](talk-live.md#talk-on-your-chatgpt-plan).

## Un historique dans le chat

Tout ce qui est dit est ajouté au chat de la tâche, sous la ligne **Conversation en direct**, pour que vous puissiez le relire plus tard.

## Prérequis

Sur une Machine hébergée chez nous, Parler en direct fonctionne avec n’importe quelle IA et comprend 60 minutes par mois.

- La première fois, l’application vous demande si votre voix peut être envoyée à Microsoft Azure.
- **Paramètres**, **Général**, **Saisie vocale** indiquent le nombre de minutes restantes. Parler vous prévient quand il en reste 10.
- Le compteur est réinitialisé le 1er du mois. En attendant, vous pouvez toujours utiliser le microphone dans un chat.
- Si vous avez votre propre clé API OpenAI, Parler continue de fonctionner avec cette clé une fois les minutes incluses épuisées. OpenAI facture à la minute et la barre vous l’indique.

Sur votre propre ordinateur, votre Machine doit disposer de l’un des éléments suivants :

- Une connexion ChatGPT : incluse dans les forfaits qui la proposent.
- Une clé API OpenAI : OpenAI facture à la minute et la barre vous l’indique. Si votre Machine dispose des deux, elle utilise la clé.

**Paramètres**, **Général**, **Saisie vocale** indiquent si Parler en direct est prêt. Sans OpenAI, l’onde ne s’affiche pas. Après un redémarrage ou une nouvelle connexion, elle peut mettre une ou deux minutes à réapparaître. Le son passe directement de votre navigateur à OpenAI, ou à Microsoft Azure pour les minutes incluses.

## Parler avec votre forfait ChatGPT

Sur votre propre ordinateur, vous pouvez utiliser la voix dans [Chat](main-chat.md#talk-with-it) avec votre forfait ChatGPT payant, via Codex d’OpenAI, sans frais à la minute.

1. Touchez l’onde. La première fois, appuyez sur **Télécharger** (environ 100 Mo).
2. Appuyez sur **Commencer à parler**, ou sur **Ouvrir ChatGPT** si vous n’y êtes pas encore connecté à Codex.

Elle utilise la voix choisie dans ChatGPT, comme Cove. Pour la changer, ouvrez ChatGPT, puis accédez aux paramètres de voix. La prochaine conversation utilisera cette voix. La réponse prend quelques secondes de plus qu’avec une clé OpenAI. Quand votre forfait ne vous permet plus de parler, elle vous le signale. Vous pouvez toujours écrire.

## Parler dans l’application Claude

Vous n’avez que Claude ? Parlez dans l’application Claude avec The Machine connectée : consultez [Parler dans l’application Claude](ai-connections.md#talk-to-it-in-the-claude-app).

## En cas de problème

- **Le microphone est bloqué** : autorisez l’accès au microphone pour ce site dans les paramètres de votre navigateur.
- **Le micro est désactivé pour The Machine** : dans l’application de bureau, activez-le dans les paramètres de votre ordinateur. Sur Mac : Réglages Système, Confidentialité et sécurité, Microphone.
- **Le microphone n’a pas pu démarrer** : une autre application l’utilise peut-être. Fermez-la et réessayez.
- **Parler en direct n’a pas pu démarrer** : vérifiez votre connexion ChatGPT ou votre clé OpenAI, puis réessayez.
- **Parler a mis trop de temps à démarrer** ou l’IA de votre Machine **ne répond pas** : réessayez dans une minute.
- **Parler s’est arrêté tout seul** : le service vocal a mis fin à l’appel, ce qui arrive parfois quand il détecte certains mots anodins. En général, Parler reprend au bout d’un moment sur la même tâche, et le brouillon qu’elle lisait reste à l’écran, prêt à être envoyé. Si elle ne peut pas reprendre, vous entendez deux bips courts et Parler vous indique si quelque chose a quand même été envoyé. Recommencez pour continuer.
- **Parler nécessite un forfait ChatGPT payant** : OpenAI ne propose pas cette voix avec le forfait gratuit. Vous pouvez toujours écrire.
- **Parler avec Codex ne fonctionne pas pour le moment** : OpenAI a peut-être modifié quelque chose. Vous pouvez toujours écrire. Une mise à jour de The Machine pourrait rétablir cette fonction.
- **Parler en direct a perdu la connexion** : recommencez. Les paroles prononcées restent dans le chat.
- Si elle dit qu’elle ne comprend pas vos paroles, vérifiez votre microphone ou écrivez dans le chat.
