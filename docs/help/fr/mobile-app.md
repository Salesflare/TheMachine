---
title: L’application mobile
area: getting-started
summary: The Machine en application sur iPhone et Android : notifications pour vos tâches, partage vers The Machine depuis n’importe quelle application et enregistrement de notes de réunion sur Android.
covers: mobile-app
code: notify.py, assistant.py, file_text.py, dashboard/new-todo.js, dashboard/settings-device.js, dashboard/setup-card.js, dashboard/settings-apps.js, sw.js, manifest.webmanifest, mobile/android/app/src/main/java/computer/themachine/app/PhoneRecorderService.kt
order: 3
keywords: ios, android, app store, play store, share sheet, share, phone, mobile, push, siri, shortcuts, voice, wear os, watch, record, recording, meeting notes
translated: 1586c461a2262791
---
L’application mobile ouvre votre tableau de bord, avec la même session que sur le Web. Téléchargez-la sur l’[App Store](https://apps.apple.com/app/id6829875215) pour iPhone et iPad, ou sur [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app) pour Android.

La tâche **Tirez le meilleur de The Machine**, en haut de la liste des tâches, vous la recommande. Dans le navigateur d’un téléphone, **Obtenir** ouvre la boutique. Sur un téléphone configuré pour afficher les versions pour ordinateur des sites, les liens vers les deux boutiques s’affichent. Sur un ordinateur, un QR code à scanner avec votre téléphone s’affiche, ainsi que les liens vers les deux boutiques.

Sur n’importe quel téléphone, [themachine.computer/app](https://themachine.computer/app) ouvre la bonne boutique. Dans **Paramètres**, **Applis**, les deux boutiques s’affichent en haut, ou seule celle de votre téléphone si vous êtes sur un téléphone. Sur un ordinateur, l’application de bureau pour Windows, Mac et Linux s’affiche aussi. Consultez [L’application de bureau](desktop-app.md).

## Connecter l’application

Sur une Machine hébergée, l’application se connecte avec votre compte. Sur une Machine auto-hébergée, ouvrez **Paramètres**, puis **Applis** sur un ordinateur. Sous les boutiques, **Pas sur le Network ?** affiche un code. Installez l’application, puis scannez le code avec l’appareil photo du téléphone ou saisissez dans l’application l’adresse affichée dessous. L’application vous demande confirmation avant de se connecter. La connexion à votre Machine reste également soumise à votre propre authentification.

Sur Android, **Se déconnecter**, dans **Paramètres**, puis **Compte**, vous ramène à l’écran de connexion de l’application.

**Se connecter avec** un service dans **Connexions** (Shortcut, Notion, Slack, Zoom et les autres) ouvre la fenêtre de connexion de votre téléphone. Une fois connecté, vous revenez dans l’application et la nouvelle connexion apparaît directement dans **Connexions**.

Quand l’application n’arrive pas à joindre votre Machine, elle vous le signale et réessaie automatiquement. Sur Mac, si la fenêtre réapparaît vide après une veille, l’application recharge aussi la page automatiquement. Le message que vous étiez en train de rédiger dans un chat réapparaît également. Sur Mac ou iPad avec un clavier, Cmd+R recharge la page.

## Les liens ouvrent l’application

Sur une Machine hébergée, un lien vers votre tableau de bord ouvre l’application si elle est installée sur votre téléphone, par exemple **Ouvrir dans The Machine** ou **Chat** sur une tâche dans Todoist, Microsoft To Do ou Google Tasks. La tâche ou son chat s’ouvre.

Les autres liens vers votre tableau de bord, les liens vers la Machine de quelqu’un d’autre et tout lien qui n’ouvre pas l’application s’ouvrent dans le navigateur comme avant. Les liens d’une Machine auto-hébergée continuent de s’ouvrir dans le navigateur. Une application ne peut revendiquer que les adresses avec lesquelles elle a été conçue.

## Notifications

À son premier lancement, l’application vous demande l’autorisation d’envoyer des notifications. Touchez une notification pour ouvrir son contenu : une tâche s’affiche en surbrillance dans votre liste, le rappel du matin ouvre aujourd’hui dans l’**Agenda**, le brief d’équipe ouvre les tâches et une question dans Fleet ouvre sa tâche. Le texte d’une tâche ne transite ni par Apple, ni par Google, ni par le service de The Machine. Seule une phrase prédéfinie est transmise, comme « Une tâche a besoin de vous ».

L’application demande ensuite à votre Machine le titre de la tâche et l’étape suivante, par exemple « Répondre à Sam » et « Envoyer à Sam : mardi à 10 h, ça marche ». Le rappel du matin indique ce qui vous attend et l’heure de votre première réunion, le brief d’équipe ses premiers éléments et une mise à jour de Fleet ce qui s’est passé. Si l’application n’arrive pas à joindre votre Machine, la phrase prédéfinie reste affichée. Sur Android, elle indique le nombre de tâches en attente, par exemple « 2 tâches ont besoin de vous ».

Une notification propose **Mettre en attente** (jusqu’à demain) et **Marquer comme fait**, ainsi que **Faire** pour une tâche qui n’a pas encore commencé. Ces actions fonctionnent après le déverrouillage du téléphone, sans ouvrir l’application. L’envoi et les dernières étapes ouvrent toujours l’application. Chaque tâche n’a qu’une notification : « Préparation » devient « Prête », puis la notification disparaît une fois la tâche terminée ou mise en attente, dans l’application ou ailleurs.

Quand une étape que vous avez confirmée est terminée, sa notification indique **Fait** et précise ce qui s’est passé. Elle reste affichée jusqu’à ce que vous touchiez **Compris** dans les tâches. Sur iPhone, vous pouvez attendre la prochaine ouverture de l’application.

Si l’option **Texte dans les notifications** est désactivée dans **Paramètres**, puis **Sécurité**, la phrase prédéfinie reste affichée. C’est aussi le cas si l’écran verrouillé masque le contenu des notifications. Quand aucune information ne peut être affichée, le message « Touchez pour ouvrir » apparaît. Si votre téléphone ne peut pas joindre votre Machine à l’arrivée d’une notification, les détails s’affichent dès qu’il se reconnecte.

Les notifications suivent les mêmes règles que les notifications push sur le Web : vos choix pour chaque type dans [Notifications](notifications.md), vos [heures de travail](work-hours.md) et aucune notification quand vous utilisez un tableau de bord.

Chaque téléphone équipé de l’application apparaît sous **Paramètres**, puis **Notifications**, avec le nom **Téléphone avec l’app**. **Retirer** désactive ses notifications. Une Machine auto-hébergée a besoin de The Machine Network pour envoyer des notifications. L’application fonctionne sans elles.

Sur le téléphone, touchez **Envoyer un test** sous **Cet appareil**. Si le test indique que les notifications sont désactivées et que l’option **Activer** apparaît, touchez-la pour reconfigurer ce téléphone.

## Siri

Sur iPhone et iPad, Siri fonctionne avec The Machine sans configuration. Dites le nom de l’application dans votre demande, par exemple « Ajoute une tâche dans The Machine ». Les mêmes raccourcis sont disponibles dans l’app Raccourcis.

- « Ajoute une tâche », avec vos propres mots.
- « Qu’est-ce qui est en cours avec quelqu’un ? » : vos tâches et promesses en cours avec une personne ou une entreprise.
- « Qu’est-ce que j’ai promis ? » : vos promesses en cours, classées par échéance, de la plus proche à la plus lointaine.
- « Mets une tâche en attente » (jusqu’à demain) ou « Marque une tâche comme faite ».
- « Envoie un brouillon », par e-mail, chat ou dans un document : Siri affiche et lit le destinataire, l’objet, le brouillon entier et ses pièces jointes, puis vous demande confirmation. L’envoi a lieu au bout de 10 secondes. Vous pouvez encore toucher **Annuler** dans le chat de la tâche. Si le brouillon a changé entre-temps, Siri lit la nouvelle version et vous demande à nouveau confirmation. L’activité indique que l’envoi a été approuvé avec Siri.

Siri fonctionne uniquement quand le téléphone est déverrouillé. Votre Machine doit être à jour.

## Notifications de votre téléphone (Android)

L’application Android peut aussi transmettre à votre Machine les notifications de votre téléphone. Les messages de n’importe quelle application peuvent ainsi devenir des tâches. L’application vous l’explique d’abord, puis ouvre les paramètres Android pour autoriser l’accès aux notifications. Consultez [Notifications Android](android.md).

## Enregistrer des notes de réunion (Android)

Dans l’application Android, touchez **+** en haut, puis choisissez **Enregistrer une réunion**. Un rappel à l’écran vous indique de prévenir les participants que vous enregistrez la réunion. L’enregistrement ne commence que lorsque vous touchez **Démarrer l’enregistrement**.

Pour lancer l’enregistrement hors de l’application, maintenez le doigt sur l’icône de The Machine, puis touchez **Enregistrer une réunion**. Vous pouvez aussi ajouter la tuile **Enregistrer une réunion** aux réglages rapides ou le widget à l’écran d’accueil.

L’enregistrement continue lorsque l’écran est éteint ou que vous utilisez une autre application. La notification affiche la durée, **Mettre en pause** ou **Reprendre**, et **Arrêter**. Un appel met l’enregistrement en pause. Il reprend quand l’appel se termine. La durée maximale est de 2 h.

Votre Machine transforme l’enregistrement en notes de réunion et en tâches de suivi, comme pour un enregistrement depuis la [montre](wear-os.md#record-meeting-notes). Si une seule réunion de l’Agenda a lieu à ce moment-là, les notes portent son nom. Chaque extrait de 30 secondes est supprimé du téléphone une fois transféré à votre Machine.

Au début d’une réunion en personne inscrite dans votre agenda, avec une autre personne et sans lien vidéo, le téléphone vous demande **Enregistrer <meeting> ?**. Touchez la notification pour ouvrir **Enregistrer une réunion** avec le nom de la réunion, puis touchez **Démarrer l’enregistrement**. Les notes sont ajoutées à cette réunion. Pour désactiver cette proposition, désactivez **Proposer d’enregistrer les réunions en personne** sur le même écran.

Sans connexion, l’enregistrement reste sur le téléphone et est envoyé dès que vous êtes de nouveau en ligne. **Enregistrer une réunion** l’affiche dans la liste avec les options **Envoyer maintenant** et **Supprimer**. **Supprimer** efface l’enregistrement en attente du téléphone et de la liste. Si la suppression échoue, l’enregistrement reste dans la liste pour que vous puissiez réessayer.

Si l’application se ferme pendant l’enregistrement, la partie déjà enregistrée est conservée et envoyée.

## Montre Wear OS

L’application Android inclut une application compagnon pour Wear OS 4 et versions ultérieures, sans connexion distincte. Elle permet d’utiliser [Parler en direct](talk-live.md#on-your-watch) depuis votre poignet, avec une complication, une tuile et une liste de tâches (**Parler**, **Marquer comme fait** et **Mettre en attente**), ainsi que d’enregistrer des notes de réunion. Consultez [Application pour montre Wear OS](wear-os.md).

## Partager vers The Machine

Dans n’importe quelle application, touchez Partager et choisissez The Machine. Une fenêtre **Nouvelle tâche** s’ouvre avec le texte, le lien ou les fichiers partagés. Vérifiez les informations, ajoutez une date si vous le souhaitez, puis ajoutez la tâche. Rien n’est ajouté sans votre confirmation.

Un fichier seul suffit, comme une facture ou une lettre. Votre Machine lit le texte d’un PDF et remplit la tâche : son contenu, l’étape suivante et son échéance. Le fichier est envoyé directement à votre Machine et y reste.

Sur Android, le tableau de bord installé comme application accepte aussi les partages. Sélectionnez-le dans la feuille de partage, comme les autres applications.

Les forfaits et la facturation ne sont pas affichés dans l’application. L’option **Ouvrir le compte** reste disponible dans **Paramètres** pour supprimer votre compte.
