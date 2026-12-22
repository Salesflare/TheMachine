---
title: Une connexion nécessite votre aide
area: troubleshooting
summary: Une source indique **Attend votre aide** ou ne récupère plus rien. Voici quoi essayer.
covers:
code: onboarding.py, dashboard.html, assistant.py
order: 1
translated: cab0fbfc3fefde71
---
## Vérifier son état

Ouvrez **Connexions**. Chaque source indique son état :

- **Reconnexion automatique** : un petit problème passager. La source réessaie toute seule.
- **En attente de la première synchro** : la connexion vient d’être établie. Patientez quelques minutes.
- **Lecture suivante à** 07:00 : X et LinkedIn ne récupèrent des données que pendant la journée. Vous n’avez rien à faire.
- **Pas encore configuré** : personne ne s’est encore connecté à cette source ici. Appuyez sur **Connecter**. La connexion démarre en moins d’une minute.
- **Attend votre aide** : ouvrez **Détails**. Vous y trouverez la cause du problème et la marche à suivre.
- **Bloqué par votre organisation** : les règles Microsoft de votre entreprise empêchent The Machine d’y accéder. Contactez votre administrateur. Consultez [Si votre organisation bloque The Machine](microsoft.md#if-your-organization-blocks-it).
- **Téléphone déconnecté** : votre téléphone Android ne communique plus avec votre Machine. Ouvrez l’application OpenClaw sur votre téléphone.

Une source qui ne récupère rien depuis plus longtemps que d’habitude indique **En attente d’une nouvelle synchro**. Le statut disparaît de lui-même dès qu’une synchro aboutit.

Le nombre affiché sur **Connexions** compte uniquement les sources qui nécessitent votre aide.

## Solutions courantes

- « Reconnectez-vous à Google » (ou à Microsoft) : une seule action sur **Reconnecter** rétablit toutes les sources de ce compte, comme Gmail et Agenda.
- « vous devez vous reconnecter » : appuyez sur **Reconnecter**, puis connectez-vous.
- « nécessite un programme absent de cet ordinateur » : exécutez la commande de sa fiche dans un terminal sur cet ordinateur. Elle indique quoi installer ou trouve un programme qui a été déplacé.
- Microsoft configure toujours l’accès : la tentative reprend automatiquement.
- « Reconnectez Microsoft To Do » (ou une autre source) : appuyez sur **Reconnecter**, puis connectez-vous.
- « a refusé une demande », « Impossible de lire » ou « Impossible de joindre » : la tentative reprend automatiquement. Si le message persiste, envoyez un signalement depuis **Aide**, puis **Signaler un bug**.
- Slack ou Zoom : appuyez sur **Reconnecter**. Pour une ancienne connexion, appuyez sur **Se connecter avec Slack** ou **Se connecter avec Zoom**, puis utilisez le même compte.
- Android : ouvrez l’application OpenClaw sur votre téléphone et autorisez l’accès aux notifications.

Sur votre propre ordinateur, `assistant doctor` vérifie chaque source et indique comment résoudre chaque problème.

Le problème persiste ? Consultez [Contacter le support](get-support.md).
