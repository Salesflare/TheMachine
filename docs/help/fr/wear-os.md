---
title: Application Wear OS pour montre
area: getting-started
summary: Ajoutez des tâches à la voix, obtenez des réponses instantanées, parlez à The Machine, enregistrez des notes de réunion et écoutez toute la journée depuis une montre Wear OS (expérience).
covers: wear-os
code: machine/app/wear.py, voice_labels.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day, robot, watch face
translated: 5c96d37e0123a5e6
---
L’application compagnon Wear OS est fournie avec [The Machine pour Android](mobile-app.md) sur Google Play (Wear OS 4 et versions ultérieures). Elle utilise la session déjà ouverte sur votre téléphone Android associé. Aucun jumelage ni identifiant supplémentaire n’est nécessaire sur la montre.

La montre ne stocke jamais l’adresse de votre Machine, les cookies ni les identifiants. Chaque demande est envoyée de la montre à l’application du téléphone via la Wearable Data Layer de Google, puis le téléphone communique avec votre Machine.

## Configuration

1. Installez The Machine sur votre téléphone Android depuis Google Play et connectez-vous.
2. Ouvrez Google Play sur votre montre Wear OS et installez The Machine depuis la section Applications sur votre téléphone.
3. Vos tâches arrivent automatiquement depuis votre téléphone, sans ouvrir l’application. En attendant les premières tâches, la montre affiche **Mise à jour…**.
4. Facultatif : ajoutez la tuile **Ajouter une tâche**, la tuile **Parler**, la tuile **Tâches**, la complication **Tâches** sur le cadran, ainsi que la tuile **The Machine** (la petite Machine, ci-dessous).

## Ajouter une tâche à la voix

**Ajouter une tâche** est le premier bouton de l’écran principal de la montre et dispose de sa propre tuile. Appuyez dessus et dites ce qu’il faut faire : la montre vous écoute immédiatement. Dès que vous avez fini de parler, votre Machine l’ajoute comme tâche, comme le fait **Nouvelle tâche** dans l’application. **Ajoutée** affiche son titre. Pendant quelques minutes, **Annuler** la supprime comme si elle n’avait jamais été ajoutée. Pour saisir votre tâche, appuyez plutôt sur **Clavier**. La montre vous demande l’autorisation d’utiliser le micro la première fois.

Si votre téléphone n’est pas à proximité, la montre garde la tâche. Elle est envoyée à votre Machine quand votre téléphone est de nouveau à portée.

## Réponses instantanées

Définissez The Machine comme application d’assistant numérique de votre montre, puis maintenez le bouton enfoncé et posez votre question. La montre peut répondre à quelques questions courantes en une seconde environ, à partir des tâches et réunions déjà présentes sur la montre, sans appel à l’IA :

- « Qu’y a-t-il sur ma liste ? » : le nombre de tâches dans **Pour vous**, ainsi que les trois premières.
- « Qu’est-ce qui vient ensuite ? » : la première tâche dans **Pour vous**.
- « Y a-t-il quelque chose d’urgent ? » : les tâches à échéance aujourd’hui ou en retard.
- « Quelle est ma prochaine réunion ? » : la prochaine réunion dans les 24 heures, et son heure.
- « Ajoute … à ma liste » ou « Rappelle-moi de … » : ajoute une tâche, comme le fait **Ajouter une tâche**.

La montre reconnaît ces demandes dans sa propre langue. Appuyez sur une tâche dans la réponse pour l’ouvrir, ou sur **Parler** pour continuer. Toute autre question lance immédiatement **Parler** : posez-la à nouveau dans cette conversation. Les mêmes demandes prononcées avec **Ajouter une tâche** obtiennent une réponse au lieu d’être ajoutées comme tâches.

## Parler en direct depuis votre poignet

Appuyez sur **Parler** sur l’écran principal ou sur la tuile **Parler**, ou posez une autre question à l’assistant en maintenant le bouton enfoncé, pour lancer la conversation complète dans le panneau latéral. Elle parcourt **Pour vous** tâche par tâche, lit et modifie les brouillons, met des tâches en attente, les marque comme faites, ajoute des tâches, recherche des personnes, des projets, des réunions et des promesses, se souvient des conversations précédentes et comprend les demandes « fais-le » et « signaler un bug ». Consultez [Parler en direct](talk-live.md#on-your-watch).

Quand une autre application ouvre The Machine, la conversation attend que vous appuyiez sur **Parler**.

Ouvrez une tâche sur la montre et appuyez sur **Parler** pour discuter uniquement de cette tâche (jusqu’à 10 minutes ; une conversation dans le panneau latéral dure jusqu’à 30 minutes, avec un compte à rebours pendant la dernière minute).

Le son est capté par le micro et diffusé par le haut-parleur de la montre, ou par des écouteurs Bluetooth connectés, le cas échéant. Il transite par votre téléphone Android associé. Vous pouvez interrompre la conversation en parlant. Le micro de la montre est actif uniquement lorsque **En direct** est affiché et que le son n’est pas coupé. L’audio n’est jamais stocké. Une activité en cours permet à la conversation de continuer écran éteint. Dites au revoir pour y mettre fin.

Si la connexion avec votre téléphone est brièvement interrompue, la montre affiche **Reconnexion…** et reprend la même conversation. Si une conversation est déjà ouverte sur votre ordinateur, la montre propose **L’arrêter et commencer ici**.

L’envoi à la voix suit les mêmes règles que votre Machine : le brouillon complet est lu à voix haute (destinataires, Cc, Cci, objet, fichiers et texte), seul un oui clair permet l’envoi, **Annuler** affiche un compte à rebours sur l’écran de la montre et à la voix, et les brouillons trop longs attendent que vous utilisiez votre téléphone ou votre ordinateur.

La montre n’affiche pas les brouillons et ne les marque pas comme vus. Vous pouvez les lire vous-même sur votre téléphone ou votre ordinateur.

## Les tâches au poignet

Ajoutez la complication **Tâches** au cadran de votre montre pour voir le nombre de tâches dans **Pour vous** : c’est le même nombre que celui affiché dans **Pour vous** dans l’application. Appuyez dessus pour ouvrir l’application sur la montre. La tuile **Tâches** affiche les titres des trois premières tâches, et l’application de la montre répertorie tout ce qui se trouve dans **Pour vous**, dans le même ordre que l’application. Les demandes provenant de votre Fleet et les tâches au-delà des 100 premières restent sur votre téléphone ; la liste indique leur nombre à la fin.

Appuyez sur une tâche pour lire son titre, son résumé en une ligne et son échéance (« Échéance demain », « Échéance jeu. »), puis appuyez sur **Parler**, **Marquer comme fait** ou **Mettre en attente**. Il n’y a pas de bouton Envoyer direct sur la montre. L’envoi se fait uniquement après lecture et confirmation dans Parler, ou depuis votre téléphone ou votre ordinateur.

Pour économiser la batterie, la montre ne vérifie jamais les mises à jour à intervalles réguliers. Le téléphone envoie les nouvelles tâches lorsque votre Machine transmet une mise à jour, après une action et toutes les 15 minutes lorsqu’une montre est associée, même si l’application du téléphone est fermée. Si les tâches affichées sur la montre datent de plus longtemps, l’ouverture de l’application, de la tuile ou de la complication demande au téléphone d’en récupérer de nouvelles.

## La petite Machine

Ajoutez la tuile **The Machine** pour voir le robot de votre Machine à votre poignet. Son visage à LED montre son état : calme, avec le nombre d’éléments qui nécessitent votre attention, elle réfléchit de temps en temps pendant qu’elle s’occupe de **Faire**, elle est heureuse quand tout est fait et elle dort quand votre téléphone est déconnecté ou n’a pas encore répondu. Appuyez dessus pour ouvrir l’application sur la montre.

Si elle s’endort parce que votre téléphone n’a pas répondu, elle réessaie toute seule et se réveille quand votre téléphone répond. Vous n’avez pas besoin d’ouvrir l’application.

Sur les autres cadrans, notre complication s’appelle **Tâches** : elle affiche le nombre d’éléments qui nécessitent votre attention et fonctionne sur tous les cadrans.

### Le cadran The Machine

Sur Wear OS 6, l’application de la montre inclut son propre cadran. Celui-ci apparaît dans la liste des cadrans à l’installation de l’application, mais votre cadran ne change pas tant que vous ne le choisissez pas. Pour l’utiliser, appuyez sur **Utiliser le cadran The Machine** en bas de l’application de la montre, ou maintenez le cadran actuel enfoncé et choisissez **The Machine**. Wear OS vous demande une fois si l’application peut modifier votre cadran. Si vous avez refusé, choisissez-le dans la liste.

Le bouton s’affiche uniquement tant que ce cadran n’est pas le vôtre.

Le cadran affiche l’heure et la date, la petite Machine au centre avec un badge indiquant ce qui nécessite votre attention, ainsi que le niveau de batterie en bas. The Machine fait partie du cadran, ce n’est pas une complication que vous pouvez remplacer. Appuyez dessus pour ouvrir l’application sur la montre. Elle se réjouit quand tout est fait, puis se repose pour économiser la batterie.

Tant qu’un élément nécessite votre attention, elle adopte une pose à la fois et bouge légèrement quand vous regardez votre montre : elle fait signe, lit ou prend un café. Quelques minutes plus tard, vous la retrouverez dans une autre pose. Elle s’étire le matin, bâille tard le soir et, le week-end, écoute de la musique ou arrose une plante.

Quand votre Machine s’occupe de **Faire**, elle se met au travail de temps en temps : elle tape, réfléchit ou lit le journal. Le nombre ne change pas. Elle s’arrête quand le travail est terminé, ou au bout de 10 minutes si l’exécution prend plus de temps.

Vous pouvez choisir ce qui apparaît dans les deux anneaux sur les côtés : ils affichent d’abord la météo (ou le nombre de pas si aucune météo n’est disponible) et la fréquence cardiaque. Maintenez le cadran enfoncé et appuyez sur **Personnaliser** pour les modifier. Appuyez sur un anneau pour ouvrir l’application correspondante. L’anneau de fréquence cardiaque ouvre l’application de fréquence cardiaque de votre montre.

Sur un écran toujours allumé, le cadran devient gris et sombre : pas de lumière, de couleur ni de mouvement. La petite Machine garde sa pose et son humeur : calme avec son nombre, en train de se réjouir ou endormie. L’heure, la batterie, les anneaux et le nombre de tâches continuent de se mettre à jour.

## Enregistrer des notes de réunion

Appuyez sur **Enregistrer une réunion** sur la montre (ou sur la tuile **Parler**). Un rappel à l’écran vous demande d’informer les participants que l’enregistrement est activé. L’enregistrement commence uniquement lorsque vous appuyez sur **Démarrer l’enregistrement**.

Pendant l’enregistrement, la montre affiche un minuteur en direct, les boutons **Mettre en pause** et **Arrêter**, ainsi qu’un indicateur d’activité sur le cadran. L’enregistrement peut durer jusqu’à 2 heures. **Mettre en pause** désactive le micro et arrête le minuteur. **Reprendre** continue le même enregistrement.

La batterie de la montre s’est déchargée, elle a redémarré ou s’est mise à jour pendant l’enregistrement ? Les notes sont créées à partir de ce qui a été enregistré jusque-là, jusqu’à la dernière demi-minute. Elles sont disponibles dès que la montre est rallumée et à proximité de votre téléphone. Ouvrez The Machine sur la montre pour les envoyer tout de suite.

L’audio est envoyé à votre téléphone par séquences de 30 secondes. Votre Machine le transcrit comme pour la [saisie vocale](voice-input.md), l’associe à la réunion de l’agenda avec laquelle il coïncide, puis rédige les notes de réunion et les tâches de suivi. Lorsque plusieurs réunions se chevauchent, une réunion avec d’autres personnes passe avant une réunion en solo, et une réunion avec un lien Zoom, Meet ou Teams passe avant une réunion sans lien. Si aucune réunion ne correspond clairement, les notes sont enregistrées comme les vôtres.

Quand les notes sont prêtes, votre téléphone et votre montre affichent **Notes prêtes**, et une tâche **Notes de votre enregistrement de 14:02** (ou **Notes de** suivie du nom de la réunion) contient le résumé complet. Appuyez sur **Lire les notes** pour les ouvrir. Toute prochaine étape que personne d’autre n’a prise en charge vous est attribuée.

L’audio est supprimé de la montre et du téléphone dès que votre Machine confirme avoir reçu chaque séquence. Rien n’est transmis à des tiers en dehors du fournisseur d’IA configuré pour votre Machine.

## Écouter toute la journée

Cette fonctionnalité expérimentale est désactivée par défaut. Activez-la vous-même avec `"wear_listen_all_day": true` dans `config.json` de votre Machine. Elle n’est proposée nulle part ailleurs. L’écran principal de la montre affiche alors **Écouter toute la journée**.

Pendant l’écoute, **Écoute toute la journée** apparaît en premier sur l’écran principal, avec un point rouge, et le cadran affiche son icône d’activité. Appuyez une fois pour mettre l’écoute en pause et désactiver le micro. **Arrêter l’écoute** met fin à l’écoute.

La montre ne garde que les voix : les sons à la hauteur d’une voix qui parle, avec une intonation qui varie comme celle d’une voix. Chaque séquence de parole, qui se termine après une minute de silence ou au bout de 10 minutes, est envoyée à votre Machine. Une séquence enregistrée pendant une réunion de l’agenda est ajoutée aux notes de cette réunion.

Les autres séquences sont discrètement conservées sous forme de conversations : celles séparées par quelques minutes ou moins sont réunies en une seule conversation, avec une transcription et un ensemble de notes. Elles alimentent la recherche, votre Graph et la mémoire, comme vos autres sources, mais ne créent pas de tâche « Notes de votre enregistrement ». Seul un véritable suivi devient une tâche, par exemple une promesse que vous avez faite ou une demande qui vous a été adressée. La conversation en est la source.

Le silence, les bruits comme des froissements, des pas ou la circulation, un bourdonnement régulier comme celui d’un ventilateur ou d’un réfrigérateur, ainsi que les sons brefs ne quittent jamais la montre. Une séquence contenant très peu de voix n’est pas conservée non plus, pas plus que de la musique avec très peu de pauses, comme beaucoup de morceaux pop. Les conversations provenant d’une télévision, ou avec de la musique diffusée doucement en arrière-plan, sont conservées. En revanche, une conversation au-dessus d’une musique presque aussi forte risque de ne pas l’être. L’audio de chaque séquence est supprimé de la montre et du téléphone dès que votre Machine l’a reçu.

Après une mise à jour de l’application, un redémarrage de la montre ou un arrêt de l’application par la montre pour libérer de la mémoire, Android ne permet pas à une application de réactiver le micro toute seule. La montre affiche alors **Écoute arrêtée après une mise à jour** (ou après un redémarrage) sur le cadran et dans les notifications. Appuyez une fois pour reprendre l’écoute. Si vous avez mis l’écoute en pause ou l’avez arrêtée, elle reste dans cet état et aucun message ne s’affiche.

Laisser le micro ouvert consomme de la batterie. Quand tout est calme, la montre n’effectue donc que des prises d’échantillons : une demi-seconde d’écoute toutes les 5 secondes, avec le micro désactivé et la montre en veille entre les prises. Dès qu’elle entend un son qui pourrait être une voix, le micro reste activé jusqu’à la fin de la séquence de parole. Les 2 ou 3 premières secondes d’une conversation sont donc généralement manquées, et parfois jusqu’à environ 5 secondes. Les remarques brèves n’auraient de toute façon pas été conservées.

Le micro se désactive également automatiquement quand la montre n’est pas à votre poignet, en mode coucher ou en mode cinéma. L’écran principal affiche alors **Montre retirée : micro désactivé** ou **Mode coucher : micro désactivé**. L’écoute reprend automatiquement dès que la montre est de nouveau à votre poignet. Toutes les montres n’indiquent pas aux applications qu’elles ont été retirées.

Pour réduire le coût de l’envoi, la montre compresse l’audio à environ un dixième de sa taille (avec une application à jour sur le téléphone) et l’envoie par lots toutes les quelques minutes au lieu de toutes les 30 secondes. Elle l’envoie immédiatement quand elle est en charge. Les notes arrivent donc quelques minutes plus tard.

Une deuxième fonctionnalité expérimentale, `"listen_richer_notes": true`, enrichit les notes. Une séquence est associée uniquement à une réunion à laquelle vous allez participer : jamais à une réunion que vous avez déclinée, à la réunion d’un collègue sur un agenda partagé auquel vous ne participez pas, ni à un bloc de concentration. Si cette réunion a sa propre transcription, provenant de Google Meet, Zoom ou d’une autre application de réunion, les notes sont rédigées à partir de celle-ci une fois la réunion terminée.

Lorsque cette fonctionnalité est activée, une conversation en dehors d’une réunion reçoit un court titre qui indique son sujet, au lieu de « Conversation ».

Une troisième fonctionnalité expérimentale, `"listen_voice_labels": true`, indique qui a dit quoi. Votre Machine distingue elle-même les personnes qui parlent : vos interventions sont affichées comme « Vous », et celles des autres comme « Intervenant 2 », « Intervenant 3 », etc. Les notes attribuent chaque promesse à la personne qui l’a faite. Si les participants de la réunion ou un nom prononcé à voix haute permettent d’identifier clairement quelqu’un, les notes indiquent son nom.

La fonctionnalité apprend à reconnaître votre voix uniquement à partir de vos saisies vocales : commencez par l’utiliser pendant environ une minute au total. Ce qu’elle a appris reste sur votre Machine. **Paramètres**, **Général**, **Votre voix**, **Supprimer** permet de l’effacer. Les autres personnes ne sont prises en compte que pendant le traitement d’une séquence. Leurs données ne sont jamais enregistrées et aucun audio ne quitte votre Machine à cette fin. Il arrive que les étiquettes soient incorrectes, surtout pour les interventions courtes.

Sous **Arrêter l’écoute**, la montre affiche la consommation de batterie par heure après 15 minutes d’écoute, puis le niveau de batterie au début de l’écoute et le niveau actuel. Le temps passé sur le chargeur n’est pas comptabilisé : la mesure recommence lorsque la montre en est retirée. Après l’arrêt, la dernière mesure reste affichée. Prévenez les personnes autour de vous lorsque l’écoute est activée.

## Quand votre téléphone est hors de portée

Si votre téléphone n’est pas à proximité, la montre affiche **Téléphone non connecté**. La conversation **Parler** en direct nécessite le téléphone et ne démarre pas tant qu’il n’est pas reconnecté. Les actions comme **Ajouter une tâche**, **Marquer comme fait**, **Mettre en attente** et les séquences d’enregistrement de réunion restent en attente sur la montre, en privé, et sont envoyées automatiquement dès que votre téléphone se reconnecte. Si votre Machine est inaccessible, elles restent en attente et une nouvelle tentative est effectuée.

Un enregistrement en attente d’envoi n’est jamais supprimé automatiquement. **Enregistrer une réunion** l’affiche avec les options **Envoyer maintenant** et **Supprimer**.

Tout ce qui est en attente appartient à la Machine sur laquelle votre téléphone était connecté au moment de sa création. Si votre téléphone est maintenant connecté à une autre Machine, la montre supprime l’élément et vous l’indique au lieu de l’envoyer à cette autre Machine.
