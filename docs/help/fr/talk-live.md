---
title: Parler en direct
area: cards
summary: Une conversation orale avec The Machine au sujet d’une tâche, avec la voix d’OpenAI. Elle se déroule dans le chat de la tâche et n’envoie un brouillon qu’après votre accord.
covers: talk-live
code: machine/talk_live.py, machine/gpt_live.py, helpers/talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: 0dc851a2fcac51b7
---
## Lancer une conversation

Dans le chat d’une tâche, touchez l’onde à côté du micro et autorisez l’accès au microphone si la demande s’affiche. Quand la barre indique **En direct**, parlez comme au téléphone. The Machine vous répond à voix haute. Parlez par-dessus pour l’interrompre.

Elle connaît cette tâche : ses messages, son brouillon et son chat. Elle peut aussi consulter vos autres tâches. Dites « marque cette tâche comme faite », « mets-la en attente jusqu’à demain à 9 h » ou « pas nécessaire » et elle s’en charge. Dites « non, pas celle-là » juste après pour annuler. « Demain » désigne le jour suivant, même le week-end, et elle vous indique le jour où la tâche réapparaît. Les heures suivent le fuseau horaire de vos [Heures de travail](work-hours.md).

Elle comprend la langue de l’application ainsi que les langues répertoriées par votre navigateur. Sur une Machine hébergée avec la nouvelle voix, elle parle une seule langue : celle définie dans Saisie vocale ou, à défaut, celle de l’application. Demandez-lui de parler une autre langue et elle changera. Les toux, les bruits et les autres langues ne reçoivent pas de réponse et ne figurent pas dans la transcription.

La barre contient **Couper le micro** et **Terminer**. Dites au revoir pour mettre fin à l’appel. Une conversation dure jusqu’à 10 minutes, avec un compte à rebours pendant la dernière minute. Recommencez pour continuer.

## Parcourir toutes vos tâches à l’oral

Touchez **Parler** dans la barre latérale, ou dans le menu sur un téléphone. The Machine vous indique combien de tâches vous attendent et parcourt celles de **Pour vous** une par une, dans l’ordre de votre liste. Elle vous prévient lorsqu’une tâche marquée **En préparation…** est prête.

Parler a sa propre page : la tâche en cours s’affiche en haut, avec son brouillon et **Ouvrir le chat**. Pendant que votre Machine travaille sur cette tâche, le robot apparaît en bas, avec son activité en dessous, par exemple « Rédaction du brouillon ».

Demandez-lui de lire un brouillon, de le modifier, de le mettre en attente, de le marquer comme fait ou de passer au suivant. Ce que vous dites au sujet d’une tâche est ajouté à son chat. Elle signale les nouvelles tâches lors d’une pause. Dites « ajoute une tâche pour… » pour en ajouter une sans perdre votre place.

Lors du nettoyage des spams ou des newsletters, elle nomme chaque e-mail en quelques mots et vous demande quoi faire. Répondez comme à une personne : « tous les spams », « garde le deuxième » ou « passe » pour le laisser de côté. Elle vous relit vos choix et ne les enregistre qu’après un oui sans ambiguïté, par exemple **Enregistrer les choix**. Rien ne change avant cela.

Pour une étape impossible à réaliser à l’oral, comme **Conserver** ou **Annuler** pour un abonnement, une connexion ou un brouillon à copier, elle vous indique qu’il faut utiliser l’écran, puis passe à la suite. Vous pouvez toujours marquer une tâche comme faite ou la mettre en attente.

Posez une question sur une personne, une organisation, un projet, une réunion ou une promesse : elle fait une recherche et vous montre le résultat. Elle peut lire ce qui précède et suit un message, ou répertorier les messages selon leur expéditeur et leur date. Elle peut aussi écarter, renommer ou rouvrir des tâches, y compris celles de **Fait / écarté**. Pour toute autre demande, elle la transmet au chat d’une nouvelle tâche et vous communique la réponse.

Elle se souvient de vos conversations précédentes. Demandez « qu’est-ce que j’ai décidé pour le séminaire ? » et elle vous répond, en vous indiquant quand vous l’avez dit. Seul le bouton **Parler** de la barre latérale permet cette fonction.

Vous pouvez utiliser d’autres pages entre-temps : la barre reste en bas, et **Parler** vous y ramène. Cette conversation dure jusqu’à 30 minutes. Elle continue en arrière-plan sur les ordinateurs et les appareils Android. Sur iPhone, elle s’arrête lorsque l’application quitte l’écran.

Actualiser ou fermer la page met fin à la conversation. Si elle est toujours ouverte sur un autre appareil, choisissez **L’arrêter et commencer ici**.

## Sur votre montre

Sur une montre Wear OS jumelée, **Parler** sur l’écran principal, la tuile **Parler** ou le bouton assistant à appui prolongé de la montre, après ses [réponses instantanées](wear-os.md#instant-answers), lance la fonction Parler complète de la barre latérale. Elle parcourt **Pour vous** une tâche à la fois, gère les brouillons, les recherches, les conversations précédentes, les demandes « fais-le » et les signalements de bugs. Ouvrir une tâche sur la montre vous propose aussi **Parler** pour cette tâche uniquement.

Le son passe par le micro et le haut-parleur de la montre, ou par des écouteurs Bluetooth connectés, le cas échéant. La session en direct fonctionne dans l’application du téléphone jumelé. Si le téléphone n’est pas connecté, la montre affiche **Téléphone non connecté** et ne démarre pas.

Parler sur la montre ne compte pas comme une consultation du brouillon à l’écran. Pour le lire vous-même, ouvrez-le sur votre téléphone ou votre ordinateur.

Les mêmes règles s’appliquent à l’envoi : les brouillons sont lus en entier, avec tous les destinataires en Cc et Cci, l’objet, les fichiers et le texte. Un oui sans ambiguïté est nécessaire. Le compte à rebours de **Annuler** s’affiche sur l’écran de la montre et peut aussi être suivi à l’oral. Les brouillons trop longs doivent être consultés à l’écran. La montre affiche **En direct**, la tâche en cours, **Couper le micro**, **Terminer** et le compte à rebours de la dernière minute. La conversation continue même écran éteint et se termine quand vous dites au revoir. Consultez l’[Application pour montre Wear OS](wear-os.md).

## Faire des demandes et envoyer après confirmation

Demandez quelque chose, par exemple « rédige une réponse pour dire que jeudi me convient », et The Machine transmet votre demande au chat de la tâche comme si vous l’aviez saisie. Le chat suit ses règles habituelles.

Le chat peut aussi faire des recherches, par exemple sur les horaires d’ouverture d’un magasin. Il vous indique qu’il est en train de chercher et vous pouvez continuer à parler. Quand la réponse est prête, The Machine vous la communique et vous indique où elle l’a trouvée.

Pour envoyer un brouillon, dites-le. The Machine le lit à voix haute, en indiquant les destinataires, tous les Cc et Cci, l’objet, les fichiers éventuels et le texte, puis vous demande par exemple : « Envoyer cette réponse par e-mail à Sam ? ». Vous pouvez garder votre téléphone dans votre poche. Répondez clairement oui, par exemple « oui, envoie-le », et le brouillon est envoyé.

- Elle envoie exactement le brouillon qu’elle a lu. Si elle a omis une personne, un destinataire en Cc ou Cci, un fichier, un montant, une négation ou la destination d’un lien, rien n’est envoyé et elle vous indique ce qui manque. Si elle omet un élément deux fois, le brouillon vous attend à l’écran. Si le brouillon change, elle le relit et vous redemande confirmation.
- Si un brouillon est trop long à lire à voix haute, soit plus de 4 000 caractères ou plus de 20 personnes, il vous attend à l’écran. Une question sans réponse au bout de 3 minutes expire.
- Sans oui clair, rien n’est envoyé. Votre oui doit répondre à la question sur l’envoi, l’événement ou le problème. Un oui à « Voulez-vous que je le relise ? » ne fait rien.
- Un brouillon que vous avez déjà vu ou entendu n’est pas relu. The Machine demande simplement, par exemple : « L’envoyer à Pat ? ».
- La même chose s’applique aux autres étapes d’une tâche : ajouter des événements, inviter des personnes ou modifier un problème Linear. Parler vous indique ce qui va se passer, et un seul oui peut en confirmer plusieurs.
- « Qu’est-ce que j’ai envoyé ? » fait lire à voix haute le message envoyé.
- Certaines étapes nécessitent l’écran : la dernière étape sur un site, comme envoyer un formulaire, réserver, payer ou accepter des conditions, se connecter ou transmettre une tâche à un collègue. Parler vous l’indique et le bouton se trouve sur sa carte. Demandez pourquoi pour obtenir une explication.
- Les événements et les problèmes peuvent être créés à l’oral avec la nouvelle voix. Un événement associé à son propre fuseau horaire doit être traité à l’écran. Tous les autres sont indiqués selon votre heure locale.
- Pour un événement ou un problème, elle pose une seule question complète : quoi, quand, où, quelle note et pour qui. Si elle reformule la question, elle la pose une dernière fois. Elle dit ensuite « Veuillez approuver cet élément à l’écran » et l’ouvre à l’écran.
- Dites « envoie tous ceux qui sont prêts » et elle nomme tout le monde dans une seule question. Un seul oui les envoie tous.
- Après votre oui, Parler affiche **Annuler** avec un compte à rebours. Touchez le bouton, ou dites « annule » ou « attends ». Elle confirme « Annulé » dès qu’elle en est sûre, ou vous indique qu’il est trop tard.
- Si l’appel prend fin avant que Parler sache si quelque chose a été envoyé, elle vous le dit. La tâche l’indique également.
- Après l’envoi, Parler dit « Envoyé. » et la tâche affiche **Envoyé à** cette personne, avec l’heure. En cas d’échec, Parler vous en explique la raison. Demandez « est-ce envoyé ? » à tout moment : elle vérifie, sans jamais deviner.

Vous pouvez aussi toucher **Approuver**.

Dites « fais-le » pour lancer The Machine sur la tâche, comme avec **Faire**. Dites « signale un bug » pour envoyer un rapport de bug, comme avec **Signaler un bug** dans l’aide.

## Choisir une voix

Dans **Paramètres**, **Général**, sous **Saisie vocale**, choisissez une **Voix**, puis touchez Lecture pour l’écouter. **Cedar** est la voix par défaut. La voix Cove de ChatGPT n’est pas disponible.

## Un historique dans le chat

Tout ce qui est dit apparaît dans le chat de la tâche, sous une ligne **Conversation en direct**, pour que vous puissiez le relire plus tard.

## Ce qu’il vous faut

Sur une Machine hébergée par nos soins, Parler en direct fonctionne avec n’importe quelle IA et inclut 60 minutes par mois.

- La première fois, l’application vous demande si votre voix peut être envoyée à Microsoft Azure.
- **Paramètres**, **Général**, **Saisie vocale** indique le nombre de minutes restantes. Parler vous avertit lorsqu’il en reste 10.
- De nouvelles minutes sont ajoutées le 1er du mois. En attendant, vous pouvez toujours utiliser le microphone dans un chat.
- Si vous avez votre propre clé API OpenAI, Parler continue de fonctionner avec votre clé une fois les minutes incluses épuisées. OpenAI facture chaque minute et la barre vous l’indique.

Sur votre propre ordinateur, votre Machine a besoin de l’un des éléments suivants :

- Une connexion ChatGPT : incluse dans les offres qui la proposent.
- Une clé API OpenAI : OpenAI facture chaque minute et la barre vous l’indique. Si vous avez les deux, votre Machine utilise la clé.

**Paramètres**, **Général**, **Saisie vocale** indique si Parler en direct est prêt. Sans OpenAI, l’onde ne s’affiche pas. Après un redémarrage ou une nouvelle connexion, elle peut mettre une minute ou deux à réapparaître. L’audio passe directement de votre navigateur à OpenAI, ou à Microsoft Azure pour les minutes incluses.

## En cas de problème

- **Le microphone est bloqué** : autorisez l’accès au microphone pour ce site dans les paramètres de votre navigateur.
- **Le microphone est désactivé pour The Machine** : dans l’application de bureau, activez-le dans les paramètres de votre ordinateur. Sur Mac : Réglages Système, Confidentialité et sécurité, Microphone.
- **Le microphone n’a pas pu démarrer** : une autre application l’utilise peut-être. Fermez cette application et réessayez.
- **Parler en direct n’a pas pu démarrer** : vérifiez votre connexion ChatGPT ou votre clé OpenAI, puis réessayez.
- **Parler a mis trop de temps à démarrer** ou l’IA de votre Machine **ne répond pas** : réessayez dans une minute.
- **Parler s’est arrêté tout seul** : le service vocal a mis fin à l’appel. Vous entendez deux notes brèves et Parler vous indique si quelque chose a quand même été envoyé. Recommencez pour continuer.
- **Parler en direct a perdu la connexion** : recommencez. Ce qui a été dit reste dans le chat.
- Si l’application vous indique qu’elle n’arrive pas à comprendre vos paroles, vérifiez votre microphone ou écrivez dans le chat.
