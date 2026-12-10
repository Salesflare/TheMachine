---
title: L’application mobile
area: getting-started
summary: The Machine sur iPhone et Android : notifications pour vos tâches, partage vers The Machine depuis n’importe quelle appli et enregistrement de notes de réunion sur Android.
covers: mobile-app
code: notify.py, assistant.py, file_text.py, dashboard/new-todo.js, dashboard/settings-device.js, dashboard/setup-card.js, dashboard/settings-apps.js, sw.js, manifest.webmanifest, mobile/android/app/src/main/java/computer/themachine/app/PhoneRecorderService.kt
order: 3
keywords: ios, android, app store, play store, share sheet, share, phone, mobile, push, siri, shortcuts, voice, wear os, watch, record, recording, meeting notes
translated: cf4e84522c95ec91
---
L’application mobile ouvre votre tableau de bord, avec la même session que sur le Web. Téléchargez-la sur l’[App Store](https://apps.apple.com/app/id6829875215) pour iPhone et iPad, ou sur [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app) pour Android.

La tâche **Tirez le meilleur de The Machine**, en haut de la liste **Tâches**, vous le suggère. Dans le navigateur d’un téléphone, **Obtenir** ouvre la boutique. Sur un téléphone configuré pour afficher les sites pour ordinateur, les liens vers les deux boutiques s’affichent. Sur un ordinateur, un QR code à scanner avec votre téléphone et les liens vers les deux boutiques s’affichent.

Sur n’importe quel téléphone, [themachine.computer/app](https://themachine.computer/app) ouvre la bonne boutique. Dans **Paramètres**, **Applis**, les deux boutiques s’affichent en haut de la page, ou seulement celle de votre téléphone si vous êtes sur un téléphone. Sur un ordinateur, l’application de bureau pour Windows, Mac et Linux est aussi disponible : consultez [L’application de bureau](desktop-app.md).

## Connecter l’application

Sur une Machine hébergée, l’application se connecte avec votre compte. Sur une Machine hébergée par vous-même, ouvrez **Paramètres**, puis **Applis** sur un ordinateur : sous les boutiques, **Pas sur le Network ?** affiche un code. Installez l’application, puis scannez le code avec l’appareil photo de votre téléphone ou saisissez dans l’application l’adresse affichée en dessous. L’application vous demande confirmation avant de se connecter, et la connexion à votre Machine reste nécessaire.

**Se connecter avec** un service dans **Connexions** (Shortcut, Notion, Slack, Zoom et les autres) ouvre la fenêtre de connexion de votre téléphone. Une fois la connexion effectuée, vous revenez dans l’application, et la nouvelle connexion apparaît dans **Connexions**.

Quand l’application ne parvient pas à joindre votre Machine, elle vous le signale et réessaie automatiquement. Sur Mac, elle rouvre aussi automatiquement la page si la fenêtre est vide après la mise en veille. Le message que vous étiez en train d’écrire dans un chat réapparaît également. Sur Mac ou sur iPad avec un clavier, appuyez sur Cmd+R pour recharger la page.

## Les liens ouvrent l’application

Sur une Machine hébergée, un lien vers votre tableau de bord ouvre l’application lorsqu’il est ouvert sur votre téléphone, par exemple **Ouvrir dans The Machine** ou **Chat** sur une tâche dans Todoist, Microsoft To Do ou Google Tasks. Le lien ouvre la tâche ou son chat.

Les autres liens vers votre tableau de bord, les liens vers la Machine de quelqu’un d’autre et les liens ouverts sans l’application continuent de s’ouvrir dans le navigateur. Les liens d’une Machine hébergée par vous-même s’ouvrent toujours dans le navigateur : une application ne peut prendre en charge que les adresses pour lesquelles elle a été conçue.

## Notifications

L’application vous demande l’autorisation d’envoyer des notifications à son premier lancement. Touchez une notification pour ouvrir son contenu : une tâche s’affiche dans votre liste en surbrillance, la notification du matin ouvre l’**Agenda** du jour, le résumé de l’équipe ouvre les tâches, et une question Fleet ouvre la tâche correspondante. Aucun texte de tâche ne transite par Apple, Google ou le service de The Machine : ils ne transmettent qu’un message prédéfini, comme « Une tâche nécessite votre attention ».

L’application demande ensuite à votre Machine le titre de la tâche et la prochaine étape, par exemple « Répondre à Sam » et « Envoyer à Sam : mardi à 10 h, ça me va ». La notification du matin indique ce qui vous attend et l’heure de votre première réunion, le résumé de l’équipe ses premiers éléments, et une mise à jour Fleet ce qui s’est passé. Si l’application ne parvient pas à joindre votre Machine, le message prédéfini reste affiché. Sur Android, elle indique le nombre de tâches en attente, par exemple « 2 tâches nécessitent votre attention ».

Une notification propose **Mettre en attente** (jusqu’au lendemain) et **Marquer comme fait**, ainsi que **Faire** pour une tâche qui n’a pas encore commencé. Ces actions fonctionnent après le déverrouillage du téléphone, sans ouvrir l’application. L’envoi et les dernières étapes ouvrent toujours l’application. Une seule notification est envoyée par tâche : « Préparation » devient « Prête », puis la notification disparaît une fois la tâche terminée ou mise en attente, dans l’application ou ailleurs.

Quand une étape que vous avez confirmée est effectuée, sa notification indique **Fait** et ce qui s’est passé, jusqu’à ce que vous touchiez **Compris** dans les tâches. Sur iPhone, vous pouvez attendre votre prochaine ouverture de l’application.

Si l’option **Texte dans les notifications** est désactivée dans **Paramètres**, **Sécurité**, seul le message prédéfini s’affiche. C’est aussi le cas si l’écran verrouillé masque le contenu des notifications. Quand aucun contenu ne peut être affiché, le message « Touchez pour ouvrir » apparaît. Si votre téléphone ne parvient pas à joindre votre Machine à l’arrivée d’une notification, ses détails s’affichent dès que la connexion est rétablie.

Les notifications suivent les mêmes règles que les notifications push sur le Web : vos choix par type dans [Notifications](notifications.md), vos [heures de travail](work-hours.md), et aucune notification pendant que vous utilisez un tableau de bord.

Chaque téléphone équipé de l’application apparaît dans **Paramètres**, **Notifications**, sous **Téléphone avec l’app**. **Retirer** désactive ses notifications. Une Machine hébergée par vous-même a besoin de The Machine Network pour les envoyer ; l’application fonctionne sans elles.

## Siri

Sur iPhone et iPad, Siri fonctionne avec The Machine sans configuration. Mentionnez le nom de l’application dans votre demande, par exemple « Ajoute une tâche dans The Machine ». Les mêmes raccourcis sont disponibles dans l’application Raccourcis.

- « Ajoute une tâche », avec vos propres mots.
- « Qu’est-ce qui est en cours avec quelqu’un ? » : vos tâches en cours et vos promesses envers une personne ou une entreprise.
- « Qu’est-ce que j’ai promis ? » : vos promesses en cours, en commençant par les échéances les plus proches.
- « Mets une tâche en attente » (jusqu’au lendemain) ou « Marque une tâche comme faite ».
- « Envoie un brouillon », par e-mail, chat ou dans un document : Siri affiche et lit le destinataire, l’objet, le brouillon en entier et ses pièces jointes, puis vous demande de confirmer. L’envoi a lieu après 10 secondes. Vous pouvez encore **Annuler** dans le chat de la tâche. Si le brouillon a changé entre-temps, Siri lit la nouvelle version et vous demande à nouveau de confirmer. L’activité indique que l’envoi a été approuvé avec Siri.

Siri fonctionne uniquement si le téléphone est déverrouillé. Votre Machine doit être à jour.

## Notifications de votre téléphone (Android)

L’application Android peut aussi transmettre les notifications de votre téléphone à votre Machine, pour que les messages de n’importe quelle appli arrivent dans vos tâches. Elle vous explique d’abord le fonctionnement, puis ouvre les paramètres Android pour autoriser l’accès aux notifications. Consultez [Notifications Android](android.md).

## Enregistrer des notes de réunion (Android)

Maintenez le doigt sur l’icône de The Machine et touchez **Enregistrer une réunion**, ou ajoutez la tuile **Enregistrer une réunion** aux réglages rapides ou le widget à l’écran d’accueil. Un rappel vous indique d’informer les personnes présentes que vous enregistrez la réunion. L’enregistrement commence uniquement lorsque vous touchez **Lancer l’enregistrement**.

L’enregistrement continue même si l’écran est éteint ou si vous utilisez une autre appli. La notification affiche la durée et les options **Mettre en pause**, **Reprendre** et **Arrêter**. Un appel met l’enregistrement en pause. Il reprend à la fin de l’appel. L’enregistrement peut durer jusqu’à 2 heures.

Votre Machine transforme l’enregistrement en notes de réunion et en tâches de suivi, comme pour un enregistrement depuis la [montre](wear-os.md#record-meeting-notes). Si une seule réunion de l’Agenda a lieu à ce moment-là, les notes prennent son nom. Chaque extrait de 30 secondes est supprimé du téléphone une fois reçu par votre Machine.

Au début d’une réunion en présentiel inscrite dans votre Agenda, avec une autre personne et sans lien vidéo, le téléphone vous demande **Enregistrer <meeting> ?**. Touchez cette option pour ouvrir **Enregistrer une réunion** avec le nom de la réunion, puis touchez **Lancer l’enregistrement**. Les notes sont ajoutées à cette réunion. Désactivez **Proposer d’enregistrer les réunions en présentiel** sur le même écran.

Sans connexion, l’enregistrement reste sur le téléphone et est envoyé dès que vous êtes de nouveau en ligne. **Enregistrer une réunion** l’affiche avec les options **Envoyer maintenant** et **Supprimer**. Si l’application se ferme pendant l’enregistrement, ce qui a déjà été enregistré est conservé et envoyé.

## Montre Wear OS

L’application Android inclut une application complémentaire pour Wear OS 4 et les versions ultérieures, sans connexion distincte : [Parler en direct](talk-live.md#on-your-watch) depuis votre poignet, une complication, une tuile et une liste de vos tâches (**Parler**, **Marquer comme fait** et **Mettre en attente**), ainsi que l’enregistrement de notes de réunion. Consultez [Application pour montre Wear OS](wear-os.md).

## Partager vers The Machine

Dans n’importe quelle appli, touchez Partager et choisissez The Machine. Une **Nouvelle tâche** s’ouvre avec le texte, le lien ou les fichiers partagés. Vérifiez le contenu, ajoutez une date si vous le souhaitez, puis ajoutez la tâche. Rien n’est ajouté sans votre action.

Un fichier seul suffit, par exemple une facture ou une lettre. Votre Machine lit le texte d’un PDF et remplit la tâche : de quoi il s’agit, la prochaine étape et sa date. Le fichier est envoyé directement à votre Machine et y reste.

Le tableau de bord installé comme application sur Android peut aussi recevoir des partages : choisissez-le dans la feuille de partage comme vous le feriez avec une autre appli.

Les forfaits et la facturation ne sont pas affichés dans l’application. **Ouvrir le compte** reste disponible dans **Paramètres** pour supprimer votre compte.
