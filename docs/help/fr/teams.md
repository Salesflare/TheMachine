---
title: Microsoft Teams
area: connections
summary: Chats Teams, chats de réunion et notes de réunion avec un compte professionnel ou scolaire. Les réponses sont envoyées uniquement après votre approbation.
covers: connector:teams
code: connectors/teams.py, machine/sending/teams_send.py, ms_graph.py, onboarding.py
site: Connect Microsoft Teams
translated: ed251e9c4aa37cfd
---
## Contenu consulté

Vos chats individuels, de groupe et de réunion dans Teams : les 7 derniers jours au moment de la connexion, puis les nouveaux messages toutes les quelques minutes. Environ un an d’anciens chats et, avec l’accord de votre administrateur, de fils de discussion dans les canaux sont ensuite importés progressivement dans l’[historique](history.md), sans ralentir quoi que ce soit.

Avec l’accord de votre administrateur, elle consulte aussi :

- Les fils de discussion dans les canaux de vos équipes.
- Les transcriptions des réunions que vous avez organisées.
- Les notes de réunion et les actions à effectuer de Copilot, si vous avez une licence Microsoft 365 Copilot.

Chaque transcription ou ensemble de notes est associé à la réunion correspondante dans votre agenda, avec la mention **De Teams**. Sans ces éléments, le chat de réunion reste disponible.

Les bots, les applications et les messages système sont exclus.

## Ce qu’elle peut faire

Répondre dans un chat individuel, de groupe ou de réunion dont provient une tâche. The Machine rédige la réponse. Elle est envoyée uniquement après que vous l’avez relue et que vous avez appuyé sur **Envoyer maintenant**, en votre nom, dans ce chat. The Machine ne démarre jamais de nouveau chat.

Elle ne publie pas dans les canaux. Pour répondre dans un fil de discussion d’un canal, ouvrez-le avec **Ouvrir dans Teams**.

Envoyer et retirer des réactions dans les chats où votre connexion Teams peut envoyer des réponses. Les messages des canaux n’ont pas de sélecteur de réactions, car la connexion n’a pas l’autorisation d’y envoyer des réactions.

## Autorisations demandées

Microsoft demande l’autorisation de laisser The Machine lire vos chats et votre profil, et envoyer des messages dans les chats en votre nom. Aucune approbation d’administrateur n’est nécessaire.

Si vous avez connecté Teams avant que l’envoi de réponses soit possible, sa fiche indique **Reconnecter pour envoyer des réponses.** Appuyez sur **Reconnecter** et autorisez à nouveau l’accès. En attendant, vous pouvez envoyer le brouillon dans Teams.

Les canaux, les transcriptions et les notes de Copilot doivent être approuvés une fois par l’administrateur de votre organisation. En attendant, la fiche Teams indique ce qu’elle ne peut pas encore consulter et pourquoi.

Cette fonctionnalité ne fonctionne qu’avec un compte Microsoft professionnel ou scolaire. Les comptes personnels ne donnent pas accès aux chats Teams de cette manière.

## Connecter Teams

Sur une Machine hébergée :

1. Dans le tableau de bord, ouvrez **Connexions**, puis **Chat** pour **Microsoft Teams** ou **Réunions** pour **Réunions Teams**. Les deux utilisent la même connexion.
2. Appuyez sur **Se connecter avec Microsoft** et autorisez l’accès. Vous revenez au tableau de bord.
3. Pour les canaux et les notes de réunion, envoyez à votre administrateur le lien affiché sur la page de connexion. Une fois l’accès approuvé, reconnectez Teams.

Pendant la configuration, la page de configuration propose aussi **Connecter Microsoft Teams**.

Sur votre propre ordinateur, une fois qu’il est [associé à votre compte](friends.md#a-machine-on-your-own-computer) : ouvrez **Connexions**, puis **Chat** ou **Réunions**, sélectionnez **Microsoft Teams** ou **Réunions Teams**, puis appuyez sur **Se connecter avec Microsoft**. The Machine y lit vos chats et vos chats de réunion. Les canaux et les notes de réunion n’y sont pas encore disponibles.

## Supprimer la connexion

Dans le tableau de bord : ouvrez **Connexions**, puis Microsoft Teams, **Détails**, et enfin **Déconnecter**. Les éléments déjà importés restent disponibles.

## Révoquer l’accès dans Microsoft

Ouvrez myapps.microsoft.com et supprimez The Machine. Si Outlook est connecté avec la même adresse, cette opération le déconnecte aussi.
