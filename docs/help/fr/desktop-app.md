---
title: L’application de bureau
area: getting-started
summary: The Machine sur Windows, Mac et Linux : votre tableau de bord dans sa propre fenêtre, et un robot dans un coin de l’écran.
code: desktop/README.md, desktop/src/record.rs, desktop/src/link.rs, dashboard/settings-desk-link.js, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, record meeting, meeting notes, zoom, meet, teams, windows, mac, macos, mac app store, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
translated: 3ee2f50cee6b5d7c
---
L’application de bureau ouvre votre tableau de bord dans sa propre fenêtre. Un petit robot se tient dans un coin de l’écran : cliquez dessus pour ajouter une tâche, poser une question sur vos messages ou voir ce qui vous est destiné. C’est un prototype.

## Télécharger l’application

Chaque lien mène toujours à la dernière version :

- Windows 10 ou 11, 64 bits : [the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- Mac avec macOS 14 ou version ultérieure : le [Mac App Store](https://apps.apple.com/app/id6829875215). Pour macOS 13, ou sans passer par la boutique : [the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)
- Linux, 64 bits : l’[AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage), le fichier [.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb) pour Ubuntu et Debian, ou le [PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD) pour Arch et Omarchy

Vous les trouverez aussi dans votre tableau de bord. Sur un ordinateur, **Paramètres**, **Applis** répertorie les trois versions, avec **Cet ordinateur** pour celle qui convient à votre ordinateur. Sur Mac, le lien ouvre le Mac App Store. La tâche **Tirez le meilleur de The Machine** contient **Télécharger l’app de bureau**. Elle télécharge la version pour votre ordinateur ou ouvre les étapes Linux ci-dessous. Cette tâche disparaît une fois l’application connectée à votre Machine. Ces options ne s’affichent ni sur un téléphone ni dans l’application de bureau.

## Windows

Ouvrez le programme d’installation. Il s’installe uniquement pour votre compte, sans droits d’administrateur, et est signé par Salesflare. Sur un ordinateur qui n’a jamais utilisé WebView2, sa préparation prend quelques secondes de plus. L’application démarre juste après. Elle se met à jour automatiquement (voir la section Mises à jour ci-dessous).

## Mac

Téléchargez l’application depuis le Mac App Store sur macOS 14 ou version ultérieure, avec une puce Apple ou un processeur Intel. La boutique la met à jour automatiquement.

Le fichier zip contient la même application pour macOS 13 ou version ultérieure. Décompressez-le, déplacez The Machine dans Applications et ouvrez-la depuis ce dossier. macOS vous demande une fois si vous souhaitez ouvrir une application téléchargée depuis Internet : choisissez Ouvrir. Elle est signée et certifiée par Apple, et se met à jour automatiquement.

## Linux

- Toutes les distributions : rendez l’AppImage exécutable avec `chmod +x`, puis lancez-la. Si un message indique que FUSE est manquant, installez `fuse3`.
- Ubuntu 22.04, Debian 12 ou version ultérieure : `sudo apt install ./the-machine-desktop-amd64.deb`. WebKitGTK et gtk-layer-shell sont inclus.
- Arch et Omarchy : placez le PKGBUILD dans un dossier vide et lancez `makepkg -si` depuis ce dossier. Le fichier télécharge cette version, la vérifie à l’aide de la somme de contrôle qu’il contient, puis l’installe. Sous Hyprland, comme dans Omarchy, le robot reste au-dessus des autres fenêtres sans avoir sa propre fenêtre.

L’AppImage se met à jour automatiquement si elle se trouve dans un dossier qui vous appartient, par exemple ~/Applications. Le fichier .deb et le paquet Arch sont gérés par apt et pacman : les Paramètres vous indiquent quand une nouvelle version est disponible, avec Télécharger pour le fichier .deb ou le PKGBUILD. Une AppImage décompressée dans un dossier ne se met pas à jour automatiquement. Utilisez l’AppImage telle quelle.

## Mises à jour

Sous Windows, sur Mac en dehors de la boutique et avec l’AppImage, l’application recherche une nouvelle version toutes les quelques heures et la télécharge. Elle l’installe quand cela ne gêne personne : à la fermeture de l’application, juste après son démarrage ou dès qu’aucune de ses fenêtres n’a été ouverte pendant une demi-heure. Elle ne s’installe jamais quand une fenêtre est ouverte.

Pour l’installer tout de suite, utilisez l’icône de l’application près de l’horloge ou ses Paramètres. Après une mise à jour, les Paramètres vous l’indiquent.

## Vérifier un téléchargement

Chaque fichier possède les informations de provenance de la compilation GitHub, qui indiquent qu’il a été créé à partir du code de The Machine par son propre processus de compilation. Avec la [GitHub CLI](https://cli.github.com) : `gh attestation verify <file> -R Salesflare/TheMachine`.

## Se connecter

La première fois, une fenêtre vous invite à vous connecter. Pour une Machine hébergée ou une Machine sur The Machine Network, votre compte s’ouvre dans le navigateur, puis l’application reprend la main. Pour une Machine auto-hébergée, saisissez son adresse, depuis un ordinateur connecté à votre réseau Tailscale.

Une page de votre Machine peut afficher l’application au premier plan grâce à un lien dédié, `computer.themachine.desktop://open`. Ce lien ouvre uniquement l’application ou l’une de vos tâches.

Si **Ouvrir dans The Machine** ou **Chat** sur une tâche de Todoist, Microsoft To Do ou Google Tasks s’ouvre dans votre navigateur, sur un ordinateur où l’application de bureau est installée, la page vous demande **Ouvrir cette tâche dans l’application de bureau ?** **Ouvrir** l’ouvre dans l’application. La page du navigateur reste également utilisable.

Pour utiliser le tableau de bord comme une application dans Chrome ou Edge, consultez [Installer l’application](phone-app.md).

## Le robot

Le robot disparaît quand la fenêtre de l’application est au premier plan. Il réapparaît quand une autre fenêtre passe au premier plan, ou quand vous réduisez ou fermez celle de l’application. Si vous avez plusieurs écrans, il reste sur celui où se trouve la fenêtre de l’application, jusqu’à ce que vous le déplaciez ailleurs. Sous Hyprland, Sway et KDE, il reste sur l’écran principal. Pour l’activer ou le désactiver : Paramètres (Ctrl+virgule ou Commande+virgule sur Mac), Afficher le robot.

Son encadré vous indique quand votre Machine redémarre ou ne répond pas après trois tentatives d’affilée. Le message disparaît dès qu’elle répond.

## Enregistrer une réunion

Sous Linux, l’application peut enregistrer un appel sans qu’un robot y participe : le son de votre micro et celui diffusé par votre ordinateur sont réunis sur une seule piste.

Lorsqu’une réunion Zoom, Meet ou Teams de votre agenda est en cours, le robot vous demande si vous souhaitez l’enregistrer. Si le robot est désactivé, une notification vous le demande. L’enregistrement ne démarre jamais avant que vous choisissiez Enregistrer. Les réunions dont les notes proviennent déjà de Zoom, Meet ou Teams ne sont pas proposées. L’option Enregistrer une réunion du menu du robot permet d’enregistrer n’importe quel appel.

Pendant l’enregistrement, un point rouge et la durée s’affichent sur le robot. Cliquez dessus pour mettre l’enregistrement en pause ou l’arrêter. Il s’arrête automatiquement à la fin de l’appel ou après 2 heures. Prévenez les participants que vous enregistrez la réunion.

Votre Machine reçoit le son sous forme de clips de 30 secondes, ne conserve que le texte, puis crée les notes et les tâches comme pour un enregistrement depuis votre [montre](wear-os.md). Sans connexion, les clips restent sur votre ordinateur, où vous seul pouvez les lire, puis sont envoyés dès que possible. Un enregistrement est toujours envoyé uniquement à la Machine à laquelle vous étiez connecté au moment de l’enregistrement.

Les notifications de l’application suivent la colonne **Ordinateur** dans **Paramètres**, **Notifications** du tableau de bord. Consultez [Notifications](notifications.md).
