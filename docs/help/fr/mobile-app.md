---
title: L’app mobile
area: getting-started
summary: The Machine sous forme d’app sur iPhone et Android : notifications pour vos tâches et partage vers The Machine depuis n’importe quelle app.
covers: mobile-app
code: notify.py, assistant.py, file_text.py, dashboard/new-todo.js, dashboard/settings-device.js, dashboard/setup-card.js, dashboard/settings-apps.js, sw.js, manifest.webmanifest
order: 3
keywords: ios, android, app store, play store, share sheet, share, phone, mobile, push, siri, shortcuts, voice
translated: aaa455a08eb6dd9d
---
L’app mobile ouvre votre propre tableau de bord, avec la même session que sur le Web. Téléchargez-la sur l’[App Store](https://apps.apple.com/app/id6829875215) pour iPhone et iPad, ou sur [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app) pour Android.

La tâche **Tirez le meilleur de The Machine**, en haut de la liste **Tâches**, vous la recommande. Dans le navigateur d’un téléphone, **Obtenir** ouvre la boutique. Sur un téléphone configuré pour afficher les sites pour ordinateur, les liens des deux boutiques s’affichent. Sur un ordinateur, un QR code à scanner avec votre téléphone apparaît, avec les liens vers les deux boutiques.

Sur n’importe quel téléphone, [themachine.computer/app](https://themachine.computer/app) ouvre la bonne boutique. **Paramètres**, **Applis** affiche les deux boutiques en haut, ou seulement celle de votre téléphone si vous êtes sur un téléphone. Sur un ordinateur, vous y trouverez aussi l’app de bureau pour Windows, Mac et Linux : consultez [L’application de bureau](desktop-app.md).

## Connecter l’app

Sur une Machine hébergée, l’app se connecte avec votre compte. Pour une Machine auto-hébergée, ouvrez **Paramètres**, **Applis** sur un ordinateur : sous les boutiques, **Pas sur le Network ?** affiche un code. Installez l’app, puis scannez le code avec l’appareil photo de votre téléphone, ou saisissez dans l’app l’adresse affichée en dessous. L’app vous demande confirmation avant de se connecter, et la connexion à votre Machine reste protégée par votre propre identifiant.

**Se connecter avec** un service dans **Connexions** (Shortcut, Notion, Slack, Zoom et les autres) ouvre l’écran de connexion de votre téléphone. Une fois connecté, vous revenez dans l’app, et la nouvelle connexion apparaît automatiquement dans **Connexions**.

Lorsque l’app n’arrive pas à joindre votre Machine, elle vous en informe et réessaie automatiquement. Sur Mac, si sa fenêtre redevient blanche après la veille, l’app recharge aussi la page automatiquement. Le message que vous étiez en train de saisir dans un chat réapparaît. Sur Mac ou sur iPad avec un clavier, Cmd+R recharge la page.

## Notifications

À son premier lancement, l’app vous demande l’autorisation d’envoyer des notifications. Touchez-en une pour ouvrir son contenu : une tâche apparaît en surbrillance dans votre liste, la notification du matin ouvre l’**Agenda** du jour, le brief de l’équipe ouvre **Tâches**, et une question de Fleet ouvre la tâche correspondante. Le texte d’une tâche ne passe jamais par Apple, Google ou le service de The Machine : ils ne transmettent qu’un message prédéfini, comme « Une tâche vous attend ».

L’app demande ensuite à votre Machine le titre de la tâche et la prochaine étape, par exemple « Répondre à Sam » avec « Envoyer à Sam : mardi à 10 h, ça marche ». La notification du matin indique ce qui vous attend et l’heure de votre première réunion, le brief de l’équipe affiche ses premiers éléments, et une mise à jour Fleet indique ce qui s’est passé. Si l’app n’arrive pas à joindre votre Machine, le message prédéfini reste affiché. Sur Android, le message indique le nombre de tâches en attente, par exemple « 2 tâches vous attendent ».

Une notification propose **Mettre en attente** (jusqu’à demain) et **Marquer comme fait**, ainsi que **Faire** pour une tâche qui n’a pas encore commencé. Ces actions fonctionnent après le déverrouillage du téléphone, sans ouvrir l’app. L’envoi et les étapes finales ouvrent toujours l’app. Une seule notification est envoyée par tâche : « Préparation en cours » devient « Prête », puis la notification disparaît une fois la tâche faite ou mise en attente, ici ou ailleurs.

Quand une étape que vous avez confirmée est effectuée, sa notification indique **Fait** et ce qui s’est passé, jusqu’à ce que vous touchiez **Compris** dans **Tâches**. Sur iPhone, vous pouvez attendre la prochaine ouverture de l’app.

Lorsque **Texte dans les notifications** est désactivé dans **Paramètres**, **Sécurité**, le message prédéfini reste affiché. C’est aussi le cas si votre écran verrouillé masque le contenu des notifications. S’il n’y a rien à afficher, le message indique « Touchez pour ouvrir ». Si votre téléphone ne peut pas joindre votre Machine à l’arrivée d’une notification, les détails s’affichent dès qu’il est de nouveau en ligne.

Elles suivent les mêmes règles que les notifications push sur le Web : vos choix pour chaque type dans [Notifications](notifications.md), vos [heures de travail](work-hours.md), et aucune notification lorsque vous utilisez un tableau de bord.

Chaque téléphone où l’app est installée apparaît dans **Paramètres**, **Notifications**, sous **Téléphone avec l’app**. **Retirer** désactive ses notifications. Une Machine auto-hébergée a besoin de The Machine Network pour les envoyer. L’app fonctionne sans elles.

## Siri

Sur iPhone et iPad, Siri fonctionne avec The Machine sans aucune configuration. Mentionnez le nom de l’app dans votre demande, par exemple « Ajoute une tâche dans The Machine ». Les mêmes raccourcis sont disponibles dans l’app Raccourcis.

- « Ajouter une tâche », avec vos propres mots.
- « Qu’est-ce qui est en cours avec quelqu’un ? » : vos tâches en cours et vos promesses envers une personne ou une entreprise.
- « Qu’est-ce que j’ai promis ? » : vos promesses en cours, classées de la plus proche à la plus lointaine échéance.
- « Mettre une tâche en attente » (jusqu’à demain) ou « Marquer une tâche comme faite ».
- « Envoyer un brouillon », par e-mail, dans un chat ou dans un document : Siri affiche et lit le destinataire, l’objet, le brouillon en entier et ses pièces jointes, puis vous demande confirmation. L’envoi a lieu après 10 secondes. Vous pouvez encore **Annuler** dans le chat de la tâche. Si le brouillon a changé entre-temps, Siri lit la nouvelle version et vous demande à nouveau confirmation. L’activité indique que l’envoi a été approuvé avec Siri.

Siri fonctionne uniquement lorsque le téléphone est déverrouillé. Votre Machine doit être à jour.

## Notifications de votre téléphone (Android)

L’app Android peut aussi transmettre à votre Machine les notifications de votre téléphone, pour que les messages de toutes vos apps arrivent dans vos tâches. Elle vous explique d’abord le fonctionnement, puis ouvre les paramètres Android pour autoriser l’accès aux notifications. Consultez [Notifications Android](android.md).

## Partager vers The Machine

Dans n’importe quelle app, touchez Partager et choisissez The Machine. Une **Nouvelle tâche** s’ouvre avec le texte, le lien ou les fichiers que vous avez partagés. Vérifiez-les, ajoutez une date si vous le souhaitez, puis ajoutez la tâche. Rien n’est ajouté sans votre action.

Un fichier seul suffit, comme une facture ou une lettre. Votre Machine lit le texte d’un PDF et complète la tâche : son objet, la prochaine étape et sa date. Le fichier est envoyé directement à votre Machine et y reste.

Le tableau de bord installé comme app sur Android accepte aussi les contenus partagés : choisissez-le de la même manière dans le menu de partage.

Les offres et la facturation ne sont pas affichées dans l’app. **Ouvrir le compte** reste disponible dans **Paramètres** pour supprimer votre compte.
