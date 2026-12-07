---
title: Application The Machine pour montre Wear OS
area: getting-started
summary: Parlez à The Machine, gérez vos tâches prioritaires et prenez des notes de réunion depuis une montre Wear OS.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record
translated: b9344e7aafa97fc2
---
L’application compagnon Wear OS est incluse avec [The Machine pour Android](mobile-app.md) sur Google Play (Wear OS 4 ou version ultérieure). Elle utilise la session déjà ouverte sur votre téléphone Android associé. Aucun jumelage ni identifiant distinct n’est nécessaire sur la montre.

La montre ne conserve ni l’adresse de votre Machine, ni cookies ni identifiants. Chaque requête passe de la montre à l’application sur le téléphone via la couche de données Wearable de Google, puis le téléphone communique avec votre Machine.

## Configuration

1. Installez The Machine sur votre téléphone Android depuis Google Play, puis connectez-vous.
2. Ouvrez Google Play sur votre montre Wear OS et installez The Machine depuis la section Applications sur votre téléphone.
3. Ouvrez The Machine une fois sur la montre. Vos tâches arrivent automatiquement depuis votre téléphone.
4. Facultatif : ajoutez la tuile **Parler**, la tuile **Tâches** et la complication **Tâches** au cadran.

## Parler en direct depuis votre poignet

Touchez **Parler** sur l’écran principal ou sur la tuile **Parler**, ou définissez The Machine comme application d’assistante numérique de la montre activée par un appui prolongé, pour lancer la conversation complète dans la barre latérale. Elle parcourt **Pour vous** élément par élément, lit et modifie les brouillons, met des éléments en attente, les marque comme faits, ajoute des tâches, recherche des personnes, des projets, des réunions et des promesses, se souvient des conversations précédentes et comprend les commandes « faire » et « signaler un bug ». Consultez l’article [Parler en direct](talk-live.md#on-your-watch).

Lorsqu’une autre application ouvre The Machine, la conversation attend que vous touchiez **Parler**.

Ouvrez une tâche sur la montre et touchez **Parler** pour en discuter uniquement (jusqu’à 10 minutes ; la conversation dans la barre latérale dure jusqu’à 30 minutes, avec un compte à rebours pendant la dernière minute).

Le son passe par le micro et le haut-parleur de la montre ou, si vous en avez, par des écouteurs Bluetooth connectés. Il transite par votre téléphone Android associé. Vous pouvez parler par-dessus pour interrompre. Le micro de la montre est activé uniquement lorsque **En direct** est activé et que le son n’est pas coupé. L’audio n’est jamais enregistré. Une activité en cours permet à la conversation de continuer écran éteint. Dites au revoir pour y mettre fin.

L’envoi vocal suit les mêmes règles que sur votre Machine : le brouillon complet est lu à voix haute (destinataires, Cc, Cci, objet, fichiers et texte), seul un oui sans équivoque déclenche l’envoi, **Annuler** affiche un compte à rebours sur l’écran de la montre et à voix haute, et les brouillons trop longs attendent que vous utilisiez l’écran de votre téléphone ou de votre ordinateur.

## Gérer vos tâches depuis votre poignet

Ajoutez la complication **Tâches** au cadran pour voir combien de tâches vous attendent dans **Pour vous**. La tuile **Tâches** affiche les 3 premières tâches.

Touchez une tâche pour lire son titre, son résumé sur une ligne et son échéance (« Échéance demain », « Échéance jeu. »), puis touchez **Parler**, **Marquer comme fait** ou **Mettre en attente**. La montre ne propose pas de bouton Envoyer direct. L’envoi se fait uniquement après lecture et confirmation dans Parler, ou depuis votre téléphone ou votre ordinateur.

Pour économiser la batterie, la montre ne vérifie jamais les mises à jour à intervalles réguliers. Le téléphone envoie les tâches actualisées à la montre à l’arrivée de notifications, après une action et au maximum toutes les 15 minutes lorsqu’une montre est associée.

## Enregistrer des notes de réunion

Touchez **Enregistrer une réunion** sur la montre ou sur la tuile **Parler**. Un rappel à l’écran vous invite à informer les personnes présentes que l’enregistrement est activé. L’enregistrement ne démarre que lorsque vous touchez **Démarrer l’enregistrement**.

Pendant l’enregistrement, la montre affiche un chronomètre, un bouton **Arrêter** et un indicateur d’activité sur le cadran. L’enregistrement peut durer jusqu’à 2 heures.

L’audio est transmis à votre téléphone par séquences de 30 secondes. Votre Machine le transcrit comme pour la [saisie vocale](voice-input.md), l’associe à la réunion de l’agenda qui chevauche l’enregistrement (uniquement s’il n’y en a qu’une), puis rédige des notes de réunion et des tâches de suivi. Si aucune réunion ne chevauche l’enregistrement, les notes sont enregistrées comme les vôtres.

L’audio est supprimé de la montre et du téléphone dès que votre Machine confirme avoir reçu chaque séquence. Aucune donnée n’est envoyée à des tiers, en dehors du fournisseur d’IA configuré dans votre Machine.

## Si votre téléphone n’est pas à proximité

Si votre téléphone n’est pas à proximité, la montre affiche **Téléphone non connecté**. La conversation **Parler** en direct nécessite le téléphone et ne démarre pas tant qu’il n’est pas reconnecté. Les actions comme **Marquer comme fait**, **Mettre en attente** et les séquences audio des réunions enregistrées restent dans la file d’attente privée de la montre et sont envoyées automatiquement dès que votre téléphone se reconnecte. Si votre Machine est inaccessible, elles restent dans la file d’attente et une nouvelle tentative est lancée.

Un enregistrement en attente d’envoi n’est jamais supprimé automatiquement. La section **Enregistrer une réunion** l’affiche avec les options **Envoyer maintenant** et **Supprimer**.

Tous les éléments en attente sont associés à la Machine sur laquelle votre téléphone était connecté au moment où vous les avez créés. Si votre téléphone est maintenant connecté à une autre Machine, la montre les supprime et vous en informe au lieu de les envoyer à cette autre Machine.
