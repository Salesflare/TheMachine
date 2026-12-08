---
title: L’application mobile
area: getting-started
summary: The Machine sur iPhone et Android : notifications pour vos tâches, partage vers The Machine depuis n’importe quelle application et enregistrement de notes de réunion sur Android.
covers: mobile-app
code: notify.py, assistant.py, file_text.py, dashboard/new-todo.js, dashboard/settings-device.js, dashboard/setup-card.js, dashboard/settings-apps.js, sw.js, manifest.webmanifest, mobile/android/app/src/main/java/computer/themachine/app/PhoneRecorderService.kt
order: 3
keywords: ios, android, app store, play store, share sheet, share, phone, mobile, push, siri, shortcuts, voice, wear os, watch, record, recording, meeting notes
translated: 0801c5514c029e53
---
L’application mobile ouvre votre propre tableau de bord, avec la même session que sur le Web. Téléchargez-la sur l’[App Store](https://apps.apple.com/app/id6829875215) pour iPhone et iPad, ou sur [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app) pour Android.

La tâche **Tirez le meilleur de The Machine**, en haut de la liste des tâches, vous propose de l’installer. Dans le navigateur de votre téléphone, **Obtenir** ouvre la boutique. Si votre téléphone affiche les sites pour ordinateur, les liens vers les deux boutiques s’affichent. Sur un ordinateur, un QR code à scanner avec votre téléphone s’affiche, avec les liens vers les deux boutiques.

Sur n’importe quel téléphone, [themachine.computer/app](https://themachine.computer/app) ouvre la bonne boutique. Dans **Paramètres**, **Applis**, les deux boutiques apparaissent en haut, ou seule la boutique de votre téléphone s’affiche sur un téléphone. Sur un ordinateur, l’application pour ordinateur y figure aussi, pour Windows, Mac et Linux : consultez [L’application de bureau](desktop-app.md).

## Connecter l’application

Sur une Machine hébergée, l’application se connecte avec votre compte. Sur une Machine auto-hébergée, ouvrez **Paramètres**, puis **Applis** sur un ordinateur : sous les boutiques, **Pas sur le Network ?** affiche un code. Installez l’application, puis scannez le code avec l’appareil photo de votre téléphone, ou saisissez dans l’application l’adresse affichée dessous. L’application vous demande confirmation avant de se connecter. La connexion à votre Machine reste également soumise à votre propre authentification.

**Se connecter avec** un service sous **Connexions** (Shortcut, Notion, Slack, Zoom et les autres) ouvre la page de connexion du service sur votre téléphone. Une fois la connexion terminée, vous revenez dans l’application et la nouvelle connexion apparaît automatiquement dans **Connexions**.

Quand l’application n’arrive pas à joindre votre Machine, elle vous le signale et réessaie automatiquement. Sur Mac, elle rouvre aussi automatiquement la page si la fenêtre est vide au réveil, et le message que vous étiez en train de rédiger dans un chat réapparaît. Sur Mac ou sur iPad avec un clavier, Cmd+R recharge la page.

## Les liens ouvrent l’application

Sur une Machine hébergée, un lien vers votre tableau de bord ouvre l’application s’il est consulté sur votre téléphone, comme **Ouvrir dans The Machine** ou **Chat** sur une tâche dans Todoist, Microsoft To Do ou Google Tasks. Le lien ouvre la tâche ou son chat.

Les autres liens vers votre tableau de bord, les liens vers la Machine de quelqu’un d’autre et les liens ouverts sans l’application continuent de s’ouvrir dans le navigateur. Les liens d’une Machine auto-hébergée s’ouvrent toujours dans le navigateur : une application ne peut prendre en charge que les adresses pour lesquelles elle a été conçue.

## Notifications

À son premier lancement, l’application vous demande l’autorisation d’envoyer des notifications. Touchez une notification pour ouvrir son contenu : une tâche apparaît en surbrillance dans votre liste, celle du matin ouvre l’Agenda du jour, le point d’équipe ouvre les tâches et une question de Fleet ouvre la tâche correspondante. Le texte d’une tâche ne transite jamais par Apple, Google ni le service de The Machine : ces services ne transmettent qu’un message prédéfini, comme « Une tâche a besoin de vous ».

L’application demande ensuite à votre Machine le titre de la tâche et l’étape suivante, par exemple « Répondre à Sam » et « Envoyer à Sam : mardi à 10 h, ça marche ». La notification du matin indique ce qui vous attend et l’heure de votre premier rendez-vous, celle du point d’équipe ses premiers éléments et celle d’une mise à jour de Fleet ce qui s’est passé. Si elle n’arrive pas à joindre votre Machine, le message prédéfini reste affiché. Sur Android, la notification indique le nombre de tâches en attente, par exemple « 2 tâches ont besoin de vous ».

Une notification propose **Mettre en attente** (jusqu’au lendemain) et **Marquer comme fait**, ainsi que **Faire** pour une tâche qui n’a pas encore commencé. Ces actions fonctionnent après le déverrouillage du téléphone, sans ouvrir l’application. L’envoi et les dernières étapes ouvrent toujours l’application. Il n’y a qu’une notification par tâche : « Préparation » devient « Prête », puis la notification disparaît lorsque la tâche est faite ou mise en attente, dans l’application ou ailleurs.

Quand une étape que vous avez confirmée est exécutée, sa notification indique **Fait** et ce qui s’est passé, jusqu’à ce que vous touchiez **Compris** dans les tâches. Sur iPhone, vous pouvez attendre la prochaine ouverture de l’application.

Si vous désactivez **Texte dans les notifications** dans **Paramètres**, **Sécurité**, le message prédéfini reste affiché. C’est aussi le cas si l’écran verrouillé masque le contenu des notifications. Si rien ne peut être affiché, le message « Touchez pour ouvrir » apparaît. Si votre téléphone n’arrive pas à joindre votre Machine à la réception d’une notification, les détails s’affichent une fois la connexion rétablie.

Les notifications suivent les mêmes règles que les notifications push sur le Web : vos choix par type dans [Notifications](notifications.md), vos [heures de travail](work-hours.md) et aucune notification quand vous utilisez un tableau de bord.

Chaque téléphone équipé de l’application apparaît dans **Paramètres**, **Notifications**, sous **Téléphone avec l’app**. **Retirer** désactive ses notifications. Une Machine auto-hébergée a besoin de The Machine Network pour envoyer des notifications. L’application fonctionne sans elles.

## Siri

Sur iPhone et iPad, Siri fonctionne avec The Machine sans configuration. Dites le nom de l’application dans votre demande, par exemple « Ajouter une tâche dans The Machine ». Les mêmes raccourcis sont disponibles dans l’app Raccourcis.

- « Ajouter une tâche », avec vos propres mots.
- « Qu’est-ce qui est en cours avec quelqu’un ? » : vos tâches en cours et vos promesses concernant une personne ou une entreprise.
- « Qu’est-ce que j’ai promis ? » : vos promesses en cours, de la plus proche échéance à la plus lointaine.
- « Mettre une tâche en attente » (jusqu’au lendemain) ou « Marquer une tâche comme faite ».
- « Envoyer un brouillon », par e-mail, dans un chat ou dans un document : Siri affiche et lit le destinataire, l’objet, le brouillon complet et ses pièces jointes, puis vous demande confirmation. L’envoi a lieu après 10 secondes. Vous pouvez encore **Annuler** dans le chat de la tâche. Si le brouillon a changé entre-temps, Siri lit la nouvelle version et vous redemande confirmation. L’activité indique que l’envoi a été approuvé avec Siri.

Siri fonctionne uniquement lorsque le téléphone est déverrouillé. Votre Machine doit être à jour.

## Notifications de votre téléphone (Android)

L’application Android peut aussi transférer les notifications de votre téléphone vers votre Machine, pour que les messages de n’importe quelle application arrivent dans vos tâches. Elle vous explique d’abord le fonctionnement, puis ouvre les paramètres Android pour autoriser l’accès aux notifications. Consultez [Notifications Android](android.md).

## Enregistrer des notes de réunion (Android)

Maintenez le doigt sur l’icône de The Machine, puis touchez **Enregistrer une réunion**. Un message vous rappelle d’informer les personnes présentes que vous enregistrez la réunion. L’enregistrement démarre uniquement lorsque vous touchez **Démarrer l’enregistrement**.

L’enregistrement continue même si l’écran est éteint ou si vous utilisez une autre application. La notification affiche la durée, **Mettre en pause** ou **Reprendre**, et **Arrêter**. Un appel met l’enregistrement en pause, qui reprend à la fin de l’appel. L’enregistrement peut durer jusqu’à 2 heures.

Votre Machine en fait des notes de réunion et des tâches de suivi, comme avec un enregistrement depuis la [montre](wear-os.md#record-meeting-notes). Si une seule réunion de l’Agenda est en cours à ce moment-là, les notes portent son nom. Chaque extrait de 30 secondes est supprimé du téléphone dès que votre Machine l’a reçu.

Sans connexion, l’enregistrement reste sur le téléphone et est envoyé une fois la connexion rétablie. **Enregistrer une réunion** l’affiche avec les options **Envoyer maintenant** et **Supprimer**. Si l’application se ferme pendant l’enregistrement, ce qui a déjà été enregistré est conservé et envoyé.

## Montre Wear OS

L’application Android inclut une application compagnon pour Wear OS 4 et versions ultérieures, sans connexion séparée : [Parler en direct](talk-live.md#on-your-watch) depuis votre poignet, une complication, une tuile et une liste de tâches (**Parler**, **Marquer comme fait** et **Mettre en attente**), ainsi que l’enregistrement de notes de réunion. Consultez [Application Wear OS pour montre](wear-os.md).

## Partager vers The Machine

Dans n’importe quelle application, touchez Partager et choisissez The Machine. Une **Nouvelle tâche** s’ouvre avec le texte, le lien ou les fichiers partagés. Vérifiez le contenu, ajoutez une date si vous le souhaitez, puis ajoutez la tâche. Rien n’est ajouté sans votre action.

Un fichier seul suffit, par exemple une facture ou une lettre. Votre Machine lit le texte d’un PDF et complète la tâche : son contenu, l’étape suivante et sa date. Le fichier est envoyé directement à votre Machine et y reste.

Sur Android, le tableau de bord installé comme application peut aussi recevoir des éléments partagés : choisissez-le de la même façon dans le menu de partage.

Les forfaits et la facturation ne s’affichent pas dans l’application. **Ouvrir le compte** reste disponible dans **Paramètres** pour supprimer votre compte.
