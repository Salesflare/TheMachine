---
title: Une connexion nécessite votre aide
area: troubleshooting
summary: Une source affiche « Attend votre aide » ou ne récupère plus rien. Voici quoi essayer.
covers:
code: onboarding.py, dashboard.html, assistant.py
order: 1
translated: 19541a85c00787a2
---
## Vérifier son état

Ouvrez **Connexions**. L’état de chaque source est indiqué :

- **Reconnexion automatique** : un petit incident. La source réessaie toute seule.
- **En attente de la première synchro** : la source vient d’être connectée. Attendez quelques minutes.
- **Prochaine lecture à** 07:00 : X et LinkedIn ne consultent les données que pendant la journée. Vous n’avez rien à faire.
- **Pas encore configuré** : personne ne s’y est encore connecté. Cliquez sur **Connecter**. La connexion démarre dans la minute.
- **Attend votre aide** : ouvrez **Détails**. Vous y trouverez la cause du problème et la marche à suivre.
- **Bloqué par votre organisation** : les règles Microsoft de votre entreprise empêchent The Machine d’accéder au compte. Demandez de l’aide à votre administrateur. Consultez [Si votre organisation bloque l’accès](microsoft.md#if-your-organization-blocks-it).
- **Téléphone déconnecté** : votre téléphone Android n’arrive pas à joindre votre Machine. Ouvrez l’application The Machine sur votre téléphone, ou l’application OpenClaw si vous l’avez connectée de cette façon.

Une source qui ne récupère rien depuis plus longtemps que d’habitude affiche **En attente d’une nouvelle synchro**. Le message disparaît tout seul dès qu’une synchronisation aboutit.

Le nombre affiché dans **Connexions** ne compte que les sources qui nécessitent votre aide.

## Solutions courantes

- « Reconnectez-vous à Google » (ou Microsoft) : cliquez une fois sur **Reconnecter** pour rétablir toutes les sources associées à ce compte, comme Gmail et Agenda.
- « Vous devez vous reconnecter » : cliquez sur **Reconnecter**, puis connectez-vous.
- « Un programme requis n’est pas installé sur cet ordinateur » : exécutez la commande indiquée sur sa fiche dans un terminal sur cet ordinateur. Elle vous indique quoi installer ou repère un programme qui a été déplacé.
- Microsoft configure encore l’accès : la connexion réessaie toute seule.
- « Reconnectez Microsoft To Do » (ou une autre source) : cliquez sur **Reconnecter**, puis connectez-vous.
- « Requête refusée », « Impossible de lire » ou « Impossible de joindre » : la connexion réessaie toute seule. Si le message persiste, envoyez un rapport depuis **Aide**, puis **Signaler un bug**.
- Slack ou Zoom : cliquez sur **Reconnecter**. Pour une ancienne connexion, cliquez sur **Se connecter avec Slack** ou **Se connecter avec Zoom**, puis utilisez le même compte.
- Android : ouvrez l’application The Machine sur votre téléphone et autorisez-la à accéder aux notifications. Si vous l’avez connectée via l’application OpenClaw, faites de même dans cette application.

Sur votre propre ordinateur, `assistant doctor` vérifie chaque source et indique comment résoudre chaque problème.

Vous êtes toujours bloqué ? Consultez [Contacter le support](get-support.md).
