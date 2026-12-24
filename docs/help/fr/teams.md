---
title: Microsoft Teams
area: connections
summary: Chats Teams, chats de réunion et notes de réunion pour un compte professionnel ou scolaire. Les réponses ne sont envoyées qu’après votre approbation.
covers: connector:teams
code: connectors/teams.py, machine/sending/teams_send.py, machine/sources/ms_graph.py, onboarding.py
site: Connect Microsoft Teams
translated: 1bff400d8ba71d9c
---
## Ce que la connexion lit

Vos chats individuels, de groupe et de réunion dans Teams : les 7 derniers jours au moment de la connexion, puis les nouveaux messages toutes les quelques minutes. Environ un an d’anciens chats et de fils de discussion de canal, avec l’accord de votre administrateur, est importé ensuite petit à petit dans l’[historique](history.md), sans rien bloquer.

Avec l’accord de votre administrateur, elle lit aussi :

- Les fils de discussion dans les canaux de vos équipes.
- Les transcriptions des réunions que vous avez organisées.
- Les notes de réunion et les actions à effectuer de Copilot, si vous disposez d’une licence Microsoft 365 Copilot.

Chaque transcription ou ensemble de notes apparaît dans votre Agenda, sur la réunion correspondante, avec la mention **De Teams**. Sans transcription ni notes, le chat de la réunion reste disponible.

Les bots, les applications et les messages système sont exclus.

## Ce qu’elle peut faire

Répondre dans un chat individuel, de groupe ou de réunion à l’origine d’une tâche. The Machine rédige la réponse. Elle est envoyée uniquement après que vous l’avez vérifiée et que vous avez appuyé sur **Envoyer maintenant**, en votre nom, dans ce chat. Elle ne démarre jamais de nouveau chat.

Elle ne publie pas dans les canaux. Pour répondre dans un fil de discussion de canal, ouvrez-le avec **Ouvrir dans Teams**.

Envoyer et retirer des réactions dans les chats où votre connexion Teams peut envoyer des réponses. Les messages de canal n’ont pas de menu de réactions, car la connexion n’a pas l’autorisation d’y envoyer des messages.

## Les autorisations demandées

Microsoft vous demande d’autoriser The Machine à lire vos chats et votre profil, et à envoyer des messages dans les chats en votre nom. Aucune autorisation de l’administrateur n’est nécessaire.

Si vous avez connecté Teams avant que la connexion puisse envoyer des réponses, sa fiche indique **Reconnectez-vous pour envoyer des réponses.** Appuyez sur **Reconnecter** et donnez à nouveau votre autorisation. En attendant, le brouillon reste disponible pour que vous l’envoyiez dans Teams.

L’administrateur de votre organisation doit autoriser une fois l’accès aux canaux, aux transcriptions et aux notes de Copilot. En attendant, la fiche Teams indique ce qu’elle ne peut pas encore lire et pourquoi.

Cette connexion fonctionne uniquement avec un compte Microsoft professionnel ou scolaire. Les comptes personnels ne contiennent pas de chats Teams accessibles de cette façon.

## Connecter la connexion

Sur une Machine hébergée :

1. Dans le tableau de bord, ouvrez **Connexions**, puis **Chat** pour **Microsoft Teams** ou **Réunions** pour **Réunions Teams**. Les deux options utilisent la même connexion.
2. Appuyez sur **Se connecter avec Microsoft** et donnez votre autorisation. Vous revenez ensuite au tableau de bord.
3. Pour les canaux et les notes de réunion, envoyez à votre administrateur le lien affiché sur la page de connexion. Une fois l’accès autorisé, reconnectez Teams.

La page de configuration propose aussi **Connecter Microsoft Teams**.

Sur votre propre ordinateur, une fois qu’il est [associé à votre compte](friends.md#a-machine-on-your-own-computer) : ouvrez **Connexions**, puis **Chat** ou **Réunions**, choisissez **Microsoft Teams** ou **Réunions Teams**, puis appuyez sur **Se connecter avec Microsoft**. La connexion lit alors vos chats et vos chats de réunion. Les canaux et les notes de réunion ne sont pas encore disponibles.

## Supprimer la connexion

Dans le tableau de bord, ouvrez **Connexions**, sélectionnez Microsoft Teams, puis **Détails** et **Déconnecter**. Les données déjà importées restent disponibles.

## Révoquer l’accès dans Microsoft

Ouvrez myapps.microsoft.com et supprimez The Machine. Si Outlook est connecté avec la même adresse, il sera également déconnecté.
