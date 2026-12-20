---
title: Application Wear OS pour montre
area: getting-started
summary: Ajoutez des tâches à la voix, obtenez des réponses instantanées, parlez à The Machine, enregistrez des notes de réunion et écoutez toute la journée (une expérience) depuis une montre Wear OS.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day
translated: 7fb0544723333982
---
L’application compagnon Wear OS est fournie avec [The Machine pour Android](mobile-app.md) sur Google Play (Wear OS 4 et versions ultérieures). Elle utilise la session déjà ouverte sur votre téléphone Android associé. Aucun jumelage ni connexion distincte n’est nécessaire sur la montre.

La montre ne stocke jamais l’adresse de votre Machine, les cookies ni les identifiants. Chaque requête passe de la montre à l’application du téléphone via la couche de données Wearable de Google, puis le téléphone communique avec votre Machine.

## Configuration

1. Installez The Machine sur votre téléphone Android depuis Google Play, puis connectez-vous.
2. Ouvrez Google Play sur votre montre Wear OS et installez The Machine depuis la section Apps sur votre téléphone.
3. Vos tâches arrivent automatiquement depuis votre téléphone, sans ouvrir l’application sur celui-ci. En attendant les premières tâches, la montre affiche **Mise à jour…**.
4. Facultatif : ajoutez la tuile **Ajouter une tâche**, la tuile **Parler**, la tuile **Tâches** et la complication de cadran **Tâches**.

## Ajouter une tâche à la voix

**Ajouter une tâche** est le premier bouton de l’écran principal de la montre et dispose de sa propre tuile. Appuyez dessus et dites ce qu’il faut faire : la montre vous écoute tout de suite. Quand vous avez fini de parler, votre Machine ajoute une tâche, comme avec **Nouvelle tâche** dans l’application. **Ajoutée** affiche son titre. Pendant quelques minutes, **Annuler** permet de la supprimer comme si elle n’avait jamais été ajoutée. Pour saisir du texte, appuyez sur **Clavier**. La première fois, la montre vous demande l’accès au micro.

Si votre téléphone n’est pas à proximité, la montre garde la tâche et l’envoie à votre Machine dès que votre téléphone est de nouveau là.

## Réponses instantanées

Définissez The Machine comme application d’assistant numérique de votre montre, maintenez le bouton enfoncé et posez votre question. Quelques questions courantes reçoivent une réponse en une seconde environ, à partir des tâches et réunions déjà présentes sur votre montre, sans appel à une IA :

- « Qu’y a-t-il sur ma liste ? » : le nombre de tâches dans **Pour vous**, ainsi que les trois premières.
- « Quelle est la prochaine ? » : la première tâche de **Pour vous**.
- « Y a-t-il quelque chose d’urgent ? » : les tâches dont l’échéance est aujourd’hui ou dépassée.
- « Quelle est ma prochaine réunion ? » : la prochaine réunion dans les 24 heures à venir, et son heure.
- « Ajoute … à ma liste » ou « Rappelle-moi de … » : ajoute une tâche, comme **Ajouter une tâche**.

La montre reconnaît ces demandes dans la langue qu’elle utilise. Appuyez sur une tâche dans la réponse pour l’ouvrir, ou sur **Parler** pour continuer. Toute autre question lance directement **Parler**. Posez-la de nouveau à cet endroit. Si vous formulez ces mêmes demandes dans **Ajouter une tâche**, la montre vous répond au lieu d’en faire une tâche.

## Parler en direct depuis votre poignet

Appuyez sur **Parler** sur l’écran principal ou sur la tuile **Parler**, ou posez une autre question à l’assistant en maintenant le bouton enfoncé, pour lancer la fonction Parler complète dans la barre latérale. Elle parcourt **Pour vous** tâche par tâche, lit et modifie les brouillons, met des tâches en attente, les marque comme faites, en ajoute, recherche des personnes, des projets, des réunions et des promesses, se souvient des conversations précédentes et comprend les demandes « fais-le » et « signaler un bug ». Consultez [Parler en direct](talk-live.md#on-your-watch).

Quand une autre application ouvre The Machine, Parler attend que vous appuyiez sur **Parler**.

Ouvrez une tâche sur la montre et appuyez sur **Parler** pour parler uniquement de cette tâche (jusqu’à 10 minutes ; Parler dans la barre latérale dure jusqu’à 30 minutes, avec un compte à rebours pendant la dernière minute).

Le son utilise le micro et le haut-parleur de la montre, ou les écouteurs Bluetooth connectés, le cas échéant, et passe par votre téléphone Android associé. Parlez par-dessus pour interrompre. Le micro de la montre n’est activé que lorsque **En direct** est affiché et que le son n’est pas coupé. Le son n’est jamais stocké. Une activité en cours permet à Parler de continuer lorsque l’écran est éteint. Dites au revoir pour y mettre fin.

Si la connexion à votre téléphone est brièvement interrompue, la montre affiche **Reconnexion…**, puis reprend la même conversation. Si Parler est déjà ouvert sur votre ordinateur, la montre propose **Terminer et démarrer ici**.

L’envoi à la voix suit les mêmes règles que votre Machine : le brouillon entier est lu à voix haute (destinataires, Cc, Cci, objet, fichiers et texte), seul un oui sans équivoque déclenche l’envoi, **Annuler** affiche un compte à rebours sur l’écran de la montre et à la voix, et les brouillons trop longs attendent que vous utilisiez l’écran de votre téléphone ou de votre ordinateur.

La montre n’affiche pas les brouillons et ne les marque pas comme lus. Vous pouvez les lire vous-même sur votre téléphone ou votre ordinateur.

## Tâches au poignet

Ajoutez la complication **Tâches** à votre cadran pour voir le nombre de tâches dans **Pour vous** : l’application affiche le même nombre dans **Pour vous**. Appuyez dessus pour ouvrir l’application sur la montre. La tuile **Tâches** affiche les titres des trois premières tâches, et l’application sur la montre affiche toute la liste **Pour vous**, dans le même ordre que dans l’application. Les demandes de votre Fleet et les tâches au-delà des 100 premières restent sur votre téléphone ; la liste indique combien il en reste.

Appuyez sur une tâche pour lire son titre, son résumé en une ligne et son échéance (« Échéance demain », « Échéance jeu. »), puis appuyez sur **Parler**, **Marquer comme fait** ou **Mettre en attente**. Il n’y a pas de bouton Envoyer directement sur la montre. L’envoi se fait uniquement après lecture et confirmation dans Parler, ou depuis votre téléphone ou votre ordinateur.

Pour économiser la batterie, la montre ne vérifie jamais les mises à jour à intervalles réguliers. Le téléphone envoie les tâches à jour quand votre Machine envoie une mise à jour, après une action et toutes les 15 minutes lorsqu’une montre est associée, même si l’application du téléphone est fermée. Si les tâches affichées datent de plus de 15 minutes, ouvrir l’application, la tuile ou la complication sur la montre demande à votre téléphone de récupérer les tâches à jour.

## Enregistrer des notes de réunion

Appuyez sur **Enregistrer une réunion** sur la montre ou sur la tuile **Parler**. Un rappel à l’écran vous indique de prévenir les personnes présentes que l’enregistrement est activé. L’enregistrement ne commence que lorsque vous appuyez sur **Démarrer l’enregistrement**.

Pendant l’enregistrement, la montre affiche un minuteur en direct, les boutons **Mettre en pause** et **Arrêter**, ainsi qu’un indicateur d’activité sur le cadran. L’enregistrement peut durer jusqu’à 2 heures. **Mettre en pause** désactive le micro et arrête le minuteur. **Reprendre** continue le même enregistrement.

Le son est envoyé à votre téléphone en clips de 30 secondes. Votre Machine le transcrit comme pour la [saisie vocale](voice-input.md), l’associe à la réunion de l’agenda qui chevauche l’enregistrement (uniquement s’il n’y en a qu’une) et rédige les notes de réunion et les tâches de suivi. S’il n’y a aucune réunion qui chevauche l’enregistrement, les notes sont enregistrées comme les vôtres.

Quand les notes sont prêtes, votre téléphone et votre montre affichent **Notes prêtes**. Une tâche **Notes de votre enregistrement de 14:02** (ou **Notes de** suivi du nom de la réunion) contient le résumé complet, et **Lire les notes** permet de l’ouvrir. Une prochaine étape que personne d’autre n’a prise en charge vous revient.

Le son est supprimé de la montre et du téléphone dès que votre Machine confirme avoir reçu chaque clip. Rien n’est transmis à des tiers en dehors du fournisseur d’IA configuré pour votre Machine.

## Écouter toute la journée

Une expérience désactivée par défaut, que vous pouvez activer vous-même avec `"wear_listen_all_day": true` dans votre `config.json`. Elle n’est proposée nulle part ailleurs. Une fois activée, la montre affiche **Écouter toute la journée** sur son écran principal.

Pendant l’écoute, **Écoute toute la journée** apparaît en premier sur l’écran principal, avec un point rouge, et une icône d’activité s’affiche sur le cadran. Appuyez une fois pour mettre l’écoute en pause et désactiver le micro. **Arrêter l’écoute** y met fin.

La montre ne conserve que les voix : les sons dont la hauteur correspond à celle d’une personne qui parle et varie comme une voix. Chaque séquence de conversation, qui prend fin après une minute de silence ou au bout de 10 minutes, est envoyée à votre Machine. Une séquence enregistrée pendant une réunion de l’agenda est ajoutée aux notes de cette réunion.

Le reste est conservé discrètement sous forme de conversations : les séquences séparées de quelques minutes ou moins sont regroupées dans une même conversation, avec une seule transcription et un seul ensemble de notes. Elles alimentent la recherche, votre Graph et la mémoire comme vos autres sources, mais ne créent pas de tâche « Notes de votre enregistrement ». Seul un véritable suivi devient une tâche, par exemple une promesse que vous avez faite ou une demande qui vous a été adressée, avec la conversation comme source.

Les silences, les bruits comme le froissement, les pas ou la circulation, les bourdonnements continus comme ceux d’un ventilateur ou d’un réfrigérateur et les sons brefs ne quittent jamais la montre. C’est aussi le cas des séquences qui ne contiennent que peu de voix. Le son de chaque séquence est supprimé de la montre et du téléphone dès que votre Machine l’a reçu.

Après une mise à jour de l’application, un redémarrage de la montre ou un arrêt par la montre pour libérer de la mémoire, Android ne permet pas à une application de réactiver le micro seule. La montre affiche alors **Écoute arrêtée après une mise à jour** (ou après un redémarrage) sur le cadran et dans les notifications. Appuyez une fois pour relancer l’écoute. Si vous l’avez mise en pause ou arrêtée, elle le reste et aucun message ne s’affiche.

Le micro reste activé toute la journée, ce qui consomme de la batterie. Pour réduire la consommation, la montre compresse le son pour le ramener à environ un dixième de sa taille (avec une application de téléphone à jour) et l’envoie par lots toutes les quelques minutes, plutôt que toutes les 30 secondes. Elle l’envoie immédiatement lorsqu’elle est en charge. Les notes arrivent donc quelques minutes plus tard.

Sous **Arrêter l’écoute**, la montre affiche le niveau de batterie au début de l’écoute, le niveau actuel et la consommation par heure après 15 minutes. Après l’arrêt, elle conserve la dernière mesure. Prévenez les personnes autour de vous lorsque l’écoute est activée.

## Quand votre téléphone est absent

Si votre téléphone n’est pas à proximité, la montre affiche **Téléphone non connecté**. Parler **En direct** nécessite le téléphone et ne démarre pas avant qu’il soit reconnecté. Les actions comme **Ajouter une tâche**, **Marquer comme fait**, **Mettre en attente** et les clips de réunion enregistrés restent dans la file d’attente privée de la montre. Ils sont envoyés automatiquement dès que votre téléphone se reconnecte. Si votre Machine est injoignable, ils restent en attente et la montre réessaie.

Un enregistrement en attente d’envoi n’est jamais supprimé automatiquement. **Enregistrer une réunion** affiche cet enregistrement avec les options **Envoyer maintenant** et **Supprimer**.

Tout ce qui est en attente appartient à la Machine sur laquelle votre téléphone était connecté au moment où vous l’avez créé. Si votre téléphone est maintenant connecté à une autre Machine, la montre le supprime et vous le signale au lieu de l’envoyer à cette autre Machine.
