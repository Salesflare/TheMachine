---
title: Google Agenda
area: connections
summary: Vos réunions, pour vous préparer et assurer le suivi. Rien ne change sans que vous appuyiez.
covers: connector:calendar
code: onboarding.py, machine/sources/google_api.py, machine/sources/other_calendars.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google
order: 11
translated: 1f6790b2877df070
---
## Ce que Google Agenda lit

Vos événements des 7 derniers jours et des 30 prochains jours, avec les occurrences des événements récurrents. Ils apparaissent dans l’onglet [Agenda](calendar.md) et aident à créer des tâches liées à une réunion. Les fichiers joints à une invitation ne sont conservés que sous forme de titre et de lien.

## Ce que Google Agenda peut faire

Rien de son propre chef. Google Agenda ne répond jamais à une invitation et n’invite des personnes qu’après votre approbation de leur nom et de leur adresse.

Si la connexion autorise la modification des agendas, vous pouvez ajouter, modifier ou supprimer un événement sans invités, dans votre propre agenda ou dans un agenda partagé que vous pouvez modifier. Chaque modification nécessite votre appui, dans [Agenda](calendar.md) ou depuis une tâche qui le propose. Une connexion via **Connecter Google** permet uniquement de lire les données.

Sur votre propre ordinateur, une tâche peut aussi proposer une modification dans un autre agenda de ce compte Google, qui ne figure pas dans **Connexions**. Elle indique le nom de l’agenda et du compte, et rien ne change avant que vous appuyiez. Si vous demandez vous-même la modification, votre Machine peut aussi la faire directement.

Dans votre propre agenda, vous pouvez aussi inviter des personnes depuis le formulaire [Agenda](calendar.md). Le bouton indique combien de personnes recevront une invitation, et Google envoie les invitations lorsque vous appuyez dessus.

### Inviter des personnes depuis une tâche

Demandez-le dans une tâche, par exemple : « ajoute ceci à l’agenda jeudi à 15 h et invite Sam ». La tâche affiche chaque invité avec son nom et son adresse, et le bouton indique leur nombre : **Ajouter et inviter 2**. Google leur envoie l’invitation par e-mail une fois que vous l’avez approuvée, pas avant. Si les invités, l’heure ou le titre de l’événement ont changé entre-temps, rien n’est envoyé. La tâche vous l’indique et vous pouvez refaire la demande.

- Vous pouvez aussi ajouter des invités à un événement que vous organisez, ou les retirer. Si un événement compte déjà des invités, une tâche ne modifie rien d’autre.
- Les invités sont des personnes mentionnées dans les messages de la tâche, ou des personnes dont vous indiquez le nom ou l’adresse. Si une personne a deux adresses, ou si deux personnes ont le même nom, la tâche vous demande laquelle choisir.
- Si l’événement figure déjà dans votre agenda avec certains de ces invités, la tâche propose d’y ajouter les autres pour éviter les invitations en double.
- Dans [Discussion](talk-live.md), la question indique les invités et vous répondez oui. Si plus de cinq invités sont concernés, la demande reste en attente à l’écran.
- Cette fonction est disponible dans votre propre agenda, si la connexion autorise les modifications. Dans un agenda partagé avec vous, elle propose l’événement sans invités et vous le précise. Les agendas Outlook ne peuvent pas être modifiés depuis The Machine.

## Connecter Google Agenda

Sur une Machine hébergée, Google Agenda se connecte en même temps que Gmail. Sur votre page de configuration, sous **Courrier et Agenda**, appuyez sur **Connecter Google**.

Sur votre propre ordinateur, une fois [associé à votre compte](friends.md#a-machine-on-your-own-computer), ouvrez **Connexions**, puis **Agenda**, choisissez Google Agenda et appuyez sur **Se connecter avec Google**. Google Agenda se connecte en même temps que Gmail.

Avec votre propre app : exécutez `assistant connect calendar` ou ouvrez **Utiliser votre propre app** à cet endroit. Google Agenda vous demande quel agenda lire.

## Supprimer Google Agenda

- Sur une Machine hébergée : appuyez sur **Déconnecter** à côté de l’adresse, sur votre page de configuration. Cela supprime Gmail et Agenda pour cette adresse.
- Sur votre propre ordinateur : ouvrez **Connexions**, puis l’agenda, appuyez sur **Détails**, puis sur **Déconnecter**.

## Désinstaller l’app sur Google

Dans votre compte Google, ouvrez Sécurité, puis Vos connexions aux applications et services tiers, et supprimez l’app. Consultez [Gmail](gmail.md).
