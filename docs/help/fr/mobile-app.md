---
title: L’application mobile
area: getting-started
summary: The Machine comme appli sur iPhone et Android : notifications pour vos tâches, partage vers The Machine depuis n’importe quelle appli et enregistrement de notes de réunion sur Android.
covers: mobile-app
code: machine/notify.py, assistant.py, file_text.py, dashboard/new-todo.js, dashboard/settings-device.js, dashboard/setup-card.js, dashboard/settings-apps.js, sw.js, manifest.webmanifest, mobile/android/app/src/main/java/computer/themachine/app/PhoneRecorderService.kt
order: 3
keywords: ios, android, app store, play store, share sheet, share, phone, mobile, push, siri, shortcuts, voice, wear os, watch, record, recording, meeting notes
translated: 2f2b8815afdd6b94
---
L’application mobile ouvre votre tableau de bord, avec la même session que sur le web. Téléchargez-la sur l’[App Store](https://apps.apple.com/app/id6829875215) pour iPhone et iPad, ou sur [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app) pour Android.

La tâche **Tirez le meilleur de The Machine**, en haut de la liste Tâches, vous la propose. Dans le navigateur d’un téléphone, **Obtenir** ouvre la boutique. Sur un téléphone configuré pour afficher les sites pour ordinateur, les liens vers les deux boutiques s’affichent. Sur un ordinateur, un QR code à scanner avec votre téléphone s’affiche, avec des liens vers les deux boutiques.

Sur n’importe quel téléphone, [themachine.computer/app](https://themachine.computer/app) ouvre la bonne boutique. Dans **Paramètres**, **Applis**, les deux boutiques s’affichent en haut de la page, ou seule celle de votre téléphone si vous êtes sur un téléphone. Sur un ordinateur, vous trouverez aussi l’appli pour Windows, Mac et Linux : consultez [L’application de bureau](desktop-app.md).

## La connecter

Sur une Machine hébergée, l’appli se connecte avec votre compte. Sur une Machine auto-hébergée, ouvrez **Paramètres**, puis **Applis** sur un ordinateur : sous les boutiques, **Pas sur le Network ?** affiche un code. Installez l’appli, puis scannez le code avec l’appareil photo du téléphone ou saisissez dans l’appli l’adresse affichée en dessous. L’appli vous demande votre autorisation avant de se connecter. La connexion à votre Machine reste également nécessaire.

Sur Android, **Se déconnecter**, dans **Paramètres**, puis **Compte**, vous ramène à l’écran de connexion de l’appli.

**Se connecter avec** un service dans **Connexions** (Shortcut, Notion, Slack, Zoom et les autres) ouvre la fenêtre de connexion de votre téléphone. Une fois la connexion effectuée, vous revenez dans l’appli et la nouvelle connexion apparaît automatiquement dans **Connexions**.

Quand l’appli n’arrive pas à joindre votre Machine, elle vous le signale et réessaie automatiquement. Sur Mac, si la fenêtre de l’appli réapparaît vide après la mise en veille, la page se recharge automatiquement. Le message que vous étiez en train de saisir dans un chat réapparaît aussi. Sur Mac ou sur iPad avec un clavier, appuyez sur Cmd+R pour recharger la page.

## Les liens ouvrent l’appli

Sur une Machine hébergée, un lien vers votre tableau de bord s’ouvre dans l’appli s’il est ouvert sur votre téléphone, par exemple **Ouvrir dans The Machine** ou **Chat** sur une tâche dans Todoist, Microsoft To Do ou Google Tasks. Le lien ouvre la tâche ou son chat.

Le lien **Ouvrir dans The Machine** dans le corps d’une copie de TickTick ouvre aussi cette tâche dans l’appli.

Les autres liens vers votre tableau de bord, les liens vers la Machine d’une autre personne et les liens sans l’appli s’ouvrent dans le navigateur comme avant. Les liens d’une Machine auto-hébergée continuent de s’ouvrir dans le navigateur : une appli ne peut revendiquer que les adresses avec lesquelles elle a été créée.

## Notifications

À sa première ouverture, l’appli vous demande l’autorisation d’envoyer des notifications. Touchez-en une pour ouvrir son contenu : une tâche s’affiche en surbrillance dans votre liste, le briefing du matin ouvre l’**Agenda** du jour, le résumé d’équipe ouvre Tâches et une question Fleet ouvre sa tâche. Le texte d’une tâche ne transite jamais par Apple, Google ou le service de The Machine. Ces services ne transmettent qu’un message fixe, comme « Une tâche a besoin de vous ».

L’appli demande ensuite à votre Machine le titre de la tâche et l’étape suivante, par exemple « Répondre à Sam » et « Envoyer à Sam : mardi à 10 h, ça marche ». Le briefing du matin indique ce qui vous attend et l’heure de votre première réunion, le résumé d’équipe ses premiers éléments et une mise à jour Fleet ce qui s’est passé. Si l’appli n’arrive pas à joindre votre Machine, le message fixe reste affiché. Sur Android, il indique le nombre de tâches en attente, par exemple « 2 tâches ont besoin de vous ».

Une notification propose **Mettre en attente** (jusqu’au lendemain) et **Marquer comme fait**, ainsi que **Faire** pour une tâche qui n’a pas encore commencé. Ces actions fonctionnent après le déverrouillage du téléphone, sans ouvrir l’appli. L’envoi et les étapes finales ouvrent toujours l’appli. Chaque tâche n’a qu’une notification : « Préparation » devient « Prête », et la notification disparaît dès que la tâche est terminée ou mise en attente, ici ou ailleurs.

Lorsqu’une étape que vous avez confirmée est effectuée, sa notification indique **Fait** et précise ce qui s’est passé. Elle reste affichée jusqu’à ce que vous touchiez **Compris** dans Tâches. Sur iPhone, vous pouvez attendre votre prochaine ouverture de l’appli.

Si l’option **Texte dans les notifications** est désactivée dans **Paramètres**, puis **Sécurité**, le message fixe est affiché. C’est aussi le cas si l’écran verrouillé masque le contenu des notifications. S’il n’y a rien à afficher, le message « Touchez pour ouvrir » apparaît. Si votre téléphone n’arrive pas à joindre votre Machine quand une notification arrive, ses détails s’affichent dès qu’il est de nouveau en ligne.

Les notifications suivent les mêmes règles que les notifications push sur le web : vos choix pour chaque type dans [Notifications](notifications.md), vos [heures de travail](work-hours.md) et aucune notification pendant que vous utilisez un tableau de bord.

Chaque téléphone équipé de l’appli apparaît dans **Paramètres**, puis **Notifications**, sous **Téléphone avec l’app**. **Retirer** désactive ses notifications. Une Machine auto-hébergée a besoin de The Machine Network pour les envoyer. L’appli fonctionne sans ces notifications.

Sur le téléphone, touchez **Envoyer un test** sous **Cet appareil**. Si le test indique que les notifications sont désactivées et que **Activer** apparaît, touchez-le pour configurer à nouveau ce téléphone.

## Siri

Sur iPhone et iPad, Siri fonctionne avec The Machine sans aucune configuration. Indiquez le nom de l’appli dans votre demande, par exemple « Ajouter une tâche dans The Machine ». Les mêmes raccourcis sont disponibles dans l’appli Raccourcis.

- « Ajouter une tâche », avec vos propres mots.
- « Qu’est-ce qui est en cours avec quelqu’un ? » : vos tâches et promesses en cours avec une personne ou une entreprise.
- « Qu’est-ce que j’ai promis ? » : vos promesses en cours, classées de la plus proche à la plus éloignée.
- « Mettre une tâche en attente » (jusqu’au lendemain) ou « Marquer une tâche comme faite ».
- « Envoyer un brouillon », par e-mail, dans un chat ou dans un document : Siri affiche et lit le destinataire, l’objet, le brouillon complet et ses pièces jointes, puis vous demande de confirmer. L’envoi a lieu après 10 secondes. Vous pouvez encore **Annuler** dans le chat de la tâche. Si le brouillon a changé entre-temps, Siri lit la nouvelle version et vous demande à nouveau de confirmer. L’activité indique que l’envoi a été approuvé avec Siri.

Siri fonctionne uniquement lorsque le téléphone est déverrouillé. Une Machine à jour est nécessaire.

## Notifications de votre téléphone (Android)

L’appli Android peut aussi transmettre à votre Machine les notifications de votre téléphone, pour que les messages de n’importe quelle appli arrivent dans vos tâches. Elle vous explique d’abord ce que cela implique, puis ouvre les paramètres Android pour autoriser l’accès aux notifications. Consultez [Notifications Android](android.md).

## Enregistrer des notes de réunion (Android)

Dans l’appli Android, touchez **+** en haut de l’écran, puis choisissez **Enregistrer une réunion**. Un message vous rappelle d’informer les personnes présentes que vous enregistrez la réunion. L’enregistrement ne commence que lorsque vous touchez **Démarrer l’enregistrement**.

Pour lancer l’enregistrement sans ouvrir l’appli, maintenez le doigt sur l’icône de The Machine et touchez **Enregistrer une réunion**, ou ajoutez la tuile **Enregistrer une réunion** aux Réglages rapides ou au widget de votre écran d’accueil.

L’enregistrement continue lorsque l’écran est éteint ou que vous utilisez une autre appli. La notification affiche la durée, ainsi que **Mettre en pause**, **Reprendre** et **Arrêter**. Un appel met l’enregistrement en pause. Il reprend à la fin de l’appel. La durée d’enregistrement maximale est de 2 heures.

Votre Machine transforme l’enregistrement en notes de réunion et en tâches de suivi, comme pour un enregistrement depuis la [montre](wear-os.md#record-meeting-notes). Si une seule réunion de l’Agenda chevauche l’enregistrement, les notes portent son nom. Chaque extrait de 30 secondes est supprimé du téléphone une fois reçu par votre Machine.

Au début d’une réunion en présentiel inscrite dans votre Agenda, si une autre personne y participe et qu’aucun lien vidéo n’est indiqué, le téléphone vous propose **Enregistrer <meeting> ?**. Touchez cette option pour ouvrir **Enregistrer une réunion**, avec le nom de la réunion, puis touchez **Démarrer l’enregistrement**. Les notes sont associées à cette réunion. Désactivez **Proposer d’enregistrer les réunions en présentiel** sur le même écran.

Sans connexion, l’enregistrement reste sur le téléphone et est envoyé dès que vous êtes de nouveau en ligne. **Enregistrer une réunion** affiche l’enregistrement en attente avec les options **Envoyer maintenant** et **Supprimer**. **Supprimer** retire l’enregistrement en attente du téléphone et de la liste. S’il n’a pas pu être supprimé, il reste dans la liste pour que vous puissiez réessayer.

Si vous fermez l’appli pendant l’enregistrement, ce qui a déjà été enregistré est conservé et envoyé.

## Montre Wear OS

L’appli Android comprend une appli complémentaire pour Wear OS 4 et les versions ultérieures, sans connexion séparée : [Parler en direct](talk-live.md#on-your-watch) complet depuis votre poignet, une complication, une tuile et une liste de vos tâches (**Parler**, **Marquer comme fait** et **Mettre en attente**), ainsi que l’enregistrement de notes de réunion. Consultez [Application Wear OS](wear-os.md).

## Partager avec The Machine

Dans n’importe quelle appli, touchez Partager, puis choisissez The Machine. Une **Nouvelle tâche** s’ouvre avec le texte, le lien ou les fichiers partagés. Vérifiez le contenu, ajoutez une date si vous le souhaitez, puis ajoutez la tâche. Rien n’est ajouté sans votre action.

Sur iPhone ou iPad, partagez plusieurs éléments à la suite, puis ouvrez l’appli : ils s’y trouvent tous, dans l’ordre de partage. Si un élément ne tient pas dans une tâche (5 fichiers), il s’ouvre la prochaine fois que vous ouvrez l’appli.

Un fichier seul suffit, par exemple une facture ou une lettre. Votre Machine lit le texte d’un PDF et complète la tâche : son contenu, l’étape suivante et sa date. Le fichier est envoyé directement à votre Machine et y reste.

Sur Android, le tableau de bord installé comme une appli accepte aussi les partages. Il suffit de le choisir dans la feuille de partage.

Les offres et la facturation ne s’affichent pas dans l’appli. L’option **Ouvrir le compte** reste disponible dans **Paramètres** pour supprimer votre compte.
