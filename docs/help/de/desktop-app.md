---
title: Die Desktop-App
area: getting-started
summary: The Machine unter Windows, Mac und Linux: dein Dashboard in einem eigenen Fenster und ein Roboter in einer Bildschirmecke.
code: desktop/README.md, desktop/src/link.rs, dashboard/settings-desk-link.js, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, windows, mac, macos, mac app store, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
translated: 88200cbbe83d3b7e
---
Die Desktop-App öffnet dein Dashboard in einem eigenen Fenster. In einer Bildschirmecke steht ein kleiner Roboter: Klick darauf, um eine Aufgabe hinzuzufügen, nach deinen Nachrichten zu fragen oder zu sehen, was für dich ansteht. Die App ist ein Prototyp.

## Herunterladen

Jeder Link führt immer zur neuesten Version:

- Windows 10 oder 11, 64 Bit: [the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- Mac mit macOS 14 oder neuer: der [Mac App Store](https://apps.apple.com/app/id6829875215). Für macOS 13 oder ohne Store: [the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)
- Linux, 64 Bit: das [AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage), das [.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb) für Ubuntu und Debian oder das [PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD) für Arch und Omarchy

Du findest die Apps auch auf deinem Dashboard. Am Computer findest du unter **Einstellungen** > **Apps** alle drei. Bei deiner App steht **Dieser Computer**. Auf dem Mac öffnet sich darüber der Mac App Store. Die Aufgabe **Hol mehr aus The Machine heraus** enthält die Option **Desktop-App herunterladen**. Damit lädst du die passende App für deinen Computer herunter oder öffnest die Linux-Anleitung weiter unten. Die Aufgabe verschwindet, sobald du dich in der App bei deiner Machine angemeldet hast. Auf dem Handy und in der Desktop-App wird sie nicht angezeigt.

## Windows

Öffne das Installationsprogramm. Es wird nur für dich installiert, ohne Administratorrechte, und ist von Salesflare signiert. Auf einem Computer, auf dem WebView2 noch nie verwendet wurde, dauert die Installation ein paar Sekunden länger. Danach startet die App sofort. Die App aktualisiert sich selbst. In den Einstellungen steht, wenn eine neue Version bereit ist.

## Mac

Lade die App über den Mac App Store herunter. Sie läuft unter macOS 14 oder neuer auf Apple silicon und Intel. Der Store hält sie auf dem neuesten Stand.

Die ZIP-Datei enthält dieselbe App für macOS 13 oder neuer. Entpacke sie, verschiebe The Machine in den Programme-Ordner und öffne sie von dort. macOS fragt einmal nach, ob eine App aus dem Internet geöffnet werden soll. Wähle „Öffnen“. Die App ist signiert und notarisiert und aktualisiert sich selbst.

## Linux

- Jede Distribution: Mache das AppImage mit `chmod +x` ausführbar und starte es. Wenn eine Meldung besagt, dass FUSE fehlt, installiere `fuse3`.
- Ubuntu 22.04, Debian 12 oder neuer: `sudo apt install ./the-machine-desktop-amd64.deb`. WebKitGTK und gtk-layer-shell sind darin enthalten.
- Arch und Omarchy: Lege das PKGBUILD in einen leeren Ordner und führe dort `makepkg -si` aus. Der Befehl lädt diese Version herunter, prüft sie anhand der Prüfsumme in der Datei und installiert sie. Unter Hyprland, wie es bei Omarchy eingerichtet ist, bleibt der Roboter vor anderen Fenstern, ohne ein eigenes Fenster zu haben.

Das AppImage aktualisiert sich selbst, wenn es sich in einem deiner Ordner befindet, zum Beispiel ~/Applications. In den Einstellungen steht, wenn eine neue Version bereit ist. Das .deb und das Arch-Paket bleiben bei apt und pacman. In den Einstellungen steht, wenn eine neuere Version verfügbar ist, mit der Option „Herunterladen“ für das .deb oder PKGBUILD. Ein in einen Ordner entpacktes AppImage aktualisiert sich nicht selbst. Verwende das AppImage wie vorliegend.

## Download überprüfen

Für jede Datei gibt es GitHubs Build-Provenienz. Sie zeigt, dass sie mit The Machines Code und dem eigenen Workflow erstellt wurde. Mit der [GitHub CLI](https://cli.github.com): `gh attestation verify <file> -R Salesflare/TheMachine`.

## Anmelden

Beim ersten Start öffnet sich das Anmeldefenster. Bei einer gehosteten Machine oder einer im The Machine Network wird dein Konto im Browser geöffnet und du kehrst anschließend zur App zurück. Bei einer selbst gehosteten Machine musst du ihre Adresse eingeben. Du findest sie auf einem Computer in deinem Tailscale-Netzwerk.

Eine Seite deiner Machine kann die App über einen eigenen Link in den Vordergrund holen: `computer.themachine.desktop://open`. Der Link öffnet nur die App oder eine deiner Aufgaben darin.

Wenn **In The Machine öffnen** oder **Chat** bei einer Aufgabe in Todoist, Microsoft To Do oder Google Tasks im Browser geöffnet wird und du die Desktop-App auf diesem Computer verwendest, fragt die Seite: **Diese Aufgabe in der Desktop-App öffnen?** Mit **Öffnen** wird die Aufgabe dort geöffnet. Die Seite im Browser funktioniert weiterhin.

Wenn du dein Dashboard stattdessen als Chrome- oder Edge-App verwenden möchtest, lies [App installieren](phone-app.md).

## Der Roboter

Der Roboter verschwindet, solange das Fenster der App im Vordergrund ist. Er erscheint wieder, wenn ein anderes Fenster im Vordergrund ist oder du das Fenster minimierst oder schließt. Bei mehreren Bildschirmen steht er auf dem Bildschirm, auf dem sich das App-Fenster befindet, bis du ihn an eine andere Stelle ziehst. Unter Hyprland, Sway und KDE steht er auf dem Hauptbildschirm. So schaltest du ihn ein oder aus: **Einstellungen** (Strg+Komma oder auf dem Mac Befehlstaste+Komma), **Roboter anzeigen**.

Die Benachrichtigungen der App richten sich nach der Spalte **Desktop** unter **Einstellungen** > **Benachrichtigungen** auf dem Dashboard. Weitere Informationen findest du unter [Benachrichtigungen](notifications.md).
