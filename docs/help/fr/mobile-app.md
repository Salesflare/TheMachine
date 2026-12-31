---
title: L’app mobile
area: getting-started
summary: The Machine sur iPhone et Android : notifications pour vos tâches, partage vers The Machine depuis n’importe quelle app et enregistrement de notes de réunion sur Android.
covers: mobile-app
code: machine/notify.py, assistant.py, machine/file_text.py, dashboard/new-todo.js, dashboard/settings-device.js, dashboard/setup-card.js, dashboard/settings-apps.js, sw.js, manifest.webmanifest, mobile/android/app/src/main/java/computer/themachine/app/PhoneRecorderService.kt
order: 3
keywords: ios, android, app store, play store, share sheet, share, phone, mobile, push, siri, shortcuts, voice, wear os, watch, record, recording, meeting notes
translated: f7c8309c19f10b44
---
L’app mobile ouvre votre tableau de bord, avec la même session que sur le Web. Téléchargez-la sur l’[App Store](https://apps.apple.com/app/id6829875215) pour iPhone et iPad, ou sur [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app) pour Android.

La tâche **Tirez le meilleur de The Machine**, en haut de **Tâches**, vous le propose. Dans le navigateur d’un téléphone, **Télécharger** ouvre la boutique. Sur un téléphone configuré pour afficher les sites pour ordinateur, les liens des deux boutiques s’affichent. Sur un ordinateur, un QR code à scanner avec votre téléphone s’affiche, ainsi que des liens vers les deux boutiques.

Sur n’importe quel téléphone, [themachine.computer/app](https://themachine.computer/app) ouvre la bonne boutique. Dans **Paramètres**, **Applis**, les deux boutiques s’affichent en haut, ou seulement celle de votre téléphone si vous êtes sur un téléphone. Sur un ordinateur, vous y trouverez aussi l’app de bureau pour Windows, Mac et Linux : consultez [L’application de bureau](desktop-app.md).

## Connecter l’app

Sur une Machine hébergée, l’app se connecte avec votre compte. Sur une Machine auto-hébergée, ouvrez **Paramètres**, puis **Applis** sur un ordinateur : sous les boutiques, **Pas sur le Network ?** affiche un code. Installez l’app, puis scannez le code avec l’appareil photo de votre téléphone, ou saisissez dans l’app l’adresse affichée dessous. L’app vous demande votre accord avant de se connecter, et la connexion à votre Machine reste soumise à votre propre authentification.

Sur Android, **Se déconnecter**, dans **Paramètres**, **Compte**, vous ramène à l’écran de connexion de l’app.

**Se connecter avec** un service dans **Connexions** (Shortcut, Notion, Slack, Zoom et les autres) ouvre l’écran de connexion de votre téléphone. Une fois la connexion terminée, vous revenez dans l’app, et la nouvelle connexion apparaît automatiquement dans **Connexions**.

Si l’app n’arrive pas à joindre votre Machine, elle vous le signale et réessaie automatiquement. Sur Mac, elle rouvre aussi automatiquement la page lorsque sa fenêtre redevient blanche après la mise en veille. Le message que vous étiez en train de saisir dans un chat réapparaît également. Sur Mac ou sur iPad avec un clavier, Cmd+R recharge la page.

## Les liens ouvrent l’app

Sur une Machine hébergée, un lien vers votre tableau de bord s’ouvre dans l’app lorsque vous le consultez sur votre téléphone. C’est le cas, par exemple, de **Open in The Machine** ou **Chat** sur une tâche dans Todoist, Microsoft To Do ou Google Tasks. Le lien ouvre la tâche ou son chat.

Le lien **Open in The Machine** dans le corps d’une copie de TickTick ouvre aussi la tâche dans l’app.

Les autres liens vers votre tableau de bord, les liens vers la Machine de quelqu’un d’autre et tout lien utilisé sans l’app s’ouvrent dans le navigateur comme avant. Les liens d’une Machine auto-hébergée continuent de s’ouvrir dans le navigateur : une app ne peut revendiquer que les adresses pour lesquelles elle a été conçue.

## Notifications

L’app vous demande l’autorisation d’envoyer des notifications à sa première ouverture. Touchez une notification pour ouvrir son contenu : une tâche apparaît dans votre liste et est mise en évidence, le point du matin ouvre aujourd’hui dans **Agenda**, le brief d’équipe ouvre **Tâches**, et une question Fleet ouvre sa tâche. Le texte d’une tâche ne passe ni par Apple, ni par Google, ni par le service de The Machine : ces services ne transmettent qu’un message fixe, comme « Une tâche a besoin de vous ».

L’app demande ensuite à votre propre Machine le titre de la tâche et l’étape suivante, par exemple « Répondre à Sam » avec « Envoyer à Sam : mardi à 10 h, ça marche ». Le point du matin indique ce qui vous attend et l’heure de votre première réunion, le brief d’équipe ses premiers éléments, et une mise à jour Fleet ce qui s’est passé. Si l’app n’arrive pas à joindre votre Machine, le message fixe reste affiché. Sur Android, la notification indique le nombre de tâches en attente, par exemple « 2 tâches ont besoin de vous ».

Une notification propose **Mettre en attente** (pendant 2 heures, ou jusqu’à demain pour un rappel) et **Marquer comme fait**, ainsi que **Faire** pour une tâche qui n’a pas encore commencé. Ces actions fonctionnent après le déverrouillage du téléphone, sans ouvrir l’app. L’envoi et les dernières étapes ouvrent toujours l’app. Une seule notification par tâche : « En préparation » devient « Prête », puis elle disparaît lorsque la tâche est faite ou mise en attente, ici ou ailleurs.

Lorsqu’une étape que vous avez confirmée est effectuée, sa notification indique **Fait** et ce qui s’est passé, jusqu’à ce que vous touchiez **Compris** dans **Tâches**. Sur iPhone, vous pouvez attendre la prochaine ouverture de l’app.

Si l’option **Texte dans les notifications** est désactivée dans **Paramètres**, **Sécurité**, seul le message fixe s’affiche. C’est aussi le cas si l’écran verrouillé masque le contenu des notifications. Si rien ne peut être affiché, le message « Touchez pour ouvrir » apparaît. Si votre téléphone n’arrive pas à joindre votre Machine à la réception d’une notification, les détails s’affichent dès qu’il est de nouveau en ligne.

Les notifications suivent les mêmes règles que les notifications push sur le Web : vos choix par type dans [Notifications](notifications.md), vos [heures de travail](work-hours.md), et aucune notification lorsque vous utilisez un tableau de bord.

Chaque téléphone sur lequel l’app est installée apparaît dans **Paramètres**, **Notifications**, sous le nom **Téléphone avec l’app**. **Retirer** désactive ses notifications. Une Machine auto-hébergée a besoin de The Machine Network pour les envoyer. L’app fonctionne sans elles.

Sur votre téléphone, touchez **Envoyer un test** sous **Cet appareil**. Si le test indique que les notifications sont désactivées et que **Activer** apparaît, touchez-le pour configurer à nouveau ce téléphone.

## Siri

Sur iPhone et iPad, Siri fonctionne avec The Machine sans configuration. Mentionnez le nom de l’app dans votre demande, par exemple « Ajouter une tâche dans The Machine ». Les mêmes raccourcis sont disponibles dans l’app Raccourcis.

- « Ajouter une tâche », avec vos propres mots.
- « Qu’est-ce qui est en cours avec quelqu’un ? » : vos tâches en cours et vos promesses faites à une personne ou à une entreprise.
- « Qu’est-ce que j’ai promis ? » : vos promesses en cours, classées par échéance, de la plus proche à la plus lointaine.
- « Mettre une tâche en attente » (jusqu’à demain) ou « Marquer une tâche comme faite ».
- « Envoyer un brouillon », par e-mail, chat ou dans un document : Siri affiche et lit le destinataire, l’objet, le brouillon complet et ses pièces jointes, puis vous demande de confirmer. L’envoi a lieu après 10 secondes. Vous pouvez donc encore toucher **Annuler** dans le chat de la tâche. Si le brouillon a changé entre-temps, Siri lit la nouvelle version et vous demande à nouveau de confirmer. L’activité indique que l’envoi a été approuvé avec Siri.

Siri fonctionne uniquement lorsque le téléphone est déverrouillé. Une Machine à jour est nécessaire.

## Notifications de votre téléphone (Android)

L’app Android peut aussi transmettre à votre Machine les notifications de votre téléphone, pour que les messages de n’importe quelle app arrivent dans vos tâches. Elle vous explique d’abord comment cela fonctionne, puis ouvre les paramètres Android pour autoriser l’accès aux notifications. Consultez [Notifications Android](android.md).

## Parler depuis n’importe quelle appli (Android)

À partir d’Android 10, The Machine peut être l’appli d’assistance numérique de votre téléphone. Le geste d’assistance ouvre alors [Parler](talk-live.md), depuis n’importe quelle appli.

1. Dans l’app, ouvrez **Paramètres**, **Général**, **Cet appareil**, puis touchez **Choisir** à côté de **Parler depuis n’importe quelle appli**. Les paramètres Android s’ouvrent.
2. Touchez « Appli d’assistance numérique » ou « Appli d’assistance numérique par défaut », puis choisissez The Machine. Android vous avertit qu’une assistante peut lire ce qui s’affiche à l’écran. Cet avertissement concerne toutes les applis d’assistance. The Machine ne le fait pas.

Faites ensuite glisser votre doigt depuis un coin inférieur de l’écran, ou maintenez le bouton d’alimentation enfoncé. La méthode qui fonctionne dépend de votre téléphone. Pour utiliser le bouton d’alimentation, vous devrez peut-être sélectionner « Assistant numérique » dans les paramètres du téléphone. Si votre téléphone a trois boutons en bas de l’écran, maintenez celui du milieu enfoncé.

- Si votre téléphone est verrouillé, déverrouillez-le d’abord. La conversation vocale démarre ensuite.
- Revenez en arrière pour mettre fin à la conversation vocale et revenir à l’appli utilisée.
- Si la conversation vocale n’est pas prête sur votre Machine, **Nouvelle tâche** s’ouvre et se met à écouter.
- Si vous êtes déconnecté, l’app ouvre l’écran de connexion.

Pour ce geste, cette fonction remplace l’assistante que vous utilisiez, comme Gemini. Pour revenir à votre ancienne assistante, choisissez-la à nouveau dans la même liste.

Sans utiliser le geste, maintenez l’icône de The Machine enfoncée, puis touchez **Parler**.

## Enregistrer des notes de réunion (Android)

Dans l’app Android, touchez **+** en haut, puis choisissez **Enregistrer une réunion**. Un message vous rappelle d’informer les personnes présentes que vous enregistrez. L’enregistrement commence uniquement lorsque vous touchez **Démarrer l’enregistrement**.

Pour ouvrir cette fonction sans lancer l’app, appuyez de manière prolongée sur l’icône de The Machine, puis touchez **Enregistrer une réunion**. Vous pouvez aussi ajouter la tuile **Enregistrer une réunion** aux réglages rapides ou le widget à l’écran d’accueil.

L’enregistrement continue même si l’écran est éteint ou si vous utilisez une autre app. La notification affiche la durée et les boutons **Mettre en pause**, **Reprendre** et **Arrêter**. Un appel met l’enregistrement en pause. Il reprend lorsque l’appel se termine. La durée maximale est de 2 heures.

Votre Machine transforme l’enregistrement en notes de réunion et en tâches de suivi, comme pour un enregistrement depuis la [montre](wear-os.md#record-meeting-notes). Si une seule réunion de l’agenda chevauche l’heure de l’enregistrement, les notes portent son nom. Chaque extrait de 30 secondes est supprimé du téléphone une fois reçu par votre Machine.

Au début d’une réunion en personne inscrite dans votre agenda, avec une autre personne et sans lien vidéo, le téléphone vous propose **Enregistrer <meeting> ?**. Touchez cette option pour ouvrir **Enregistrer une réunion** avec le nom de la réunion, puis touchez **Démarrer l’enregistrement**. Les notes sont ajoutées à cette réunion. Désactivez l’option **Proposer l’enregistrement des réunions en personne** sur le même écran.

Sans connexion, l’enregistrement reste sur le téléphone et est envoyé lorsque vous êtes de nouveau en ligne. **Enregistrer une réunion** l’affiche dans une liste avec les options **Envoyer maintenant** et **Supprimer**. **Supprimer** efface l’enregistrement en attente du téléphone et de la liste. S’il n’a pas pu être supprimé, il reste dans la liste pour que vous puissiez réessayer.

Si l’app se ferme pendant l’enregistrement, ce qui a déjà été enregistré est conservé et envoyé.

## Montre Wear OS

L’app Android inclut une app compagnon pour Wear OS 4 et versions ultérieures, sans connexion distincte. Elle permet d’utiliser [Parler en direct](talk-live.md#on-your-watch) depuis votre poignet, ainsi qu’une complication, une tuile et une liste de vos tâches (**Parler**, **Marquer comme fait** et **Mettre en attente**), et d’enregistrer des notes de réunion. Consultez [Application pour montre Wear OS](wear-os.md).

## Partager avec The Machine

Dans n’importe quelle app, touchez Partager, puis choisissez The Machine. Une **Nouvelle tâche** s’ouvre avec le texte, le lien ou les fichiers partagés. Vérifiez le contenu, ajoutez une date si vous le souhaitez, puis ajoutez la tâche. Rien n’est ajouté sans votre intervention.

Sur iPhone ou iPad, partagez plusieurs éléments à la suite, puis ouvrez l’app : ils s’y trouvent tous, dans l’ordre de partage. Si un élément ne tient pas dans une tâche (5 fichiers), il s’affiche à la prochaine ouverture de l’app.

Un fichier seul suffit, comme une facture ou une lettre. Votre Machine lit le texte d’un PDF et remplit la tâche : son sujet, l’étape suivante et sa date. Le fichier est envoyé directement à votre Machine et y reste.

La version du tableau de bord installée comme app sur Android permet aussi de partager des éléments. Choisissez-la dans la feuille de partage, comme les autres apps.

Les forfaits et la facturation ne s’affichent pas dans l’app. **Ouvrir le compte** reste disponible dans **Paramètres** pour supprimer votre compte.
