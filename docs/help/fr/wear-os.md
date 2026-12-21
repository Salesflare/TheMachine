---
title: Application Wear OS pour montre
area: getting-started
summary: Ajoutez des tâches à la voix, obtenez des réponses instantanées, parlez à The Machine, enregistrez des notes de réunion et écoutez toute la journée (expérimental) depuis une montre Wear OS.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day
translated: 0d3f6cbaac4b34d6
---
L’application compagnon Wear OS est fournie avec [The Machine pour Android](mobile-app.md) sur Google Play (Wear OS 4 et versions ultérieures). Elle utilise la connexion existante de votre téléphone Android associé. Aucun jumelage ni aucune connexion distincte ne sont nécessaires sur la montre.

La montre ne stocke jamais l’adresse de votre Machine, vos cookies ni vos identifiants. Chaque requête est envoyée de la montre à l’application du téléphone via la couche de données Wearable de Google, puis le téléphone communique avec votre Machine.

## Configuration

1. Installez The Machine sur votre téléphone Android depuis Google Play et connectez-vous.
2. Ouvrez Google Play sur votre montre Wear OS et installez The Machine dans la section Applications sur votre téléphone.
3. Vos tâches arrivent automatiquement depuis votre téléphone, sans que vous ayez à ouvrir l’application. En attendant les premières tâches, la montre affiche **Mise à jour…**.
4. Facultatif : ajoutez les tuiles **Ajouter une tâche**, **Parler** et **Tâches**, ainsi que la complication **Tâches** sur le cadran.

## Ajouter une tâche à la voix

**Ajouter une tâche** est le premier bouton de l’écran principal de la montre et dispose de sa propre tuile. Appuyez dessus et dites ce qu’il faut faire. La montre vous écoute immédiatement. Quand vous avez fini de parler, votre Machine l’ajoute comme tâche, comme avec **Nouvelle tâche** dans l’application. **Ajoutée** affiche son titre. Pendant quelques minutes, **Annuler** permet de la supprimer comme si elle n’avait jamais été ajoutée. Pour saisir du texte, appuyez sur **Clavier**. La première fois, la montre demande l’autorisation d’accéder au micro.

Si votre téléphone n’est pas à proximité, la montre conserve la tâche et l’envoie à votre Machine quand votre téléphone revient.

## Réponses instantanées

Définissez The Machine comme application d’assistance numérique de votre montre, maintenez le bouton enfoncé et posez votre question. Quelques demandes courantes reçoivent une réponse en une seconde environ, à partir des tâches et des réunions déjà présentes sur votre montre, sans appel à l’IA :

- « Qu’y a-t-il sur ma liste ? » : le nombre de tâches dans **Pour vous**, puis les trois premières.
- « Quelle est la prochaine tâche ? » : la première tâche dans **Pour vous**.
- « Y a-t-il quelque chose d’urgent ? » : les tâches dont l’échéance est aujourd’hui ou dépassée.
- « Quelle est ma prochaine réunion ? » : la prochaine réunion dans les 24 heures à venir, et son heure.
- « Ajoute … à ma liste » ou « Rappelle-moi de … » : ajoute une tâche, comme avec **Ajouter une tâche**.

La montre reconnaît ces demandes dans sa propre langue. Appuyez sur une tâche dans la réponse pour l’ouvrir, ou sur **Parler** pour continuer. Toute autre demande lance immédiatement **Parler**. Posez-la à nouveau dans cette section. Les mêmes demandes formulées avec **Ajouter une tâche** reçoivent une réponse au lieu de devenir une tâche.

## Parler en direct depuis votre poignet

Appuyez sur **Parler** sur l’écran principal ou sur la tuile **Parler**, ou posez une autre question à l’assistant en maintenant le bouton enfoncé, pour lancer la conversation complète dans le volet latéral. Elle parcourt les tâches de **Pour vous** une par une, lit et modifie les brouillons, met des tâches en attente, les marque comme faites, ajoute des tâches, recherche des personnes, des projets, des réunions et des promesses, se souvient des conversations précédentes et comprend les demandes « fais-le » et « signale un bug ». Consultez [Parler en direct](talk-live.md#on-your-watch).

Quand une autre application ouvre The Machine, la conversation attend que vous appuyiez sur **Parler**.

Ouvrez une tâche sur la montre et appuyez sur **Parler** pour discuter uniquement de cette tâche (jusqu’à 10 minutes ; la conversation dans le volet latéral dure jusqu’à 30 minutes et affiche un compte à rebours pendant la dernière minute).

Le son est capté par le micro et diffusé par le haut-parleur de la montre, ou par des écouteurs Bluetooth connectés, le cas échéant. Il transite par votre téléphone Android associé. Parlez pour interrompre la conversation. Le micro de la montre est actif uniquement lorsque **En direct** est activé et que le son n’est pas coupé. L’audio n’est jamais stocké. Une activité en cours maintient la conversation même lorsque l’écran est éteint. Dites au revoir pour y mettre fin.

Si la connexion à votre téléphone est momentanément interrompue, la montre affiche **Reconnexion…** et reprend la même conversation. Si la conversation est déjà ouverte sur votre ordinateur, la montre propose **Terminer et démarrer ici**.

L’envoi à la voix suit les mêmes règles que sur votre Machine : le brouillon entier est lu à voix haute (destinataires, Cc, Cci, objet, fichiers et texte), seul un oui sans équivoque permet l’envoi, **Annuler** affiche un compte à rebours sur l’écran de la montre et à la voix, et les brouillons trop longs attendent que vous utilisiez votre téléphone ou votre ordinateur.

La montre n’affiche pas les brouillons et ne les marque pas comme lus. Vous pouvez les lire sur votre téléphone ou votre ordinateur.

## Tâches au poignet

Ajoutez la complication **Tâches** au cadran pour voir le nombre de tâches dans **Pour vous**. C’est le même nombre que celui affiché dans l’application sous **Pour vous**. Appuyez dessus pour ouvrir l’application sur la montre. La tuile **Tâches** affiche les titres des trois premières tâches, et l’application sur la montre répertorie toutes les tâches de **Pour vous** dans l’ordre de l’application. Les demandes de votre Fleet, ainsi que les tâches au-delà des 100 premières, restent sur votre téléphone. La liste indique combien il en reste.

Appuyez sur une tâche pour lire son titre, son résumé en une ligne et son échéance (« Échéance demain », « Échéance jeu. »), puis appuyez sur **Parler**, **Marquer comme fait** ou **Mettre en attente**. La montre ne dispose pas de bouton Envoyer. L’envoi se fait uniquement après lecture et confirmation dans Parler, ou depuis votre téléphone ou votre ordinateur.

Pour économiser la batterie, la montre ne vérifie jamais les mises à jour à intervalles réguliers. Le téléphone envoie les nouvelles tâches lorsque votre Machine transmet une mise à jour, après une action, puis toutes les 15 minutes si une montre est associée, même quand l’application du téléphone est fermée. Si les tâches affichées datent de plus longtemps, l’ouverture de l’application, de la tuile ou de la complication sur la montre demande au téléphone de récupérer les dernières tâches.

## Enregistrer des notes de réunion

Appuyez sur **Enregistrer une réunion** sur la montre ou sur la tuile **Parler**. Un rappel à l’écran vous invite à prévenir les personnes présentes que l’enregistrement est activé. L’enregistrement ne démarre que lorsque vous appuyez sur **Démarrer l’enregistrement**.

Pendant l’enregistrement, la montre affiche un chronomètre, les boutons **Mettre en pause** et **Arrêter**, ainsi qu’un indicateur d’activité en cours sur le cadran. La durée maximale est de 2 heures. **Mettre en pause** désactive le micro et arrête le chronomètre. **Reprendre** continue le même enregistrement.

L’audio est transmis à votre téléphone par séquences de 30 secondes. Votre Machine le transcrit comme pour la [saisie vocale](voice-input.md), l’associe à la réunion de l’agenda qui se déroule au même moment (uniquement si une seule réunion correspond), puis rédige des notes de réunion et des tâches de suivi. Si aucune réunion ne correspond, les notes sont enregistrées comme les vôtres.

Quand les notes sont prêtes, votre téléphone et votre montre affichent **Notes prêtes**. Une tâche intitulée **Notes de votre enregistrement de 14:02** (ou **Notes de** suivi du nom de la réunion) contient leur résumé complet, et **Lire les notes** permet de les ouvrir. Une prochaine étape que personne d’autre n’a prise en charge vous est attribuée.

L’audio est supprimé de la montre et du téléphone dès que votre Machine confirme avoir reçu chaque séquence. Rien n’est transmis à des tiers, en dehors du fournisseur d’IA configuré pour votre Machine.

## Écouter toute la journée

Il s’agit d’une fonctionnalité expérimentale, désactivée tant que vous ne l’activez pas vous-même avec `"wear_listen_all_day": true` dans `config.json` de votre Machine. Elle n’est proposée nulle part ailleurs. L’écran principal de la montre affiche alors **Écouter toute la journée**.

Pendant l’écoute, **Écoute toute la journée** apparaît en premier sur l’écran principal, avec un point rouge, et le cadran affiche l’icône d’activité en cours. Appuyez une fois pour mettre l’écoute en pause et désactiver le micro. **Arrêter l’écoute** y met fin.

La montre ne conserve que les voix : les sons dont la tonalité évoque une personne qui parle et varie comme une voix. Chaque séquence de parole, qui se termine après une minute de silence ou au bout de 10 minutes, est envoyée à votre Machine. Une séquence enregistrée pendant une réunion de l’agenda est ajoutée aux notes de cette réunion.

Les autres séquences sont conservées discrètement comme des conversations : celles séparées par quelques minutes ou moins sont regroupées en une seule conversation, avec une seule transcription et un seul ensemble de notes. Elles alimentent la recherche, votre Graph et la mémoire, comme vos autres sources, mais ne créent pas de tâche « Notes de votre enregistrement ». Seul un véritable suivi devient une tâche, par exemple une promesse que vous avez faite ou une demande qui vous a été adressée. La conversation en est la source.

Le silence, les bruits comme les froissements, les pas ou la circulation, les ronronnements continus comme ceux d’un ventilateur ou d’un réfrigérateur, ainsi que les sons brefs ne quittent jamais la montre. C’est aussi le cas d’une séquence contenant très peu de voix et de la musique qui s’interrompt rarement, comme beaucoup de musique pop. Les conversations diffusées à la télévision ou accompagnées d’une musique faible sont conservées. En revanche, celles qui se déroulent sur une musique presque aussi forte risquent de ne pas l’être. L’audio de chaque séquence est supprimé de la montre et du téléphone une fois reçu par votre Machine.

Après une mise à jour de l’application, un redémarrage de la montre ou un arrêt de l’application par la montre pour libérer de la mémoire, Android ne permet pas à l’application de réactiver le micro d’elle-même. La montre affiche alors **Écoute arrêtée après une mise à jour** (ou après un redémarrage) sur le cadran et dans les notifications. Appuyez une fois pour reprendre l’écoute. Si vous l’avez mise en pause ou arrêtée, elle reste ainsi et aucun message ne s’affiche.

Un micro actif consomme de la batterie. Quand tout est calme, la montre n’écoute donc que par échantillonnage : une demi-seconde d’écoute toutes les 5 secondes, avec le micro désactivé et la montre en veille entre-temps. Dès qu’elle détecte un son qui pourrait être une voix, le micro reste actif jusqu’à la fin de la séquence de parole. Les 2 ou 3 premières secondes d’une conversation sont donc généralement manquées, parfois jusqu’à environ 5 secondes. De toute façon, les remarques brèves n’étaient pas conservées.

Le micro se désactive aussi automatiquement lorsque la montre n’est plus à votre poignet, ou lorsqu’elle est en mode coucher ou en mode théâtre. L’écran principal affiche alors **Montre retirée : micro désactivé** ou **Mode coucher : micro désactivé**. L’écoute reprend automatiquement lorsque vous remettez la montre à votre poignet. Certaines montres n’indiquent pas aux applications qu’elles ont été retirées.

Pour réduire le coût de l’envoi, la montre compresse l’audio pour le ramener à environ un dixième de sa taille (si l’application du téléphone est à jour) et l’envoie par lots toutes les quelques minutes plutôt que toutes les 30 secondes. Elle l’envoie immédiatement lorsqu’elle est en charge. Les notes arrivent donc quelques minutes plus tard.

Une deuxième fonctionnalité expérimentale, `"listen_richer_notes": true`, enrichit les notes. Une séquence est associée uniquement à une réunion à laquelle vous allez participer, jamais à une réunion que vous avez refusée, à celle d’un collègue dans un agenda partagé à laquelle vous ne participez pas, ou à une plage de concentration. Si cette réunion a sa propre transcription, provenant de Google Meet, Zoom ou d’une autre application de réunion, les notes sont rédigées à partir de celle-ci, une fois la réunion terminée.

Sous **Arrêter l’écoute**, la montre affiche la consommation par heure après 15 minutes d’écoute, puis le niveau de batterie au début de l’écoute et maintenant. Le temps passé sur le chargeur n’est pas comptabilisé. Le calcul repart de zéro lorsque vous retirez la montre du chargeur. Après l’arrêt, la dernière valeur reste affichée. Prévenez les personnes autour de vous lorsque l’écoute est activée.

## Quand votre téléphone est éloigné

Si votre téléphone n’est pas à proximité, la montre affiche **Téléphone non connecté**. La conversation **Parler** en direct nécessite le téléphone et ne démarre pas avant la reconnexion. Les actions telles que **Ajouter une tâche**, **Marquer comme fait**, **Mettre en attente** et les séquences enregistrées d’une réunion restent en attente, à l’abri sur la montre, puis sont envoyées automatiquement lorsque votre téléphone se reconnecte. Si votre Machine est inaccessible, elles restent en attente et de nouvelles tentatives sont effectuées.

Un enregistrement en attente d’envoi n’est jamais supprimé automatiquement. **Enregistrer une réunion** l’affiche avec **Envoyer maintenant** et **Supprimer**.

Tout ce qui est en attente appartient à la Machine à laquelle votre téléphone était connecté lorsque vous l’avez créé. Si votre téléphone est maintenant connecté à une autre Machine, la montre supprime les éléments en attente et vous en informe au lieu de les envoyer à cette autre Machine.
