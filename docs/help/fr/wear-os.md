---
title: Application pour montre Wear OS
area: getting-started
summary: Ajoutez une tâche à la voix, parlez à The Machine, gérez vos tâches et enregistrez les notes de réunion depuis une montre Wear OS.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record
translated: 0ded254bdf414e00
---
L’application compagnon Wear OS est incluse avec [The Machine pour Android](mobile-app.md) sur Google Play (Wear OS 4 ou version ultérieure). Elle utilise la session déjà ouverte sur votre téléphone Android associé, sans association ni connexion distincte sur la montre.

La montre ne conserve jamais l’adresse de votre Machine, vos cookies ni vos identifiants. Chaque demande passe de la montre à l’application sur votre téléphone via Wearable Data Layer de Google, puis le téléphone communique avec votre Machine.

## Configuration

1. Installez The Machine sur votre téléphone Android depuis Google Play, puis connectez-vous.
2. Ouvrez Google Play sur votre montre Wear OS et installez The Machine depuis la section Applications sur votre téléphone.
3. Vos tâches arrivent automatiquement depuis votre téléphone, sans avoir à ouvrir l’application. En attendant les premières tâches, la montre affiche **Mise à jour…**.
4. Facultatif : ajoutez les tuiles **Ajouter une tâche**, **Parler** et **Tâches**, ainsi que la complication **Tâches** au cadran.

## Ajouter une tâche à la voix

**Ajouter une tâche** est le premier bouton de l’écran d’accueil de la montre et dispose de sa propre tuile. Appuyez dessus et dites ce qu’il faut faire : la montre vous écoute immédiatement. Quand vous avez fini de parler, votre Machine ajoute une tâche, comme avec **Nouvelle tâche** dans l’application. **Ajoutée** affiche son titre, avec l’option **Annuler** pendant quelques minutes. Pour saisir le texte, appuyez sur **Clavier**. La montre vous demande l’autorisation d’utiliser le micro la première fois.

Si votre téléphone n’est pas à proximité, la montre conserve la tâche et l’envoie à votre Machine dès que votre téléphone est de nouveau à portée.

## Parler en direct depuis votre poignet

Appuyez sur **Parler** sur l’écran d’accueil ou sur la tuile **Parler**, ou définissez The Machine comme application d’assistant numérique de la montre, à lancer par un appui prolongé, pour ouvrir Talk dans la barre latérale. Elle parcourt **Pour vous** élément par élément, lit et modifie les brouillons, met des tâches en attente, les marque comme faites, en ajoute, recherche des personnes, des projets, des réunions et des promesses, se souvient des conversations précédentes et prend en charge les commandes « faire » et « signaler un bug ». Consultez l’article [Parler en direct](talk-live.md#on-your-watch).

Si une autre application ouvre The Machine, Talk attend que vous appuyiez sur **Parler**.

Ouvrez une tâche sur la montre et appuyez sur **Parler** pour parler uniquement de cette tâche (jusqu’à 10 minutes ; Talk dans la barre latérale dure jusqu’à 30 minutes, avec un compte à rebours pendant la dernière minute).

Le son passe par le micro et le haut-parleur de la montre, ou par des écouteurs Bluetooth connectés, le cas échéant, et transite par votre téléphone Android associé. Parlez pour interrompre. Le micro de la montre n’est activé que lorsque **En direct** est actif et que le son n’est pas coupé. L’audio n’est jamais enregistré. Une activité en cours permet à Talk de continuer même lorsque l’écran est éteint. Dites au revoir pour mettre fin à la conversation.

Si la connexion avec votre téléphone est interrompue momentanément, la montre affiche **Reconnexion…** et reprend la même conversation Talk. Si Talk est déjà ouvert sur votre ordinateur, la montre vous propose **Terminer et démarrer ici**.

L’envoi à la voix suit les mêmes règles que sur votre Machine : le brouillon entier est lu à voix haute (destinataires, Cc, Cci, objet, fichiers et texte), seul un oui sans ambiguïté déclenche l’envoi, le compte à rebours de **Annuler** s’affiche sur l’écran de la montre et est annoncé à voix haute, et les brouillons trop longs attendent que vous utilisiez l’écran de votre téléphone ou de votre ordinateur.

## Gérer vos tâches depuis votre poignet

Ajoutez la complication **Tâches** au cadran pour voir combien de tâches vous attendent dans **Pour vous** : l’application affiche le même nombre dans **Pour vous**. Appuyez dessus pour ouvrir l’application sur la montre. La tuile **Tâches** affiche les 3 premiers titres, et l’application de la montre liste tout le contenu de **Pour vous** dans le même ordre que l’application. Les demandes de votre Fleet et les tâches au-delà des 100 premières restent sur votre téléphone. La liste indique leur nombre.

Appuyez sur une tâche pour afficher son titre, son résumé sur une ligne et son échéance (« Pour demain », « Pour jeu. »), puis appuyez sur **Parler**, **Marquer comme fait** ou **Mettre en attente**. Il n’y a pas de bouton Envoyer directement sur la montre : l’envoi se fait uniquement après lecture et confirmation dans Talk, ou depuis votre téléphone ou votre ordinateur.

Pour économiser la batterie, la montre ne vérifie jamais les mises à jour à intervalles réguliers. Le téléphone envoie les tâches à jour lorsque votre Machine transmet une mise à jour, après une action et toutes les 15 minutes lorsqu’une montre est associée, même si l’application du téléphone est fermée. Si les tâches affichées datent de plus longtemps, ouvrir l’application, la tuile ou la complication sur la montre demande à votre téléphone de les actualiser.

## Enregistrer les notes d’une réunion

Appuyez sur **Enregistrer une réunion** sur la montre ou sur la tuile **Parler**. Un rappel s’affiche : prévenez les personnes présentes que l’enregistrement est en cours. L’enregistrement ne démarre que lorsque vous appuyez sur **Lancer l’enregistrement**.

Pendant l’enregistrement, la montre affiche un chronomètre, un bouton **Arrêter** et un indicateur d’activité sur le cadran. L’enregistrement peut durer jusqu’à 2 heures.

L’audio est transmis à votre téléphone par séquences de 30 secondes. Votre Machine le transcrit comme pour la [saisie vocale](voice-input.md), l’associe à la réunion de l’agenda qui coïncide avec l’enregistrement (uniquement si une seule réunion correspond), puis rédige les notes de réunion et les tâches de suivi. Si aucune réunion ne correspond, les notes sont enregistrées comme notes personnelles.

Lorsque les notes sont prêtes, votre téléphone et votre montre affichent **Notes prêtes**, et une tâche **Notes de votre enregistrement de 14:02** (ou **Notes de** suivi du nom de la réunion) permet de les ouvrir. Toute prochaine étape que personne d’autre n’a prise en charge vous est attribuée.

L’audio est supprimé de la montre et du téléphone dès que votre Machine confirme avoir reçu chaque séquence. Aucune donnée n’est envoyée à des tiers en dehors du fournisseur d’IA configuré sur votre Machine.

## Si votre téléphone n’est pas à proximité

Si votre téléphone n’est pas à proximité, la montre affiche **Téléphone non connecté**. **Parler** en direct nécessite le téléphone et ne démarre pas tant qu’il n’est pas reconnecté. Les actions comme **Ajouter une tâche**, **Marquer comme fait**, **Mettre en attente** et les séquences de réunion enregistrées restent en attente, en privé, sur la montre. Elles sont envoyées automatiquement dès que votre téléphone se reconnecte. Si votre Machine est inaccessible, elles restent en attente et de nouvelles tentatives sont effectuées.

Un enregistrement en attente d’envoi n’est jamais supprimé automatiquement. **Enregistrer une réunion** l’affiche avec les options **Envoyer maintenant** et **Supprimer**.

Tout ce qui est en attente est associé à la Machine sur laquelle votre téléphone était connecté au moment de sa création. Si votre téléphone est maintenant connecté à une autre Machine, la montre supprime ces éléments et vous l’indique au lieu de les envoyer à cette autre Machine.
