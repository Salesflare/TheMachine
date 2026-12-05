---
title: L’application mobile
area: getting-started
summary: The Machine sur iPhone et Android : des notifications pour vos tâches et le partage vers The Machine depuis n’importe quelle appli.
covers: mobile-app
code: notify.py, assistant.py, file_text.py, dashboard/new-todo.js, dashboard/settings-device.js, dashboard/setup-card.js, dashboard/settings-apps.js, sw.js, manifest.webmanifest
order: 3
keywords: ios, android, app store, play store, share sheet, share, phone, mobile, push, siri, shortcuts, voice
translated: e02b9483d5dca2b5
---
L’application mobile ouvre votre propre tableau de bord, avec la même session que sur le Web. Téléchargez-la sur l’[App Store](https://apps.apple.com/app/id6829875215) pour iPhone et iPad, ou sur [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app) pour Android.

La tâche **Tirez le meilleur de The Machine**, en haut de la liste des tâches, vous la recommande. Dans le navigateur d’un téléphone, **Obtenir** ouvre la boutique. Sur un téléphone configuré pour afficher les sites pour ordinateur, les liens vers les deux boutiques s’affichent. Sur un ordinateur, un QR code à scanner avec votre téléphone s’affiche, ainsi que des liens vers les deux boutiques.

Sur n’importe quel téléphone, [themachine.computer/app](https://themachine.computer/app) ouvre la bonne boutique. Dans **Paramètres**, **Applis**, les liens vers les deux boutiques s’affichent en haut, ou seulement celui de la boutique de votre téléphone si vous êtes sur un téléphone. Sur un ordinateur, vous trouverez aussi l’application de bureau pour Windows, Mac et Linux : consultez [L’application de bureau](desktop-app.md).

## Connecter l’application

Sur une Machine hébergée, l’application se connecte avec votre compte. Sur une Machine auto-hébergée, ouvrez **Paramètres**, puis **Applis** sur un ordinateur : sous les liens vers les boutiques, **Pas sur le Network ?** affiche un code. Installez l’application, puis scannez le code avec l’appareil photo de votre téléphone ou saisissez dans l’application l’adresse affichée dessous. L’application vous demande confirmation avant de se connecter, et la connexion à votre Machine reste soumise à vos identifiants habituels.

**Se connecter avec** un service dans **Connexions** (Shortcut, Notion, Slack, Zoom et les autres) ouvre la fenêtre de connexion de votre téléphone. Une fois la connexion terminée, vous revenez dans l’application, et la nouvelle connexion apparaît d’elle-même dans **Connexions**.

Quand l’application n’arrive pas à joindre votre Machine, elle vous l’indique et réessaie automatiquement. Sur Mac, l’application recharge aussi la page automatiquement si sa fenêtre réapparaît vide après la veille. Le message que vous étiez en train de saisir dans un chat réapparaît avec elle. Sur Mac ou iPad avec un clavier, Cmd+R recharge la page.

## Les liens ouvrent l’application

Sur une Machine hébergée, un lien vers votre tableau de bord ouvre l’application s’il est consulté sur votre téléphone. C’est le cas, par exemple, de **Ouvrir dans The Machine** ou de **Chat** sur une tâche dans Todoist, Microsoft To Do ou Google Tasks. Le lien ouvre la tâche ou le chat associé.

Les autres liens vers votre tableau de bord, les liens vers la Machine d’une autre personne et tous les liens utilisés sans l’application s’ouvrent comme avant dans le navigateur. Les liens d’une Machine auto-hébergée continuent de s’ouvrir dans le navigateur : une application ne peut s’approprier que les adresses avec lesquelles elle a été conçue.

## Notifications

L’application vous demande l’autorisation d’envoyer des notifications à son premier lancement. Touchez une notification pour ouvrir son contenu : une tâche apparaît dans votre liste, mise en évidence ; la notification du matin ouvre la journée dans l’**Agenda** ; le résumé d’équipe ouvre la liste des tâches ; et une question de Fleet ouvre la tâche associée. Le texte d’une tâche ne transite jamais par Apple, Google ou le service de The Machine : ils ne transmettent qu’un message prédéfini, comme « Une tâche nécessite votre attention ».

L’application demande ensuite à votre Machine le titre et l’étape suivante de la tâche, par exemple « Répondre à Sam » avec « Envoyer à Sam : mardi à 10 h, ça marche ». La notification du matin indique ce qui vous attend et l’heure de votre première réunion, le résumé d’équipe affiche ses premiers éléments et une mise à jour de Fleet indique ce qui s’est passé. Si l’application n’arrive pas à joindre votre Machine, le message prédéfini reste affiché. Sur Android, la notification indique le nombre de tâches en attente, par exemple « 2 tâches nécessitent votre attention ».

Une notification propose **Mettre en attente** (jusqu’à demain) et **Marquer comme fait**, ainsi que **Faire** pour une tâche qui n’a pas encore commencé. Ces actions fonctionnent après le déverrouillage du téléphone, sans ouvrir l’application. L’envoi et les étapes finales ouvrent toujours l’application. Chaque tâche n’a qu’une notification : « Préparation » devient « Prête », puis la notification disparaît quand la tâche est faite ou mise en attente, que ce soit ici ou ailleurs.

Quand une étape que vous avez confirmée est terminée, sa notification indique **Fait** et ce qui s’est passé, jusqu’à ce que vous touchiez **Compris** dans la liste des tâches. Sur iPhone, vous pouvez attendre votre prochaine ouverture de l’application.

Si vous désactivez **Texte dans les notifications** dans **Paramètres**, puis **Sécurité**, seul le message prédéfini s’affiche. C’est aussi le cas si l’écran verrouillé masque le contenu des notifications. Si rien ne peut être affiché, le message « Touchez pour ouvrir » apparaît. Si votre téléphone n’arrive pas à joindre votre Machine à la réception d’une notification, son contenu s’affiche dès que la connexion est rétablie.

Les notifications suivent les mêmes règles que les notifications push sur le Web : vos choix par type dans [Notifications](notifications.md), vos [heures de travail](work-hours.md) et aucune notification lorsque vous utilisez un tableau de bord.

Chaque téléphone équipé de l’application apparaît dans **Paramètres**, puis **Notifications**, sous **Téléphone avec l’app**. **Retirer** désactive ses notifications. Une Machine auto-hébergée a besoin de The Machine Network pour envoyer des notifications. L’application fonctionne sans elles.

## Siri

Sur iPhone et iPad, Siri fonctionne avec The Machine sans configuration. Mentionnez le nom de l’application dans votre demande, par exemple « Ajouter une tâche dans The Machine ». Vous trouverez les mêmes raccourcis dans l’app Raccourcis.

- « Ajouter une tâche », avec vos propres mots.
- « Qu’est-ce qui est en cours avec quelqu’un ? » : vos tâches et promesses en cours concernant une personne ou une entreprise.
- « Qu’est-ce que j’ai promis ? » : vos promesses en cours, par date d’échéance, de la plus proche à la plus éloignée.
- « Mettre une tâche en attente » (jusqu’à demain) ou « Marquer une tâche comme faite ».
- « Envoyer un brouillon », par e-mail, chat ou dans un document : Siri affiche et lit le destinataire, l’objet, le brouillon complet et ses pièces jointes, puis vous demande de confirmer. L’envoi a lieu au bout de 10 secondes. Vous pouvez encore **Annuler** dans le chat de la tâche. Si le brouillon a changé entre-temps, Siri lit la nouvelle version et vous demande à nouveau de confirmer. L’activité indique que l’envoi a été approuvé avec Siri.

Siri fonctionne uniquement quand le téléphone est déverrouillé. Votre Machine doit utiliser la dernière version.

## Notifications de votre téléphone (Android)

L’application Android peut aussi transmettre les notifications de votre téléphone à votre Machine, pour que les messages de n’importe quelle appli arrivent dans vos tâches. Elle vous explique d’abord le fonctionnement, puis ouvre les paramètres Android pour autoriser l’accès aux notifications. Consultez [Notifications Android](android.md).

## Partager vers The Machine

Dans n’importe quelle appli, touchez Partager, puis choisissez The Machine. Une **Nouvelle tâche** s’ouvre avec le texte, le lien ou les fichiers partagés. Vérifiez le contenu, ajoutez une date si vous le souhaitez, puis ajoutez la tâche. Rien n’est ajouté sans votre action.

Un fichier suffit, par exemple une facture ou une lettre. Votre Machine lit le texte d’un PDF et complète la tâche : son contenu, l’étape suivante et sa date. Le fichier est envoyé directement à votre Machine et y reste.

Sur Android, le tableau de bord installé comme une application accepte aussi les partages : choisissez-le dans la fenêtre de partage, comme les autres applications.

Les offres et la facturation ne s’affichent pas dans l’application. L’option **Ouvrir le compte** reste disponible dans **Paramètres** pour supprimer votre compte.
