---
title: Google Agenda
area: connections
summary: Vos réunions, pour vous préparer et assurer le suivi. Rien ne change sans que vous appuyiez.
covers: connector:calendar
code: onboarding.py, machine/sources/google_api.py, machine/sources/other_calendars.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google
order: 11
translated: 6fa8137b21e893e8
---
## Ce qu’elle lit

Les événements des 7 derniers jours aux 30 prochains jours, y compris les événements récurrents. Les jours suivants sont lus quand vous les ouvrez ou posez une question à leur sujet. Un événement ajouté par The Machine apparaît immédiatement. Ils s’affichent dans l’onglet [Agenda](calendar.md) et aident les tâches concernant une réunion. Les fichiers joints à une invitation sont conservés uniquement sous forme de titre et de lien.

## Ce qu’elle peut faire

Rien sans action de votre part. Elle ne répond jamais à une invitation et n’invite des personnes qu’après votre approbation de leur nom et de leur adresse.

Si la connexion autorise les modifications d’agenda, vous pouvez ajouter, modifier ou supprimer un événement sans invités, dans votre agenda ou dans un agenda partagé que vous pouvez modifier. Chaque modification nécessite votre accord : dans [Agenda](calendar.md) ou depuis une tâche qui vous la propose.

**Connecter Google**, **Se connecter avec Google** et `assistant connect calendar` demandent uniquement à Google l’autorisation de consulter l’agenda. Sur votre propre ordinateur, une connexion `gog` à laquelle vous avez vous-même accordé le droit de modifier l’agenda peut aussi le modifier.

Sur votre propre ordinateur, une tâche peut aussi proposer une modification sur un autre agenda de ce compte Google, qui ne figure pas dans **Connexions**. Elle indique le nom de l’agenda et du compte, et ne modifie rien tant que vous n’appuyez pas. Si vous demandez vous-même la modification, votre Machine peut aussi l’effectuer directement.

Avec une connexion qui autorise les modifications d’agenda, vous pouvez aussi inviter des personnes depuis le formulaire d’[Agenda](calendar.md). Le bouton indique qui recevra une invitation, ou combien de personnes, et Google envoie les invitations quand vous appuyez dessus.

### Inviter des personnes depuis une tâche

Il faut une connexion qui autorise les modifications d’agenda. Demandez-le dans une tâche, par exemple : « ajoute ça jeudi à 3 h et invite Sam ». La tâche affiche chaque invité avec son nom et son adresse, et le bouton indique qui sera invité ou combien de personnes : **Ajouter et inviter Sam**, ou **Ajouter et inviter 2**.

Google leur envoie l’invitation une fois que vous avez approuvé, pas avant. Si les invités, l’heure ou le titre de l’événement ont changé entre-temps, aucune invitation n’est envoyée : la tâche vous l’indique et vous devez la demander à nouveau.

- Elle peut aussi ajouter des invités à un événement que vous organisez, ou en retirer. Si un événement a déjà des invités, une tâche ne fait aucun autre changement.
- **Modifier** peut [ajouter des invités ou en retirer](calendar.md) avant l’envoi des invitations. Vous pouvez aussi le demander dans le chat de la tâche, par exemple : « invite aussi Kim ».
- Nommez les invités comme vous le feriez à l’oral : « invite Sam », « invite aussi ma fille ». L’adresse vient de votre [Graph](graph.md), vous n’avez donc pas besoin de l’épeler. S’il y a plusieurs adresses, elle choisit celle utilisée pour l’inviter auparavant, sinon celle que vous utilisez le plus souvent ensemble.
- Si plusieurs personnes correspondent à un nom, elle choisit un membre de votre famille ou la personne dont vous êtes clairement le plus proche. Si elle hésite encore, elle vous demande une seule fois de qui vous parlez. En attendant, l’événement est prêt avec les autres invités.
- Plusieurs événements à la fois, jusqu’à 12, sont regroupés dans une liste avec un seul bouton, par exemple **Ajouter 9 événements et inviter 2**. La liste indique chaque date. Si une modification échoue, la ligne correspondante en indique la raison et le bouton ne propose de réessayer que pour cet événement.
- Si certains de ces invités figurent déjà sur l’événement dans votre agenda, elle propose d’ajouter les autres, pour éviter d’inviter quelqu’un deux fois.
- Dans [Parler](talk-live.md), la question indique les invités et vous répondez oui. S’il y a plus de cinq invités, la demande reste affichée à l’écran.
- La fonction est disponible dans votre propre agenda. Dans un agenda partagé avec vous, elle propose l’événement sans invités et vous le précise. The Machine ne peut pas modifier les agendas Outlook.

## Connecter l’agenda

Sur une Machine hébergée, la connexion se fait en même temps que Gmail : sur votre page de configuration, dans **Mail et agenda**, appuyez sur **Connecter Google**.

Sur votre propre ordinateur, une fois votre Machine [associée à votre compte](friends.md#a-machine-on-your-own-computer), ouvrez **Connexions**, puis **Agenda**, choisissez Google Agenda et appuyez sur **Se connecter avec Google**. La connexion se fait en même temps que Gmail.

Avec votre propre app : lancez `assistant connect calendar` ou ouvrez **Utiliser votre propre app** à cet endroit. Elle vous demande quel agenda lire.

## Supprimer l’agenda

- Sur une Machine hébergée : ouvrez l’agenda dans **Connexions**, puis **Détails** et **Déconnecter**. Cela supprime Gmail et Agenda pour cette adresse.
- Sur votre propre ordinateur : ouvrez **Connexions**, choisissez l’agenda, puis **Détails** et **Déconnecter**.

## Désinstaller l’app sur Google

Dans votre compte Google, ouvrez Sécurité, puis Vos connexions aux applications et services tiers, et supprimez l’app. Consultez l’article [Gmail](gmail.md).
