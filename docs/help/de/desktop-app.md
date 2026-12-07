---
title: Desktop-App
area: getting-started
summary: The Machine unter Windows, Mac und Linux: dein Dashboard in einem eigenen Fenster und ein Roboter in einer Bildschirmecke.
code: desktop/README.md, desktop/src/link.rs, dashboard/settings-desk-link.js, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, windows, mac, macos, mac app store, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
translated: f1f496364c90373d
---
Die Desktop-App öffnet dein Dashboard in einem eigenen Fenster. In einer Bildschirmecke steht ein kleiner Roboter: Klick darauf, um eine Aufgabe hinzuzufügen, Fragen zu deinen Nachrichten zu stellen oder zu sehen, was für dich ansteht. Die App ist ein Prototyp.

## Herunterladen

Jeder Link führt immer zur neuesten Version:

- Windows 10 oder 11, 64-Bit: [the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- Mac mit macOS 14 oder neuer: der [Mac App Store](https://apps.apple.com/app/id6829875215). Für macOS 13 oder ohne Store: [the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)
- Linux, 64-Bit: das [AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage), das [.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb) für Ubuntu und Debian oder das [PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD) für Arch und Omarchy

Du findest die Links auch auf deinem Dashboard. Am Computer listet **Einstellungen** unter **Apps** alle drei auf. Bei deinem Computer steht **Dieser Computer**; auf dem Mac öffnet der Link den Mac App Store. Die Aufgabe **Hol mehr aus The Machine heraus** enthält **Desktop-App herunterladen**. Damit lädst du die Version für deinen Computer herunter oder öffnest die Linux-Anleitung weiter unten. Die Aufgabe verschwindet, sobald du dich in der App bei deiner Machine angemeldet hast. Auf dem Handy und in der Desktop-App wird sie nicht angezeigt.

## Windows

Öffne das Installationsprogramm. Es wird nur für dich installiert, ohne Administratorrechte, und ist von Salesflare signiert. Wenn WebView2 auf dem Computer noch nie verwendet wurde, dauert die Einrichtung ein paar Sekunden länger. Danach startet die App sofort. Sie aktualisiert sich selbst (siehe „Updates“ weiter unten).

## Mac

Lade die App über den Mac App Store herunter. Sie läuft mit macOS 14 oder neuer auf Apple silicon oder Intel. Der Store hält sie auf dem neuesten Stand.

Die ZIP-Datei enthält dieselbe App für macOS 13 oder neuer. Entpacke sie, verschiebe The Machine in den Ordner „Programme“ und öffne sie dort. macOS fragt einmal, ob eine App aus dem Internet geöffnet werden soll. Wähle **Öffnen**. Die App ist signiert und notariell beglaubigt und aktualisiert sich selbst.

## Linux

- Beliebige Distribution: Mach das AppImage mit `chmod +x` ausführbar und starte es. Wenn die Meldung erscheint, dass FUSE fehlt, installiere `fuse3`.
- Ubuntu 22.04, Debian 12 oder neuer: `sudo apt install ./the-machine-desktop-amd64.deb`. WebKitGTK und gtk-layer-shell sind enthalten.
- Arch und Omarchy: Lege das PKGBUILD in einen leeren Ordner und führe dort `makepkg -si` aus. Der Befehl lädt die Version herunter, prüft sie anhand der Prüfsumme in der Datei und installiert sie. Unter Hyprland, wie es in Omarchy eingerichtet ist, bleibt der Roboter über anderen Fenstern, ohne ein eigenes Fenster zu haben.

Das AppImage aktualisiert sich selbst, wenn es in einem Ordner liegt, der dir gehört, zum Beispiel in ~/Applications. Das .deb und das Arch-Paket werden über apt und pacman aktualisiert. In den Einstellungen wird angezeigt, wenn eine neuere Version verfügbar ist. Dort findest du auch **Herunterladen** für das .deb oder PKGBUILD. Ein AppImage, das in einen Ordner entpackt wurde, aktualisiert sich nicht selbst. Verwende das AppImage so, wie es ist.

## Updates

Unter Windows, auf einem Mac außerhalb des Stores und als AppImage sucht die App alle paar Stunden nach einer neuen Version und lädt sie herunter. Installiert wird das Update, sobald es nichts unterbricht: wenn du die App beendest, direkt nach dem Start oder sobald eine halbe Stunde lang keines ihrer Fenster geöffnet war. Solange ein Fenster der App geöffnet ist, wird nie ein Update installiert.

Um ein Update sofort zu installieren, verwende das App-Symbol neben der Uhr oder die Einstellungen der App. Nach einem Update wird es in den Einstellungen angezeigt.

## Download überprüfen

Für jede Datei gibt es den Build-Nachweis von GitHub. Er zeigt, dass die Datei mit dem eigenen Workflow aus dem Code von The Machine erstellt wurde. Mit der [GitHub CLI](https://cli.github.com): `gh attestation verify <file> -R Salesflare/TheMachine`.

## Anmelden

Beim ersten Start öffnet sich ein Fenster zur Anmeldung. Bei einer gehosteten Machine oder einer Machine im The Machine Network öffnet sich dein Konto im Browser. Danach kehrt die App zurück. Bei einer selbst gehosteten Machine brauchst du ihre eigene Adresse, und zwar von einem Computer in deinem Tailscale-Netzwerk.

Eine Seite deiner Machine kann die App über einen eigenen Link in den Vordergrund holen: `computer.themachine.desktop://open`. Der Link öffnet nur die App oder eine deiner Aufgaben darin.

Wenn **In The Machine öffnen** oder **Chat** bei einer Aufgabe in Todoist, Microsoft To Do oder Google Tasks den Browser öffnet und du auf dem Computer die Desktop-App verwendest, fragt die Seite **Diese Aufgabe in der Desktop-App öffnen?** Mit **Öffnen** wird die Aufgabe dort geöffnet. Die Seite im Browser funktioniert weiterhin.

Wenn du das Dashboard stattdessen als Chrome- oder Edge-App verwenden möchtest, lies den Artikel [App installieren](phone-app.md).

## Der Roboter

Der Roboter verschwindet, solange das Fenster der App im Vordergrund ist. Er erscheint wieder, sobald ein anderes Fenster im Vordergrund ist oder du das Fenster minimierst oder schließt. Wenn du mehrere Monitore hast, bleibt er auf dem Monitor, auf dem sich das Fenster der App befindet, bis du ihn woandershin ziehst. Unter Hyprland, Sway und KDE bleibt er auf dem Hauptmonitor. So schaltest du ihn ein oder aus: Öffne die Einstellungen (Ctrl+comma oder auf dem Mac Command-comma) und wähle **Roboter anzeigen**.

Die Benachrichtigungen der App richten sich nach der Spalte **Desktop** unter **Einstellungen** > **Benachrichtigungen** auf dem Dashboard. Weitere Infos findest du unter [Benachrichtigungen](notifications.md).
