---
title: Une connexion a besoin d’aide
area: troubleshooting
summary: Une source affiche « Attend votre aide » ou ne transmet plus rien. Voici quoi essayer.
covers:
code: onboarding.py, dashboard.html, assistant.py
order: 1
translated: af9a2cc691f572ce
---
## Vérifier son état

Ouvrez **Connexions**. Chaque source indique son état :

- **Reconnexion automatique** : un petit incident. Elle réessaie toute seule.
- **En attente de la première synchro** : la connexion vient d’être établie. Patientez quelques minutes.
- **Reprise de la lecture à** 07:00 : X et LinkedIn ne lisent que pendant la journée. Vous n’avez rien à faire.
- **Pas encore configuré** : personne ne s’y est encore connecté ici. Sélectionnez **Connecter**. La connexion démarre dans la minute qui suit.
- **Attend votre aide** : ouvrez **Détails**. Vous y trouverez la cause du problème et la marche à suivre.
- **Bloqué par votre organisation** : les règles Microsoft de votre entreprise empêchent The Machine d’y accéder. Demandez de l’aide à votre administrateur. Consultez [Si votre organisation bloque l’accès](microsoft.md#if-your-organization-blocks-it).
- **Téléphone déconnecté** : votre téléphone Android ne parvient pas à joindre votre Machine. Ouvrez l’app The Machine sur votre téléphone, ou l’app OpenClaw si vous l’avez connectée de cette façon.

Une source qui ne transmet rien depuis plus longtemps que d’habitude affiche **En attente d’une nouvelle synchro**. Le statut disparaît tout seul dès qu’une synchro aboutit.

Le nombre affiché dans **Connexions** ne compte que les sources qui nécessitent votre aide.

## Solutions courantes

- « Reconnectez-vous à Google » (ou Microsoft) : une seule action sur **Reconnecter** rétablit toutes les sources de ce compte, comme Gmail et Agenda.
- « nécessite une nouvelle connexion » : sélectionnez **Reconnecter**, puis connectez-vous.
- « nécessite un programme qui n’est pas sur cet ordinateur » : exécutez la commande indiquée sur sa fiche dans un terminal de cet ordinateur. Elle précise quoi installer ou trouve un programme qui a été déplacé.
- Microsoft termine encore la configuration de l’accès : la connexion réessaie toute seule.
- « Reconnectez Microsoft To Do » (ou une autre source) : sélectionnez **Reconnecter**, puis connectez-vous.
- « a refusé une demande », « Impossible de lire » ou « Impossible de joindre » : la connexion réessaie toute seule. Si le message persiste, envoyez un rapport depuis **Aide**, puis **Signaler un bug**.
- Slack ou Zoom : sélectionnez **Reconnecter**. Pour une ancienne connexion, sélectionnez **Se connecter avec Slack** ou **Se connecter avec Zoom**, puis utilisez le même compte.
- Android : ouvrez l’app OpenClaw sur votre téléphone et autorisez-la à accéder aux notifications.

Sur votre propre ordinateur, `assistant doctor` vérifie chaque source et indique comment résoudre chaque problème.

Vous êtes toujours bloqué ? Consultez [Contacter le support](get-support.md).
