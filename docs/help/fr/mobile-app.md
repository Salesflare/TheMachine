---
title: L’application mobile
area: getting-started
summary: The Machine sur iPhone et Android : des notifications pour vos tâches et le partage vers The Machine depuis n’importe quelle appli.
covers: mobile-app
code: notify.py, assistant.py, file_text.py, dashboard/new-todo.js, dashboard/settings-device.js, dashboard/setup-card.js, dashboard/settings-apps.js, sw.js, manifest.webmanifest
order: 3
keywords: ios, android, app store, play store, share sheet, share, phone, mobile, push, siri, shortcuts, voice, wear os, watch
translated: 889ad986b1f8da56
---
L’application mobile ouvre votre propre tableau de bord, avec la même session que sur le Web. Téléchargez-la sur l’[App Store](https://apps.apple.com/app/id6829875215) pour iPhone et iPad, ou sur [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app) pour Android.

La tâche **Tirez le meilleur de The Machine**, en haut de la page Tâches, vous la propose. Dans le navigateur d’un téléphone, **Obtenir** ouvre la boutique. Sur un téléphone configuré pour afficher les sites pour ordinateur, les liens vers les deux boutiques s’affichent. Sur un ordinateur, un QR code à scanner avec votre téléphone s’affiche, avec les liens vers les deux boutiques.

Sur n’importe quel téléphone, [themachine.computer/app](https://themachine.computer/app) ouvre la bonne boutique. Dans **Paramètres**, **Applis**, les deux boutiques s’affichent en haut de la page, ou seule la boutique de votre téléphone si vous êtes sur un téléphone. Sur un ordinateur, vous y trouverez aussi l’application pour Windows, Mac et Linux : consultez [L’application de bureau](desktop-app.md).

## Connecter l’application

Sur une Machine hébergée, l’application se connecte avec votre compte. Sur une Machine auto-hébergée, ouvrez **Paramètres**, puis **Applis** sur un ordinateur : sous les boutiques, **Pas sur le Network ?** affiche un code. Installez l’application, puis scannez le code avec l’appareil photo de votre téléphone ou saisissez dans l’application l’adresse affichée en dessous. L’application vous demande confirmation avant de se connecter, et la connexion à votre Machine reste soumise à votre propre authentification.

**Se connecter avec** un service dans **Connexions** (Shortcut, Notion, Slack, Zoom et les autres) ouvre la page de connexion de votre téléphone. Une fois la connexion terminée, vous revenez dans l’application et la nouvelle connexion apparaît automatiquement dans **Connexions**.

Lorsque l’application n’arrive pas à joindre votre Machine, elle vous le signale et réessaie automatiquement. Sur Mac, l’application recharge aussi automatiquement la page si sa fenêtre est vide au retour de veille. Le message que vous étiez en train de rédiger dans un chat réapparaît également. Sur Mac ou sur iPad avec un clavier, Cmd+R recharge la page.

## Les liens s’ouvrent dans l’application

Sur une Machine hébergée, un lien vers votre tableau de bord s’ouvre dans l’application lorsqu’il est consulté sur votre téléphone. C’est le cas, par exemple, de **Ouvrir dans The Machine** ou de **Chat** sur une tâche dans Todoist, Microsoft To Do ou Google Tasks. Le lien ouvre la tâche ou son chat.

Les autres liens vers votre tableau de bord, les liens vers la Machine de quelqu’un d’autre et les liens qui ne sont pas ouverts avec l’application s’ouvrent toujours dans le navigateur. Les liens d’une Machine auto-hébergée continuent de s’ouvrir dans le navigateur : une application ne peut prendre en charge que les adresses avec lesquelles elle a été conçue.

## Notifications

À son premier lancement, l’application vous demande si elle peut envoyer des notifications. Touchez-en une pour ouvrir le contenu correspondant : une tâche apparaît en surbrillance dans votre liste, la notification du matin ouvre l’**Agenda** du jour, le récap d’équipe ouvre les tâches et une question de Fleet ouvre sa tâche. Aucun texte de tâche ne transite par Apple, Google ou le service de The Machine : ils ne transmettent qu’un message fixe, comme « Une tâche nécessite votre attention ».

L’application demande ensuite à votre propre Machine le titre et la prochaine étape de la tâche, par exemple « Répondre à Sam » avec « Envoyer à Sam : mardi à 10 h, ça marche ». La notification du matin indique ce qui vous attend et l’heure de votre première réunion, le récap d’équipe affiche ses premiers éléments et une mise à jour de Fleet indique ce qui s’est passé. Si elle n’arrive pas à joindre votre Machine, le message fixe reste affiché. Sur Android, elle indique le nombre de tâches en attente, par exemple « 2 tâches nécessitent votre attention ».

Une notification propose **Mettre en attente** (jusqu’à demain) et **Marquer comme fait**, ainsi que **Faire** pour une tâche qui n’a pas encore commencé. Ces actions fonctionnent après le déverrouillage du téléphone, sans ouvrir l’application. L’envoi et les étapes finales ouvrent toujours l’application. Une seule notification est envoyée par tâche : « Préparation en cours » devient « Prête », puis la notification disparaît une fois la tâche terminée ou mise en attente, dans l’application ou ailleurs.

Lorsqu’une étape que vous avez confirmée est terminée, sa notification indique **Fait** et précise ce qui s’est passé, jusqu’à ce que vous touchiez **Compris** dans Tâches. Sur iPhone, vous pouvez attendre votre prochaine ouverture de l’application.

Lorsque l’option **Texte dans les notifications** est désactivée dans **Paramètres**, **Sécurité**, le message fixe reste affiché. C’est aussi le cas si votre écran verrouillé masque le contenu des notifications. Si elle n’a rien à afficher, la notification indique « Touchez pour ouvrir ». Si votre téléphone n’arrive pas à joindre votre Machine à la réception d’une notification, il en affiche les détails dès qu’il se reconnecte.

Les mêmes règles s’appliquent aux notifications push sur le Web : vos choix pour chaque type dans [Notifications](notifications.md), vos [heures de travail](work-hours.md), et aucune notification lorsque vous utilisez un tableau de bord.

Chaque téléphone équipé de l’application apparaît dans **Paramètres**, **Notifications**, sous **Téléphone avec l’app**. **Retirer** arrête les notifications sur ce téléphone. Une Machine auto-hébergée a besoin de The Machine Network pour envoyer ces notifications. L’application fonctionne sans elles.

## Siri

Sur iPhone et iPad, Siri fonctionne avec The Machine sans configuration. Mentionnez le nom de l’application dans votre demande, par exemple « Ajoute une tâche dans The Machine ». Les mêmes raccourcis sont disponibles dans l’application Raccourcis.

- « Ajoute une tâche », avec vos propres mots.
- « Qu’est-ce qui est en cours avec quelqu’un ? » : vos tâches et promesses en cours avec une personne ou une entreprise.
- « Qu’est-ce que j’ai promis ? » : vos promesses en cours, de la plus proche échéance à la plus éloignée.
- « Mets une tâche en attente » (jusqu’à demain) ou « Marque une tâche comme faite ».
- « Envoie un brouillon », par e-mail, dans un chat ou dans un document : Siri affiche et lit le destinataire, l’objet, le brouillon en entier et ses pièces jointes, puis vous demande de confirmer. Le brouillon est envoyé au bout de 10 secondes. Vous pouvez encore **Annuler** dans le chat de la tâche. Si le brouillon a changé entre-temps, Siri lit la nouvelle version et vous demande à nouveau de confirmer. L’activité indique que l’envoi a été approuvé avec Siri.

Siri fonctionne uniquement lorsque le téléphone est déverrouillé. Votre Machine doit être à jour.

## Notifications de votre téléphone (Android)

L’application Android peut aussi transmettre à votre Machine les notifications de votre téléphone, pour que les messages de toutes vos applis arrivent dans vos tâches. Elle vous explique d’abord le fonctionnement, puis ouvre les paramètres Android pour autoriser l’accès aux notifications. Consultez [Notifications Android](android.md).

## Montre Wear OS

L’application Android inclut une application compagnon pour Wear OS 4 et versions ultérieures, sans connexion distincte : [Parler en direct](talk-live.md#on-your-watch) depuis votre poignet, une complication, une tuile et une liste de vos tâches (**Discussion**, **Marquer comme fait** et **Mettre en attente**), ainsi que l’enregistrement de notes de réunion. Consultez [Application pour montre Wear OS](wear-os.md).

## Partager vers The Machine

Dans n’importe quelle appli, touchez Partager et choisissez The Machine. Une **Nouvelle tâche** s’ouvre avec le texte, le lien ou les fichiers partagés. Vérifiez le contenu, ajoutez une date si vous le souhaitez, puis ajoutez la tâche. Rien n’est ajouté avant cette étape.

Un fichier seul suffit, par exemple une facture ou une lettre. Votre Machine lit le texte d’un PDF et remplit la tâche : son objet, la prochaine étape et sa date. Le fichier est envoyé directement à votre Machine et y reste.

Le tableau de bord installé comme application sur Android accepte aussi les éléments partagés : choisissez-le de la même façon dans le menu de partage.

Les forfaits et la facturation ne s’affichent pas dans l’application. L’option **Ouvrir le compte** reste accessible dans **Paramètres** pour supprimer votre compte.
