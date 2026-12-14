---
title: Une connexion a besoin d’aide
area: troubleshooting
summary: Une source affiche **Attend votre aide** ou ne récupère plus rien. Voici quoi essayer.
covers:
code: onboarding.py, dashboard.html, assistant.py
order: 1
translated: c5792be7ad320c1c
---
## Vérifier son état

Ouvrez **Connexions**. Chaque source indique son état :

- **Reconnexion automatique** : un petit incident temporaire. La source réessaie toute seule.
- **En attente de la première synchro** : la connexion vient d’être établie. Patientez quelques minutes.
- **Prochaine lecture à** 07:00 : X et LinkedIn ne récupèrent les données que pendant la journée. Rien à faire.
- **Pas encore configuré** : personne ne s’y est encore connecté ici. Appuyez sur **Connecter**. La synchro démarre dans la minute.
- **Attend votre aide** : ouvrez **Détails**. Vous y trouverez la cause du problème et la marche à suivre.
- **Téléphone déconnecté** : votre téléphone Android ne parvient pas à joindre votre Machine. Ouvrez l’app OpenClaw sur votre téléphone.

Une source qui ne récupère rien depuis plus longtemps que d’habitude affiche **En attente d’une nouvelle synchro**. Le message disparaît tout seul dès qu’une synchro aboutit.

Le nombre affiché sur **Connexions** compte uniquement les sources qui ont besoin de votre aide.

## Problèmes courants

- « Reconnectez-vous à Google » (ou à Microsoft) : un seul **Reconnecter** rétablit toutes les sources de ce compte, comme Gmail et Agenda.
- « Vous devez vous reconnecter » : appuyez sur **Reconnecter**, puis connectez-vous.
- « un programme qui n’est pas installé sur cet ordinateur » : exécutez la commande indiquée sur sa fiche dans un terminal de cet ordinateur. Elle vous indique quoi installer ou repère un programme qui a changé d’emplacement.
- Microsoft configure encore l’accès : la tentative recommence toute seule.
- « Reconnectez Microsoft To Do » (ou une autre source) : appuyez sur **Reconnecter**, puis connectez-vous.
- « a refusé une demande », « Impossible de lire » ou « Impossible de joindre » : la tentative recommence toute seule. Si le message persiste, envoyez un rapport via **Un problème ?**.
- Slack ou Zoom : appuyez sur **Reconnecter**. Pour une ancienne connexion, appuyez sur **Se connecter avec Slack** ou **Se connecter avec Zoom** et utilisez le même compte.
- Android : ouvrez l’app OpenClaw sur votre téléphone et autorisez l’accès aux notifications.

Sur votre ordinateur, `assistant doctor` vérifie chaque source et indique comment résoudre chaque problème.

Vous êtes toujours bloqué ? Consultez [Contacter le support](get-support.md).
