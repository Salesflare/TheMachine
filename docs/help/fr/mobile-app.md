---
title: L’application mobile
area: getting-started
summary: The Machine sur iPhone et Android : notifications pour vos tâches, partage vers The Machine depuis n’importe quelle appli et enregistrement de notes de réunion sur Android.
covers: mobile-app
code: notify.py, assistant.py, file_text.py, dashboard/new-todo.js, dashboard/settings-device.js, dashboard/setup-card.js, dashboard/settings-apps.js, sw.js, manifest.webmanifest, mobile/android/app/src/main/java/computer/themachine/app/PhoneRecorderService.kt
order: 3
keywords: ios, android, app store, play store, share sheet, share, phone, mobile, push, siri, shortcuts, voice, wear os, watch, record, recording, meeting notes
translated: fc1cf68e0edde42b
---
L’application mobile ouvre votre propre tableau de bord, avec la même session que sur le Web. Téléchargez-la sur l’[App Store](https://apps.apple.com/app/id6829875215) pour iPhone et iPad, ou sur [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app) pour Android.

La tâche **Tirez le meilleur de The Machine**, en haut de la liste des tâches, vous la recommande. Dans le navigateur d’un téléphone, **Obtenir** ouvre la boutique. Sur un téléphone configuré pour afficher les sites pour ordinateur, les liens vers les deux boutiques s’affichent. Sur un ordinateur, un QR code à scanner avec votre téléphone s’affiche, avec les liens vers les deux boutiques.

Sur n’importe quel téléphone, [themachine.computer/app](https://themachine.computer/app) ouvre la bonne boutique. Dans **Paramètres**, **Applis**, les deux boutiques s’affichent en haut, ou seule celle de votre téléphone si vous êtes sur un téléphone. Sur un ordinateur, l’application pour Windows, Mac et Linux est également disponible : consultez [L’application de bureau](desktop-app.md).

## Connecter l’application

Sur une Machine hébergée, l’application se connecte avec votre compte. Sur une Machine auto-hébergée, ouvrez **Paramètres**, puis **Applis** sur un ordinateur. Sous les boutiques, **Pas sur le Network ?** affiche un code. Installez l’application, puis scannez le code avec l’appareil photo de votre téléphone ou saisissez dans l’application l’adresse affichée sous le code. L’application vous demande confirmation avant de se connecter, et la connexion à votre Machine reste protégée par votre propre identifiant.

**Se connecter avec** un service dans **Connexions** (Shortcut, Notion, Slack, Zoom et les autres) ouvre la page de connexion de votre téléphone. Une fois la connexion terminée, vous revenez dans l’application et la nouvelle connexion apparaît automatiquement dans **Connexions**.

Quand l’application ne parvient pas à joindre votre Machine, elle vous le signale et réessaie automatiquement. Sur Mac, si la fenêtre de l’application est vide après la mise en veille, la page se recharge automatiquement quand vous la rouvrez. Le message que vous étiez en train de rédiger dans un chat réapparaît aussi. Sur Mac ou sur iPad avec un clavier, Cmd+R recharge la page.

## Les liens ouvrent l’application

Sur une Machine hébergée, un lien vers votre tableau de bord ouvre l’application si elle est installée sur votre téléphone, par exemple **Ouvrir dans The Machine** ou **Chat** sur une tâche dans Todoist, Microsoft To Do ou Google Tasks. Le lien ouvre la tâche ou son chat.

Les autres liens vers votre tableau de bord, ceux vers la Machine de quelqu’un d’autre et les liens qui n’ouvrent pas l’application s’affichent toujours dans le navigateur. Les liens d’une Machine auto-hébergée continuent de s’ouvrir dans le navigateur : une application ne peut revendiquer que les adresses avec lesquelles elle a été créée.

## Notifications

À son premier lancement, l’application vous demande l’autorisation d’envoyer des notifications. Touchez une notification pour ouvrir l’élément concerné : une tâche apparaît dans votre liste, en surbrillance ; la notification du matin ouvre la journée dans **Agenda** ; le briefing d’équipe ouvre les tâches ; une question de Fleet ouvre la tâche correspondante. Le texte d’une tâche ne transite jamais par Apple, Google ou le service de The Machine. Ces services ne transmettent qu’un message fixe, comme « Une tâche vous attend ».

L’application demande ensuite à votre Machine le titre de la tâche et l’étape suivante, par exemple « Répondre à Sam » avec « Envoyer à Sam : mardi à 10 h, ça marche ». La notification du matin indique ce qui vous attend et l’heure de votre premier rendez-vous ; celle du briefing d’équipe affiche les premiers éléments ; celle d’une mise à jour Fleet indique ce qui s’est passé. Si l’application ne parvient pas à joindre votre Machine, le message fixe reste affiché. Sur Android, la notification indique le nombre de tâches en attente, par exemple « 2 tâches vous attendent ».

Une notification propose **Mettre en attente** (jusqu’à demain) et **Marquer comme fait**, ainsi que **Faire** pour une tâche qui n’a pas encore commencé. Ces actions fonctionnent après le déverrouillage du téléphone, sans ouvrir l’application. L’envoi et les étapes finales ouvrent toujours l’application. Une seule notification est envoyée par tâche : « Préparation » devient « Prête », puis la notification disparaît quand la tâche est faite ou mise en attente, ici ou ailleurs.

Lorsqu’une étape que vous avez confirmée est terminée, sa notification indique **Fait** et ce qui s’est passé. Elle reste affichée jusqu’à ce que vous touchiez **Compris** dans la liste des tâches. Sur iPhone, vous pouvez attendre votre prochaine ouverture de l’application.

Si l’option **Texte dans les notifications** est désactivée dans **Paramètres**, **Sécurité**, le message fixe s’affiche. C’est aussi le cas si votre écran verrouillé masque le contenu des notifications. Quand aucune information ne peut être affichée, le message « Touchez pour ouvrir » apparaît. Si votre téléphone ne parvient pas à joindre votre Machine à l’arrivée d’une notification, ses détails s’affichent dès que la connexion est rétablie.

Les notifications suivent les mêmes règles que les notifications push sur le Web : vos choix pour chaque type dans [Notifications](notifications.md), vos [heures de travail](work-hours.md), et aucune notification lorsque vous utilisez un tableau de bord.

Chaque téléphone équipé de l’application apparaît dans **Paramètres**, **Notifications**, sous le nom **Téléphone avec l’app**. **Retirer** désactive ses notifications. Une Machine auto-hébergée a besoin de The Machine Network pour les envoyer. L’application fonctionne sans elles.

## Siri

Sur iPhone et iPad, Siri fonctionne avec The Machine sans configuration. Dites le nom de l’application dans votre demande, par exemple « Ajouter une tâche dans The Machine ». Les mêmes raccourcis sont disponibles dans l’application Raccourcis.

- « Ajouter une tâche », avec vos propres mots.
- « Qu’est-ce qui est en cours avec quelqu’un ? » : vos tâches ouvertes et vos promesses avec une personne ou une entreprise.
- « Qu’est-ce que j’ai promis ? » : vos promesses ouvertes, classées par échéance, de la plus proche à la plus éloignée.
- « Mettre une tâche en attente » (jusqu’à demain) ou « Marquer une tâche comme faite ».
- « Envoyer un brouillon », par e-mail, chat ou dans un document : Siri affiche et lit le destinataire, l’objet, le brouillon complet et ses pièces jointes, puis vous demande confirmation. Le brouillon est envoyé après 10 secondes. Vous pouvez encore choisir **Annuler** dans le chat de la tâche. Si le brouillon a changé entre-temps, Siri lit la nouvelle version et vous demande à nouveau confirmation. L’activité indique que l’envoi a été approuvé avec Siri.

Siri fonctionne uniquement lorsque le téléphone est déverrouillé. Votre Machine doit être à jour.

## Notifications de votre téléphone (Android)

L’application Android peut aussi transmettre les notifications de votre téléphone à votre Machine, pour que les messages de n’importe quelle appli arrivent dans vos tâches. Elle vous explique d’abord le fonctionnement, puis ouvre les paramètres Android pour autoriser l’accès aux notifications. Consultez [Notifications Android](android.md).

## Enregistrer des notes de réunion (Android)

Touchez de façon prolongée l’icône de The Machine, puis touchez **Enregistrer une réunion**. Vous pouvez aussi ajouter la tuile **Enregistrer une réunion** aux réglages rapides ou le widget à l’écran d’accueil. Un message vous rappelle d’informer les personnes présentes que vous enregistrez la réunion. L’enregistrement commence uniquement lorsque vous touchez **Démarrer l’enregistrement**.

L’enregistrement continue même si l’écran est éteint ou si vous utilisez une autre application. La notification affiche la durée et les options **Mettre en pause**, **Reprendre** et **Arrêter**. Un appel met l’enregistrement en pause, qui reprend à la fin de l’appel. Durée maximale : 2 h.

Votre Machine transforme l’enregistrement en notes de réunion et en tâches de suivi, comme pour un enregistrement depuis la [montre](wear-os.md#record-meeting-notes). Si une seule réunion de l’Agenda a lieu à ce moment-là, les notes portent son nom. Chaque extrait de 30 secondes est supprimé du téléphone une fois transmis à votre Machine.

Sans connexion, l’enregistrement reste sur le téléphone et est envoyé dès que vous êtes de nouveau en ligne. **Enregistrer une réunion** affiche l’enregistrement avec les options **Envoyer maintenant** et **Supprimer**. Si vous fermez l’application pendant l’enregistrement, ce qui a déjà été enregistré est conservé et envoyé.

## Montre Wear OS

L’application Android est fournie avec une application compagnon pour Wear OS 4 et versions ultérieures, sans connexion distincte. Elle permet d’utiliser [Parler en direct](talk-live.md#on-your-watch) depuis votre poignet, ainsi qu’une complication, une tuile et une liste de tâches (**Parler**, **Marquer comme fait** et **Mettre en attente**), et d’enregistrer des notes de réunion. Consultez [Application Wear OS pour montre](wear-os.md).

## Partager avec The Machine

Dans n’importe quelle appli, touchez Partager et choisissez The Machine. Une **Nouvelle tâche** s’ouvre avec le texte, le lien ou les fichiers partagés. Vérifiez la tâche, ajoutez une date si vous le souhaitez, puis ajoutez-la. Rien n’est ajouté avant votre confirmation.

Vous pouvez partager un fichier seul, par exemple une facture ou une lettre. Votre Machine lit le texte d’un PDF et complète la tâche : son objet, l’étape suivante et son échéance. Le fichier est envoyé directement à votre Machine et y reste.

Vous pouvez aussi partager des éléments avec le tableau de bord installé comme application sur Android : choisissez-le dans le menu de partage, comme vous le feriez avec une autre appli.

Les forfaits et la facturation ne sont pas affichés dans l’application. **Ouvrir le compte** reste accessible dans **Paramètres**, pour supprimer votre compte.
