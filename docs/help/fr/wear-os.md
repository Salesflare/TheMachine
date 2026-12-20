---
title: Application pour montre Wear OS
area: getting-started
summary: Ajoutez des tâches à la voix, obtenez des réponses instantanées, parlez à The Machine, enregistrez des notes de réunion et écoutez toute la journée (expérimental) depuis une montre Wear OS.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day
translated: 67f61e319fbdac6f
---
L’application compagnon Wear OS est fournie avec [The Machine pour Android](mobile-app.md) sur Google Play (Wear OS 4 et versions ultérieures). Elle utilise la session déjà ouverte sur votre téléphone Android associé. Aucun jumelage ni connexion supplémentaire n’est nécessaire sur la montre.

La montre ne stocke jamais l’adresse de votre Machine, vos cookies ni vos identifiants. Chaque requête passe de la montre à l’application du téléphone via la couche de données Wearable de Google, puis le téléphone communique avec votre Machine.

## Configuration

1. Installez The Machine sur votre téléphone Android depuis Google Play et connectez-vous.
2. Ouvrez Google Play sur votre montre Wear OS et installez The Machine depuis la section Applications sur votre téléphone.
3. Vos tâches arrivent automatiquement depuis votre téléphone, sans avoir à ouvrir l’application sur celui-ci. En attendant les premières tâches, la montre affiche **Mise à jour…**.
4. Facultatif : ajoutez la tuile **Ajouter une tâche**, la tuile **Discussion**, la tuile **Tâches** et la complication **Tâches** au cadran de votre montre.

## Ajouter une tâche à la voix

**Ajouter une tâche** est le premier bouton de l’écran principal de la montre et dispose de sa propre tuile. Appuyez dessus et dites ce que vous devez faire : la montre écoute immédiatement. Quand vous avez fini de parler, votre Machine ajoute une tâche, comme avec **Nouvelle tâche** dans l’application. **Ajoutée** affiche son titre. Pendant quelques minutes, **Annuler** la supprime comme si elle n’avait jamais été ajoutée. Pour saisir du texte, appuyez sur **Clavier**. La montre vous demande l’autorisation d’utiliser le micro la première fois.

Si votre téléphone n’est pas à proximité, la montre garde la tâche et l’envoie à votre Machine quand votre téléphone est de nouveau disponible.

## Réponses instantanées

Définissez The Machine comme application d’assistance numérique de votre montre, maintenez le bouton enfoncé et posez votre question. Quelques questions courantes obtiennent une réponse en une seconde environ, à partir des tâches et des réunions déjà présentes sur votre montre, sans appel à l’IA :

- « Qu’y a-t-il sur ma liste ? » : le nombre de tâches dans **Pour vous**, puis les trois premières.
- « Qu’est-ce qui vient ensuite ? » : la première tâche dans **Pour vous**.
- « Y a-t-il quelque chose d’urgent ? » : les tâches à échéance aujourd’hui ou en retard.
- « Quelle est ma prochaine réunion ? » : la prochaine réunion dans les 24 heures à venir, et son heure.
- « Ajoute … à ma liste » ou « Rappelle-moi de … » : ajoute une tâche, comme le ferait **Ajouter une tâche**.

La montre reconnaît ces questions dans la langue qu’elle utilise. Appuyez sur une tâche dans la réponse pour l’ouvrir, ou sur **Discussion** pour continuer. Toute autre question lance directement **Discussion**. Posez-la à nouveau à cet endroit. Les mêmes questions posées à **Ajouter une tâche** obtiennent une réponse au lieu de créer une tâche.

## Discuter en direct depuis votre poignet

Appuyez sur **Discussion** sur l’écran principal ou sur la tuile **Discussion**, ou posez une autre question à l’assistant en maintenant le bouton enfoncé, pour lancer la discussion complète dans la barre latérale. Elle parcourt **Pour vous** tâche par tâche, lit et modifie les brouillons, met des tâches en attente, les marque comme faites, ajoute des tâches, recherche des personnes, des projets, des réunions et des promesses, se souvient des discussions précédentes et comprend « fais-le » et « signale un bug ». Consultez l’article [Parler en direct](talk-live.md#on-your-watch).

Quand une autre application ouvre The Machine, la discussion attend que vous appuyiez sur **Discussion**.

Ouvrez une tâche sur la montre et appuyez sur **Discussion** pour parler uniquement de cette tâche (jusqu’à 10 minutes ; la discussion dans la barre latérale dure jusqu’à 30 minutes, avec un compte à rebours pendant la dernière minute).

Le son passe par le micro et le haut-parleur de la montre, ou par des écouteurs Bluetooth connectés, le cas échéant, et transite par votre téléphone Android associé. Parlez par-dessus pour interrompre. Le micro de la montre est activé uniquement lorsque **En direct** est affiché et que le son n’est pas coupé. L’audio n’est jamais stocké. Une activité en cours maintient la discussion même lorsque l’écran est éteint. Dites au revoir pour y mettre fin.

Si la connexion à votre téléphone est interrompue momentanément, la montre affiche **Reconnexion…** et reprend la même discussion. Si une discussion est déjà ouverte sur votre ordinateur, la montre propose **Y mettre fin et démarrer ici**.

L’envoi à la voix suit les mêmes règles que sur votre Machine : le brouillon complet est lu à voix haute (destinataires, Cc, Cci, objet, fichiers et texte), seul un oui sans ambiguïté permet l’envoi, **Annuler** affiche un compte à rebours sur l’écran de la montre et à la voix, et les brouillons trop longs attendent que vous utilisiez l’écran de votre téléphone ou de votre ordinateur.

La montre n’affiche pas les brouillons et ne les marque pas comme lus. Vous pouvez les lire vous-même sur votre téléphone ou votre ordinateur.

## Tâches au poignet

Ajoutez la complication **Tâches** au cadran de votre montre pour voir combien de tâches se trouvent dans **Pour vous** : le nombre est le même que celui affiché dans **Pour vous** dans l’application. Appuyez dessus pour ouvrir l’application sur la montre. La tuile **Tâches** affiche les trois premiers titres, et l’application de la montre répertorie toutes les tâches de **Pour vous**, dans le même ordre que l’application. Les demandes provenant de votre Fleet et les tâches au-delà des 100 premières restent sur votre téléphone. La liste indique leur nombre.

Appuyez sur une tâche pour lire son titre, son résumé d’une ligne et son échéance (« Échéance demain », « Échéance jeu. »), puis appuyez sur **Discussion**, **Marquer comme fait** ou **Mettre en attente**. La montre ne propose pas de bouton Envoyer directement. L’envoi se fait uniquement après lecture et confirmation dans Discussion, ou depuis votre téléphone ou votre ordinateur.

Pour économiser la batterie, la montre ne vérifie jamais les mises à jour à intervalles réguliers. Le téléphone envoie les nouvelles tâches lorsque votre Machine transmet une mise à jour, après une action et toutes les 15 minutes lorsqu’une montre est associée, même si l’application du téléphone est fermée. Si les tâches affichées dans l’application, la tuile ou la complication de la montre ne sont pas à jour, leur ouverture demande au téléphone de récupérer les dernières tâches.

## Enregistrer des notes de réunion

Appuyez sur **Enregistrer une réunion** sur la montre ou sur la tuile **Discussion**. Un rappel s’affiche : informez les personnes présentes que l’enregistrement est en cours. L’enregistrement ne démarre que lorsque vous appuyez sur **Démarrer l’enregistrement**.

Pendant l’enregistrement, la montre affiche un chronomètre en direct, les boutons **Mettre en pause** et **Arrêter**, ainsi qu’un indicateur d’activité en cours sur le cadran. L’enregistrement peut durer jusqu’à 2 heures. **Mettre en pause** désactive le micro et arrête le chronomètre. **Reprendre** continue le même enregistrement.

L’audio est envoyé à votre téléphone par séquences de 30 secondes. Votre Machine le transcrit comme pour la [saisie vocale](voice-input.md), l’associe à la réunion de l’agenda qui chevauche l’enregistrement (uniquement s’il n’y en a qu’une) et rédige des notes de réunion ainsi que des tâches de suivi. S’il n’y a aucune réunion correspondante, les notes sont enregistrées comme les vôtres.

Lorsque les notes sont prêtes, votre téléphone et votre montre affichent **Notes prêtes**, et une tâche **Notes de votre enregistrement de 14:02** (ou **Notes de** suivie du nom de la réunion) permet de les ouvrir. Toute prochaine étape sur laquelle personne d’autre ne travaille vous revient.

L’audio est supprimé de la montre et du téléphone dès que votre Machine confirme avoir reçu chaque séquence. Rien n’est transmis à des tiers, hormis au fournisseur d’IA configuré pour votre Machine.

## Écouter toute la journée

Cette fonctionnalité expérimentale est désactivée, sauf si vous l’activez vous-même avec `"wear_listen_all_day": true` dans `config.json` sur votre Machine. Elle n’est proposée nulle part ailleurs. L’écran principal de la montre affiche alors **Écouter toute la journée**.

Pendant l’écoute, **Écoute toute la journée** apparaît en premier sur l’écran principal, avec un point rouge. Une icône d’activité en cours s’affiche aussi sur le cadran. Appuyez une fois pour mettre l’écoute en pause et désactiver le micro. **Arrêter l’écoute** y met fin.

La montre ne conserve que les voix : les sons qui ont les caractéristiques d’une personne en train de parler. Chaque séquence de parole, qui se termine après une minute de silence ou au bout de 10 minutes, est envoyée à votre Machine comme un enregistrement de réunion. Une séquence qui a lieu pendant une réunion inscrite à l’agenda est ajoutée aux notes de cette réunion. Les autres produisent leurs propres notes et tâches.

Le silence, les bruits comme des froissements, des pas ou la circulation, ainsi que les sons brefs ne quittent jamais la montre. L’audio de chaque séquence est supprimé de la montre et du téléphone dès que votre Machine l’a reçu.

Après une mise à jour de l’application, un redémarrage de la montre ou un arrêt de l’application par la montre pour libérer de la mémoire, Android ne permet pas à l’application de réactiver le micro automatiquement. La montre affiche alors **Écoute arrêtée après une mise à jour** (ou après un redémarrage) sur le cadran et dans les notifications. Appuyez une fois pour relancer l’écoute. Si vous l’avez mise en pause ou arrêtée, elle reste dans cet état et aucun message ne s’affiche.

Le micro reste activé toute la journée, ce qui consomme de la batterie. Sous **Arrêter l’écoute**, la montre affiche le niveau de batterie au début de l’écoute et le niveau actuel, ainsi que la consommation par heure après 15 minutes. Après l’arrêt, cette dernière mesure reste affichée. Prévenez les personnes autour de vous lorsque la fonctionnalité est activée.

## Quand votre téléphone est loin

Si votre téléphone n’est pas à proximité, la montre affiche **Téléphone non connecté**. La **Discussion** en direct nécessite le téléphone et ne démarre pas avant sa reconnexion. Les actions telles que **Ajouter une tâche**, **Marquer comme fait**, **Mettre en attente** et les séquences d’enregistrement de réunion restent en attente sur la montre, en privé, puis sont envoyées automatiquement dès que votre téléphone se reconnecte. Si votre Machine est inaccessible, elles restent en attente et de nouvelles tentatives sont effectuées.

Un enregistrement en attente d’envoi n’est jamais supprimé automatiquement. **Enregistrer une réunion** l’affiche avec les options **Envoyer maintenant** et **Supprimer**.

Tout ce qui est en attente est destiné à la Machine à laquelle votre téléphone était connecté lorsque vous l’avez créé. Si votre téléphone est maintenant connecté à une autre Machine, la montre supprime l’élément et vous le signale au lieu de l’envoyer à cette autre Machine.
