---
title: Application Wear OS pour montre
area: getting-started
summary: Ajoutez une tâche à la voix, parlez à The Machine, gérez vos tâches prioritaires et enregistrez les notes de réunion depuis une montre Wear OS.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record
translated: 9698cdab09d470e3
---
L’application compagnon Wear OS est incluse avec [The Machine pour Android](mobile-app.md) sur Google Play (Wear OS 4 et versions ultérieures). Elle utilise la session déjà ouverte sur votre téléphone Android associé. Aucun jumelage ni aucune connexion distincte ne sont nécessaires sur la montre.

La montre ne stocke jamais l’adresse de votre Machine, vos cookies ni vos identifiants. Chaque requête passe de la montre à l’application du téléphone via la couche de données Wearable de Google, puis le téléphone communique avec votre Machine.

## Configuration

1. Installez The Machine sur votre téléphone Android depuis Google Play, puis connectez-vous.
2. Ouvrez Google Play sur votre montre Wear OS et installez The Machine depuis la section Applications sur votre téléphone.
3. Vos tâches arrivent automatiquement depuis votre téléphone, sans ouvrir l’application sur celui-ci. En attendant les premières tâches, la montre affiche **Mise à jour…**.
4. Facultatif : ajoutez la tuile **Ajouter une tâche**, la tuile **Parler**, la tuile **Tâches** et la complication **Tâches** au cadran de la montre.

## Ajouter une tâche à la voix

**Ajouter une tâche** est le premier bouton de l’écran principal de la montre et possède sa propre tuile. Appuyez dessus, dites ce qu’il faut faire et votre Machine l’ajoute comme tâche, comme avec **Nouvelle tâche** dans l’application. **Ajoutée** affiche son titre, avec la possibilité d’**Annuler** pendant quelques minutes.

Si votre téléphone n’est pas à proximité, la montre conserve la tâche et l’envoie à votre Machine lorsque votre téléphone est de nouveau disponible.

## Parler en direct depuis votre poignet

Appuyez sur **Parler** sur l’écran principal ou sur la tuile **Parler**, ou définissez The Machine comme application d’assistance numérique de votre montre (appui prolongé) pour lancer la fonction Parler complète dans la barre latérale. Elle parcourt **Pour vous** élément par élément, lit et modifie les brouillons, met des éléments en attente, marque des tâches comme faites, ajoute des tâches, recherche des personnes, des projets, des réunions et des promesses, se souvient des conversations précédentes et prend en charge les commandes « faire » et « signaler un bug ». Consultez [Parler en direct](talk-live.md#on-your-watch).

Lorsqu’une autre application ouvre The Machine, Parler attend que vous appuyiez sur **Parler**.

Ouvrez une tâche sur la montre et appuyez sur **Parler** pour parler uniquement de cette tâche (jusqu’à 10 minutes ; Parler dans la barre latérale dure jusqu’à 30 minutes, avec un décompte pendant la dernière minute).

Le son utilise le micro et le haut-parleur de la montre, ou les écouteurs Bluetooth connectés, le cas échéant, et passe par votre téléphone Android associé. Parlez pour interrompre la lecture. Le micro de la montre est activé uniquement lorsque **En direct** est affiché et que le son n’est pas coupé. Le son n’est jamais stocké. Une activité en cours permet à Parler de continuer lorsque l’écran est éteint. Dites au revoir pour y mettre fin.

Si la connexion à votre téléphone est interrompue momentanément, la montre affiche **Reconnexion…** et reprend la même conversation. Si Parler est déjà ouvert sur votre ordinateur, la montre vous propose **Terminer et démarrer ici**.

L’envoi à la voix suit les mêmes règles que votre Machine : le brouillon entier est lu à voix haute (destinataires, Cc, Cci, objet, fichiers et texte), seul un oui sans ambiguïté déclenche l’envoi, le compte à rebours de **Annuler** s’affiche sur l’écran de la montre et est annoncé à voix haute, et les brouillons trop longs attendent que vous utilisiez l’écran de votre téléphone ou de votre ordinateur.

## Gérer vos tâches depuis votre poignet

Ajoutez la complication **Tâches** au cadran de votre montre pour voir combien de tâches figurent dans **Pour vous**. Le nombre est le même que celui affiché dans l’application. Appuyez dessus pour ouvrir l’application sur la montre. La tuile **Tâches** affiche les titres des 3 tâches prioritaires.

Appuyez sur une tâche pour lire son titre, son résumé en une ligne et son échéance (« Échéance demain », « Échéance jeu. »), puis appuyez sur **Parler**, **Marquer comme fait** ou **Mettre en attente**. La montre ne propose pas de bouton Envoyer direct. L’envoi se fait uniquement après lecture et confirmation dans Parler, ou depuis votre téléphone ou votre ordinateur.

Pour économiser la batterie, la montre ne vérifie jamais les mises à jour à intervalles fixes. Le téléphone transmet les nouvelles tâches lorsque votre Machine envoie une mise à jour, après une action et toutes les 15 minutes lorsqu’une montre est associée, même si l’application du téléphone est fermée. Si les tâches datent de plus longtemps, l’ouverture de l’application sur la montre, de la tuile ou de la complication demande à votre téléphone de récupérer les nouvelles tâches.

## Enregistrer des notes de réunion

Appuyez sur **Enregistrer une réunion** sur la montre (ou sur la tuile **Parler**). Un rappel à l’écran vous invite à prévenir les personnes présentes que l’enregistrement est en cours. L’enregistrement démarre uniquement lorsque vous appuyez sur **Lancer l’enregistrement**.

Pendant l’enregistrement, la montre affiche un chronomètre en direct, un bouton **Arrêter** et un indicateur d’activité sur le cadran, jusqu’à 2 heures.

Le son est transmis à votre téléphone par clips de 30 secondes. Votre Machine le transcrit comme pour la [saisie vocale](voice-input.md), l’associe à la réunion de l’agenda qui chevauche l’enregistrement (uniquement s’il y en a exactement une) et rédige les notes de réunion ainsi que les tâches de suivi. S’il n’y a pas exactement une réunion qui chevauche l’enregistrement, les notes sont enregistrées dans vos notes personnelles.

Lorsque les notes sont prêtes, votre téléphone et votre montre affichent **Notes prêtes**. Une tâche intitulée **Notes de votre enregistrement de 14:02** (ou **Notes de** suivi du nom de la réunion) permet de les ouvrir. Une prochaine étape que personne d’autre n’a prise en charge vous revient.

Le son est supprimé de la montre et du téléphone dès que votre Machine confirme avoir reçu chaque clip. Aucune donnée n’est transmise à des tiers, hormis au fournisseur d’IA configuré pour votre Machine.

## Si votre téléphone n’est pas à proximité

Si votre téléphone n’est pas à proximité, la montre affiche **Téléphone non connecté**. Parler en direct nécessite le téléphone et ne démarre pas avant qu’il se reconnecte. Les actions comme **Ajouter une tâche**, **Marquer comme fait**, **Mettre en attente** et les clips de réunion enregistrés restent en attente, en privé, sur la montre. Ils sont envoyés automatiquement dès que votre téléphone se reconnecte. Si votre Machine est inaccessible, ils restent en attente et de nouvelles tentatives sont effectuées.

Un enregistrement en attente d’envoi n’est jamais supprimé automatiquement. **Enregistrer une réunion** l’affiche avec les options **Envoyer maintenant** et **Supprimer**.

Tout ce qui est en attente est associé à la Machine sur laquelle votre téléphone était connecté au moment de sa création. Si votre téléphone est maintenant connecté à une autre Machine, la montre supprime ces éléments et vous en informe au lieu de les envoyer à cette autre Machine.
