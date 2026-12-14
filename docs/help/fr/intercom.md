---
title: Intercom
area: connections
summary: Les conversations clients de votre espace de travail Intercom. Elle répond uniquement après votre envoi, en votre nom.
covers: connector:intercom
code: connectors/intercom.py, onboarding.py
site: Sign in with Intercom, More sources, Remove
translated: 32c0d9170bd3d466
---
## Ce que The Machine lit

Les conversations clients de votre espace de travail Intercom : celles des 7 derniers jours au moment de la connexion, puis les nouvelles au fur et à mesure. The Machine lit aussi le nom de l’espace de travail et du collègue associé à la connexion. Pour les conversations lancées par votre équipe, elle lit également le nom du seul client auquel elles ont été adressées.

La boîte de réception et la visionneuse de messages laissent de l’espace entre les paragraphes de chaque bulle, y compris avec une connexion partagée en lecture seule. Les sauts de ligne simples restent tels quels. Les anciennes conversations retrouvent leur espacement lors d’une synchronisation normale.

## Ce que The Machine peut faire

Si vous choisissez **Se connecter avec Intercom** avec votre propre compte, elle peut répondre dans une conversation en votre nom, uniquement après que vous avez appuyé sur **Envoyer** pour ce texte précis. Elle n’attribue jamais de conversation, ne la ferme pas, ne la marque pas et n’ajoute pas de note. Le partage de votre propre Intercom avec votre Fleet permet de conserver vos réponses. Un Intercom partagé avec vous via votre Fleet permet uniquement de lire les conversations.

Cette connexion ne prend pas en charge les réactions aux messages.

## Tâches depuis Intercom

Une tâche Intercom indique le nom du client. **Lire le message** ouvre la conversation, avec **Ouvrir dans Intercom** dans le menu **⋮**. Chaque message apparaît sous le nom de son auteur : le client d’un côté, votre équipe et son bot de l’autre, même si un collègue ou une campagne a lancé la conversation. Votre réponse est envoyée dans cette conversation, sauf si vous demandez un envoi par e-mail.

Une conversation dans une boîte de réception partagée avec l’équipe reste attribuée à l’équipe, sauf si elle vous est attribuée, si elle vous est adressée ou si un collègue vous la transmet. Lorsqu’un collègue prend en charge une conversation dans Intercom, la tâche correspondante se ferme automatiquement. Vous pouvez alors appuyer sur **Annuler**. Sur un Intercom partagé avec vous, vos conversations sont celles attribuées au collègue au nom duquel vous répondez.

Une tâche Intercom se ferme aussi automatiquement si quelqu’un de l’équipe ferme la conversation dans Intercom, ou y répond et que le client n’a pas écrit depuis, lorsque la tâche demandait uniquement une réponse. C’est également le cas si vous avez répondu juste avant l’arrivée de la tâche, avant que The Machine ne lise votre réponse. Une note, une mise en attente ou une réponse du bot ne compte jamais.

Lorsque votre Machine ne peut pas répondre dans Intercom (accès partagé en lecture seule, réponses désactivées ou connexion absente), le brouillon est préparé pour un envoi par e-mail. La tâche indique pourquoi et vous demande **Envoyer plutôt par e-mail ?** Pour répondre dans Intercom, appuyez sur **Connecter votre propre Intercom** dans la tâche, puis connectez-vous. La tâche est alors recréée sous forme de réponse dans Intercom. Rien n’est envoyé avant que vous le confirmiez.

Si votre propre Intercom et un Intercom partagé avec vous concernent le même espace de travail, les deux ne lisent pas les conversations en même temps : la connexion partagée est mise en pause et ses conversations sont transférées vers la vôtre, une seule fois chacune.

## Connecter Intercom

1. Dans le tableau de bord : **Connexions**, **Clients**, Intercom. Ou, sur la page de configuration d’une Machine hébergée, à l’adresse app.themachine.computer/setup : **Autres sources**, Intercom. Sur votre propre ordinateur, associez d’abord votre compte.
2. Appuyez sur **Se connecter avec Intercom**.
3. Autorisez The Machine (créée par Salesflare) dans Intercom. Vous revenez ensuite à la page où vous étiez.

La connexion à un autre espace de travail ajoute un deuxième compte Intercom.

Vous avez connecté Intercom avant décembre 2026 ? Intercom n’autorise peut-être pas encore The Machine à lire les contacts. Une conversation lancée par votre équipe peut alors afficher « Expéditeur inconnu ». Si c’est le cas, une tâche vous demande de **Reconnecter** une fois. Ensuite, le nom du client apparaît aussi pour les conversations déjà importées, petit à petit.

Le problème persiste après la reconnexion ? Vous ne pouvez alors pas autoriser d’applications dans cet espace de travail. Demandez à un administrateur Intercom autorisé à installer des applications de se connecter à votre place.

Intercom est toujours considéré comme professionnel, selon l’entreprise indiquée par le nom de son espace de travail.

## Partager avec votre Fleet Travail

Dans **Fleet**, ouvrez votre Fleet Travail, allez dans **Connexions partagées**, puis choisissez **Partager Intercom**. Vérifiez les noms et les adresses e-mail pour choisir les personnes qui auront accès. Appuyez sur **Se connecter pour partager**, connectez-vous au même espace de travail, puis autorisez **The Machine (Read Only)**. Chaque collègue dispose d’une connexion séparée qui permet uniquement de lire les conversations. Votre propre connexion peut toujours envoyer des réponses. Si la connexion en lecture seule n’est pas encore disponible, le partage est mis en attente.

Vous partagez déjà votre propre connexion ? Dans **Connexions**, ouvrez Intercom et choisissez **Passer en lecture seule**. Vos collègues peuvent continuer à lire pendant que vous vous connectez. Leurs Machines remplaceront l’ancienne copie lors de leur prochaine synchronisation. Pour révoquer toute ancienne copie en dehors de The Machine, désinstallez **The Machine** dans Intercom, puis reconnectez votre propre compte pour rétablir l’envoi des réponses.

Lorsqu’une personne quitte l’équipe ou que vous arrêtez le partage, sa Machine supprime la copie partagée. Pour révoquer une connexion en lecture seule dans Intercom, allez dans **Paramètres**, **Applis**, **Applications installées**, puis désinstallez **The Machine (Read Only)**. Vos propres réponses continuent de fonctionner. Si le partage est toujours actif, reconnectez-vous pour que vos collègues puissent continuer à lire les conversations.

Si vous avez partagé un jeton collé dans la CLI, remplacez-le par un jeton provenant d’une application dédiée en lecture seule lorsqu’une personne quitte l’équipe. Révoquez l’ancien jeton dans Intercom.

## Supprimer Intercom

- Dans le tableau de bord : **Connexions**, ouvrez Intercom, puis **Détails** et **Déconnecter**. La lecture des conversations s’arrête. Les données déjà importées sont conservées.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté d’Intercom sur la page de configuration.

## Désinstaller l’application dans Intercom

Dans Intercom, ouvrez **Paramètres**, **Applis**, **Applications installées**, puis désinstallez The Machine.
