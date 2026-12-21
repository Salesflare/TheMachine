---
title: Application pour montre Wear OS
area: getting-started
summary: Ajoutez des tâches à la voix, obtenez des réponses instantanées, parlez à The Machine, enregistrez des notes de réunion et écoutez toute la journée (expérimental) depuis une montre Wear OS.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day
translated: 80e4443b71158df6
---
L’application compagnon Wear OS est incluse avec [The Machine pour Android](mobile-app.md) sur Google Play (Wear OS 4 et versions ultérieures). Elle fonctionne avec la session déjà ouverte sur votre téléphone Android associé. Aucun jumelage ni aucune connexion distincte ne sont nécessaires sur la montre.

La montre ne stocke jamais l’adresse de votre Machine, vos cookies ni vos identifiants. Chaque requête passe de la montre à l’application du téléphone via la couche de données Wearable de Google, puis le téléphone communique avec votre Machine.

## Configuration

1. Installez The Machine sur votre téléphone Android depuis Google Play, puis connectez-vous.
2. Ouvrez Google Play sur votre montre Wear OS et installez The Machine depuis la section Applications sur votre téléphone.
3. Vos tâches sont transférées automatiquement depuis votre téléphone, sans que vous ayez à ouvrir l’application sur celui-ci. En attendant leur arrivée, la montre affiche **Mise à jour…**.
4. Facultatif : ajoutez la tuile **Ajouter une tâche**, la tuile **Parler**, la tuile **Tâches** et la complication de cadran **Tâches**.

## Ajouter une tâche à la voix

**Ajouter une tâche** est le premier bouton de l’écran principal de la montre et dispose de sa propre tuile. Appuyez dessus et dites ce qu’il faut faire : la montre vous écoute immédiatement. Quand vous avez fini de parler, votre Machine l’ajoute comme tâche, comme avec **Nouvelle tâche** dans l’application. **Ajoutée** affiche son titre. Pendant quelques minutes, **Annuler** la supprime comme si elle n’avait jamais été ajoutée. Pour saisir du texte, appuyez sur **Clavier**. La montre vous demande l’autorisation d’utiliser le micro la première fois.

Si votre téléphone n’est pas à proximité, la montre garde la tâche et l’envoie à votre Machine quand votre téléphone revient.

## Réponses instantanées

Définissez The Machine comme application d’assistance numérique de votre montre, puis faites un appui long et posez votre question. La montre répond à quelques questions courantes en une seconde environ, à partir des tâches et des réunions déjà présentes sur la montre, sans appel à une IA :

- « Qu’y a-t-il sur ma liste ? » : le nombre de tâches dans **Pour vous**, puis les trois premières.
- « Quelle est la prochaine tâche ? » : la première tâche de **Pour vous**.
- « Y a-t-il quelque chose d’urgent ? » : les tâches à échéance aujourd’hui ou en retard.
- « Quelle est ma prochaine réunion ? » : la prochaine réunion dans les 24 heures à venir et son horaire.
- « Ajoute … à ma liste » ou « Rappelle-moi de … » : ajoute une tâche, comme **Ajouter une tâche**.

La montre reconnaît ces questions dans sa propre langue. Appuyez sur une tâche dans la réponse pour l’ouvrir, ou sur **Parler** pour continuer. Toute autre question lance directement **Parler**. Posez-la à nouveau à cet endroit. Si vous posez ces mêmes questions avec **Ajouter une tâche**, la montre répond au lieu de créer une tâche.

## Parler en direct depuis votre poignet

Appuyez sur **Parler** sur l’écran principal ou sur la tuile **Parler**, ou posez une autre question à l’assistant après un appui long, pour lancer le mode Parler complet dans la barre latérale. Il parcourt **Pour vous** une tâche après l’autre, lit et modifie les brouillons, met des tâches en attente, les marque comme faites, ajoute des tâches, recherche des personnes, des projets, des réunions et des promesses, se souvient de vos conversations précédentes et comprend « fais-le » et « signaler un bug ». Consultez [Parler en direct](talk-live.md#on-your-watch).

Si une autre application ouvre The Machine, le mode Parler attend que vous appuyiez sur **Parler**.

Ouvrez une tâche sur la montre et appuyez sur **Parler** pour discuter uniquement de cette tâche (jusqu’à 10 minutes ; le mode Parler dans la barre latérale dure jusqu’à 30 minutes et affiche un compte à rebours pendant la dernière minute).

Le son passe par le micro et le haut-parleur de la montre, ou par des écouteurs Bluetooth connectés, le cas échéant. Il est acheminé par votre téléphone Android associé. Vous pouvez parler par-dessus pour interrompre. Le micro de la montre est activé uniquement lorsque **En direct** est affiché et que le son n’est pas coupé. L’audio n’est jamais stocké. Une activité en cours maintient le mode Parler actif lorsque l’écran est éteint. Dites au revoir pour y mettre fin.

Si la connexion à votre téléphone est momentanément interrompue, la montre affiche **Reconnexion…** et reprend la même conversation. Si le mode Parler est déjà ouvert sur votre ordinateur, la montre propose **Terminer et démarrer ici**.

L’envoi à la voix suit les mêmes règles que votre Machine : le brouillon entier est lu à voix haute (destinataires, Cc, Cci, objet, fichiers et texte), seul un oui clair déclenche l’envoi, **Annuler** affiche un compte à rebours sur l’écran de la montre et à la voix, et les brouillons trop longs attendent que vous utilisiez l’écran de votre téléphone ou de votre ordinateur.

La montre n’affiche pas les brouillons et ne les marque pas comme lus. Vous pouvez consulter vous-même les brouillons sur votre téléphone ou votre ordinateur.

## Tâches au poignet

Ajoutez la complication **Tâches** au cadran de votre montre pour voir le nombre de tâches dans **Pour vous**. C’est le même nombre que celui affiché dans **Pour vous** dans l’application. Appuyez dessus pour ouvrir l’application sur la montre. La tuile **Tâches** affiche les titres des trois premières tâches, et l’application sur la montre répertorie toutes celles de **Pour vous** dans l’ordre de l’application. Les questions provenant de votre Fleet et les tâches au-delà des 100 premières restent sur votre téléphone. La liste indique leur nombre.

Appuyez sur une tâche pour lire son titre, son résumé en une ligne et son échéance (« Échéance demain », « Échéance jeu. »), puis appuyez sur **Parler**, **Marquer comme fait** ou **Mettre en attente**. La montre ne dispose pas de bouton Envoyer direct. L’envoi se fait uniquement après lecture et confirmation dans le mode Parler, ou depuis votre téléphone ou votre ordinateur.

Pour économiser la batterie, la montre ne vérifie jamais les mises à jour à intervalles réguliers. Le téléphone envoie les nouvelles tâches lorsque votre Machine transmet une mise à jour, après une action et toutes les 15 minutes lorsqu’une montre est associée, même si l’application est fermée. Si les tâches datent de plus longtemps, l’ouverture de l’application, de la tuile ou de la complication sur la montre demande à votre téléphone de récupérer les tâches à jour.

## Enregistrer des notes de réunion

Appuyez sur **Enregistrer une réunion** sur la montre ou sur la tuile **Parler**. Un rappel s’affiche pour vous inviter à informer les personnes présentes que l’enregistrement est en cours. L’enregistrement ne démarre que lorsque vous appuyez sur **Démarrer l’enregistrement**.

Pendant l’enregistrement, la montre affiche un chronomètre en direct, les boutons **Mettre en pause** et **Arrêter**, ainsi qu’un indicateur d’activité sur le cadran. L’enregistrement peut durer jusqu’à 2 heures. **Mettre en pause** désactive le micro et arrête le chronomètre. **Reprendre** continue le même enregistrement.

L’audio est transmis à votre téléphone par clips de 30 secondes. Votre Machine le transcrit comme pour la [saisie vocale](voice-input.md), l’associe à la réunion de l’agenda qui chevauche l’enregistrement (uniquement si une seule réunion correspond), puis rédige des notes de réunion et des tâches de suivi. Si aucune réunion ne chevauche l’enregistrement, les notes sont enregistrées comme les vôtres.

Quand les notes sont prêtes, votre téléphone et votre montre affichent **Notes prêtes**. Une tâche intitulée **Notes de votre enregistrement de 14:02** (ou **Notes de** suivi du nom de la réunion) contient le résumé complet. Appuyez sur **Lire les notes** pour l’ouvrir. Une prochaine étape que personne d’autre ne prend en charge vous est attribuée.

L’audio est supprimé de la montre et du téléphone dès que votre Machine confirme avoir reçu chaque clip. Rien n’est transmis à des tiers en dehors du fournisseur d’IA configuré dans votre Machine.

## Écouter toute la journée

Cette fonctionnalité expérimentale est désactivée par défaut. Pour l’activer vous-même, utilisez `"wear_listen_all_day": true` dans `config.json` de votre Machine. Elle n’est proposée nulle part ailleurs. L’écran principal de la montre affiche alors **Écouter toute la journée**.

Pendant l’écoute, **Écoute toute la journée** apparaît en premier sur l’écran principal, avec un point rouge, et une icône d’activité s’affiche sur le cadran. Appuyez une fois pour mettre l’écoute en pause et désactiver le micro. Appuyez sur **Arrêter l’écoute** pour y mettre fin.

La montre ne conserve que les voix : les sons qui ont la hauteur d’une voix et dont la hauteur varie comme celle d’une voix. Chaque séquence de parole, qui se termine après une minute de silence ou au bout de 10 minutes, est envoyée à votre Machine. Une séquence pendant une réunion de l’agenda est ajoutée aux notes de cette réunion.

Le reste est conservé discrètement sous forme de conversations : les séquences séparées de quelques minutes ou moins sont réunies dans une même conversation, avec une seule transcription et un seul ensemble de notes. Elles alimentent la recherche, votre Graph et la mémoire, comme vos autres sources, mais ne créent pas de tâche « Notes de votre enregistrement ». Seul un véritable suivi devient une tâche, par exemple une promesse que vous avez faite ou une demande qui vous a été adressée. La conversation en est la source.

Le silence, les bruits comme les froissements, les pas ou la circulation, les bourdonnements continus comme ceux d’un ventilateur ou d’un réfrigérateur, ainsi que les sons courts ne quittent jamais la montre. Il en va de même pour les séquences qui ne contiennent que peu de voix et pour la musique qui s’interrompt rarement, comme beaucoup de morceaux pop. Les conversations provenant d’une télévision ou accompagnées d’une musique de fond discrète sont conservées. En revanche, les conversations par-dessus une musique presque aussi forte risquent de ne pas l’être. L’audio de chaque séquence est supprimé de la montre et du téléphone dès que votre Machine l’a reçu.

Après une mise à jour de l’application, un redémarrage de la montre ou un arrêt par la montre pour libérer de la mémoire, Android ne permet pas à une application de réactiver le micro elle-même. La montre affiche alors **Écoute interrompue après une mise à jour** (ou après un redémarrage) sur le cadran et dans les notifications. Appuyez une fois pour reprendre l’écoute. Si vous l’avez mise en pause ou arrêtée, elle reste dans cet état et aucun message ne s’affiche.

Un micro activé consomme de la batterie. Quand la montre ne détecte aucun son, elle n’effectue donc que des échantillonnages : elle écoute pendant une demi-seconde toutes les 5 secondes, micro désactivé et montre en veille entre les échantillonnages. Dès qu’elle détecte un son qui pourrait être une voix, le micro reste activé jusqu’à la fin de la séquence de parole. Les 2 ou 3 premières secondes d’une conversation sont donc généralement manquées, parfois jusqu’à environ 5 secondes. Les remarques courtes n’étaient de toute façon jamais conservées.

Le micro se désactive aussi automatiquement lorsque la montre n’est pas à votre poignet, en mode coucher ou en mode cinéma. L’écran principal affiche alors **Montre retirée : micro désactivé** ou **Mode coucher : micro désactivé**. L’écoute reprend automatiquement lorsque vous remettez la montre à votre poignet. Toutes les montres n’indiquent pas aux applications qu’elles ont été retirées.

Pour réduire le coût de l’envoi, la montre compresse l’audio à environ un dixième de sa taille (si l’application du téléphone est à jour) et l’envoie par lots toutes les quelques minutes plutôt que toutes les 30 secondes. Lorsqu’elle est en charge, elle l’envoie immédiatement. Les notes arrivent donc quelques minutes plus tard.

Une deuxième fonctionnalité expérimentale, `"listen_richer_notes": true`, enrichit les notes. Une séquence est associée uniquement à une réunion à laquelle vous allez assister : jamais à une réunion que vous avez déclinée, à celle d’un collègue sur un agenda partagé auquel vous ne participez pas, ni à un bloc de concentration. Si cette réunion dispose de sa propre transcription, provenant de Google Meet, Zoom ou d’une autre application de réunion, les notes sont rédigées à partir de cette transcription, une fois la réunion terminée.

Quand cette fonctionnalité est activée, une conversation en dehors d’une réunion reçoit un titre court indiquant de quoi elle parle, au lieu de « Conversation ».

Sous **Arrêter l’écoute**, la montre affiche la consommation par heure après 15 minutes d’écoute, puis le niveau de batterie au début de l’écoute et le niveau actuel. Le temps passé sur le chargeur n’est pas pris en compte : la mesure recommence lorsque vous retirez la montre du chargeur. Après l’arrêt, la dernière mesure reste affichée. Prévenez les personnes autour de vous lorsque l’écoute est activée.

## Quand votre téléphone est absent

Si votre téléphone n’est pas à proximité, la montre affiche **Téléphone non connecté**. Le mode **Parler** en direct nécessite le téléphone et ne démarre pas avant que la connexion soit rétablie. Les actions comme **Ajouter une tâche**, **Marquer comme fait**, **Mettre en attente** et les clips de réunion enregistrés restent en attente sur la montre, où ils sont stockés en privé, et sont envoyés automatiquement dès que votre téléphone se reconnecte. Si votre Machine est injoignable, ils restent en attente et la montre réessaie.

Un enregistrement en attente d’envoi n’est jamais supprimé automatiquement. **Enregistrer une réunion** l’affiche avec les options **Envoyer maintenant** et **Supprimer**.

Tous les éléments en attente sont associés à la Machine sur laquelle la session de votre téléphone était ouverte au moment de leur création. Si votre téléphone est maintenant connecté à une autre Machine, la montre les supprime et vous en informe au lieu de les envoyer à cette autre Machine.
