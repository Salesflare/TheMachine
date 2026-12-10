---
title: Application pour montre Wear OS
area: getting-started
summary: Ajoutez une tâche à la voix, parlez à The Machine, gérez vos tâches et enregistrez des notes de réunion depuis une montre Wear OS.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record
translated: c64e342e47a0ec33
---
L’application compagnon Wear OS est incluse avec [The Machine pour Android](mobile-app.md) sur Google Play (Wear OS 4 et versions ultérieures). Elle utilise la session déjà ouverte sur votre téléphone Android associé. Aucun appairage ni identifiant distinct n’est nécessaire sur la montre.

La montre ne stocke ni l’adresse de votre Machine, ni les cookies, ni les identifiants. Chaque requête passe de la montre à l’application du téléphone par le biais de la couche de données Wearable de Google, puis le téléphone communique avec votre Machine.

## Configuration

1. Installez The Machine sur votre téléphone Android depuis Google Play, puis connectez-vous.
2. Ouvrez Google Play sur votre montre Wear OS et installez The Machine depuis la section « Applications sur votre téléphone ».
3. Vos tâches arrivent automatiquement depuis votre téléphone, sans avoir à ouvrir l’application mobile. En attendant les premières tâches, la montre affiche **Mise à jour…**.
4. Facultatif : ajoutez la tuile **Ajouter une tâche**, la tuile **Parler**, la tuile **Tâches** et la complication **Tâches** au cadran de votre montre.

## Ajouter une tâche à la voix

**Ajouter une tâche** est le premier bouton de l’écran principal de la montre et dispose de sa propre tuile. Appuyez dessus et dites ce qu’il faut faire : la montre vous écoute immédiatement. Quand vous avez fini de parler, votre Machine ajoute le contenu comme tâche, comme avec **Nouvelle tâche** dans l’application. **Ajoutée** affiche son titre. Pendant quelques minutes, **Annuler** permet de la supprimer comme si elle n’avait jamais été ajoutée. Pour saisir du texte, appuyez sur **Clavier**. La première fois, la montre vous demande l’autorisation d’utiliser le micro.

Si votre téléphone n’est pas à proximité, la tâche reste sur la montre et est envoyée à votre Machine quand votre téléphone revient.

## Parler en direct depuis votre poignet

Touchez **Parler** sur l’écran principal ou la tuile **Parler**, ou définissez The Machine comme application d’assistant numérique de votre montre, accessible par un appui long, pour lancer la conversation complète dans la barre latérale. Elle parcourt **Pour vous** élément par élément, lit et modifie les brouillons, met des tâches en attente, les marque comme faites, en ajoute, recherche des personnes, des projets, des réunions et des promesses, se souvient des conversations précédentes et comprend les commandes « faire » et « signaler un bug ». Consultez [Parler en direct](talk-live.md#on-your-watch).

Quand une autre application ouvre The Machine, la conversation attend que vous appuyiez sur **Parler**.

Ouvrez une tâche sur la montre et appuyez sur **Parler** pour discuter uniquement de cette tâche (jusqu’à 10 minutes ; une conversation dans la barre latérale dure jusqu’à 30 minutes et affiche un compte à rebours dans sa dernière minute).

Le son passe par le micro et le haut-parleur de la montre, ou par des écouteurs Bluetooth connectés, le cas échéant, via votre téléphone Android associé. Vous pouvez interrompre la conversation en parlant. Le micro de la montre est activé uniquement quand **En direct** est affiché et que le son n’est pas coupé. L’audio n’est jamais stocké. Une activité en cours permet de poursuivre la conversation même écran éteint. Dites au revoir pour y mettre fin.

Si la connexion à votre téléphone est brièvement interrompue, la montre affiche **Reconnexion…** et reprend la même conversation. Si la conversation est déjà ouverte sur votre ordinateur, la montre propose **Y mettre fin et démarrer ici**.

L’envoi à la voix suit les mêmes règles que sur votre Machine : le brouillon entier est lu à voix haute (destinataires, Cc, Cci, objet, fichiers et texte), seul un oui sans ambiguïté déclenche l’envoi, le compte à rebours d’**Annuler** s’affiche sur l’écran de la montre et est annoncé à voix haute, et les brouillons trop longs attendent que vous utilisiez l’écran de votre téléphone ou de votre ordinateur.

La montre n’affiche pas les brouillons et ne les marque pas comme lus. Vous pouvez les lire vous-même sur votre téléphone ou votre ordinateur.

## Gérer vos tâches depuis votre poignet

Ajoutez la complication **Tâches** au cadran de votre montre pour voir combien de tâches vous attendent dans **Pour vous** : le même nombre s’affiche dans la section **Pour vous** de l’application. Touchez-le pour ouvrir l’application sur la montre. La tuile **Tâches** affiche les titres des 3 premières tâches, et l’application sur la montre répertorie tous les éléments de **Pour vous** dans le même ordre que l’application. Les demandes de votre Fleet et les tâches au-delà des 100 premières restent sur votre téléphone. La liste indique combien il y en a.

Touchez une tâche pour afficher son titre, son résumé d’une ligne et son échéance (« Échéance demain », « Échéance jeu. »), puis touchez **Parler**, **Marquer comme fait** ou **Mettre en attente**. La montre n’a pas de bouton Envoyer direct : l’envoi se fait uniquement après lecture et confirmation dans Parler, ou depuis votre téléphone ou votre ordinateur.

Pour économiser la batterie, la montre ne vérifie jamais les mises à jour à intervalles réguliers. Votre téléphone lui envoie les nouvelles tâches lorsque votre Machine transmet une mise à jour, après une action et toutes les 15 minutes lorsqu’une montre est associée, même si l’application mobile est fermée. Si vous ouvrez l’application sur la montre, la tuile ou la complication alors que les tâches datent de plus longtemps, votre téléphone récupère les nouvelles tâches.

## Enregistrer des notes de réunion

Touchez **Enregistrer une réunion** sur la montre ou dans la tuile **Parler**. Un rappel à l’écran vous invite à prévenir les personnes présentes que l’enregistrement est en cours. L’enregistrement ne démarre que lorsque vous appuyez sur **Démarrer l’enregistrement**.

Pendant l’enregistrement, la montre affiche un chronomètre, les boutons **Mettre en pause** et **Arrêter**, ainsi qu’un indicateur d’activité sur le cadran. L’enregistrement peut durer jusqu’à 2 heures. **Mettre en pause** désactive le micro et arrête le chronomètre. **Reprendre** continue le même enregistrement.

L’audio est transmis à votre téléphone par séquences de 30 secondes. Votre Machine le transcrit comme pour la [saisie vocale](voice-input.md), l’associe à la réunion de l’agenda qui chevauche l’enregistrement (uniquement si une seule réunion correspond), puis rédige les notes de réunion et les tâches de suivi. Si aucune réunion ne chevauche l’enregistrement, les notes sont enregistrées comme notes personnelles.

Quand les notes sont prêtes, votre téléphone et votre montre affichent **Notes prêtes**. Une tâche intitulée **Notes de votre enregistrement de 14:02** (ou **Notes de** suivi du nom de la réunion) permet de les ouvrir. Toute prochaine étape que personne d’autre n’a prise en charge vous est attribuée.

L’audio est supprimé de la montre et du téléphone dès que votre Machine confirme la réception de chaque séquence. Rien n’est transmis à des tiers, à l’exception du fournisseur d’IA configuré pour votre Machine.

## Si votre téléphone n’est pas à proximité

Si votre téléphone n’est pas à proximité, la montre affiche **Téléphone non connecté**. La conversation **Parler** nécessite le téléphone et ne démarre pas tant qu’il n’est pas reconnecté. Les actions comme **Ajouter une tâche**, **Marquer comme fait**, **Mettre en attente** et les séquences de réunion enregistrées restent en attente sur la montre, où elles sont gardées en privé. Elles sont envoyées automatiquement dès que votre téléphone se reconnecte. Si votre Machine est inaccessible, elles restent en attente et un nouvel essai est effectué.

Un enregistrement en attente d’envoi n’est jamais supprimé automatiquement. **Enregistrer une réunion** l’affiche avec les options **Envoyer maintenant** et **Supprimer**.

Tout ce qui est en attente est associé à la Machine sur laquelle vous étiez connecté avec votre téléphone au moment de la création. Si votre téléphone est maintenant connecté à une autre Machine, la montre supprime les éléments en attente et vous en informe au lieu de les envoyer à cette autre Machine.
