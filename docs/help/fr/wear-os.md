---
title: Application Wear OS pour montre
area: getting-started
summary: Ajoutez des tâches à la voix, obtenez des réponses instantanées, parlez à The Machine, enregistrez des notes de réunion et écoutez toute la journée (une expérience) depuis une montre Wear OS.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day
translated: 7df6d003d5662a48
---
L’application Wear OS compagnon est incluse avec [The Machine pour Android](mobile-app.md) sur Google Play (Wear OS 4 et versions ultérieures). Elle utilise la session ouverte sur votre téléphone Android associé, sans association ni connexion distincte sur la montre.

La montre ne stocke jamais l’adresse de votre Machine, ni ses cookies ou ses identifiants. Chaque requête passe de la montre à l’application sur le téléphone via Wearable Data Layer de Google, puis le téléphone communique avec votre Machine.

## Configuration

1. Installez The Machine sur votre téléphone Android depuis Google Play, puis connectez-vous.
2. Ouvrez Google Play sur votre montre Wear OS et installez The Machine depuis la section Applications sur votre téléphone.
3. Vos tâches arrivent automatiquement depuis votre téléphone, sans ouvrir l’application. En attendant les premières tâches, la montre affiche **Mise à jour…**.
4. Facultatif : ajoutez les tuiles **Ajouter une tâche**, **Parler** et **Tâches**, ainsi que la complication **Tâches** au cadran.

## Ajouter une tâche à la voix

**Ajouter une tâche** est le premier bouton de l’écran d’accueil de la montre et dispose de sa propre tuile. Appuyez dessus et dites ce qu’il faut faire : la montre écoute aussitôt et, dès que vous avez fini de parler, votre Machine ajoute une tâche, comme avec **Nouvelle tâche** dans l’application. **Ajoutée** affiche son titre. Pendant quelques minutes, **Annuler** permet de la supprimer comme si elle n’avait jamais été ajoutée. Pour saisir le texte, appuyez sur **Clavier**. La montre vous demande l’accès au micro lors de la première utilisation.

Si votre téléphone n’est pas à proximité, la montre garde la tâche et l’envoie à votre Machine dès que votre téléphone est de nouveau là.

## Réponses instantanées

Définissez The Machine comme application d’assistant numérique de votre montre, puis maintenez le bouton enfoncé et posez votre question. La montre répond en environ une seconde à quelques questions courantes, à partir des tâches et réunions déjà présentes sur la montre, sans appel à l’IA :

- « Qu’y a-t-il sur ma liste ? » : le nombre de tâches dans **Pour vous**, puis les trois premières.
- « Quelle est la prochaine tâche ? » : la première tâche dans **Pour vous**.
- « Y a-t-il quelque chose d’urgent ? » : les tâches dont l’échéance est aujourd’hui ou dépassée.
- « Quelle est ma prochaine réunion ? » : la prochaine réunion dans les 24 heures, et son heure.
- « Ajoute … à ma liste » ou « Rappelle-moi de … » : ajoute une tâche, comme **Ajouter une tâche**.

La montre reconnaît ces questions dans sa propre langue. Appuyez sur une tâche dans la réponse pour l’ouvrir, ou sur **Parler** pour continuer. Toute autre question démarre aussitôt **Parler** : posez-la de nouveau dans cette interface. Si vous posez ces mêmes questions dans **Ajouter une tâche**, la montre y répond au lieu de créer une tâche.

## Parler en direct depuis votre poignet

Appuyez sur **Parler** sur l’écran d’accueil ou sur la tuile **Parler**, ou posez une autre question à l’assistant en maintenant le bouton enfoncé, pour lancer la conversation complète dans la barre latérale. Elle parcourt **Pour vous** élément par élément, lit et modifie les brouillons, met des éléments en attente, les marque comme faits, ajoute des tâches, recherche des personnes, des projets, des réunions et des promesses, se souvient des conversations précédentes et prend en charge les commandes « fais-le » et « signaler un bug ». Consultez [Parler en direct](talk-live.md#on-your-watch).

Quand une autre application ouvre The Machine, la conversation attend que vous appuyiez sur **Parler**.

Ouvrez une tâche sur la montre et appuyez sur **Parler** pour discuter uniquement de cette tâche (jusqu’à 10 minutes ; une conversation dans la barre latérale dure jusqu’à 30 minutes, avec un compte à rebours pendant la dernière minute).

Le son passe par le micro et le haut-parleur de la montre, ou par des écouteurs Bluetooth connectés, le cas échéant. Il est transmis en continu via votre téléphone Android associé. Parlez pour interrompre. Le micro de la montre est activé uniquement lorsque **En direct** est affiché et que le son n’est pas coupé. Le son n’est jamais stocké. Une activité en cours permet à la conversation de continuer écran éteint. Dites au revoir pour y mettre fin.

Si la connexion à votre téléphone est interrompue un instant, la montre affiche **Reconnexion…** et reprend la même conversation. Si une conversation est déjà ouverte sur votre ordinateur, la montre propose **Terminer et démarrer ici**.

L’envoi à la voix suit les mêmes règles que votre Machine : le brouillon entier est lu à voix haute (destinataires, Cc, Cci, objet, fichiers et texte), seul un oui sans ambiguïté déclenche l’envoi, le compte à rebours de **Annuler** s’affiche sur l’écran de la montre et est annoncé à la voix, et les brouillons trop longs attendent que vous utilisiez l’écran de votre téléphone ou de votre ordinateur.

La montre n’affiche pas les brouillons et ne les marque pas comme lus. Vous pouvez les consulter sur votre téléphone ou votre ordinateur.

## Tâches au poignet

Ajoutez la complication **Tâches** au cadran pour voir le nombre de tâches dans **Pour vous** : c’est le même nombre que dans l’application. Appuyez dessus pour ouvrir l’application sur la montre. La tuile **Tâches** affiche les titres des 3 premières tâches, et l’application sur la montre présente tout le contenu de **Pour vous** dans le même ordre que dans l’application. Les demandes provenant de votre Fleet, ainsi que les tâches au-delà des 100 premières, restent sur votre téléphone. La liste indique combien il en reste.

Appuyez sur une tâche pour lire son titre, son résumé en une ligne et son échéance (« Échéance demain », « Échéance jeu. »), puis appuyez sur **Parler**, **Marquer comme fait** ou **Mettre en attente**. Il n’y a pas de bouton d’envoi direct sur la montre : l’envoi se fait uniquement après lecture et confirmation dans Parler, ou depuis votre téléphone ou votre ordinateur.

Pour économiser la batterie, la montre n’effectue jamais de vérifications à intervalles fixes. Le téléphone envoie les tâches à jour lorsque votre Machine transmet une mise à jour, après une action et toutes les 15 minutes lorsqu’une montre est associée, même si l’application du téléphone est fermée. Si les tâches datent de plus longtemps, ouvrir l’application, la tuile ou la complication sur la montre demande à votre téléphone de les actualiser.

## Enregistrer des notes de réunion

Appuyez sur **Enregistrer une réunion** sur la montre (ou sur la tuile **Parler**). Un rappel à l’écran vous invite à prévenir les personnes présentes que l’enregistrement est activé. L’enregistrement ne commence que lorsque vous appuyez sur **Démarrer l’enregistrement**.

Pendant l’enregistrement, la montre affiche un minuteur en direct, les boutons **Mettre en pause** et **Arrêter**, ainsi qu’un indicateur d’activité sur le cadran. L’enregistrement peut durer jusqu’à 2 heures. **Mettre en pause** désactive le micro et arrête le minuteur. **Reprendre** continue le même enregistrement.

Le son est transmis à votre téléphone par clips de 30 secondes. Votre Machine le transcrit comme pour la [saisie vocale](voice-input.md), l’associe à la réunion de l’agenda qui chevauche l’enregistrement (uniquement s’il n’y en a qu’une), puis rédige les notes de réunion et les tâches de suivi. Si aucune réunion ne chevauche l’enregistrement, les notes sont enregistrées comme les vôtres.

Une fois les notes prêtes, votre téléphone et votre montre affichent **Notes prêtes**. Une tâche intitulée **Notes de votre enregistrement de 14:02** (ou **Notes de** suivi du nom de la réunion) contient leur résumé complet, et **Lire les notes** permet de l’ouvrir. Toute prochaine étape que personne d’autre n’a prise en charge vous est attribuée.

Le son est supprimé de la montre et du téléphone dès que votre Machine confirme avoir reçu chaque clip. Rien n’est transmis à des tiers en dehors du fournisseur d’IA configuré pour votre Machine.

## Écouter toute la journée

Il s’agit d’une expérience, désactivée tant que vous ne l’activez pas vous-même avec `"wear_listen_all_day": true` dans `config.json` de votre Machine. Cette option n’est proposée nulle part ailleurs. L’écran d’accueil de la montre affiche alors **Écouter toute la journée**.

Pendant l’écoute, **Écoute toute la journée** apparaît en premier sur l’écran d’accueil, avec un point rouge, et le cadran affiche l’icône d’activité. Appuyez une fois pour mettre l’écoute en pause et désactiver le micro. **Arrêter l’écoute** met fin à l’écoute.

La montre ne conserve que les voix : les sons dont la tonalité correspond à celle d’une personne qui parle. Chaque séquence de parole, qui s’arrête après une minute de silence ou au bout de 10 minutes, est envoyée à votre Machine. Une séquence enregistrée pendant une réunion inscrite à l’agenda est ajoutée aux notes de cette réunion.

Les autres séquences sont conservées discrètement comme des conversations : celles séparées de quelques minutes ou moins sont regroupées dans une conversation unique, avec une seule transcription et un seul ensemble de notes. Elles alimentent la recherche, votre Graph et la mémoire, comme vos autres sources, mais ne créent pas de tâche « Notes de votre enregistrement ». Seul un véritable suivi devient une tâche, par exemple une chose que vous avez promise ou qu’on vous a demandée. La conversation en est la source.

Les silences, les bruits comme les froissements, les pas ou la circulation, ainsi que les sons brefs, ne quittent jamais la montre. Le son de chaque séquence est supprimé de la montre et du téléphone dès que votre Machine l’a reçu.

Après une mise à jour de l’application, le redémarrage de la montre ou son arrêt de l’écoute pour libérer de la mémoire, Android n’autorise pas une application à réactiver le micro toute seule. La montre affiche alors **Écoute arrêtée après une mise à jour** (ou après un redémarrage) sur le cadran et dans les notifications. Appuyez une fois pour reprendre l’écoute. Si vous l’avez mise en pause ou arrêtée, elle le reste et aucun message ne s’affiche.

Le micro reste activé toute la journée, ce qui consomme de la batterie. Sous **Arrêter l’écoute**, la montre affiche le niveau de batterie au début de l’écoute, son niveau actuel et la consommation par heure après 15 minutes d’écoute. Après l’arrêt, cette dernière mesure reste affichée. Prévenez les personnes autour de vous lorsque l’écoute est activée.

## Quand votre téléphone est absent

Si votre téléphone n’est pas à proximité, la montre affiche **Téléphone non connecté**. **Parler** en direct nécessite le téléphone et ne démarre pas avant sa reconnexion. Les actions comme **Ajouter une tâche**, **Marquer comme fait**, **Mettre en attente** et les clips de réunion enregistrés restent dans la file d’attente privée de la montre et sont envoyés automatiquement dès que votre téléphone se reconnecte. Si votre Machine est inaccessible, ils restent en attente et la montre réessaie.

Un enregistrement en attente d’envoi n’est jamais supprimé automatiquement. **Enregistrer une réunion** l’affiche avec les options **Envoyer maintenant** et **Supprimer**.

Tout ce qui est en attente est destiné à la Machine à laquelle votre téléphone était connecté au moment de sa création. Si votre téléphone est maintenant connecté à une autre Machine, la montre supprime ces éléments et vous l’indique au lieu de les envoyer à cette autre Machine.
