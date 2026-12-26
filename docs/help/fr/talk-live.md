---
title: Parler en direct
area: cards
summary: Une conversation orale avec The Machine au sujet d’une tâche, avec la voix d’OpenAI. Elle se déroule dans le chat de la tâche et n’envoie un brouillon qu’après votre accord.
covers: talk-live
code: machine/talk_live.py, machine/gpt_live.py, helpers/talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: f6249e74b461e3b2
---
## Démarrer une conversation

Dans le chat d’une tâche, touchez l’onde à côté du micro et autorisez l’accès au micro si une demande s’affiche. Quand la barre indique **En direct**, parlez comme lors d’un appel. The Machine vous répond à voix haute. Parlez par-dessus pour l’interrompre.

Elle connaît cette tâche : ses messages, son brouillon et son chat. Elle peut aussi rechercher vos autres tâches. Dites « marquer comme fait », « mettre en attente jusqu’à demain à 9 h » ou « pas nécessaire », et elle le fait. Dites « non, pas ça » juste après pour annuler. Les heures suivent le fuseau horaire de vos [Heures de travail](work-hours.md).

Elle comprend la langue de l’app et celles répertoriées par votre navigateur. Sur une Machine hébergée chez nous avec la nouvelle voix, elle parle une seule langue : celle définie pour la saisie vocale, ou celle de l’app si aucune langue n’est définie. Demandez-lui de parler une autre langue et elle change. Les toux, les bruits et les autres langues ne reçoivent pas de réponse et ne figurent pas dans la transcription.

La barre contient **Couper le micro** et **Terminer**. Dites au revoir et la conversation se termine automatiquement. Elle dure jusqu’à 10 minutes, avec un compte à rebours pendant la dernière minute. Recommencez pour continuer.

## Parler de toutes vos tâches

Touchez **Parler** dans la barre latérale, ou dans le menu sur un téléphone. The Machine indique combien de tâches vous attendent et traite celles de **Pour vous** une par une, dans l’ordre de votre liste. Elle vous indique quand une tâche marquée **En préparation…** est prête.

La fonction Parler a sa propre page : la tâche en cours s’affiche en haut, avec son brouillon et **Ouvrir le chat**. Pendant que votre Machine travaille sur cette tâche, le robot l’affiche en bas et indique dessous ce qu’il fait, par exemple « Rédaction du brouillon ».

Demandez-lui de lire un brouillon, de le modifier, de le mettre en attente, de le marquer comme fait ou de passer au suivant. Ce que vous dites au sujet d’une tâche apparaît dans son chat. Elle mentionne les nouvelles tâches lors d’une pause. Dites « ajouter une tâche pour… » pour en ajouter une sans perdre votre place.

Lors du nettoyage des spams ou des newsletters, elle nomme chaque e-mail en quelques mots et vous demande quoi faire. Répondez comme vous le feriez à quelqu’un : « tous les spams », « garder le deuxième » ou « passer » pour le laisser de côté. Elle répète vos choix et ne les enregistre qu’après un oui clair, par exemple en touchant **Enregistrer les choix**. Rien ne change avant cela.

Pour une étape impossible à réaliser à la voix, comme choisir Conserver ou Annuler pour un abonnement, se connecter ou copier un brouillon, elle vous indique qu’il faut passer par l’écran, puis continue. Vous pouvez toujours marquer une tâche comme faite ou la mettre en attente.

Posez une question sur une personne, une organisation, un projet, une réunion ou une promesse : elle fait une recherche et vous montre le résultat. Elle peut lire ce qui précède ou suit un message, ou répertorier les messages par expéditeur et par date. Elle peut aussi écarter, renommer ou rouvrir des tâches, y compris celles marquées **Fait / écarté**. Pour toute autre question, elle la transmet au chat d’une nouvelle tâche et vous donne la réponse.

Elle se souvient de vos conversations précédentes. Demandez « qu’est-ce que j’ai décidé pour le séminaire ? » : elle vous répond et vous indique quand vous l’avez dit. Seule la fonction Parler de la barre latérale le permet.

Vous pouvez utiliser d’autres pages entre-temps : la barre reste en bas et **Parler** vous y ramène. Cette conversation dure jusqu’à 30 minutes. Elle continue en arrière-plan sur ordinateur et sur Android. Sur iPhone, elle s’arrête quand l’app n’est plus à l’écran.

Recharger ou fermer la page met fin à la conversation. Si elle est toujours ouverte sur un autre appareil, choisissez **L’arrêter et commencer ici**.

## Sur votre montre

Sur une montre Wear OS jumelée, **Parler** sur l’écran principal, la tuile **Parler** ou le bouton assistant à pression prolongée de la montre, après ses [réponses instantanées](wear-os.md#instant-answers), lance la fonction Parler complète de la barre latérale. Elle traite les tâches de **Pour vous** une par une, les brouillons, les recherches, les conversations précédentes, les demandes « fais-le » et « signaler un bug ». Ouvrir une tâche sur la montre propose aussi **Parler** pour cette tâche uniquement.

Le son passe par le micro et le haut-parleur de la montre, ou par les écouteurs Bluetooth connectés, le cas échéant. La session en direct se déroule dans l’app du téléphone jumelé. Si le téléphone n’est pas connecté, la montre affiche **Téléphone non connecté** et ne démarre pas.

Parler sur la montre ne compte pas comme la consultation d’un brouillon à l’écran. Pour le lire vous-même, ouvrez-le sur votre téléphone ou votre ordinateur.

L’envoi suit exactement les mêmes règles : les brouillons sont lus en entier, avec chaque Cc, Cci, objet, fichier et texte. Un oui clair est nécessaire. Le compte à rebours d’**Annuler** s’affiche sur l’écran de la montre et peut aussi être donné à la voix. Les brouillons trop longs attendent que vous passiez à l’écran. La montre affiche **En direct**, la tâche en cours, **Couper le micro**, **Terminer** et le compte à rebours de la dernière minute. La conversation continue écran éteint et se termine quand vous dites au revoir. Consultez l’[Application pour montre Wear OS](wear-os.md).

## Demander quelque chose et envoyer après confirmation

Demandez quelque chose, par exemple « rédige une réponse pour dire que jeudi me convient », et The Machine transmet votre demande au chat de la tâche, comme si vous l’aviez saisie. Le chat suit ses règles habituelles.

Le chat peut aussi rechercher des informations, comme les horaires d’ouverture d’un magasin. Il indique qu’il effectue une recherche, et vous pouvez continuer à parler. Quand la réponse est prête, The Machine vous la communique et vous indique où elle l’a trouvée.

Pour envoyer un brouillon, dites-le. The Machine le lit à voix haute, y compris le destinataire, chaque Cc et Cci, l’objet, les fichiers éventuels et le texte, puis vous demande par exemple : « Envoyer cette réponse à Sam par e-mail ? ». Vous pouvez garder votre téléphone dans votre poche. Donnez un oui clair, comme « oui, envoie-le », et le brouillon est envoyé.

- Elle envoie exactement le brouillon qu’elle a lu. Si elle a omis une personne, un Cc ou un Cci, un fichier, un montant, une négation ou la destination d’un lien, rien n’est envoyé et elle vous indique ce qui manque. Si elle omet quelque chose deux fois, le brouillon vous attend à l’écran. Si le brouillon change, elle le lit et vous demande à nouveau votre accord.
- Un brouillon trop long à lire à voix haute, de plus de 4 000 caractères ou adressé à plus de 20 personnes, vous attend à l’écran. Une demande sans réponse expire au bout de 3 minutes.
- Sans oui clair, rien n’est envoyé.
- Un brouillon que vous avez déjà vu ou entendu n’est pas lu une deuxième fois. The Machine demande simplement, par exemple : « L’envoyer à Pat ? ».
- La même chose s’applique aux autres étapes d’une tâche : ajouter des événements, inviter des personnes, modifier un ticket Linear. Parler indique ce qui va se passer et un seul oui peut en confirmer plusieurs.
- « Qu’est-ce que j’ai envoyé ? » vous fait entendre le message envoyé.
- Certaines actions nécessitent encore l’écran, comme se connecter, envoyer un formulaire ou transférer une tâche à un collègue. Parler vous le dit d’abord, et le bouton se trouve sur sa carte.
- Dites « envoyer tous ceux qui sont prêts » et The Machine nomme tous les destinataires dans une seule question. Un oui les envoie tous.
- Après votre accord, Parler affiche **Annuler** avec un compte à rebours. Touchez ce bouton ou dites « annuler » ou « attendez ».
- Une fois l’envoi effectué, Parler dit « Envoyé. » et la tâche indique **Envoyé à**, avec la personne et l’heure. En cas d’échec, Parler vous en explique la raison. Demandez « est-ce que c’est envoyé ? » quand vous voulez : elle vérifie et ne devine jamais.

Vous pouvez aussi toucher **Approuver**.

Dites « fais-le » pour lancer The Machine sur la tâche, comme avec **Faire**. Dites « signaler un bug » pour envoyer un rapport de bug, comme avec **Signaler un bug** dans l’aide.

## Choisir une voix

Dans **Paramètres**, **Général**, sous **Saisie vocale**, choisissez une **Voix**, puis touchez Lecture pour l’écouter. **Cedar** est la voix par défaut. La voix Cove de ChatGPT n’est pas disponible.

## Un historique dans le chat

Tout ce qui est dit apparaît dans le chat de la tâche, sous une ligne **Conversation en direct**, pour pouvoir le relire plus tard.

**S’entraîner à l’oral** dans le briefing d’une réunion, une version préliminaire désactivée par défaut, est une exception : vous répétez avec un interlocuteur simulé. Rien n’est conservé et aucune recherche ni aucun envoi n’est possible ([Agenda](calendar.md)).

## Ce dont vous avez besoin

Sur une Machine hébergée chez nous, Parler en direct fonctionne avec n’importe quelle IA et inclut 60 minutes par mois.

- La première fois, l’app vous demande si votre voix peut être envoyée à Microsoft Azure.
- **Paramètres**, **Général**, **Saisie vocale** indique le nombre de minutes restantes. Parler vous prévient quand il en reste 10.
- De nouvelles minutes sont disponibles le 1er du mois. D’ici là, vous pouvez toujours utiliser le micro dans un chat.
- Si vous avez votre propre clé API OpenAI, Parler continue de fonctionner avec cette clé une fois les minutes incluses épuisées. OpenAI la facture à la minute et la barre vous l’indique.

Sur votre propre ordinateur, votre Machine doit disposer de l’un des éléments suivants :

- Un compte ChatGPT : inclus dans les offres qui le proposent.
- Une clé API OpenAI : OpenAI la facture à la minute et la barre vous l’indique. Si vous disposez des deux, votre Machine utilise la clé.

**Paramètres**, **Général**, **Saisie vocale** indique si Parler en direct est prêt. Sans OpenAI, l’onde ne s’affiche pas. Après un redémarrage ou une nouvelle connexion, il peut falloir une ou deux minutes pour qu’elle réapparaisse. Le son passe directement de votre navigateur à OpenAI, ou à Microsoft Azure pour les minutes incluses.

## En cas de problème

- **Le micro est bloqué** : autorisez l’accès au micro pour ce site dans les paramètres de votre navigateur.
- **Le micro est désactivé pour The Machine** : dans l’app de bureau, activez-le dans les paramètres de votre ordinateur. Sur Mac : Réglages Système, Confidentialité et sécurité, Microphone.
- **Le micro n’a pas pu démarrer** : une autre app l’utilise peut-être. Fermez cette app et réessayez.
- **Parler en direct n’a pas pu démarrer** : vérifiez votre connexion à ChatGPT ou votre clé OpenAI, puis réessayez.
- **Le démarrage de Parler a pris trop de temps** ou l’IA de votre Machine **ne répond pas** : réessayez dans une minute.
- **Parler en direct a perdu la connexion** : recommencez. Ce qui a été dit reste dans le chat.
- Si l’app indique qu’elle ne comprend pas ce que vous dites, vérifiez votre micro ou écrivez dans le chat.
