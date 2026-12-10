---
title: Intercom
area: connections
summary: Conversations avec les clients dans votre espace de travail Intercom. Elle répond uniquement après votre envoi, en votre nom.
covers: connector:intercom
code: connectors/intercom.py, onboarding.py
site: Sign in with Intercom, More sources, Remove
translated: 9a2a6697452ff12d
---
## Ce qu’elle lit

Les conversations avec les clients dans votre espace de travail Intercom : les 7 derniers jours au moment de la connexion, puis les nouvelles conversations au fur et à mesure. Elle lit aussi l’espace de travail et le collègue associés à la connexion. Pour une conversation lancée par votre équipe, elle lit également le client à qui elle a été adressée, afin d’afficher son nom.

## Ce qu’elle peut faire

Avec votre propre compte Intercom, elle peut répondre en votre nom dans une conversation, mais uniquement après que vous avez appuyé sur **Envoyer** pour ce texte précis. Elle n’attribue jamais de conversation, ne la ferme pas, ne lui ajoute pas de tags et ne rédige pas de notes. Partager votre propre Intercom avec votre Fleet vous permet de conserver la possibilité de répondre. Un Intercom partagé avec vous par l’intermédiaire de votre Fleet ne fait que lire.

## Tâches depuis Intercom

Une tâche issue d’Intercom affiche le client. **Lire le message** ouvre la conversation, et le menu **⋮** contient l’option **Ouvrir dans Intercom**. Chaque message indique son auteur : le client d’un côté, votre équipe et son bot de l’autre, même si la conversation a été lancée par un collègue ou une campagne. La réponse est envoyée dans cette conversation, sauf si vous demandez un e-mail.

Seules les conversations qui vous sont attribuées, ou qui ne sont encore attribuées à personne, deviennent des tâches. Quand un collègue prend en charge une conversation dans Intercom, la tâche se ferme automatiquement et l’option **Annuler** s’affiche. Pour un Intercom partagé avec vous, vos conversations sont celles qui sont attribuées au collègue dont vous utilisez l’identité pour répondre.

Une tâche Intercom se ferme aussi automatiquement lorsqu’un membre de l’équipe ferme la conversation dans Intercom, ou y répond sans que le client ait écrit depuis, si la tâche demandait uniquement une réponse. C’est aussi le cas si vous avez répondu juste avant la création de la tâche, avant que The Machine ne lise votre réponse. Une note, une mise en attente ou une réponse du bot ne compte jamais.

Quand votre Machine ne peut pas répondre dans Intercom (partagé avec vous en lecture seule, réponses désactivées ou connexion inactive), le brouillon est préparé pour un envoi par e-mail. La tâche en indique la raison et vous demande **Envoyer plutôt par e-mail ?** Pour répondre dans Intercom, appuyez sur **Connecter votre propre Intercom** dans la tâche et connectez-vous. La tâche est alors réécrite sous forme de réponse dans Intercom. Rien n’est envoyé avant que vous ne l’envoyiez.

Votre propre Intercom et un Intercom partagé avec vous pour le même espace de travail ne lisent pas tous les deux les conversations : celui qui est partagé est mis en pause, et ses conversations sont transférées vers le vôtre, une seule fois chacune.

## Connecter Intercom

1. Dans le tableau de bord : **Connexions**, **Clients**, Intercom. Ou, sur la page de configuration d’une Machine hébergée, à l’adresse app.themachine.computer/setup : **Autres sources**, Intercom. Sur votre propre ordinateur, associez d’abord la Machine à votre compte.
2. Appuyez sur **Se connecter avec Intercom**.
3. Autorisez The Machine (créée par Salesflare) dans Intercom. Vous revenez à la page où vous étiez.

Connectez-vous à un autre espace de travail pour ajouter un deuxième compte Intercom.

Connexion établie avant décembre 2026 ? Intercom ne permet peut-être pas encore à The Machine de lire les contacts. Dans ce cas, les conversations lancées par votre équipe affichent « Expéditeur inconnu ». Une tâche vous l’indique et vous demande de **Reconnecter** Intercom une fois, même si vous partagez la connexion avec votre équipe. Ensuite, les conversations déjà importées affichent aussi le nom du client, progressivement.

Le problème persiste après la reconnexion ? Vous ne pouvez alors pas autoriser les applications dans cet espace de travail. Demandez à un administrateur Intercom autorisé à installer des applications de se connecter à votre place.

Intercom est toujours considéré comme un outil professionnel, pour l’entreprise indiquée par le nom de son espace de travail.

## Supprimer Intercom

- Dans le tableau de bord : **Connexions**, ouvrez Intercom, puis **Détails** et **Déconnecter**. La lecture s’arrête, mais les éléments déjà importés sont conservés.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté d’Intercom, sur la page de configuration.

## Désinstaller Intercom

Dans Intercom, ouvrez Paramètres, Applications, Applications installées, puis supprimez The Machine.
