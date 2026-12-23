---
title: Application Wear OS
area: getting-started
summary: Ajoutez des tâches à la voix, obtenez des réponses instantanées, parlez à The Machine, enregistrez des notes de réunion et écoutez toute la journée depuis une montre Wear OS (expérimental).
covers: wear-os
code: machine/app/wear.py, voice_labels.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day, robot, watch face
translated: f0720e7bb5b379dc
---
L’application Wear OS est incluse avec [The Machine pour Android](mobile-app.md) sur Google Play (Wear OS 4 et versions ultérieures). Elle utilise la session ouverte sur votre téléphone Android associé. Aucun jumelage ni aucune connexion distincte ne sont nécessaires sur la montre.

La montre ne conserve jamais l’adresse de votre Machine, vos cookies ni vos identifiants. Chaque requête passe de la montre à l’application du téléphone par le biais de la couche de données Wearable de Google, puis le téléphone communique avec votre Machine.

## Configuration

1. Installez The Machine sur votre téléphone Android depuis Google Play, puis connectez-vous.
2. Ouvrez Google Play sur votre montre Wear OS et installez The Machine depuis la section Applications sur votre téléphone.
3. Vos tâches arrivent automatiquement depuis votre téléphone, sans que vous ayez à ouvrir l’application sur celui-ci. En attendant les premières tâches, la montre affiche **Mise à jour…**.
4. Facultatif : ajoutez les tuiles **Ajouter une tâche**, **Parler** et **Tâches**, la complication de cadran **Tâches** et la tuile **The Machine** (la petite Machine, ci-dessous).

## Ajouter une tâche à la voix

**Ajouter une tâche** est le premier bouton de l’écran principal de la montre et possède sa propre tuile. Appuyez dessus et dites ce qu’il faut faire. La montre écoute immédiatement. Quand vous avez fini de parler, votre Machine ajoute l’élément comme tâche, comme le fait **Nouvelle tâche** dans l’application. **Ajoutée** affiche son titre. Pendant quelques minutes, **Annuler** permet de la supprimer comme si elle n’avait jamais été ajoutée. Pour saisir du texte, appuyez sur **Clavier**. La première fois, la montre vous demande l’autorisation d’utiliser le micro.

Si votre téléphone n’est pas à proximité, la montre conserve la tâche et l’envoie à votre Machine dès que votre téléphone est de nouveau à portée.

## Réponses instantanées

Définissez The Machine comme application d’assistance numérique de votre montre, maintenez le bouton enfoncé, puis posez votre question. La montre répond à quelques questions courantes en une seconde environ, à partir des tâches et réunions déjà présentes sur votre montre, sans faire appel à l’IA :

- « Qu’y a-t-il sur ma liste ? » : le nombre de tâches dans **Pour vous**, ainsi que les trois premières.
- « Quelle est la prochaine tâche ? » : la première tâche de **Pour vous**.
- « Y a-t-il quelque chose d’urgent ? » : les tâches à échéance aujourd’hui ou en retard.
- « Quelle est ma prochaine réunion ? » : votre prochaine réunion dans les 24 heures à venir et son heure.
- « Ajoute … à ma liste » ou « Rappelle-moi de… » : ajoute une tâche, comme le fait **Ajouter une tâche**.

La montre reconnaît ces demandes dans sa propre langue. Touchez une tâche dans la réponse pour l’ouvrir, ou appuyez sur **Parler** pour continuer. Toute autre question lance immédiatement **Parler**. Posez-la de nouveau à cet endroit. Si vous dites les mêmes demandes dans **Ajouter une tâche**, la montre y répond au lieu de les ajouter comme tâches.

## Parler en direct depuis votre poignet

Appuyez sur **Parler** sur l’écran principal ou sur la tuile **Parler**, ou posez une autre question à l’assistant en maintenant le bouton enfoncé, pour lancer la conversation complète Talk dans la barre latérale. Elle parcourt **Pour vous** élément par élément, lit et modifie les brouillons, met les éléments en attente, les marque comme faits, ajoute des tâches, recherche des personnes, des projets, des réunions et des promesses, se souvient de vos conversations précédentes et comprend les demandes « fais-le » et « signaler un bug ». Consultez [Parler en direct](talk-live.md#on-your-watch).

Quand une autre application ouvre The Machine, Talk attend que vous appuyiez sur **Parler**.

Ouvrez une tâche sur la montre et appuyez sur **Parler** pour parler uniquement de cette tâche (jusqu’à 10 minutes ; la conversation dans la barre latérale dure jusqu’à 30 minutes, avec un compte à rebours pendant la dernière minute).

Le son passe par le micro et le haut-parleur de la montre, ou par les écouteurs Bluetooth connectés, le cas échéant, et est transmis par votre téléphone Android associé. Parlez pour interrompre la conversation. Le micro de la montre est actif uniquement lorsque **En direct** est affiché et que le son n’est pas coupé. L’audio n’est jamais enregistré. Une activité en cours permet à Talk de continuer lorsque l’écran est éteint. Dites au revoir pour mettre fin à la conversation.

Si la connexion avec votre téléphone est interrompue momentanément, la montre affiche **Reconnexion…**, puis reprend la même conversation Talk. Si Talk est déjà ouvert sur votre ordinateur, la montre vous propose **L’arrêter et commencer ici**.

L’envoi à la voix suit les mêmes règles que sur votre Machine : le brouillon complet est lu à voix haute (destinataires, Cc, Cci, objet, fichiers et texte), seul un oui sans équivoque déclenche l’envoi, **Annuler** affiche un compte à rebours sur l’écran de la montre et à la voix, et les brouillons trop longs attendent que vous utilisiez l’écran de votre téléphone ou de votre ordinateur.

La montre n’affiche pas les brouillons et ne les marque pas comme lus. Vous pouvez les consulter sur votre téléphone ou votre ordinateur.

## Tâches au poignet

Ajoutez la complication **Tâches** au cadran de votre montre pour voir le nombre de tâches dans **Pour vous**. C’est le même nombre que celui affiché dans l’application sous **Pour vous**. Touchez-le pour ouvrir l’application sur la montre. La tuile **Tâches** affiche les trois premiers titres, et l’application de la montre répertorie tous les éléments de **Pour vous** dans le même ordre que l’application. Les demandes de votre Fleet et les tâches au-delà des 100 premières restent sur votre téléphone. La liste indique combien il en reste.

Touchez une tâche pour lire son titre, son résumé en une ligne et son échéance (« Échéance demain », « Échéance jeu. »), puis appuyez sur **Parler**, **Marquer comme fait** ou **Mettre en attente**. La montre ne comporte pas de bouton d’envoi direct. L’envoi se fait uniquement par la lecture et la confirmation dans Talk, ou depuis votre téléphone ou votre ordinateur.

Pour économiser la batterie, la montre ne vérifie jamais les mises à jour à intervalles réguliers. Votre téléphone envoie les tâches actualisées lorsque votre Machine envoie une mise à jour, après une action et toutes les 15 minutes lorsqu’une montre est associée, même si l’application du téléphone est fermée. Si vous ouvrez l’application de la montre, la tuile ou la complication alors que les tâches datent de plus longtemps, la montre demande à votre téléphone de lui envoyer les dernières tâches.

## La petite Machine

Ajoutez la tuile **The Machine** pour voir le robot de votre Machine à votre poignet. Son visage à LED indique comment les choses se passent : calme, avec le nombre d’éléments qui nécessitent votre attention ; elle réfléchit de temps en temps lorsqu’elle travaille sur une tâche **Faire** ; elle est contente quand tout est terminé ; elle dort si vous êtes déconnecté sur votre téléphone ou si celui-ci n’a pas encore répondu. Touchez-la pour ouvrir l’application de la montre.

Si elle s’endort parce que votre téléphone n’a pas répondu, elle réessaie automatiquement et se réveille dès que votre téléphone répond. Vous n’avez pas besoin d’ouvrir l’application.

Sur les autres cadrans, notre complication s’appelle **Tâches**. Elle affiche le nombre d’éléments qui nécessitent votre attention et fonctionne sur tous les cadrans.

### Cadran The Machine

Sous Wear OS 6, l’application de la montre inclut son propre cadran. Celui-ci apparaît dans la liste des cadrans lorsque l’application est installée, mais le cadran actuel ne change pas tant que vous ne l’avez pas choisi. Pour l’utiliser, appuyez sur **Utiliser le cadran The Machine** en bas de l’application de la montre, ou maintenez le cadran actuel enfoncé et choisissez **The Machine**. Wear OS vous demande une fois si l’application peut changer votre cadran. Si vous refusez, choisissez-le dans la liste.

Le bouton s’affiche uniquement tant que ce cadran n’est pas le vôtre.

Le cadran affiche l’heure et la date, la petite Machine au centre avec un badge indiquant ce qui nécessite votre attention, et le niveau de batterie en bas. The Machine fait partie du cadran : ce n’est pas une complication que vous pouvez remplacer. Touchez-la pour ouvrir l’application de la montre. Elle se réjouit quand tout est terminé, puis se repose pour économiser la batterie.

Quand quelque chose nécessite votre attention, elle adopte une pose à la fois et bouge légèrement lorsque vous regardez votre montre : elle fait signe, lit, s’étire, boit un café ou écoute de la musique. Elle change de pose toutes les trois minutes. En fin de soirée, elle bâille et reste dans des poses calmes. Le week-end, un papillon lui rend visite.

Quand votre Machine travaille sur une tâche **Faire**, elle se met de temps en temps au travail : elle tape, réfléchit ou lit le journal. Le nombre reste affiché. Elle s’arrête quand le travail est terminé, ou au bout de 10 minutes si l’exécution dure plus longtemps.

Vous pouvez choisir ce qui s’affiche dans les deux anneaux sur les côtés. Au départ, ils affichent la météo (ou le nombre de pas s’il n’y a pas de météo) et votre fréquence cardiaque. Maintenez le cadran enfoncé et appuyez sur **Personnaliser** pour les modifier. Touchez un anneau pour ouvrir l’application correspondante. L’anneau de fréquence cardiaque ouvre l’application de fréquence cardiaque de votre montre.

Lorsque l’écran permanent est activé, le cadran devient gris et sombre : il n’y a ni lumière, ni couleur, ni mouvement. La petite Machine conserve sa pose et son humeur : calme avec son compteur, en train de se réjouir ou endormie. L’heure, la batterie, les anneaux et le nombre de tâches continuent de s’actualiser.

## Enregistrer des notes de réunion

Appuyez sur **Enregistrer une réunion** sur la montre (ou sur la tuile **Parler**). Un rappel vous indique de prévenir les personnes présentes que l’enregistrement est activé. L’enregistrement ne commence que lorsque vous appuyez sur **Démarrer l’enregistrement**.

Pendant l’enregistrement, la montre affiche un chronomètre en direct, les boutons **Mettre en pause** et **Arrêter**, ainsi qu’un indicateur d’activité sur le cadran. L’enregistrement peut durer jusqu’à 2 heures. **Mettre en pause** désactive le micro et arrête le chronomètre. **Reprendre** continue le même enregistrement.

La batterie de la montre s’est épuisée, elle a redémarré ou a installé une mise à jour en cours d’enregistrement ? Les notes seront créées à partir de l’enregistrement effectué jusque-là, jusqu’à la dernière demi-minute, une fois la montre rallumée et près de votre téléphone. Ouvrez The Machine sur la montre pour les envoyer immédiatement.

L’audio est transmis à votre téléphone par clips de 30 secondes. Votre Machine le transcrit comme pour la [saisie vocale](voice-input.md), l’associe à la réunion de l’agenda qui se déroule au même moment et rédige des notes de réunion et des tâches de suivi. Si plusieurs réunions se chevauchent, une réunion avec d’autres personnes passe avant une réunion en tête-à-tête, et une réunion avec un lien Zoom, Meet ou Teams passe avant une réunion sans lien. Si aucune réunion ne correspond clairement, les notes sont enregistrées à titre personnel.

Une fois les notes prêtes, votre téléphone et votre montre affichent **Notes prêtes**. Une tâche intitulée **Notes de votre enregistrement de 14:02** (ou **Notes de** suivie du nom de la réunion) contient le résumé complet. Appuyez sur **Lire les notes** pour les ouvrir. Toute prochaine étape que personne d’autre n’a prise en charge vous revient.

L’audio est supprimé de la montre et du téléphone dès que votre Machine confirme la réception de chaque clip. Rien n’est transmis à des tiers en dehors du fournisseur d’IA configuré pour votre Machine.

## Écouter toute la journée

Il s’agit d’une expérience désactivée par défaut, que vous pouvez activer vous-même avec `"wear_listen_all_day": true` dans les `config.json` de votre Machine. Cette option n’est proposée nulle part ailleurs. Une fois activée, l’écran principal de la montre affiche **Écouter toute la journée**.

Pendant l’écoute, **Écoute toute la journée** apparaît en premier sur l’écran principal, avec un point rouge. Le cadran affiche également une icône d’activité. Appuyez une fois pour mettre l’écoute en pause et désactiver le micro. **Arrêter l’écoute** met fin à l’écoute.

La montre ne conserve que les voix : les sons dont la hauteur correspond à celle d’une personne qui parle, et varie comme le fait une voix. Chaque séquence de parole, qui se termine après une minute de silence ou au bout de 10 minutes, est envoyée à votre Machine. Si elle a lieu pendant une réunion dans l’agenda, elle est ajoutée aux notes de cette réunion.

Les autres séquences sont conservées discrètement sous forme de conversations. Les séquences séparées par quelques minutes ou moins sont regroupées dans une même conversation, avec une transcription et un ensemble de notes. Elles alimentent la recherche, votre Graph et la mémoire, comme vos autres sources, mais ne créent pas de tâche « Notes de votre enregistrement ». Seul un vrai suivi devient une tâche, par exemple une promesse que vous avez faite ou une demande qui vous a été adressée. La conversation est indiquée comme source.

Les silences, les bruits comme le froissement, les pas ou la circulation, les bourdonnements continus comme ceux d’un ventilateur ou d’un réfrigérateur, ainsi que les sons brefs ne quittent jamais la montre. Il en va de même pour les séquences où l’on entend très peu de voix et pour la musique qui s’interrompt rarement, comme de nombreuses chansons pop. Les conversations entendues à la télévision ou avec de la musique douce en arrière-plan sont conservées. Celles qui se déroulent sur une musique presque aussi forte ne le sont pas forcément. L’audio de chaque séquence est supprimé de la montre et du téléphone une fois reçu par votre Machine.

Après une mise à jour de l’application, un redémarrage de la montre ou un arrêt de l’application par la montre pour libérer de la mémoire, Android n’autorise pas une application à réactiver le micro automatiquement. La montre affiche alors **Écoute interrompue après une mise à jour** (ou après un redémarrage) sur le cadran et dans les notifications. Appuyez une fois pour reprendre l’écoute. Si vous l’avez mise en pause ou arrêtée, elle reste dans cet état et aucun message ne s’affiche.

Un micro actif consomme de la batterie. Quand la montre ne détecte aucun son, elle échantillonne donc le son : elle écoute pendant une demi-seconde toutes les 5 secondes, avec le micro désactivé et la montre en veille entre ces périodes. Dès qu’elle détecte un son qui pourrait être une voix, le micro reste actif jusqu’à la fin de la séquence. Les 2 ou 3 premières secondes d’une conversation sont donc généralement manquées, parfois jusqu’à environ 5 secondes. De toute façon, les remarques brèves n’étaient jamais conservées.

Le micro se désactive également automatiquement lorsque la montre n’est pas à votre poignet, en mode coucher ou en mode cinéma. L’écran principal affiche alors **Montre retirée : micro désactivé** ou **Mode coucher : micro désactivé**. L’écoute reprend automatiquement lorsque la montre est de nouveau à votre poignet. Certaines montres n’indiquent pas aux applications qu’elles ont été retirées.

Pour réduire les coûts d’envoi, la montre compresse l’audio pour le ramener à environ un dixième de sa taille (avec une application à jour sur le téléphone) et l’envoie par lots toutes les quelques minutes, au lieu de toutes les 30 secondes. Elle l’envoie immédiatement lorsqu’elle est en charge. Les notes arrivent donc quelques minutes plus tard.

Une deuxième expérience, `"listen_richer_notes": true`, enrichit les notes. Une séquence est associée uniquement à une réunion à laquelle vous allez participer : jamais à une réunion que vous avez déclinée, à celle d’un collègue sur un agenda partagé auquel vous ne participez pas, ni à un créneau de concentration. Si la réunion possède sa propre transcription, issue de Google Meet, Zoom ou d’une autre application de réunion, les notes sont rédigées à partir de celle-ci une fois la réunion terminée.

Lorsque cette option est activée, une conversation qui n’a pas lieu pendant une réunion reçoit un titre bref indiquant son sujet, au lieu de « Conversation ».

Une troisième expérience, `"listen_voice_labels": true`, indique qui a dit quoi. Votre Machine distingue elle-même les personnes qui parlent : vos interventions sont indiquées par « Vous », et celles des autres par « Intervenant 2 », « Intervenant 3 », etc. Les notes attribuent chaque promesse à la personne qui l’a faite. Lorsque les invités de la réunion ou un nom prononcé à voix haute permettent de l’identifier clairement, les notes utilisent ce nom.

Votre Machine apprend à reconnaître votre voix uniquement à partir de votre saisie vocale. Commencez par l’utiliser pendant environ une minute au total. Les informations apprises restent sur votre Machine. Pour les effacer, ouvrez **Paramètres**, **Général**, **Votre voix**, puis appuyez sur **Supprimer**. Les autres voix ne sont conservées que pendant le traitement d’une séquence, jamais enregistrées. Aucun audio ne quitte votre Machine à cette fin. Les étiquettes peuvent parfois être erronées, surtout pour les remarques brèves.

Sous **Arrêter l’écoute**, la montre affiche la consommation par heure après 15 minutes, puis le niveau de batterie au début de l’écoute et maintenant. Le temps passé sur le chargeur n’est pas pris en compte. La mesure recommence lorsque vous retirez la montre du chargeur. Après l’arrêt de l’écoute, la dernière mesure reste affichée. Prévenez les personnes autour de vous lorsque l’écoute est activée.

## Quand votre téléphone n’est pas à proximité

Si votre téléphone n’est pas à proximité, la montre affiche **Téléphone non connecté**. La conversation **Parler** en direct nécessite le téléphone et ne démarre pas tant qu’il n’est pas reconnecté. Les actions comme **Ajouter une tâche**, **Marquer comme fait**, **Mettre en attente** et les clips de réunion enregistrés restent en attente sur la montre, en privé, et sont envoyés automatiquement dès que votre téléphone se reconnecte. Si votre Machine est inaccessible, ils restent en attente et la montre réessaie.

Un enregistrement en attente d’envoi n’est jamais supprimé automatiquement. **Enregistrer une réunion** l’affiche avec les options **Envoyer maintenant** et **Supprimer**.

Tous les éléments en attente sont destinés à la Machine à laquelle votre téléphone était connecté lorsque vous les avez créés. Si votre téléphone est maintenant connecté à une autre Machine, la montre les supprime et vous l’indique au lieu de les envoyer à cette autre Machine.
