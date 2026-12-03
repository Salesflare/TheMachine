---
title: L’application de bureau
area: getting-started
summary: The Machine sur Windows, Mac et Linux : votre tableau de bord dans sa propre fenêtre et un robot dans un coin de l’écran.
code: desktop/README.md, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, windows, mac, macos, mac app store, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
translated: 243c118765b25640
---
L’application de bureau ouvre votre tableau de bord dans sa propre fenêtre. Un petit robot apparaît dans un coin de l’écran : cliquez dessus pour ajouter une tâche, poser une question sur vos messages ou voir ce qui est prévu pour vous. C’est un prototype.

## Télécharger l’application

Chaque lien propose toujours la dernière version :

- Windows 10 ou 11, 64 bits : [the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- Mac avec macOS 14 ou une version ultérieure : le [Mac App Store](https://apps.apple.com/app/id6829875215). Pour macOS 13, ou sans passer par le Store : [the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)
- Linux, 64 bits : l’[AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage), le fichier [.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb) pour Ubuntu et Debian, ou le [PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD) pour Arch et Omarchy

Vous les trouverez aussi dans votre tableau de bord. Sur un ordinateur, **Paramètres**, **Applis** répertorie les trois options, avec **Cet ordinateur** pour votre appareil. Sur Mac, cette option ouvre le Mac App Store. La tâche **Tirez le meilleur de The Machine** propose **Télécharger l’app de bureau**, qui télécharge la version adaptée à votre ordinateur ou ouvre les étapes pour Linux ci-dessous. Elle disparaît dès que l’application est connectée à votre Machine. Aucune de ces options n’apparaît sur un téléphone ni dans l’application de bureau.

## Windows

Ouvrez le programme d’installation. Il s’installe uniquement pour vous, sans droits d’administrateur, et est signé par Salesflare. Sur un ordinateur qui n’a jamais utilisé WebView2, quelques secondes supplémentaires sont nécessaires pour le préparer. L’application démarre juste après. Elle se met à jour automatiquement : ses Paramètres indiquent quand une nouvelle version est prête.

## Mac

Téléchargez l’application depuis le Mac App Store, sur macOS 14 ou une version ultérieure, avec une puce Apple ou Intel. Le Store la tient à jour.

L’archive zip contient la même application pour macOS 13 ou une version ultérieure. Décompressez-la, déplacez The Machine dans Applications et ouvrez-la depuis ce dossier. macOS vous demande une fois si vous souhaitez ouvrir une application téléchargée sur Internet : choisissez Ouvrir. L’application est signée et notariée, et se met à jour automatiquement.

## Linux

- Toute distribution : rendez l’AppImage exécutable avec `chmod +x`, puis lancez-la. Si un message indique que FUSE manque, installez `fuse3`.
- Ubuntu 22.04, Debian 12 ou une version ultérieure : `sudo apt install ./the-machine-desktop-amd64.deb`. WebKitGTK et gtk-layer-shell sont inclus.
- Arch et Omarchy : placez le PKGBUILD dans un dossier vide et exécutez `makepkg -si` dans ce dossier. La commande télécharge cette version, la vérifie avec la somme de contrôle indiquée dans le fichier, puis l’installe. Sous Hyprland, comme dans Omarchy, le robot reste au-dessus des autres fenêtres sans avoir sa propre fenêtre.

L’AppImage se met à jour automatiquement si elle se trouve dans un de vos dossiers, par exemple ~/Applications : ses Paramètres indiquent quand une nouvelle version est prête. Le fichier .deb et le paquet Arch restent gérés par apt et pacman. Les Paramètres indiquent quand une version plus récente est disponible, avec un lien Télécharger pour le fichier .deb ou le PKGBUILD. Une AppImage extraite dans un dossier ne se met pas à jour automatiquement : utilisez l’AppImage telle quelle.

## Vérifier un téléchargement

Chaque fichier est accompagné d’une attestation de provenance de compilation de GitHub, qui indique qu’il a été compilé à partir du code de The Machine par son propre workflow. Avec la [GitHub CLI](https://cli.github.com) : `gh attestation verify <file> -R Salesflare/TheMachine`.

## Se connecter

La première fois, la fenêtre de l’application vous invite à vous connecter. Pour une Machine hébergée ou une Machine sur The Machine Network, l’application ouvre votre compte dans votre navigateur, puis revient à l’application. Une Machine auto-hébergée nécessite sa propre adresse, accessible depuis un ordinateur sur votre réseau Tailscale.

Une page de votre Machine peut afficher l’application au premier plan grâce à son lien dédié, `computer.themachine.desktop://open`. Ce lien ouvre uniquement l’application et ne transmet aucune donnée.

Pour utiliser le tableau de bord comme une application dans Chrome ou Edge, consultez [Installer l’application](phone-app.md).

## Le robot

Le robot disparaît lorsque la fenêtre de l’application est au premier plan, et réapparaît lorsqu’une autre fenêtre l’est, ou lorsque vous réduisez ou fermez l’application. Si vous avez plusieurs écrans, il apparaît sur celui où se trouve la fenêtre de l’application, jusqu’à ce que vous le déplaciez ailleurs. Sous Hyprland, Sway et KDE, il apparaît sur l’écran principal. Pour l’activer ou le désactiver : Paramètres (Ctrl+virgule, ou Commande+virgule sur Mac), Afficher le robot.

Les notifications de l’application suivent la colonne **Ordinateur** dans **Paramètres**, **Notifications** du tableau de bord. Consultez [Notifications](notifications.md).
