---
title: Une connexion nécessite votre aide
area: troubleshooting
summary: Une source indique « Attend votre aide » ou n’importe plus rien. Voici quoi essayer.
covers:
code: onboarding.py, dashboard.html, assistant.py
order: 1
translated: 5ebf56b2b34eb999
---
## Vérifier son état

Ouvrez **Connexions**. Chaque source indique son état :

- **Reconnexion automatique** : un petit problème passager. La source réessaie automatiquement.
- **En attente de la première synchro** : la connexion vient d’être établie. Patientez quelques minutes.
- **Relit à** 07:00 : X et LinkedIn ne lisent les données que pendant la journée. Vous n’avez rien à faire.
- **Pas encore configuré** : personne ne s’y est encore connecté ici. Appuyez sur **Connecter**. La synchronisation démarre dans la minute qui suit.
- **Attend votre aide** : ouvrez **Détails**. Vous y trouverez la cause du problème et les étapes à suivre.
- **Bloqué par votre organisation** : les règles Microsoft de votre entreprise empêchent The Machine d’accéder au service. Contactez votre administrateur. Consultez [Si votre organisation bloque l’accès](microsoft.md#if-your-organization-blocks-it).
- **Téléphone déconnecté** : votre téléphone Android ne parvient pas à joindre votre Machine. Ouvrez l’application The Machine sur votre téléphone, ou l’application OpenClaw si vous l’avez connecté de cette façon.

Une source qui n’importe rien depuis plus longtemps que d’habitude affiche **En attente d’une nouvelle synchro**. Le message disparaît automatiquement dès qu’une synchronisation aboutit.

Le nombre affiché sur **Connexions** indique uniquement les sources qui nécessitent votre aide.

## Solutions courantes

- « Connectez-vous de nouveau à Google » (ou à Microsoft) : une seule action sur **Reconnecter** rétablit toutes les sources de ce compte, comme Gmail et Agenda. Ce message apparaît lorsque votre session a expiré ou que vous avez révoqué l’accès de The Machine depuis votre compte Google ou Microsoft.
- « nécessite une nouvelle connexion » : appuyez sur **Reconnecter**, puis connectez-vous.
- « nécessite un programme absent de cet ordinateur » : exécutez la commande indiquée sur sa fiche dans un terminal de cet ordinateur. Elle précise quoi installer ou détecte un programme qui a changé d’emplacement.
- Configuration de l’accès Microsoft toujours en cours : une nouvelle tentative est lancée automatiquement.
- « Reconnectez Microsoft To Do » (ou une autre source) : appuyez sur **Reconnecter**, puis connectez-vous.
- « a refusé une demande », « Impossible de lire » ou « Impossible de joindre » : une nouvelle tentative est lancée automatiquement. Si le message persiste, envoyez un rapport depuis **Aide**, puis **Signaler un bug**.
- Slack ou Zoom : appuyez sur **Reconnecter**. Pour une ancienne connexion, appuyez sur **Se connecter avec Slack** ou **Se connecter avec Zoom**, puis utilisez le même compte.
- Android : ouvrez l’application The Machine sur votre téléphone et autorisez l’accès aux notifications. Si vous l’avez connecté avec l’application OpenClaw, autorisez l’accès aux notifications dans celle-ci.

Sur votre propre ordinateur, `assistant doctor` vérifie chaque source et indique comment résoudre chaque problème.

Vous êtes toujours bloqué ? Consultez [Contacter le support](get-support.md).
