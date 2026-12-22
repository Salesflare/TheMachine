---
title: Application Wear OS
area: getting-started
summary: Ajoutez des tâches à la voix, obtenez des réponses instantanées, parlez à The Machine, enregistrez des notes de réunion et écoutez toute la journée (expérimental) depuis une montre Wear OS.
covers: wear-os
code: machine/app/wear.py, voice_labels.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day, robot, watch face
translated: 56b8edaedfccd616
---
L’application Wear OS est incluse avec [The Machine pour Android](mobile-app.md) sur Google Play (Wear OS 4 et versions ultérieures). Elle utilise la connexion déjà établie sur votre téléphone Android associé, sans association ni connexion distincte sur la montre.

La montre ne stocke jamais l’adresse, les cookies ni les identifiants de votre Machine. Chaque requête passe de la montre à l’application du téléphone via la couche de données Wearable de Google, puis le téléphone communique avec votre Machine.

## Configuration

1. Installez The Machine sur votre téléphone Android depuis Google Play, puis connectez-vous.
2. Ouvrez Google Play sur votre montre Wear OS et installez The Machine depuis la section Applications sur votre téléphone.
3. Vos tâches arrivent automatiquement depuis votre téléphone, sans avoir à ouvrir l’application sur celui-ci. En attendant les premières tâches, la montre affiche **Mise à jour…**.
4. Facultatif : ajoutez la tuile **Ajouter une tâche**, la tuile **Parler**, la tuile **Tâches**, la complication de cadran **Tâches** et la tuile **The Machine** (la petite Machine, ci-dessous).

## Ajouter une tâche à la voix

**Ajouter une tâche** est le premier bouton de l’écran principal de la montre et possède sa propre tuile. Appuyez dessus et dites ce qu’il faut faire. La montre écoute aussitôt. Quand vous avez fini de parler, votre Machine l’ajoute comme tâche, comme avec **Nouvelle tâche** dans l’application. **Ajoutée** affiche son titre. Pendant quelques minutes, **Annuler** permet de la supprimer comme si elle n’avait jamais été ajoutée. Pour saisir du texte, appuyez sur **Clavier**. La montre vous demande l’autorisation d’utiliser le micro la première fois.

Si votre téléphone n’est pas à proximité, la montre conserve la tâche et l’envoie à votre Machine quand votre téléphone est de nouveau là.

## Réponses instantanées

Définissez The Machine comme application d’assistant numérique de votre montre, maintenez le bouton enfoncé et posez votre question. La montre répond à quelques demandes courantes en environ une seconde, à partir des tâches et des réunions déjà présentes sur la montre, sans faire appel à l’IA :

- « Qu’y a-t-il sur ma liste ? » : le nombre de tâches dans **Pour vous**, puis les trois premières.
- « Quelle est la prochaine tâche ? » : la première tâche de **Pour vous**.
- « Y a-t-il quelque chose d’urgent ? » : les tâches à échéance aujourd’hui ou en retard.
- « Quelle est ma prochaine réunion ? » : la prochaine réunion dans les 24 heures, avec son heure.
- « Ajoute … à ma liste » ou « Rappelle-moi de … » : ajoute une tâche, comme avec **Ajouter une tâche**.

La montre reconnaît ces demandes dans sa propre langue. Appuyez sur une tâche dans la réponse pour l’ouvrir, ou sur **Parler** pour continuer. Toute autre question lance directement **Parler**. Posez-la de nouveau dans cette vue. Si vous prononcez les mêmes demandes dans **Ajouter une tâche**, la montre répond au lieu d’ajouter une tâche.

## Parler en direct depuis votre poignet

Appuyez sur **Parler** sur l’écran principal ou sur la tuile **Parler**, ou posez une autre question à l’assistant en maintenant le bouton enfoncé, pour lancer la conversation complète dans la barre latérale. Elle parcourt **Pour vous** élément par élément, lit et modifie les brouillons, met des éléments en attente, les marque comme faits, ajoute des tâches, recherche des personnes, des projets, des réunions et des promesses, se souvient des conversations précédentes et prend en charge les commandes « fais-le » et « signaler un bug ». Consultez [Parler en direct](talk-live.md#on-your-watch).

Si une autre application ouvre The Machine, la conversation attend que vous appuyiez sur **Parler**.

Ouvrez une tâche sur la montre et appuyez sur **Parler** pour discuter uniquement de cette tâche (jusqu’à 10 minutes ; la conversation dans la barre latérale dure jusqu’à 30 minutes, avec un compte à rebours pendant la dernière minute).

Le son est capté par le micro et diffusé par le haut-parleur de la montre, ou par des écouteurs Bluetooth connectés, le cas échéant. Il transite par votre téléphone Android associé. Parlez par-dessus pour interrompre. Le micro de la montre est activé uniquement lorsque **En direct** est affiché et que le son n’est pas coupé. Le son n’est jamais stocké. Une activité en cours permet de poursuivre la conversation écran éteint. Dites au revoir pour y mettre fin.

Si la connexion à votre téléphone est brièvement interrompue, la montre affiche **Reconnexion…** et reprend la même conversation. Si la conversation est déjà ouverte sur votre ordinateur, la montre propose **Y mettre fin et commencer ici**.

L’envoi à la voix suit les mêmes règles que sur votre Machine : le brouillon entier est lu à voix haute (destinataires, Cc, Cci, objet, fichiers et texte), seul un oui sans ambiguïté déclenche l’envoi, **Annuler** lance un compte à rebours sur l’écran de la montre et à la voix, et les brouillons trop longs attendent que vous utilisiez l’écran de votre téléphone ou de votre ordinateur.

La montre n’affiche pas les brouillons et ne les marque pas comme lus. Vous pouvez les lire vous-même sur votre téléphone ou votre ordinateur.

## Les tâches à votre poignet

Ajoutez la complication **Tâches** à votre cadran pour voir le nombre de tâches dans **Pour vous** : c’est le même nombre que celui affiché dans l’application. Appuyez dessus pour ouvrir l’application sur la montre. La tuile **Tâches** affiche les trois premiers titres, et l’application sur la montre répertorie tous les éléments de **Pour vous**, dans le même ordre que dans l’application. Les demandes de votre Fleet et les tâches au-delà des 100 premières restent sur votre téléphone. La liste indique leur nombre total à la fin.

Appuyez sur une tâche pour lire son titre, son résumé en une ligne et son échéance (« Échéance demain », « Échéance jeu. »), puis appuyez sur **Parler**, **Marquer comme fait** ou **Mettre en attente**. La montre ne propose pas de bouton Envoyer directement. L’envoi se fait uniquement après lecture et confirmation dans Parler, ou depuis votre téléphone ou votre ordinateur.

Pour économiser la batterie, la montre ne vérifie jamais les mises à jour à intervalles réguliers. Le téléphone envoie les nouvelles tâches lorsque votre Machine envoie une mise à jour, après une action et toutes les 15 minutes tant qu’une montre est associée, même si l’application du téléphone est fermée. Si vous ouvrez l’application de la montre, la tuile ou la complication alors que les tâches datent de plus longtemps, la montre demande à votre téléphone de récupérer les dernières tâches.

## La petite Machine

Ajoutez la tuile **The Machine** pour voir le robot de votre Machine à votre poignet. Son visage à LED indique son état : calme avec le nombre d’éléments qui nécessitent votre attention, occupée lorsqu’elle prépare des tâches pour lesquelles vous avez appuyé sur **Faire**, heureuse quand tout est fait, endormie tant que votre téléphone ne s’est pas connecté. Appuyez dessus pour ouvrir l’application sur la montre.

Sur les autres cadrans, notre complication s’appelle **Tâches**. Elle indique le nombre d’éléments qui nécessitent votre attention et fonctionne sur tous les cadrans.

### Cadran The Machine

Avec Wear OS 6, l’application de la montre inclut son propre cadran. Il apparaît dans la liste des cadrans lorsque l’application est installée, mais votre cadran ne change pas sans votre accord. Pour l’utiliser, appuyez sur **Utiliser le cadran The Machine** en bas de l’application de la montre, ou maintenez le cadran actuel appuyé et choisissez **The Machine**. Wear OS vous demande une fois si l’application peut changer votre cadran. Si vous avez refusé, choisissez-le directement dans la liste.

Le bouton s’affiche uniquement tant que ce cadran n’est pas le vôtre.

Le cadran affiche l’heure et la date, la petite Machine au centre avec un badge indiquant ce qui nécessite votre attention, et le niveau de batterie en bas. The Machine fait partie du cadran, ce n’est pas une complication que vous pouvez remplacer. Appuyez dessus pour ouvrir l’application de la montre. The Machine vous salue quand vous levez le poignet, s’active lorsqu’elle prépare des tâches et se réjouit quand tout est fait, puis se repose après environ 15 secondes pour économiser la batterie.

Vous pouvez choisir les deux anneaux sur les côtés : ils affichent par défaut la météo (ou le nombre de pas en l’absence de météo) et le rythme cardiaque. Maintenez le cadran appuyé, puis appuyez sur **Personnaliser** pour les modifier. Appuyez sur un anneau pour ouvrir l’application correspondante. Celui du rythme cardiaque ouvre l’application de suivi du rythme cardiaque de votre montre.

En mode toujours activé, le cadran devient gris et s’assombrit : il n’y a ni lueur, ni couleur, ni mouvement. L’heure, la batterie, les anneaux et le nombre de tâches continuent de se mettre à jour.

## Enregistrer des notes de réunion

Appuyez sur **Enregistrer une réunion** sur la montre (ou sur la tuile **Parler**). Un rappel à l’écran vous indique d’informer les participants que l’enregistrement est activé. L’enregistrement ne commence que lorsque vous appuyez sur **Commencer l’enregistrement**.

Pendant l’enregistrement, la montre affiche un chronomètre en direct, les boutons **Mettre en pause** et **Arrêter**, ainsi qu’un indicateur d’activité sur le cadran. L’enregistrement peut durer jusqu’à 2 heures. **Mettre en pause** coupe le micro et arrête le chronomètre. **Reprendre** continue le même enregistrement.

La batterie de la montre est tombée à plat, elle a redémarré ou a installé une mise à jour en cours d’enregistrement ? Les notes seront générées à partir de ce qui a été enregistré jusque-là (jusqu’à la dernière demi-minute), dès que la montre sera rallumée et à proximité de votre téléphone. Ouvrez The Machine sur la montre pour les envoyer immédiatement.

Le son est transmis à votre téléphone par segments de 30 secondes. Votre Machine le transcrit comme pour la [saisie vocale](voice-input.md), le rattache à la réunion de l’agenda qui a lieu au même moment, puis rédige les notes de réunion et les tâches de suivi. Lorsque plusieurs réunions se chevauchent, une réunion avec d’autres personnes passe avant une réunion à laquelle vous participez seul, et une réunion avec un lien Zoom, Meet ou Teams passe avant une réunion sans lien. Si aucune réunion ne correspond clairement, les notes sont enregistrées comme étant les vôtres.

Lorsque les notes sont prêtes, votre téléphone et votre montre affichent **Notes prêtes**. Une tâche intitulée **Notes de votre enregistrement de 14:02** (ou **Notes de** suivi du nom de la réunion) contient le résumé complet, et **Lire les notes** permet de les ouvrir. Toute étape suivante dont personne d’autre ne s’est chargé vous revient.

Le son est supprimé de la montre et du téléphone dès que votre Machine confirme avoir reçu chaque segment. Aucune donnée n’est envoyée à des tiers en dehors du fournisseur d’IA configuré pour votre Machine.

## Écouter toute la journée

Cette fonction expérimentale est désactivée par défaut. Activez-la vous-même avec `"wear_listen_all_day": true` dans les `config.json` de votre Machine. Elle n’est proposée nulle part ailleurs. Une fois activée, la montre affiche **Écouter toute la journée** sur son écran principal.

Pendant l’écoute, **Écoute toute la journée** apparaît en premier sur l’écran principal, avec un point rouge, et le cadran affiche l’icône d’activité. Appuyez une fois pour mettre l’écoute en pause et couper le micro. **Arrêter l’écoute** met fin à l’écoute.

La montre ne conserve que les voix : les sons dont la hauteur correspond à celle d’une personne qui parle et varie comme une voix. Chaque séquence de parole, qui se termine après une minute de silence ou au bout de 10 minutes, est envoyée à votre Machine. Une séquence qui a lieu pendant une réunion de l’agenda est ajoutée aux notes de cette réunion.

Les autres séquences sont conservées discrètement sous forme de conversations : celles qui sont séparées de quelques minutes ou moins sont regroupées dans une même conversation, avec une seule transcription et un seul ensemble de notes. Elles alimentent la recherche, votre Graph et la mémoire, comme vos autres sources, mais ne créent pas de tâche « Notes de votre enregistrement ». Seul un véritable suivi devient une tâche, par exemple une promesse que vous avez faite ou une demande qu’on vous a adressée. La conversation est indiquée comme source.

Les silences, les bruits comme le froissement, les pas ou la circulation, les ronronnements continus comme ceux d’un ventilateur ou d’un réfrigérateur, et les sons brefs ne quittent jamais la montre. C’est aussi le cas des séquences où l’on entend peu de voix et de la musique qui s’interrompt rarement, comme beaucoup de chansons pop. Les conversations devant la télévision ou avec de la musique en fond sonore sont conservées. En revanche, celles où la musique est presque aussi forte peuvent ne pas l’être. Le son de chaque séquence est supprimé de la montre et du téléphone dès que votre Machine le reçoit.

Après une mise à jour de l’application, un redémarrage de la montre ou un arrêt par la montre pour économiser de la mémoire, Android ne permet pas à une application de réactiver le micro automatiquement. La montre affiche alors **Écoute arrêtée après une mise à jour** (ou après un redémarrage) sur le cadran et dans les notifications. Appuyez une fois pour reprendre l’écoute. Si vous l’avez mise en pause ou arrêtée, elle le reste et aucun message ne s’affiche.

Un micro activé consomme de la batterie. Quand tout est calme, la montre échantillonne donc le son : une demi-seconde d’écoute toutes les 5 secondes, avec le micro coupé et la montre en veille entre chaque échantillon. Dès qu’elle détecte un son qui pourrait être une voix, le micro reste activé jusqu’à la fin de la séquence. Les 2 ou 3 premières secondes d’une conversation sont donc généralement manquées, parfois jusqu’à environ 5 secondes. De toute façon, les remarques brèves n’étaient pas conservées.

Le micro se coupe aussi automatiquement lorsque la montre n’est pas à votre poignet, ou qu’elle est en mode coucher ou en mode cinéma. L’écran principal affiche alors **Hors du poignet : micro désactivé** ou **Mode coucher : micro désactivé**. L’écoute reprend automatiquement lorsque vous remettez la montre à votre poignet. Certaines montres n’indiquent pas aux applications qu’elles ont été retirées.

Pour réduire les frais d’envoi, la montre compresse le son pour le réduire à environ un dixième de sa taille (avec une application mobile à jour), puis l’envoie par lots toutes les quelques minutes plutôt que toutes les 30 secondes, ou immédiatement lorsqu’elle est en charge. Les notes arrivent donc quelques minutes plus tard.

Une deuxième fonction expérimentale, `"listen_richer_notes": true`, enrichit les notes. Une séquence est rattachée uniquement à une réunion à laquelle vous allez participer, jamais à une réunion que vous avez déclinée, à celle d’un collègue inscrite dans un agenda partagé auquel vous ne participez pas, ni à un bloc de concentration. Si cette réunion possède sa propre transcription, depuis Google Meet, Zoom ou une autre application de réunion, les notes sont rédigées à partir de cette transcription une fois la réunion terminée.

Lorsque cette fonction est activée, une conversation en dehors d’une réunion reçoit un titre court qui décrit son sujet, au lieu de « Conversation ».

Une troisième fonction expérimentale, `"listen_voice_labels": true`, indique qui a dit quoi. Votre Machine distingue elle-même les personnes qui parlent : vos interventions apparaissent sous « Vous », celles des autres sous « Intervenant 2 », « Intervenant 3 », etc. Les notes attribuent chaque promesse à la personne qui l’a faite. Si les invités de la réunion ou un nom prononcé à voix haute permettent de l’identifier clairement, les notes utilisent le nom.

Votre Machine apprend à reconnaître votre voix uniquement à partir de vos propres saisies vocales. Utilisez cette fonction pendant environ une minute au total pour commencer. Les données apprises restent sur votre Machine. Dans **Paramètres**, **Général**, **Votre voix**, appuyez sur **Supprimer** pour les effacer. Les autres voix ne sont conservées que pendant le traitement d’une séquence, jamais enregistrées, et aucun son ne quitte votre Machine à cette fin. Il peut arriver que les voix soient mal attribuées, surtout pour les remarques brèves.

Sous **Arrêter l’écoute**, la montre affiche la consommation par heure après 15 minutes d’écoute, puis le niveau de batterie au début de l’écoute et le niveau actuel. Le temps passé sur le chargeur ne compte pas : la mesure recommence lorsque vous retirez la montre du chargeur. Une fois l’écoute arrêtée, la dernière mesure reste affichée. Prévenez les personnes autour de vous lorsque l’écoute est activée.

## Lorsque votre téléphone n’est pas à proximité

Si votre téléphone n’est pas à proximité, la montre affiche **Téléphone non connecté**. **Parler** en direct nécessite le téléphone et ne démarre pas avant sa reconnexion. Les actions comme **Ajouter une tâche**, **Marquer comme fait** et **Mettre en attente**, ainsi que les extraits d’enregistrement des réunions, restent en attente sur la montre en privé et sont envoyés automatiquement lorsque votre téléphone se reconnecte. Si votre Machine est inaccessible, ils restent en attente et une nouvelle tentative est effectuée.

Un enregistrement en attente d’envoi n’est jamais supprimé automatiquement. **Enregistrer une réunion** l’affiche avec les options **Envoyer maintenant** et **Supprimer**.

Tout ce qui est en attente est destiné à la Machine à laquelle votre téléphone était connecté au moment de sa création. Si votre téléphone est maintenant connecté à une autre Machine, la montre supprime les éléments en attente et vous en informe, au lieu de les envoyer à cette autre Machine.
