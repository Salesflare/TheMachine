---
title: L’application de bureau
area: getting-started
summary: The Machine sur Windows, Mac et Linux : votre tableau de bord dans sa propre fenêtre, et un robot dans un coin de l’écran.
code: desktop/README.md, desktop/src/link.rs, dashboard/settings-desk-link.js, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, windows, mac, macos, mac app store, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
translated: b24609fdf1aca889
---
L’application de bureau ouvre votre tableau de bord dans sa propre fenêtre. Un petit robot se tient dans un coin de l’écran : cliquez dessus pour ajouter une tâche, poser une question sur vos messages ou voir ce qui vous est destiné. C’est un prototype.

## Télécharger l’application

Chaque lien mène toujours à la dernière version :

- Windows 10 ou 11, 64 bits : [the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- Mac avec macOS 14 ou version ultérieure : le [Mac App Store](https://apps.apple.com/app/id6829875215). Pour macOS 13, ou sans passer par le store : [the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)
- Linux, 64 bits : l’[AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage), le [.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb) pour Ubuntu et Debian, ou le [PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD) pour Arch et Omarchy

Vous trouverez aussi ces liens dans votre tableau de bord. Sur un ordinateur, dans **Paramètres**, **Applis**, les trois versions sont listées. **Cet ordinateur** indique celle qui correspond à votre ordinateur. Sur Mac, le lien ouvre le Mac App Store. La tâche **Tirez le meilleur de The Machine** contient **Télécharger l’app de bureau**. Ce lien télécharge l’application adaptée à votre ordinateur ou ouvre les étapes Linux ci-dessous. La tâche disparaît une fois l’application connectée à votre Machine. Ces options ne s’affichent ni sur un téléphone ni dans l’application de bureau.

## Windows

Ouvrez le programme d’installation. Il s’installe pour vous uniquement, sans droits d’administrateur, et est signé par Salesflare. Sur un ordinateur qui n’a jamais utilisé WebView2, il faut quelques secondes de plus pour le préparer. L’application démarre juste après. Elle se met à jour automatiquement (voir la section Mises à jour ci-dessous).

## Mac

Téléchargez l’application depuis le Mac App Store, sur macOS 14 ou version ultérieure, avec une puce Apple ou un processeur Intel. Le store la maintient à jour.

Le fichier zip contient la même application pour macOS 13 ou version ultérieure. Décompressez-le, déplacez The Machine dans Applications et ouvrez-la depuis ce dossier. macOS vous demande une fois si vous souhaitez ouvrir une application téléchargée sur Internet : choisissez Open. L’application est signée et notariée, et se met à jour automatiquement.

## Linux

- Toutes les distributions : rendez l’AppImage exécutable avec `chmod +x`, puis lancez-la. Si un message indique que FUSE est manquant, installez `fuse3`.
- Ubuntu 22.04, Debian 12 ou version ultérieure : `sudo apt install ./the-machine-desktop-amd64.deb`. WebKitGTK et gtk-layer-shell sont inclus.
- Arch et Omarchy : placez le PKGBUILD dans un dossier vide et lancez `makepkg -si` depuis ce dossier. Il télécharge cette version, la vérifie à l’aide de la somme de contrôle du fichier, puis l’installe. Sur Hyprland, comme dans Omarchy, le robot reste au-dessus des autres fenêtres sans avoir sa propre fenêtre.

L’AppImage se met à jour automatiquement si elle se trouve dans un de vos dossiers, comme ~/Applications. Le .deb et le paquet Arch restent gérés par apt et pacman. Les Paramètres vous indiquent quand une nouvelle version est disponible, avec un téléchargement pour le .deb ou le PKGBUILD. Une AppImage décompressée dans un dossier ne se met pas à jour automatiquement : utilisez l’AppImage telle quelle.

## Mises à jour

Sous Windows, sur Mac hors du store et avec une AppImage, l’application recherche une nouvelle version toutes les quelques heures et la télécharge. Elle l’installe quand cela ne vous dérange pas : à la fermeture de l’application, juste après son démarrage ou lorsqu’aucune de ses fenêtres n’a été ouverte depuis une demi-heure. Elle ne s’installe jamais tant qu’une de ses fenêtres est ouverte.

Pour installer la mise à jour tout de suite, utilisez l’icône de l’application près de l’horloge ou ses Paramètres. Après une mise à jour, les Paramètres vous l’indiquent.

## Vérifier un téléchargement

Chaque fichier dispose de l’attestation de provenance de build de GitHub. Elle indique que le fichier a été créé à partir du code de The Machine par son propre workflow. Avec la [CLI GitHub](https://cli.github.com) : `gh attestation verify <file> -R Salesflare/TheMachine`.

## Se connecter

La première fois, la fenêtre de l’application vous invite à vous connecter. Pour une Machine hébergée ou une Machine sur The Machine Network, elle ouvre votre compte dans le navigateur, puis revient dans l’application. Pour une Machine auto-hébergée, vous devez saisir son adresse, depuis un ordinateur connecté à votre réseau Tailscale.

Une page de votre Machine peut afficher l’application au premier plan grâce à son propre lien, `computer.themachine.desktop://open`. Ce lien ouvre uniquement l’application ou l’une de vos tâches.

Si **Ouvrir dans The Machine** ou **Chat** sur une tâche dans Todoist, Microsoft To Do ou Google Tasks s’ouvre dans votre navigateur, sur un ordinateur où vous utilisez l’application de bureau, la page vous propose **Ouvrir cette tâche dans l’application de bureau ?** **Ouvrir** l’ouvre dans l’application. La page du navigateur reste aussi utilisable.

Pour utiliser le tableau de bord comme une application Chrome ou Edge, consultez [Installer l’application](phone-app.md).

## Le robot

Le robot disparaît lorsque la fenêtre de l’application est au premier plan et revient lorsqu’une autre fenêtre passe devant, ou lorsque vous réduisez ou fermez la fenêtre. Si vous avez plusieurs écrans, il se place sur celui où se trouve la fenêtre de l’application, jusqu’à ce que vous le déplaciez ailleurs (sur Hyprland, Sway et KDE, il reste sur l’écran principal). Pour l’activer ou le désactiver : Paramètres (Ctrl+comma, ou Command-comma sur Mac), Afficher le robot.

Son encadré indique quand votre Machine redémarre ou ne répond pas après trois tentatives consécutives. Le message disparaît dès qu’elle répond.

Les notifications de l’application suivent la colonne **Ordinateur** dans **Paramètres**, **Notifications** du tableau de bord. Consultez [Notifications](notifications.md).
