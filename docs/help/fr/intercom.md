---
title: Intercom
area: connections
summary: Les conversations avec vos clients dans votre espace de travail Intercom. Les réponses ne sont envoyées qu’après votre validation, en votre nom.
covers: connector:intercom
code: connectors/intercom.py, intercom_send.py, onboarding.py
site: Sign in with Intercom, More sources, Remove
translated: f20834e97e4f9f49
---
## Ce que lit la connexion

Les conversations avec vos clients dans votre espace de travail Intercom : celles des 7 derniers jours au moment de la connexion, puis les nouvelles au fil de leur arrivée. Elle lit aussi le nom de l’espace de travail et du collègue associé à la connexion, ainsi que le nom du client à qui votre équipe a envoyé une conversation, pour pouvoir l’afficher.

La boîte de réception et le lecteur de messages préservent les espaces entre les paragraphes dans chaque bulle, y compris avec une connexion en lecture seule partagée avec vous. Les simples sauts de ligne restent tels quels. Les anciennes conversations retrouvent leur espacement lors d’une synchronisation normale.

## Ce qu’elle peut faire

Avec votre propre connexion **Se connecter avec Intercom**, elle peut répondre en votre nom dans une conversation, mais seulement après que vous avez appuyé sur **Envoyer** pour ce texte précis. Elle n’attribue, ne ferme et ne balise jamais les conversations, et n’ajoute pas de notes. Si vous partagez votre propre Intercom avec votre Fleet, vos réponses sont conservées. Une connexion Intercom partagée avec vous via votre Fleet permet uniquement de lire.

Les fichiers joints au brouillon sont envoyés avec la réponse, dans la même conversation : jusqu’à 10 fichiers, pour un total de 18 Mo. Ouvrez-les depuis la tâche avant d’envoyer votre réponse. Si Intercom refuse un fichier, la tâche vous le signale et rien n’est envoyé.

Cette connexion ne prend pas en charge les réactions aux messages.

## Tâches d’Intercom

Une tâche d’Intercom indique le nom du client. **Lire le message** ouvre la conversation, et le menu **⋮** contient **Ouvrir dans Intercom**. Chaque message est présenté sous le nom de son auteur : le client d’un côté, votre équipe et son bot de l’autre, y compris lorsqu’un collègue ou une campagne a lancé la conversation. La réponse est envoyée dans cette conversation, avec ses fichiers, sauf si vous demandez clairement un autre canal.

Une conversation dans une boîte de réception partagée de l’équipe reste attribuée à l’équipe, sauf si elle vous est attribuée, qu’elle vous est adressée ou qu’un collègue vous la transfère. Lorsqu’un collègue prend une conversation dans Intercom, la tâche correspondante se ferme automatiquement, avec l’option **Annuler**. Sur une connexion Intercom partagée avec vous, vos conversations sont celles attribuées au collègue sous le nom duquel vous écrivez.

Une tâche Intercom se ferme aussi automatiquement quand un membre de l’équipe ferme la conversation dans Intercom, ou y répond sans que le client ait écrit depuis, si la tâche demandait seulement une réponse. C’est aussi le cas si vous avez répondu juste avant l’arrivée de la tâche, avant que The Machine ne lise votre réponse. Une note, une mise en attente ou une réponse du bot ne compte pas.

Quand votre Machine ne peut pas répondre dans Intercom (connexion partagée avec vous en lecture seule, réponses désactivées ou connexion inactive), le brouillon est envoyé par e-mail à la place. La tâche en explique la raison et vous demande **Envoyer plutôt par e-mail ?** Pour répondre dans Intercom, appuyez sur **Connecter votre propre Intercom** dans la tâche et connectez-vous. La tâche est alors recréée sous forme de réponse dans Intercom. Rien n’est envoyé avant que vous ne le validiez.

Si votre propre connexion Intercom et une connexion partagée avec vous concernent le même espace de travail, une seule lit les conversations : la connexion partagée est mise en attente et ses conversations sont transférées vers la vôtre, une seule fois chacune.

## Connecter Intercom

1. Dans le tableau de bord : **Connexions**, **Clients**, Intercom. Ou, sur la page de configuration d’une Machine hébergée à app.themachine.computer/setup : **Autres sources**, Intercom. Sur votre propre ordinateur, associez d’abord la Machine à votre compte.
2. Appuyez sur **Se connecter avec Intercom**.
3. Autorisez The Machine (créée par Salesflare) dans Intercom. Vous revenez à la page où vous étiez.

Si vous vous connectez à un autre espace de travail, un deuxième compte Intercom est ajouté.

Vous vous êtes connecté avant décembre 2026 ? Intercom ne permet peut-être pas encore à The Machine de lire les contacts. Une conversation lancée par votre équipe peut alors afficher « Expéditeur inconnu ». Si c’est le cas, une tâche vous demande de **Reconnecter** une fois. Ensuite, le nom du client s’affiche aussi pour les conversations déjà importées, quelques-unes à la fois.

Le problème persiste après la reconnexion ? Vous ne pouvez alors pas autoriser les applications dans cet espace de travail. Demandez à un administrateur Intercom autorisé à installer des applications de se connecter à votre place.

Intercom est toujours considéré comme professionnel, pour l’entreprise indiquée dans le nom de son espace de travail.

## Partager avec votre Fleet Travail

Dans **Fleet**, ouvrez votre Fleet Travail, allez dans **Connexions partagées**, puis choisissez **Partager Intercom**. Vérifiez les noms et les adresses e-mail pour choisir qui y aura accès. Appuyez sur **Se connecter pour partager**, connectez-vous au même espace de travail et autorisez **The Machine (Read Only)**. Les collègues disposent d’une connexion distincte qui permet uniquement de lire. Votre propre connexion peut toujours envoyer des réponses. Si la connexion en lecture seule n’est pas encore disponible, le partage est en attente.

Vous partagez déjà votre propre connexion ? Dans **Connexions**, ouvrez Intercom et choisissez **Passer en lecture seule**. Les collègues peuvent continuer à lire pendant que vous vous connectez. Leurs Machines remplacent l’ancienne copie lors de leur prochaine synchronisation. Pour révoquer toute ancienne copie en dehors de The Machine, désinstallez **The Machine** dans Intercom, puis reconnectez votre propre connexion pour réactiver l’envoi de réponses.

Lorsqu’une personne quitte votre équipe ou que vous arrêtez le partage, sa Machine supprime la copie partagée. Pour révoquer une connexion en lecture seule dans Intercom, allez dans **Paramètres**, **Applis**, **Applications installées**, puis désinstallez **The Machine (Read Only)**. Votre propre connexion peut toujours envoyer des réponses. Si le partage est toujours actif, reconnectez-vous pour que vos collègues puissent continuer à lire.

Si vous avez partagé un jeton collé dans la CLI, remplacez-le par un jeton provenant d’une application dédiée en lecture seule lorsqu’une personne quitte votre équipe. Révoquez l’ancien jeton dans Intercom.

## Supprimer Intercom

- Dans le tableau de bord : **Connexions**, ouvrez Intercom, puis **Détails** et **Déconnecter**. La connexion cesse alors de lire les conversations. Les données déjà importées sont conservées.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté d’Intercom, sur sa page de configuration.

## Désinstaller l’application dans Intercom

Dans Intercom, ouvrez **Paramètres**, **Applis**, **Applications installées**, puis supprimez The Machine.
