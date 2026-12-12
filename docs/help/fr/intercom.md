---
title: Intercom
area: connections
summary: Conversations clients dans votre espace de travail Intercom. Elle répond en votre nom uniquement après votre envoi.
covers: connector:intercom
code: connectors/intercom.py, onboarding.py
site: Sign in with Intercom, More sources, Remove
translated: c7f4718f3633acbf
---
## Ce qu’elle lit

Les conversations clients dans votre espace de travail Intercom : celles des 7 derniers jours au moment de la connexion, puis les nouvelles au fur et à mesure. Elle lit aussi l’espace de travail et le collègue associés à la connexion, ainsi que le client destinataire d’une conversation démarrée par votre équipe, pour afficher son nom.

La boîte de réception et la vue des messages laissent de l’espace entre les paragraphes de chaque bulle, y compris sur une connexion en lecture seule partagée avec vous. Les sauts de ligne simples restent simples. Les anciennes conversations retrouvent leur espacement lors d’une synchronisation normale.

## Ce qu’elle peut faire

Avec votre propre compte Intercom connecté via **Se connecter avec Intercom**, elle peut répondre dans une conversation en votre nom, uniquement après que vous avez appuyé sur **Envoyer** pour ce texte précis. Elle n’attribue, ne ferme, ne tague aucune conversation et n’ajoute aucune note. Le partage de votre propre Intercom avec votre Fleet conserve vos réponses. Une connexion Intercom partagée avec vous via votre Fleet permet uniquement de lire.

Cette connexion ne prend pas en charge les réactions aux messages.

## Tâches créées depuis Intercom

Une tâche créée depuis Intercom indique le client, et **Lire le message** ouvre la conversation, avec **Ouvrir dans Intercom** dans son menu **⋮**. Chaque message apparaît sous le nom de son auteur : le client d’un côté, votre équipe et son bot de l’autre, y compris lorsqu’un collègue ou une campagne a démarré la conversation. La réponse est envoyée dans cette conversation, sauf si vous demandez un e-mail.

Seules les conversations qui vous sont attribuées, ou qui ne le sont encore à personne, deviennent des tâches. Lorsqu’un collègue prend une conversation dans Intercom, sa tâche se ferme automatiquement, avec **Annuler**. Sur une connexion Intercom partagée avec vous, vos conversations sont celles attribuées au collègue sous le nom duquel vous écrivez.

Une tâche Intercom se ferme aussi automatiquement lorsqu’un membre de l’équipe ferme la conversation dans Intercom, ou y répond sans que le client ait écrit depuis, si la tâche demandait uniquement une réponse. C’est aussi le cas si vous avez répondu juste avant l’arrivée de la tâche, avant que The Machine ne lise votre réponse. Une note, une mise en attente ou une réponse du bot ne compte jamais.

Lorsque votre Machine ne peut pas répondre dans Intercom (connexion partagée avec vous en lecture seule, réponses désactivées ou connexion absente), le brouillon est envoyé par e-mail à la place. La tâche en indique la raison et vous demande **Envoyer plutôt par e-mail ?** Pour répondre dans Intercom, appuyez sur **Connecter votre propre Intercom** dans la tâche et connectez-vous. La tâche est alors recréée sous forme de réponse dans Intercom. Rien n’est envoyé avant que vous ne l’envoyiez.

Votre propre Intercom et un Intercom partagé avec vous pour le même espace de travail ne lisent pas tous les deux les conversations : la connexion partagée reste inactive, et ses conversations sont transférées vers la vôtre, une seule fois chacune.

## Connecter Intercom

1. Dans le tableau de bord : **Connexions**, **Clients**, Intercom. Ou, sur la page de configuration d’une Machine hébergée à l’adresse app.themachine.computer/setup : **Plus de sources**, Intercom. Sur votre propre ordinateur, associez-le d’abord à votre compte.
2. Appuyez sur **Se connecter avec Intercom**.
3. Autorisez The Machine (créée par Salesflare) dans Intercom. Vous revenez à la page où vous étiez.

La connexion à un autre espace de travail ajoute un deuxième compte Intercom.

Vous vous êtes connecté avant décembre 2026 ? Intercom ne permet peut-être pas encore à The Machine de lire les contacts. Les conversations démarrées par votre équipe affichent alors « Expéditeur inconnu ». Si c’est le cas, une tâche vous demande de **Reconnecter** une fois. Ensuite, le nom du client apparaît aussi sur les conversations déjà importées, quelques-unes à la fois.

Le problème persiste après la reconnexion ? Vous ne pouvez alors pas autoriser d’applications dans cet espace de travail. Demandez à un administrateur Intercom qui peut installer des applications de se connecter à votre place.

Intercom est toujours considéré comme du travail, pour l’entreprise indiquée dans le nom de son espace de travail.

## Partager avec votre Fleet Travail

Dans **Fleet**, ouvrez votre Fleet Travail, accédez à **Connexions partagées**, puis choisissez **Partager Intercom**. Vérifiez les noms et les adresses e-mail pour choisir qui y aura accès. Appuyez sur **Se connecter pour partager**, connectez-vous au même espace de travail et autorisez **The Machine (Read Only)**. Chaque collègue dispose d’une connexion distincte qui permet uniquement de lire. Votre propre connexion permet toujours de répondre. Si la connexion en lecture seule n’est pas encore disponible, le partage est suspendu.

Vous partagez déjà votre propre connexion ? Dans **Connexions**, ouvrez Intercom et choisissez **Passer en lecture seule**. Vos collègues peuvent continuer à lire pendant que vous vous connectez. Leurs Machines remplacent l’ancienne copie lors de leur prochaine synchronisation. Pour révoquer toute ancienne copie en dehors de The Machine, désinstallez **The Machine** dans Intercom, puis reconnectez votre propre connexion pour rétablir les réponses.

Lorsqu’une personne quitte l’équipe ou que vous arrêtez le partage, sa Machine supprime la copie partagée. Pour révoquer une connexion en lecture seule dans Intercom, accédez à **Paramètres**, **Applis**, **Applications installées**, puis désinstallez **The Machine (Read Only)**. Vos propres réponses continuent de fonctionner. Si le partage est toujours actif, reconnectez-vous pour que vos collègues puissent continuer à lire.

Si vous avez partagé un jeton collé dans la CLI, remplacez-le par un jeton provenant d’une application dédiée en lecture seule lorsqu’une personne quitte l’équipe. Révoquez l’ancien jeton dans Intercom.

## Supprimer la connexion

- Dans le tableau de bord : **Connexions**, ouvrez Intercom, **Détails**, puis **Déconnecter**. La connexion cesse de lire les conversations. Les données déjà importées sont conservées.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté d’Intercom sur la page de configuration.

## Désinstaller l’application dans Intercom

Dans Intercom, ouvrez Settings, Apps, Installed apps, puis supprimez The Machine.
