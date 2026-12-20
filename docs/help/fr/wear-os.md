---
title: Application Wear OS pour montre
area: getting-started
summary: Ajoutez des tâches à la voix, obtenez des réponses instantanées, parlez à The Machine, enregistrez des notes de réunion et écoutez toute la journée depuis une montre Wear OS (expérimental).
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day
translated: 122c7cb2dd8ed9dc
---
L’application compagnon Wear OS est fournie avec [The Machine pour Android](mobile-app.md) sur Google Play (Wear OS 4 et versions ultérieures). Elle utilise la session déjà ouverte sur votre téléphone Android associé, sans association ni connexion distincte sur la montre.

La montre ne stocke jamais l’adresse de votre Machine, vos cookies ni vos identifiants. Chaque requête passe de la montre à l’application du téléphone via la couche de données Wearable de Google, puis le téléphone communique avec votre Machine.

## Configuration

1. Installez The Machine sur votre téléphone Android depuis Google Play et connectez-vous.
2. Ouvrez Google Play sur votre montre Wear OS et installez The Machine dans la section Applications sur votre téléphone.
3. Vos tâches arrivent automatiquement depuis votre téléphone, sans ouvrir l’application sur celui-ci. En attendant les premières tâches, la montre affiche **Mise à jour…**.
4. Facultatif : ajoutez les tuiles **Ajouter une tâche**, **Parler** et **Tâches**, ainsi que la complication **Tâches** au cadran de votre montre.

## Ajouter une tâche à la voix

**Ajouter une tâche** est le premier bouton de l’écran principal de la montre et dispose de sa propre tuile. Appuyez dessus et dites ce qu’il faut faire : la montre écoute immédiatement. Quand vous avez fini de parler, votre Machine l’ajoute comme tâche, comme le fait **Nouvelle tâche** dans l’application. **Ajoutée** affiche son titre. Pendant quelques minutes, **Annuler** la supprime comme si elle n’avait jamais été ajoutée. Pour saisir du texte, appuyez sur **Clavier**. La première fois, la montre vous demande l’autorisation d’utiliser le micro.

Si votre téléphone n’est pas à proximité, la montre conserve la tâche et l’envoie à votre Machine quand votre téléphone est de nouveau là.

## Réponses instantanées

Définissez The Machine comme application d’assistance numérique de votre montre, accessible par un appui prolongé, puis faites un appui prolongé et posez votre question. La montre peut répondre à quelques questions courantes en une seconde environ, à partir des tâches et des réunions déjà synchronisées, sans appel à l’IA :

- « Qu’y a-t-il sur ma liste ? » : le nombre de tâches dans **Pour vous**, ainsi que les trois premières.
- « Quelle est la prochaine tâche ? » : la première tâche dans **Pour vous**.
- « Y a-t-il quelque chose d’urgent ? » : les tâches dont l’échéance est aujourd’hui ou dépassée.
- « Quelle est ma prochaine réunion ? » : la prochaine réunion dans les 24 heures à venir, et son heure.
- « Ajoute … à ma liste » ou « Rappelle-moi de … » : ajoute une tâche, comme le fait **Ajouter une tâche**.

La montre reconnaît ces questions dans sa propre langue. Appuyez sur une tâche dans la réponse pour l’ouvrir, ou sur **Parler** pour continuer. Toute autre question lance immédiatement **Parler**. Posez-la de nouveau à cet endroit. Si vous posez ces mêmes questions dans **Ajouter une tâche**, la montre y répond au lieu de créer une tâche.

## Parler en direct depuis votre poignet

Appuyez sur **Parler** sur l’écran principal ou sur la tuile **Parler**, ou posez une autre question à l’assistante accessible par appui prolongé, pour lancer la version complète de Parler dans la barre latérale. Elle parcourt **Pour vous** élément par élément, lit et modifie les brouillons, met des tâches en attente, les marque comme faites, ajoute des tâches, recherche des personnes, des projets, des réunions et des promesses, se souvient des conversations précédentes et comprend « fais-le » et « signale un bug ». Consultez l’article [Parler en direct](talk-live.md#on-your-watch).

Si une autre application ouvre The Machine, Parler attend que vous appuyiez sur **Parler**.

Ouvrez une tâche sur la montre et appuyez sur **Parler** pour en parler uniquement (jusqu’à 10 minutes ; Parler dans la barre latérale dure jusqu’à 30 minutes et affiche un compte à rebours pendant la dernière minute).

Le son passe par le micro et le haut-parleur de la montre, ou par des écouteurs Bluetooth connectés, le cas échéant, et transite par votre téléphone Android associé. Parlez pour interrompre. Le micro de la montre est activé uniquement lorsque **En direct** est activé et que le son n’est pas coupé. L’audio n’est jamais stocké. Une activité en cours permet à Parler de continuer lorsque l’écran est éteint. Dire au revoir met fin à la conversation.

Si la connexion à votre téléphone est momentanément interrompue, la montre affiche **Reconnexion…** et reprend la même conversation. Si Parler est déjà ouvert sur votre ordinateur, la montre vous propose **Terminer et démarrer ici**.

L’envoi à la voix suit les mêmes règles que votre Machine : le brouillon entier est lu à voix haute (destinataires, Cc, Cci, objet, fichiers et texte), seul un oui sans ambiguïté entraîne l’envoi, **Annuler** affiche un compte à rebours sur l’écran de la montre et à la voix, et les brouillons trop longs attendent que vous utilisiez l’écran de votre téléphone ou de votre ordinateur.

La montre n’affiche pas les brouillons et ne les marque pas comme lus. Vous pouvez les lire sur votre téléphone ou votre ordinateur.

## Tâches à votre poignet

Ajoutez la complication **Tâches** au cadran de votre montre pour voir le nombre de tâches dans **Pour vous**. L’application affiche le même nombre dans **Pour vous**. Appuyez dessus pour ouvrir l’application sur la montre. La tuile **Tâches** affiche les titres des trois premières tâches. L’application sur la montre répertorie tous les éléments de **Pour vous**, dans le même ordre que dans l’application. Les requêtes de votre Fleet et les tâches au-delà des 100 premières restent sur votre téléphone. La liste indique combien il en reste.

Appuyez sur une tâche pour lire son titre, son résumé en une ligne et son échéance (« Échéance demain », « Échéance jeu. »), puis appuyez sur **Parler**, **Marquer comme fait** ou **Mettre en attente**. Il n’y a pas de bouton Envoyer direct sur la montre : l’envoi se fait uniquement après lecture et confirmation dans Parler, ou depuis votre téléphone ou votre ordinateur.

Pour économiser la batterie, la montre ne vérifie jamais les mises à jour à intervalles réguliers. Le téléphone lui envoie les tâches actualisées lorsque votre Machine transmet une mise à jour, après une action et toutes les 15 minutes lorsqu’une montre est associée, même si l’application du téléphone est fermée. Si vous ouvrez l’application sur la montre, la tuile ou la complication et que les tâches datent de plus de 15 minutes, la montre demande à votre téléphone de les actualiser.

## Enregistrer des notes de réunion

Appuyez sur **Enregistrer une réunion** sur la montre ou dans la tuile **Parler**. L’écran vous rappelle d’informer les personnes présentes que l’enregistrement est activé. L’enregistrement commence uniquement lorsque vous appuyez sur **Démarrer l’enregistrement**.

Pendant l’enregistrement, la montre affiche un chronomètre, les boutons **Mettre en pause** et **Arrêter**, ainsi qu’un indicateur d’activité sur le cadran. L’enregistrement peut durer jusqu’à 2 heures. **Mettre en pause** coupe le micro et arrête le chronomètre. **Reprendre** continue le même enregistrement.

L’audio est transmis à votre téléphone par séquences de 30 secondes. Votre Machine le transcrit comme pour la [saisie vocale](voice-input.md), l’associe à la réunion de l’agenda qui se déroule en même temps (uniquement s’il n’y en a qu’une) et rédige des notes de réunion ainsi que des tâches de suivi. Si aucune réunion ne se déroule en même temps, les notes sont enregistrées comme les vôtres.

Quand les notes sont prêtes, votre téléphone et votre montre affichent **Notes prêtes**. Une tâche intitulée **Notes de votre enregistrement de 14 h 02** (ou **Notes de** suivie du nom de la réunion) contient le résumé complet. Appuyez sur **Lire les notes** pour l’ouvrir. Toute prochaine étape dont personne d’autre ne s’est chargé vous est attribuée.

L’audio est supprimé de la montre et du téléphone dès que votre Machine confirme avoir reçu chaque séquence. Aucune donnée n’est transmise à des tiers, en dehors du fournisseur d’IA configuré pour votre Machine.

## Écouter toute la journée

Cette fonctionnalité expérimentale est désactivée par défaut. Pour l’activer, utilisez `"wear_listen_all_day": true` dans `config.json` de votre Machine. Elle n’est proposée nulle part ailleurs. L’écran principal de la montre affiche alors **Écouter toute la journée**.

Pendant l’écoute, **Écoute toute la journée** apparaît en premier sur l’écran principal, avec un point rouge, et le cadran de la montre affiche son icône d’activité. Appuyez une fois pour mettre l’écoute en pause et couper le micro. Appuyez sur **Arrêter l’écoute** pour y mettre fin.

La montre ne conserve que les voix : les sons dont la hauteur correspond à celle d’une personne qui parle et varie comme une voix. Chaque séquence de parole, qui se termine après une minute de silence ou au bout de 10 minutes, est envoyée à votre Machine. Si elle a lieu pendant une réunion inscrite à l’agenda, elle est ajoutée aux notes de cette réunion.

Les autres séquences sont conservées sous forme de conversations. Celles qui sont séparées par quelques minutes ou moins sont regroupées dans une même conversation, avec une transcription et un ensemble de notes. Elles alimentent la recherche, votre Graph et la mémoire, comme vos autres sources, mais ne créent pas de tâche « Notes de votre enregistrement ». Seul un véritable suivi devient une tâche, par exemple une promesse que vous avez faite ou une demande qu’on vous a adressée, avec la conversation comme source.

Le silence, les bruits comme les froissements, les pas ou la circulation, les bourdonnements continus comme ceux d’un ventilateur ou d’un réfrigérateur et les sons brefs ne quittent jamais la montre. Les séquences contenant peu de voix non plus. L’audio de chaque séquence est supprimé de la montre et du téléphone dès que votre Machine l’a reçu.

Après une mise à jour de l’application, un redémarrage de la montre ou un arrêt de l’application par la montre pour libérer de la mémoire, Android ne permet pas à une application de réactiver le micro seule. Le cadran et les notifications affichent alors **Écoute arrêtée après une mise à jour** (ou après un redémarrage). Appuyez une fois pour reprendre l’écoute. Si vous l’avez mise en pause ou arrêtée, elle le reste et rien ne s’affiche.

Un micro actif consomme de la batterie. En période de silence, la montre n’écoute donc que par intermittence : une demi-seconde toutes les 2,5 secondes, avec le micro désactivé entre chaque écoute. Dès qu’elle entend un son pouvant être une voix, le micro reste activé jusqu’à la fin de la séquence. Le début d’une conversation, généralement la première seconde, est donc souvent manqué, parfois pendant quelques secondes. Les remarques brèves n’étaient de toute façon pas conservées.

Le micro se désactive aussi automatiquement lorsque la montre n’est pas à votre poignet, en mode coucher ou en mode cinéma. L’écran principal affiche alors **Montre retirée : micro désactivé** ou **Mode coucher : micro désactivé**. L’écoute reprend automatiquement lorsque vous remettez la montre. Certaines montres n’indiquent pas aux applications qu’elles ont été retirées.

Pour réduire le coût de l’envoi, la montre compresse l’audio, qui ne pèse alors qu’environ un dixième de sa taille initiale (avec une application à jour sur le téléphone), puis l’envoie par lots toutes les quelques minutes, au lieu de toutes les 30 secondes. L’envoi est immédiat lorsque la montre est en charge. Les notes peuvent donc arriver quelques minutes plus tard.

Sous **Arrêter l’écoute**, la montre affiche la consommation horaire après 15 minutes, puis le niveau de batterie au début de l’écoute et le niveau actuel. Le temps passé sur le chargeur n’est pas comptabilisé : la mesure reprend à zéro lorsque vous retirez la montre du chargeur. Après l’arrêt, la dernière mesure reste affichée. Prévenez les personnes autour de vous lorsque l’écoute est activée.

## Quand votre téléphone est absent

Si votre téléphone n’est pas à proximité, la montre affiche **Téléphone non connecté**. **Parler** en direct nécessite le téléphone et ne démarre pas avant la reconnexion. Les actions comme **Ajouter une tâche**, **Marquer comme fait**, **Mettre en attente** et les séquences de réunion enregistrées sont conservées en privé sur la montre et envoyées automatiquement dès que votre téléphone se reconnecte. Si votre Machine est inaccessible, elles restent dans la file d’attente et la montre réessaie.

Un enregistrement en attente d’envoi n’est jamais supprimé automatiquement. **Enregistrer une réunion** l’affiche avec les options **Envoyer maintenant** et **Supprimer**.

Tout ce qui est en attente est destiné à la Machine sur laquelle votre téléphone était connecté au moment de sa création. Si votre téléphone est maintenant connecté à une autre Machine, la montre supprime l’élément et vous l’indique au lieu de l’envoyer à cette autre Machine.
