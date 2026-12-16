---
title: L’application de bureau
area: getting-started
summary: The Machine sur Windows, Mac et Linux : votre tableau de bord dans sa propre fenêtre, et un robot dans un coin de l’écran.
code: desktop/README.md, desktop/src/record.rs, desktop/src/link.rs, dashboard/settings-desk-link.js, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, record meeting, meeting notes, zoom, meet, teams, windows, mac, macos, mac app store, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
translated: 7e4f0a4921c98af6
---
L’application de bureau ouvre votre tableau de bord dans sa propre fenêtre. Un petit robot se tient dans un coin de l’écran : cliquez dessus pour ajouter une tâche, poser une question sur vos messages ou voir ce qui vous attend. C’est un prototype.

## Télécharger l’application

Chaque lien pointe toujours vers la dernière version :

- Windows 10 ou 11, 64 bits : [the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- Mac avec macOS 14 ou version ultérieure : le [Mac App Store](https://apps.apple.com/app/id6829875215). Pour macOS 13, ou sans passer par le store : [the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)
- Linux, 64 bits : l’[AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage), le [.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb) pour Ubuntu et Debian, ou le [PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD) pour Arch et Omarchy

Ces liens sont aussi dans votre tableau de bord. Sur un ordinateur, **Paramètres**, **Applis** répertorie les trois options. Sur le vôtre, l’entrée **Cet ordinateur** vous indique celle à télécharger. Sur Mac, elle ouvre le Mac App Store. La tâche **Tirez le meilleur de The Machine** contient **Télécharger l’app de bureau**. Elle vous permet de télécharger l’application pour votre ordinateur ou ouvre les instructions pour Linux ci-dessous. Elle disparaît dès que l’application est connectée à votre Machine. Ces éléments ne s’affichent ni sur un téléphone ni dans l’application de bureau.

## Windows

Ouvrez le programme d’installation. Il s’installe uniquement pour vous, sans droits d’administrateur, et est signé par Salesflare. Sur un ordinateur qui n’a jamais utilisé WebView2, sa préparation prend quelques secondes de plus. L’application démarre juste après. Elle se met à jour automatiquement (voir Mises à jour ci-dessous).

## Mac

Téléchargez l’application depuis le Mac App Store, sur macOS 14 ou version ultérieure, avec une puce Apple ou un processeur Intel. Le store la met à jour automatiquement.

Le fichier zip contient la même application, compatible avec macOS 13 ou version ultérieure. Décompressez-le, déplacez The Machine dans Applications, puis ouvrez-la à cet endroit. macOS vous demande une fois si vous souhaitez ouvrir une application téléchargée sur Internet : choisissez **Ouvrir**. L’application est signée et notariée, et se met à jour automatiquement.

## Linux

- Toutes les distributions : rendez l’AppImage exécutable avec `chmod +x`, puis lancez-la. Si un message indique que FUSE est manquant, installez `fuse3`.
- Ubuntu 22.04, Debian 12 ou version ultérieure : `sudo apt install ./the-machine-desktop-amd64.deb`. WebKitGTK et gtk-layer-shell sont inclus.
- Arch et Omarchy : placez le PKGBUILD dans un dossier vide et lancez `makepkg -si` depuis ce dossier. Le paquet télécharge cette version, la vérifie avec la somme de contrôle indiquée dans le fichier, puis l’installe. Sous Hyprland, comme dans Omarchy, le robot reste au-dessus des autres fenêtres sans avoir sa propre fenêtre.

L’AppImage se met à jour automatiquement si elle se trouve dans un dossier qui vous appartient, comme ~/Applications. Le fichier .deb et le paquet Arch sont gérés par apt et pacman : les Paramètres vous signalent la disponibilité d’une nouvelle version, avec **Télécharger** pour le fichier .deb ou le PKGBUILD. Une AppImage extraite dans un dossier ne se met pas à jour automatiquement : utilisez l’AppImage telle quelle.

## Mises à jour

Sous Windows, sur Mac en dehors du store et avec l’AppImage, l’application recherche une nouvelle version toutes les quelques heures et la télécharge. Elle l’installe dès que cela ne vous interrompt pas : quand vous quittez l’application, juste après son démarrage ou dès qu’aucune de ses fenêtres n’a été ouverte depuis une demi-heure. Elle ne s’installe jamais lorsqu’une de ses fenêtres est ouverte.

Pour l’installer tout de suite, utilisez l’icône de l’application près de l’horloge ou ses **Paramètres**. Après une mise à jour, ses Paramètres vous l’indiquent.

## Vérifier un téléchargement

Chaque fichier est accompagné des preuves de provenance de GitHub, qui indiquent qu’il a été compilé à partir du code de The Machine par son propre workflow. Avec [GitHub CLI](https://cli.github.com) : `gh attestation verify <file> -R Salesflare/TheMachine`.

## Se connecter

La première fois, une fenêtre vous invite à vous connecter. Pour une Machine hébergée ou une Machine sur The Machine Network, votre compte s’ouvre dans le navigateur, puis l’application s’ouvre à son tour. Une Machine auto-hébergée nécessite sa propre adresse, accessible depuis un ordinateur sur votre réseau Tailscale. Sur l’ordinateur où votre Machine fonctionne (Linux ou macOS), l’application se connecte automatiquement, sans Tailscale.

Une page de votre Machine peut afficher l’application au premier plan grâce à son propre lien, `computer.themachine.desktop://open`. Ce lien ouvre uniquement l’application ou l’une de vos tâches dans celle-ci.

Si **Ouvrir dans The Machine** ou **Chat**, sur une tâche dans Todoist, Microsoft To Do ou Google Tasks, s’ouvre dans votre navigateur alors que l’application de bureau est installée sur l’ordinateur, la page vous demande **Ouvrir cette tâche dans l’application de bureau ?**. **Ouvrir** l’affiche dans l’application. La page du navigateur reste également accessible.

Le lien **Ouvrir dans The Machine** dans le corps d’une copie TickTick fonctionne de la même façon.

Pour utiliser le tableau de bord comme une application Chrome ou Edge, consultez [Installer l’application](phone-app.md).

## Le robot

Le robot disparaît lorsque la fenêtre de l’application est au premier plan, puis revient lorsqu’une autre fenêtre passe devant, ou lorsque vous réduisez ou fermez celle de l’application. Si vous avez plusieurs écrans, il se place sur celui où se trouve la fenêtre de l’application, jusqu’à ce que vous le déplaciez ailleurs (sur Hyprland, Sway et KDE, il se place sur l’écran principal). Pour le désactiver ou le réactiver : **Paramètres** (Ctrl+virgule, ou Commande-virgule sur Mac), **Afficher le robot**.

Son encadré indique quand votre Machine redémarre ou ne répond pas après trois tentatives. Le message disparaît dès qu’elle répond.

## Enregistrer une réunion

Sous Linux, l’application peut enregistrer un appel sans qu’un bot y participe : votre microphone et le son diffusé par votre ordinateur sont réunis sur une seule piste.

Lorsqu’une réunion Zoom, Meet ou Teams inscrite dans votre agenda est en cours, le robot vous demande si vous souhaitez l’enregistrer. Sans le robot, une notification vous le propose. L’enregistrement ne démarre jamais sans votre accord. Les réunions dont les notes proviennent déjà de Zoom, Meet ou Teams ne sont pas proposées. **Enregistrer une réunion**, dans le menu du robot, permet d’enregistrer n’importe quel appel.

Pendant l’enregistrement, le robot affiche un point rouge et la durée. Cliquez dessus pour mettre l’enregistrement en pause ou l’arrêter. Il s’arrête automatiquement à la fin de l’appel ou au bout de 2 h. Prévenez les participants que vous enregistrez la réunion.

Votre Machine reçoit le son par segments de 30 secondes, ne conserve que le texte et crée les notes et les tâches comme pour un enregistrement depuis votre [montre](wear-os.md). En l’absence de connexion, les segments restent sur votre ordinateur, où vous seul pouvez les lire, puis sont envoyés dès que la connexion revient. Un enregistrement est toujours envoyé à la Machine à laquelle vous étiez connecté au moment de l’enregistrement.

Les notifications de l’application suivent la colonne **Ordinateur** dans **Paramètres**, **Notifications** du tableau de bord. Consultez [Notifications](notifications.md).
