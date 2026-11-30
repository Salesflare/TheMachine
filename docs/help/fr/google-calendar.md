---
title: Google Agenda
area: connections
summary: Vos réunions, pour arriver préparé et assurer le suivi. Rien ne change sans que vous appuyiez sur un bouton.
covers: connector:calendar
code: onboarding.py, google_api.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google
order: 11
translated: 61cfc2dcb28df876
---
## Ce qu’elle lit

Vos événements des 7 derniers jours aux 30 prochains jours, avec les événements récurrents détaillés. Ils apparaissent dans l’onglet [Agenda](calendar.md) et aident à créer des tâches liées à une réunion. Les fichiers joints à une invitation sont conservés uniquement sous forme de titre et de lien.

## Ce qu’elle peut faire

Rien de son propre chef. Elle ne répond jamais à une invitation et n’invite que les personnes que vous indiquez vous-même.

Si l’autorisation accordée lors de la connexion permet de modifier les agendas, vous pouvez ajouter, modifier ou supprimer un événement sans invités, dans votre agenda ou dans un agenda partagé que vous pouvez modifier. Chaque modification nécessite que vous appuyiez sur un bouton, dans [Agenda](calendar.md) ou depuis une tâche qui le propose. Une connexion via **Connecter Google** autorise uniquement la lecture.

Dans votre propre agenda, vous pouvez aussi inviter des personnes depuis le formulaire d’[Agenda](calendar.md). Le bouton indique combien de personnes recevront une invitation, et Google envoie les invitations lorsque vous appuyez dessus. Une tâche n’invite jamais personne.

## La connecter

Sur une Machine hébergée, elle se connecte en même temps que Gmail : sur votre page de configuration, sous **E-mail et agenda**, appuyez sur **Connecter Google**.

Sur votre propre ordinateur, une fois la [connexion à votre compte établie](friends.md#a-machine-on-your-own-computer), ouvrez **Connexions**, puis **Agenda**, sélectionnez Google Agenda et appuyez sur **Se connecter avec Google**. Elle se connecte en même temps que Gmail.

Avec votre propre application : exécutez `assistant connect calendar` ou ouvrez **Utiliser votre propre app** à cet endroit. Elle vous demande quel agenda lire.

## La supprimer

- Sur une Machine hébergée : appuyez sur **Déconnecter** à côté de l’adresse, sur votre page de configuration. Cela supprime Gmail et Agenda pour cette adresse.
- Sur votre propre ordinateur : ouvrez **Connexions**, puis l’agenda, **Détails** et enfin **Déconnecter**.

## La désinstaller de Google

Dans votre compte Google, ouvrez Sécurité, puis Vos connexions aux applications et services tiers, et supprimez l’application. Consultez [Gmail](gmail.md).
