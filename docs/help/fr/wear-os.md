---
title: Application Wear OS
area: getting-started
summary: Ajoutez des tâches à la voix, obtenez des réponses instantanées, parlez à The Machine, enregistrez des notes de réunion et écoutez toute la journée (expérimental) depuis une montre Wear OS.
covers: wear-os
code: machine/app/wear.py, voice_labels.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day, robot, watch face
translated: 8d6665e21140dd3c
---
L’application compagnon Wear OS est fournie avec [The Machine pour Android](mobile-app.md) sur Google Play (Wear OS 4 et versions ultérieures). Elle utilise la session déjà ouverte sur votre téléphone Android associé, sans association ni connexion distincte sur la montre.

Votre Machine ne stocke jamais son adresse, ses cookies ni ses identifiants sur la montre. Chaque requête passe de la montre à l’application du téléphone via le Wearable Data Layer de Google, puis le téléphone communique avec votre Machine.

## Configuration

1. Installez The Machine sur votre téléphone Android depuis Google Play et connectez-vous.
2. Ouvrez Google Play sur votre montre Wear OS et installez The Machine depuis la section Apps sur votre téléphone.
3. Vos tâches arrivent automatiquement depuis votre téléphone, sans que vous ayez à ouvrir l’application. En attendant les premières tâches, la montre affiche **Mise à jour…**.
4. Facultatif : ajoutez les tuiles **Ajouter une tâche**, **Parler** et **Tâches**, la complication **Tâches** au cadran et la tuile **The Machine** (la petite Machine, ci-dessous).

## Ajouter une tâche à la voix

**Ajouter une tâche** est le premier bouton de l’écran principal de la montre et dispose de sa propre tuile. Appuyez dessus et dites ce qu’il faut faire : la montre vous écoute immédiatement. Quand vous avez fini de parler, votre Machine ajoute une tâche, comme avec **Nouvelle tâche** dans l’application. **Ajoutée** affiche son titre. Pendant quelques minutes, **Annuler** la supprime comme si elle n’avait jamais été ajoutée. Pour saisir du texte, appuyez sur **Clavier**. La première fois, la montre vous demande l’autorisation d’utiliser le micro.

Si votre téléphone n’est pas à proximité, la montre conserve la tâche et l’envoie à votre Machine lorsque votre téléphone revient.

## Réponses instantanées

Définissez The Machine comme assistant numérique de votre montre, puis maintenez le bouton enfoncé et posez votre question. Quelques questions courantes obtiennent une réponse en environ une seconde, à partir des tâches et des réunions déjà sur votre montre, sans appel à l’IA :

- « Qu’y a-t-il sur ma liste ? » : le nombre de tâches dans **Pour vous**, puis les trois premières.
- « Quelle est la prochaine tâche ? » : la première tâche dans **Pour vous**.
- « Y a-t-il quelque chose d’urgent ? » : les tâches à échéance aujourd’hui ou en retard.
- « Quelle est ma prochaine réunion ? » : la prochaine réunion dans les 24 heures, et son heure.
- « Ajoute … à ma liste » ou « Rappelle-moi de… » : ajoute une tâche, comme **Ajouter une tâche**.

La montre reconnaît ces questions dans sa propre langue. Appuyez sur une tâche dans la réponse pour l’ouvrir, ou sur **Parler** pour continuer. Toute autre question lance immédiatement **Parler** : posez-la à nouveau là. Si vous posez les mêmes questions avec **Ajouter une tâche**, la montre y répond au lieu de créer une tâche.

## Parler en direct depuis votre poignet

Appuyez sur **Parler** sur l’écran principal ou sur la tuile **Parler**, ou posez une autre question à l’assistant en maintenant le bouton enfoncé, pour lancer la conversation complète dans la barre latérale. Elle parcourt **Pour vous** élément par élément, lit et modifie les brouillons, met des tâches en attente, les marque comme faites, en ajoute, recherche des personnes, des projets, des réunions et des promesses, se souvient des conversations précédentes et comprend les commandes « fais-le » et « signaler un bug ». Consultez [Parler en direct](talk-live.md#on-your-watch).

Quand une autre application ouvre The Machine, la conversation attend que vous appuyiez sur **Parler**.

Ouvrez une tâche sur la montre et appuyez sur **Parler** pour discuter uniquement de cette tâche (jusqu’à 10 minutes ; la conversation dans la barre latérale dure jusqu’à 30 minutes et affiche un compte à rebours pendant la dernière minute).

Le son est capté par le micro et diffusé par le haut-parleur de la montre, ou par des écouteurs Bluetooth connectés si vous en avez. Il transite par votre téléphone Android associé. Parlez pendant la lecture pour l’interrompre. Le micro de la montre est actif uniquement lorsque la conversation est **En direct** et que le son n’est pas coupé. L’audio n’est jamais stocké. Une activité en cours permet à la conversation de continuer écran éteint. Dites au revoir pour y mettre fin.

Si la connexion à votre téléphone est momentanément interrompue, la montre affiche **Reconnexion…** et reprend la même conversation. Si la conversation est déjà ouverte sur votre ordinateur, la montre propose **L’arrêter et commencer ici**.

L’envoi à la voix suit les mêmes règles que votre Machine : le brouillon entier est lu à voix haute (destinataires, Cc, Cci, objet, fichiers et texte), seul un oui sans ambiguïté déclenche l’envoi, **Annuler** affiche un compte à rebours sur l’écran de la montre et à la voix, et les brouillons trop longs attendent que vous utilisiez votre téléphone ou votre ordinateur.

La montre n’affiche pas les brouillons et ne les marque pas comme lus. Vous pouvez les lire vous-même sur votre téléphone ou votre ordinateur.

## Tâches au poignet

Ajoutez la complication **Tâches** au cadran de votre montre pour voir le nombre de tâches dans **Pour vous** : le nombre affiché est le même que dans l’application. Appuyez dessus pour ouvrir l’application sur la montre. La tuile **Tâches** affiche les titres des trois premières tâches, et l’application sur la montre affiche toutes celles de **Pour vous**, dans le même ordre que l’application. Les demandes de votre Fleet et les tâches au-delà des 100 premières restent sur votre téléphone. La liste indique combien il en reste.

Appuyez sur une tâche pour lire son titre, son résumé en une ligne et sa date d’échéance (« Échéance demain », « Échéance jeu. »), puis appuyez sur **Parler**, **Marquer comme fait** ou **Mettre en attente**. La montre ne propose pas de bouton Envoyer direct : l’envoi se fait uniquement depuis Parler, après lecture et confirmation, ou depuis votre téléphone ou votre ordinateur.

Pour économiser la batterie, la montre ne vérifie jamais les mises à jour à intervalles réguliers. Le téléphone envoie les nouvelles tâches lorsque votre Machine transmet une mise à jour, après une action et toutes les 15 minutes lorsqu’une montre est associée, même si l’application du téléphone est fermée. Si les tâches affichées sur la montre, dans la tuile ou dans la complication datent de plus longtemps, leur ouverture demande au téléphone de les actualiser.

## La petite Machine

Ajoutez la tuile **The Machine** pour voir le robot de votre Machine à votre poignet. Son visage lumineux indique son état : calme avec un compte des éléments qui requièrent votre attention, réfléchissant de temps en temps pendant qu’il exécute une action **Faire**, joyeux quand tout est fait, endormi lorsque la session de votre téléphone est déconnectée ou qu’il n’a pas encore répondu. Appuyez dessus pour ouvrir l’application sur la montre.

Si la petite Machine s’endort parce que votre téléphone n’a pas répondu, elle réessaie automatiquement et se réveille dès que votre téléphone répond. Vous n’avez pas besoin d’ouvrir l’application.

Sur les autres cadrans, notre complication s’appelle **Tâches** : elle affiche le nombre d’éléments qui requièrent votre attention et fonctionne sur tous les cadrans.

### Cadran The Machine

Sous Wear OS 6, l’application de la montre propose son propre cadran. Il apparaît dans la liste des cadrans lorsque l’application est installée, mais votre cadran ne change pas sans votre intervention. Pour l’utiliser, appuyez sur **Utiliser le cadran The Machine** en bas de l’application de la montre, ou maintenez votre cadran appuyé et choisissez **The Machine**. Wear OS vous demande une fois si l’application peut changer votre cadran. Si vous refusez, choisissez-le dans la liste.

Le bouton apparaît uniquement tant que ce cadran n’est pas le vôtre.

Le cadran affiche l’heure et la date, la petite Machine au centre avec un badge indiquant ce qui requiert votre attention, et le niveau de batterie en bas. The Machine fait partie du cadran et ne peut pas être remplacée par une complication. Appuyez dessus pour ouvrir l’application sur la montre. Elle se réjouit quand tout est fait, puis se repose pour économiser la batterie.

Quand quelque chose requiert votre attention, elle bouge lorsque vous regardez votre montre : elle vous salue, lit, s’étire ou jongle. À votre prochain regard, elle reprend là où elle en était. Elle boit un café le matin, bâille tard le soir et, le week-end, écoute de la musique ou arrose une plante.

Quand votre Machine exécute une action **Faire**, elle travaille de temps en temps : elle tape au clavier, réfléchit ou lit le journal. Le compte reste affiché. Elle s’arrête quand le travail est terminé ou après 10 minutes si l’exécution dure plus longtemps.

Vous pouvez choisir ce qui s’affiche dans les deux anneaux sur les côtés. Ils indiquent au départ la météo (ou le nombre de pas s’il n’y a pas de météo) et votre fréquence cardiaque. Maintenez le cadran appuyé et appuyez sur **Personnaliser** pour les modifier. Appuyez sur un anneau pour ouvrir l’application correspondante. L’anneau de fréquence cardiaque ouvre l’application de fréquence cardiaque de votre montre.

Lorsque l’écran reste allumé, le cadran devient gris et sombre : pas de lumière, de couleur ni de mouvement. La petite Machine garde son humeur : calme avec son compte, joyeuse ou endormie. L’heure, la batterie, les anneaux et le nombre de tâches continuent de s’actualiser.

## Enregistrer des notes de réunion

Appuyez sur **Enregistrer une réunion** sur la montre (ou sur la tuile **Parler**). Un rappel à l’écran vous invite à prévenir les personnes présentes que l’enregistrement est activé. L’enregistrement commence uniquement lorsque vous appuyez sur **Démarrer l’enregistrement**.

Pendant l’enregistrement, la montre affiche un chronomètre en direct, les boutons **Mettre en pause** et **Arrêter**, ainsi qu’un indicateur d’activité sur le cadran. L’enregistrement peut durer jusqu’à 2 heures. **Mettre en pause** désactive le micro et arrête le chronomètre. **Reprendre** continue le même enregistrement.

La batterie de la montre est tombée à plat, elle a redémarré ou s’est mise à jour pendant l’enregistrement ? Les notes sont créées à partir de ce qui a été enregistré jusque-là (jusqu’à la dernière demi-minute), une fois que la montre est rallumée et à proximité de votre téléphone. Ouvrez The Machine sur la montre pour envoyer l’enregistrement immédiatement.

L’audio est transmis à votre téléphone par segments de 30 secondes. Votre Machine le transcrit comme pour la [saisie vocale](voice-input.md), l’associe à la réunion de l’agenda qui a lieu au même moment, puis rédige des notes de réunion et des tâches de suivi. Si plusieurs réunions se chevauchent, celle avec d’autres personnes passe avant celle où vous êtes seul. Une réunion avec un lien Zoom, Meet ou Teams passe avant une réunion sans lien. Si aucune réunion ne correspond clairement, les notes sont enregistrées comme les vôtres.

Quand les notes sont prêtes, votre téléphone et votre montre affichent **Notes prêtes**. Une tâche **Notes de votre enregistrement de 14:02** (ou **Notes de** suivi du nom de la réunion) contient leur résumé complet. Appuyez sur **Lire les notes** pour l’ouvrir. Une prochaine étape dont personne d’autre ne s’est chargé vous est attribuée.

L’audio est supprimé de la montre et du téléphone dès que votre Machine confirme la réception de chaque segment. Aucune donnée n’est transmise à des tiers autres que le fournisseur d’IA configuré pour votre Machine.

## Écouter toute la journée

Cette fonctionnalité expérimentale est désactivée par défaut. Activez-la vous-même avec `"wear_listen_all_day": true` dans les `config.json` de votre Machine. Elle n’est proposée nulle part ailleurs. L’écran principal de la montre affiche alors **Écouter toute la journée**.

Pendant l’écoute, **Écoute toute la journée** apparaît en premier sur l’écran principal, avec un point rouge. Le cadran affiche aussi son icône d’activité. Appuyez une fois pour mettre l’écoute en pause et désactiver le micro. **Arrêter l’écoute** met fin à l’écoute.

La montre ne conserve que les voix : les sons dont la tonalité est celle d’une personne qui parle et varie comme une voix. Chaque séquence de parole, qui se termine après une minute de silence ou au bout de 10 minutes, est envoyée à votre Machine. Une séquence enregistrée pendant une réunion de l’agenda est ajoutée aux notes de cette réunion.

Le reste est conservé discrètement comme des conversations : les séquences séparées de quelques minutes ou moins sont réunies dans une même conversation, avec une seule transcription et un seul ensemble de notes. Elles alimentent la recherche, votre Graph et la mémoire, comme vos autres sources, mais ne créent pas de tâche « Notes de votre enregistrement ». Seul un véritable suivi devient une tâche, par exemple une promesse que vous avez faite ou une demande qu’on vous a adressée, avec la conversation comme source.

Le silence, les bruits tels que des froissements, des pas ou la circulation, les sons continus comme un ventilateur ou un réfrigérateur et les sons brefs ne quittent jamais la montre. Il en va de même pour une séquence où l’on entend à peine une voix ou de la musique qui s’interrompt rarement, comme beaucoup de musique pop. Les conversations entendues à la télévision ou avec de la musique en fond sonore sont conservées. Celles qui se déroulent sur une musique presque aussi forte peuvent ne pas l’être. L’audio de chaque séquence est supprimé de la montre et du téléphone dès que votre Machine l’a reçu.

Après une mise à jour de l’application, un redémarrage de la montre ou un arrêt de l’application par la montre pour économiser la mémoire, Android ne permet pas à l’application de réactiver le micro automatiquement. La montre affiche alors **Écoute arrêtée après une mise à jour** (ou après un redémarrage) sur le cadran et dans les notifications. Appuyez une fois pour reprendre l’écoute. Si vous l’avez mise en pause ou arrêtée, elle le reste et aucun message ne s’affiche.

Un micro actif consomme de la batterie. Quand tout est calme, la montre ne fait donc qu’un échantillonnage : elle écoute pendant une demi-seconde toutes les 5 secondes, puis désactive le micro et se met en veille entre chaque écoute. Dès qu’elle détecte un son qui pourrait être une voix, le micro reste activé jusqu’à la fin de la séquence. Les 2 ou 3 premières secondes d’une conversation sont donc généralement manquantes, parfois jusqu’à environ 5 secondes. Les remarques brèves n’étaient de toute façon jamais conservées.

Le micro se désactive aussi automatiquement lorsque la montre n’est pas à votre poignet, ou en mode coucher ou en mode cinéma. L’écran principal affiche alors **Hors du poignet : micro désactivé** ou **Mode coucher : micro désactivé**. L’écoute reprend automatiquement lorsque vous remettez la montre. Toutes les montres n’indiquent pas aux applications quand elles sont retirées.

Pour réduire le coût de l’envoi, la montre compresse l’audio à environ un dixième de sa taille (avec une application de téléphone à jour) et l’envoie par lots toutes les quelques minutes, plutôt que toutes les 30 secondes. Les lots sont envoyés immédiatement lorsque la montre est en charge. Les notes arrivent donc quelques minutes plus tard.

Une deuxième fonctionnalité expérimentale, `"listen_richer_notes": true`, enrichit les notes. Une séquence est associée uniquement à une réunion à laquelle vous comptez participer : jamais à une réunion que vous avez refusée, à une réunion d’un collègue dans un agenda partagé auquel vous ne participez pas, ni à un bloc de concentration. Si cette réunion dispose de sa propre transcription, créée par Google Meet, Zoom ou une autre application de réunion, les notes sont rédigées à partir de celle-ci après la réunion.

Lorsque cette fonctionnalité est activée, une conversation en dehors d’une réunion reçoit un titre court indiquant son sujet, au lieu de « Conversation ».

Une troisième fonctionnalité expérimentale, `"listen_voice_labels": true`, indique qui a dit quoi. Votre Machine distingue elle-même les personnes qui parlent : vos interventions sont indiquées par « Vous », celles des autres par « Intervenant 2 », « Intervenant 3 », etc. Les notes attribuent chaque promesse à la personne qui l’a faite. Si les invités de la réunion ou un nom prononcé permettent de l’identifier clairement, les notes utilisent ce nom.

Votre Machine apprend à reconnaître votre voix uniquement à partir de vos saisies vocales. Commencez par l’utiliser pendant environ une minute au total. Les informations apprises restent sur votre Machine. **Paramètres**, **Général**, **Votre voix**, **Supprimer** permettent de les effacer. Les autres voix ne sont conservées que pendant le traitement d’une séquence, jamais enregistrées, et aucun fichier audio n’est envoyé hors de votre Machine à cette fin. Les étiquettes peuvent parfois être erronées, surtout pour les remarques brèves.

Sous **Arrêter l’écoute**, la montre affiche la consommation par heure après 15 minutes d’écoute, puis le niveau de batterie au début de l’écoute et le niveau actuel. Le temps passé sur le chargeur n’est pas pris en compte : le calcul recommence lorsque vous retirez la montre du chargeur. Après l’arrêt de l’écoute, la dernière mesure reste affichée. Prévenez les personnes autour de vous lorsque l’écoute est activée.

## Quand votre téléphone est absent

Si votre téléphone n’est pas à proximité, la montre affiche **Téléphone non connecté**. **Parler** en direct nécessite le téléphone et ne démarre pas avant sa reconnexion. Les actions comme **Ajouter une tâche**, **Marquer comme fait**, **Mettre en attente** et les segments de réunions enregistrées restent en attente en privé sur la montre et sont envoyés automatiquement dès que votre téléphone se reconnecte. Si votre Machine est inaccessible, les éléments restent en attente et un nouvel essai est effectué.

Un enregistrement en attente d’envoi n’est jamais supprimé automatiquement. **Enregistrer une réunion** l’affiche avec les options **Envoyer maintenant** et **Supprimer**.

Tous les éléments en attente sont associés à la Machine sur laquelle votre téléphone était connecté au moment où vous les avez créés. Si votre téléphone est maintenant connecté à une autre Machine, la montre les supprime et vous en informe au lieu de les envoyer à cette autre Machine.
