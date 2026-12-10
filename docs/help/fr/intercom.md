---
title: Intercom
area: connections
summary: Les conversations clients de votre espace de travail Intercom. Elle répond en votre nom uniquement après votre envoi.
covers: connector:intercom
code: connectors/intercom.py, onboarding.py
site: Sign in with Intercom, More sources, Remove
translated: 8b1935d7768bf2cc
---
## Ce qu’elle lit

Les conversations clients de votre espace de travail Intercom : celles des 7 derniers jours au moment de la connexion, puis les nouvelles au fur et à mesure. Elle lit aussi l’espace de travail et le collègue associés au compte connecté. Pour une conversation lancée par votre équipe, elle lit également le nom du client à qui elle a été adressée.

## Ce qu’elle peut faire

Avec votre propre compte **Se connecter avec Intercom**, elle peut répondre en votre nom dans une conversation, uniquement après que vous avez appuyé sur **Envoyer** pour envoyer ce texte précis. Elle n’attribue jamais de conversation, ne la clôture pas, n’ajoute pas de tags et ne rédige pas de notes. Une connexion Intercom partagée avec vous via votre Fleet permet uniquement de lire les conversations.

## Tâches créées depuis Intercom

Une tâche créée depuis Intercom indique le nom du client. **Lire le message** ouvre la conversation et affiche un lien vers celle-ci dans Intercom. Chaque message apparaît sous le nom de son auteur : le client d’un côté, votre équipe et son bot de l’autre, y compris si un collègue ou une campagne a lancé la conversation. La réponse est envoyée dans cette conversation, sauf si vous demandez un e-mail.

Seules les conversations qui vous sont attribuées ou qui ne sont encore attribuées à personne deviennent des tâches. Lorsqu’un collègue prend en charge une conversation dans Intercom, la tâche correspondante se clôture automatiquement. Vous pouvez alors appuyer sur **Annuler**. Sur une connexion Intercom partagée avec vous, vos conversations sont celles attribuées au collègue dont vous utilisez le nom.

Une tâche Intercom se clôture aussi automatiquement lorsqu’un membre de l’équipe clôture la conversation dans Intercom, ou y répond sans que le client n’ait écrit depuis, si la tâche demandait uniquement une réponse. C’est aussi le cas si vous avez répondu juste avant la création de la tâche, avant que The Machine ne lise votre réponse. Une note, une mise en attente ou une réponse du bot ne compte jamais.

Lorsque votre Machine ne peut pas répondre dans Intercom (connexion partagée en lecture seule, réponses non activées ou absence de connexion), le brouillon est préparé pour un envoi par e-mail. La tâche en indique la raison et vous propose **Envoyer plutôt par e-mail ?** Pour répondre dans Intercom, appuyez sur **Connecter votre propre Intercom** dans la tâche et connectez-vous. La tâche est alors recréée sous forme de réponse dans Intercom. Rien n’est envoyé avant que vous ne l’envoyiez.

Votre propre connexion Intercom et une connexion partagée avec vous pour le même espace de travail ne lisent pas toutes les deux les conversations : la connexion partagée reste inactive et ses conversations sont transférées vers la vôtre, une seule fois chacune.

## Connecter Intercom

1. Dans le tableau de bord : **Connexions**, **Clients**, Intercom. Ou, sur la page de configuration d’une Machine hébergée, à l’adresse app.themachine.computer/setup : **Autres sources**, Intercom. Sur votre propre ordinateur, associez-le d’abord à votre compte.
2. Appuyez sur **Se connecter avec Intercom**.
3. Autorisez The Machine (créée par Salesflare) dans Intercom. Vous revenez à la page où vous étiez.

Si vous vous connectez à un autre espace de travail, un deuxième compte Intercom est ajouté.

Vous vous êtes connecté avant décembre 2026 ? Une conversation lancée par votre équipe peut ne pas afficher le nom du client avant que vous vous reconnectiez. Dans ce cas, une tâche vous demande de **Reconnecter** une fois. Ensuite, les conversations déjà importées affichent aussi le nom du client, quelques-unes à la fois.

Intercom est toujours considéré comme du travail, pour l’entreprise indiquée par le nom de son espace de travail.

## Supprimer la connexion

- Dans le tableau de bord : **Connexions**, ouvrez Intercom, puis **Détails** et **Déconnecter**. La lecture s’arrête. Les données déjà importées sont conservées.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté d’Intercom sur la page de configuration.

## Désinstaller l’application dans Intercom

Dans Intercom, ouvrez Paramètres, Applications, Applications installées, puis supprimez The Machine.
