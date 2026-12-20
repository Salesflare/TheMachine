---
title: Application Wear OS
area: getting-started
summary: Ajoutez des tâches à la voix, obtenez des réponses instantanées, parlez à The Machine, enregistrez des notes de réunion et écoutez toute la journée depuis une montre Wear OS (expérimental).
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day
translated: bba8e55fd4e6ab49
---
L’application compagnon Wear OS est fournie avec [The Machine pour Android](mobile-app.md) sur Google Play (Wear OS 4 et versions ultérieures). Elle utilise la session déjà ouverte sur votre téléphone Android associé. Aucun jumelage ni identifiant distinct n’est nécessaire sur la montre.

La montre ne stocke jamais l’adresse de votre Machine, vos cookies ni vos identifiants. Chaque requête passe de la montre à l’application du téléphone par la couche de données Wearable de Google, puis le téléphone communique avec votre Machine.

## Configuration

1. Installez The Machine sur votre téléphone Android depuis Google Play, puis connectez-vous.
2. Ouvrez Google Play sur votre montre Wear OS et installez The Machine depuis la section Apps sur votre téléphone.
3. Vos tâches arrivent automatiquement depuis votre téléphone, sans ouvrir l’application sur celui-ci. En attendant les premières tâches, la montre affiche **Mise à jour…**.
4. Facultatif : ajoutez la tuile **Ajouter une tâche**, la tuile **Parler**, la tuile **Tâches** et la complication **Tâches** au cadran.

## Ajouter une tâche à la voix

**Ajouter une tâche** est le premier bouton de l’écran principal de la montre et possède sa propre tuile. Appuyez dessus et dites ce que vous devez faire. La montre vous écoute immédiatement. Quand vous arrêtez de parler, votre Machine l’ajoute comme tâche, comme avec **Nouvelle tâche** dans l’application. **Ajoutée** affiche son titre. Pendant quelques minutes, **Annuler** permet de la supprimer comme si elle n’avait jamais été ajoutée. Pour saisir du texte, appuyez sur **Clavier**. La première fois, la montre vous demande l’autorisation d’utiliser le micro.

Si votre téléphone n’est pas à proximité, la montre garde la tâche et l’envoie à votre Machine quand votre téléphone revient.

## Réponses instantanées

Définissez The Machine comme application d’assistant numérique de votre montre, puis faites un appui long et posez votre question. La montre répond à quelques questions courantes en environ une seconde à partir des tâches et des réunions déjà présentes sur la montre, sans appel à une IA :

- « Qu’y a-t-il sur ma liste ? » : le nombre de tâches dans **Pour vous**, ainsi que les trois premières.
- « Quelle est la prochaine tâche ? » : la première tâche dans **Pour vous**.
- « Y a-t-il quelque chose d’urgent ? » : les tâches qui arrivent à échéance aujourd’hui ou qui sont en retard.
- « Quelle est ma prochaine réunion ? » : la prochaine réunion dans les 24 heures à venir et son heure.
- « Ajoute … à ma liste » ou « Rappelle-moi de … » : ajoute une tâche, comme avec **Ajouter une tâche**.

La montre reconnaît ces questions dans sa propre langue. Appuyez sur une tâche dans la réponse pour l’ouvrir, ou sur **Parler** pour continuer. Toute autre question lance directement **Parler**. Posez-la à nouveau dans cette conversation. Si vous posez les mêmes questions avec **Ajouter une tâche**, la montre y répond au lieu d’ajouter une tâche.

## Parler en direct depuis votre poignet

Appuyez sur **Parler** sur l’écran principal ou sur la tuile **Parler**, ou posez une autre question à l’assistant avec un appui long pour lancer la conversation complète dans la barre latérale. Elle parcourt **Pour vous** élément par élément, lit et modifie les brouillons, met les tâches en attente, les marque comme faites, ajoute des tâches, recherche des personnes, des projets, des réunions et des promesses, se souvient des conversations précédentes et prend en charge les commandes « faire » et « signaler un bug ». Consultez [Parler en direct](talk-live.md#on-your-watch).

Si une autre application ouvre The Machine, la conversation attend que vous appuyiez sur **Parler**.

Ouvrez une tâche sur la montre et appuyez sur **Parler** pour parler uniquement de cette tâche (jusqu’à 10 minutes ; la conversation dans la barre latérale dure jusqu’à 30 minutes, avec un compte à rebours pour la dernière minute).

Le son utilise le micro et le haut-parleur de la montre, ou des écouteurs Bluetooth connectés, le cas échéant. Il passe par votre téléphone Android associé. Parlez pour interrompre la conversation. Le micro de la montre est actif uniquement lorsque **En direct** est activé et que le son n’est pas coupé. L’audio n’est jamais stocké. Une activité en cours permet à la conversation de continuer écran éteint. Dites au revoir pour y mettre fin.

Si la connexion avec votre téléphone est interrompue brièvement, la montre affiche **Reconnexion…** et reprend la même conversation. Si la conversation est déjà ouverte sur votre ordinateur, la montre propose **Y mettre fin et commencer ici**.

L’envoi à la voix suit les mêmes règles que sur votre Machine : le brouillon entier est lu à voix haute (destinataires, Cc, Cci, objet, fichiers et texte), seul un oui clair déclenche l’envoi, **Annuler** affiche un compte à rebours sur l’écran de la montre et à la voix, et les brouillons trop longs attendent que vous utilisiez votre téléphone ou votre ordinateur.

La montre n’affiche pas les brouillons et ne les marque pas comme lus. Vous pouvez les lire sur votre téléphone ou votre ordinateur.

## Tâches au poignet

Ajoutez la complication **Tâches** au cadran pour voir le nombre de tâches dans **Pour vous**. C’est le même nombre que dans l’application. Appuyez dessus pour ouvrir l’application sur la montre. La tuile **Tâches** affiche les titres des trois premières tâches. L’application sur la montre liste tous les éléments de **Pour vous**, dans le même ordre que dans l’application. Les demandes provenant de votre Fleet, ainsi que les tâches qui dépassent les 100 premières, restent sur votre téléphone. La liste indique combien il en reste.

Appuyez sur une tâche pour lire son titre, son résumé en une ligne et son échéance (« Pour demain », « Pour jeu. »), puis appuyez sur **Parler**, **Marquer comme fait** ou **Mettre en attente**. Il n’y a pas de bouton d’envoi direct sur la montre. L’envoi se fait uniquement après lecture et confirmation dans Parler, ou depuis votre téléphone ou votre ordinateur.

Pour économiser la batterie, la montre ne recherche jamais les mises à jour à intervalles réguliers. Le téléphone transmet les nouvelles tâches quand votre Machine envoie une mise à jour, après une action et toutes les 15 minutes lorsqu’une montre est associée, même si l’application du téléphone est fermée. Si vous ouvrez l’application de la montre, la tuile ou la complication avec des tâches datant de plus longtemps, la montre demande au téléphone de récupérer les dernières.

## Enregistrer des notes de réunion

Appuyez sur **Enregistrer une réunion** sur la montre ou dans la tuile **Parler**. Un rappel s’affiche pour vous inviter à prévenir les personnes présentes que l’enregistrement est activé. L’enregistrement ne commence que lorsque vous appuyez sur **Lancer l’enregistrement**.

Pendant l’enregistrement, la montre affiche un chronomètre, les boutons **Mettre en pause** et **Arrêter**, ainsi qu’un indicateur d’activité sur le cadran. L’enregistrement peut durer jusqu’à 2 heures. **Mettre en pause** désactive le micro et arrête le chronomètre. **Reprendre** continue le même enregistrement.

L’audio est transmis à votre téléphone par séquences de 30 secondes. Votre Machine le transcrit comme pour la [saisie vocale](voice-input.md), l’associe à la réunion de l’Agenda qui chevauche l’enregistrement (uniquement s’il n’y en a qu’une), puis rédige les notes de réunion et les tâches de suivi. Si aucune réunion ne chevauche l’enregistrement, les notes sont enregistrées comme vous appartenant.

Une fois les notes prêtes, votre téléphone et votre montre affichent **Notes prêtes**. Une tâche intitulée **Notes de votre enregistrement de 14:02** (ou **Notes de** suivi du nom de la réunion) contient tout le résumé. Appuyez sur **Lire les notes** pour l’ouvrir. Toute prochaine étape dont personne d’autre ne s’est chargé vous revient.

L’audio est supprimé de la montre et du téléphone dès que votre Machine confirme avoir reçu chaque séquence. Rien n’est transmis à des tiers en dehors du fournisseur d’IA configuré pour votre Machine.

## Écouter toute la journée

Cette fonctionnalité expérimentale est désactivée par défaut. Pour l’activer, utilisez `"wear_listen_all_day": true` dans `config.json` sur votre Machine. Elle n’est proposée nulle part ailleurs. L’option **Écouter toute la journée** apparaît alors sur l’écran principal de la montre.

Pendant l’écoute, **Écoute toute la journée** apparaît en premier sur l’écran principal, avec un point rouge, et une icône d’activité s’affiche sur le cadran. Appuyez une fois pour mettre l’écoute en pause et désactiver le micro. **Arrêter l’écoute** met fin à l’écoute.

La montre ne conserve que les voix : les sons dont la hauteur correspond à celle d’une personne qui parle et varie comme une voix. Chaque séquence de conversation, qui se termine après une minute de silence ou au bout de 10 minutes, est envoyée à votre Machine. Une séquence enregistrée pendant une réunion de l’Agenda est ajoutée aux notes de cette réunion.

Les autres séquences sont discrètement conservées comme conversations. Les séquences séparées de quelques minutes ou moins sont regroupées en une seule conversation, avec une transcription et un ensemble de notes. Elles alimentent la recherche, votre Graph et la mémoire comme vos autres sources, mais ne créent pas de tâche « Notes de votre enregistrement ». Seul un véritable suivi devient une tâche, par exemple une promesse que vous avez faite ou une demande qui vous a été adressée. La conversation en est la source.

Les silences, les bruits comme les froissements, les pas ou la circulation, les bourdonnements constants comme ceux d’un ventilateur ou d’un réfrigérateur, ainsi que les sons brefs ne quittent jamais la montre. Les séquences contenant très peu de voix non plus, tout comme la musique avec peu de pauses, comme beaucoup de musique pop. Les conversations diffusées par une télévision ou accompagnées d’une musique discrète sont conservées. Celles qui se déroulent avec une musique presque aussi forte risquent de ne pas l’être. L’audio de chaque séquence est supprimé de la montre et du téléphone dès que votre Machine l’a reçu.

Après une mise à jour de l’application, le redémarrage de la montre ou un arrêt destiné à libérer de la mémoire, Android ne permet pas à l’application de réactiver le micro automatiquement. La montre affiche alors **Écoute arrêtée après une mise à jour** (ou après un redémarrage) sur le cadran et dans les notifications. Appuyez une fois pour reprendre l’écoute. Si vous l’avez mise en pause ou arrêtée, elle le reste et aucun message ne s’affiche.

Un micro ouvert consomme de la batterie. Quand il n’y a pas de bruit, la montre n’écoute donc qu’un demi-seconde toutes les 5 secondes, puis désactive le micro et se met en veille entre chaque écoute. Dès qu’elle détecte un son qui pourrait être une voix, le micro reste actif jusqu’à la fin de la conversation. Les 2 ou 3 premières secondes d’une conversation ne sont donc généralement pas enregistrées, et parfois jusqu’à environ 5 secondes. Les remarques brèves n’étaient de toute façon jamais conservées.

Le micro se désactive aussi automatiquement lorsque la montre n’est plus à votre poignet, ou qu’elle est en mode coucher ou en mode théâtre. L’écran principal affiche alors **Hors du poignet : micro désactivé** ou **Mode coucher : micro désactivé**. L’écoute reprend automatiquement lorsque vous remettez la montre à votre poignet. Certaines montres n’indiquent pas aux applications qu’elles ont été retirées.

Pour réduire le coût de l’envoi, la montre compresse l’audio, qui atteint environ un dixième de sa taille (avec une application à jour sur le téléphone), puis l’envoie par lots toutes les quelques minutes au lieu de toutes les 30 secondes. L’envoi est immédiat pendant la recharge. Les notes arrivent donc quelques minutes plus tard.

Sous **Arrêter l’écoute**, la montre affiche la consommation horaire après 15 minutes, puis le niveau de batterie au début de l’écoute et le niveau actuel. Le temps passé sur le chargeur n’est pas comptabilisé. La mesure repart de zéro lorsque vous retirez la montre du chargeur. Après l’arrêt, la dernière mesure reste affichée. Prévenez les personnes autour de vous lorsque l’écoute est activée.

## Si votre téléphone n’est pas à proximité

Si votre téléphone n’est pas à proximité, la montre affiche **Téléphone non connecté**. **Parler** en direct nécessite le téléphone et ne démarre pas avant la reconnexion. Les actions comme **Ajouter une tâche**, **Marquer comme fait**, **Mettre en attente** et les séquences de réunion enregistrées restent en attente en privé sur la montre et sont envoyées automatiquement lorsque votre téléphone se reconnecte. Si votre Machine est inaccessible, elles restent en attente et la montre réessaie.

Un enregistrement en attente d’envoi n’est jamais supprimé automatiquement. **Enregistrer une réunion** le liste avec les options **Envoyer maintenant** et **Supprimer**.

Tout ce qui est en attente appartient à la Machine sur laquelle votre téléphone était connecté au moment de sa création. Si votre téléphone est maintenant connecté à une autre Machine, la montre supprime les éléments en attente et vous en informe au lieu de les envoyer à cette autre Machine.
