---
title: Une connexion nécessite votre aide
area: troubleshooting
summary: Une source affiche **Attend votre aide** ou cesse d’importer des données. Voici quoi essayer.
covers:
code: onboarding.py, dashboard.html, assistant.py
order: 1
translated: 8ebecc90a678034d
---
## Vérifier son état

Ouvrez **Connexions**. Chaque source indique son état :

- **Reconnexion automatique** : un petit contretemps. La source réessaie toute seule.
- **En attente de la première synchro** : la connexion vient d’être établie. Attendez quelques minutes.
- **Nouvelle lecture à** 07:00 : X et LinkedIn ne lisent les données que pendant la journée. Vous n’avez rien à faire.
- **Pas encore configuré** : personne ne s’y est encore connecté. Appuyez sur **Connecter**. La synchronisation démarre dans la minute qui suit.
- **Attend votre aide** : ouvrez **Détails**. Vous y trouverez le problème et la marche à suivre.
- **Téléphone déconnecté** : votre téléphone Android ne parvient pas à joindre votre Machine. Ouvrez l’application OpenClaw sur votre téléphone.

Une source qui n’importe rien depuis plus longtemps que d’habitude affiche **En attente d’une nouvelle synchro**. Le message disparaît tout seul dès qu’une synchronisation aboutit.

Le nombre affiché sur **Connexions** ne compte que les sources qui nécessitent votre aide.

## Correctifs courants

- « Connectez-vous de nouveau à Google » (ou à Microsoft) : une seule action sur **Reconnecter** rétablit toutes les sources de ce compte, comme Gmail et Agenda.
- « nécessite une nouvelle connexion » : appuyez sur **Reconnecter**, puis connectez-vous.
- « nécessite un programme absent de cet ordinateur » : exécutez dans un terminal, sur cet ordinateur, la commande indiquée sur sa fiche. Elle précise quoi installer ou trouve un programme qui a changé d’emplacement.
- La configuration de l’accès à Microsoft est toujours en cours : la source réessaie toute seule.
- « Reconnectez Microsoft To Do » (ou une autre source) : appuyez sur **Reconnecter**, puis connectez-vous.
- « a refusé une demande », « Impossible de lire » ou « Impossible de joindre » : la source réessaie toute seule. Si le message persiste, envoyez un rapport depuis **Aide**, puis **Signaler un bug**.
- Slack ou Zoom : appuyez sur **Reconnecter**. Pour une ancienne connexion, appuyez sur **Se connecter avec Slack** ou **Se connecter avec Zoom**, puis utilisez le même compte.
- Android : ouvrez l’application OpenClaw sur le téléphone et autorisez l’accès aux notifications.

Sur votre propre ordinateur, `assistant doctor` vérifie chaque source et indique comment résoudre chaque problème.

Vous êtes toujours bloqué ? Consultez [Contacter le support](get-support.md).
