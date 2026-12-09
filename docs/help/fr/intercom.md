---
title: Intercom
area: connections
summary: Les conversations clients de votre espace de travail Intercom. Votre Machine répond en votre nom, uniquement après votre envoi.
covers: connector:intercom
code: connectors/intercom.py, onboarding.py
site: Sign in with Intercom, More sources, Remove
translated: f9a54fc30297158e
---
## Ce que The Machine lit

Les conversations clients de votre espace de travail Intercom : celles des 7 derniers jours au moment de la connexion, puis les nouvelles au fur et à mesure. The Machine lit aussi l’espace de travail et le collègue associés à la connexion, ainsi que le nom du client destinataire d’une conversation lancée par votre équipe.

## Ce que The Machine peut faire

Avec votre propre compte Intercom, elle peut répondre en votre nom dans une conversation, uniquement après que vous avez appuyé sur **Envoyer** pour ce texte précis. Elle n’attribue jamais de conversations, ne les clôture pas, n’ajoute pas de tags ni de notes. Une connexion Intercom partagée avec vous via votre Fleet ne permet que la lecture.

## Tâches d’Intercom

Une tâche Intercom affiche le client. **Lire le message** ouvre la conversation et contient un lien vers celle-ci dans Intercom. Chaque message apparaît sous le nom de son auteur : le client d’un côté, votre équipe et son bot de l’autre, y compris lorsqu’un collègue ou une campagne a lancé la conversation. La réponse est envoyée dans cette conversation, sauf si vous demandez un e-mail.

Seules les conversations qui vous sont attribuées, ou qui ne sont encore attribuées à personne, deviennent des tâches. Quand un collègue s’en attribue une dans Intercom, la tâche se ferme automatiquement et vous pouvez la **Annuler**. Sur un Intercom partagé avec vous, vos conversations sont celles qui sont attribuées au collègue au nom duquel vous écrivez.

Une tâche Intercom se ferme aussi automatiquement si quelqu’un de l’équipe clôture la conversation dans Intercom, ou y répond et que le client n’a rien écrit depuis, lorsque la tâche demandait seulement une réponse. Cela vaut aussi si vous avez répondu juste avant l’arrivée de la tâche, avant que The Machine ne lise votre réponse. Une note, une mise en attente ou une réponse du bot ne compte jamais.

Quand votre Machine ne peut pas répondre dans Intercom (connexion partagée en lecture seule, réponses désactivées ou absence de connexion), le brouillon est envoyé par e-mail à la place. La tâche en indique la raison et vous demande **Envoyer plutôt par e-mail ?** Pour répondre dans Intercom, touchez **Connecter votre propre Intercom** dans la tâche et connectez-vous. La tâche est alors rédigée à nouveau sous forme de réponse dans Intercom. Rien n’est envoyé avant que vous l’envoyiez.

Votre propre compte Intercom et un compte partagé avec vous pour le même espace de travail ne lisent pas tous les deux les conversations : le compte partagé reste inactif et les conversations sont transférées vers votre compte, une seule fois chacune.

## Connecter Intercom

1. Dans le tableau de bord : **Connexions**, **Clients**, Intercom. Ou sur la page de configuration d’une Machine hébergée, à l’adresse app.themachine.computer/setup : **Plus de sources**, Intercom. Sur votre propre ordinateur, associez d’abord votre Machine à votre compte.
2. Appuyez sur **Se connecter avec Intercom**.
3. Autorisez The Machine (créée par Salesflare) dans Intercom. Vous revenez à la page où vous étiez.

En vous connectant à un autre espace de travail, vous ajoutez un deuxième compte Intercom.

Connexion établie avant décembre 2026 ? Une conversation lancée par votre équipe peut ne pas afficher de client avant que vous vous reconnectiez. Dans ce cas, une tâche vous demande de **Reconnecter** une fois.

Intercom est toujours considéré comme professionnel, pour l’entreprise indiquée par le nom de son espace de travail.

## Supprimer la connexion

- Dans le tableau de bord : **Connexions**, ouvrez Intercom, **Détails**, puis **Déconnecter**. The Machine cesse alors de lire les conversations. Les données déjà importées restent.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté d’Intercom sur la page de configuration.

## Désinstaller Intercom

Dans Intercom, ouvrez Paramètres, Applications, Applications installées, puis supprimez The Machine.
