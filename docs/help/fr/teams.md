---
title: Microsoft Teams
area: connections
summary: Les chats Teams, les chats de réunion et les notes de réunion d’un compte professionnel ou scolaire. Les réponses sont envoyées uniquement après votre approbation.
covers: connector:teams
code: connectors/teams.py, teams_send.py, ms_graph.py, onboarding.py
site: Connect Microsoft Teams
translated: 3fddcd89a70e6d15
---
## Ce que The Machine lit

Vos chats individuels, de groupe et de réunion dans Teams : les 7 derniers jours au moment de la connexion, puis les nouveaux messages toutes les quelques minutes. Environ un an d’anciens chats et de fils de discussion dans les canaux, avec l’accord de votre administrateur, est ensuite importé petit à petit dans l’[historique](history.md), sans rien bloquer.

Avec l’accord de votre administrateur, The Machine lit aussi :

- Les fils de discussion dans les canaux de vos équipes.
- Les transcriptions des réunions que vous avez organisées.
- Les notes de réunion et les actions à mener de Copilot, si vous avez une licence Microsoft 365 Copilot.

Chaque transcription ou ensemble de notes apparaît dans l’événement correspondant de votre Agenda, avec la mention **De Teams**. Même sans ces éléments, le chat de la réunion reste disponible.

Les bots, les applications et les messages système sont ignorés.

## Ce que The Machine peut faire

Répondre dans un chat individuel, de groupe ou de réunion à l’origine d’une tâche. The Machine rédige la réponse, qui n’est envoyée qu’après que vous l’avez vérifiée et que vous avez appuyé sur **Envoyer maintenant**. Elle est envoyée en votre nom, dans ce chat. The Machine ne démarre jamais de nouveau chat.

The Machine ne publie pas dans les canaux. Pour répondre dans un fil de discussion d’un canal, ouvrez-le avec **Ouvrir dans Teams**.

Envoyer et annuler des réactions dans les chats où votre connexion Teams peut envoyer des réponses. Les messages de canal n’ont pas de sélecteur de réactions, car la connexion n’a pas l’autorisation d’y envoyer des messages.

## Ce que The Machine demande

Microsoft vous demande l’autorisation de laisser The Machine lire vos chats et votre profil, et envoyer des messages de chat en votre nom. L’accord d’un administrateur n’est pas nécessaire.

Si vous avez connecté Teams avant que The Machine puisse envoyer des réponses, sa carte indique **Reconnecter pour envoyer des réponses.** Appuyez sur **Reconnecter** et donnez à nouveau votre autorisation. En attendant, le brouillon reste disponible pour que vous l’envoyiez dans Teams.

L’accès aux canaux, aux transcriptions et aux notes de Copilot doit être approuvé une fois par l’administrateur de votre organisation. En attendant, la carte Teams indique ce que The Machine ne peut pas encore lire et pourquoi.

Cette connexion fonctionne uniquement avec un compte Microsoft professionnel ou scolaire. Les comptes personnels n’ont pas de chats Teams accessibles de cette manière.

## Connecter Teams

Sur une Machine hébergée :

1. Dans le tableau de bord, ouvrez **Connexions**, puis **Chat** pour **Microsoft Teams** ou **Réunions** pour **Réunions Teams**. Les deux options utilisent la même connexion.
2. Appuyez sur **Se connecter avec Microsoft** et autorisez l’accès. Vous reviendrez au tableau de bord.
3. Pour les canaux et les notes de réunion, envoyez à votre administrateur le lien affiché sur la page de connexion. Une fois l’accès approuvé, reconnectez Teams.

Pendant la configuration, la page de configuration propose aussi **Connecter Microsoft Teams**.

Sur votre propre ordinateur, une fois celui-ci [associé à votre compte](friends.md#a-machine-on-your-own-computer) : ouvrez **Connexions**, puis **Chat** ou **Réunions**, choisissez **Microsoft Teams** ou **Réunions Teams**, puis appuyez sur **Se connecter avec Microsoft**. The Machine y lit vos chats et vos chats de réunion. Les canaux et les notes de réunion n’y sont pas encore disponibles.

## Supprimer la connexion

Dans le tableau de bord : ouvrez **Connexions**, puis Microsoft Teams, **Détails**, et enfin **Déconnecter**. Les éléments déjà importés sont conservés.

## Révoquer l’accès dans Microsoft

Ouvrez myapps.microsoft.com et supprimez The Machine. Si Outlook est connecté avec la même adresse, cette opération le déconnecte également.
