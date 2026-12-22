---
title: Application Wear OS pour montre
area: getting-started
summary: Ajoutez des tâches à la voix, obtenez des réponses instantanées, parlez à The Machine, enregistrez des notes de réunion et écoutez toute la journée depuis une montre Wear OS (expérimental).
covers: wear-os
code: machine/app/wear.py, voice_labels.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day
translated: 492895e17cb5d218
---
L’application compagnon Wear OS est fournie avec [The Machine pour Android](mobile-app.md) sur Google Play (Wear OS 4 et versions ultérieures). Elle utilise la session déjà ouverte sur votre téléphone Android associé. Aucun jumelage ni aucune connexion distincte ne sont nécessaires sur la montre.

La montre ne stocke jamais l’adresse de votre Machine, vos cookies ni vos identifiants. Chaque demande est envoyée de la montre à l’application du téléphone via Wearable Data Layer de Google, puis le téléphone communique avec votre Machine.

## Configuration

1. Installez The Machine sur votre téléphone Android depuis Google Play, puis connectez-vous.
2. Ouvrez Google Play sur votre montre Wear OS et installez The Machine depuis la section Apps sur votre téléphone.
3. Vos tâches arrivent automatiquement depuis votre téléphone, sans que vous ayez à ouvrir l’application. En attendant les premières tâches, la montre affiche **Mise à jour…**.
4. Facultatif : ajoutez les tuiles **Ajouter une tâche**, **Parler** et **Tâches**, ainsi que la complication **Tâches** au cadran de la montre.

## Ajouter une tâche à la voix

**Ajouter une tâche** est le premier bouton de l’écran principal de la montre et dispose de sa propre tuile. Appuyez dessus et dites ce qu’il faut faire : la montre vous écoute immédiatement. Quand vous avez fini de parler, votre Machine l’ajoute comme tâche, comme avec **Nouvelle tâche** dans l’application. **Ajoutée** affiche son titre. Pendant quelques minutes, **Annuler** la supprime comme si elle n’avait jamais été ajoutée. Pour saisir du texte, appuyez sur **Clavier**. La montre demande l’autorisation d’utiliser le micro la première fois.

Si votre téléphone n’est pas à proximité, la montre conserve la tâche et l’envoie à votre Machine quand votre téléphone revient.

## Réponses instantanées

Définissez The Machine comme assistant numérique de la montre, accessible par un appui prolongé, puis faites un appui prolongé et posez votre question. La montre répond à quelques questions courantes en une seconde environ, à partir des tâches et réunions déjà présentes sur la montre, sans appel à une IA :

- « Qu’y a-t-il sur ma liste ? » : le nombre de tâches en attente dans **Pour vous**, ainsi que les trois premières.
- « Qu’est-ce qui vient ensuite ? » : la première tâche dans **Pour vous**.
- « Y a-t-il quelque chose d’urgent ? » : les tâches dont l’échéance est aujourd’hui ou dépassée.
- « Quelle est ma prochaine réunion ? » : la prochaine réunion dans les 24 heures à venir, et son heure.
- « Ajoute … à ma liste » ou « Rappelle-moi de … » : ajoute une tâche, comme avec **Ajouter une tâche**.

La montre reconnaît ces demandes dans sa propre langue. Appuyez sur une tâche dans la réponse pour l’ouvrir, ou sur **Parler** pour continuer. Toute autre question lance immédiatement **Parler**. Posez-la de nouveau à cet endroit. Les mêmes demandes prononcées dans **Ajouter une tâche** reçoivent une réponse au lieu de devenir une tâche.

## Parler en direct depuis votre poignet

Appuyez sur **Parler** dans l’écran principal ou sur la tuile **Parler**, ou posez une autre question à l’assistant accessible par appui prolongé, pour lancer la discussion complète dans la barre latérale. Elle parcourt **Pour vous** élément par élément, lit et modifie les brouillons, met des éléments en attente, les marque comme faits, ajoute des tâches, recherche des personnes, des projets, des réunions et des promesses, se souvient des conversations précédentes et prend en charge les demandes « fais-le » et « signale un bug ». Consultez [Parler en direct](talk-live.md#on-your-watch).

Lorsqu’une autre application ouvre The Machine, la discussion attend que vous appuyiez sur **Parler**.

Ouvrez une tâche sur la montre et appuyez sur **Parler** pour discuter uniquement de cette tâche (jusqu’à 10 minutes ; la discussion dans la barre latérale dure jusqu’à 30 minutes, avec un compte à rebours pendant la dernière minute).

Le son utilise le micro et le haut-parleur de la montre, ou des écouteurs Bluetooth connectés, le cas échéant. Il est transmis par votre téléphone Android associé. Parlez pour interrompre. Le micro de la montre est actif uniquement lorsque **En direct** est activé et que le son n’est pas coupé. L’audio n’est jamais stocké. Une activité en cours maintient la discussion même lorsque l’écran est éteint. Dites au revoir pour y mettre fin.

Si la connexion à votre téléphone est interrompue brièvement, la montre affiche **Reconnexion…** et reprend la même discussion. Si la discussion est déjà ouverte sur votre ordinateur, la montre propose **Y mettre fin et commencer ici**.

L’envoi à la voix suit les mêmes règles que sur votre Machine : le brouillon complet est lu à voix haute (destinataires, Cc, Cci, objet, fichiers et texte), seul un oui clair déclenche l’envoi, **Annuler** affiche un compte à rebours sur l’écran de la montre et à la voix, et les brouillons trop longs attendent que vous utilisiez l’écran de votre téléphone ou de votre ordinateur.

La montre n’affiche pas les brouillons et ne les marque pas comme lus. Vous pouvez les lire sur votre téléphone ou votre ordinateur.

## Tâches depuis votre poignet

Ajoutez la complication **Tâches** au cadran de votre montre pour voir le nombre de tâches en attente dans **Pour vous** : c’est le même nombre que dans la section **Pour vous** de l’application. Appuyez dessus pour ouvrir l’application sur la montre. La tuile **Tâches** affiche les trois premiers titres, et l’application de la montre répertorie tous les éléments de **Pour vous**, dans le même ordre que dans l’application. Les demandes de votre Fleet et les tâches au-delà des 100 premières restent sur votre téléphone. La liste indique combien il en reste.

Appuyez sur une tâche pour lire son titre, son résumé en une ligne et son échéance (« Échéance demain », « Échéance jeu. »), puis appuyez sur **Parler**, **Marquer comme fait** ou **Mettre en attente**. La montre n’a pas de bouton Envoyer direct. L’envoi se fait uniquement après lecture et confirmation dans Parler, ou depuis votre téléphone ou votre ordinateur.

Pour économiser la batterie, la montre ne vérifie jamais les mises à jour à intervalles réguliers. Le téléphone envoie les tâches mises à jour lorsque votre Machine en transmet, après une action et toutes les 15 minutes lorsqu’une montre est associée, même si l’application du téléphone est fermée. Si vous ouvrez l’application, la tuile ou la complication de la montre alors que les tâches datent de plus longtemps, la montre demande à votre téléphone de récupérer les dernières.

## Enregistrer des notes de réunion

Appuyez sur **Enregistrer une réunion** sur la montre (ou sur la tuile **Parler**). Un rappel à l’écran vous demande d’informer les personnes présentes que l’enregistrement est activé. L’enregistrement ne commence que lorsque vous appuyez sur **Démarrer l’enregistrement**.

Pendant l’enregistrement, la montre affiche un chronomètre, les boutons **Mettre en pause** et **Arrêter**, ainsi qu’un indicateur d’activité sur le cadran. L’enregistrement peut durer jusqu’à 2 heures. **Mettre en pause** coupe le micro et arrête le chronomètre. **Reprendre** continue le même enregistrement.

La montre est tombée en panne de batterie, a redémarré ou a été mise à jour pendant l’enregistrement ? Les notes sont générées à partir de ce qui a été enregistré jusque-là, jusqu’à la dernière demi-minute. Elles sont disponibles lorsque la montre est de nouveau allumée et à proximité de votre téléphone. Ouvrez The Machine sur la montre pour les envoyer immédiatement.

L’audio est transmis à votre téléphone par clips de 30 secondes. Votre Machine le transcrit comme pour la [saisie vocale](voice-input.md), l’associe à la réunion de l’Agenda qui chevauche l’enregistrement et rédige les notes de réunion ainsi que les tâches de suivi. Si plusieurs réunions se chevauchent, celle avec d’autres personnes passe avant celle où vous êtes seul, et celle qui comporte un lien Zoom, Meet ou Teams passe avant celle qui n’en a pas. Si aucune réunion ne correspond clairement, les notes sont enregistrées pour vous.

Lorsque les notes sont prêtes, votre téléphone et votre montre affichent **Notes prêtes**. Une tâche **Notes de votre enregistrement de 14:02** (ou **Notes de** suivies du nom de la réunion) contient le résumé complet. Appuyez sur **Lire les notes** pour l’ouvrir. Une prochaine étape que personne d’autre n’a prise en charge vous est attribuée.

L’audio est supprimé de la montre et du téléphone dès que votre Machine confirme la réception de chaque clip. Rien n’est envoyé à des tiers, en dehors du fournisseur d’IA configuré pour votre Machine.

## Écouter toute la journée

Cette fonctionnalité expérimentale est désactivée par défaut. Pour l’activer, utilisez `"wear_listen_all_day": true` dans `config.json` sur votre Machine. Elle n’est proposée nulle part ailleurs. L’écran principal de la montre affiche alors **Écouter toute la journée**.

Pendant l’écoute, **Écoute toute la journée** apparaît en premier sur l’écran principal, avec un point rouge. Le cadran affiche aussi une icône d’activité. Appuyez une fois pour mettre l’écoute en pause et couper le micro. **Arrêter l’écoute** y met fin.

La montre ne conserve que les voix : les sons ayant la hauteur d’une personne qui parle et dont la hauteur varie comme celle d’une voix. Chaque séquence de parole, qui prend fin après une minute de silence ou au bout de 10 minutes, est envoyée à votre Machine. Une séquence enregistrée pendant une réunion de l’Agenda est ajoutée aux notes de cette réunion.

Les autres séquences sont conservées discrètement sous forme de conversations. Celles qui sont séparées de quelques minutes ou moins sont regroupées dans une même conversation, avec une transcription et un ensemble de notes. Elles alimentent la recherche, votre Graph et la mémoire comme vos autres sources, mais ne créent pas de tâche « Notes de votre enregistrement ». Seul un véritable suivi devient une tâche, par exemple une promesse que vous avez faite ou une demande qui vous a été adressée, avec la conversation comme source.

Le silence, les bruits comme les froissements, les pas ou la circulation, les ronronnements constants comme ceux d’un ventilateur ou d’un réfrigérateur, et les sons brefs ne quittent jamais la montre. C’est aussi le cas d’une séquence contenant très peu de voix, ou de musique avec peu de pauses, comme beaucoup de morceaux pop. Les conversations provenant d’un téléviseur ou accompagnées d’une musique discrète sont conservées. En revanche, une conversation sur une musique presque aussi forte peut ne pas l’être. L’audio de chaque séquence est supprimé de la montre et du téléphone dès que votre Machine l’a reçu.

Après une mise à jour de l’application, un redémarrage de la montre ou un arrêt automatique par la montre pour libérer de la mémoire, Android ne permet pas à une application de réactiver le micro seule. Le cadran et les notifications affichent alors **Écoute arrêtée après une mise à jour** (ou après un redémarrage). Appuyez une fois pour reprendre l’écoute. Si vous l’avez mise en pause ou arrêtée, elle le reste et rien ne s’affiche.

Un micro ouvert consomme de la batterie. Lorsqu’il n’y a pas de bruit, la montre n’échantillonne donc le son qu’une demi-seconde toutes les 5 secondes. Entre ces périodes, le micro est coupé et la montre est en veille. Dès qu’elle détecte un son pouvant être une voix, le micro reste activé jusqu’à la fin de cette séquence de parole. Les 2 ou 3 premières secondes d’une conversation sont donc généralement manquantes, et parfois jusqu’à environ 5 secondes. Les remarques brèves n’auraient de toute façon pas été conservées.

Le micro se coupe aussi automatiquement lorsque la montre n’est pas à votre poignet, ou lorsqu’elle est en mode Coucher ou Cinéma. L’écran principal affiche alors **Montre retirée : micro désactivé** ou **Mode Coucher : micro désactivé**. L’écoute reprend automatiquement une fois la montre remise à votre poignet. Certaines montres n’indiquent pas aux applications qu’elles ont été retirées.

Pour réduire les frais d’envoi, la montre compresse l’audio à environ un dixième de sa taille, si l’application du téléphone est à jour, et l’envoie par lots toutes les quelques minutes plutôt que toutes les 30 secondes. L’envoi est immédiat lorsque la montre est en charge. Les notes peuvent donc prendre quelques minutes à arriver.

Une deuxième fonctionnalité expérimentale, `"listen_richer_notes": true`, enrichit les notes. Une séquence est associée uniquement à une réunion à laquelle vous allez assister. Jamais à une réunion que vous avez refusée, à celle d’un collègue dans un Agenda partagé auquel vous ne participez pas, ni à un bloc de concentration. Si cette réunion dispose de sa propre transcription, depuis Google Meet, Zoom ou une autre application de réunion, les notes sont rédigées à partir de celle-ci une fois la réunion terminée.

Lorsque cette option est activée, une conversation en dehors d’une réunion reçoit un titre court qui en indique le sujet, au lieu de « Conversation ».

Une troisième fonctionnalité expérimentale, `"listen_voice_labels": true`, indique qui a dit quoi. Votre Machine distingue elle-même les personnes qui parlent : vos interventions apparaissent sous « Vous », les autres sous « Intervenant 2 », « Intervenant 3 », etc. Les notes attribuent chaque promesse à la personne qui l’a faite. Si les invités à la réunion ou un nom prononcé à voix haute permettent d’identifier clairement une personne, les notes utilisent son nom.

Votre Machine apprend à reconnaître votre voix uniquement à partir de vos saisies vocales. Utilisez cette fonction pendant une minute au total avant de l’activer. Les données apprises restent sur votre Machine. **Paramètres**, **Général**, **Votre voix**, **Supprimer** permettent de les effacer. Les autres voix ne sont conservées que pendant le traitement d’une séquence, jamais enregistrées, et aucun audio ne quitte votre Machine à cette fin. Les étiquettes peuvent parfois être erronées, surtout pour les remarques brèves.

Sous **Arrêter l’écoute**, la montre affiche la consommation par heure après 15 minutes d’écoute, puis le niveau de batterie au début de l’écoute et celui actuel. Le temps passé sur le chargeur n’est pas pris en compte. La mesure repart de zéro lorsque la montre est retirée du chargeur. Après l’arrêt, la dernière mesure reste affichée. Prévenez les personnes autour de vous lorsque la fonction est activée.

## Lorsque votre téléphone est éloigné

Si votre téléphone n’est pas à proximité, la montre affiche **Téléphone non connecté**. **Parler** en direct nécessite le téléphone et ne démarre pas tant qu’il n’est pas reconnecté. Les actions comme **Ajouter une tâche**, **Marquer comme fait**, **Mettre en attente** et les clips de réunions enregistrées sont conservés en privé sur la montre, puis envoyés automatiquement lorsque votre téléphone se reconnecte. Si votre Machine est inaccessible, les actions restent dans la file d’attente et une nouvelle tentative est effectuée.

Un enregistrement en attente d’envoi n’est jamais supprimé automatiquement. La section **Enregistrer une réunion** le répertorie avec les options **Envoyer maintenant** et **Supprimer**.

Tout ce qui est en attente est associé à la Machine à laquelle votre téléphone était connecté au moment de sa création. Si votre téléphone est maintenant connecté à une autre Machine, la montre supprime l’élément et vous l’indique au lieu de l’envoyer à cette autre Machine.
