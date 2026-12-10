---
title: Intercom
area: connections
summary: Conversations clients dans votre espace Intercom. Elle répond uniquement après que vous l’envoyez, en votre nom.
covers: connector:intercom
code: connectors/intercom.py, onboarding.py
site: Sign in with Intercom, More sources, Remove
translated: 820cee3d0cd1a5e6
---
## Ce qu’elle lit

Les conversations clients dans votre espace Intercom : celles des 7 derniers jours au moment de la connexion, puis les nouvelles au fil de leur arrivée. Elle lit aussi l’espace de travail et le collègue associés à la connexion, ainsi que le client à qui une conversation démarrée par votre équipe était destinée, pour afficher son nom.

## Ce qu’elle peut faire

Avec votre propre **Se connecter avec Intercom**, elle peut répondre dans une conversation en votre nom, uniquement après que vous avez appuyé sur **Envoyer** pour envoyer ce texte précis. Elle n’attribue jamais de conversation, ne la clôture pas, ne lui ajoute pas de tags et ne rédige pas de notes. Le partage de votre propre Intercom avec votre Fleet conserve vos réponses. Un Intercom partagé avec vous via votre Fleet sert uniquement à la lecture.

## Tâches depuis Intercom

Une tâche Intercom affiche le client, et **Lire le message** ouvre la conversation. Vous trouverez **Ouvrir dans Intercom** dans son menu **⋮**. Chaque message apparaît sous le nom de son auteur : le client d’un côté, votre équipe et son bot de l’autre, même si un collègue ou une campagne a démarré la conversation. La réponse est envoyée dans cette conversation, sauf si vous demandez un e-mail.

Seules les conversations qui vous sont attribuées, ou qui ne le sont encore à personne, deviennent des tâches. Lorsqu’un collègue en prend une dans Intercom, sa tâche se ferme automatiquement. Vous pouvez alors appuyer sur **Annuler**. Sur un Intercom partagé avec vous, vos conversations sont celles attribuées au collègue au nom duquel vous écrivez.

Une tâche Intercom se ferme aussi automatiquement lorsqu’un membre de l’équipe clôt la conversation dans Intercom, ou y répond sans que le client ait écrit depuis, si la tâche demandait uniquement une réponse. Cela vaut aussi si vous avez répondu juste avant l’arrivée de la tâche, avant que The Machine ne lise votre réponse. Une note, une mise en attente ou une réponse du bot ne compte jamais.

Lorsque votre Machine ne peut pas répondre dans Intercom (connexion partagée en lecture seule, réponses désactivées ou absence de connexion), le brouillon est proposé par e-mail à la place. La tâche en indique la raison et vous demande **Envoyer plutôt par e-mail ?** Pour répondre dans Intercom, appuyez sur **Connecter votre propre Intercom** dans la tâche et connectez-vous. La tâche est alors recréée sous forme de réponse dans Intercom. Rien n’est envoyé avant que vous ne l’envoyiez.

Votre propre Intercom et un Intercom partagé avec vous pour le même espace de travail ne lisent pas tous les deux les conversations : la connexion partagée reste inactive et ses conversations sont transférées vers la vôtre, une seule fois chacune.

## Connecter Intercom

1. Dans le tableau de bord : **Connexions**, **Clients**, Intercom. Ou sur la page de configuration d’une Machine hébergée, à l’adresse app.themachine.computer/setup : **Autres sources**, Intercom. Sur votre propre ordinateur, associez-le d’abord à votre compte.
2. Appuyez sur **Se connecter avec Intercom**.
3. Autorisez The Machine (créée par Salesflare) dans Intercom. Vous revenez à votre point de départ.

La connexion à un autre espace de travail ajoute un deuxième compte Intercom.

Vous vous êtes connecté avant décembre 2026 ? Intercom ne permet peut-être pas encore à The Machine de lire les contacts. Une conversation démarrée par votre équipe affiche alors « Expéditeur inconnu ». Si c’est le cas, une tâche vous demande de sélectionner **Reconnecter** une fois. Ensuite, le nom du client s’affiche aussi pour les conversations déjà importées, petit à petit.

Le problème persiste après la reconnexion ? Vous ne pouvez probablement pas autoriser d’applications dans cet espace de travail. Demandez à un administrateur Intercom qui peut installer des applications de se connecter à votre place.

Intercom est toujours considéré comme professionnel, pour l’entreprise indiquée par le nom de son espace de travail.

## Partager avec votre Fleet Travail

Dans **Fleet**, ouvrez votre Fleet Travail, accédez à **Connexions partagées**, puis choisissez **Partager Intercom**. Cochez les noms et adresses e-mail pour choisir qui y aura accès. Appuyez sur **Se connecter pour partager**, connectez-vous au même espace de travail et autorisez **The Machine (lecture seule)**. Chaque collègue reçoit une connexion distincte qui permet uniquement la lecture. Votre propre connexion permet toujours de répondre. Si la connexion en lecture seule n’est pas encore disponible, le partage est en attente.

Vous partagez déjà votre propre connexion ? Dans **Connexions**, ouvrez Intercom et choisissez **Passer en lecture seule**. Les collègues peuvent continuer à lire pendant que vous vous connectez. Leurs Machines remplacent l’ancienne copie à la prochaine synchronisation. Pour révoquer toute ancienne copie en dehors de The Machine, désinstallez **The Machine** dans Intercom, puis reconnectez votre propre connexion pour réactiver les réponses.

Lorsqu’une personne part ou que vous arrêtez le partage, sa Machine supprime la copie partagée. Pour révoquer une connexion en lecture seule dans Intercom, accédez à **Paramètres**, **Applis**, **Applications installées**, puis désinstallez **The Machine (lecture seule)**. Vos propres réponses continuent de fonctionner. Si le partage est toujours actif, reconnectez-vous pour que vos collègues puissent continuer à lire.

Si vous avez partagé un jeton collé dans le CLI, remplacez-le par un jeton provenant d’une application dédiée en lecture seule lorsqu’une personne part. Révoquez l’ancien jeton dans Intercom.

## Supprimer la connexion

- Dans le tableau de bord : **Connexions**, ouvrez Intercom, puis **Détails** et **Déconnecter**. La connexion cesse de lire les conversations. Les éléments déjà importés sont conservés.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté d’Intercom sur la page de configuration.

## Désinstaller dans Intercom

Dans Intercom, ouvrez **Paramètres**, **Applis**, **Applications installées**, puis supprimez The Machine.
