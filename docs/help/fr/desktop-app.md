---
title: L’application de bureau
area: getting-started
summary: The Machine sur Windows, Mac et Linux : votre tableau de bord dans sa propre fenêtre et un robot dans un coin de l’écran.
code: desktop/README.md, desktop/src/record.rs, desktop/src/link.rs, dashboard/settings-desk-link.js, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, record meeting, meeting notes, zoom, meet, teams, windows, mac, macos, mac app store, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
translated: 6489e4a1534c66fc
---
L’application de bureau ouvre votre tableau de bord dans sa propre fenêtre. Un petit robot apparaît dans un coin de l’écran : cliquez dessus pour ajouter une tâche, poser une question sur vos messages ou voir ce qui vous attend. C’est un prototype.

## Télécharger l’application

Chaque lien mène toujours à la dernière version :

- Windows 10 ou 11, 64 bits : [the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- Mac avec macOS 14 ou version ultérieure : le [Mac App Store](https://apps.apple.com/app/id6829875215). Pour macOS 13, ou sans passer par la boutique : [the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)
- Linux, 64 bits : l’[AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage), le fichier [.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb) pour Ubuntu et Debian, ou le [PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD) pour Arch et Omarchy

Vous les trouverez aussi dans votre tableau de bord. Sur un ordinateur, **Paramètres** > **Applis** répertorie les trois applications. Sur le vôtre, **Cet ordinateur** est indiqué ; sur Mac, le lien ouvre le Mac App Store. La tâche **Tirez le meilleur de The Machine** propose **Télécharger l’app de bureau** : le lien télécharge la version pour votre ordinateur ou ouvre les instructions pour Linux. La tâche disparaît dès que l’application est connectée à votre Machine. Ces liens ne s’affichent ni sur téléphone ni dans l’application de bureau.

## Windows

Ouvrez le programme d’installation. Il s’installe uniquement pour votre compte, sans droits d’administrateur, et est signé par Salesflare. Sur un ordinateur qui n’a encore jamais utilisé WebView2, quelques secondes supplémentaires sont nécessaires pour le préparer. L’application démarre aussitôt après. Elle se met à jour automatiquement (voir la section Mises à jour ci-dessous).

## Mac

Téléchargez l’application depuis le Mac App Store. Elle fonctionne avec macOS 14 ou version ultérieure, sur Apple silicon ou Intel. La boutique la tient à jour.

Le fichier zip contient la même application pour macOS 13 ou version ultérieure. Décompressez-le, déplacez The Machine dans Applications et ouvrez-la depuis ce dossier. macOS vous demande une fois si vous voulez ouvrir une application téléchargée sur Internet : choisissez Ouvrir. L’application est signée et notariée, et se met à jour automatiquement.

## Linux

- Toutes les distributions : rendez l’AppImage exécutable avec `chmod +x`, puis lancez-la. Si un message indique que FUSE est manquant, installez `fuse3`.
- Ubuntu 22.04, Debian 12 ou version ultérieure : `sudo apt install ./the-machine-desktop-amd64.deb`. WebKitGTK et gtk-layer-shell sont inclus.
- Arch et Omarchy : placez le PKGBUILD dans un dossier vide et exécutez `makepkg -si` depuis ce dossier. Le fichier télécharge la version correspondante, vérifie qu’elle correspond à la somme de contrôle qu’il contient, puis l’installe. Sous Hyprland, comme dans Omarchy, le robot reste au-dessus des autres fenêtres sans avoir sa propre fenêtre.

L’AppImage et le fichier .deb sont signés. L’AppImage se met à jour automatiquement si elle se trouve dans un de vos dossiers, comme ~/Applications. Le fichier .deb et le paquet Arch restent gérés par apt et pacman : le menu du robot indique **Mise à jour disponible…** lorsqu’une nouvelle version sort. Dans **Paramètres**, **Télécharger** est proposé pour le fichier .deb ou le PKGBUILD. Une AppImage décompressée dans un dossier ne se met pas à jour automatiquement : utilisez l’AppImage telle quelle.

## Mises à jour

Sous Windows, sur Mac en dehors de la boutique et avec une AppImage, l’application recherche une nouvelle version toutes les quelques heures et la télécharge. Elle l’installe dès que cela ne risque pas d’interrompre votre travail : quand vous quittez l’application, juste après son démarrage ou lorsqu’aucune de ses fenêtres n’a été ouverte depuis une demi-heure. Elle ne s’installe jamais tant qu’une de ses fenêtres est ouverte.

Pour l’installer tout de suite, utilisez l’icône de l’application près de l’horloge ou ses **Paramètres**. Une fois la mise à jour installée, ses **Paramètres** vous l’indiquent.

## Vérifier un téléchargement

Chaque fichier inclut les informations de provenance de build GitHub, qui montrent qu’il a été créé à partir du code de The Machine par son propre workflow. Avec [GitHub CLI](https://cli.github.com) : `gh attestation verify <file> -R Salesflare/TheMachine`.

L’AppImage et le fichier .deb pour Linux ont aussi une signature à côté d’eux (le même nom de fichier suivi de `.sig`), créée avec la clé utilisée pour vérifier les mises à jour de l’application. Pour savoir comment la vérifier avec minisign, consultez le [README de l’application de bureau](https://github.com/Salesflare/TheMachine/blob/main/desktop/README.md#releases).

## Se connecter

La première fois, la fenêtre de l’application vous invite à vous connecter. Pour une Machine hébergée ou une Machine sur The Machine Network, elle ouvre votre compte dans votre navigateur, puis revient dans l’application. Pour une Machine auto-hébergée, saisissez son adresse depuis un ordinateur connecté à votre réseau Tailscale. Sur l’ordinateur qui héberge votre Machine (Linux ou macOS), l’application vous connecte automatiquement, sans Tailscale.

Une page de votre Machine peut afficher l’application au premier plan grâce à son lien dédié, `computer.themachine.desktop://open`. Ce lien ouvre uniquement l’application ou l’une de vos tâches dans celle-ci.

Sur un ordinateur où vous utilisez l’application de bureau, si **Ouvrir dans The Machine** ou **Chat** pour une tâche dans Todoist, Microsoft To Do ou Google Tasks s’ouvre dans votre navigateur, la page vous demande : **Ouvrir cette tâche dans l’application de bureau ?** **Ouvrir** l’affiche dans l’application. La page du navigateur reste aussi utilisable.

Le lien **Ouvrir dans The Machine** dans le corps d’une copie de TickTick fonctionne de la même façon.

Pour utiliser le tableau de bord comme une application Chrome ou Edge, consultez [Installer l’application](phone-app.md).

## Le robot

Le robot disparaît lorsque la fenêtre de l’application est au premier plan. Il revient lorsqu’une autre fenêtre passe au premier plan, ou quand vous réduisez ou fermez la fenêtre. Si vous utilisez plusieurs écrans, il apparaît sur celui où se trouve la fenêtre de l’application, jusqu’à ce que vous le déplaciez ailleurs. Sous Hyprland, Sway et KDE, il apparaît sur l’écran principal. Pour l’activer ou le désactiver : **Paramètres** (Ctrl+virgule, ou Commande+virgule sur Mac), **Afficher le robot**.

Son encadré indique que votre Machine redémarre ou ne répond pas après trois tentatives consécutives. Le message disparaît dès qu’elle répond.

## Enregistrer une réunion

L’application peut enregistrer un appel sans qu’un bot s’y joigne : le son de votre microphone et celui diffusé par votre ordinateur, sur une seule piste. Cette fonction est disponible sous Linux, ainsi que sur Windows (64 bits) et Mac lorsque votre Machine l’a activée.

Pour enregistrer un appel, faites un clic droit sur le robot (ou ouvrez son encadré et cliquez sur les trois points), puis choisissez **Enregistrer une réunion**. Sous Windows, l’icône de l’application près de l’horloge propose aussi cette option. Sur Mac, elle se trouve dans le menu de la barre des menus.

Lorsqu’une réunion Zoom, Meet ou Teams de votre agenda est en cours, le robot vous propose de l’enregistrer. Sans le robot, une notification s’affiche. L’enregistrement ne démarre jamais avant que vous choisissiez **Enregistrer**. Les réunions dont les notes proviennent déjà de Zoom, Meet ou Teams ne sont pas proposées. Une réunion Zoom organisée par quelqu’un d’autre l’est, car Zoom ne fournit que les notes des réunions que vous organisez.

Pendant l’enregistrement, le robot affiche un point rouge et la durée. Cliquez dessus pour mettre l’enregistrement en pause ou l’arrêter. Il s’arrête automatiquement à la fin de l’appel ou au bout de 2 heures. Prévenez les personnes présentes que vous enregistrez la réunion.

Votre Machine reçoit le son par clips de 30 secondes, n’en conserve que le texte et crée les notes et les tâches comme pour un enregistrement depuis votre [montre](wear-os.md). Sans connexion, les clips restent sur votre ordinateur, où vous seul pouvez les lire, puis sont envoyés dès que la connexion est rétablie. Un enregistrement est toujours envoyé uniquement à la Machine à laquelle vous étiez connecté au moment de le faire.

Les notifications de l’application suivent la colonne **Ordinateur** dans **Paramètres** > **Notifications** du tableau de bord. Consultez [Notifications](notifications.md).
