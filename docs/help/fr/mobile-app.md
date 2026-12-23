---
title: L’application mobile
area: getting-started
summary: The Machine en application sur iPhone et Android : notifications pour vos tâches, partage vers The Machine depuis n’importe quelle appli et enregistrement de notes de réunion sur Android.
covers: mobile-app
code: notify.py, assistant.py, file_text.py, dashboard/new-todo.js, dashboard/settings-device.js, dashboard/setup-card.js, dashboard/settings-apps.js, sw.js, manifest.webmanifest, mobile/android/app/src/main/java/computer/themachine/app/PhoneRecorderService.kt
order: 3
keywords: ios, android, app store, play store, share sheet, share, phone, mobile, push, siri, shortcuts, voice, wear os, watch, record, recording, meeting notes
translated: 92210b217f0e295b
---
L’application mobile ouvre votre propre tableau de bord, avec la même session que sur le Web. Téléchargez-la sur l’[App Store](https://apps.apple.com/app/id6829875215) pour iPhone et iPad, ou sur [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app) pour Android.

La tâche **Tirez le meilleur de The Machine**, en haut de Tâches, vous le propose. Dans le navigateur d’un téléphone, **Obtenir** ouvre la boutique. Sur un téléphone configuré pour afficher les sites pour ordinateur, les liens vers les deux boutiques s’affichent. Sur un ordinateur, un QR code à scanner avec votre téléphone s’affiche, avec les liens vers les deux boutiques.

Sur n’importe quel téléphone, [themachine.computer/app](https://themachine.computer/app) ouvre la bonne boutique. Dans **Paramètres**, **Applis**, les deux boutiques s’affichent en haut, ou seule celle de votre téléphone si vous êtes sur un téléphone. Sur un ordinateur, l’appli de bureau pour Windows, Mac et Linux s’affiche aussi : consultez [L’application de bureau](desktop-app.md).

## Connecter l’application

Sur une Machine hébergée, l’application se connecte avec votre compte. Sur une Machine auto-hébergée, ouvrez **Paramètres**, puis **Applis** sur un ordinateur : sous les boutiques, **Pas sur le Network ?** affiche un code. Installez l’application, puis scannez le code avec l’appareil photo du téléphone, ou saisissez dans l’application l’adresse affichée en dessous. L’application vous demande confirmation avant de se connecter, et la connexion à votre Machine reste soumise à votre propre identifiant.

Sur Android, **Se déconnecter**, dans **Paramètres**, puis **Compte**, vous ramène à l’écran de connexion de l’application.

**Se connecter avec** un service dans **Connexions** (Shortcut, Notion, Slack, Zoom et les autres) ouvre l’écran de connexion de votre téléphone. Une fois la connexion terminée, vous revenez dans l’application, et la nouvelle connexion apparaît automatiquement dans **Connexions**.

Quand l’application n’arrive pas à joindre votre Machine, elle vous le signale et réessaie automatiquement. Sur Mac, elle rouvre aussi automatiquement la page si sa fenêtre est vide après la mise en veille. Le message que vous étiez en train de rédiger dans un chat réapparaît également. Sur Mac ou sur iPad avec un clavier, Cmd+R recharge la page.

## Les liens ouvrent l’application

Sur une Machine hébergée, un lien vers votre tableau de bord s’ouvre dans l’application quand vous l’ouvrez sur votre téléphone, par exemple **Ouvrir dans The Machine** ou **Chat** sur une tâche dans Todoist, Microsoft To Do ou Google Tasks. Le lien ouvre la tâche ou son chat.

Le lien **Ouvrir dans The Machine** dans le corps d’une copie depuis TickTick ouvre également la tâche dans l’application.

Les autres liens vers votre tableau de bord, les liens vers la Machine d’une autre personne et les liens ouverts sans l’application s’ouvrent dans le navigateur comme avant. Les liens d’une Machine auto-hébergée continuent de s’ouvrir dans le navigateur : une application ne peut revendiquer que les adresses pour lesquelles elle a été conçue.

## Notifications

À son premier lancement, l’application vous demande l’autorisation d’envoyer des notifications. Touchez-en une pour ouvrir l’élément concerné : une tâche s’affiche dans votre liste et est mise en évidence, le récap du matin ouvre la journée en cours dans **Agenda**, le récap de l’équipe ouvre Tâches et une question de Fleet ouvre la tâche correspondante. Le texte d’une tâche ne transite ni par Apple, ni par Google, ni par le service de The Machine : ces services ne font que transmettre un message fixe, comme « Une tâche a besoin de vous ».

L’application demande ensuite à votre Machine le titre de la tâche et l’étape suivante, par exemple « Répondre à Sam » avec « Envoyer à Sam : mardi à 10 h, ça me va ». Le récap du matin indique ce qui vous attend et l’heure de votre première réunion, le récap de l’équipe ses premiers éléments et une mise à jour de Fleet ce qui s’est passé. Si elle n’arrive pas à joindre votre Machine, le message fixe reste affiché. Sur Android, la notification indique le nombre de tâches en attente, par exemple « 2 tâches ont besoin de vous ».

Une notification propose **Mettre en attente** (jusqu’au lendemain) et **Marquer comme fait**, ainsi que **Faire** pour une tâche qui n’a pas encore commencé. Ces actions fonctionnent après le déverrouillage du téléphone, sans ouvrir l’application. L’envoi et les dernières étapes ouvrent toujours l’application. Une seule notification est envoyée par tâche : « Préparation en cours » devient « Prête », puis disparaît lorsque la tâche est terminée ou mise en attente, dans l’application ou ailleurs.

Lorsqu’une étape que vous avez confirmée est effectuée, sa notification indique **Fait** et précise ce qui s’est passé, jusqu’à ce que vous touchiez **Compris** dans Tâches. Sur iPhone, vous pouvez attendre la prochaine ouverture de l’application.

Si l’option **Texte dans les notifications** est désactivée dans **Paramètres**, puis **Sécurité**, seul le message fixe s’affiche. C’est aussi le cas si l’écran verrouillé masque le contenu des notifications. Si aucune information ne peut être affichée, le message « Touchez pour ouvrir » apparaît. Si votre téléphone n’arrive pas à joindre votre Machine quand une notification arrive, les détails s’affichent dès qu’il est de nouveau en ligne.

Les notifications suivent les mêmes règles que les notifications push sur le Web : vos choix pour chaque type dans [Notifications](notifications.md), vos [heures de travail](work-hours.md), et aucune notification lorsque vous utilisez un tableau de bord.

Chaque téléphone équipé de l’application apparaît dans **Paramètres**, puis **Notifications**, sous **Téléphone avec l’app**. **Retirer** désactive ses notifications. Une Machine auto-hébergée a besoin de The Machine Network pour les envoyer. L’application fonctionne sans elles.

Sur le téléphone, touchez **Envoyer un test** sous **Cet appareil**. Si le test indique que les notifications sont désactivées et que **Activer** apparaît, touchez-le pour reconfigurer ce téléphone.

## Siri

Sur iPhone et iPad, Siri fonctionne avec The Machine sans configuration. Dites le nom de l’application dans votre demande, par exemple « Ajoute une tâche dans The Machine ». Les mêmes raccourcis sont disponibles dans l’application Raccourcis.

- « Ajoute une tâche », avec vos propres mots.
- « Qu’est-ce qui est en cours avec quelqu’un ? » : vos tâches en cours et vos promesses envers une personne ou une entreprise.
- « Qu’est-ce que j’ai promis ? » : vos promesses en cours, classées par échéance la plus proche.
- « Mets une tâche en attente » (jusqu’au lendemain) ou « Marque une tâche comme faite ».
- « Envoie un brouillon », par e-mail, par chat ou dans un document : Siri affiche et lit le destinataire, l’objet, le brouillon complet et ses pièces jointes, puis vous demande confirmation. L’envoi a lieu au bout de 10 secondes. Vous pouvez encore **Annuler** dans le chat de la tâche. Si le brouillon a changé entre-temps, Siri lit la nouvelle version et vous demande confirmation à nouveau. L’activité indique que l’envoi a été approuvé avec Siri.

Siri fonctionne uniquement si le téléphone est déverrouillé. La Machine doit être à jour.

## Notifications de votre téléphone (Android)

L’application Android peut aussi transmettre à votre Machine les notifications de votre téléphone, pour que les messages de n’importe quelle appli arrivent dans vos tâches. Elle vous explique d’abord le fonctionnement, puis ouvre les paramètres Android pour autoriser l’accès aux notifications. Consultez [Notifications Android](android.md).

## Enregistrer des notes de réunion (Android)

Dans l’application Android, touchez **+** en haut, puis choisissez **Enregistrer une réunion**. Un message vous rappelle d’informer les participants que vous enregistrez la réunion. L’enregistrement ne commence que lorsque vous touchez **Démarrer l’enregistrement**.

Pour lancer l’enregistrement depuis l’extérieur de l’application, maintenez le doigt sur l’icône de The Machine, puis touchez **Enregistrer une réunion**, ou ajoutez la tuile **Enregistrer une réunion** aux réglages rapides ou le widget à votre écran d’accueil.

L’enregistrement continue même si l’écran est éteint ou si vous utilisez une autre application. La notification affiche la durée, **Mettre en pause** ou **Reprendre**, et **Arrêter**. Un appel met l’enregistrement en pause, qui reprend à la fin de l’appel. La durée maximale est de 2 h.

Votre Machine transforme l’enregistrement en notes de réunion et en tâches de suivi, comme pour un enregistrement depuis la [montre](wear-os.md#record-meeting-notes). Elle nomme les notes d’après la réunion de l’agenda qui a lieu à ce moment-là, s’il n’y en a qu’une seule. Chaque extrait de 30 secondes est supprimé du téléphone une fois transmis à votre Machine.

Au début d’une réunion en personne inscrite dans votre agenda, avec quelqu’un d’autre et sans lien vidéo, le téléphone vous demande **Enregistrer <meeting> ?**. Touchez le message pour ouvrir **Enregistrer une réunion**, avec le nom de la réunion, puis touchez **Démarrer l’enregistrement**. Les notes seront ajoutées à cette réunion. Désactivez l’option **Proposer d’enregistrer les réunions en personne** sur le même écran.

Sans connexion, l’enregistrement reste sur le téléphone et est envoyé dès que vous êtes de nouveau en ligne. **Enregistrer une réunion** l’affiche avec les options **Envoyer maintenant** et **Supprimer**. **Supprimer** efface du téléphone et de la liste l’enregistrement en attente. Si la suppression échoue, l’enregistrement reste dans la liste pour que vous puissiez réessayer.

Si vous fermez l’application pendant l’enregistrement, la partie déjà enregistrée est conservée et envoyée.

## Montre Wear OS

L’application Android inclut une application compagnon pour Wear OS 4 et les versions ultérieures, sans connexion séparée : [Parler en direct](talk-live.md#on-your-watch) depuis votre poignet, une complication, une tuile et une liste de tâches (**Parler**, **Marquer comme fait** et **Mettre en attente**), ainsi que l’enregistrement de notes de réunion. Consultez [Application Wear OS pour montre](wear-os.md).

## Partager avec The Machine

Dans n’importe quelle appli, touchez Partager et choisissez The Machine. Une **Nouvelle tâche** s’ouvre avec le texte, le lien ou les fichiers que vous avez partagés. Vérifiez le contenu, ajoutez une date si vous le souhaitez, puis ajoutez la tâche. Rien n’est ajouté avant votre confirmation.

Sur iPhone ou iPad, partagez plusieurs éléments à la suite, puis ouvrez l’application : ils s’y trouvent tous, dans l’ordre du partage. Si un élément ne tient pas dans une tâche (5 fichiers), il s’ouvre la prochaine fois que vous lancez l’application.

Un fichier seul suffit, par exemple une facture ou une lettre. Votre Machine lit le texte d’un PDF et renseigne la tâche : de quoi il s’agit, l’étape suivante et sa date. Le fichier est envoyé directement à votre Machine et y reste.

Le tableau de bord installé comme application sur Android accepte aussi les partages : choisissez-le dans la feuille de partage, comme pour les autres applications.

Les abonnements et la facturation ne s’affichent pas dans l’application. L’option **Ouvrir le compte** reste disponible dans **Paramètres** pour supprimer votre compte.
