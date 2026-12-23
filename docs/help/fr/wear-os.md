---
title: Application Wear OS pour montre
area: getting-started
summary: Ajoutez des tâches à la voix, obtenez des réponses instantanées, échangez avec The Machine, enregistrez des notes de réunion et écoutez toute la journée depuis une montre Wear OS (expérimental).
covers: wear-os
code: machine/app/wear.py, voice_labels.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day, robot, watch face
translated: b275977e07c3c42d
---
L’application compagnon Wear OS est incluse avec [The Machine pour Android](mobile-app.md) sur Google Play (Wear OS 4 et versions ultérieures). Elle utilise la session déjà ouverte sur votre téléphone Android associé. Aucun jumelage ni connexion supplémentaire n’est nécessaire sur la montre.

Votre Machine ne stocke jamais son adresse, ses cookies ni ses identifiants sur la montre. Chaque requête passe de la montre à l’application du téléphone par la couche de données Wearable de Google, puis le téléphone communique avec votre Machine.

## Configuration

1. Installez The Machine sur votre téléphone Android depuis Google Play, puis connectez-vous.
2. Ouvrez Google Play sur votre montre Wear OS et installez The Machine sous Applications sur votre téléphone.
3. Vos tâches arrivent automatiquement depuis votre téléphone, sans ouvrir l’application. En attendant les premières tâches, la montre affiche **Mise à jour…**.
4. Facultatif : ajoutez la tuile **Ajouter une tâche**, la tuile **Discussion**, la tuile **Tâches**, la complication de cadran **Tâches** et la tuile **The Machine** (la petite Machine, ci-dessous).

## Ajouter une tâche à la voix

**Ajouter une tâche** est le premier bouton de l’écran principal de la montre et possède sa propre tuile. Appuyez dessus et dites ce qu’il faut faire. La montre vous écoute immédiatement. Quand vous avez fini de parler, votre Machine ajoute une tâche, comme avec **Nouvelle tâche** dans l’application. **Ajoutée** affiche son titre. Pendant quelques minutes, **Annuler** permet de la supprimer comme si elle n’avait jamais été ajoutée. Pour saisir du texte, appuyez sur **Clavier**. La montre vous demande l’autorisation d’utiliser le micro la première fois.

Si votre téléphone n’est pas à proximité, la montre garde la tâche et l’envoie à votre Machine lorsque votre téléphone revient.

## Réponses instantanées

Définissez The Machine comme application d’assistant numérique de votre montre, maintenez le bouton enfoncé et posez votre question. Quelques questions courantes reçoivent une réponse en une seconde environ, à partir des tâches et réunions déjà présentes sur votre montre, sans appel à l’IA :

- « Qu’y a-t-il sur ma liste ? » : le nombre de tâches dans **Pour vous**, puis les trois premières.
- « Quelle est la prochaine tâche ? » : la première tâche de **Pour vous**.
- « Y a-t-il quelque chose d’urgent ? » : les tâches à échéance aujourd’hui ou en retard.
- « Quand est ma prochaine réunion ? » : la prochaine réunion dans les 24 heures, et son horaire.
- « Ajoute … à ma liste » ou « Rappelle-moi de… » : ajoute une tâche, comme **Ajouter une tâche**.

La montre reconnaît ces demandes dans sa propre langue. Touchez une tâche dans la réponse pour l’ouvrir, ou appuyez sur **Discussion** pour continuer. Toute autre question démarre immédiatement **Discussion**. Posez-la à nouveau à cet endroit. Les mêmes demandes prononcées dans **Ajouter une tâche** obtiennent une réponse au lieu de créer une tâche.

## Parler en direct depuis votre poignet

Appuyez sur **Discussion** sur l’écran principal ou sur la tuile **Discussion**, ou posez une autre question à l’assistant en maintenant le bouton enfoncé, pour démarrer la discussion complète dans la barre latérale. Elle parcourt **Pour vous** élément par élément, lit et modifie les brouillons, met des tâches en attente, les marque comme faites, ajoute des tâches, recherche des personnes, des projets, des réunions et des promesses, se souvient des échanges précédents et prend en charge les demandes « faire » et « signaler un bug ». Consultez [Parler en direct](talk-live.md#on-your-watch).

Quand une autre application ouvre The Machine, la discussion attend que vous appuyiez sur **Discussion**.

Ouvrez une tâche sur la montre et appuyez sur **Discussion** pour parler uniquement de cette tâche (jusqu’à 10 minutes ; la discussion dans la barre latérale dure jusqu’à 30 minutes, avec un compte à rebours pendant la dernière minute).

Le son passe par le micro et le haut-parleur de la montre, ou par les écouteurs Bluetooth connectés, le cas échéant, et transite par votre téléphone Android associé. Parlez pour interrompre. Le micro de la montre est actif uniquement lorsque **En direct** est affiché et que le son n’est pas coupé. L’audio n’est jamais enregistré. Une activité en cours maintient la discussion même écran éteint. Dites au revoir pour y mettre fin.

Si la connexion avec votre téléphone est momentanément interrompue, la montre affiche **Reconnexion…** puis reprend la même discussion. Si une discussion est déjà ouverte sur votre ordinateur, la montre propose **L’arrêter et commencer ici**.

L’envoi à la voix suit les mêmes règles que sur votre Machine : le brouillon entier est lu à voix haute (destinataires, Cc, Cci, objet, fichiers et texte), seul un oui sans ambiguïté déclenche l’envoi, **Annuler** lance un compte à rebours sur l’écran de la montre et à la voix, et les brouillons trop longs attendent que vous utilisiez l’écran de votre téléphone ou de votre ordinateur.

La montre n’affiche pas les brouillons et ne les marque pas comme lus. Vous pouvez les lire sur votre téléphone ou votre ordinateur.

## Tâches à votre poignet

Ajoutez la complication **Tâches** à votre cadran pour voir combien de tâches attendent dans **Pour vous**. Le nombre est le même que celui affiché dans **Pour vous** dans l’application. Touchez-le pour ouvrir l’application sur la montre. La tuile **Tâches** affiche les trois premiers titres, et l’application de la montre liste tous les éléments de **Pour vous**, dans l’ordre de l’application. Les demandes provenant de votre Fleet et les tâches au-delà des 100 premières restent sur votre téléphone. La liste indique leur nombre à la fin.

Touchez une tâche pour lire son titre, son résumé sur une ligne et son échéance (« Échéance demain », « Échéance jeu. »), puis appuyez sur **Discussion**, **Marquer comme fait** ou **Mettre en attente**. Il n’y a pas de bouton Envoyer directement sur la montre. L’envoi se fait uniquement après lecture et confirmation dans Discussion, ou depuis votre téléphone ou votre ordinateur.

Pour économiser la batterie, la montre ne vérifie jamais les mises à jour à intervalles réguliers. Votre téléphone transmet les tâches mises à jour lorsque votre Machine envoie une mise à jour, après une action et toutes les 15 minutes lorsqu’une montre est associée, même si l’application du téléphone est fermée. Si vous ouvrez l’application, la tuile ou la complication et que les tâches datent de plus longtemps, la montre demande à votre téléphone les dernières tâches.

## La petite Machine

Ajoutez la tuile **The Machine** pour voir le robot de votre Machine à votre poignet. Son visage à LED indique son état : calme avec le nombre d’éléments qui nécessitent votre attention, parfois en train de réfléchir lorsqu’elle travaille sur une tâche **Faire**, joyeuse quand tout est terminé, ou endormie lorsque votre téléphone est déconnecté ou n’a pas encore répondu. Touchez-la pour ouvrir l’application sur la montre.

Si elle s’endort parce que votre téléphone n’a pas répondu, elle réessaie automatiquement et se réveille dès que votre téléphone répond. Vous n’avez pas besoin d’ouvrir l’application.

Sur les autres cadrans, notre complication s’appelle **Tâches**. Elle indique le nombre d’éléments qui nécessitent votre attention et fonctionne sur tous les cadrans.

### Cadran The Machine

Sous Wear OS 6, l’application de la montre propose son propre cadran. Il apparaît dans la liste des cadrans lorsque vous installez l’application, mais votre cadran ne change pas sans votre accord. Pour l’utiliser, appuyez sur **Utiliser le cadran The Machine** en bas de l’application de la montre, ou maintenez le cadran actuel appuyé et choisissez **The Machine**. Wear OS vous demande une fois si l’application peut changer votre cadran. Si vous refusez, choisissez-le dans la liste.

Le bouton apparaît uniquement si vous n’utilisez pas encore ce cadran.

Le cadran affiche l’heure et la date, la petite Machine au centre avec un badge indiquant ce qui nécessite votre attention, ainsi que le niveau de batterie en bas. The Machine fait partie du cadran, ce n’est pas une complication que vous pouvez remplacer. Touchez-la pour ouvrir l’application de la montre. Elle se réjouit quand tout est terminé, puis se repose pour économiser la batterie.

Tant qu’un élément nécessite votre attention, chaque fois que vous regardez votre montre, elle fait autre chose pendant environ trois secondes : elle salue, regarde autour d’elle, s’étire ou lit. Le matin, elle prend un café. Tard le soir, elle bâille. Le week-end, elle écoute de la musique ou arrose une plante. Lorsqu’il ne reste qu’une ou deux tâches, elle se balance. Parfois, elle vous réserve une surprise.

Quand votre Machine travaille sur une tâche **Faire**, environ une fois sur trois ou quatre, elle apparaît plutôt en train de travailler : elle tape, réfléchit ou lit le journal. Le nombre de tâches reste affiché. Elle s’arrête lorsque le travail est terminé, ou au bout de 10 minutes si cela prend plus longtemps.

Vous pouvez choisir ce qui s’affiche dans les deux anneaux latéraux : ils indiquent d’abord la météo (ou le nombre de pas si aucune météo n’est disponible) et votre fréquence cardiaque. Maintenez le cadran appuyé et appuyez sur **Personnaliser** pour les modifier. Touchez un anneau pour ouvrir son application. L’anneau de fréquence cardiaque ouvre l’application correspondante de votre montre.

Sur l’écran toujours allumé, le cadran devient gris et s’assombrit : pas de lumière, de couleur ni de mouvement. La petite Machine garde son humeur et sa pose, avec son nombre de tâches, ou reste joyeuse ou endormie. L’heure, la batterie, les anneaux et le nombre de tâches continuent de se mettre à jour.

## Enregistrer des notes de réunion

Appuyez sur **Enregistrer une réunion** sur la montre (ou sur la tuile **Discussion**). Un rappel s’affiche pour vous inviter à prévenir les personnes présentes que l’enregistrement est activé. L’enregistrement commence uniquement lorsque vous appuyez sur **Démarrer l’enregistrement**.

Pendant l’enregistrement, la montre affiche un chronomètre en direct, les boutons **Mettre en pause** et **Arrêter**, ainsi qu’un indicateur d’activité sur le cadran. L’enregistrement peut durer jusqu’à 2 heures. **Mettre en pause** coupe le micro et arrête le chronomètre. **Reprendre** continue le même enregistrement.

La batterie de la montre s’est épuisée, elle a redémarré ou s’est mise à jour en plein enregistrement ? Les notes sont créées à partir de ce qui a été enregistré jusque-là, jusqu’à la dernière demi-minute, lorsque la montre est rallumée et proche de votre téléphone. Ouvrez The Machine sur la montre pour envoyer l’enregistrement immédiatement.

L’audio est transmis à votre téléphone par segments de 30 secondes. Votre Machine le transcrit comme pour la [saisie vocale](voice-input.md), l’associe à la réunion de l’Agenda qui se déroule au même moment, puis rédige des notes et des tâches de suivi. Si plusieurs réunions se chevauchent, une réunion avec d’autres personnes est prioritaire sur une réunion en solo. Une réunion avec un lien Zoom, Meet ou Teams est prioritaire sur une réunion sans lien. Si aucune réunion ne correspond clairement, les notes sont enregistrées comme les vôtres.

Lorsque les notes sont prêtes, votre téléphone et votre montre affichent **Notes prêtes**. Une tâche intitulée **Notes de votre enregistrement de 14:02** (ou **Notes de** suivi du nom de la réunion) contient le résumé complet. Appuyez sur **Lire les notes** pour l’ouvrir. Les prochaines étapes que personne d’autre n’a prises en charge vous sont attribuées.

L’audio est supprimé de la montre et du téléphone dès que votre Machine confirme avoir reçu chaque segment. Aucune donnée n’est transmise à des tiers, à l’exception du fournisseur d’IA configuré pour votre Machine.

## Écouter toute la journée

Cette fonctionnalité expérimentale est désactivée par défaut. Pour l’activer, utilisez `"wear_listen_all_day": true` dans les `config.json` de votre Machine. Elle n’est proposée nulle part ailleurs. L’écran principal de la montre affiche alors **Écouter toute la journée**.

Pendant l’écoute, **Écoute toute la journée** apparaît en haut de l’écran principal avec un point rouge, et une icône d’activité s’affiche sur le cadran. Appuyez une fois pour mettre l’écoute en pause et couper le micro. **Arrêter l’écoute** met fin à l’écoute.

La montre ne conserve que les voix : des sons ayant la tonalité d’une personne qui parle, avec une tonalité qui varie comme celle d’une voix. Chaque séquence de parole, qui se termine après une minute de silence ou au bout de 10 minutes, est envoyée à votre Machine. Si elle survient pendant une réunion de l’Agenda, elle est ajoutée aux notes de cette réunion.

Les autres séquences sont conservées discrètement sous forme de conversations. Les séquences espacées de quelques minutes ou moins sont regroupées dans une même conversation, avec une seule transcription et un seul ensemble de notes. Elles alimentent la recherche, votre Graph et la mémoire, comme vos autres sources, mais ne créent pas de tâche « Notes de votre enregistrement ». Seul un véritable suivi devient une tâche, par exemple une promesse que vous avez faite ou une demande qui vous a été adressée. La conversation en est la source.

Les silences, les bruits comme des froissements, des pas ou la circulation, les bourdonnements réguliers comme ceux d’un ventilateur ou d’un réfrigérateur, et les sons brefs ne quittent jamais la montre. C’est aussi le cas des séquences où l’on entend très peu de voix et de la musique presque ininterrompue, comme beaucoup de chansons pop. Les voix provenant d’une télévision ou accompagnées d’une musique de fond discrète sont conservées. Les voix sur une musique presque aussi forte risquent de ne pas l’être. L’audio de chaque séquence est supprimé de la montre et du téléphone dès que votre Machine l’a reçu.

Après une mise à jour de l’application, un redémarrage de la montre ou un arrêt de l’application par la montre pour économiser de la mémoire, Android ne permet pas à une application de réactiver le micro automatiquement. La montre affiche alors **Écoute arrêtée après une mise à jour** (ou après un redémarrage) sur le cadran et dans les notifications. Appuyez une fois pour reprendre l’écoute. Si vous l’avez mise en pause ou arrêtée, elle le reste et aucun message ne s’affiche.

Un micro ouvert consomme de la batterie. Quand il n’y a pas de bruit, la montre n’écoute donc que par intermittence : une demi-seconde toutes les 5 secondes, avec le micro désactivé et la montre en veille entre les périodes d’écoute. Dès qu’elle détecte un son qui pourrait être une voix, le micro reste activé jusqu’à la fin de la séquence. Les deux ou trois premières secondes d’une conversation sont donc généralement manquantes, parfois jusqu’à environ 5 secondes. De toute façon, les remarques brèves n’étaient pas conservées.

Le micro se désactive aussi automatiquement si la montre n’est pas à votre poignet, ou si le mode Coucher ou le mode Cinéma est activé. L’écran principal affiche alors **Montre retirée : micro coupé** ou **Mode Coucher : micro coupé**. L’écoute reprend automatiquement lorsque la montre est de nouveau à votre poignet. Certaines montres n’indiquent pas aux applications qu’elles ont été retirées.

Pour réduire les coûts d’envoi, la montre compresse l’audio à environ un dixième de sa taille (avec une application mobile à jour) et l’envoie par lots toutes les quelques minutes plutôt que toutes les 30 secondes. Elle l’envoie immédiatement lorsqu’elle est en charge. Les notes arrivent donc quelques minutes plus tard.

Une deuxième fonctionnalité expérimentale, `"listen_richer_notes": true`, enrichit les notes. Une séquence est associée uniquement à une réunion à laquelle vous allez assister, jamais à une réunion que vous avez refusée, à celle d’un collègue sur un agenda partagé auquel vous ne participez pas, ni à un bloc de concentration. Si la réunion dispose de sa propre transcription, depuis Google Meet, Zoom ou une autre application de réunion, les notes sont rédigées à partir de cette transcription une fois la réunion terminée.

Lorsqu’elle est activée, une conversation hors réunion reçoit un titre court qui en indique le sujet, au lieu de « Conversation ».

Une troisième fonctionnalité expérimentale, `"listen_voice_labels": true`, indique qui a dit quoi. Votre Machine distingue elle-même les personnes qui parlent : vos interventions sont indiquées par « Vous », celles des autres par « Intervenant 2 », « Intervenant 3 », etc. Les notes attribuent chaque promesse à la personne qui l’a faite. Si les invités de la réunion ou un nom prononcé à voix haute permettent d’identifier clairement les personnes, les notes utilisent leur nom.

Votre Machine apprend à reconnaître votre voix uniquement à partir de vos saisies vocales. Utilisez cette fonction pendant environ une minute au total pour commencer. Les données apprises restent sur votre Machine. Dans **Paramètres**, **Général**, **Votre voix**, **Supprimer**, vous pouvez les effacer. Les autres voix ne sont conservées que pendant le traitement d’une séquence, jamais enregistrées, et aucun son n’est envoyé hors de votre Machine à cette fin. Les étiquettes peuvent parfois être erronées, surtout pour les remarques brèves.

Sous **Arrêter l’écoute**, la montre affiche la consommation par heure après 15 minutes, puis le niveau de batterie au début de l’écoute et maintenant. Le temps passé sur le chargeur n’est pas comptabilisé. La mesure repart de zéro lorsque vous retirez la montre du chargeur. Après l’arrêt, la dernière mesure reste affichée. Prévenez les personnes autour de vous lorsque l’écoute est activée.

## Quand votre téléphone est absent

Si votre téléphone n’est pas à proximité, la montre affiche **Téléphone non connecté**. La **Discussion** en direct nécessite le téléphone et ne démarre qu’une fois la connexion rétablie. Les actions comme **Ajouter une tâche**, **Marquer comme fait**, **Mettre en attente** et les enregistrements de réunion restent dans la file d’attente privée de la montre. Ils sont envoyés automatiquement lorsque votre téléphone se reconnecte. Si votre Machine est injoignable, ils restent dans la file et de nouvelles tentatives sont effectuées.

Un enregistrement en attente d’envoi n’est jamais supprimé automatiquement. **Enregistrer une réunion** l’affiche avec les options **Envoyer maintenant** et **Supprimer**.

Tous les éléments en attente sont associés à la Machine à laquelle votre téléphone était connecté lorsque vous les avez créés. Si votre téléphone est maintenant connecté à une autre Machine, la montre les supprime et vous le signale au lieu de les envoyer à cette autre Machine.
