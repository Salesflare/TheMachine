---
title: Intercom
area: connections
summary: Les conversations clients dans votre espace de travail Intercom. Elle répond uniquement après votre envoi, en votre nom.
covers: connector:intercom
code: connectors/intercom.py, onboarding.py
site: Sign in with Intercom, More sources, Remove
translated: 1d52ea0388eb30f0
---
## Ce qu’elle lit

Les conversations clients dans votre espace de travail Intercom : celles des 7 derniers jours au moment de la connexion, puis les nouvelles au fur et à mesure. Elle lit aussi à quel espace de travail et à quel collègue la connexion est associée. Pour une conversation lancée par votre équipe, elle lit également à quel client elle a été envoyée afin d’afficher son nom.

## Ce qu’elle peut faire

Avec votre propre connexion via **Se connecter avec Intercom**, elle peut répondre dans une conversation en votre nom, mais seulement après que vous avez appuyé sur **Envoyer** pour ce texte précis. Elle n’attribue jamais de conversation, ne la clôture pas, ne la marque pas et n’y ajoute pas de note. Une connexion Intercom partagée avec vous via votre Fleet ne fait que lire les conversations.

## Tâches issues d’Intercom

Une tâche issue d’Intercom affiche le nom du client. **Lire le message** ouvre la conversation et propose un lien vers celle-ci dans Intercom. Chaque message est associé à son auteur : le client d’un côté, votre équipe et son bot de l’autre, y compris lorsqu’un collègue ou une campagne a lancé la conversation. La réponse est envoyée dans cette conversation, sauf si vous demandez un e-mail.

Seules les conversations qui vous sont attribuées, ou qui ne le sont encore à personne, deviennent des tâches. Lorsqu’un collègue prend en charge une conversation dans Intercom, la tâche correspondante se ferme automatiquement. Vous pouvez alors appuyer sur **Annuler**. Dans un Intercom partagé avec vous, vos conversations sont celles attribuées au collègue au nom duquel vous écrivez.

Une tâche Intercom se ferme aussi automatiquement lorsqu’un membre de l’équipe clôt la conversation dans Intercom, ou y répond sans que le client ait écrit depuis, si la tâche demandait uniquement une réponse. C’est également le cas si vous avez répondu juste avant l’arrivée de la tâche, avant que The Machine ne lise votre réponse. Une note, une mise en attente ou la réponse d’un bot ne compte jamais.

Quand votre Machine ne peut pas répondre dans Intercom (accès partagé en lecture seule, réponses désactivées ou connexion absente), le brouillon est envoyé par e-mail à la place. La tâche en explique la raison et vous propose **Envoyer plutôt par e-mail ?** Pour répondre dans Intercom, appuyez sur **Connecter votre propre Intercom** dans la tâche, puis connectez-vous. La tâche est alors recréée comme réponse dans Intercom. Rien n’est envoyé avant que vous ne l’envoyiez.

Votre propre compte Intercom et un compte partagé avec vous pour le même espace de travail ne lisent pas tous les deux les conversations : le compte partagé est mis en veille et ses conversations sont transférées vers le vôtre, une seule fois chacune.

## Connecter le service

1. Dans le tableau de bord : **Connexions**, **Clients**, Intercom. Ou, sur la page de configuration d’une Machine hébergée, à l’adresse app.themachine.computer/setup : **Plus de sources**, Intercom. Sur votre propre ordinateur, associez d’abord votre compte.
2. Appuyez sur **Se connecter avec Intercom**.
3. Autorisez The Machine (créée par Salesflare) dans Intercom. Vous revenez à la page de départ.

Si vous vous connectez à un autre espace de travail, un deuxième compte Intercom est ajouté.

Vous vous êtes connecté avant décembre 2026 ? Intercom ne permet peut-être pas encore à The Machine de lire les contacts. Dans ce cas, les conversations lancées par votre équipe affichent « Expéditeur inconnu ». Une tâche vous l’indique et vous demande de **Reconnecter** le compte une fois, même si vous partagez la connexion avec votre équipe. Ensuite, les conversations déjà importées affichent aussi le nom du client, petit à petit.

Le problème persiste après la reconnexion ? Vous ne pouvez alors pas autoriser les applications dans cet espace de travail. Demandez à un administrateur Intercom autorisé à installer des applications de se connecter à votre place.

Intercom est toujours considéré comme professionnel, pour l’entreprise indiquée dans le nom de son espace de travail.

## Supprimer le service

- Dans le tableau de bord : **Connexions**, ouvrez Intercom, puis **Détails** et **Déconnecter**. La lecture s’arrête. Les éléments déjà importés sont conservés.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté d’Intercom, sur la page de configuration.

## Désinstaller l’application dans Intercom

Dans Intercom, ouvrez **Paramètres**, **Applications**, **Applications installées**, puis supprimez The Machine.
