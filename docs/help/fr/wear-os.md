---
title: Application Wear OS pour montre
area: getting-started
summary: Ajoutez des tâches à la voix, obtenez des réponses instantanées, parlez à The Machine, enregistrez des notes de réunion et écoutez toute la journée (une expérience) depuis une montre Wear OS.
covers: wear-os
code: machine/app/wear.py, voice_labels.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day
translated: 915091cccd249be4
---
L’application compagnon Wear OS est fournie avec [The Machine pour Android](mobile-app.md) sur Google Play (Wear OS 4 et versions ultérieures). Elle utilise la session déjà ouverte sur votre téléphone Android associé, sans jumelage ni connexion distincts sur la montre.

La montre ne conserve jamais l’adresse de votre Machine, les cookies ni les identifiants. Chaque requête passe de la montre à l’application du téléphone via la couche de données Wearable de Google, puis le téléphone communique avec votre Machine.

## Configuration

1. Installez The Machine sur votre téléphone Android depuis Google Play et connectez-vous.
2. Ouvrez Google Play sur votre montre Wear OS et installez The Machine depuis la section Applications sur votre téléphone.
3. Vos tâches arrivent automatiquement depuis votre téléphone, sans ouvrir l’application. En attendant les premières, la montre affiche **Mise à jour…**.
4. Facultatif : ajoutez la tuile **Ajouter une tâche**, la tuile **Parler**, la tuile **Tâches** et la complication **Tâches** au cadran.

## Ajouter une tâche à la voix

**Ajouter une tâche** est le premier bouton de l’écran principal de la montre et dispose de sa propre tuile. Appuyez dessus et dites ce qu’il faut faire : la montre écoute tout de suite. Quand vous avez fini de parler, votre Machine l’ajoute comme tâche, comme le fait **Nouvelle tâche** dans l’application. **Ajoutée** affiche son titre. Pendant quelques minutes, **Annuler** permet de la supprimer comme si elle n’avait jamais été ajoutée. Pour saisir du texte, appuyez sur **Clavier**. La première fois, la montre vous demande l’accès au micro.

Si votre téléphone n’est pas à proximité, la montre conserve la tâche et l’envoie à votre Machine lorsque votre téléphone revient.

## Réponses instantanées

Définissez The Machine comme application d’assistant numérique de la montre, maintenez le bouton enfoncé et posez votre question. Quelques questions courantes reçoivent une réponse en une seconde environ, à partir des tâches et des réunions déjà présentes sur la montre, sans appel à l’IA :

- « Qu’est-ce qu’il y a sur ma liste ? » : le nombre de tâches dans **Pour vous**, et les trois premières.
- « Qu’est-ce qui vient ensuite ? » : la première tâche dans **Pour vous**.
- « Y a-t-il quelque chose d’urgent ? » : les tâches dues aujourd’hui ou en retard.
- « Quelle est ma prochaine réunion ? » : la prochaine réunion dans les 24 heures à venir, et son heure.
- « Ajoute … à ma liste » ou « Rappelle-moi de … » : ajoute une tâche, comme le fait **Ajouter une tâche**.

La montre reconnaît ces demandes dans sa propre langue. Appuyez sur une tâche dans la réponse pour l’ouvrir, ou sur **Parler** pour continuer. Toute autre demande lance immédiatement **Parler** : reposez-la dans cette vue. Les mêmes demandes dites dans **Ajouter une tâche** reçoivent une réponse au lieu de devenir une tâche.

## Parler en direct depuis votre poignet

Appuyez sur **Parler** dans l’écran principal ou sur la tuile **Parler**, ou posez une autre question à l’assistant en maintenant le bouton enfoncé, pour lancer la conversation complète de la barre latérale. Elle parcourt **Pour vous** une tâche à la fois, lit et modifie les brouillons, met des tâches en attente, les marque comme faites, ajoute des tâches, recherche des personnes, des projets, des réunions et des promesses, se souvient des conversations précédentes et prend en charge les demandes « fais-le » et « signaler un bug ». Consultez [Parler en direct](talk-live.md#on-your-watch).

Quand une autre application ouvre The Machine, la conversation attend que vous appuyiez sur **Parler**.

Ouvrez une tâche sur la montre et appuyez sur **Parler** pour discuter uniquement de cette tâche (jusqu’à 10 minutes ; une conversation dans la barre latérale dure jusqu’à 30 minutes, avec un compte à rebours pendant la dernière minute).

Le son passe par le micro et le haut-parleur de la montre, ou par des écouteurs Bluetooth connectés, le cas échéant, et transite par votre téléphone Android associé. Parlez pour interrompre. Le micro de la montre est actif uniquement lorsque **En direct** est activé et que le son n’est pas coupé. L’audio n’est jamais enregistré. Une activité en cours maintient la conversation même lorsque l’écran est éteint. Dites au revoir pour y mettre fin.

Si la connexion à votre téléphone est momentanément interrompue, la montre affiche **Reconnexion…** et reprend la même conversation. Si la conversation est déjà ouverte sur votre ordinateur, la montre propose **Y mettre fin et démarrer ici**.

L’envoi à la voix suit les mêmes règles que votre Machine : le brouillon entier est lu à voix haute (destinataires, Cc, Cci, objet, fichiers et texte), seul un oui sans ambiguïté permet l’envoi, le compte à rebours **Annuler** s’affiche sur la montre et est annoncé à voix haute, et les brouillons trop longs attendent que vous utilisiez l’écran de votre téléphone ou de votre ordinateur.

La montre n’affiche pas les brouillons et ne les marque pas comme lus. Vous pouvez les lire vous-même sur votre téléphone ou votre ordinateur.

## Tâches au poignet

Ajoutez la complication **Tâches** au cadran pour voir le nombre de tâches dans **Pour vous** : c’est le même nombre que celui affiché dans la section **Pour vous** de l’application. Appuyez dessus pour ouvrir l’application sur la montre. La tuile **Tâches** affiche les 3 premiers titres, et l’application de la montre répertorie toute la section **Pour vous**, dans le même ordre que l’application. Les demandes provenant de votre Fleet et les tâches au-delà des 100 premières restent sur votre téléphone. La liste indique combien il en reste.

Appuyez sur une tâche pour lire son titre, son résumé en une ligne et son échéance (« Échéance demain », « Échéance jeudi »), puis appuyez sur **Parler**, **Marquer comme fait** ou **Mettre en attente**. La montre ne comporte pas de bouton Envoyer direct. L’envoi se fait uniquement après lecture et confirmation dans Parler, ou depuis votre téléphone ou votre ordinateur.

Pour économiser la batterie, la montre ne vérifie jamais les mises à jour à intervalles réguliers. Le téléphone envoie les nouvelles tâches lorsque votre Machine transmet une mise à jour, après une action et toutes les 15 minutes lorsqu’une montre est associée, même si l’application du téléphone est fermée. Si les tâches affichées dans l’application, la tuile ou la complication de la montre datent de plus longtemps, leur ouverture demande de nouvelles tâches à votre téléphone.

## Enregistrer des notes de réunion

Appuyez sur **Enregistrer une réunion** sur la montre (ou dans la tuile **Parler**). Un rappel s’affiche pour vous inviter à informer les personnes présentes que l’enregistrement est activé. L’enregistrement commence uniquement lorsque vous appuyez sur **Démarrer l’enregistrement**.

Pendant l’enregistrement, la montre affiche un chronomètre en direct, les boutons **Mettre en pause** et **Arrêter**, ainsi qu’un indicateur d’activité en cours sur le cadran. L’enregistrement peut durer jusqu’à 2 heures. **Mettre en pause** désactive le micro et arrête le chronomètre. **Reprendre** continue le même enregistrement.

L’audio est transmis à votre téléphone par segments de 30 secondes. Votre Machine le transcrit comme elle le fait pour la [saisie vocale](voice-input.md), l’associe à la réunion de l’agenda qui coïncide avec l’enregistrement, puis rédige des notes de réunion et des tâches de suivi. Si plusieurs réunions se chevauchent, une réunion avec d’autres personnes passe avant une réunion en solo, et une réunion avec un lien Zoom, Meet ou Teams avant une réunion sans lien. Si aucune réunion ne correspond clairement, les notes sont enregistrées comme étant les vôtres.

Lorsque les notes sont prêtes, votre téléphone et votre montre affichent **Notes prêtes**. Une tâche intitulée **Notes de l’enregistrement de 14:02** (ou **Notes de** suivi du nom de la réunion) contient le résumé complet, et **Lire les notes** permet de l’ouvrir. Toute prochaine étape dont personne d’autre ne s’est chargé vous revient.

L’audio est supprimé de la montre et du téléphone dès que votre Machine confirme la réception de chaque segment. Aucune donnée n’est transmise à des tiers, hormis au fournisseur d’IA configuré pour votre Machine.

## Écouter toute la journée

Il s’agit d’une expérience, désactivée par défaut. Activez-la vous-même avec `"wear_listen_all_day": true` dans les `config.json` de votre Machine. Elle n’est proposée nulle part ailleurs. L’écran principal de la montre affiche alors **Écouter toute la journée**.

Pendant l’écoute, **Écoute toute la journée** apparaît en premier sur l’écran principal, avec un point rouge, et une icône d’activité en cours s’affiche sur le cadran. Appuyez une fois pour mettre l’écoute en pause et désactiver le micro. **Arrêter l’écoute** met fin à l’écoute.

La montre ne conserve que les voix : les sons dont la hauteur évoque une personne qui parle et varie comme celle d’une voix. Chaque séquence de parole, qui se termine après une minute de silence ou au bout de 10 minutes, est envoyée à votre Machine. Une séquence enregistrée pendant une réunion de l’agenda est ajoutée aux notes de cette réunion.

Les autres séquences sont conservées discrètement sous forme de conversations : celles qui sont séparées de quelques minutes ou moins sont regroupées dans une même conversation, avec une seule transcription et un seul ensemble de notes. Elles alimentent la recherche, votre Graph et la mémoire comme vos autres sources, mais ne créent pas de tâche « Notes de votre enregistrement ». Seul un véritable suivi devient une tâche, par exemple une promesse que vous avez faite ou une demande qui vous a été adressée. La conversation en est la source.

Le silence, les bruits comme les froissements, les pas ou la circulation, les sons continus comme ceux d’un ventilateur ou d’un réfrigérateur, ainsi que les sons brefs, ne quittent jamais la montre. C’est aussi le cas d’une séquence où l’on entend à peine une voix, ou de musique avec peu de pauses, comme beaucoup de musique pop. Les paroles d’un téléviseur ou une conversation avec de la musique en fond sonore sont conservées. En revanche, les paroles sur une musique presque aussi forte risquent de ne pas l’être. L’audio de chaque séquence est supprimé de la montre et du téléphone une fois reçu par votre Machine.

Après une mise à jour de l’application, le redémarrage de la montre ou l’arrêt de l’écoute par la montre pour économiser de la mémoire, Android ne permet pas à une application de réactiver le micro automatiquement. La montre affiche alors **Écoute arrêtée après une mise à jour** (ou après un redémarrage) sur le cadran et dans les notifications. Appuyez une fois pour reprendre l’écoute. Si vous l’avez mise en pause ou arrêtée, elle le reste et aucun message ne s’affiche.

Un micro actif consomme de la batterie. Lorsqu’il n’y a pas de bruit, la montre n’effectue donc que des écoutes ponctuelles : une demi-seconde toutes les 5 secondes, avec le micro désactivé et la montre en veille entre chaque écoute. Dès qu’elle détecte un son qui pourrait être une voix, le micro reste actif jusqu’à la fin de la séquence de parole. Les 2 ou 3 premières secondes d’une conversation passent donc généralement inaperçues, et parfois jusqu’à environ 5 secondes. Les remarques brèves n’auraient de toute façon pas été conservées.

Le micro se désactive aussi automatiquement lorsque la montre n’est pas à votre poignet, ou lorsqu’elle est en mode coucher ou en mode cinéma. L’écran principal affiche alors **Montre retirée : micro désactivé** ou **Mode coucher : micro désactivé**. L’écoute reprend automatiquement lorsque vous remettez la montre. Certaines montres n’indiquent pas aux applications qu’elles ont été retirées.

Pour réduire les coûts d’envoi, la montre compresse l’audio pour le ramener à environ un dixième de sa taille (avec une application à jour sur le téléphone) et l’envoie par lots toutes les quelques minutes au lieu de toutes les 30 secondes. Elle l’envoie immédiatement lorsque la montre est en charge. Les notes arrivent donc avec quelques minutes de retard.

Une deuxième expérience, qui s’ajoute à la première, `"listen_richer_notes": true`, enrichit les notes. Une séquence est associée uniquement à une réunion à laquelle vous allez assister, jamais à une réunion que vous avez refusée, à celle d’un collègue dans un agenda partagé auquel vous ne participez pas, ni à un bloc de concentration. Si cette réunion a sa propre transcription, depuis Google Meet, Zoom ou une autre application de réunion, les notes sont rédigées à partir de celle-ci, une fois la réunion terminée.

Si cette option est activée, une conversation hors réunion reçoit un titre court qui indique de quoi elle parlait, au lieu de « Conversation ».

Une troisième expérience, `"listen_voice_labels": true`, identifie qui a dit quoi. Votre Machine distingue elle-même les interlocuteurs : vos interventions sont attribuées à « Vous », les autres à « Interlocuteur 2 », « Interlocuteur 3 », etc., et les notes attribuent chaque promesse à la personne qui l’a faite. Lorsque les invités de la réunion ou un nom prononcé à voix haute permettent de l’identifier clairement, les notes utilisent ce nom.

Elle apprend à reconnaître votre voix uniquement à partir de vos propres saisies vocales : commencez par l’utiliser pendant environ une minute au total. Ce qu’elle apprend reste sur votre Machine. Dans **Paramètres**, **Général**, **Votre voix**, **Supprimer**, vous pouvez effacer ces données. Les autres voix ne sont conservées que le temps du traitement et ne sont jamais enregistrées. Aucun fichier audio ne quitte votre Machine à cette fin. Il peut arriver que les voix soient mal attribuées, surtout pour les remarques brèves.

Sous **Arrêter l’écoute**, la montre affiche la consommation par heure après 15 minutes d’écoute, puis le niveau de batterie au début de l’écoute et le niveau actuel. Le temps passé sur le chargeur n’est pas comptabilisé : le relevé repart de zéro lorsque vous retirez la montre du chargeur. Après l’arrêt de l’écoute, le dernier relevé reste affiché. Prévenez les personnes autour de vous lorsque l’écoute est activée.

## Lorsque votre téléphone n’est pas à proximité

Si votre téléphone n’est pas à proximité, la montre affiche **Téléphone déconnecté**. **Parler** en direct nécessite le téléphone et ne démarre pas avant sa reconnexion. Les actions comme **Ajouter une tâche**, **Marquer comme fait**, **Mettre en attente** et les segments de réunion enregistrés restent en attente sur la montre, où elles sont conservées de façon privée, puis sont envoyées automatiquement lorsque votre téléphone se reconnecte. Si votre Machine est inaccessible, elles restent en attente et la montre réessaie.

Un enregistrement en attente d’envoi n’est jamais supprimé automatiquement. **Enregistrer une réunion** le répertorie avec les options **Envoyer maintenant** et **Supprimer**.

Tout ce qui est en attente est associé à la Machine sur laquelle votre téléphone était connecté au moment de sa création. Si votre téléphone est maintenant connecté à une autre Machine, la montre supprime ces éléments et vous l’indique au lieu de les envoyer à cette autre Machine.
