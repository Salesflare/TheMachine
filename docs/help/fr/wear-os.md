---
title: Application Wear OS pour montre
area: getting-started
summary: Ajoutez une tâche à la voix, obtenez des réponses instantanées, parlez à The Machine, gérez vos tâches et enregistrez des notes de réunion depuis une montre Wear OS.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record
translated: 7228394e3f878ea0
---
L’application compagnon Wear OS est incluse avec [The Machine pour Android](mobile-app.md) sur Google Play (Wear OS 4 et versions ultérieures). Elle utilise la session déjà ouverte sur votre téléphone Android associé. Aucun jumelage ni connexion distincte n’est nécessaire sur la montre.

La montre ne stocke jamais l’adresse de votre Machine, ses cookies ni ses identifiants. Chaque requête passe de la montre à l’application du téléphone par le biais de la couche de données Wearable de Google, puis le téléphone communique avec votre Machine.

## Configuration

1. Installez The Machine sur votre téléphone Android depuis Google Play et connectez-vous.
2. Ouvrez Google Play sur votre montre Wear OS et installez The Machine depuis la section Applications sur votre téléphone.
3. Vos tâches arrivent automatiquement depuis votre téléphone, sans avoir à ouvrir l’application du téléphone. En attendant leur arrivée, la montre affiche **Mise à jour…**.
4. Facultatif : ajoutez les tuiles **Ajouter une tâche**, **Parler** et **Tâches**, ainsi que la complication **Tâches** au cadran.

## Ajouter une tâche à la voix

**Ajouter une tâche** est le premier bouton de l’écran principal de la montre et possède sa propre tuile. Appuyez dessus et dites ce que vous devez faire. La montre vous écoute tout de suite et, quand vous arrêtez de parler, votre Machine l’ajoute comme tâche, comme le fait l’option **Nouvelle tâche** dans l’application. **Ajoutée** affiche son titre. Pendant quelques minutes, **Annuler** la supprime comme si elle n’avait jamais été ajoutée. Pour saisir du texte, appuyez plutôt sur **Clavier**. La montre vous demande l’autorisation d’utiliser le micro la première fois.

Si votre téléphone n’est pas à proximité, la montre garde la tâche et l’envoie à votre Machine lorsque votre téléphone revient.

## Réponses instantanées

Définissez The Machine comme application d’assistance numérique à l’appui prolongé sur votre montre. Maintenez le bouton enfoncé et posez votre question. La montre répond à quelques questions courantes en une seconde environ, à partir des tâches et réunions déjà présentes sur la montre, sans appel à l’IA :

- « Qu’y a-t-il sur ma liste ? » : le nombre de tâches dans **Pour vous**, puis les trois premières.
- « Quelle est la prochaine tâche ? » : la première tâche de **Pour vous**.
- « Y a-t-il quelque chose d’urgent ? » : les tâches à échéance aujourd’hui ou en retard.
- « Quelle est ma prochaine réunion ? » : la prochaine réunion dans les 24 heures, et son heure.
- « Ajoute … à ma liste » ou « Rappelle-moi de … » : ajoute une tâche, comme le fait **Ajouter une tâche**.

La montre reconnaît ces demandes dans sa propre langue. Appuyez sur une tâche dans la réponse pour l’ouvrir, ou sur **Parler** pour continuer. Toute autre question lance directement **Parler**. Posez-la à nouveau dans cette interface. Si vous formulez ces mêmes demandes avec **Ajouter une tâche**, la montre y répond au lieu de créer une tâche.

## Parler en direct depuis votre poignet

Appuyez sur **Parler** sur l’écran principal ou sur la tuile **Parler**, ou posez une autre question à l’assistant accessible par appui prolongé, pour lancer la conversation complète dans le panneau latéral. Elle parcourt **Pour vous** une tâche à la fois, lit et modifie les brouillons, met des tâches en attente, les marque comme faites, en ajoute, recherche des personnes, des projets, des réunions et des promesses, se souvient des conversations précédentes et comprend les demandes « fais-le » et « signale un bug ». Consultez [Parler en direct](talk-live.md#on-your-watch).

Si une autre application ouvre The Machine, la conversation attend que vous appuyiez sur **Parler**.

Ouvrez une tâche sur la montre, puis appuyez sur **Parler** pour discuter uniquement de cette tâche (jusqu’à 10 minutes ; une conversation dans le panneau latéral dure jusqu’à 30 minutes et affiche un compte à rebours pendant la dernière minute).

Le son passe par le micro et le haut-parleur de la montre, ou par des écouteurs Bluetooth connectés, le cas échéant, et transite par votre téléphone Android associé. Parlez pour interrompre la conversation. Le micro de la montre est actif uniquement quand **En direct** est activé et que le son n’est pas coupé. L’audio n’est jamais enregistré. Une activité en cours permet à la conversation de continuer écran éteint. Dites au revoir pour y mettre fin.

Si la connexion avec votre téléphone est momentanément interrompue, la montre affiche **Reconnexion…** et reprend la même conversation. Si une conversation est déjà ouverte sur votre ordinateur, la montre vous propose **Y mettre fin et démarrer ici**.

L’envoi à la voix suit les mêmes règles que sur votre Machine : le brouillon complet est lu à voix haute (destinataires, Cc, Cci, objet, fichiers et texte), seul un oui explicite déclenche l’envoi, **Annuler** lance un compte à rebours sur l’écran de la montre et à la voix, et les brouillons trop longs attendent que vous utilisiez l’écran de votre téléphone ou de votre ordinateur.

La montre n’affiche pas les brouillons et ne les marque pas comme lus. Vous pouvez les lire sur votre téléphone ou votre ordinateur.

## Gérer vos tâches depuis votre poignet

Ajoutez la complication **Tâches** au cadran pour voir le nombre de tâches dans **Pour vous**. C’est le même nombre que celui affiché dans l’application sous **Pour vous**. Appuyez dessus pour ouvrir l’application sur la montre. La tuile **Tâches** affiche les trois premiers titres, et l’application de la montre répertorie toutes les tâches de **Pour vous**, dans le même ordre que l’application. Les demandes de votre Fleet et les tâches qui dépassent les 100 premières restent sur votre téléphone. La liste indique leur nombre à la fin.

Appuyez sur une tâche pour lire son titre, son résumé en une ligne et son échéance (« Échéance demain », « Échéance jeu. »), puis appuyez sur **Parler**, **Marquer comme fait** ou **Mettre en attente**. La montre ne propose pas de bouton Envoyer direct. L’envoi se fait uniquement après lecture et confirmation dans Parler, ou depuis votre téléphone ou votre ordinateur.

Pour économiser la batterie, la montre ne vérifie jamais la présence de tâches à intervalles réguliers. Le téléphone envoie les tâches mises à jour lorsque votre Machine transmet une mise à jour, après une action et toutes les 15 minutes lorsqu’une montre est associée, même si l’application du téléphone est fermée. Si les tâches affichées datent de plus longtemps, ouvrir l’application, la tuile ou la complication demande au téléphone d’en envoyer de nouvelles.

## Enregistrer des notes de réunion

Appuyez sur **Enregistrer une réunion** sur la montre ou sur la tuile **Parler**. Un rappel vous invite à informer les personnes présentes que l’enregistrement est activé. L’enregistrement commence uniquement lorsque vous appuyez sur **Démarrer l’enregistrement**.

Pendant l’enregistrement, la montre affiche un chronomètre, les boutons **Mettre en pause** et **Arrêter**, ainsi qu’un indicateur d’activité sur le cadran. L’enregistrement peut durer jusqu’à 2 heures. **Mettre en pause** désactive le micro et arrête le chronomètre. **Reprendre** continue le même enregistrement.

L’audio est transmis à votre téléphone par séquences de 30 secondes. Votre Machine le transcrit comme pour la [saisie vocale](voice-input.md), l’associe à la réunion de l’agenda qui chevauche l’enregistrement (uniquement s’il n’y en a qu’une) et rédige les notes de réunion ainsi que les tâches de suivi. S’il n’y a aucune réunion qui chevauche l’enregistrement, les notes sont enregistrées pour vous.

Lorsque les notes sont prêtes, votre téléphone et votre montre affichent **Notes prêtes** et une tâche **Notes de votre enregistrement de 14:02** (ou **Notes de** suivi du nom de la réunion) permet de les ouvrir. Toute prochaine étape que personne d’autre n’a prise en charge vous est attribuée.

L’audio est supprimé de la montre et du téléphone dès que votre Machine confirme la réception de chaque séquence. Rien n’est envoyé à des tiers, à l’exception du fournisseur d’IA configuré pour votre Machine.

## Quand votre téléphone n’est pas à proximité

Si votre téléphone n’est pas à proximité, la montre affiche **Téléphone non connecté**. La conversation **Parler** nécessite le téléphone et ne démarre pas avant que la connexion soit rétablie. Les actions comme **Ajouter une tâche**, **Marquer comme fait**, **Mettre en attente** et les séquences d’enregistrement de réunion restent en attente sur la montre en toute confidentialité. Elles sont envoyées automatiquement dès que votre téléphone se reconnecte. Si votre Machine est inaccessible, elles restent en attente et une nouvelle tentative est effectuée.

Un enregistrement en attente d’envoi n’est jamais supprimé automatiquement. **Enregistrer une réunion** l’affiche avec les options **Envoyer maintenant** et **Supprimer**.

Tout ce qui est en attente reste associé à la Machine à laquelle votre téléphone était connecté au moment de sa création. Si votre téléphone est maintenant connecté à une autre Machine, la montre supprime ces éléments et vous en informe au lieu de les envoyer à cette autre Machine.
