---
title: Die Desktop-App
area: getting-started
summary: The Machine unter Windows, Mac und Linux: dein Dashboard in einem eigenen Fenster und ein Roboter in einer Bildschirmecke.
code: desktop/README.md, desktop/src/link.rs, dashboard/settings-desk-link.js, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, windows, mac, macos, mac app store, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
translated: b24609fdf1aca889
---
Die Desktop-App öffnet dein Dashboard in einem eigenen Fenster. In einer Bildschirmecke steht ein kleiner Roboter: Klick darauf, um eine Aufgabe hinzuzufügen, Fragen zu deinen Nachrichten zu stellen oder zu sehen, was für dich ansteht. Die App ist ein Prototyp.

## Herunterladen

Jeder Link führt immer zur neuesten Version:

- Windows 10 oder 11, 64-Bit: [the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- Mac mit macOS 14 oder neuer: im [Mac App Store](https://apps.apple.com/app/id6829875215). Für macOS 13 oder ohne Store: [the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)
- Linux, 64-Bit: das [AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage), das [.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb) für Ubuntu und Debian oder das [PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD) für Arch und Omarchy

Du findest die Apps auch in deinem Dashboard. Am Computer listet **Einstellungen** unter **Apps** alle drei auf. Auf deinem Computer ist **Dieser Computer** angegeben. Auf dem Mac führt der Link zum Mac App Store. Die Aufgabe **Hol mehr aus The Machine heraus** enthält **Desktop-App herunterladen**. Damit lädst du die App für deinen Computer herunter oder öffnest die Linux-Anleitung weiter unten. Die Aufgabe verschwindet, sobald du dich in der App bei deiner Machine angemeldet hast. Auf dem Handy und in der Desktop-App wird sie nicht angezeigt.

## Windows

Öffne das Installationsprogramm. Es wird nur für dich installiert, ohne Administratorrechte, und ist von Salesflare signiert. Auf einem Computer, auf dem WebView2 bisher noch nicht verwendet wurde, dauert die Einrichtung ein paar Sekunden länger. Danach startet die App sofort. Die App aktualisiert sich selbst (siehe „Updates“ weiter unten).

## Mac

Lade die App im Mac App Store herunter. Sie läuft mit macOS 14 oder neuer auf Apple silicon und Intel. Der Store hält sie auf dem neuesten Stand.

Die ZIP-Datei enthält dieselbe App für macOS 13 oder neuer. Entpacke sie, verschiebe The Machine in den Ordner „Applications“ und öffne sie von dort. macOS fragt einmal, ob eine App aus dem Internet geöffnet werden darf. Wähle „Öffnen“. Die App ist signiert und notariell beglaubigt und aktualisiert sich selbst.

## Linux

- Alle Distributionen: Mache das AppImage mit `chmod +x` ausführbar und starte es. Wenn die Meldung erscheint, dass FUSE fehlt, installiere `fuse3`.
- Ubuntu 22.04, Debian 12 oder neuer: `sudo apt install ./the-machine-desktop-amd64.deb`. WebKitGTK und gtk-layer-shell sind enthalten.
- Arch und Omarchy: Lege das PKGBUILD in einen leeren Ordner und führe dort `makepkg -si` aus. Der Befehl lädt die Version herunter, prüft sie anhand der Prüfsumme in der Datei und installiert sie. Unter Hyprland bleibt der Roboter, wie bei Omarchy eingerichtet, über anderen Fenstern, ohne ein eigenes Fenster zu haben.

Das AppImage aktualisiert sich selbst, wenn es sich in einem deiner Ordner befindet, zum Beispiel ~/Applications. Das .deb und das Arch-Paket bleiben bei apt und pacman. In **Einstellungen** erfährst du, wenn eine neue Version verfügbar ist. Dort findest du auch **Herunterladen** für dein .deb oder PKGBUILD. Ein in einen Ordner entpacktes AppImage aktualisiert sich nicht selbst. Verwende das AppImage direkt.

## Updates

Unter Windows, auf einem Mac außerhalb des Stores und als AppImage sucht die App alle paar Stunden nach einer neuen Version und lädt sie herunter. Installiert wird das Update, sobald es niemanden unterbricht: wenn du die App beendest, direkt nach dem Start oder sobald eine halbe Stunde lang keines ihrer Fenster geöffnet war. Solange ein Fenster der App geöffnet ist, wird nie ein Update installiert.

Um ein Update sofort zu installieren, verwende das App-Symbol neben der Uhr oder die Einstellungen der App. Nach einem Update wird es in den Einstellungen angezeigt.

## Download überprüfen

Jede Datei enthält den Build-Nachweis von GitHub. Er zeigt, dass die Datei mit dem eigenen Workflow aus dem Code von The Machine erstellt wurde. Mit der [GitHub CLI](https://cli.github.com): `gh attestation verify <file> -R Salesflare/TheMachine`.

## Anmelden

Beim ersten Start öffnet sich das Anmeldefenster. Bei einer gehosteten Machine oder einer Machine im The Machine Network öffnet sich dein Konto im Browser. Danach kehrst du zur App zurück. Bei einer selbst gehosteten Machine brauchst du ihre Adresse. Du findest sie auf einem Computer in deinem Tailscale-Netzwerk.

Eine Seite deiner Machine kann die App über einen eigenen Link in den Vordergrund holen: `computer.themachine.desktop://open`. Der Link öffnet nur die App oder eine deiner Aufgaben darin.

Wenn **In The Machine öffnen** oder **Chat** bei einer Aufgabe in Todoist, Microsoft To Do oder Google Tasks den Browser öffnet und du den Computer mit der Desktop-App verwendest, fragt die Seite **Diese Aufgabe in der Desktop-App öffnen?** Mit **Öffnen** wird die Aufgabe dort geöffnet. Die Seite im Browser funktioniert weiterhin.

Wenn du das Dashboard lieber als Chrome- oder Edge-App nutzen möchtest, lies [App installieren](phone-app.md).

## Der Roboter

Der Roboter verschwindet, solange das Fenster der App im Vordergrund ist. Er erscheint wieder, wenn ein anderes Fenster im Vordergrund ist oder du das App-Fenster minimierst oder schließt. Bei mehreren Monitoren steht er auf dem Monitor, auf dem sich das App-Fenster befindet, bis du ihn an eine andere Stelle ziehst. Unter Hyprland, Sway und KDE steht er auf dem Hauptmonitor. So kannst du ihn ein- oder ausblenden: Öffne die **Einstellungen** mit Ctrl+Komma oder auf dem Mac mit Command-Komma und wähle **Roboter anzeigen**.

In seinem Feld steht, wenn deine Machine neu gestartet wird oder dreimal hintereinander nicht antwortet. Sobald sie antwortet, verschwindet die Meldung.

Die Benachrichtigungen der App richten sich nach der Spalte **Desktop** unter **Einstellungen** > **Benachrichtigungen** im Dashboard. Weitere Informationen findest du unter [Benachrichtigungen](notifications.md).
