---
title: Application Wear OS pour montre
area: getting-started
summary: Ajoutez des tâches à la voix, obtenez des réponses instantanées, parlez à The Machine, enregistrez des notes de réunion et écoutez toute la journée (expérimentalement) depuis une montre Wear OS.
covers: wear-os
code: machine/app/wear.py, voice_labels.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day, robot, watch face
translated: 6d163c2abb6684f1
---
L’application compagnon Wear OS est fournie avec [The Machine pour Android](mobile-app.md) sur Google Play (Wear OS 4 et versions ultérieures). Elle utilise la session déjà ouverte sur votre téléphone Android associé. Aucun jumelage ni connexion distincts ne sont nécessaires sur la montre.

La montre ne stocke jamais l’adresse de votre Machine, vos cookies ni vos identifiants. Chaque requête est envoyée de la montre à l’application du téléphone via la couche de données Wearable de Google, puis le téléphone communique avec votre Machine.

## Configuration

1. Installez The Machine sur votre téléphone Android depuis Google Play et connectez-vous.
2. Ouvrez Google Play sur votre montre Wear OS et installez The Machine depuis la section Applications sur votre téléphone.
3. Vos tâches arrivent automatiquement depuis votre téléphone, sans que vous ayez à ouvrir l’application. En attendant les premières tâches, la montre affiche **Mise à jour…**.
4. Facultatif : ajoutez les tuiles **Ajouter une tâche**, **Parler** et **Tâches**, la complication de cadran **Tâches** et la tuile **The Machine** (la petite Machine, ci-dessous).

## Ajouter une tâche à la voix

**Ajouter une tâche** est le premier bouton de l’écran d’accueil de la montre et dispose de sa propre tuile. Appuyez dessus et dites ce qu’il faut faire : la montre vous écoute immédiatement. Quand vous avez fini de parler, votre Machine ajoute la tâche, comme avec **Nouvelle tâche** dans l’application. **Ajoutée** affiche son titre. Pendant quelques minutes, **Annuler** permet de la supprimer comme si elle n’avait jamais été ajoutée. Pour saisir du texte, appuyez sur **Clavier**. La montre vous demande l’autorisation d’utiliser le micro la première fois.

Si votre téléphone n’est pas à proximité, la montre conserve la tâche et l’envoie à votre Machine quand votre téléphone est de nouveau disponible.

## Réponses instantanées

Définissez The Machine comme application d’assistance de votre montre, accessible par appui prolongé, puis faites un appui prolongé et posez votre question. La montre répond en environ une seconde à quelques questions courantes à partir des tâches et des réunions déjà présentes sur la montre, sans appel à l’IA :

- « Qu’est-ce qu’il y a sur ma liste ? » : le nombre de tâches dans **Pour vous**, et les trois premières.
- « Quelle est la prochaine tâche ? » : la première tâche de **Pour vous**.
- « Y a-t-il quelque chose d’urgent ? » : les tâches à échéance aujourd’hui ou en retard.
- « Quelle est ma prochaine réunion ? » : la prochaine réunion dans les 24 heures, et son heure.
- « Ajoute … à ma liste » ou « Rappelle-moi de … » : ajoute une tâche, comme **Ajouter une tâche**.

La montre reconnaît ces questions dans la langue qu’elle utilise. Appuyez sur une tâche dans la réponse pour l’ouvrir, ou sur **Parler** pour continuer. Toute autre question lance directement **Parler**. Posez-la à nouveau à cet endroit. Si vous posez ces mêmes questions avec **Ajouter une tâche**, la montre vous répond au lieu de créer une tâche.

## Parler en direct depuis votre poignet

Appuyez sur **Parler** sur l’écran d’accueil ou sur la tuile **Parler**, ou posez une autre question à l’assistant accessible par appui prolongé, pour lancer la conversation complète dans le panneau latéral. Elle parcourt **Pour vous** tâche par tâche, lit et modifie les brouillons, met des tâches en attente, les marque comme faites, en ajoute, recherche des personnes, des projets, des réunions et des promesses, se souvient de vos conversations précédentes et comprend « fais-le » et « signale un bug ». Consultez [Parler en direct](talk-live.md#on-your-watch).

Quand une autre application ouvre The Machine, la conversation attend que vous appuyiez sur **Parler**.

Ouvrez une tâche sur la montre, puis appuyez sur **Parler** pour discuter uniquement de cette tâche (jusqu’à 10 minutes ; les conversations dans le panneau latéral durent jusqu’à 30 minutes, avec un compte à rebours pendant la dernière minute).

Le son est capté par le micro et diffusé par le haut-parleur de la montre, ou par des écouteurs Bluetooth connectés, le cas échéant. Il passe par votre téléphone Android associé. Parlez pour interrompre la conversation. Le micro de la montre n’est activé que lorsque **En direct** est affiché et que le son n’est pas coupé. L’audio n’est jamais enregistré. Une activité en cours maintient la conversation lorsque l’écran est éteint. Dites au revoir pour y mettre fin.

Si la connexion à votre téléphone est momentanément interrompue, la montre affiche **Reconnexion…** et reprend la même conversation. Si la conversation est déjà ouverte sur votre ordinateur, la montre vous propose **Terminer et démarrer ici**.

L’envoi à la voix suit les mêmes règles que sur votre Machine : le brouillon complet est lu à voix haute (destinataires, Cc, Cci, objet, fichiers et texte), seul un « oui » sans équivoque déclenche l’envoi, **Annuler** affiche un compte à rebours sur l’écran de la montre et à la voix, et les brouillons trop longs attendent que vous utilisiez l’écran de votre téléphone ou de votre ordinateur.

La montre n’affiche pas les brouillons et ne les marque pas comme lus. Vous pouvez les consulter vous-même sur votre téléphone ou votre ordinateur.

## Tâches à votre poignet

Ajoutez la complication **Tâches** à votre cadran pour voir combien de tâches se trouvent dans **Pour vous**. Le nombre est le même que celui affiché dans l’application sous **Pour vous**. Appuyez dessus pour ouvrir l’application de la montre. La tuile **Tâches** affiche les trois premiers titres, et l’application de la montre répertorie toutes les tâches de **Pour vous**, dans le même ordre que l’application. Les questions provenant de votre Fleet et les tâches au-delà des 100 premières restent sur votre téléphone. La liste indique combien il en reste.

Appuyez sur une tâche pour lire son titre, son résumé sur une ligne et son échéance (« Échéance demain », « Échéance jeu. »). Appuyez ensuite sur **Parler**, **Marquer comme fait** ou **Mettre en attente**. La montre ne comporte pas de bouton Envoyer direct. L’envoi se fait uniquement après lecture et confirmation dans Parler, ou depuis votre téléphone ou votre ordinateur.

Pour économiser la batterie, la montre ne vérifie jamais les mises à jour à intervalles réguliers. Le téléphone envoie les tâches mises à jour lorsque votre Machine transmet une modification, après une action et toutes les 15 minutes tant qu’une montre est associée, même si l’application du téléphone est fermée. Si vous ouvrez l’application, la tuile ou la complication alors que les tâches datent de plus longtemps, la montre demande à votre téléphone de récupérer les dernières tâches.

## La petite Machine

Ajoutez la tuile **The Machine** pour voir le robot de votre Machine à votre poignet. Son visage à LED indique son état : calme avec le nombre d’éléments qui nécessitent votre attention, occupé pendant qu’il prépare les tâches pour lesquelles vous avez appuyé sur **Faire**, content quand tout est fait, endormi si la session de votre téléphone est fermée ou s’il n’a pas encore répondu. Appuyez dessus pour ouvrir l’application de la montre.

Si elle s’endort parce que votre téléphone n’a pas répondu, elle réessaie automatiquement et se réveille dès que votre téléphone répond. Vous n’avez pas besoin d’ouvrir l’application.

Sur les autres cadrans, notre complication s’appelle **Tâches**. Elle affiche le nombre d’éléments qui nécessitent votre attention et fonctionne sur tous les cadrans.

### Cadran The Machine

Sous Wear OS 6, l’application de la montre propose son propre cadran. Il apparaît dans la liste des cadrans quand l’application est installée, mais votre cadran ne change pas sans votre intervention. Pour l’utiliser, appuyez sur **Utiliser le cadran The Machine** en bas de l’application de la montre, ou maintenez le doigt sur le cadran et sélectionnez **The Machine**. Wear OS vous demande une fois si l’application peut modifier votre cadran. Si vous refusez, sélectionnez-le dans la liste.

Le bouton s’affiche uniquement tant que ce cadran n’est pas le vôtre.

Le cadran affiche l’heure et la date, la petite Machine au centre avec un badge indiquant ce qui nécessite votre attention, et le niveau de batterie en bas. The Machine fait partie du cadran et ne peut pas être remplacée par une complication. Appuyez dessus pour ouvrir l’application de la montre. The Machine vous salue quand vous levez le poignet, s’active pendant qu’elle prépare des tâches et se réjouit quand tout est fait, puis se repose au bout d’environ 15 secondes pour économiser la batterie.

Vous pouvez choisir les deux anneaux sur les côtés. Au départ, ils affichent la météo (ou le nombre de pas si la météo n’est pas disponible) et la fréquence cardiaque. Maintenez le doigt sur le cadran et appuyez sur **Personnaliser** pour les modifier. Appuyez sur un anneau pour ouvrir son application. L’anneau de fréquence cardiaque ouvre l’application de fréquence cardiaque de votre montre.

En mode écran toujours allumé, le cadran devient gris et s’assombrit : il n’y a ni halo, ni couleur, ni animation. La petite Machine conserve son humeur : calme avec son décompte, en réflexion, en train de se réjouir ou endormie. L’heure, la batterie, les anneaux et le nombre de tâches continuent de s’actualiser.

## Enregistrer des notes de réunion

Appuyez sur **Enregistrer une réunion** sur la montre (ou sur la tuile **Parler**). Un rappel à l’écran vous indique d’informer les personnes présentes que l’enregistrement est activé. L’enregistrement ne commence que lorsque vous appuyez sur **Démarrer l’enregistrement**.

Pendant l’enregistrement, la montre affiche un chronomètre en direct, les boutons **Mettre en pause** et **Arrêter**, ainsi qu’un indicateur d’activité sur le cadran. L’enregistrement peut durer jusqu’à 2 heures. **Mettre en pause** coupe le micro et arrête le chronomètre. **Reprendre** continue le même enregistrement.

La montre est tombée en panne de batterie, a redémarré ou s’est mise à jour en cours d’enregistrement ? Les notes sont générées à partir de ce qui a été enregistré jusque-là (jusqu’à la dernière demi-minute), dès que la montre est de nouveau allumée et près de votre téléphone. Ouvrez The Machine sur la montre pour les envoyer immédiatement.

L’audio est transmis à votre téléphone par séquences de 30 secondes. Votre Machine le transcrit comme pour la [saisie vocale](voice-input.md), l’associe à la réunion Agenda correspondante et rédige des notes de réunion et des tâches de suivi. Si plusieurs réunions se chevauchent, une réunion avec d’autres personnes est prioritaire sur une réunion à laquelle vous assistez seul, et une réunion avec un lien Zoom, Meet ou Teams est prioritaire sur une réunion sans lien. Si aucune réunion ne correspond clairement, les notes sont enregistrées comme les vôtres.

Quand les notes sont prêtes, votre téléphone et votre montre affichent **Notes prêtes**. Une tâche intitulée **Notes de votre enregistrement de 14:02** (ou **Notes de**, suivi du nom de la réunion) contient leur résumé complet, et **Lire les notes** permet de l’ouvrir. Les prochaines étapes dont personne d’autre ne s’est chargé vous sont attribuées.

L’audio est supprimé de la montre et du téléphone dès que votre Machine confirme avoir reçu chaque séquence. Rien n’est envoyé à des tiers en dehors du fournisseur d’IA configuré pour votre Machine.

## Écouter toute la journée

Cette fonctionnalité expérimentale est désactivée, à moins que vous ne l’activiez vous-même avec `"wear_listen_all_day": true` dans les `config.json` de votre Machine. Elle n’est proposée nulle part ailleurs. Une fois activée, l’écran d’accueil de la montre affiche **Écouter toute la journée**.

Pendant l’écoute, **Écoute toute la journée** apparaît en premier sur l’écran d’accueil, avec un point rouge, et une icône d’activité s’affiche sur le cadran. Un appui met l’écoute en pause et coupe le micro. **Arrêter l’écoute** y met fin.

La montre ne conserve que les voix : les sons dont la tonalité évoque une personne qui parle, avec les variations de tonalité d’une voix. Chaque séquence de parole, qui se termine après une minute de silence ou au bout de 10 minutes, est envoyée à votre Machine. Une séquence enregistrée pendant une réunion Agenda est ajoutée aux notes de cette réunion.

Les autres séquences sont conservées discrètement comme des conversations. Les séquences séparées de quelques minutes ou moins sont regroupées dans une même conversation, avec une seule transcription et un seul ensemble de notes. Elles alimentent la recherche, votre Graph et la mémoire, comme vos autres sources, mais ne créent pas de tâche « Notes de votre enregistrement ». Seul un véritable suivi devient une tâche, par exemple une promesse que vous avez faite ou une demande qui vous a été adressée. La conversation est indiquée comme source.

Les silences, les bruits comme des froissements, des pas ou la circulation, les bourdonnements continus comme ceux d’un ventilateur ou d’un réfrigérateur et les sons brefs ne quittent jamais la montre. C’est aussi le cas d’une séquence où l’on entend à peine une voix, ou de musique avec peu de pauses, comme beaucoup de musique pop. Les conversations diffusées par une télévision ou accompagnées d’une musique de fond douce sont conservées. Celles qui se déroulent sur une musique presque aussi forte risquent de ne pas l’être. L’audio de chaque séquence est supprimé de la montre et du téléphone une fois reçu par votre Machine.

Après une mise à jour de l’application, un redémarrage de la montre ou un arrêt de l’application par la montre pour libérer de la mémoire, Android ne permet pas à une application de réactiver le micro toute seule. La montre affiche alors **Écoute interrompue après une mise à jour** (ou après un redémarrage) sur le cadran et dans les notifications. Un appui permet de reprendre l’écoute. Si vous l’avez mise en pause ou arrêtée, elle reste dans cet état et aucun message ne s’affiche.

Un micro ouvert consomme de la batterie. Quand il n’y a pas de bruit, la montre n’écoute donc que par intermittence : une demi-seconde toutes les 5 secondes, le micro étant coupé et la montre en veille entre chaque écoute. Dès qu’elle détecte un son pouvant être une voix, le micro reste activé jusqu’à la fin de la séquence de parole. Les 2 ou 3 premières secondes d’une conversation ne sont donc généralement pas enregistrées, et parfois jusqu’à environ 5 secondes. De toute façon, les remarques brèves n’étaient jamais conservées.

Le micro se coupe aussi automatiquement quand la montre n’est pas à votre poignet, en mode coucher ou en mode cinéma. L’écran d’accueil affiche alors **Montre retirée : micro désactivé** ou **Mode coucher : micro désactivé**. L’écoute reprend automatiquement quand vous remettez la montre à votre poignet. Toutes les montres n’indiquent pas aux applications qu’elles ont été retirées.

Pour réduire le coût de l’envoi, la montre compresse l’audio afin d’en réduire la taille d’environ 90 % (avec une application de téléphone à jour). Elle l’envoie par lots toutes les quelques minutes plutôt que toutes les 30 secondes, et immédiatement quand elle est en charge. Les notes arrivent donc quelques minutes plus tard.

Une deuxième fonctionnalité expérimentale, `"listen_richer_notes": true`, enrichit les notes. Une séquence est associée uniquement à une réunion à laquelle vous comptez assister. Elle ne sera jamais associée à une réunion que vous avez refusée, à celle d’un collègue sur un calendrier partagé auquel vous ne participez pas, ni à un bloc de concentration. Si la réunion a sa propre transcription, provenant de Google Meet, Zoom ou d’une autre application de réunion, les notes sont rédigées à partir de cette transcription une fois la réunion terminée.

Quand cette fonctionnalité est activée, une conversation en dehors d’une réunion reçoit un titre bref décrivant son sujet, au lieu de « Conversation ».

Une troisième fonctionnalité expérimentale, `"listen_voice_labels": true`, identifie qui a dit quoi. Votre Machine distingue elle-même les personnes qui parlent : vos interventions sont attribuées à « Vous », et celles des autres à « Intervenant 2 », « Intervenant 3 », etc. Les notes attribuent chaque promesse à la personne qui l’a faite. Lorsque les participants invités à la réunion ou un nom prononcé à voix haute permettent de l’identifier clairement, les notes utilisent ce nom.

La fonctionnalité apprend à reconnaître votre voix uniquement à partir de vos propres saisies vocales. Utilisez-la d’abord pendant environ une minute au total. Les données apprises restent sur votre Machine. Dans **Paramètres**, **Général**, **Votre voix**, appuyez sur **Supprimer** pour les effacer. Les autres voix ne sont conservées que le temps du traitement d’une séquence et ne sont jamais enregistrées. Aucun audio ne quitte votre Machine pour cette fonctionnalité. Il arrive que l’identification soit incorrecte, surtout pour les remarques brèves.

Sous **Arrêter l’écoute**, la montre affiche la consommation par heure après 15 minutes d’écoute, puis le niveau de batterie au début de l’écoute et le niveau actuel. Le temps passé sur le chargeur n’est pas compté : le calcul repart de zéro quand vous retirez la montre du chargeur. Après l’arrêt, la dernière mesure reste affichée. Prévenez les personnes autour de vous quand l’écoute est activée.

## Si votre téléphone n’est pas à proximité

Si votre téléphone n’est pas à proximité, la montre affiche **Téléphone non connecté**. **Parler** en direct nécessite le téléphone et ne démarrera pas avant la reconnexion. Les actions comme **Ajouter une tâche**, **Marquer comme fait** et **Mettre en attente**, ainsi que les séquences de réunion enregistrées, sont mises en attente sur la montre en privé et envoyées automatiquement dès que votre téléphone se reconnecte. Si votre Machine est inaccessible, elles restent en attente et la montre réessaie.

Un enregistrement en attente d’envoi n’est jamais supprimé automatiquement. **Enregistrer une réunion** l’affiche avec les options **Envoyer maintenant** et **Supprimer**.

Tout ce qui est en attente est associé à la Machine à laquelle votre téléphone était connecté au moment de sa création. Si votre téléphone est maintenant connecté à une autre Machine, la montre supprime ces éléments et vous en informe au lieu de les envoyer à cette autre Machine.
