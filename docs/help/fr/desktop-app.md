---
title: L’application de bureau
area: getting-started
summary: The Machine sur Windows, Mac et Linux : votre tableau de bord dans sa propre fenêtre et un robot dans un coin de l’écran.
code: desktop/README.md, desktop/src/record.rs, desktop/src/link.rs, dashboard/settings-desk-link.js, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, record meeting, meeting notes, zoom, meet, teams, windows, mac, macos, mac app store, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
translated: f4bcddceb220a592
---
L’application de bureau ouvre votre tableau de bord dans sa propre fenêtre. Un petit robot se tient dans un coin de l’écran : cliquez dessus pour ajouter une tâche, poser une question sur vos messages ou voir ce qui vous est destiné. C’est un prototype.

## Télécharger l’application

Chaque lien donne toujours accès à la dernière version :

- Windows 10 ou 11, 64 bits : [the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- Mac avec macOS 14 ou version ultérieure : [Mac App Store](https://apps.apple.com/app/id6829875215). Pour macOS 13 ou si vous n’utilisez pas le store : [the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)
- Linux, 64 bits : [AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage), le fichier [.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb) pour Ubuntu et Debian, ou le [PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD) pour Arch et Omarchy

Vous les trouverez aussi dans votre tableau de bord. Sur un ordinateur, **Paramètres**, **Applis** affiche les trois versions et indique **Cet ordinateur** pour celle qui correspond à votre appareil. Sur Mac, le lien ouvre le Mac App Store. La tâche **Tirez le meilleur de The Machine** contient **Télécharger l’app de bureau**. Ce lien télécharge la version pour votre ordinateur ou ouvre les instructions Linux ci-dessous. Il disparaît dès que l’application est connectée à votre Machine. Ces liens ne s’affichent ni sur un téléphone ni dans l’application de bureau.

## Windows

Ouvrez le programme d’installation. Il s’installe uniquement pour vous, sans droits d’administrateur, et est signé par Salesflare. Sur un ordinateur qui n’a jamais utilisé WebView2, sa préparation prend quelques secondes de plus. L’application démarre juste après. Elle se met à jour automatiquement (voir la section Mises à jour ci-dessous).

## Mac

Téléchargez l’application depuis le Mac App Store. Elle nécessite macOS 14 ou une version ultérieure et fonctionne avec les processeurs Apple silicon et Intel. Le store la maintient à jour.

Le fichier zip contient la même application pour macOS 13 ou une version ultérieure. Décompressez-le, déplacez The Machine dans Applications, puis ouvrez-la depuis ce dossier. macOS vous demande une fois si vous souhaitez ouvrir une application téléchargée sur Internet : choisissez **Ouvrir**. L’application est signée et notariée, et se met à jour automatiquement.

## Linux

- Toutes les distributions : rendez l’AppImage exécutable avec `chmod +x`, puis lancez-la. Si un message indique que FUSE est manquant, installez `fuse3`.
- Ubuntu 22.04, Debian 12 ou version ultérieure : `sudo apt install ./the-machine-desktop-amd64.deb`. WebKitGTK et gtk-layer-shell sont inclus.
- Arch et Omarchy : placez le PKGBUILD dans un dossier vide et exécutez `makepkg -si` depuis ce dossier. Le script télécharge la version, vérifie qu’elle correspond à la somme de contrôle indiquée dans le fichier, puis l’installe. Sous Hyprland, comme dans Omarchy, le robot reste au premier plan sans avoir sa propre fenêtre.

L’AppImage et le fichier .deb sont signés. L’AppImage se met à jour automatiquement si elle se trouve dans un de vos dossiers, comme ~/Applications. Le fichier .deb et le paquet Arch sont gérés par apt et pacman. Le menu du robot affiche **Mise à jour prête…** lorsqu’une nouvelle version est disponible. Dans Paramètres, vous trouverez aussi **Télécharger** pour le fichier .deb ou le PKGBUILD. Une AppImage décompressée dans un dossier ne se met pas à jour automatiquement. Utilisez l’AppImage telle quelle.

## Mises à jour

Sous Windows, sur Mac en dehors du store et avec l’AppImage, l’application vérifie toutes les quelques heures si une nouvelle version est disponible, puis la télécharge. Elle l’installe dès que cela n’interrompt rien : quand vous quittez l’application, juste après son démarrage ou après que toutes ses fenêtres sont restées fermées pendant une demi-heure. Elle ne l’installe jamais lorsqu’une de ses fenêtres est ouverte ou qu’elle enregistre une réunion. Dans ce cas, la mise à jour attend la fin de l’enregistrement.

Pour l’installer tout de suite, utilisez l’icône de l’application près de l’horloge ou ouvrez ses paramètres. Un message vous indique quand la mise à jour est terminée.

## Vérifier un téléchargement

Chaque fichier contient les informations de provenance de la compilation GitHub, qui indiquent qu’il a été compilé à partir du code de The Machine par son propre workflow. Avec l’[interface en ligne de commande GitHub](https://cli.github.com) : `gh attestation verify <file> -R Salesflare/TheMachine`.

L’AppImage et le fichier .deb pour Linux ont aussi une signature, disponible à côté du fichier sous le même nom suivi de `.sig`. Elle utilise la clé qui sert à vérifier les mises à jour de l’application. Pour savoir comment la vérifier avec minisign, consultez le [README de l’application de bureau](https://github.com/Salesflare/TheMachine/blob/main/desktop/README.md#releases).

## Se connecter

Lors de la première ouverture, une fenêtre vous invite à vous connecter. Pour une Machine hébergée ou une Machine sur The Machine Network, l’application ouvre votre compte dans le navigateur, puis revient dans l’application. Pour une Machine auto-hébergée, saisissez son adresse, accessible depuis un ordinateur connecté à votre réseau Tailscale. Sur l’ordinateur qui héberge votre Machine (Linux ou macOS), l’application se connecte automatiquement, sans Tailscale.

Une page de votre Machine peut faire passer l’application au premier plan grâce à son propre lien, `computer.themachine.desktop://open`. Ce lien ouvre uniquement l’application, l’une de vos tâches ou une connexion que vous étiez en train de configurer.

Si vous ouvrez **Open in The Machine** ou **Chat** sur une tâche dans Todoist, Microsoft To Do ou Google Tasks depuis votre navigateur, sur un ordinateur où l’application de bureau est installée, la page vous demande **Ouvrir cette tâche dans l’application de bureau ?**. Cliquez sur **Ouvrir** pour l’ouvrir dans l’application. La page du navigateur reste aussi accessible.

Le lien **Open in The Machine** dans le corps d’une copie de TickTick fonctionne de la même manière.

Pour utiliser le tableau de bord comme une application dans Chrome ou Edge, consultez [Installer l’application](phone-app.md).

## Le robot

Le robot disparaît lorsque la fenêtre de l’application est au premier plan. Il réapparaît lorsqu’une autre fenêtre passe au premier plan, ou lorsque vous réduisez ou fermez celle de l’application. Si vous utilisez plusieurs écrans, il se place sur celui où se trouve la fenêtre de l’application, jusqu’à ce que vous le déplaciez ailleurs. Sous Hyprland, Sway et KDE, il se place sur l’écran principal. Pour l’activer ou le désactiver : Paramètres (Ctrl+, ou Commande+virgule sur Mac), **Afficher le robot**.

Son encadré vous indique quand votre Machine redémarre ou ne répond pas après trois tentatives consécutives. Le message disparaît dès qu’elle répond.

Quand le travail que vous avez demandé est prêt, le robot peut lever la main au lieu d’afficher une notification. Cette fonctionnalité est en test : consultez [Notifications](notifications.md#the-robot-raises-its-hand).

## Capture d’écran pour créer une tâche

Dans le menu de l’application, choisissez **Capture d’écran dans The Machine** : cliquez sur l’icône près de l’horloge sous Windows, ou dans la barre des menus sur Mac. Sur tous les systèmes, l’option se trouve aussi dans le menu du robot (clic droit sur le robot). Choisissez une zone ou une fenêtre. **Nouvelle tâche** s’ouvre avec l’image. Appuyez sur Échap pour annuler la capture. Rien n’est ajouté tant que vous ne l’ajoutez pas.

Vous pouvez aussi appuyer sur Ctrl+Maj+9 (Commande-Maj-9 sur Mac) dans n’importe quelle application. Vous pouvez désactiver ces raccourcis dans les paramètres. Sous Linux avec Wayland, ils sont désactivés par défaut : activez-les dans les paramètres, puis votre environnement de bureau vous demandera l’autorisation. Si une autre application utilise les mêmes raccourcis, ils restent attribués à cette application.

Sur Mac, macOS vous demande une fois l’autorisation d’enregistrer l’écran pour The Machine. Si vous avez refusé, autorisez l’enregistrement dans Réglages Système, Confidentialité et sécurité, Enregistrement de l’écran et de l’audio système. Avec l’app du Mac App Store, vous choisissez une fenêtre ou un écran, sans demande de macOS. Sous Windows, aucune demande ne s’affiche. Sous Linux, votre environnement de bureau peut vous demander une autorisation. Certains environnements ne permettent pas de faire une capture : l’option n’apparaît alors pas dans le menu.

## Enregistrer une réunion

L’application peut enregistrer un appel sans qu’un bot s’y joigne : elle enregistre le son de votre micro et celui de votre ordinateur sur une seule piste. Cette fonctionnalité est disponible sous Linux, ainsi que sous Windows (64 bits) et sur Mac si elle est activée sur votre Machine.

Pour enregistrer un appel, faites un clic droit sur le robot (ou ouvrez son encadré et cliquez sur les trois points), puis choisissez **Enregistrer une réunion**. Sous Windows, l’icône de l’application près de l’horloge propose aussi **Enregistrer une réunion**. Sur Mac, vous trouverez cette option dans le menu de son icône.

Lorsqu’une réunion Zoom, Meet ou Teams inscrite dans votre agenda est en cours, le robot vous demande si vous souhaitez l’enregistrer. Sans le robot, une notification vous le demande. L’enregistrement ne commence jamais avant que vous choisissiez **Enregistrer**. Les réunions dont les notes sont déjà fournies par Zoom, Meet ou Teams ne sont pas proposées. En revanche, une réunion Zoom organisée par quelqu’un d’autre vous est proposée, car Zoom ne fournit les notes que pour vos propres réunions.

Pendant l’enregistrement, le robot affiche un point rouge et la durée. Cliquez dessus pour mettre l’enregistrement en pause ou l’arrêter. Il s’arrête automatiquement à la fin de l’appel ou après 2 h. Prévenez les participants que vous enregistrez la réunion.

Votre Machine reçoit le son par extraits de 30 secondes, n’en conserve que le texte et crée les notes et les tâches, comme pour un enregistrement depuis votre [montre](wear-os.md). Sans connexion, les extraits restent sur votre ordinateur, où vous seul pouvez les lire, puis sont envoyés plus tard. Un enregistrement n’est envoyé qu’à la Machine à laquelle vous étiez connecté au moment de le créer.

Les notifications de l’application suivent la colonne **Ordinateur** dans **Paramètres**, **Notifications** du tableau de bord. Consultez [Notifications](notifications.md).
