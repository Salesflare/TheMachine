---
title: Google Agenda
area: connections
summary: Vos réunions pour arriver préparé et assurer le suivi. Rien ne change sans que vous appuyiez sur un bouton.
covers: connector:calendar
code: onboarding.py, machine/sources/google_api.py, machine/sources/other_calendars.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google
order: 11
translated: 8c52314dfe5009eb
---
## Ce que l’agenda lit

Vos événements des 7 derniers jours et des 30 prochains jours, avec les événements récurrents inclus. Ils apparaissent dans l’onglet [Agenda](calendar.md) et aident à créer des tâches liées à une réunion. Les fichiers joints à une invitation sont conservés uniquement sous forme de titre et de lien.

## Ce que l’agenda peut faire

Rien de lui-même. Il ne répond jamais à une invitation et n’invite que les personnes que vous indiquez vous-même.

Si la connexion permet de modifier des agendas, vous pouvez ajouter, modifier ou supprimer un événement sans invités, dans votre propre agenda ou dans un agenda partagé que vous pouvez modifier. Chaque modification nécessite votre accord, dans [Agenda](calendar.md) ou depuis une tâche qui le propose. Une connexion via **Connecter Google** permet uniquement de consulter vos agendas.

Sur votre propre ordinateur, une tâche peut aussi proposer une modification dans un autre agenda de ce compte Google, qui ne figure pas dans **Connexions**. Elle indique le nom de l’agenda et du compte, et rien ne change avant que vous appuyiez sur un bouton. Si vous demandez vous-même la modification, votre Machine peut aussi l’effectuer directement.

Dans votre propre agenda, vous pouvez aussi inviter des personnes depuis le formulaire d’[Agenda](calendar.md). Le bouton indique combien de personnes recevront une invitation, et Google envoie les invitations lorsque vous appuyez dessus. Une tâche n’invite jamais personne.

## Connecter l’agenda

Sur une Machine hébergée, la connexion se fait en même temps que celle de Gmail : sur votre page de configuration, sous **E-mail et agenda**, appuyez sur **Connecter Google**.

Sur votre propre ordinateur, une fois la [connexion à votre compte établie](friends.md#a-machine-on-your-own-computer) : ouvrez **Connexions**, puis **Agenda**, sélectionnez Google Agenda et appuyez sur **Se connecter avec Google**. La connexion se fait en même temps que celle de Gmail.

Avec votre propre app : exécutez `assistant connect calendar` ou ouvrez **Utiliser votre propre app**. L’app vous demande quel agenda consulter.

## Supprimer la connexion

- Sur une Machine hébergée : appuyez sur **Déconnecter** à côté de l’adresse sur votre page de configuration. Gmail et Agenda seront alors déconnectés pour cette adresse.
- Sur votre propre ordinateur : ouvrez **Connexions**, puis l’agenda, appuyez sur **Détails**, puis sur **Déconnecter**.

## Désinstaller l’app sur Google

Dans votre compte Google, ouvrez Sécurité, puis Vos connexions aux applications et services tiers, et supprimez l’app. Consultez l’article [Gmail](gmail.md).
