---
title: L’application de bureau
area: getting-started
summary: The Machine sur Windows, Mac et Linux : votre tableau de bord dans sa propre fenêtre, et un petit robot dans un coin de l’écran.
code: desktop/README.md, desktop/src/record.rs, desktop/src/link.rs, dashboard/settings-desk-link.js, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, record meeting, meeting notes, zoom, meet, teams, windows, mac, macos, mac app store, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
translated: f50c30793d8fa77c
---
L’application de bureau ouvre votre tableau de bord dans sa propre fenêtre. Un petit robot apparaît dans un coin de l’écran : cliquez dessus pour ajouter une tâche, poser une question sur vos messages ou voir ce qui vous est destiné. C’est un prototype.

## Télécharger l’application

Chaque lien mène toujours à la dernière version :

- Windows 10 ou 11, 64 bits : [the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- Mac avec macOS 14 ou version ultérieure : le [Mac App Store](https://apps.apple.com/app/id6829875215). Pour macOS 13 ou sans passer par le store : [the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)
- Linux, 64 bits : l’[AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage), le [.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb) pour Ubuntu et Debian, ou le [PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD) pour Arch et Omarchy

Vous les trouverez aussi dans votre tableau de bord. Sur un ordinateur, **Paramètres**, **Applis** répertorie les trois versions. Celle que vous utilisez porte la mention **Cet ordinateur** ; sur Mac, elle ouvre le Mac App Store. La tâche **Tirez le meilleur de The Machine** contient **Télécharger l’app de bureau** : elle télécharge la version pour votre ordinateur ou ouvre les étapes Linux ci-dessous. Elle disparaît dès que l’application est connectée à votre Machine. Ces options ne s’affichent ni sur un téléphone ni dans l’application de bureau.

## Windows

Ouvrez le programme d’installation. Il s’installe uniquement pour vous, sans droits d’administrateur, et est signé par Salesflare. Sur un ordinateur où WebView2 n’a jamais été utilisé, sa préparation prend quelques secondes de plus. L’application démarre juste après. Elle se met à jour automatiquement (voir la section Mises à jour ci-dessous).

## Mac

Téléchargez-la depuis le Mac App Store sur macOS 14 ou une version ultérieure, avec une puce Apple ou un processeur Intel. Le store la tient à jour.

Le fichier zip contient la même application pour macOS 13 ou une version ultérieure. Décompressez-le, déplacez The Machine dans Applications et ouvrez-la depuis ce dossier. macOS vous demande une fois si vous voulez ouvrir une application téléchargée sur Internet : choisissez **Ouvrir**. Elle est signée et notariée, et se met à jour automatiquement.

## Linux

- Toute distribution : rendez l’AppImage exécutable avec `chmod +x`, puis lancez-la. Si un message indique que FUSE manque, installez `fuse3`.
- Ubuntu 22.04, Debian 12 ou version ultérieure : `sudo apt install ./the-machine-desktop-amd64.deb`. WebKitGTK et gtk-layer-shell sont inclus.
- Arch et Omarchy : placez le PKGBUILD dans un dossier vide et exécutez `makepkg -si` dans ce dossier. Il télécharge cette version, la vérifie avec la somme de contrôle indiquée dans le fichier, puis l’installe. Sous Hyprland, comme dans Omarchy, le robot reste au-dessus des autres fenêtres sans avoir sa propre fenêtre.

L’AppImage se met à jour automatiquement si elle se trouve dans un de vos dossiers, par exemple ~/Applications. Le fichier .deb et le paquet Arch sont gérés par apt et pacman : les Paramètres vous indiquent quand une nouvelle version est disponible, avec un téléchargement du fichier .deb ou du PKGBUILD. Une AppImage décompressée dans un dossier ne se met pas à jour automatiquement : utilisez l’AppImage telle quelle.

## Mises à jour

Sous Windows, sur Mac en dehors du store et avec une AppImage, l’application recherche une nouvelle version toutes les quelques heures et la télécharge. Elle l’installe dès que cela ne gêne rien : à la fermeture de l’application, juste après son démarrage ou dès qu’aucune de ses fenêtres n’a été ouverte depuis une demi-heure. Elle ne s’installe jamais tant qu’une fenêtre de l’application est ouverte.

Pour l’installer tout de suite, utilisez l’icône de l’application près de l’horloge ou ses Paramètres. Après une mise à jour, les Paramètres vous l’indiquent.

## Vérifier un téléchargement

Chaque fichier contient les informations de provenance de compilation de GitHub. Elles indiquent qu’il a été compilé à partir du code de The Machine par son propre workflow. Avec la [GitHub CLI](https://cli.github.com) : `gh attestation verify <file> -R Salesflare/TheMachine`.

## Se connecter

La première fois, une fenêtre s’ouvre pour vous connecter. Pour une Machine hébergée ou une Machine sur The Machine Network, votre compte s’ouvre dans votre navigateur, puis l’application reprend la main. Une Machine auto-hébergée nécessite sa propre adresse, depuis un ordinateur connecté à votre réseau Tailscale. Sur l’ordinateur qui héberge votre Machine (Linux ou macOS), l’application se connecte automatiquement, sans Tailscale.

Une page de votre Machine peut afficher l’application au premier plan grâce à son propre lien, `computer.themachine.desktop://open`. Ce lien ouvre uniquement l’application ou l’une de vos tâches dans celle-ci.

Si **Ouvrir dans The Machine** ou **Chat** sur une tâche dans Todoist, Microsoft To Do ou Google Tasks s’ouvre dans votre navigateur, sur un ordinateur où l’application de bureau est installée, la page vous propose **Ouvrir cette tâche dans l’application de bureau ?** **Ouvrir** l’ouvre dans l’application. La page du navigateur reste également disponible.

Pour utiliser le tableau de bord comme une application Chrome ou Edge, consultez [Installer l’application](phone-app.md).

## Le robot

Le robot disparaît lorsque la fenêtre de l’application est au premier plan et revient lorsqu’une autre fenêtre l’est, ou lorsque vous réduisez ou fermez la fenêtre. Si vous utilisez plusieurs écrans, il apparaît sur celui où se trouve la fenêtre de l’application, jusqu’à ce que vous le déplaciez ailleurs (sur Hyprland, Sway et KDE, il apparaît sur l’écran principal). Pour l’activer ou le désactiver : Paramètres (Ctrl+virgule, ou Commande+virgule sur Mac), Afficher le robot.

Sa fenêtre vous indique si votre Machine redémarre ou ne répond pas après trois tentatives consécutives. Le message disparaît dès qu’elle répond.

## Enregistrer une réunion

Sous Linux, l’application peut enregistrer un appel sans qu’un bot s’y joigne : le son de votre micro et celui de votre ordinateur, sur une seule piste.

Lorsqu’une réunion Zoom, Meet ou Teams de votre agenda est en cours, le robot vous demande si vous voulez l’enregistrer (si le robot est désactivé, une notification s’affiche). L’enregistrement ne démarre jamais sans votre accord. Les réunions dont les notes proviennent déjà de Zoom, Meet ou Teams ne sont pas proposées. L’option Enregistrer une réunion du menu du robot permet d’enregistrer n’importe quel appel.

Pendant l’enregistrement, le robot affiche un point rouge et la durée. Cliquez dessus pour mettre l’enregistrement en pause ou l’arrêter. Il s’arrête automatiquement à la fin de l’appel ou après 2 h. Prévenez les autres personnes de la réunion que vous enregistrez.

Votre Machine reçoit le son par extraits de 30 secondes, n’en conserve que le texte, puis crée les notes et les tâches comme pour un enregistrement depuis votre [montre](wear-os.md). Sans connexion, les extraits restent sur votre ordinateur, où vous seul pouvez les lire, puis sont envoyés plus tard. Un enregistrement est toujours envoyé à la Machine à laquelle vous étiez connecté au moment où vous l’avez réalisé.

Les notifications de l’application suivent la colonne **Ordinateur** dans **Paramètres**, **Notifications** du tableau de bord. Consultez [Notifications](notifications.md).
