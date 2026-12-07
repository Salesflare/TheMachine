---
title: L’application de bureau
area: getting-started
summary: The Machine sur Windows, Mac et Linux : votre tableau de bord dans sa propre fenêtre et un robot dans un coin de l’écran.
code: desktop/README.md, desktop/src/link.rs, dashboard/settings-desk-link.js, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, windows, mac, macos, mac app store, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
translated: f1f496364c90373d
---
L’application de bureau ouvre votre tableau de bord dans sa propre fenêtre. Un petit robot apparaît dans un coin de l’écran : cliquez dessus pour ajouter une tâche, poser une question sur vos messages ou voir ce qui vous est destiné. C’est un prototype.

## Télécharger l’application

Chaque lien mène toujours à la version la plus récente :

- Windows 10 ou 11, 64 bits : [the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- Mac avec macOS 14 ou version ultérieure : le [Mac App Store](https://apps.apple.com/app/id6829875215). Pour macOS 13, ou si vous n’utilisez pas le Store : [the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)
- Linux, 64 bits : l’[AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage), le fichier [.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb) pour Ubuntu et Debian, ou le [PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD) pour Arch et Omarchy

Vous les trouverez aussi dans votre tableau de bord. Sur un ordinateur, **Paramètres**, **Applis** répertorie les trois versions et indique **Cet ordinateur** pour celle qui convient à votre appareil. Sur Mac, le lien ouvre le Mac App Store. La tâche **Tirez le meilleur de The Machine** contient **Télécharger l’app de bureau**. Ce lien télécharge la version qui convient à votre ordinateur ou ouvre les instructions Linux ci-dessous. La tâche disparaît dès que l’application est connectée à votre Machine. Ces options ne s’affichent ni sur téléphone ni dans l’application de bureau.

## Windows

Ouvrez le programme d’installation. Il s’installe uniquement pour vous, sans droits d’administrateur, et est signé par Salesflare. Si aucun logiciel n’a encore utilisé WebView2 sur l’ordinateur, son installation prend quelques secondes de plus. L’application démarre juste après. Elle se met à jour automatiquement (voir la section Mises à jour ci-dessous).

## Mac

Téléchargez l’application depuis le Mac App Store. Elle fonctionne sous macOS 14 ou version ultérieure, sur les Mac avec puce Apple ou processeur Intel. Le Store la maintient à jour.

Le fichier zip contient la même application pour macOS 13 ou version ultérieure. Décompressez-le, déplacez The Machine dans Applications, puis ouvrez-la depuis ce dossier. macOS vous demande une fois si vous voulez ouvrir une app téléchargée sur Internet : choisissez Ouvrir. L’application est signée et notariée, et se met à jour automatiquement.

## Linux

- Toutes les distributions : rendez l’AppImage exécutable avec `chmod +x`, puis lancez-la. Si un message indique que FUSE manque, installez `fuse3`.
- Ubuntu 22.04, Debian 12 ou version ultérieure : `sudo apt install ./the-machine-desktop-amd64.deb`. WebKitGTK et gtk-layer-shell sont inclus.
- Arch et Omarchy : placez le PKGBUILD dans un dossier vide et exécutez `makepkg -si` dans ce dossier. Il télécharge la version correspondante, la vérifie à l’aide de la somme de contrôle indiquée dans le fichier, puis l’installe. Sous Hyprland, comme dans Omarchy, le robot reste au-dessus des autres fenêtres sans avoir sa propre fenêtre.

L’AppImage se met à jour automatiquement si elle se trouve dans un dossier qui vous appartient, comme ~/Applications. Le fichier .deb et le paquet Arch sont gérés par apt et pacman. Paramètres vous indique quand une nouvelle version est disponible, avec Télécharger pour le fichier .deb ou le PKGBUILD. Une AppImage décompressée dans un dossier ne se met pas à jour automatiquement. Utilisez l’AppImage telle quelle.

## Mises à jour

Sous Windows, sur Mac en dehors du Store et avec l’AppImage, l’application recherche une nouvelle version toutes les quelques heures et la télécharge. Elle l’installe lorsque cela ne risque pas d’interrompre votre travail : quand vous quittez l’application, juste après son démarrage ou dès qu’aucune de ses fenêtres n’a été ouverte depuis une demi-heure. Elle ne s’installe jamais lorsqu’une de ses fenêtres est ouverte.

Pour l’installer tout de suite, utilisez l’icône de l’application près de l’horloge ou ses paramètres. Après une mise à jour, ses paramètres vous le signalent.

## Vérifier un téléchargement

Chaque fichier comprend la provenance de compilation de GitHub, qui indique qu’il a été compilé à partir du code de The Machine par son propre workflow. Avec le [GitHub CLI](https://cli.github.com) : `gh attestation verify <file> -R Salesflare/TheMachine`.

## Se connecter

La première fois, la fenêtre de l’application vous invite à vous connecter. Pour une Machine hébergée ou sur The Machine Network, elle ouvre votre compte dans le navigateur, puis revient dans l’application. Pour une Machine auto-hébergée, indiquez son adresse, depuis un ordinateur connecté à votre réseau Tailscale.

Une page de votre Machine peut mettre l’application au premier plan grâce à son propre lien, `computer.themachine.desktop://open`. Ce lien ouvre uniquement l’application ou l’une de vos tâches dans celle-ci.

Si **Ouvrir dans The Machine** ou **Chat**, sur une tâche dans Todoist, Microsoft To Do ou Google Tasks, s’ouvre dans votre navigateur sur un ordinateur où vous utilisez l’application de bureau, la page vous demande **Ouvrir cette tâche dans l’application de bureau ?** Le bouton **Ouvrir** l’affiche dans l’application. Vous pouvez aussi continuer à utiliser la page dans le navigateur.

Pour utiliser le tableau de bord comme une application Chrome ou Edge, consultez [Installer l’application](phone-app.md).

## Le robot

Le robot disparaît lorsque la fenêtre de l’application est au premier plan. Il réapparaît lorsqu’une autre fenêtre passe au premier plan, ou lorsque vous réduisez ou fermez la fenêtre de l’application. Si vous avez plusieurs écrans, il apparaît sur celui où se trouve la fenêtre de l’application jusqu’à ce que vous le déplaciez ailleurs. Sous Hyprland, Sway et KDE, il apparaît sur l’écran principal. Pour l’activer ou le désactiver : Paramètres (Ctrl+virgule, ou Commande+virgule sur Mac), Afficher le robot.

Les notifications de l’application suivent la colonne **Ordinateur** dans **Paramètres**, **Notifications** du tableau de bord. Consultez [Notifications](notifications.md).
