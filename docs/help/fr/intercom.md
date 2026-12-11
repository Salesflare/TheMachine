---
title: Intercom
area: connections
summary: Les conversations avec vos clients dans votre espace de travail Intercom. The Machine répond uniquement après votre envoi, en votre nom.
covers: connector:intercom
code: connectors/intercom.py, onboarding.py
site: Sign in with Intercom, More sources, Remove
translated: 5d948a157a78c1b0
---
## Ce que The Machine lit

Les conversations avec vos clients dans votre espace de travail Intercom : celles des 7 derniers jours au moment de la connexion, puis les nouvelles au fur et à mesure. The Machine lit aussi le nom de l’espace de travail et du collègue associé à la connexion. Pour les conversations lancées par votre équipe, elle lit également le nom du client à qui elles ont été envoyées.

La boîte de réception et l’affichage des messages conservent l’espace entre les paragraphes dans chaque bulle, y compris avec une connexion partagée en lecture seule. Les sauts de ligne simples restent tels quels. L’espacement des anciennes conversations est rétabli lors d’une synchronisation normale.

## Ce que The Machine peut faire

Avec votre propre connexion **Se connecter avec Intercom**, The Machine peut répondre dans une conversation en votre nom, uniquement après que vous avez appuyé sur **Envoyer** pour ce texte précis. Elle n’attribue pas de conversation, ne la ferme pas, n’ajoute pas de tags et ne rédige pas de notes. Si vous partagez votre propre Intercom avec votre Fleet, vos réponses sont conservées. Un Intercom partagé avec vous par l’intermédiaire de votre Fleet est uniquement accessible en lecture.

## Tâches depuis Intercom

Une tâche Intercom affiche le client. **Lire le message** ouvre la conversation, et le menu **⋮** contient l’option **Ouvrir dans Intercom**. Chaque message est associé à son auteur : le client d’un côté, votre équipe et son bot de l’autre, même si la conversation a été lancée par un collègue ou une campagne. La réponse est envoyée dans cette conversation, sauf si vous demandez à l’envoyer par e-mail.

Seules les conversations qui vous sont attribuées ou qui ne le sont encore à personne deviennent des tâches. Lorsqu’un collègue prend en charge une conversation dans Intercom, la tâche se ferme automatiquement. Vous pouvez annuler cette action avec **Annuler**. Sur un Intercom partagé avec vous, vos conversations sont celles qui sont attribuées au collègue dont vous utilisez le nom pour écrire.

Une tâche Intercom se ferme aussi automatiquement lorsqu’un membre de l’équipe ferme la conversation dans Intercom, ou y répond et que le client n’a pas écrit depuis, si la tâche demandait uniquement une réponse. C’est aussi le cas si vous avez répondu juste avant l’arrivée de la tâche, avant que The Machine ne lise votre réponse. Une note, une mise en attente ou une réponse du bot ne compte jamais.

Lorsque votre Machine ne peut pas répondre dans Intercom (connexion partagée avec vous en lecture seule, réponses désactivées ou absence de connexion), le brouillon est envoyé par e-mail à la place. La tâche en explique la raison et vous demande **Envoyer plutôt par e-mail ?** Pour répondre dans Intercom, appuyez sur **Connecter votre propre Intercom** dans la tâche et connectez-vous. La tâche est alors réécrite sous forme de réponse dans Intercom. Rien n’est envoyé avant que vous ne l’envoyiez.

Si vous disposez de votre propre Intercom et d’un Intercom partagé avec vous pour le même espace de travail, les deux ne lisent pas les conversations en même temps : la connexion partagée est mise en pause, et ses conversations sont transférées vers la vôtre, une seule fois chacune.

## Connecter Intercom

1. Dans le tableau de bord : **Connexions**, **Clients**, Intercom. Ou, sur la page de configuration d’une Machine hébergée, à l’adresse app.themachine.computer/setup : **Plus de sources**, Intercom. Sur votre propre ordinateur, associez-le d’abord à votre compte.
2. Appuyez sur **Se connecter avec Intercom**.
3. Autorisez The Machine (créée par Salesflare) dans Intercom. Vous revenez à la page d’où vous êtes parti.

En vous connectant à un autre espace de travail, vous ajoutez un deuxième compte Intercom.

Vous vous êtes connecté avant décembre 2026 ? Intercom ne permet peut-être pas encore à The Machine de lire les contacts. Une conversation lancée par votre équipe affiche alors « Expéditeur inconnu ». Dans ce cas, une tâche vous demande de **Reconnecter** une fois. Ensuite, le nom du client est aussi ajouté aux conversations déjà importées, quelques-unes à la fois.

Le problème persiste après la reconnexion ? Vous ne pouvez alors pas autoriser d’applications dans cet espace de travail. Demandez à un administrateur Intercom autorisé à installer des applications de se connecter à votre place.

Intercom est toujours considéré comme professionnel, pour l’entreprise indiquée par le nom de son espace de travail.

## Partager avec votre Fleet Travail

Dans **Fleet**, ouvrez votre Fleet Travail, accédez à **Connexions partagées**, puis choisissez **Partager Intercom**. Vérifiez les noms et les adresses e-mail pour choisir qui y aura accès. Appuyez sur **Se connecter pour partager**, connectez-vous au même espace de travail et autorisez **The Machine (Read Only)**. Vos collègues disposent d’une connexion distincte, accessible uniquement en lecture. Votre propre connexion permet toujours de répondre. Si la connexion en lecture seule n’est pas encore disponible, le partage est mis en attente.

Vous partagez déjà votre propre connexion ? Dans **Connexions**, ouvrez Intercom et choisissez **Passer en lecture seule**. Vos collègues peuvent continuer à lire pendant que vous vous connectez. Leurs Machines remplaceront l’ancienne copie lors de leur prochaine synchronisation. Pour révoquer toute ancienne copie en dehors de The Machine, désinstallez **The Machine** dans Intercom, puis reconnectez votre propre connexion pour rétablir les réponses.

Lorsqu’une personne quitte l’équipe ou que vous arrêtez le partage, sa Machine supprime la copie partagée. Pour révoquer une connexion en lecture seule dans Intercom, accédez à **Paramètres**, **Applis**, **Applications installées**, puis désinstallez **The Machine (Read Only)**. Vos propres réponses continuent de fonctionner. Si vous partagez toujours la connexion, reconnectez-vous pour que vos collègues puissent continuer à lire.

Si vous avez partagé un jeton que vous avez collé dans la CLI, remplacez-le par un jeton provenant d’une application réservée à la lecture seule lorsqu’une personne quitte l’équipe. Révoquez l’ancien jeton dans Intercom.

## Supprimer Intercom

- Dans le tableau de bord : **Connexions**, ouvrez Intercom, sélectionnez **Détails**, puis **Déconnecter**. The Machine cesse de lire les conversations. Les données déjà importées sont conservées.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté d’Intercom sur la page de configuration.

## Désinstaller The Machine dans Intercom

Dans Intercom, ouvrez Paramètres, Applis, Applications installées, puis supprimez The Machine.
