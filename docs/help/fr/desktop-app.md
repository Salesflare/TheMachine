---
title: L’application de bureau
area: getting-started
summary: The Machine sur Windows, Mac et Linux : votre tableau de bord dans une fenêtre dédiée, et un robot dans un coin de l’écran.
code: desktop/README.md, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, windows, mac, macos, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
translated: 9bce7571aa3475f5
---
L’application de bureau ouvre votre tableau de bord dans une fenêtre dédiée. Un petit robot se tient dans un coin de l’écran : cliquez dessus pour ajouter une tâche, poser une question sur vos messages ou voir ce qui vous est destiné. C’est un prototype.

## Télécharger l’application

Chaque lien mène toujours à la version la plus récente :

- Windows 10 ou 11, 64 bits : [the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- Mac avec macOS 13 ou version ultérieure : [the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)
- Linux, 64 bits : l’[AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage), le fichier [.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb) pour Ubuntu et Debian, ou le [PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD) pour Arch et Omarchy

Vous les trouverez aussi dans votre tableau de bord. Sur un ordinateur, **Paramètres** > **Applis** répertorie les trois versions. La vôtre porte la mention **Cet ordinateur**. La tâche **Tirez le meilleur de The Machine** propose **Télécharger l’app de bureau**. Elle télécharge la version adaptée à votre ordinateur ou ouvre les étapes Linux ci-dessous. Elle disparaît une fois que l’application est connectée à votre Machine. Cette tâche n’apparaît ni sur un téléphone ni dans l’application de bureau.

## Windows

Ouvrez le programme d’installation. Il s’installe uniquement pour vous, sans droits d’administrateur, et est signé par Salesflare. Sur un ordinateur qui n’a jamais utilisé WebView2, son installation prend quelques secondes de plus. L’application démarre dès qu’elle est prête. Elle se met à jour automatiquement : ses **Paramètres** indiquent quand une nouvelle version est prête.

## Mac

Décompressez le fichier ZIP, déplacez The Machine dans Applications, puis ouvrez-la depuis ce dossier. macOS vous demande une seule fois si vous souhaitez ouvrir une app téléchargée depuis Internet : choisissez **Ouvrir**. L’application est signée et notariée, et se met à jour automatiquement.

## Linux

- Toutes distributions : rendez l’AppImage exécutable avec `chmod +x`, puis lancez-la. Si un message indique que FUSE est manquant, installez `fuse3`.
- Ubuntu 22.04, Debian 12 ou version ultérieure : `sudo apt install ./the-machine-desktop-amd64.deb`. WebKitGTK et gtk-layer-shell sont inclus.
- Arch et Omarchy : placez le PKGBUILD dans un dossier vide, puis exécutez `makepkg -si` depuis ce dossier. Il télécharge cette version, la vérifie à l’aide de la somme de contrôle indiquée dans le fichier, puis l’installe. Sous Hyprland, comme dans Omarchy, le robot reste au-dessus des autres fenêtres sans avoir sa propre fenêtre.

L’AppImage se met à jour automatiquement si elle se trouve dans un dossier qui vous appartient, comme ~/Applications. Ses **Paramètres** indiquent quand une nouvelle version est prête. Les paquets .deb et Arch sont gérés par apt et pacman : les **Paramètres** indiquent quand une nouvelle version est disponible, avec **Télécharger** pour le fichier .deb ou le PKGBUILD. Une AppImage décompressée dans un dossier ne se met pas à jour automatiquement : utilisez l’AppImage telle quelle.

## Vérifier un téléchargement

Chaque fichier possède les attestations de compilation de GitHub, qui montrent qu’il a été créé à partir du code de The Machine par son propre workflow. Avec la [CLI GitHub](https://cli.github.com) : `gh attestation verify <file> -R Salesflare/TheMachine`.

## Se connecter

La première fois, la fenêtre de l’application vous invite à vous connecter. Pour une Machine hébergée ou une Machine sur The Machine Network, votre compte s’ouvre dans votre navigateur, puis l’application s’affiche à nouveau. Pour une Machine auto-hébergée, saisissez son adresse depuis un ordinateur connecté à votre réseau Tailscale.

Une page de votre Machine peut faire passer l’application au premier plan grâce à son lien dédié, `computer.themachine.desktop://open`. Ce lien ouvre uniquement l’application et ne transmet aucune information.

Pour utiliser votre tableau de bord comme une application Chrome ou Edge, consultez [Installer l’application](phone-app.md).

## Le robot

Le robot disparaît lorsque la fenêtre de l’application est au premier plan. Il réapparaît lorsqu’une autre fenêtre passe au premier plan, ou lorsque vous réduisez ou fermez l’application. Si vous utilisez plusieurs écrans, il se place sur celui où se trouve la fenêtre de l’application, jusqu’à ce que vous le déplaciez ailleurs. Sous Hyprland, Sway et KDE, il se place sur l’écran principal. Pour l’activer ou le désactiver : **Paramètres** (Ctrl+virgule, ou Commande+virgule sur Mac), **Afficher le robot**.

Les notifications de l’application suivent la colonne **Ordinateur** dans **Paramètres** > **Notifications** du tableau de bord. Consultez [Notifications](notifications.md).
