---
title: Intercom
area: connections
summary: Les conversations avec vos clients dans votre espace de travail Intercom. Les réponses ne sont envoyées qu’après votre validation, en votre nom.
covers: connector:intercom
code: connectors/intercom.py, machine/sending/intercom_send.py, onboarding.py
site: Sign in with Intercom, More sources, Remove
translated: 38d3034b60dcf990
---
## Ce qu’elle lit

Les conversations avec vos clients dans votre espace de travail Intercom : celles des 7 derniers jours au moment de la connexion, puis les nouvelles au fur et à mesure. Elle lit aussi l’espace de travail et le collègue associés à la connexion. Pour une conversation lancée par votre équipe, elle lit le nom du client concerné afin de l’afficher.

La boîte de réception et le lecteur de messages conservent un espace entre les paragraphes dans chaque bulle, même avec une connexion en lecture seule partagée avec vous. Les sauts de ligne simples restent simples. Les anciennes conversations retrouvent leur espacement lors d’une synchronisation normale.

## Ce qu’elle peut faire

Si vous avez utilisé vous-même **Se connecter avec Intercom**, elle peut répondre à une conversation en votre nom, uniquement après que vous avez appuyé sur **Envoyer** pour ce texte précis. Elle n’attribue jamais de conversation, ne la ferme pas, ne lui ajoute pas d’étiquette et ne rédige pas de notes. Si vous partagez votre propre Intercom avec votre Fleet, vous pouvez toujours répondre. Un Intercom partagé avec vous par l’intermédiaire de votre Fleet ne permet que la lecture.

Les fichiers joints au brouillon accompagnent la réponse dans la même conversation : jusqu’à 10 fichiers, pour un total de 18 Mo. Ouvrez-les depuis la tâche avant l’envoi. Si Intercom refuse un fichier, la tâche vous l’indique et rien n’est envoyé.

Cette connexion ne prend pas en charge les réactions aux messages.

## Tâches créées depuis Intercom

Une tâche créée depuis Intercom affiche le nom du client. **Lire le message** ouvre la conversation, avec **Ouvrir dans Intercom** dans son menu **⋮**. Chaque message est associé à son auteur : le client d’un côté, votre équipe et son bot de l’autre, même si un collègue ou une campagne a lancé la conversation. La réponse est envoyée dans cette conversation, avec ses fichiers, sauf si vous demandez clairement à utiliser un autre canal.

Une conversation dans une boîte de réception partagée avec l’équipe reste attribuée à l’équipe, sauf si elle vous est attribuée, qu’elle vous est adressée ou qu’un collègue vous la transmet. Quand un collègue prend en charge une conversation dans Intercom, la tâche se ferme automatiquement. Vous pouvez alors appuyer sur **Annuler**. Dans un Intercom partagé avec vous, vos conversations sont celles attribuées au collègue au nom duquel vous écrivez.

Une tâche Intercom se ferme aussi automatiquement quand un membre de l’équipe ferme la conversation dans Intercom, ou y répond sans que le client ait écrit depuis, si la tâche demandait uniquement une réponse. C’est aussi le cas si vous avez répondu juste avant la création de la tâche, avant que The Machine ne lise votre réponse. Une note, une mise en attente ou une réponse du bot ne compte jamais.

Si votre Machine ne peut pas répondre dans Intercom (connexion partagée avec vous en lecture seule, réponses désactivées ou connexion absente), le brouillon est envoyé par e-mail à la place. La tâche vous en indique la raison et vous demande **Envoyer plutôt par e-mail ?** Pour répondre dans Intercom, appuyez sur **Connecter votre propre Intercom** dans la tâche et connectez-vous. La tâche est alors réécrite comme réponse dans Intercom. Rien n’est envoyé avant que vous le validiez.

Votre propre Intercom et un Intercom partagé avec vous pour le même espace de travail ne lisent pas tous les deux les conversations : la connexion partagée est mise en attente et ses conversations sont transférées vers la vôtre, une seule fois chacune.

## Connecter Intercom

1. Dans le tableau de bord : **Connexions**, **Clients**, Intercom. Ou, sur la page de configuration d’une Machine hébergée, à l’adresse app.themachine.computer/setup : **Plus de sources**, Intercom. Sur votre propre ordinateur, associez d’abord la Machine à votre compte.
2. Appuyez sur **Se connecter avec Intercom**.
3. Autorisez The Machine (créée par Salesflare) dans Intercom. Vous revenez à la page de départ.

En vous connectant à un autre espace de travail, vous ajoutez un deuxième compte Intercom.

Vous vous êtes connecté avant décembre 2026 ? Intercom ne permet peut-être pas encore à The Machine de lire les contacts. Une conversation lancée par votre équipe affiche alors « Expéditeur inconnu ». Dans ce cas, une tâche vous demande d’appuyer une fois sur **Reconnecter**. Ensuite, le nom du client s’affiche aussi pour les conversations déjà importées, quelques-unes à la fois.

Le problème persiste après la reconnexion ? Vous ne pouvez alors pas autoriser d’applications dans cet espace de travail. Demandez à un administrateur Intercom autorisé à installer des applications de se connecter à votre place.

Intercom est toujours considéré comme professionnel, pour l’entreprise indiquée par le nom de son espace de travail.

## Partager avec votre Fleet Travail

Dans **Fleet**, ouvrez votre Fleet Travail, accédez à **Connexions partagées**, puis choisissez **Partager Intercom**. Vérifiez les noms et adresses e-mail pour choisir qui y aura accès. Appuyez sur **Se connecter pour partager**, connectez-vous au même espace de travail et autorisez **The Machine (Read Only)**. Chaque collègue dispose d’une connexion distincte qui permet uniquement la lecture. Votre propre connexion permet toujours de répondre. Si la connexion en lecture seule n’est pas encore disponible, le partage est en attente.

Vous partagez déjà votre propre connexion ? Dans **Connexions**, ouvrez Intercom et choisissez **Passer en lecture seule**. Les collègues peuvent continuer à lire pendant que vous vous connectez. Leurs Machines remplacent l’ancienne copie lors de leur prochaine synchronisation. Pour révoquer toute ancienne copie en dehors de The Machine, désinstallez **The Machine** dans Intercom, puis reconnectez votre propre connexion pour rétablir les réponses.

Quand une personne quitte l’équipe ou que vous arrêtez le partage, sa Machine supprime la copie partagée. Pour révoquer une connexion en lecture seule dans Intercom, accédez à **Paramètres**, **Applis**, **Applications installées**, puis désinstallez **The Machine (Read Only)**. Vos propres réponses continuent de fonctionner. Si vous partagez toujours la connexion, reconnectez-vous pour que vos collègues puissent continuer à lire.

Si vous avez partagé un jeton collé dans la CLI, remplacez-le par un jeton provenant d’une application dédiée en lecture seule lorsqu’une personne quitte l’équipe. Révoquez l’ancien jeton dans Intercom.

## Supprimer la connexion

- Dans le tableau de bord : **Connexions**, ouvrez Intercom, **Détails**, puis **Déconnecter**. La connexion cesse de lire les conversations. Les données déjà importées sont conservées.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté d’Intercom sur la page de configuration.

## Désinstaller l’application dans Intercom

Dans Intercom, ouvrez Paramètres, Applis, Applications installées, puis supprimez The Machine.
