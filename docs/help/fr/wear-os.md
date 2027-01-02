---
title: Application pour montre Wear OS
area: getting-started
summary: Ajoutez des tâches à la voix, obtenez des réponses instantanées, parlez à The Machine, enregistrez des notes de réunion et écoutez toute la journée (expérimental) depuis une montre Wear OS.
covers: wear-os
code: machine/app/wear.py, machine/voice/voice_labels.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day, robot, watch face
translated: 8ba59dca74f71ed5
---
L’application compagnon Wear OS est fournie avec [The Machine pour Android](mobile-app.md) sur Google Play (Wear OS 4 et versions ultérieures). Elle utilise la session ouverte sur votre téléphone Android associé. Aucun jumelage ni aucune connexion distincte ne sont nécessaires sur la montre.

La montre ne stocke jamais l’adresse de votre Machine, vos cookies ni vos identifiants. Chaque requête passe de la montre à l’application sur votre téléphone via la couche de données Wearable de Google, puis le téléphone communique avec votre Machine.

## Configuration

1. Installez The Machine sur votre téléphone Android depuis Google Play, puis connectez-vous.
2. Ouvrez Google Play sur votre montre Wear OS et installez The Machine dans la section Applications sur votre téléphone.
3. Vos tâches sont automatiquement transférées depuis votre téléphone, sans avoir à ouvrir l’application. Tant que les premières tâches ne sont pas arrivées, la montre affiche **Mise à jour…**.
4. Facultatif : ajoutez les tuiles **Ajouter une tâche**, **Parler** et **Tâches**, la complication de cadran **Tâches** et la tuile **The Machine** (la petite Machine, ci-dessous).

## Ajouter une tâche à la voix

**Ajouter une tâche** est le premier bouton de l’écran principal de la montre et dispose de sa propre tuile. Appuyez dessus et dites ce qu’il faut faire. La montre vous écoute immédiatement. Quand vous avez fini de parler, votre Machine ajoute une tâche, comme le bouton **Nouvelle tâche** dans l’application. **Ajoutée** affiche son titre. Pendant quelques minutes, **Annuler** permet de la supprimer comme si elle n’avait jamais été ajoutée. Pour saisir du texte, appuyez sur **Clavier**. La montre demande l’accès au micro la première fois.

Si votre téléphone n’est pas à proximité, la montre conserve la tâche et l’envoie à votre Machine dès que votre téléphone est de nouveau là.

## Réponses instantanées

Définissez The Machine comme assistant numérique de la montre, accessible par un appui prolongé, puis faites un appui prolongé et posez votre question. La montre répond en environ une seconde à quelques questions courantes, à partir des tâches et des réunions déjà présentes sur la montre, sans appel à l’IA :

- « Qu’y a-t-il sur ma liste ? » : le nombre de tâches dans **Pour vous**, ainsi que les trois premières.
- « Quelle est la prochaine tâche ? » : la première tâche dans **Pour vous**.
- « Y a-t-il quelque chose d’urgent ? » : les tâches dont l’échéance est aujourd’hui ou dépassée.
- « Quelle est ma prochaine réunion ? » : la prochaine réunion dans les 24 heures et son heure.
- « Ajoute … à ma liste » ou « Rappelle-moi de… » : ajoute une tâche, comme le bouton **Ajouter une tâche**.

La montre reconnaît ces demandes dans sa propre langue. Appuyez sur une tâche dans la réponse pour l’ouvrir, ou sur **Parler** pour continuer. Toute autre demande lance immédiatement **Parler**. Posez-la à nouveau à cet endroit. Si vous formulez l’une de ces demandes avec **Ajouter une tâche**, la montre y répond au lieu de créer une tâche.

## Parler en direct depuis votre poignet

Appuyez sur **Parler** sur l’écran principal ou sur la tuile **Parler**, ou posez une autre question à l’assistante après un appui prolongé, pour lancer la même conversation vocale que dans [Chat](main-chat.md#talk-with-it).

Les derniers messages du chat s’affichent au-dessus, en plus discret, y compris ce que vous avez écrit dans l’application, Slack ou Telegram. Tournez la couronne pour les lire. Ils sont lus au démarrage de Parler. Les messages reçus ailleurs pendant une conversation vocale s’affichent la fois suivante. À la fin de la conversation vocale, les messages restent affichés jusqu’à ce que vous la fermiez. Une conversation vocale à propos d’une tâche démarre sans ces messages.

Elle parcourt **Pour vous** tâche par tâche, lit et modifie les brouillons, met des tâches en attente, les marque comme faites, ajoute des tâches, recherche des personnes, des projets, des réunions et des promesses, se souvient des conversations précédentes et comprend les demandes « Fais-le » et « Signale un bug ». Voir [Parler en direct](talk-live.md#on-your-watch).

Quand une autre application ouvre The Machine, la conversation attend que vous appuyiez sur **Parler**.

Ouvrez une tâche sur la montre et appuyez sur **Parler** pour parler uniquement de cette tâche (jusqu’à 10 minutes ; une conversation vocale sur tout dure jusqu’à 30 minutes, avec un compte à rebours à la dernière minute).

Le son passe par le micro et le haut-parleur de la montre, ou par des écouteurs Bluetooth connectés, le cas échéant, et est transmis par votre téléphone Android associé. Parlez pour interrompre. Le micro de la montre est activé uniquement lorsque **En direct** est affiché et que le son n’est pas coupé. L’audio n’est jamais stocké. Une activité en cours permet de poursuivre la conversation même lorsque l’écran est éteint. Dites au revoir pour y mettre fin.

Le robot indique à qui est le tour : il vous écoute pendant que vous parlez, parle quand The Machine répond et lit pendant qu’elle cherche quelque chose.

Si la connexion avec votre téléphone est brièvement interrompue ou si le service vocal met fin à l’appel, la montre affiche **Reconnexion…** et reprend la même conversation vocale. Si un brouillon attendait votre accord à la fin de l’appel, il s’ouvre sur la montre avec son bouton **Envoyer**. Si Parler est déjà ouvert sur votre ordinateur, la montre propose **L’arrêter et commencer ici**.

L’envoi à la voix suit les mêmes règles que sur votre Machine : le brouillon entier est lu à voix haute (destinataires, Cc, Cci, objet, fichiers et texte), seul un oui sans ambiguïté permet l’envoi, **Annuler** affiche un compte à rebours sur l’écran de la montre et à la voix, et les brouillons trop longs attendent que vous utilisiez l’écran de votre téléphone ou de votre ordinateur.

La montre n’affiche pas les brouillons et ne les marque pas comme lus. Vous pouvez les lire vous-même sur votre téléphone ou votre ordinateur.

## Tâches au poignet

Ajoutez la complication **Tâches** au cadran pour voir le nombre de tâches dans **Pour vous**. C’est le même nombre que celui affiché dans l’application sous **Pour vous**. Appuyez dessus pour ouvrir l’application sur la montre. La tuile **Tâches** affiche les trois premiers titres, et l’application de la montre liste toutes les tâches de **Pour vous**, dans le même ordre que l’application. Les demandes provenant de votre Fleet et les tâches au-delà des 100 premières restent sur votre téléphone. La liste indique combien il en reste.

Appuyez sur une tâche pour lire son titre, son résumé en une ligne et son échéance (« Échéance : demain », « Échéance : jeu. »), puis appuyez sur **Parler**, **Marquer comme fait** ou **Mettre en attente**. La montre ne dispose pas de bouton Envoyer direct. L’envoi se fait uniquement après lecture et confirmation dans Parler, ou depuis votre téléphone ou votre ordinateur.

Pour économiser la batterie, la montre ne recherche jamais les mises à jour à intervalles réguliers. Votre téléphone envoie les nouvelles tâches quand votre Machine transmet une mise à jour, après une action et toutes les 15 minutes lorsqu’une montre est associée, même si l’application du téléphone est fermée. Si vous ouvrez l’application, la tuile ou la complication alors que les tâches datent de plus de 15 minutes, la montre demande les dernières tâches à votre téléphone.

## La petite Machine

Ajoutez la tuile **The Machine** pour voir le robot de votre Machine à votre poignet. Son visage à LED montre son état : calme avec le nombre de choses qui vous attendent, parfois en train de réfléchir lorsqu’elle travaille sur une tâche **Faire**, joyeuse quand tout est fait, ou endormie lorsque votre téléphone est déconnecté ou n’a pas encore répondu. Appuyez dessus pour ouvrir l’application sur la montre.

Si elle s’endort parce que votre téléphone n’a pas répondu, elle réessaie toute seule et se réveille dès que votre téléphone répond. Pas besoin d’ouvrir l’application.

Sur les autres cadrans, notre complication s’appelle **Tâches**. Elle affiche le nombre de choses qui vous attendent et fonctionne sur tous les cadrans.

### Cadran The Machine

Sous Wear OS 6, l’application de la montre inclut son propre cadran. Il apparaît dans la liste des cadrans après l’installation de l’application, mais votre cadran ne change que si vous le choisissez. Pour l’utiliser, appuyez sur **Utiliser le cadran The Machine** en bas de l’application sur la montre, ou maintenez le doigt sur le cadran et choisissez **The Machine**. Wear OS vous demande une fois si l’application peut changer votre cadran. Si vous avez refusé, choisissez-le dans la liste.

Le bouton s’affiche uniquement tant que ce cadran n’est pas le vôtre.

Le cadran affiche l’heure et la date, la petite Machine au centre avec un badge indiquant ce qui vous attend, et le niveau de batterie en bas. La Machine fait partie du cadran, ce n’est pas une complication que vous pouvez remplacer. Appuyez dessus pour ouvrir l’application sur la montre. Elle se réjouit quand tout est fait, puis se repose pour économiser la batterie.

Tant qu’une tâche vous attend, la Machine adopte une pose à la fois et bouge légèrement quand vous regardez votre montre : elle fait signe, lit, s’étire, boit un café ou écoute de la musique. Elle change de pose toutes les trois minutes. En fin de soirée, elle bâille et reste dans des poses calmes. Le week-end, un papillon passe la voir.

Quand votre Machine travaille sur une tâche **Faire**, elle se met de temps en temps au travail : elle tape, réfléchit ou lit le journal. Le nombre de tâches reste affiché. Elle s’arrête une fois le travail terminé, ou après 10 minutes si l’opération dure plus longtemps.

Vous pouvez choisir ce qu’affichent les deux anneaux sur les côtés. Ils affichent d’abord la météo (ou le nombre de pas s’il n’y a pas de météo) et votre rythme cardiaque. Maintenez le doigt sur le cadran et appuyez sur **Personnaliser** pour les modifier. Appuyez sur un anneau pour ouvrir l’application correspondante. L’anneau du rythme cardiaque ouvre l’application de fréquence cardiaque de votre montre.

Juste après le démarrage de votre montre, l’anneau de droite affiche votre rythme cardiaque ou -- le temps que votre montre charge l’élément choisi. Si vous avez choisi **Vide** à cet endroit, le rythme cardiaque réapparaît au prochain redémarrage de votre montre.

Sur l’écran toujours actif, le cadran devient gris et s’assombrit : pas de lumière, pas de couleur ni de mouvement. La petite Machine conserve sa pose et son humeur : calme avec son nombre, joyeuse ou endormie. L’heure, la batterie, les anneaux et le nombre de tâches continuent de se mettre à jour.

## Enregistrer les notes d’une réunion

Appuyez sur **Enregistrer une réunion** sur la montre (ou sur la tuile **Parler**). Un rappel à l’écran vous invite à informer les participants que l’enregistrement est activé. L’enregistrement ne commence qu’après avoir appuyé sur **Démarrer l’enregistrement**.

Pendant l’enregistrement, la montre affiche un minuteur en direct, les boutons **Mettre en pause** et **Arrêter**, ainsi qu’un indicateur d’activité sur le cadran. L’enregistrement peut durer jusqu’à 2 heures. **Mettre en pause** désactive le micro et arrête le minuteur. **Reprendre** continue le même enregistrement.

La batterie de la montre s’est épuisée, elle a redémarré ou a effectué une mise à jour pendant l’enregistrement ? Les notes sont créées à partir de ce qui a été enregistré jusque-là (jusqu’à la dernière demi-minute), dès que la montre est rallumée et à proximité de votre téléphone. Ouvrez The Machine sur la montre pour les envoyer immédiatement.

L’audio est transmis à votre téléphone par clips de 30 secondes. Votre Machine le transcrit comme pour la [saisie vocale](voice-input.md), l’associe à la réunion de l’agenda qui chevauche l’enregistrement, puis rédige des notes de réunion et des tâches de suivi. Si plusieurs réunions se chevauchent, celle avec d’autres participants passe avant celle où vous êtes seul. Une réunion avec un lien Zoom, Meet ou Teams passe avant une réunion sans lien. Si aucune réunion ne correspond clairement, les notes sont enregistrées comme les vôtres.

Quand les notes sont prêtes, votre téléphone et votre montre affichent **Notes prêtes**. Une tâche **Notes de votre enregistrement de 14:02** (ou **Notes de** suivie du nom de la réunion) contient leur résumé complet, et **Lire les notes** permet de les ouvrir. Toute prochaine étape que personne d’autre n’a prise en charge vous est attribuée. Si vous avez atteint la limite d’utilisation de votre IA, les notes arrivent une fois celle-ci réinitialisée, dans les 3 jours.

L’audio est supprimé de la montre et du téléphone dès que votre Machine confirme avoir reçu chaque clip. Rien n’est transmis à des tiers en dehors du fournisseur d’IA configuré sur votre Machine.

## Écouter toute la journée

Fonction expérimentale, désactivée par défaut. Pour l’activer, utilisez `"wear_listen_all_day": true` dans le fichier `config.json` de votre Machine. Elle n’est proposée nulle part ailleurs. Une fois activée, l’écran principal de la montre affiche **Écouter toute la journée**.

Pendant l’écoute, **Écoute toute la journée** apparaît en premier sur l’écran principal, avec un point rouge, et le cadran affiche son icône d’activité. Appuyez une fois pour mettre l’écoute en pause et désactiver le micro. **Arrêter l’écoute** y met fin.

La montre ne conserve que les voix : les sons dont la tonalité ressemble à celle d’une personne qui parle et varie comme une voix. Chaque séquence de parole, qui se termine après une minute de silence ou au bout de 10 minutes, est envoyée à votre Machine. Une séquence enregistrée pendant une réunion de l’agenda est ajoutée aux notes de cette réunion.

Les autres séquences sont discrètement conservées comme des conversations. Les séquences séparées de quelques minutes ou moins sont réunies dans une même conversation, avec une transcription et un ensemble de notes. Elles alimentent la recherche, votre Graph et la mémoire comme vos autres sources, mais ne créent pas de tâche « Notes de votre enregistrement ». Seul un véritable suivi devient une tâche, par exemple une promesse que vous avez faite ou une demande qui vous a été adressée. La conversation est indiquée comme source.

Chacune apparaît aussi sous forme d’un trait fin dans votre [Agenda](calendar.md#conversations-outside-a-meeting), où vous pouvez l’ouvrir ou la supprimer. Demandez à [Chat](main-chat.md) « De quoi ai-je parlé hier soir ? » pour en obtenir un résumé.

Le silence, les bruits comme les froissements, les pas ou la circulation, les bourdonnements continus comme ceux d’un ventilateur ou d’un réfrigérateur, ainsi que les sons brefs ne quittent jamais la montre. C’est aussi le cas d’une séquence qui ne contient que peu de voix ou de musique qui s’interrompt rarement, comme beaucoup de morceaux pop. Les conversations provenant d’un téléviseur ou accompagnées de musique douce sont conservées. En revanche, celles où la musique est presque aussi forte peuvent ne pas l’être. L’audio de chaque séquence est supprimé de la montre et du téléphone dès que votre Machine l’a reçu.

Après une mise à jour de l’application, un redémarrage de la montre ou un arrêt de l’écoute par la montre pour libérer de la mémoire, Android ne permet pas à une application de réactiver le micro toute seule. La montre affiche alors **Écoute arrêtée après une mise à jour** (ou après un redémarrage) sur le cadran et dans les notifications. Appuyez une fois pour reprendre l’écoute. Si vous l’avez mise en pause ou arrêtée, elle le reste et aucun message ne s’affiche.

Un micro activé consomme de la batterie. Quand il n’y a pas de bruit, la montre n’écoute donc que par intermittence : une demi-seconde toutes les 5 secondes, avec le micro désactivé et la montre en veille entre deux écoutes. Dès qu’elle détecte un son qui pourrait être une voix, le micro reste activé jusqu’à la fin de la séquence. Les 2 ou 3 premières secondes d’une conversation sont donc généralement manquées, parfois jusqu’à environ 5 secondes. Les remarques brèves n’auraient de toute façon pas été conservées.

Le micro se désactive aussi automatiquement quand la montre n’est pas à votre poignet, en mode coucher ou en mode cinéma. L’écran principal affiche alors **Montre retirée : micro désactivé** ou **Mode coucher : micro désactivé**. L’écoute reprend automatiquement quand vous remettez la montre à votre poignet. Certaines montres n’indiquent pas aux applications qu’elles ont été retirées.

Pour que l’envoi consomme moins, la montre compresse l’audio pour le ramener à environ un dixième de sa taille (avec une application à jour sur le téléphone), puis l’envoie par lots toutes les quelques minutes au lieu de toutes les 30 secondes. Elle l’envoie immédiatement lorsqu’elle est en charge. Les notes arrivent donc quelques minutes plus tard.

Une deuxième fonction expérimentale, `"listen_richer_notes": true`, enrichit les notes. Une séquence n’est associée qu’à une réunion à laquelle vous comptez participer, jamais à une réunion que vous avez refusée, à celle d’un collègue dans un agenda partagé auquel vous ne participez pas, ni à un bloc de concentration. Si la réunion dispose de sa propre transcription, depuis Google Meet, Zoom ou une autre application de réunion, les notes sont rédigées à partir de cette transcription une fois la réunion terminée.

Lorsque cette fonction est activée, une conversation qui n’a pas lieu pendant une réunion reçoit un titre court qui en indique le sujet, au lieu de « Conversation ».

Une troisième fonction expérimentale, `"listen_voice_labels": true`, indique qui a dit quoi. Votre Machine distingue elle-même les personnes qui parlent : vos interventions sont indiquées par « Vous », et celles des autres par « Intervenant 2 », « Intervenant 3 », etc. Les notes attribuent chaque promesse à la personne qui l’a faite. Si les invités de la réunion ou un nom prononcé permettent de l’identifier clairement, le nom est utilisé dans les notes.

La fonction apprend à reconnaître votre voix uniquement à partir de vos propres saisies vocales. Commencez par l’utiliser pendant environ une minute au total. Ce qu’elle apprend reste sur votre Machine. Les options **Paramètres**, **Général**, **Votre voix**, **Supprimer** permettent de l’effacer. La voix des autres personnes n’est conservée que pendant le traitement d’une séquence, jamais enregistrée, et aucun audio ne quitte votre Machine à cette fin. Il peut arriver que les personnes soient mal identifiées, surtout lors de remarques brèves.

Sous **Arrêter l’écoute**, la montre affiche la consommation par heure après 15 minutes d’écoute, puis le niveau de batterie au début de l’écoute et le niveau actuel. Le temps passé sur le chargeur n’est pas comptabilisé : la mesure recommence quand vous retirez la montre du chargeur. Après l’arrêt, la dernière mesure reste affichée. Prévenez les personnes autour de vous lorsque l’écoute est activée.

## Quand votre téléphone est loin

Si votre téléphone n’est pas à proximité, la montre affiche **Téléphone non connecté**. La fonction **Parler** en direct nécessite le téléphone et ne démarre pas avant que la connexion soit rétablie. Les actions comme **Ajouter une tâche**, **Marquer comme fait**, **Mettre en attente** et les clips de réunions enregistrés restent en attente sur la montre, en toute confidentialité, et sont envoyés automatiquement dès que votre téléphone se reconnecte. Si votre Machine est inaccessible, ils restent en attente et la montre réessaie.

Un enregistrement en attente d’envoi n’est jamais supprimé automatiquement. **Enregistrer une réunion** l’affiche avec les options **Envoyer maintenant** et **Supprimer**.

Tout ce qui est en attente est associé à la Machine à laquelle votre téléphone était connecté au moment où vous l’avez créé. Si votre téléphone est maintenant connecté à une autre Machine, la montre le supprime et vous en informe au lieu de l’envoyer à cette autre Machine.
