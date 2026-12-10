---
title: Intercom
area: connections
summary: Les conversations avec vos clients dans votre espace de travail Intercom. Elle répond uniquement après que vous avez envoyé le message, en votre nom.
covers: connector:intercom
code: connectors/intercom.py, onboarding.py
site: Sign in with Intercom, More sources, Remove
translated: 964a0a9b33dd3561
---
## Ce qu’elle lit

Les conversations avec vos clients dans votre espace de travail Intercom : celles des 7 derniers jours au moment de la connexion, puis les nouvelles au fur et à mesure. Elle lit aussi le nom de l’espace de travail et du collègue associé à la connexion, et, pour les conversations lancées par votre équipe, le nom du client à qui elles ont été envoyées.

## Ce qu’elle peut faire

Avec votre propre connexion **Se connecter avec Intercom**, elle peut répondre en votre nom dans une conversation, mais uniquement après que vous avez appuyé sur **Envoyer** pour envoyer ce texte précis. Elle n’attribue jamais de conversations, ne les ferme pas, n’ajoute pas de tags et ne rédige pas de notes. Une connexion Intercom partagée avec vous via votre Fleet ne fait que lire.

## Tâches d’Intercom

Une tâche Intercom indique le client. **Lire le message** ouvre la conversation, avec **Ouvrir dans Intercom** dans son menu **⋮**. Chaque message est attribué à son auteur : le client d’un côté, votre équipe et son bot de l’autre, y compris lorsqu’un collègue ou une campagne a lancé la conversation. La réponse est envoyée dans cette conversation, sauf si vous demandez un e-mail.

Seules les conversations qui vous sont attribuées, ou qui ne le sont encore à personne, deviennent des tâches. Lorsqu’un collègue s’attribue une conversation dans Intercom, la tâche se ferme automatiquement. Vous pouvez alors appuyer sur **Annuler**. Sur une connexion Intercom partagée avec vous, vos conversations sont celles attribuées au collègue au nom duquel vous écrivez.

Une tâche Intercom se ferme aussi automatiquement lorsqu’un membre de l’équipe ferme la conversation dans Intercom, ou y répond sans que le client ait écrit depuis, si la tâche demandait uniquement une réponse. C’est aussi le cas si vous avez répondu juste avant l’arrivée de la tâche, avant que The Machine ne lise votre réponse. Une note, une mise en attente ou la réponse d’un bot ne compte jamais.

Lorsque votre Machine ne peut pas répondre dans Intercom (connexion partagée en lecture seule, réponses désactivées ou connexion absente), le brouillon est envoyé par e-mail à la place. La tâche en indique la raison et vous propose **Envoyer plutôt par e-mail ?** Pour répondre dans Intercom, appuyez sur **Connecter votre propre Intercom** dans la tâche et connectez-vous. La tâche est alors recréée sous forme de réponse dans Intercom. Rien n’est envoyé avant que vous l’envoyiez.

Votre propre connexion Intercom et une connexion partagée avec vous pour le même espace de travail ne lisent pas toutes les deux les conversations : la connexion partagée est mise en veille et ses conversations sont transférées vers votre connexion, chacune une seule fois.

## Connecter Intercom

1. Dans le tableau de bord : **Connexions**, **Clients**, Intercom. Ou, sur la page de configuration d’une Machine hébergée à app.themachine.computer/setup : **Autres sources**, Intercom. Sur votre propre ordinateur, associez d’abord votre Machine à votre compte.
2. Appuyez sur **Se connecter avec Intercom**.
3. Autorisez The Machine (créée par Salesflare) dans Intercom. Vous revenez à la page où vous étiez.

En vous connectant à un autre espace de travail, vous ajoutez un deuxième compte Intercom.

Connexion établie avant décembre 2026 ? Intercom n’autorise peut-être pas encore The Machine à lire les contacts. Une conversation lancée par votre équipe affichera alors « Expéditeur inconnu ». Dans ce cas, une tâche vous l’indique et vous demande de **Reconnecter** une fois, même si vous partagez la connexion avec votre équipe. Ensuite, le nom du client s’affiche aussi pour les conversations déjà importées, petit à petit.

Le problème persiste après la reconnexion ? Vous ne pouvez alors pas autoriser les applications dans cet espace de travail. Demandez à un administrateur Intercom autorisé à installer des applications de se connecter à votre place.

Intercom est toujours considéré comme du travail, pour l’entreprise indiquée par le nom de son espace de travail.

## Déconnecter Intercom

- Dans le tableau de bord : **Connexions**, ouvrez Intercom, puis **Détails** et **Déconnecter**. La lecture s’arrête. Les éléments déjà importés sont conservés.
- Sur une Machine hébergée, vous pouvez aussi appuyer sur **Retirer** à côté d’Intercom sur la page de configuration.

## Désinstaller l’application dans Intercom

Dans Intercom, ouvrez **Paramètres**, **Applications**, **Applications installées**, puis supprimez The Machine.
