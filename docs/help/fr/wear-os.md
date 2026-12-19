---
title: Application pour montre Wear OS
area: getting-started
summary: Ajoutez des tâches à la voix, obtenez des réponses instantanées, parlez à The Machine, enregistrez des notes de réunion et écoutez toute la journée (fonction expérimentale) depuis une montre Wear OS.
covers: wear-os
code: machine/app/wear.py, mobile/android/wear/src/main/AndroidManifest.xml, mobile/android/app/src/main/java/computer/themachine/app/WearBridgeService.kt
order: 3
keywords: wear os, watch, add a to-do, instant answers, what's next, next meeting, smartwatch, pixel watch, galaxy watch, tile, complication, voice, meeting notes, record, listen all day
translated: 7f95bd471b2115b1
---
L’application compagnon Wear OS est incluse avec [The Machine pour Android](mobile-app.md) sur Google Play (Wear OS 4 et versions ultérieures). Elle utilise la session déjà ouverte sur votre téléphone Android associé. Aucun jumelage ni aucune connexion distincts ne sont nécessaires sur la montre.

La montre ne stocke jamais l’adresse de votre Machine, vos cookies ni vos identifiants. Chaque requête passe de la montre à l’application du téléphone par le biais de la couche de données Wearable de Google. Le téléphone communique ensuite avec votre Machine.

## Configuration

1. Installez The Machine sur votre téléphone Android depuis Google Play, puis connectez-vous.
2. Ouvrez Google Play sur votre montre Wear OS et installez The Machine depuis la section des applications de votre téléphone.
3. Vos tâches sont automatiquement transférées depuis votre téléphone, sans avoir à ouvrir l’application. En attendant les premières tâches, la montre affiche **Mise à jour…**.
4. Facultatif : ajoutez les tuiles **Ajouter une tâche**, **Parler** et **Tâches**, ainsi que la complication **Tâches** au cadran de votre montre.

## Ajouter une tâche à la voix

**Ajouter une tâche** est le premier bouton de l’écran principal de la montre et dispose de sa propre tuile. Appuyez dessus et dites ce qu’il faut faire : la montre écoute immédiatement. Quand vous arrêtez de parler, votre Machine ajoute une tâche, comme avec **Nouvelle tâche** dans l’application. **Ajoutée** affiche son titre. Pendant quelques minutes, **Annuler** la supprime comme si elle n’avait jamais été ajoutée. Pour saisir du texte, appuyez sur **Clavier**. La première fois, la montre vous demande l’autorisation d’utiliser le micro.

Si votre téléphone n’est pas à proximité, la montre garde la tâche et l’envoie à votre Machine quand votre téléphone revient.

## Réponses instantanées

Définissez The Machine comme application d’assistant numérique de votre montre, maintenez le bouton enfoncé et posez votre question. Quelques questions courantes obtiennent une réponse en environ une seconde, à partir des tâches et réunions déjà sur votre montre, sans appel à l’IA :

- « Qu’y a-t-il sur ma liste ? » : le nombre de tâches dans **Pour vous**, puis les trois premières.
- « Quelle est la prochaine tâche ? » : la première tâche dans **Pour vous**.
- « Y a-t-il quelque chose d’urgent ? » : les tâches arrivant à échéance aujourd’hui ou en retard.
- « Quelle est ma prochaine réunion ? » : votre prochaine réunion dans les 24 heures et son heure.
- « Ajoute … à ma liste » ou « Rappelle-moi de … » : ajoute une tâche, comme **Ajouter une tâche**.

La montre reconnaît ces demandes dans sa propre langue. Appuyez sur une tâche dans la réponse pour l’ouvrir, ou sur **Parler** pour continuer. Toute autre question lance directement **Parler** : posez-la de nouveau à cet endroit. Si vous posez ces mêmes questions avec **Ajouter une tâche**, vous obtenez une réponse au lieu de créer une tâche.

## Parler en direct depuis votre poignet

Appuyez sur **Parler** sur l’écran principal ou sur la tuile **Parler**, ou posez une autre question à l’assistant en maintenant le bouton enfoncé pour lancer la conversation complète dans la barre latérale. Elle parcourt **Pour vous** une tâche à la fois, lit et modifie les brouillons, met des tâches en attente, les marque comme faites, ajoute des tâches, recherche des personnes, des projets, des réunions et des promesses, se souvient des conversations précédentes et comprend les demandes « faire » et « signaler un bug ». Consultez [Parler en direct](talk-live.md#on-your-watch).

Quand une autre application ouvre The Machine, la conversation attend que vous appuyiez sur **Parler**.

Ouvrez une tâche sur la montre et appuyez sur **Parler** pour parler uniquement de cette tâche (jusqu’à 10 minutes ; une conversation dans la barre latérale dure jusqu’à 30 minutes et affiche un compte à rebours dans la dernière minute).

Le son utilise le micro et le haut-parleur de la montre, ou des écouteurs Bluetooth connectés, le cas échéant. Il est transmis par votre téléphone Android associé. Parlez par-dessus pour interrompre. Le micro de la montre est activé uniquement lorsque **En direct** est actif et que le son n’est pas coupé. Le son n’est jamais stocké. Une activité en cours permet de poursuivre la conversation écran éteint. Dites au revoir pour y mettre fin.

Si la connexion avec votre téléphone est interrompue momentanément, la montre affiche **Reconnexion…** et reprend la même conversation. Si la conversation est déjà ouverte sur votre ordinateur, la montre propose **Terminer et démarrer ici**.

L’envoi à la voix suit les mêmes règles que sur votre Machine : le brouillon entier est lu à voix haute (destinataires, Cc, Cci, objet, fichiers et texte). Seul un oui sans ambiguïté déclenche l’envoi. **Annuler** affiche un compte à rebours sur l’écran de la montre et à la voix. Les brouillons trop longs attendent que vous utilisiez votre téléphone ou votre ordinateur.

La montre n’affiche pas les brouillons et ne les marque pas comme lus. Vous pouvez les consulter sur votre téléphone ou votre ordinateur.

## Tâches au poignet

Ajoutez la complication **Tâches** au cadran de votre montre pour voir le nombre de tâches dans **Pour vous** : c’est le même nombre que celui affiché sous **Pour vous** dans l’application. Appuyez dessus pour ouvrir l’application sur la montre. La tuile **Tâches** affiche les trois premiers titres. L’application sur la montre affiche toute la liste **Pour vous**, dans le même ordre que dans l’application. Les demandes provenant de votre Fleet et les tâches au-delà des 100 premières restent sur votre téléphone. La liste indique leur nombre.

Appuyez sur une tâche pour lire son titre, son résumé en une ligne et son échéance (« Échéance demain », « Échéance jeu. »), puis appuyez sur **Parler**, **Marquer comme fait** ou **Mettre en attente**. Il n’y a pas de bouton d’envoi direct sur la montre. L’envoi se fait uniquement par la lecture et la confirmation dans **Parler**, ou depuis votre téléphone ou votre ordinateur.

Pour économiser la batterie, la montre ne vérifie jamais les mises à jour à intervalles réguliers. Le téléphone transmet les nouvelles tâches quand votre Machine envoie une mise à jour, après une action et toutes les 15 minutes lorsqu’une montre est associée, même si l’application du téléphone est fermée. Si vous ouvrez l’application sur la montre, la tuile ou la complication alors que les tâches datent de plus longtemps, la montre demande au téléphone de les actualiser.

## Enregistrer des notes de réunion

Appuyez sur **Enregistrer une réunion** sur la montre ou sur la tuile **Parler**. Un rappel vous demande d’informer les participants que l’enregistrement est activé. L’enregistrement commence uniquement lorsque vous appuyez sur **Démarrer l’enregistrement**.

Pendant l’enregistrement, la montre affiche un chronomètre en direct, les boutons **Mettre en pause** et **Arrêter**, ainsi qu’un indicateur d’activité sur le cadran. L’enregistrement peut durer jusqu’à 2 heures. **Mettre en pause** désactive le micro et arrête le chronomètre. **Reprendre** continue le même enregistrement.

Le son est transmis à votre téléphone par clips de 30 secondes. Votre Machine le transcrit comme pour la [saisie vocale](voice-input.md), l’associe à la réunion de l’agenda correspondante si elle chevauche l’enregistrement (uniquement si une seule réunion correspond), puis rédige des notes de réunion et des tâches de suivi. Si aucune réunion ne chevauche l’enregistrement, les notes sont enregistrées pour vous.

Quand les notes sont prêtes, votre téléphone et votre montre affichent **Notes prêtes**. Une tâche intitulée **Notes de votre enregistrement de 14:02** (ou **Notes de** suivi du nom de la réunion) permet de les ouvrir. Toute prochaine étape dont personne d’autre ne s’est chargé vous revient.

Le son est supprimé de la montre et du téléphone dès que votre Machine confirme la réception de chaque clip. Rien n’est envoyé à des tiers, en dehors du fournisseur d’IA configuré pour votre Machine.

## Écouter toute la journée

Il s’agit d’une fonction expérimentale, désactivée par défaut. Vous pouvez l’activer vous-même avec `"wear_listen_all_day": true` dans votre `config.json` Machine. Elle n’est proposée nulle part ailleurs. Une fois activée, l’écran principal de la montre affiche **Écouter toute la journée**.

Pendant l’écoute, **Écoute toute la journée** apparaît en premier sur l’écran principal, avec un point rouge, et une icône d’activité s’affiche sur le cadran. Appuyez une fois pour mettre l’écoute en pause et désactiver le micro. **Arrêter l’écoute** met fin à l’écoute.

La montre ne conserve que la voix. Chaque séquence de parole, qui se termine après une minute de silence ou au bout de 10 minutes, est envoyée à votre Machine comme un enregistrement de réunion. Une séquence pendant une réunion de l’agenda est ajoutée aux notes de cette réunion. Les autres donnent lieu à leurs propres notes et tâches. Les sons brefs et les périodes de silence ne quittent jamais la montre. Le son de chaque séquence est supprimé de la montre et du téléphone dès que votre Machine l’a reçu.

Le micro reste activé toute la journée, ce qui consomme de la batterie. Sous **Arrêter l’écoute**, la montre affiche le niveau de batterie au début de l’écoute et maintenant, ainsi que la consommation par heure après 15 minutes d’écoute. Après l’arrêt, la dernière mesure reste affichée. Prévenez les personnes autour de vous lorsque l’écoute est activée.

## Si votre téléphone n’est pas à proximité

Si votre téléphone n’est pas à proximité, la montre affiche **Téléphone déconnecté**. La conversation en direct **Parler** nécessite le téléphone et ne démarre pas avant sa reconnexion. Les actions comme **Ajouter une tâche**, **Marquer comme fait**, **Mettre en attente** et les clips de réunion enregistrés restent en attente sur la montre, où ils sont conservés en privé. Ils sont envoyés automatiquement dès que votre téléphone se reconnecte. Si votre Machine est inaccessible, les actions restent en attente et la montre réessaie.

Un enregistrement en attente d’envoi n’est jamais supprimé automatiquement. **Enregistrer une réunion** l’affiche avec les options **Envoyer maintenant** et **Supprimer**.

Tout ce qui est en attente appartient à la Machine à laquelle votre téléphone était connecté au moment de sa création. Si votre téléphone est maintenant connecté à une autre Machine, la montre supprime ces éléments et vous en informe au lieu de les envoyer à cette autre Machine.
