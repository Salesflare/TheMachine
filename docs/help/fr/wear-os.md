---
title: Application pour montre Wear OS
area: getting-started
summary: Ajoutez une tâche à la voix, parlez à The Machine, gérez vos tâches et enregistrez des notes de réunion depuis une montre Wear OS.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record
translated: 1d880e7630d95f5a
---
L’application Wear OS complémentaire est incluse avec [The Machine pour Android](mobile-app.md) sur Google Play (Wear OS 4 et versions ultérieures). Elle utilise la session déjà ouverte sur votre téléphone Android jumelé, sans jumelage ni connexion distincts sur la montre.

La montre ne stocke jamais l’adresse de votre Machine, ses cookies ni ses identifiants. Toutes les requêtes passent de la montre à l’application mobile par la Wearable Data Layer de Google, puis le téléphone communique avec votre Machine.

## Configuration

1. Installez The Machine sur votre téléphone Android depuis Google Play, puis connectez-vous.
2. Ouvrez Google Play sur votre montre Wear OS et installez The Machine depuis la section Applications sur votre téléphone.
3. Vos tâches arrivent automatiquement depuis votre téléphone, sans ouvrir l’application mobile. En attendant les premières tâches, la montre affiche **Mise à jour…**.
4. Facultatif : ajoutez les tuiles **Ajouter une tâche**, **Parler** et **Tâches**, ainsi que la complication **Tâches** au cadran de la montre.

## Ajouter une tâche à la voix

**Ajouter une tâche** est le premier bouton de l’écran principal de la montre et dispose de sa propre tuile. Appuyez dessus et dictez ce qu’il faut faire : la montre écoute immédiatement. Quand vous arrêtez de parler, votre Machine ajoute votre demande comme tâche, comme avec **Nouvelle tâche** dans l’application. **Ajoutée** affiche son titre. Pendant quelques minutes, **Annuler** permet de la supprimer comme si elle n’avait jamais été ajoutée. Pour saisir du texte, appuyez plutôt sur **Clavier**. La montre vous demande l’autorisation d’utiliser le micro la première fois.

Si votre téléphone n’est pas à proximité, la montre conserve la tâche et l’envoie à votre Machine lorsque votre téléphone revient.

## Parler en direct depuis votre poignet

Appuyez sur **Parler** sur l’écran principal ou sur la tuile **Parler**, ou définissez The Machine comme assistante numérique de votre montre, activée par un appui prolongé, pour lancer la fonction Parler complète dans la barre latérale. Elle parcourt **Pour vous** élément par élément, lit et modifie les brouillons, met des tâches en attente, les marque comme faites, ajoute des tâches, recherche des personnes, des projets, des réunions et des promesses, se souvient des échanges précédents et comprend les commandes « faire » et « signaler un bug ». Consultez [Parler en direct](talk-live.md#on-your-watch).

Si une autre application ouvre The Machine, Parler attend que vous appuyiez sur **Parler**.

Ouvrez une tâche sur la montre et appuyez sur **Parler** pour en discuter uniquement (jusqu’à 10 minutes ; Parler dans la barre latérale dure jusqu’à 30 minutes, avec un compte à rebours pendant la dernière minute).

L’audio passe par le micro et le haut-parleur de la montre, ou par des écouteurs Bluetooth connectés, le cas échéant. Il est transmis en continu par votre téléphone Android jumelé. Parlez pour interrompre. Le micro de la montre est activé uniquement lorsque **En direct** est affiché et que le son n’est pas coupé. L’audio n’est jamais stocké. Une activité en cours permet de continuer à utiliser Parler écran éteint. Dites au revoir pour mettre fin à l’échange.

Si la connexion à votre téléphone est interrompue quelques instants, la montre affiche **Reconnexion…** et reprend le même échange dans Parler. Si Parler est déjà ouvert sur votre ordinateur, la montre vous propose **Terminer et démarrer ici**.

L’envoi à la voix suit les mêmes règles que sur votre Machine : le brouillon complet est lu à voix haute (destinataires, Cc, Cci, objet, fichiers et texte), seul un oui sans ambiguïté déclenche l’envoi, le compte à rebours d’**Annuler** s’affiche sur l’écran de la montre et est annoncé à voix haute, et les brouillons trop longs attendent que vous utilisiez l’écran de votre téléphone ou de votre ordinateur.

## Gérer vos tâches depuis votre poignet

Ajoutez la complication **Tâches** au cadran de votre montre pour voir combien de tâches vous attendent dans **Pour vous** : le nombre affiché est le même que dans l’application. Appuyez dessus pour ouvrir l’application sur la montre. La tuile **Tâches** affiche les 3 premiers titres, et l’application sur la montre présente tous les éléments de **Pour vous**, dans le même ordre que dans l’application. Les demandes de votre Fleet et les tâches au-delà des 100 premières restent sur votre téléphone ; la liste indique combien il en reste.

Appuyez sur une tâche pour lire son titre, son résumé en une ligne et son échéance (« Échéance : demain », « Échéance : jeu. »), puis appuyez sur **Parler**, **Marquer comme fait** ou **Mettre en attente**. Il n’y a pas de bouton Envoyer direct sur la montre : l’envoi se fait uniquement après lecture et confirmation dans Parler, ou depuis votre téléphone ou votre ordinateur.

Pour économiser la batterie, la montre ne vérifie jamais les mises à jour à intervalles réguliers. Le téléphone envoie les tâches à jour lorsque votre Machine transmet une mise à jour, après une action et toutes les 15 minutes lorsqu’une montre est jumelée, même si l’application mobile est fermée. Si les tâches affichées sur la montre datent de plus longtemps, l’ouverture de l’application, de la tuile ou de la complication demande les dernières tâches à votre téléphone.

## Enregistrer des notes de réunion

Appuyez sur **Enregistrer une réunion** sur la montre ou sur la tuile **Parler**. Un rappel à l’écran vous invite à informer les personnes présentes que l’enregistrement est en cours. L’enregistrement ne commence que lorsque vous appuyez sur **Démarrer l’enregistrement**.

Pendant l’enregistrement, la montre affiche un chronomètre, un bouton **Arrêter** et un indicateur d’activité sur le cadran, pour une durée maximale de 2 heures.

L’audio est transmis à votre téléphone par séquences de 30 secondes. Votre Machine le transcrit comme pour la [saisie vocale](voice-input.md), l’associe à la réunion Agenda qui chevauche l’enregistrement (uniquement s’il n’y en a qu’une) et rédige des notes de réunion et des tâches de suivi. Si aucune réunion ne chevauche l’enregistrement, les notes sont enregistrées comme les vôtres.

Quand les notes sont prêtes, votre téléphone et votre montre affichent **Notes prêtes**, et une tâche **Notes de votre enregistrement de 14:02** (ou **Notes de** suivie du nom de la réunion) permet de les ouvrir. Toute prochaine étape dont personne d’autre ne s’est chargé vous revient.

L’audio est supprimé de la montre et du téléphone dès que votre Machine confirme avoir reçu chaque séquence. Rien n’est transmis à des tiers, en dehors du fournisseur d’IA configuré pour votre Machine.

## Si votre téléphone est hors de portée

Si votre téléphone n’est pas à proximité, la montre affiche **Téléphone non connecté**. Parler en direct nécessite le téléphone et ne démarre pas avant la reconnexion. Les actions comme **Ajouter une tâche**, **Marquer comme fait**, **Mettre en attente** et les séquences d’enregistrement de réunion restent en attente sur la montre, en privé, puis sont envoyées automatiquement dès que votre téléphone se reconnecte. Si votre Machine est inaccessible, elles restent en attente et de nouvelles tentatives sont effectuées.

Un enregistrement en attente d’envoi n’est jamais supprimé automatiquement. **Enregistrer une réunion** l’affiche avec les options **Envoyer maintenant** et **Supprimer**.

Tout ce qui est en attente est destiné à la Machine sur laquelle votre téléphone était connecté au moment de l’action. Si votre téléphone est maintenant connecté à une autre Machine, la montre supprime les éléments en attente et vous en informe, au lieu de les envoyer à cette autre Machine.
