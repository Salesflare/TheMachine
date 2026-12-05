---
title: Une connexion nécessite votre aide
area: troubleshooting
summary: Une source affiche « Attend votre aide » ou cesse de recevoir des données. Voici quoi essayer.
covers:
code: onboarding.py, dashboard.html, assistant.py
order: 1
translated: beb27938b59d4bf1
---
## Vérifier son état

Ouvrez **Connexions**. Chaque source indique son état :

- **Reconnexion automatique** : un petit problème passager. Elle réessaie toute seule.
- **En attente de la première synchro** : la source vient d’être connectée. Patientez quelques minutes.
- **Reprend la lecture à** 07:00 : X et LinkedIn ne lisent les données que pendant la journée. Rien à faire.
- **Pas encore configuré** : personne ne s’y est encore connecté. Appuyez sur **Connecter**. La connexion démarre dans la minute.
- **Attend votre aide** : ouvrez **Détails**. Le message indique ce qui s’est passé et quoi faire.
- **Téléphone déconnecté** : votre téléphone Android ne parvient pas à joindre votre Machine. Ouvrez l’app OpenClaw dessus.

Une source qui ne reçoit aucune donnée pendant plus longtemps que d’habitude affiche **En attente d’une nouvelle synchro**. Le message disparaît tout seul dès qu’une synchro aboutit.

Le nombre affiché dans **Connexions** compte uniquement les sources qui nécessitent votre aide.

## Solutions courantes

- « Se reconnecter à Google (ou Microsoft) » : **Reconnecter** rétablit toutes les sources de ce compte, comme Gmail et Agenda.
- « nécessite une nouvelle connexion » : appuyez sur **Reconnecter**, puis connectez-vous.
- « nécessite un programme qui n’est pas sur cet ordinateur » : lancez la commande indiquée sur sa fiche dans un terminal sur cet ordinateur. Elle précise quoi installer ou détecte un programme qui a été déplacé.
- Microsoft configure encore l’accès : une nouvelle tentative se fait automatiquement.
- « Reconnecter Microsoft To Do (ou une autre source) » : appuyez sur **Reconnecter**, puis connectez-vous.
- « a refusé une demande », « Impossible de lire » ou « Impossible de joindre » : une nouvelle tentative se fait automatiquement. Si le message persiste, envoyez un rapport depuis **Un problème ?**.
- Slack : appuyez sur **Reconnecter**. Vous vous êtes connecté avec une clé Maton ? Vérifiez la clé et la connexion Slack dans Maton.
- Android : ouvrez l’app OpenClaw sur le téléphone et autorisez l’accès aux notifications.

Sur votre ordinateur, `assistant doctor` vérifie chaque source et indique comment résoudre chaque problème.

Vous êtes toujours bloqué ? Consultez [Contacter le support](get-support.md).
