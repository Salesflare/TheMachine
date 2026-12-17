---
title: L’application mobile
area: getting-started
summary: The Machine sur iPhone et Android : notifications pour vos tâches, partage vers The Machine depuis n’importe quelle appli et enregistrement de notes de réunion sur Android.
covers: mobile-app
code: notify.py, assistant.py, file_text.py, dashboard/new-todo.js, dashboard/settings-device.js, dashboard/setup-card.js, dashboard/settings-apps.js, sw.js, manifest.webmanifest, mobile/android/app/src/main/java/computer/themachine/app/PhoneRecorderService.kt
order: 3
keywords: ios, android, app store, play store, share sheet, share, phone, mobile, push, siri, shortcuts, voice, wear os, watch, record, recording, meeting notes
translated: 14334420eeb12fd6
---
L’application mobile ouvre votre tableau de bord, avec la même session que sur le Web. Téléchargez-la sur l’[App Store](https://apps.apple.com/app/id6829875215) pour iPhone et iPad, ou sur [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app) pour Android.

La tâche **Tirez le meilleur de The Machine**, en haut de la liste des tâches, vous la propose. Dans le navigateur d’un téléphone, **Obtenir** ouvre le store. Sur un téléphone configuré pour afficher les sites pour ordinateur, les deux liens vers les stores s’affichent. Sur un ordinateur, un QR code à scanner avec votre téléphone apparaît, avec les liens vers les deux stores.

Sur n’importe quel téléphone, [themachine.computer/app](https://themachine.computer/app) ouvre le bon store. **Paramètres**, puis **Applis**, affiche les deux stores en haut, ou seulement celui de votre téléphone si vous êtes sur un téléphone. Sur un ordinateur, vous y trouverez aussi l’application de bureau pour Windows, Mac et Linux : consultez [L’application de bureau](desktop-app.md).

## Connecter l’application

Sur une Machine hébergée, l’application se connecte avec votre compte. Sur une Machine auto-hébergée, ouvrez **Paramètres**, puis **Applis** sur un ordinateur : sous les stores, **Pas sur le Network ?** affiche un code. Installez l’application, puis scannez le code avec l’appareil photo de votre téléphone ou saisissez dans l’application l’adresse affichée en dessous. L’application vous demande confirmation avant de se connecter, et la connexion à votre Machine reste requise.

Sur Android, **Se déconnecter**, dans **Paramètres**, puis **Compte**, vous ramène à l’écran de connexion de l’application.

**Se connecter avec** un service dans **Connexions** (Shortcut, Notion, Slack, Zoom et les autres) ouvre la fenêtre de connexion de votre téléphone. Une fois la connexion terminée, vous revenez dans l’application, et la nouvelle connexion apparaît automatiquement dans **Connexions**.

Lorsque l’application n’arrive pas à joindre votre Machine, elle vous en informe et réessaie automatiquement. Sur Mac, elle recharge aussi automatiquement la page lorsque sa fenêtre réapparaît vide après la suspension, avec le message que vous étiez en train de taper dans un chat. Sur Mac ou sur iPad avec un clavier, Cmd+R recharge la page.

## Les liens ouvrent l’application

Sur une Machine hébergée, un lien vers votre tableau de bord s’ouvre dans l’application s’il est ouvert sur votre téléphone, par exemple **Ouvrir dans The Machine** ou **Chat** sur une tâche dans Todoist, Microsoft To Do ou Google Tasks. Le lien ouvre la tâche ou son chat.

Le lien **Ouvrir dans The Machine** dans le corps d’une copie de TickTick ouvre aussi cette tâche dans l’application.

Les autres liens vers votre tableau de bord, ceux vers la Machine d’une autre personne et tous les liens qui ne sont pas ouverts avec l’application s’ouvrent toujours dans le navigateur. Les liens d’une Machine auto-hébergée continuent de s’ouvrir dans le navigateur : une application ne peut revendiquer que les adresses pour lesquelles elle a été conçue.

## Notifications

À sa première ouverture, l’application vous demande l’autorisation d’envoyer des notifications. Touchez-en une pour ouvrir son contenu : une tâche s’affiche dans votre liste, mise en évidence ; le message du matin ouvre aujourd’hui dans l’**Agenda** ; le résumé d’équipe ouvre les tâches ; une question de Fleet ouvre sa tâche. Aucun texte d’une tâche ne transite par Apple, Google ou le service de The Machine : ils ne transmettent qu’un message fixe, comme « Une tâche a besoin de vous ».

L’application demande ensuite à votre Machine le titre de la tâche et l’étape suivante, par exemple « Répondre à Sam » avec « Envoyer à Sam : mardi à 10 h, ça marche ». Le message du matin indique ce qui vous attend et l’heure de votre première réunion, le résumé d’équipe affiche ses premiers éléments, et une mise à jour de Fleet indique ce qui s’est passé. Si elle n’arrive pas à joindre votre Machine, le message fixe reste affiché. Sur Android, il indique le nombre de tâches en attente, par exemple « 2 tâches ont besoin de vous ».

Une notification propose **Mettre en attente** (jusqu’à demain) et **Marquer comme fait**, ainsi que **Faire** pour une tâche qui n’a pas encore commencé. Ces actions fonctionnent après le déverrouillage du téléphone, sans ouvrir l’application. L’envoi et les étapes finales ouvrent toujours l’application. Une seule notification est envoyée par tâche : « Préparation » devient « Prête », puis la notification disparaît une fois la tâche terminée ou mise en attente, ici ou ailleurs.

Lorsqu’une étape que vous avez confirmée est exécutée, sa notification indique **Fait** et ce qui s’est passé, jusqu’à ce que vous touchiez **Compris** dans les tâches. Sur iPhone, vous pouvez attendre la prochaine ouverture de l’application.

Si vous désactivez **Texte dans les notifications** dans **Paramètres**, puis **Sécurité**, le message fixe reste affiché. C’est aussi le cas si l’écran verrouillé masque le contenu des notifications. Lorsqu’aucun contenu ne peut être affiché, le message « Touchez pour ouvrir » apparaît. Si votre téléphone ne peut pas joindre votre Machine lorsqu’une notification arrive, ses détails s’affichent une fois la connexion rétablie.

Elles suivent les mêmes règles que les notifications push sur le Web : vos choix par type dans [Notifications](notifications.md), vos [heures de travail](work-hours.md), et aucune notification pendant l’utilisation d’un tableau de bord.

Chaque téléphone avec l’application apparaît dans **Paramètres**, puis **Notifications**, sous **Téléphone avec l’app**. **Retirer** désactive ses notifications. Une Machine auto-hébergée a besoin de The Machine Network pour les envoyer ; l’application fonctionne sans elles.

Sur le téléphone, touchez **Envoyer un test** sous **Cet appareil**. Si le test indique que les notifications sont désactivées et que **Activer** apparaît, touchez-le pour reconfigurer ce téléphone.

## Siri

Sur iPhone et iPad, Siri fonctionne avec The Machine sans configuration. Dites le nom de l’application dans votre demande, par exemple « Ajouter une tâche dans The Machine ». Les mêmes raccourcis sont disponibles dans l’application Raccourcis.

- « Ajouter une tâche », avec vos propres mots.
- « Qu’est-ce qui est en cours avec quelqu’un ? » : vos tâches en cours et vos promesses avec une personne ou une entreprise.
- « Qu’est-ce que j’ai promis ? » : vos promesses en cours, classées par échéance, de la plus proche à la plus lointaine.
- « Mettre une tâche en attente » (jusqu’à demain) ou « Marquer une tâche comme faite ».
- « Envoyer un brouillon », par e-mail, chat ou dans un document : Siri affiche et lit le destinataire, l’objet, le brouillon en entier et ses pièces jointes, puis vous demande confirmation. Le brouillon est envoyé au bout de 10 secondes. Vous pouvez encore toucher **Annuler** dans le chat de la tâche. Si le brouillon a changé entre-temps, Siri lit la nouvelle version et vous redemande confirmation. L’activité indique que l’envoi a été approuvé avec Siri.

Siri fonctionne uniquement lorsque le téléphone est déverrouillé. Votre Machine doit être à jour.

## Notifications de votre téléphone (Android)

L’application Android peut aussi transmettre les notifications de votre téléphone à votre Machine, pour que les messages de n’importe quelle appli arrivent dans vos tâches. Elle vous explique d’abord ce qui va se passer, puis ouvre les paramètres Android pour autoriser l’accès aux notifications. Consultez [Notifications Android](android.md).

## Enregistrer des notes de réunion (Android)

Dans l’application Android, touchez **+** en haut, puis choisissez **Enregistrer une réunion**. Un rappel à l’écran vous indique d’informer les personnes présentes que vous enregistrez la réunion. L’enregistrement démarre uniquement lorsque vous touchez **Démarrer l’enregistrement**.

Pour ouvrir cette fonction depuis une autre application, appuyez de manière prolongée sur l’icône de The Machine, puis touchez **Enregistrer une réunion**. Vous pouvez aussi ajouter la tuile **Enregistrer une réunion** aux réglages rapides ou le widget à votre écran d’accueil.

L’enregistrement continue même si l’écran est éteint ou si vous utilisez une autre application. La notification affiche la durée, **Mettre en pause** ou **Reprendre**, et **Arrêter**. Un appel met l’enregistrement en pause, qui reprend à la fin de l’appel. Jusqu’à 2 h d’audio.

Votre Machine en fait des notes de réunion et des tâches de suivi, comme pour un enregistrement depuis la [montre](wear-os.md#record-meeting-notes). Elle donne aux notes le nom de la réunion de l’agenda qui a lieu à ce moment-là, s’il n’y en a qu’une seule. Chaque extrait de 30 secondes est supprimé du téléphone une fois transmis à votre Machine.

Au début d’une réunion en personne figurant dans votre agenda, avec une autre personne et sans lien vidéo, le téléphone vous propose **Enregistrer <meeting> ?**. Touchez cette option pour ouvrir **Enregistrer une réunion** avec le nom de la réunion, puis touchez **Démarrer l’enregistrement**. Les notes sont associées à cette réunion. Désactivez **Proposer d’enregistrer les réunions en personne** sur le même écran.

Sans connexion, l’enregistrement reste sur le téléphone et est envoyé dès que vous êtes de nouveau en ligne. **Enregistrer une réunion** l’affiche avec **Envoyer maintenant** et **Supprimer**. **Supprimer** efface l’enregistrement en attente du téléphone et de la liste. Si la suppression échoue, il reste dans la liste pour que vous puissiez réessayer.

Si l’application est fermée pendant l’enregistrement, ce qui a été enregistré jusque-là est conservé et envoyé.

## Montre Wear OS

L’application Android inclut une application compagnon pour Wear OS 4 et versions ultérieures, sans connexion distincte : [Parler en direct](talk-live.md#on-your-watch) depuis votre poignet, une complication, une tuile et une liste de tâches (**Talk**, **Marquer comme fait** et **Mettre en attente**), ainsi que l’enregistrement de notes de réunion. Consultez [Application pour montre Wear OS](wear-os.md).

## Partager avec The Machine

Dans n’importe quelle appli, touchez Partager, puis choisissez The Machine. Une **Nouvelle tâche** s’ouvre avec le texte, le lien ou les fichiers partagés. Vérifiez-les, ajoutez une date si vous le souhaitez, puis ajoutez la tâche. Rien n’est ajouté avant que vous le fassiez.

Un fichier seul suffit, par exemple une facture ou une lettre. Votre Machine lit le texte d’un PDF et remplit la tâche : son contenu, l’étape suivante et son échéance. Le fichier est envoyé directement à votre Machine et y reste.

Le tableau de bord installé comme application sur Android accepte aussi les éléments partagés : choisissez-le de la même façon dans le menu de partage.

Les abonnements et la facturation ne s’affichent pas dans l’application. **Ouvrir le compte** reste disponible dans **Paramètres** pour supprimer votre compte.
