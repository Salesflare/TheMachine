---
title: Application Wear OS
area: getting-started
summary: Ajoutez des tâches à la voix, obtenez des réponses instantanées, parlez à The Machine, enregistrez des notes de réunion et écoutez toute la journée (expérimentalement) depuis une montre Wear OS.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day
translated: c5b2e0215267dc3c
---
L’application complémentaire Wear OS est incluse avec [The Machine pour Android](mobile-app.md) sur Google Play (Wear OS 4 et versions ultérieures). Elle utilise la session déjà ouverte sur votre téléphone Android associé. Aucun appairage ni identifiant distinct n’est nécessaire sur la montre.

La montre ne conserve jamais l’adresse de votre Machine, vos cookies ni vos identifiants. Chaque requête passe de la montre à l’application du téléphone via la Wearable Data Layer de Google, puis le téléphone communique avec votre Machine.

## Configuration

1. Installez The Machine sur votre téléphone Android depuis Google Play, puis connectez-vous.
2. Ouvrez Google Play sur votre montre Wear OS et installez The Machine depuis la section Applications sur votre téléphone.
3. Vos tâches arrivent automatiquement depuis votre téléphone, sans ouvrir l’application sur celui-ci. En attendant leur arrivée, la montre affiche **Mise à jour…**.
4. Facultatif : ajoutez les complications **Ajouter une tâche**, **Parler** et **Tâches**, ainsi que la complication **Tâches** au cadran de la montre.

## Ajouter une tâche à la voix

**Ajouter une tâche** est le premier bouton de l’écran principal de la montre et dispose de sa propre complication. Appuyez dessus et dites ce qu’il faut faire : la montre vous écoute immédiatement. Quand vous cessez de parler, votre Machine l’ajoute comme tâche, comme le fait **Nouvelle tâche** dans l’application. **Ajoutée** affiche son titre. Pendant quelques minutes, **Annuler** la supprime comme si elle n’avait jamais été ajoutée. Pour saisir votre tâche, appuyez plutôt sur **Clavier**. La première fois, la montre vous demande l’autorisation d’utiliser le microphone.

Si votre téléphone n’est pas à proximité, la montre conserve la tâche. Elle est envoyée à votre Machine dès que votre téléphone est de nouveau connecté.

## Réponses instantanées

Définissez The Machine comme application d’assistante numérique de votre montre, maintenez le bouton enfoncé, puis posez votre question. La montre répond à quelques questions courantes en une seconde environ, à partir des tâches et des réunions déjà présentes sur la montre, sans faire appel à l’IA :

- « Qu’y a-t-il sur ma liste ? » : le nombre de tâches dans **Pour vous**, puis les trois premières.
- « Quelle est la prochaine tâche ? » : la première tâche dans **Pour vous**.
- « Y a-t-il quelque chose d’urgent ? » : les tâches dont l’échéance est aujourd’hui ou dépassée.
- « Quelle est ma prochaine réunion ? » : la prochaine réunion dans les 24 heures à venir, et son heure.
- « Ajoute … à ma liste » ou « Rappelle-moi de … » : ajoute une tâche, comme le fait **Ajouter une tâche**.

La montre reconnaît ces questions dans sa propre langue. Appuyez sur une tâche dans la réponse pour l’ouvrir, ou sur **Parler** pour continuer. Toute autre question lance immédiatement **Parler**. Posez-la de nouveau dans cette conversation. Si vous dites ces mêmes phrases dans **Ajouter une tâche**, la montre répond au lieu de créer une tâche.

## Parler en direct au poignet

Appuyez sur **Parler** depuis l’écran principal ou la complication **Parler**, ou posez une autre question à l’assistante en maintenant le bouton enfoncé, pour lancer la conversation complète dans la barre latérale. Elle parcourt les éléments de **Pour vous** un par un, lit et modifie les brouillons, met des éléments en attente, les marque comme faits, ajoute des tâches, recherche des personnes, des projets, des réunions et des promesses, se souvient des conversations précédentes et prend en charge les commandes « faites-le » et « signaler un bug ». Consultez [Parler en direct](talk-live.md#on-your-watch).

Quand une autre application ouvre The Machine, la conversation attend que vous appuyiez sur **Parler**.

Ouvrez une tâche sur la montre et appuyez sur **Parler** pour discuter uniquement de cette tâche (jusqu’à 10 minutes. La conversation dans la barre latérale dure jusqu’à 30 minutes et affiche un compte à rebours pendant la dernière minute).

Le son est capté par le micro et diffusé par le haut-parleur de la montre, ou par des écouteurs Bluetooth connectés, le cas échéant. Il passe par votre téléphone Android associé. Parlez pour interrompre la conversation. Le micro de la montre est actif uniquement lorsque **En direct** est activé et que le son n’est pas coupé. Le son n’est jamais enregistré. Une activité en cours permet à la conversation de continuer écran éteint. Dites au revoir pour y mettre fin.

Si la connexion à votre téléphone est interrompue momentanément, la montre affiche **Reconnexion…** et reprend la même conversation. Si Parler est déjà ouvert sur votre ordinateur, la montre vous propose **Terminer et démarrer ici**.

L’envoi à la voix suit les mêmes règles que sur votre Machine : le brouillon complet est lu à voix haute (destinataires, Cc, Cci, objet, fichiers et texte), seul un oui sans ambiguïté déclenche l’envoi, le compte à rebours de **Annuler** s’affiche sur l’écran de la montre et est annoncé à voix haute, et les brouillons trop longs attendent que vous utilisiez l’écran de votre téléphone ou de votre ordinateur.

La montre n’affiche pas les brouillons et ne les marque pas comme lus. Vous pouvez les lire sur votre téléphone ou votre ordinateur.

## Tâches au poignet

Ajoutez la complication **Tâches** au cadran de votre montre pour voir combien de tâches se trouvent dans **Pour vous**. L’application affiche le même nombre dans **Pour vous**. Appuyez dessus pour ouvrir l’application sur la montre. La complication **Tâches** affiche les titres des trois premières tâches, et l’application de la montre liste tous les éléments de **Pour vous**, dans le même ordre que l’application. Les demandes provenant de votre Fleet et les tâches au-delà des 100 premières restent sur votre téléphone. La liste indique leur nombre à la fin.

Appuyez sur une tâche pour lire son titre, son résumé en une ligne et son échéance (« Échéance : demain », « Échéance : jeu. »), puis appuyez sur **Parler**, **Marquer comme fait** ou **Mettre en attente**. La montre ne propose pas de bouton **Envoyer**. L’envoi se fait uniquement par la lecture et la confirmation dans Parler, ou depuis votre téléphone ou votre ordinateur.

Pour économiser la batterie, la montre ne vérifie jamais les mises à jour à intervalles réguliers. Le téléphone envoie les nouvelles tâches lorsque votre Machine transmet une mise à jour, après une action et toutes les 15 minutes lorsqu’une montre est associée, même si l’application du téléphone est fermée. Si les tâches datent de plus longtemps, l’ouverture de l’application, de la complication ou de la liste sur la montre demande au téléphone de les actualiser.

## Enregistrer des notes de réunion

Appuyez sur **Enregistrer une réunion** sur la montre ou dans la complication **Parler**. Un rappel vous invite à prévenir les participants que l’enregistrement est activé. L’enregistrement ne commence que lorsque vous appuyez sur **Démarrer l’enregistrement**.

Pendant l’enregistrement, la montre affiche un chronomètre, les boutons **Mettre en pause** et **Arrêter**, ainsi qu’un indicateur d’activité sur le cadran. L’enregistrement peut durer jusqu’à 2 heures. **Mettre en pause** désactive le micro et arrête le chronomètre. **Reprendre** continue le même enregistrement.

Le son est envoyé à votre téléphone par séquences de 30 secondes. Votre Machine le transcrit comme pour la [saisie vocale](voice-input.md), l’associe à la réunion de l’agenda qui chevauche l’enregistrement (uniquement s’il n’y en a qu’une) et rédige des notes de réunion ainsi que des tâches de suivi. Si aucune réunion ne chevauche l’enregistrement, les notes sont enregistrées comme les vôtres.

Lorsque les notes sont prêtes, votre téléphone et votre montre affichent **Notes prêtes**. Une tâche **Notes de votre enregistrement de 14:02** (ou **Notes de** suivi du nom de la réunion) permet de les ouvrir. Toute prochaine étape dont personne d’autre ne s’est chargée vous est attribuée.

Le son est supprimé de la montre et du téléphone dès que votre Machine confirme la réception de chaque séquence. Aucune donnée n’est envoyée à des tiers, en dehors du fournisseur d’IA configuré dans votre Machine.

## Écouter toute la journée

Cette fonctionnalité expérimentale est désactivée par défaut. Activez-la vous-même avec `"wear_listen_all_day": true` dans `config.json` de votre Machine. Elle n’est proposée nulle part ailleurs. L’écran principal de la montre affiche alors **Écouter toute la journée**.

Pendant l’écoute, **Écoute toute la journée** apparaît en premier sur l’écran principal, avec un point rouge, et une icône d’activité s’affiche sur le cadran. Appuyez une fois pour mettre l’écoute en pause et désactiver le micro. **Arrêter l’écoute** y met fin.

La montre ne conserve que les voix, c’est-à-dire les sons dont la tonalité évoque une personne qui parle. Chaque séquence de parole, qui prend fin après une minute de silence ou au bout de 10 minutes, est envoyée à votre Machine. Si elle a lieu pendant une réunion de l’agenda, elle est ajoutée aux notes de cette réunion.

Le reste est conservé discrètement sous forme de conversations : les séquences séparées de quelques minutes ou moins sont réunies en une seule conversation, avec une transcription et un ensemble de notes. Elles alimentent la recherche, votre Graph et la mémoire comme vos autres sources, mais ne créent pas de tâche « Notes de votre enregistrement ». Seul un véritable suivi devient une tâche, par exemple une promesse que vous avez faite ou une demande qui vous a été adressée. La conversation en est la source.

Le silence, les bruits comme des froissements, des pas ou la circulation, et les sons brefs ne quittent jamais la montre. Le son de chaque séquence est supprimé de la montre et du téléphone dès que votre Machine l’a reçu.

Après une mise à jour de l’application ou un redémarrage de la montre, ou si celle-ci arrête l’écoute pour libérer de la mémoire, Android ne permet pas à l’application de réactiver le micro toute seule. La montre affiche alors **Écoute arrêtée après une mise à jour** (ou après un redémarrage) sur le cadran et dans les notifications. Appuyez une fois pour reprendre l’écoute. Si vous l’avez mise en pause ou arrêtée, elle le reste et aucun message ne s’affiche.

Le micro reste activé toute la journée, ce qui consomme de la batterie. Sous **Arrêter l’écoute**, la montre affiche le niveau de batterie au début de l’écoute, son niveau actuel et la consommation par heure après 15 minutes d’écoute. Après l’arrêt, elle conserve la dernière mesure. Prévenez les personnes autour de vous lorsque l’écoute est activée.

## Quand votre téléphone est absent

Si votre téléphone n’est pas à proximité, la montre affiche **Téléphone non connecté**. La conversation **Parler** nécessite le téléphone et ne démarre pas avant la reconnexion. Les actions comme **Ajouter une tâche**, **Marquer comme fait**, **Mettre en attente** et les séquences d’enregistrement de réunion restent en attente en privé sur la montre. Elles sont envoyées automatiquement dès que votre téléphone se reconnecte. Si votre Machine est inaccessible, elles restent en attente et la montre réessaie.

Un enregistrement en attente d’envoi n’est jamais supprimé automatiquement. **Enregistrer une réunion** l’affiche avec les options **Envoyer maintenant** et **Supprimer**.

Tout ce qui est en attente appartient à la Machine sur laquelle votre téléphone était connecté au moment de sa création. Si votre téléphone est maintenant connecté à une autre Machine, la montre supprime ces éléments et vous en informe au lieu de les envoyer à cette autre Machine.
