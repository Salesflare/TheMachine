---
title: Microsoft Teams
area: connections
summary: Chats Teams, conversations de réunion et notes de réunion pour un compte professionnel ou scolaire. Les réponses sont envoyées uniquement après votre approbation.
covers: connector:teams
code: connectors/teams.py, machine/sending/teams_send.py, machine/sources/ms_graph.py, onboarding.py
site: Connect Microsoft Teams
translated: b60338585f792a6a
---
## Ce que The Machine lit

Vos chats individuels, de groupe et de réunion dans Teams : les 7 derniers jours au moment de la connexion, puis les nouveaux messages toutes les quelques minutes. Environ un an d’anciens chats et de fils de discussion de canal, avec l’accord de votre administrateur, est ensuite importé petit à petit sous forme d’[historique](history.md), sans rien ralentir.

Avec l’accord de votre administrateur, The Machine lit aussi :

- Les fils de discussion dans les canaux de vos équipes.
- Les transcriptions des réunions que vous avez organisées.
- Les notes de réunion et les actions à effectuer de Copilot, si vous disposez d’une licence Microsoft 365 Copilot.

Chaque transcription ou ensemble de notes apparaît dans l’événement correspondant de votre Agenda, avec la mention **De Teams**. Même sans ces éléments, le chat de la réunion reste disponible.

Les bots, les applications et les messages système sont exclus.

## Ce que The Machine peut faire

Répondre dans un chat individuel, de groupe ou de réunion à l’origine d’une tâche. The Machine rédige la réponse. Elle est envoyée uniquement après que vous l’avez relue et que vous avez appuyé sur **Envoyer maintenant**. Elle est envoyée en votre nom, dans ce chat. The Machine ne démarre jamais de nouveau chat.

The Machine ne publie pas dans les canaux. Pour répondre dans un fil de discussion de canal, ouvrez-le avec **Ouvrir dans Teams**.

Envoyer et retirer des réactions dans les chats où votre connexion Teams peut envoyer des réponses. Les messages de canal n’ont pas de sélecteur de réactions, car la connexion n’a pas l’autorisation d’y envoyer des messages.

## Les autorisations demandées

Microsoft demande l’autorisation pour que The Machine lise vos chats et votre profil, et envoie des messages de chat en votre nom. Aucune approbation d’administrateur n’est nécessaire.

Si vous avez connecté Teams avant que The Machine puisse envoyer des réponses, sa carte affiche **Reconnectez-vous pour envoyer des réponses.** Appuyez sur **Reconnecter** et donnez à nouveau votre autorisation. En attendant, vous pouvez envoyer le brouillon depuis Teams.

L’accès aux canaux, aux transcriptions et aux notes Copilot doit être approuvé une fois par l’administrateur de votre organisation. En attendant, la carte Teams indique ce que The Machine ne peut pas encore lire et pourquoi.

Cette connexion fonctionne uniquement avec un compte Microsoft professionnel ou scolaire. Les comptes personnels ne contiennent pas de chats Teams accessibles de cette façon.

## Connecter Teams

Sur une Machine hébergée :

1. Dans le tableau de bord, ouvrez **Connexions**, puis **Chat** pour **Microsoft Teams** ou **Réunions** pour **Réunions Teams**. Les deux utilisent la même connexion.
2. Appuyez sur **Se connecter avec Microsoft** et donnez votre autorisation. Vous reviendrez au tableau de bord.
3. Pour les canaux et les notes de réunion, envoyez à votre administrateur le lien affiché sur la page de connexion. Une fois l’accès approuvé, reconnectez Teams.

Pendant la configuration, la page de configuration propose aussi **Connecter Microsoft Teams**.

Sur votre propre ordinateur, une fois qu’elle est [associée à votre compte](friends.md#a-machine-on-your-own-computer), ouvrez **Connexions**, puis **Chat** ou **Réunions**. Choisissez **Microsoft Teams** ou **Réunions Teams**, puis appuyez sur **Se connecter avec Microsoft**. La connexion donne alors accès à vos chats et à vos chats de réunion. Les canaux et les notes de réunion ne sont pas encore disponibles.

## Supprimer la connexion

Dans le tableau de bord, ouvrez **Connexions**, puis Microsoft Teams, **Détails**, et enfin **Déconnecter**. Sur une Machine hébergée, **Retirer ↗** ouvre la page de configuration : appuyez sur **Retirer**. Les données déjà importées restent disponibles.

## Révoquer l’accès dans Microsoft

Ouvrez myapps.microsoft.com et supprimez The Machine. Si Outlook est connecté avec la même adresse, cette action le déconnecte aussi.
