---
title: Application Wear OS pour montre
area: getting-started
summary: Ajoutez une tâche à la voix, parlez à The Machine, gérez vos tâches prioritaires et enregistrez des notes de réunion depuis une montre Wear OS.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record
translated: ce88186b5d682e7d
---
L’application compagnon Wear OS est incluse avec [The Machine pour Android](mobile-app.md) sur Google Play (Wear OS 4 et versions ultérieures). Elle utilise la session déjà ouverte sur votre téléphone Android associé. Aucun jumelage ni aucune connexion séparés ne sont nécessaires sur la montre.

La montre ne conserve jamais l’adresse de votre Machine, vos cookies ni vos identifiants. Chaque requête passe de la montre à l’application du téléphone par le biais de la couche de données Wearable de Google, puis le téléphone communique avec votre Machine.

## Configuration

1. Installez The Machine sur votre téléphone Android depuis Google Play, puis connectez-vous.
2. Ouvrez Google Play sur votre montre Wear OS et installez The Machine depuis la section Applications sur votre téléphone.
3. Vos tâches arrivent automatiquement depuis votre téléphone, sans avoir à ouvrir l’application. En attendant les premières, la montre affiche **Mise à jour…**.
4. Facultatif : ajoutez la tuile **Ajouter une tâche**, la tuile **Parler**, la tuile **Tâches** et la complication **Tâches** au cadran de votre montre.

## Ajouter une tâche à la voix

**Ajouter une tâche** est le premier bouton de l’écran principal de la montre. Une tuile lui est également dédiée. Appuyez dessus, dites ce qu’il faut faire et votre Machine l’ajoute comme tâche, comme avec **Nouvelle tâche** dans l’application. **Ajoutée** affiche son titre, avec l’option **Annuler** pendant quelques minutes.

Si votre téléphone n’est pas à proximité, la montre conserve la tâche. Elle est envoyée à votre Machine dès que votre téléphone est de nouveau disponible.

## Parler en direct depuis votre poignet

Appuyez sur **Parler** sur l’écran principal ou sur la tuile **Parler**, ou définissez The Machine comme application d’assistance de votre montre en appuyant de manière prolongée sur le bouton numérique, pour lancer la session Parler complète de la barre latérale. Elle parcourt **Pour vous** une tâche à la fois, lit et modifie les brouillons, met des éléments en attente, marque des tâches comme faites, ajoute des tâches, recherche des personnes, des projets, des réunions et des promesses, se souvient des conversations précédentes et prend en charge les commandes « faire » et « signaler un bug ». Consultez [Parler en direct](talk-live.md#on-your-watch).

Quand une autre application ouvre The Machine, Parler attend que vous appuyiez sur **Parler**.

Ouvrez une tâche sur la montre et appuyez sur **Parler** pour discuter uniquement de cette tâche (jusqu’à 10 minutes ; Parler dans la barre latérale dure jusqu’à 30 minutes et affiche un compte à rebours pendant la dernière minute).

Le son passe par le micro et le haut-parleur de la montre, ou par les écouteurs Bluetooth connectés, le cas échéant, en transitant par votre téléphone Android associé. Vous pouvez interrompre la conversation en parlant. Le micro de la montre est activé uniquement lorsque **En direct** est actif et que le son n’est pas coupé. L’audio n’est jamais conservé. Une activité en cours permet de poursuivre Parler écran éteint. Dites au revoir pour mettre fin à la conversation.

Si la connexion à votre téléphone est momentanément interrompue, la montre affiche **Reconnexion…** et reprend la même conversation. Si Parler est déjà ouvert sur votre ordinateur, la montre propose **Terminer et démarrer ici**.

L’envoi à la voix suit les mêmes règles que votre Machine : le brouillon complet est lu à voix haute (destinataires, Cc, Cci, objet, fichiers et texte), seul un oui clair déclenche l’envoi, le compte à rebours **Annuler** s’affiche sur l’écran de la montre et est annoncé à voix haute, et les brouillons trop longs attendent que vous utilisiez l’écran de votre téléphone ou de votre ordinateur.

## Gérer vos tâches depuis votre poignet

Ajoutez la complication **Tâches** au cadran de votre montre pour voir combien de tâches vous attendent dans **Pour vous**. Le nombre affiché est le même que dans l’application. Appuyez dessus pour ouvrir l’application sur la montre. La tuile **Tâches** affiche les titres des 3 tâches prioritaires.

Appuyez sur une tâche pour lire son titre, son résumé en une ligne et son échéance (« Échéance demain », « Échéance jeu. »), puis appuyez sur **Parler**, **Marquer comme fait** ou **Mettre en attente**. Il n’y a pas de bouton Envoyer directement sur la montre. L’envoi se fait uniquement après lecture et confirmation dans Parler, ou depuis votre téléphone ou votre ordinateur.

Pour économiser la batterie, la montre ne vérifie jamais les mises à jour à intervalles réguliers. Le téléphone envoie les nouvelles tâches quand votre Machine transmet une mise à jour, après une action et toutes les 15 minutes lorsqu’une montre est associée, même si l’application du téléphone est fermée. Si vous ouvrez l’application, la tuile ou la complication alors que les tâches datent de plus longtemps, la montre demande à votre téléphone de récupérer les plus récentes.

## Enregistrer des notes de réunion

Appuyez sur **Enregistrer une réunion** sur la montre (ou sur la tuile **Parler**). Un rappel s’affiche pour vous inviter à prévenir les personnes présentes que l’enregistrement est activé. L’enregistrement commence uniquement lorsque vous appuyez sur **Lancer l’enregistrement**.

Pendant l’enregistrement, la montre affiche un chronomètre en direct, un bouton **Arrêter** et un indicateur d’activité sur le cadran, pendant 2 heures maximum.

L’audio est transmis à votre téléphone par séquences de 30 secondes. Votre Machine le transcrit comme pour la [saisie vocale](voice-input.md), l’associe à la réunion de l’agenda qui chevauche l’enregistrement (uniquement s’il n’y en a qu’une) et rédige des notes de réunion ainsi que des tâches de suivi. Si aucune réunion ne chevauche l’enregistrement, les notes sont enregistrées comme notes personnelles.

L’audio est supprimé de la montre et du téléphone dès que votre Machine confirme la réception de chaque séquence. Rien n’est transmis à des tiers en dehors du fournisseur d’IA configuré pour votre Machine.

## Si votre téléphone n’est pas à proximité

Si votre téléphone n’est pas à proximité, la montre affiche **Téléphone non connecté**. **Parler** en direct nécessite le téléphone et ne démarre pas tant que la connexion n’est pas rétablie. Les actions comme **Ajouter une tâche**, **Marquer comme fait**, **Mettre en attente** et les séquences enregistrées de réunion restent en attente sur la montre, en privé, et sont envoyées automatiquement dès que votre téléphone se reconnecte. Si votre Machine est inaccessible, elles restent en attente et une nouvelle tentative est effectuée.

Un enregistrement en attente d’envoi n’est jamais supprimé automatiquement. **Enregistrer une réunion** l’affiche avec les options **Envoyer maintenant** et **Supprimer**.

Tout ce qui est en attente est destiné à la Machine sur laquelle vous étiez connecté avec votre téléphone au moment de sa création. Si votre téléphone est maintenant connecté à une autre Machine, la montre supprime l’élément et vous l’indique au lieu de l’envoyer à cette autre Machine.
