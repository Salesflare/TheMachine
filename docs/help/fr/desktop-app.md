---
title: L’application de bureau
area: getting-started
summary: The Machine sous Windows, Mac et Linux : votre tableau de bord dans sa propre fenêtre, et un robot dans un coin de l’écran.
code: desktop/README.md, desktop/src/link.rs, dashboard/settings-desk-link.js, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, windows, mac, macos, mac app store, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
translated: 88200cbbe83d3b7e
---
L’application de bureau ouvre votre tableau de bord dans sa propre fenêtre. Un petit robot se tient dans un coin de l’écran : cliquez dessus pour ajouter une tâche, poser une question sur vos messages ou voir ce qui vous concerne. C’est un prototype.

## Télécharger l’application

Chaque lien donne toujours accès à la dernière version :

- Windows 10 ou 11, 64 bits : [the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- Mac avec macOS 14 ou version ultérieure : le [Mac App Store](https://apps.apple.com/app/id6829875215). Pour macOS 13, ou sans passer par le store : [the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)
- Linux, 64 bits : l’[AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage), le fichier [.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb) pour Ubuntu et Debian, ou le [PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD) pour Arch et Omarchy

Vous les trouverez aussi dans votre tableau de bord. Sur un ordinateur, **Paramètres**, **Applis** répertorie les trois versions. **Cet ordinateur** indique celle qui correspond à votre ordinateur. Sur Mac, le lien ouvre le Mac App Store. La tâche **Tirez le meilleur de The Machine** propose **Télécharger l’app de bureau** pour télécharger la version adaptée à votre ordinateur, ou afficher les étapes Linux ci-dessous. Elle disparaît dès que l’application est connectée à votre Machine. Ces options ne s’affichent ni sur un téléphone ni dans l’application de bureau.

## Windows

Ouvrez le programme d’installation. Il s’installe uniquement pour vous, sans droits d’administrateur, et il est signé par Salesflare. Sur un ordinateur qui n’a jamais utilisé WebView2, quelques secondes supplémentaires sont nécessaires pour le configurer. L’application démarre dès que c’est fait. Elle se met à jour automatiquement. Ses paramètres vous indiquent quand une nouvelle version est prête.

## Mac

Téléchargez l’application depuis le Mac App Store. Elle est compatible avec macOS 14 ou version ultérieure, sur les Mac équipés d’une puce Apple ou d’un processeur Intel. Le store la tient à jour.

Le fichier zip contient la même application, compatible avec macOS 13 ou version ultérieure. Décompressez-le, déplacez The Machine dans Applications, puis ouvrez-la depuis ce dossier. macOS vous demande une fois si vous souhaitez ouvrir une application téléchargée depuis Internet : choisissez Ouvrir. L’application est signée et notariée, et se met à jour automatiquement.

## Linux

- Toutes les distributions : rendez l’AppImage exécutable avec `chmod +x`, puis lancez-la. Si un message indique que FUSE est manquant, installez `fuse3`.
- Ubuntu 22.04, Debian 12 ou version ultérieure : `sudo apt install ./the-machine-desktop-amd64.deb`. WebKitGTK et gtk-layer-shell sont inclus.
- Arch et Omarchy : placez le PKGBUILD dans un dossier vide, puis exécutez `makepkg -si` depuis ce dossier. Il télécharge cette version, vérifie qu’elle correspond à la somme de contrôle du fichier, puis l’installe. Sous Hyprland, comme dans Omarchy, le robot reste au-dessus des autres fenêtres sans avoir sa propre fenêtre.

L’AppImage se met à jour automatiquement si elle se trouve dans un dossier qui vous appartient, comme ~/Applications. Ses paramètres vous indiquent quand une nouvelle version est prête. Le fichier .deb et le paquet Arch sont gérés par apt et pacman. Les paramètres vous indiquent quand une version plus récente est disponible, avec **Télécharger** pour le fichier .deb ou le PKGBUILD. Une AppImage décompressée dans un dossier ne se met pas à jour automatiquement. Utilisez l’AppImage telle quelle.

## Vérifier un téléchargement

Chaque fichier dispose des attestations de provenance de GitHub, qui indiquent qu’il a été compilé à partir du code de The Machine par son propre workflow. Avec la [CLI GitHub](https://cli.github.com) : `gh attestation verify <file> -R Salesflare/TheMachine`.

## Se connecter

Lors du premier lancement, une fenêtre vous invite à vous connecter. Pour une Machine hébergée ou une Machine sur The Machine Network, votre compte s’ouvre dans le navigateur, puis l’application s’ouvre à nouveau. Pour une Machine auto-hébergée, il faut saisir son adresse depuis un ordinateur connecté à votre réseau Tailscale.

Une page de votre Machine peut afficher l’application au premier plan grâce à son propre lien, `computer.themachine.desktop://open`. Ce lien ouvre uniquement l’application ou l’une de vos tâches dans celle-ci.

Si **Ouvrir dans The Machine** ou **Chat** pour une tâche dans Todoist, Microsoft To Do ou Google Tasks s’ouvre dans votre navigateur, sur un ordinateur où vous utilisez l’application de bureau, la page vous demande **Ouvrir cette tâche dans l’application de bureau ?**. **Ouvrir** lance la tâche dans l’application. La page du navigateur reste également accessible.

Pour utiliser le tableau de bord comme une application dans Chrome ou Edge, consultez [Installer l’application](phone-app.md).

## Le robot

Le robot disparaît lorsque la fenêtre de l’application est au premier plan, puis revient lorsqu’une autre fenêtre passe devant ou lorsque vous réduisez ou fermez l’application. Si vous utilisez plusieurs écrans, il s’affiche sur celui où se trouve la fenêtre de l’application, jusqu’à ce que vous le déplaciez ailleurs. Sous Hyprland, Sway et KDE, il s’affiche sur l’écran principal. Pour le désactiver ou l’activer : Paramètres (Ctrl+virgule, ou Commande+virgule sur Mac), **Afficher le robot**.

Les notifications de l’application suivent la colonne **Ordinateur** dans **Paramètres**, **Notifications** du tableau de bord. Consultez [Notifications](notifications.md).
