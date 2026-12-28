---
title: Google Agenda
area: connections
summary: Vos réunions, pour vous préparer et assurer le suivi. Rien ne change sans que vous appuyiez.
covers: connector:calendar
code: onboarding.py, machine/sources/google_api.py, machine/sources/other_calendars.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google
order: 11
translated: 74b3287cf49fcc96
---
## Ce qu’elle lit

Vos événements des 7 derniers jours aux 30 prochains jours, avec les occurrences des événements récurrents. Ils s’affichent dans l’onglet [Agenda](calendar.md) et aident à créer des tâches liées à une réunion. Les fichiers joints à une invitation sont conservés uniquement sous forme de titre et de lien.

## Ce qu’elle peut faire

Rien sans action de votre part. Elle ne répond jamais à une invitation et n’invite des personnes qu’après votre approbation de leur nom et de leur adresse.

Si la connexion dispose d’autorisations d’écriture sur les agendas, vous pouvez ajouter, modifier ou supprimer un événement sans invités, sur votre propre agenda ou sur un agenda partagé que vous pouvez modifier. Chaque modification nécessite votre validation : dans l’[Agenda](calendar.md) ou depuis une tâche qui le propose. Une connexion via **Connecter Google** permet uniquement la lecture.

Sur votre propre ordinateur, une tâche peut aussi proposer une modification sur un autre agenda de ce compte Google, qui ne figure pas dans **Connexions**. Elle indique le nom de l’agenda et du compte, et ne modifie rien tant que vous n’appuyez pas. Si vous demandez vous-même la modification, votre Machine peut aussi l’effectuer directement.

Sur votre propre agenda, vous pouvez aussi inviter des personnes depuis le formulaire de l’[Agenda](calendar.md). Le bouton indique le nombre de personnes invitées, et Google leur envoie les invitations lorsque vous appuyez dessus.

### Inviter des personnes depuis une tâche

Demandez-le dans une tâche, par exemple : « Ajoute ça jeudi à 15 h et invite Sam ». La tâche affiche chaque invité avec son nom et son adresse, et le bouton indique le nombre de personnes : **Ajouter et inviter 2**. Google leur envoie l’invitation par e-mail après votre approbation, jamais avant. Si les invités, l’heure ou le titre de l’événement ont changé entre-temps, rien n’est envoyé. La tâche vous l’indique et vous pouvez refaire la demande.

- Elle peut aussi ajouter des invités à un événement que vous organisez, ou en retirer. Si un événement a déjà des invités, une tâche ne fait aucun autre changement.
- Les invités sont des personnes mentionnées dans les messages de la tâche, ou des personnes dont vous indiquez le nom ou l’adresse. Si une personne a deux adresses, ou si deux personnes ont le même nom, elle vous demande laquelle choisir.
- Plusieurs événements à la fois, jusqu’à 12, sont regroupés dans une liste avec un seul bouton, par exemple **Ajouter 9 événements et inviter 2**. La liste indique chaque date. Si une modification échoue, la ligne correspondante en indique la raison et le bouton ne propose de réessayer que pour cet événement.
- Si certains de ces invités figurent déjà sur l’événement dans votre agenda, elle propose d’ajouter les autres, pour éviter d’inviter quelqu’un deux fois.
- Dans [Discussion](talk-live.md), la question indique les invités et vous répondez oui. S’il y a plus de cinq invités, la demande reste affichée à l’écran.
- Cette fonction marche sur votre propre agenda si la connexion dispose d’autorisations d’écriture. Sur un agenda partagé avec vous, elle propose l’événement sans invités et le précise. Les événements des agendas Outlook ne peuvent pas être modifiés depuis The Machine.

## Connecter l’agenda

Sur une Machine hébergée, la connexion se fait en même temps que Gmail : sur votre page de configuration, dans **Mail et Agenda**, appuyez sur **Connecter Google**.

Sur votre propre ordinateur, une fois votre Machine [associée à votre compte](friends.md#a-machine-on-your-own-computer), ouvrez **Connexions**, puis **Agenda**, choisissez Google Agenda et appuyez sur **Se connecter avec Google**. La connexion se fait en même temps que Gmail.

Avec votre propre app : lancez `assistant connect calendar` ou ouvrez **Utiliser votre propre app** à cet endroit. Elle vous demande quel agenda lire.

## Supprimer l’agenda

- Sur une Machine hébergée : appuyez sur **Déconnecter** à côté de l’adresse sur votre page de configuration. Gmail et Agenda seront supprimés pour cette adresse.
- Sur votre propre ordinateur : ouvrez **Connexions**, choisissez l’agenda, puis **Détails** et **Déconnecter**.

## Désinstaller l’app sur Google

Dans votre compte Google, ouvrez Sécurité, puis Vos connexions aux applications et services tiers, et supprimez l’app. Consultez l’article [Gmail](gmail.md).
