---
title: L’application mobile
area: getting-started
summary: The Machine comme application sur iPhone et Android : notifications pour vos tâches, partage vers The Machine depuis n’importe quelle application et enregistrement de notes de réunion sur Android.
covers: mobile-app
code: notify.py, assistant.py, file_text.py, dashboard/new-todo.js, dashboard/settings-device.js, dashboard/setup-card.js, dashboard/settings-apps.js, sw.js, manifest.webmanifest, mobile/android/app/src/main/java/computer/themachine/app/PhoneRecorderService.kt
order: 3
keywords: ios, android, app store, play store, share sheet, share, phone, mobile, push, siri, shortcuts, voice, wear os, watch, record, recording, meeting notes
translated: 69c90d27198cba58
---
L’application mobile ouvre votre propre tableau de bord, avec la même session que sur le Web. **Obtenir** l’application sur l’[App Store](https://apps.apple.com/app/id6829875215) pour iPhone et iPad, ou sur [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app) pour Android.

La tâche **Tirez le meilleur de The Machine**, en haut de la liste des tâches, vous le propose. Dans le navigateur d’un téléphone, **Obtenir** ouvre la boutique. Sur un téléphone configuré pour afficher les sites pour ordinateur, les liens vers les deux boutiques s’affichent. Sur un ordinateur, un QR code à scanner avec votre téléphone s’affiche, ainsi que les liens vers les deux boutiques.

Sur n’importe quel téléphone, [themachine.computer/app](https://themachine.computer/app) ouvre la bonne boutique. Dans **Paramètres**, **Applis**, vous trouverez les deux boutiques en haut de la page, ou uniquement celle de votre téléphone si vous êtes sur un téléphone. Sur un ordinateur, vous trouverez aussi l’application de bureau pour Windows, Mac et Linux : consultez [L’application de bureau](desktop-app.md).

## Connexion

Sur une Machine hébergée, l’application se connecte avec votre compte. Sur une Machine auto-hébergée, ouvrez **Paramètres**, puis **Applis** sur un ordinateur : sous les boutiques, **Pas sur le Network ?** affiche un code. Installez l’application, puis scannez le code avec l’appareil photo de votre téléphone ou saisissez dans l’application l’adresse affichée sous le code. L’application vous demande confirmation avant de se connecter. La connexion à votre Machine reste également nécessaire.

Sur Android, **Se déconnecter**, dans **Paramètres**, **Compte**, vous ramène à l’écran de connexion de l’application.

**Se connecter avec** un service dans **Connexions** (Shortcut, Notion, Slack, Zoom et les autres) ouvre la fenêtre de connexion de votre téléphone. Une fois la connexion effectuée, vous revenez dans l’application et la nouvelle connexion apparaît automatiquement dans **Connexions**.

Lorsque l’application n’arrive pas à joindre votre Machine, elle vous l’indique et réessaie automatiquement. Sur Mac, l’application recharge aussi automatiquement la page si sa fenêtre est vide après la sortie de veille. Le message que vous étiez en train d’écrire dans un chat réapparaît également. Sur Mac ou sur iPad avec un clavier, Cmd+R recharge la page.

## Les liens ouvrent l’application

Sur une Machine hébergée, un lien vers votre tableau de bord ouvre l’application s’il est consulté sur votre téléphone. C’est le cas, par exemple, de **Ouvrir dans The Machine** ou de **Chat** sur une tâche dans Todoist, Microsoft To Do ou Google Tasks. Le lien ouvre la tâche ou son chat.

Les autres liens vers votre tableau de bord, les liens vers la Machine de quelqu’un d’autre et tous les liens utilisés sans l’application continuent de s’ouvrir dans le navigateur. Les liens d’une Machine auto-hébergée s’ouvrent toujours dans le navigateur : une application ne peut revendiquer que les adresses avec lesquelles elle a été conçue.

## Notifications

À son premier lancement, l’application vous demande l’autorisation d’envoyer des notifications. Touchez une notification pour ouvrir son contenu : une tâche s’affiche en surbrillance dans votre liste, la notification du matin ouvre la journée du jour dans l’**Agenda**, le récap de l’équipe ouvre les tâches et une question de Fleet ouvre la tâche correspondante. Le texte des tâches ne transite pas par Apple, Google ni le service de The Machine. Ces services ne transportent qu’un message fixe, comme « Une tâche nécessite votre attention ».

L’application demande ensuite à votre Machine le titre de la tâche et la prochaine étape, par exemple « Répondre à Sam » et « Envoyer à Sam : mardi à 10 h, ça me va ». La notification du matin indique ce qui vous attend et l’heure de votre première réunion. Le récap de l’équipe affiche ses premiers éléments et une mise à jour de Fleet indique ce qui s’est passé. Si elle n’arrive pas à joindre votre Machine, le message fixe reste affiché. Sur Android, elle indique le nombre de tâches en attente, par exemple « 2 tâches nécessitent votre attention ».

Une notification propose **Mettre en attente** (jusqu’à demain) et **Marquer comme fait**, ainsi que **Faire** pour une tâche qui n’a pas encore commencé. Ces actions fonctionnent après le déverrouillage du téléphone, sans ouvrir l’application. Pour envoyer un message ou effectuer une étape finale, l’application s’ouvre toujours. Une seule notification est envoyée par tâche : « Préparation » devient « Prête », et la notification disparaît lorsque la tâche est terminée ou mise en attente, dans l’application ou ailleurs.

Lorsqu’une étape que vous avez confirmée est effectuée, sa notification indique **Fait** et ce qui s’est passé, jusqu’à ce que vous touchiez **Compris** dans les tâches. Sur iPhone, vous pouvez attendre la prochaine ouverture de l’application.

Lorsque l’option **Texte dans les notifications** est désactivée dans **Paramètres**, **Sécurité**, seul le message fixe s’affiche. C’est aussi le cas si l’écran verrouillé masque le contenu des notifications. Si aucun contenu ne peut être affiché, le message « Touchez pour ouvrir » apparaît. Si votre téléphone n’arrive pas à joindre votre Machine à l’arrivée d’une notification, les détails s’affichent dès qu’il est de nouveau en ligne.

Les notifications suivent les mêmes règles que les notifications push sur le Web : vos choix pour chaque type dans [Notifications](notifications.md), vos [heures de travail](work-hours.md), et aucune notification lorsque vous utilisez un tableau de bord.

Chaque téléphone avec l’application apparaît dans **Paramètres**, **Notifications**, sous **Téléphone avec l’app**. **Retirer** désactive ses notifications. Une Machine auto-hébergée a besoin de The Machine Network pour les envoyer. L’application fonctionne sans elles.

## Siri

Sur iPhone et iPad, Siri fonctionne avec The Machine sans configuration. Prononcez le nom de l’application dans votre demande, par exemple « Ajouter une tâche dans The Machine ». Les mêmes raccourcis sont disponibles dans l’application Raccourcis.

- « Ajouter une tâche », avec vos propres mots.
- « Qu’est-ce qui est en cours avec quelqu’un ? » : vos tâches en cours et vos promesses envers une personne ou une entreprise.
- « Qu’est-ce que j’ai promis ? » : vos promesses en cours, par échéance la plus proche.
- « Mettre une tâche en attente » (jusqu’à demain) ou « Marquer une tâche comme faite ».
- « Envoyer un brouillon », par e-mail, chat ou dans un document : Siri affiche et lit le destinataire, l’objet, le brouillon en entier et ses pièces jointes, puis vous demande de confirmer. L’envoi a lieu après 10 secondes. Vous pouvez encore **Annuler** dans le chat de la tâche. Si le brouillon a changé entre-temps, Siri lit la nouvelle version et vous demande à nouveau de confirmer. L’activité indique que l’envoi a été approuvé avec Siri.

Siri fonctionne uniquement lorsque le téléphone est déverrouillé. Votre Machine doit être à jour.

## Notifications de votre téléphone (Android)

L’application Android peut aussi transférer les notifications de votre téléphone vers votre Machine, pour que les messages de n’importe quelle application arrivent dans vos tâches. Elle vous explique d’abord son fonctionnement, puis ouvre les paramètres Android pour autoriser l’accès aux notifications. Consultez [Notifications Android](android.md).

## Enregistrer des notes de réunion (Android)

Dans l’application Android, touchez **+** en haut de l’écran, puis choisissez **Enregistrer une réunion**. Un message vous rappelle d’informer les personnes présentes que vous enregistrez la réunion. L’enregistrement ne commence que lorsque vous touchez **Lancer l’enregistrement**.

Pour ouvrir cette option sans passer par l’application, maintenez le doigt sur l’icône de The Machine, puis touchez **Enregistrer une réunion**. Vous pouvez aussi ajouter la tuile **Enregistrer une réunion** aux paramètres rapides ou le widget à l’écran d’accueil.

L’enregistrement continue même si l’écran est éteint ou si vous utilisez une autre application. La notification affiche la durée, **Mettre en pause** ou **Reprendre**, et **Arrêter**. Un appel met l’enregistrement en pause. Il reprend à la fin de l’appel. La durée maximale est de 2 heures.

Votre Machine transforme l’enregistrement en notes de réunion et en tâches de suivi, comme pour un enregistrement depuis la [montre](wear-os.md#record-meeting-notes). Si une seule réunion de l’Agenda correspond à cette heure, les notes portent son nom. Chaque extrait de 30 secondes est supprimé du téléphone dès que votre Machine le reçoit.

Au début d’une réunion en personne inscrite dans votre Agenda, avec une autre personne et sans lien vidéo, le téléphone vous demande **Enregistrer <meeting> ?**. Touchez cette option pour ouvrir **Enregistrer une réunion** avec le nom de la réunion, puis **Lancer l’enregistrement**. Les notes sont ajoutées à cette réunion. Désactivez l’option **Proposer l’enregistrement des réunions en personne** sur le même écran.

Sans connexion, l’enregistrement reste sur le téléphone et est envoyé dès que vous êtes de nouveau en ligne. **Enregistrer une réunion** l’affiche avec les options **Envoyer maintenant** et **Supprimer**. **Supprimer** retire l’enregistrement en attente du téléphone et de la liste. S’il n’a pas pu être supprimé, il reste dans la liste pour que vous puissiez réessayer.

Si l’application se ferme pendant l’enregistrement, ce qui a déjà été enregistré est conservé et envoyé.

## Montre Wear OS

L’application Android comprend une application compagnon pour Wear OS 4 et les versions ultérieures, sans connexion séparée. Elle permet d’utiliser [Parler en direct](talk-live.md#on-your-watch) depuis votre poignet, avec une complication, une tuile et une liste de tâches (**Parler**, **Marquer comme fait** et **Mettre en attente**), ainsi que l’enregistrement de notes de réunion. Consultez [Application pour montre Wear OS](wear-os.md).

## Partager vers The Machine

Dans n’importe quelle application, touchez Partager et choisissez The Machine. Une **Nouvelle tâche** s’ouvre avec le texte, le lien ou les fichiers partagés. Vérifiez son contenu, ajoutez une date si vous le souhaitez, puis ajoutez la tâche. Rien n’est ajouté avant cette étape.

Un fichier seul suffit, par exemple une facture ou une lettre. Votre Machine lit le texte d’un PDF et remplit la tâche : son contenu, la prochaine étape et sa date. Le fichier est envoyé directement à votre Machine et y reste.

Le tableau de bord installé comme application sur Android accepte aussi les partages : sélectionnez-le dans la feuille de partage, comme pour les autres applications.

Les forfaits et la facturation ne sont pas affichés dans l’application. **Ouvrir le compte** reste accessible dans **Paramètres** pour supprimer votre compte.
