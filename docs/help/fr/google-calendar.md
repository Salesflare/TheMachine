---
title: Google Agenda
area: connections
summary: Vos réunions, pour arriver préparé et assurer le suivi. Rien ne change sans votre accord.
covers: connector:calendar
code: onboarding.py, machine/sources/google_api.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google
order: 11
translated: b0a93849ef62743a
---
## Ce qu’il lit

Vos événements des 7 derniers jours aux 30 prochains jours, y compris les occurrences des événements récurrents. Ils apparaissent dans l’onglet [Agenda](calendar.md) et aident à créer des tâches liées à une réunion. Les fichiers joints à une invitation sont conservés uniquement sous forme de titre et de lien.

## Ce qu’il peut faire

Rien de sa propre initiative. Il ne répond jamais à une invitation et n’invite que les personnes que vous indiquez vous-même.

Si la connexion permet de modifier les agendas, vous pouvez ajouter, modifier ou supprimer un événement sans invités, sur votre propre agenda ou sur un agenda partagé que vous pouvez modifier. Vous devez appuyer pour confirmer chaque modification, dans [Agenda](calendar.md) ou depuis une tâche qui le propose. Une connexion via **Connecter Google** permet uniquement de lire les données.

Sur votre propre agenda, vous pouvez aussi inviter des personnes depuis le formulaire d’[Agenda](calendar.md). Le bouton indique combien de personnes recevront une invitation, et Google envoie les invitations lorsque vous appuyez dessus. Une tâche n’invite jamais personne.

## Le connecter

Sur une Machine hébergée, la connexion se fait en même temps que Gmail : sur votre page de configuration, sous **Mail et agenda**, appuyez sur **Connecter Google**.

Sur votre propre ordinateur, une fois qu’elle est [associée à votre compte](friends.md#a-machine-on-your-own-computer), ouvrez **Connexions**, puis **Agenda**, choisissez Google Agenda et appuyez sur **Se connecter avec Google**. La connexion se fait en même temps que Gmail.

Avec votre propre app : exécutez `assistant connect calendar` ou ouvrez **Utiliser votre propre app** à cet endroit. Vous devrez choisir l’agenda à lire.

## Le supprimer

- Sur une Machine hébergée : appuyez sur **Déconnecter** à côté de l’adresse sur votre page de configuration. Gmail et Agenda seront supprimés pour cette adresse.
- Sur votre propre ordinateur : ouvrez **Connexions**, puis l’agenda, appuyez sur **Détails**, puis sur **Déconnecter**.

## Le désinstaller dans Google

Dans votre compte Google, ouvrez Sécurité, puis Vos connexions aux applications et services tiers, et supprimez l’application. Consultez [Gmail](gmail.md).
