---
title: L’application mobile
area: getting-started
summary: The Machine sur iPhone et Android : notifications pour vos tâches, partage vers The Machine depuis n’importe quelle application et enregistrement de notes de réunion sur Android.
covers: mobile-app
code: notify.py, assistant.py, file_text.py, dashboard/new-todo.js, dashboard/settings-device.js, dashboard/setup-card.js, dashboard/settings-apps.js, sw.js, manifest.webmanifest, mobile/android/app/src/main/java/computer/themachine/app/PhoneRecorderService.kt
order: 3
keywords: ios, android, app store, play store, share sheet, share, phone, mobile, push, siri, shortcuts, voice, wear os, watch, record, recording, meeting notes
translated: d864501ca369bd22
---
L’application mobile ouvre votre tableau de bord, avec la même session que sur le Web. Téléchargez-la sur l’[App Store](https://apps.apple.com/app/id6829875215) pour iPhone et iPad, ou sur [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app) pour Android.

La tâche **Tirez le meilleur de The Machine**, en haut de la liste des tâches, vous le propose. Dans le navigateur d’un téléphone, **Obtenir** ouvre la boutique d’applications. Sur un téléphone réglé pour afficher les sites pour ordinateur, les liens vers les deux boutiques s’affichent. Sur un ordinateur, un QR code à scanner avec votre téléphone s’affiche, ainsi que les liens vers les deux boutiques.

Sur n’importe quel téléphone, [themachine.computer/app](https://themachine.computer/app) ouvre la bonne boutique. Dans **Paramètres**, **Applis**, les deux boutiques s’affichent en haut de la page, ou seule la boutique de votre téléphone s’affiche sur un téléphone. Sur un ordinateur, l’application de bureau pour Windows, Mac et Linux s’y trouve aussi : consultez [L’application de bureau](desktop-app.md).

## Connecter l’application

Sur une Machine hébergée, l’application se connecte avec votre compte. Sur une Machine auto-hébergée, ouvrez **Paramètres**, puis **Applis** sur un ordinateur : sous les boutiques, **Pas sur le Network ?** affiche un code. Installez l’application, puis scannez le code avec l’appareil photo de votre téléphone, ou saisissez dans l’application l’adresse affichée dessous. L’application vous demande votre accord avant de se connecter, et la connexion à votre Machine reste nécessaire.

Sur Android, **Se déconnecter** dans **Paramètres**, **Compte** vous ramène à l’écran de connexion de l’application.

**Se connecter avec** un service dans **Connexions** (Shortcut, Notion, Slack, Zoom et les autres) ouvre la fenêtre de connexion de votre téléphone. Une fois la connexion terminée, vous revenez dans l’application, et la nouvelle connexion apparaît automatiquement dans **Connexions**.

Quand l’application n’arrive pas à joindre votre Machine, elle vous le signale et réessaie automatiquement. Sur Mac, si la fenêtre de l’application est vide au réveil de l’ordinateur, la page se recharge automatiquement, et le message que vous étiez en train de rédiger dans un chat réapparaît aussi. Sur Mac ou sur iPad avec un clavier, appuyez sur Cmd+R pour recharger la page.

## Les liens ouvrent l’application

Sur une Machine hébergée, un lien vers votre tableau de bord s’ouvre dans l’application si vous le consultez sur votre téléphone. C’est le cas, par exemple, de **Ouvrir dans The Machine** ou de **Chat** sur une tâche dans Todoist, Microsoft To Do ou Google Tasks. Le lien ouvre la tâche ou son chat.

Les autres liens vers votre tableau de bord, les liens vers la Machine d’une autre personne et tous les liens utilisés sans l’application s’ouvrent dans le navigateur, comme avant. Les liens d’une Machine auto-hébergée continuent de s’ouvrir dans le navigateur : une application ne peut prendre en charge que les adresses avec lesquelles elle a été conçue.

## Notifications

L’application vous demande l’autorisation d’envoyer des notifications à son premier lancement. Touchez une notification pour ouvrir ce qu’elle concerne : une tâche apparaît en surbrillance dans votre liste, le rappel du matin ouvre l’**Agenda** du jour, le brief d’équipe ouvre les tâches et une question de Fleet ouvre la tâche correspondante. Le texte des tâches ne transite jamais par Apple, Google ou le service de The Machine : ces services ne transmettent qu’un texte fixe, comme « Une tâche vous attend ».

L’application demande ensuite à votre Machine le titre de la tâche et l’étape suivante, par exemple « Répondre à Sam » avec « Envoyer à Sam : mardi à 10 h, ça marche ». Le rappel du matin indique ce qui vous attend et l’heure de votre première réunion, le brief d’équipe affiche ses premiers éléments et une mise à jour de Fleet indique ce qui s’est passé. Si l’application n’arrive pas à joindre votre Machine, le texte fixe reste affiché. Sur Android, la notification indique le nombre de tâches en attente, par exemple « 2 tâches vous attendent ».

Une notification propose **Mettre en attente** (jusqu’à demain) et **Marquer comme fait**, ainsi que **Faire** pour une tâche qui n’a pas encore commencé. Ces actions fonctionnent après le déverrouillage du téléphone, sans ouvrir l’application. L’envoi et les dernières étapes ouvrent toujours l’application. Une seule notification est envoyée par tâche : « Préparation en cours » devient « Prête », puis la notification disparaît une fois la tâche terminée ou mise en attente, dans l’application ou ailleurs.

Quand une étape que vous avez confirmée est terminée, sa notification indique **Fait** et précise ce qui s’est passé. Elle reste affichée jusqu’à ce que vous touchiez **Compris** dans la liste des tâches. Sur iPhone, vous pouvez attendre votre prochaine ouverture de l’application.

Quand **Texte dans les notifications** est désactivé dans **Paramètres**, **Sécurité**, seul le texte fixe s’affiche. C’est aussi le cas si l’écran verrouillé masque le contenu des notifications. Si aucune information ne peut s’afficher, le message « Touchez pour ouvrir » apparaît. Si votre téléphone n’arrive pas à joindre votre Machine à la réception d’une notification, les détails s’affichent dès que la connexion est rétablie.

Les notifications suivent les mêmes règles que les notifications push sur le Web : vos choix pour chaque type dans [Notifications](notifications.md), vos [heures de travail](work-hours.md), et aucune notification quand vous utilisez un tableau de bord.

Chaque téléphone avec l’application apparaît dans **Paramètres**, **Notifications**, sous **Téléphone avec l’app**. **Retirer** désactive ses notifications. Une Machine auto-hébergée doit être connectée au The Machine Network pour les recevoir ; l’application fonctionne sans elles.

## Siri

Sur iPhone et iPad, Siri fonctionne avec The Machine sans aucune configuration. Mentionnez le nom de l’application dans votre demande, par exemple « Ajoute une tâche dans The Machine ». Les mêmes raccourcis sont disponibles dans l’app Raccourcis.

- « Ajouter une tâche », avec vos propres mots.
- « Qu’est-ce qui est en cours avec quelqu’un ? » : vos tâches et promesses en cours avec une personne ou une entreprise.
- « Qu’est-ce que j’ai promis ? » : vos promesses en cours, classées par échéance, de la plus proche à la plus éloignée.
- « Mettre une tâche en attente » (jusqu’à demain) ou « Marquer une tâche comme faite ».
- « Envoyer un brouillon », par e-mail, chat ou dans un document : Siri affiche et lit le destinataire, l’objet, le brouillon entier et ses pièces jointes, puis vous demande de confirmer. L’envoi a lieu après 10 secondes, vous pouvez donc encore choisir **Annuler** dans le chat de la tâche. Si le brouillon a changé entre-temps, Siri lit la nouvelle version et vous demande de confirmer à nouveau. L’activité indique que l’envoi a été approuvé avec Siri.

Siri fonctionne uniquement lorsque le téléphone est déverrouillé. Votre Machine doit être à jour.

## Notifications de votre téléphone (Android)

L’application Android peut aussi transmettre à votre Machine les notifications de votre téléphone, afin que les messages de toutes vos applications arrivent dans vos tâches. Elle vous explique d’abord son fonctionnement, puis ouvre les paramètres Android pour autoriser l’accès aux notifications. Consultez [Notifications Android](android.md).

## Enregistrer des notes de réunion (Android)

Maintenez le doigt sur l’icône de The Machine et touchez **Enregistrer une réunion**, ou ajoutez la tuile **Enregistrer une réunion** aux réglages rapides ou le widget à l’écran d’accueil. Un rappel à l’écran vous demande d’informer les personnes présentes que vous enregistrez la réunion. L’enregistrement ne commence que lorsque vous touchez **Lancer l’enregistrement**.

L’enregistrement continue même si l’écran est éteint ou si vous utilisez une autre application. La notification affiche la durée, ainsi que les options **Mettre en pause**, **Reprendre** et **Arrêter**. Un appel met l’enregistrement en pause. Il reprend à la fin de l’appel. Vous pouvez enregistrer jusqu’à 2 heures d’audio.

Votre Machine transforme l’enregistrement en notes de réunion et en tâches de suivi, comme pour un enregistrement depuis la [montre](wear-os.md#record-meeting-notes). Si une seule réunion de l’agenda a lieu à ce moment-là, les notes portent son nom. Chaque extrait de 30 secondes est supprimé du téléphone une fois transmis à votre Machine.

Au début d’une réunion en personne inscrite dans votre agenda, avec une autre personne et sans lien vidéo, le téléphone demande **Enregistrer <meeting> ?**. Touchez cette option pour ouvrir **Enregistrer une réunion** avec le nom de la réunion, puis touchez **Lancer l’enregistrement**. Les notes sont ajoutées à cette réunion. Désactivez **Proposer d’enregistrer les réunions en présentiel** sur le même écran.

Sans connexion, l’enregistrement reste sur le téléphone et est envoyé dès que vous êtes de nouveau en ligne. La liste **Enregistrer une réunion** l’affiche avec les options **Envoyer maintenant** et **Supprimer**. **Supprimer** efface l’enregistrement en attente du téléphone et de la liste. Si l’enregistrement n’a pas pu être supprimé, il reste dans la liste pour que vous puissiez réessayer.

Si vous fermez l’application pendant l’enregistrement, la partie déjà enregistrée est conservée et envoyée.

## Montre Wear OS

L’application Android inclut une application compagnon pour Wear OS 4 et les versions ultérieures, sans connexion distincte : [Parler en direct](talk-live.md#on-your-watch) depuis votre poignet, une complication, une tuile et une liste de tâches (**Talk**, **Marquer comme fait** et **Mettre en attente**), ainsi que l’enregistrement de notes de réunion. Consultez [Application pour montre Wear OS](wear-os.md).

## Partager vers The Machine

Dans n’importe quelle application, touchez Partager et choisissez The Machine. Une **Nouvelle tâche** s’ouvre avec le texte, le lien ou les fichiers partagés. Vérifiez le contenu, ajoutez une date si vous le souhaitez, puis ajoutez la tâche. Rien n’est ajouté avant que vous le fassiez.

Un fichier seul suffit, par exemple une facture ou une lettre. Votre Machine lit le texte d’un PDF et complète la tâche : de quoi il s’agit, l’étape suivante et sa date. Le fichier est envoyé directement à votre Machine et y reste.

Le tableau de bord installé comme application sur Android permet aussi de partager du contenu : choisissez-le dans la feuille de partage, comme pour les autres applications.

Les forfaits et la facturation ne sont pas affichés dans l’application. **Ouvrir le compte** reste disponible dans **Paramètres** pour supprimer votre compte.
