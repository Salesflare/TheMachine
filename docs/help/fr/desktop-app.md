---
title: L’application de bureau
area: getting-started
summary: The Machine sur Windows, Mac et Linux : votre tableau de bord dans une fenêtre dédiée et un robot dans un coin de l’écran.
code: desktop/README.md, desktop/src/record.rs, desktop/src/link.rs, dashboard/settings-desk-link.js, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, record meeting, meeting notes, zoom, meet, teams, windows, mac, macos, mac app store, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
translated: e3cbd7fcb2423cc4
---
L’application de bureau ouvre votre tableau de bord dans une fenêtre dédiée. Un petit robot se trouve dans un coin de l’écran. Cliquez dessus pour ajouter une tâche, poser une question sur vos messages ou voir ce qui vous concerne. C’est un prototype.

## Télécharger l’application

Chaque lien mène toujours à la dernière version :

- Windows 10 ou 11, 64 bits : [the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- Mac avec macOS 14 ou version ultérieure : le [Mac App Store](https://apps.apple.com/app/id6829875215). Pour macOS 13 ou sans passer par le store : [the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)
- Linux, 64 bits : l’[AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage), le fichier [.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb) pour Ubuntu et Debian, ou le [PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD) pour Arch et Omarchy

Vous trouverez aussi ces liens dans votre tableau de bord. Sur un ordinateur, **Paramètres**, **Applis** affiche les trois options. **Cet ordinateur** indique celle qui correspond à votre ordinateur. Sur Mac, le lien ouvre le Mac App Store. La tâche **Tirez le meilleur de The Machine** contient **Télécharger l’app de bureau**. Elle télécharge la version pour votre ordinateur ou ouvre les étapes pour Linux ci-dessous. Cette tâche disparaît dès que l’application est connectée à votre Machine. Ces options ne s’affichent ni sur un téléphone ni dans l’application de bureau.

## Windows

Ouvrez le programme d’installation. L’application s’installe uniquement pour vous, sans droits d’administrateur, et est signée par Salesflare. Sur un ordinateur qui n’a encore jamais utilisé WebView2, quelques secondes supplémentaires sont nécessaires pour l’installer. L’application démarre juste après. Elle se met à jour automatiquement (voir la section Mises à jour ci-dessous).

## Mac

Téléchargez l’application depuis le Mac App Store, sur macOS 14 ou version ultérieure, avec une puce Apple ou Intel. Le store la maintient à jour.

Le fichier zip contient la même application, compatible avec macOS 13 ou version ultérieure. Décompressez-le, déplacez The Machine dans Applications, puis ouvrez-la depuis ce dossier. macOS vous demande une fois si vous souhaitez ouvrir une application téléchargée sur Internet : choisissez Ouvrir. L’application est signée et notariée, et se met à jour automatiquement.

## Linux

- Toutes les distributions : rendez l’AppImage exécutable avec `chmod +x`, puis lancez-la. Si un message indique que FUSE est absent, installez `fuse3`.
- Ubuntu 22.04, Debian 12 ou version ultérieure : `sudo apt install ./the-machine-desktop-amd64.deb`. WebKitGTK et gtk-layer-shell sont inclus.
- Arch et Omarchy : placez le PKGBUILD dans un dossier vide, puis exécutez `makepkg -si` depuis ce dossier. Le script télécharge cette version, vérifie qu’elle correspond à la somme de contrôle indiquée dans le fichier, puis l’installe. Sous Hyprland, comme dans Omarchy, le robot reste au-dessus des autres fenêtres sans avoir sa propre fenêtre.

L’AppImage et le fichier .deb sont signés. L’AppImage se met à jour automatiquement si elle se trouve dans un de vos dossiers, comme ~/Applications. Le fichier .deb et le paquet Arch sont gérés par apt et pacman. Le menu du robot indique « Mise à jour prête… » lorsqu’une nouvelle version est disponible. Dans les Paramètres, vous trouverez Télécharger pour le fichier .deb ou le PKGBUILD. Une AppImage extraite dans un dossier ne se met pas à jour automatiquement. Utilisez l’AppImage telle quelle.

## Mises à jour

Sous Windows, sur Mac en dehors du store et avec l’AppImage, l’application recherche une nouvelle version toutes les quelques heures et la télécharge. Elle l’installe quand cela ne gêne pas son utilisation : à la fermeture de l’application, juste après son démarrage ou dès qu’aucune de ses fenêtres n’a été ouverte pendant une demi-heure. Elle ne s’installe jamais lorsqu’une de ses fenêtres est ouverte.

Pour l’installer tout de suite, utilisez l’icône de l’application près de l’horloge ou ses Paramètres. Après une mise à jour, les Paramètres vous l’indiquent.

## Vérifier un téléchargement

Chaque fichier comporte une attestation de provenance de compilation GitHub. Elle indique que le fichier a été compilé à partir du code de The Machine par son propre workflow. Avec la [GitHub CLI](https://cli.github.com) : `gh attestation verify <file> -R Salesflare/TheMachine`.

L’AppImage et le fichier .deb pour Linux ont aussi une signature à côté d’eux, dans un fichier portant le même nom suivi de `.sig`. Elle est créée avec la clé qui sert à vérifier les mises à jour de l’application. Pour savoir comment la vérifier avec minisign, consultez le [README de l’application de bureau](https://github.com/Salesflare/TheMachine/blob/main/desktop/README.md#releases).

## Se connecter

À la première ouverture, la fenêtre vous invite à vous connecter. Pour une Machine hébergée ou une Machine sur The Machine Network, votre compte s’ouvre dans le navigateur, puis l’application y revient. Pour une Machine auto-hébergée, il faut son adresse, accessible depuis un ordinateur connecté à votre réseau Tailscale. Sur l’ordinateur où votre Machine fonctionne (Linux ou macOS), l’application se connecte automatiquement, sans Tailscale.

Un lien spécifique sur une page de votre Machine peut faire passer l’application au premier plan : `computer.themachine.desktop://open`. Ce lien ouvre uniquement l’application ou l’une de vos tâches dans celle-ci.

Si **Ouvrir dans The Machine** ou **Chat**, pour une tâche dans Todoist, Microsoft To Do ou Google Tasks, s’ouvre dans votre navigateur sur un ordinateur où vous utilisez l’application de bureau, la page vous propose **Ouvrir cette tâche dans l’application de bureau ?** Cliquez sur **Ouvrir** pour l’ouvrir dans l’application. La page du navigateur reste aussi utilisable.

Le lien **Ouvrir dans The Machine** dans le corps d’une copie TickTick fonctionne de la même façon.

Pour utiliser le tableau de bord comme une application Chrome ou Edge, consultez [Installer l’application](phone-app.md).

## Le robot

Le robot disparaît lorsque la fenêtre de l’application est au premier plan. Il revient lorsqu’une autre fenêtre passe au premier plan, ou lorsque vous réduisez ou fermez celle de l’application. Si vous avez plusieurs écrans, le robot apparaît sur celui où se trouve la fenêtre de l’application, jusqu’à ce que vous le déplaciez. Sous Hyprland, Sway et KDE, il apparaît sur l’écran principal. Pour l’activer ou le désactiver : **Paramètres** (Ctrl+virgule, ou Commande+virgule sur Mac), Afficher le robot.

Son encadré indique quand votre Machine redémarre ou ne répond pas après trois tentatives consécutives. Le message disparaît dès qu’elle répond.

## Enregistrer une réunion

Sous Linux, l’application peut enregistrer un appel sans qu’un bot s’y joigne : elle enregistre le son de votre micro et celui diffusé par votre ordinateur sur une seule piste.

Lorsqu’une réunion Zoom, Meet ou Teams inscrite à votre agenda est en cours, le robot vous propose de l’enregistrer. Sans le robot, une notification vous le propose. L’enregistrement ne démarre jamais sans que vous choisissiez Enregistrer. Les réunions dont les notes proviennent déjà de Zoom, Meet ou Teams ne sont pas proposées. L’option Enregistrer une réunion dans le menu du robot permet d’enregistrer n’importe quel appel.

Pendant l’enregistrement, le robot affiche un point rouge et la durée. Cliquez dessus pour mettre en pause ou arrêter l’enregistrement. Il s’arrête automatiquement à la fin de l’appel ou au bout de 2 h. Prévenez les participants que vous enregistrez la réunion.

Votre Machine reçoit le son par segments de 30 secondes, n’en conserve que le texte, puis crée les notes et les tâches comme pour un enregistrement depuis votre [Wear OS](wear-os.md). Sans connexion, les segments restent sur votre ordinateur, où vous seul pouvez les lire, puis sont envoyés plus tard. Un enregistrement est toujours envoyé uniquement à la Machine à laquelle vous étiez connecté au moment de l’enregistrement.

Les notifications de l’application suivent la colonne **Ordinateur** dans **Paramètres**, **Notifications** du tableau de bord. Consultez [Notifications](notifications.md).
