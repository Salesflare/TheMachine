---
title: L’application mobile
area: getting-started
summary: The Machine sur iPhone et Android : des notifications pour vos tâches et le partage vers The Machine depuis n’importe quelle application.
covers: mobile-app
code: notify.py, assistant.py, file_text.py, dashboard/new-todo.js, dashboard/settings-device.js, dashboard/setup-card.js, dashboard/settings-apps.js, sw.js, manifest.webmanifest
order: 3
keywords: ios, android, app store, play store, share sheet, share, phone, mobile, push, siri, shortcuts, voice, wear os, watch
translated: c372d7b1e218a420
---
L’application mobile ouvre votre propre tableau de bord, avec la même session que sur le Web. Téléchargez-la sur l’[App Store](https://apps.apple.com/app/id6829875215) pour iPhone et iPad, ou sur [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app) pour Android.

La tâche **Tirez le meilleur de The Machine**, en haut de la liste Tâches, vous le propose. Dans le navigateur d’un téléphone, **Obtenir** ouvre la boutique. Si le téléphone affiche les sites pour ordinateur, les deux liens vers les boutiques s’affichent. Sur un ordinateur, un QR code à scanner avec votre téléphone s’affiche, ainsi que les liens vers les deux boutiques.

Sur n’importe quel téléphone, [themachine.computer/app](https://themachine.computer/app) ouvre la bonne boutique. Dans **Paramètres**, **Applis**, les deux boutiques s’affichent en haut, ou seulement celle de votre téléphone si vous êtes sur un téléphone. Sur un ordinateur, vous y trouverez aussi l’application de bureau pour Windows, Mac et Linux : consultez [L’application de bureau](desktop-app.md).

## Connecter l’application

Sur une Machine hébergée, l’application se connecte avec votre compte. Sur une Machine auto-hébergée, ouvrez **Paramètres**, puis **Applis** sur un ordinateur : sous les boutiques, **Pas sur le Network ?** affiche un code. Installez l’application, puis scannez le code avec l’appareil photo de votre téléphone ou saisissez dans l’application l’adresse affichée en dessous. L’application vous demande confirmation avant de se connecter. Vous devez toujours vous connecter à votre Machine.

L’option **Se connecter avec** un service dans **Connexions** (Shortcut, Notion, Slack, Zoom et les autres) ouvre la fenêtre de connexion de votre téléphone. Une fois la connexion terminée, vous revenez dans l’application et la nouvelle connexion apparaît automatiquement dans **Connexions**.

Quand l’application ne parvient pas à joindre votre Machine, elle vous le signale et réessaie automatiquement. Sur Mac, elle rouvre aussi automatiquement la page si sa fenêtre est vide après la mise en veille. Le message de chat que vous étiez en train d’écrire réapparaît également. Sur Mac ou sur iPad avec un clavier, Cmd+R recharge la page.

## Les liens ouvrent l’application

Sur une Machine hébergée, un lien vers votre tableau de bord ouvre l’application s’il est consulté sur votre téléphone, par exemple **Ouvrir dans The Machine** ou **Chat** sur une tâche dans Todoist, Microsoft To Do ou Google Tasks. La tâche ou le chat correspondant s’ouvre.

Les autres liens vers votre tableau de bord, ceux vers la Machine d’une autre personne et tous les liens s’ouvrent dans le navigateur comme avant si l’application n’est pas ouverte. Les liens d’une Machine auto-hébergée continuent de s’ouvrir dans le navigateur : une application ne peut prendre en charge que les adresses avec lesquelles elle a été conçue.

## Notifications

À son premier lancement, l’application vous demande l’autorisation d’envoyer des notifications. Touchez-en une pour ouvrir le contenu correspondant : une tâche s’affiche dans votre liste et est mise en évidence, le récapitulatif du matin ouvre l’**Agenda** du jour, le récapitulatif de l’équipe ouvre les tâches et une question de Fleet ouvre sa tâche. Le texte d’une tâche ne transite jamais par Apple, Google ou le service de The Machine : ces services ne transmettent qu’un texte fixe, comme « Une tâche requiert votre attention ».

L’application demande ensuite à votre Machine le titre de la tâche et l’étape suivante, par exemple « Répondre à Sam » avec « Envoyer à Sam : mardi à 10 h, ça marche ». Le récapitulatif du matin indique ce qui vous attend et l’heure de votre premier rendez-vous, celui de l’équipe ses premiers éléments, et une mise à jour de Fleet ce qui s’est passé. Si l’application ne parvient pas à joindre votre Machine, le texte fixe reste affiché. Sur Android, il indique le nombre de tâches en attente, par exemple « 2 tâches requièrent votre attention ».

Une notification propose **Mettre en attente** (jusqu’à demain) et **Marquer comme fait**, ainsi que **Faire** pour une tâche qui n’a pas encore commencé. Ces actions fonctionnent après le déverrouillage du téléphone, sans ouvrir l’application. L’envoi et les étapes finales ouvrent toujours l’application. Une seule notification est envoyée par tâche : « Préparation » devient « Prête », puis la notification disparaît quand la tâche est faite ou mise en attente, ici ou ailleurs.

Quand une étape que vous avez confirmée est terminée, sa notification indique **Fait** et ce qui s’est passé, jusqu’à ce que vous touchiez **Compris** dans Tâches. Sur iPhone, vous pouvez attendre la prochaine ouverture de l’application.

Si l’option **Texte dans les notifications** est désactivée dans **Paramètres**, **Sécurité**, le texte fixe est conservé. C’est aussi le cas si l’écran verrouillé masque le contenu des notifications. Quand aucune information ne peut être affichée, le message « Touchez pour ouvrir » apparaît. Si votre téléphone ne parvient pas à joindre votre Machine à l’arrivée d’une notification, ses détails s’affichent dès que la connexion est rétablie.

Les mêmes règles que pour les notifications push sur le Web s’appliquent : vos choix pour chaque type dans [Notifications](notifications.md), vos [heures de travail](work-hours.md), et aucune notification lorsque vous utilisez un tableau de bord.

Chaque téléphone avec l’application apparaît dans **Paramètres**, **Notifications**, sous **Téléphone avec l’app**. **Retirer** désactive ses notifications. Une Machine auto-hébergée a besoin de The Machine Network pour les envoyer. L’application fonctionne sans elles.

## Siri

Sur iPhone et iPad, Siri fonctionne avec The Machine sans configuration. Indiquez le nom de l’application dans votre demande, par exemple « Ajoute une tâche dans The Machine ». Les mêmes raccourcis sont disponibles dans l’application Raccourcis.

- « Ajoute une tâche », avec vos propres mots.
- « Qu’est-ce qui est en cours avec quelqu’un ? » : vos tâches et promesses en cours avec une personne ou une entreprise.
- « Qu’est-ce que j’ai promis ? » : vos promesses en cours, en commençant par celle dont l’échéance est la plus proche.
- « Mets une tâche en attente » (jusqu’à demain) ou « Marque une tâche comme faite ».
- « Envoie un brouillon », par e-mail, par chat ou dans un document : Siri affiche et lit le destinataire, l’objet, le brouillon complet et ses pièces jointes, puis vous demande de confirmer. L’envoi a lieu après 10 secondes. Vous pouvez encore **Annuler** dans le chat de la tâche. Si le brouillon a changé entre-temps, Siri lit la nouvelle version et vous demande à nouveau de confirmer. L’activité indique que l’envoi a été approuvé avec Siri.

Siri fonctionne uniquement si le téléphone est déverrouillé. Votre Machine doit utiliser la dernière version.

## Notifications de votre téléphone (Android)

L’application Android peut aussi transmettre les notifications de votre téléphone à votre Machine, pour que les messages de toutes vos applications arrivent dans vos tâches. Elle vous explique d’abord le fonctionnement, puis ouvre les paramètres Android pour autoriser l’accès aux notifications. Consultez [Notifications Android](android.md).

## Montre Wear OS

L’application Android inclut une application compagnon pour Wear OS 4 et les versions ultérieures, sans connexion séparée : [Parler en direct](talk-live.md#on-your-watch) depuis votre poignet, une complication et une tuile pour vos tâches prioritaires (**Parler**, **Marquer comme fait** et **Mettre en attente**), ainsi que l’enregistrement de notes de réunion. Consultez [Application The Machine pour montre Wear OS](wear-os.md).

## Partager vers The Machine

Dans n’importe quelle application, touchez Partager et choisissez The Machine. Une **Nouvelle tâche** s’ouvre avec le texte, le lien ou les fichiers que vous avez partagés. Vérifiez-les, ajoutez une date si vous le souhaitez, puis ajoutez la tâche. Rien n’est ajouté avant votre confirmation.

Un fichier seul suffit, comme une facture ou une lettre. Votre Machine lit le texte d’un PDF et remplit la tâche : son contenu, l’étape suivante et sa date. Le fichier est envoyé directement à votre Machine et y reste.

Le tableau de bord installé comme application sur Android peut aussi recevoir des éléments partagés : choisissez-le dans la feuille de partage, comme les autres applications.

Les forfaits et la facturation ne s’affichent pas dans l’application. **Ouvrir le compte** reste disponible dans **Paramètres** pour supprimer votre compte.
