---
title: L’application mobile
area: getting-started
summary: The Machine sur iPhone et Android : des notifications pour vos tâches et le partage vers The Machine depuis n’importe quelle appli.
covers: mobile-app
code: notify.py, assistant.py, file_text.py, dashboard/new-todo.js, dashboard/settings-device.js, dashboard/setup-card.js, dashboard/settings-apps.js, sw.js, manifest.webmanifest
order: 3
keywords: ios, android, app store, play store, share sheet, share, phone, mobile, push, siri, shortcuts, voice
translated: 3c7e0bfcc2f0c290
---
L’application mobile ouvre votre propre tableau de bord, avec votre session comme sur le Web. Téléchargez-la sur l’[App Store](https://apps.apple.com/app/id6829875215) pour iPhone et iPad, ou sur [Google Play](https://play.google.com/store/apps/details?id=computer.themachine.app) pour Android.

La tâche **Tirez le meilleur de The Machine**, en haut de la liste des tâches, vous la recommande. Dans le navigateur d’un téléphone, **Obtenir** ouvre la boutique. Sur un téléphone configuré pour afficher les sites pour ordinateur, les liens vers les deux boutiques s’affichent. Sur un ordinateur, un QR code à scanner avec votre téléphone apparaît, avec les liens vers les deux boutiques.

Sur n’importe quel téléphone, [themachine.computer/app](https://themachine.computer/app) ouvre la bonne boutique. **Paramètres**, **Applis** affiche les deux boutiques en haut, ou seulement celle de votre téléphone si vous êtes sur un téléphone. Sur un ordinateur, la page propose aussi l’application de bureau pour Windows, Mac et Linux : consultez [L’application de bureau](desktop-app.md).

## Connecter l’application

Sur une Machine hébergée, l’application se connecte à votre compte. Sur une Machine auto-hébergée, ouvrez **Paramètres**, puis **Applis** sur un ordinateur : sous les boutiques, **Pas sur le Network ?** affiche un code. Installez l’application, puis scannez le code avec l’appareil photo du téléphone ou saisissez dans l’application l’adresse affichée en dessous. L’application vous demande votre autorisation avant de se connecter, et la connexion à votre Machine reste protégée par votre propre identifiant.

**Se connecter avec** un service dans **Connexions** (Shortcut, Notion, Slack, Zoom et les autres) ouvre la fenêtre de connexion de votre téléphone. Une fois la connexion établie, vous revenez dans l’application et la nouvelle connexion apparaît automatiquement dans **Connexions**.

Quand l’application n’arrive pas à joindre votre Machine, elle vous l’indique et réessaie automatiquement. Sur Mac, elle rouvre aussi automatiquement la page si sa fenêtre est vide après la mise en veille. Le message de chat que vous étiez en train d’écrire réapparaît également. Sur Mac ou sur iPad avec un clavier, appuyez sur Cmd+R pour recharger la page.

## Notifications

À son premier lancement, l’application vous demande l’autorisation d’envoyer des notifications. Touchez-en une pour ouvrir l’élément correspondant : une tâche apparaît en surbrillance dans votre liste, la notification du matin ouvre l’**Agenda** du jour, le résumé de l’équipe ouvre les tâches et une question de Fleet ouvre la tâche correspondante. Aucun texte de tâche ne transite par le service d’Apple, de Google ou de The Machine : ces services ne transmettent qu’un message fixe, comme « Une tâche vous attend ».

L’application demande ensuite à votre Machine le titre de la tâche et la prochaine étape, par exemple « Répondre à Sam » et « Envoyer à Sam : mardi à 10 h, ça marche ». La notification du matin indique ce qui vous attend et l’heure de votre première réunion, le résumé de l’équipe affiche ses premiers éléments et une mise à jour de Fleet indique ce qui s’est passé. Si l’application n’arrive pas à joindre votre Machine, le message fixe reste affiché. Sur Android, la notification indique le nombre de tâches en attente, par exemple « 2 tâches vous attendent ».

Une notification propose **Mettre en attente** (jusqu’à demain) et **Marquer comme fait**, ainsi que **Faire** pour une tâche qui n’a pas encore commencé. Ces actions fonctionnent après le déverrouillage du téléphone, sans ouvrir l’application. L’envoi et les étapes finales ouvrent toujours l’application. Une seule notification est envoyée par tâche : « Préparation » devient « Prête », puis la notification disparaît quand la tâche est terminée ou mise en attente, dans l’application ou ailleurs.

Quand une étape que vous avez confirmée est effectuée, sa notification indique **Fait** et précise ce qui s’est passé. Elle reste affichée jusqu’à ce que vous touchiez **Compris** dans la liste des tâches. Sur iPhone, vous pouvez attendre la prochaine ouverture de l’application.

Si vous désactivez **Texte dans les notifications** dans **Paramètres**, puis **Sécurité**, le message fixe est conservé. C’est aussi le cas si l’écran verrouillé masque le contenu des notifications. Quand aucune information ne peut être affichée, la notification indique « Touchez pour ouvrir ». Si votre téléphone ne peut pas joindre votre Machine à l’arrivée d’une notification, les détails s’affichent dès qu’il est de nouveau en ligne.

Les notifications suivent les mêmes règles que les notifications push sur le Web : vos choix par type dans [Notifications](notifications.md), vos [heures de travail](work-hours.md), et aucune notification pendant que vous utilisez un tableau de bord.

Chaque téléphone équipé de l’application apparaît dans **Paramètres**, **Notifications**, sous **Téléphone avec l’app**. **Retirer** désactive ses notifications. Une Machine auto-hébergée a besoin de The Machine Network pour les envoyer. L’application fonctionne sans ces notifications.

## Siri

Sur iPhone et iPad, Siri fonctionne avec The Machine sans configuration. Mentionnez le nom de l’application dans votre demande, par exemple « Ajoute une tâche dans The Machine ». Les mêmes raccourcis sont disponibles dans l’application Raccourcis.

- « Ajoute une tâche », avec vos propres mots.
- « Qu’est-ce qui est en cours avec quelqu’un ? » : vos tâches et promesses en cours avec une personne ou une entreprise.
- « Qu’est-ce que j’ai promis ? » : vos promesses en cours, classées de l’échéance la plus proche à la plus éloignée.
- « Mets une tâche en attente » (jusqu’à demain) ou « Marque une tâche comme faite ».
- « Envoie un brouillon », par e-mail, dans un chat ou dans un document : Siri affiche et lit le destinataire, l’objet, le brouillon complet et ses pièces jointes, puis vous demande de confirmer. Le brouillon est envoyé après 10 secondes. Vous pouvez encore toucher **Annuler** dans le chat de la tâche. Si le brouillon a changé entre-temps, Siri lit la nouvelle version et vous demande à nouveau de confirmer. L’activité indique que l’envoi a été autorisé avec Siri.

Siri fonctionne uniquement quand le téléphone est déverrouillé. Une Machine à jour est nécessaire.

## Partager avec The Machine

Dans n’importe quelle appli, touchez Partager et choisissez The Machine. Une **Nouvelle tâche** s’ouvre avec le texte, le lien ou les fichiers que vous avez partagés. Vérifiez-les, ajoutez une date si vous le souhaitez, puis ajoutez la tâche. Rien n’est ajouté sans votre action.

Un fichier seul suffit, comme une facture ou une lettre. Votre Machine lit le texte d’un PDF et complète la tâche : son contenu, la prochaine étape et sa date. Le fichier est envoyé directement à votre Machine et y reste.

Sur Android, vous pouvez aussi partager du contenu avec le tableau de bord installé comme application : choisissez-le dans le menu de partage comme vous le feriez avec n’importe quelle autre appli.

Les forfaits et la facturation ne sont pas affichés dans l’application. **Ouvrir le compte** reste disponible dans **Paramètres** pour supprimer votre compte.
