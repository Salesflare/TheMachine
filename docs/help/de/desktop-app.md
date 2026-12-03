---
title: Die Desktop-App
area: getting-started
summary: The Machine unter Windows, Mac und Linux: dein Dashboard in einem eigenen Fenster und ein Roboter in einer Bildschirmecke.
code: desktop/README.md, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, windows, mac, macos, mac app store, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
translated: 243c118765b25640
---
Die Desktop-App öffnet dein Dashboard in einem eigenen Fenster. In einer Bildschirmecke steht ein kleiner Roboter. Klick darauf, um eine Aufgabe hinzuzufügen, nach deinen Nachrichten zu fragen oder zu sehen, was für dich ansteht. Die App ist ein Prototyp.

## Herunterladen

Unter jedem Link findest du immer die neueste Version:

- Windows 10 oder 11, 64-Bit: [the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- Mac mit macOS 14 oder neuer: im [Mac App Store](https://apps.apple.com/app/id6829875215). Für macOS 13 oder ohne Store: [the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)
- Linux, 64-Bit: das [AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage), das [.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb) für Ubuntu und Debian oder das [PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD) für Arch und Omarchy

Du findest die Downloads auch in deinem Dashboard. Am Computer findest du unter **Einstellungen** und **Apps** alle drei. Bei deiner installierten App steht **Dieser Computer**; auf dem Mac öffnet sich damit der Mac App Store. In der Aufgabe **Hol mehr aus The Machine heraus** findest du **Desktop-App herunterladen**. Damit lädst du die passende Version für deinen Computer herunter oder öffnest die Linux-Anleitung weiter unten. Die Aufgabe verschwindet, sobald die App bei deiner Machine angemeldet ist. Auf dem Handy oder in der Desktop-App werden die Downloads nicht angezeigt.

## Windows

Öffne das Installationsprogramm. Es wird nur für dich installiert, ohne Administratorrechte, und ist von Salesflare signiert. Auf einem Computer, auf dem WebView2 noch nie verwendet wurde, dauert die Einrichtung ein paar Sekunden länger. Danach startet die App sofort. Die App aktualisiert sich selbst. In den Einstellungen siehst du, wann eine neue Version bereit ist.

## Mac

Lade die App im Mac App Store herunter. Sie läuft ab macOS 14 mit Apple Silicon oder Intel. Der Store hält sie auf dem neuesten Stand.

Die ZIP-Datei enthält dieselbe App für macOS 13 oder neuer. Entpacke sie, verschiebe The Machine in den Ordner „Programme“ und öffne sie dort. macOS fragt einmal, ob eine App aus dem Internet geöffnet werden darf. Wähle „Öffnen“. Die App ist signiert und notariell beglaubigt und aktualisiert sich selbst.

## Linux

- Beliebige Distribution: Mache das AppImage mit `chmod +x` ausführbar und starte es. Wenn eine Meldung erscheint, dass FUSE fehlt, installiere `fuse3`.
- Ubuntu 22.04, Debian 12 oder neuer: `sudo apt install ./the-machine-desktop-amd64.deb`. WebKitGTK und gtk-layer-shell sind darin enthalten.
- Arch und Omarchy: Lege das PKGBUILD in einen leeren Ordner und führe dort `makepkg -si` aus. Der Befehl lädt die Version herunter, prüft sie anhand der Prüfsumme in der Datei und installiert sie. Unter Hyprland, wie bei Omarchy eingerichtet, bleibt der Roboter über anderen Fenstern, ohne ein eigenes Fenster zu haben.

Das AppImage aktualisiert sich selbst, wenn es sich in einem deiner Ordner befindet, zum Beispiel ~/Applications. In den Einstellungen siehst du, wann eine neue Version bereit ist. Das .deb und das Arch-Paket werden über apt und pacman verwaltet. In den Einstellungen wird angezeigt, wenn eine neuere Version verfügbar ist, mit **Herunterladen** für das .deb oder PKGBUILD. Ein in einen Ordner entpacktes AppImage aktualisiert sich nicht selbst. Verwende das AppImage so, wie es ist.

## Einen Download überprüfen

Für jede Datei gibt es einen Build-Nachweis von GitHub. Er zeigt, dass die Datei anhand des Codes von The Machine mit dem eigenen Workflow erstellt wurde. Mit der [GitHub CLI](https://cli.github.com): `gh attestation verify <file> -R Salesflare/TheMachine`.

## Anmelden

Beim ersten Start öffnet sich ein Fenster zur Anmeldung. Bei einer gehosteten Machine oder einer Machine im The Machine Network öffnet sich dein Konto im Browser und die App kehrt anschließend zurück. Bei einer selbst gehosteten Machine gibst du ihre Adresse ein. Du findest sie auf einem Computer in deinem Tailscale-Netzwerk.

Eine Seite deiner Machine kann die App über einen eigenen Link in den Vordergrund holen: `computer.themachine.desktop://open`. Der Link öffnet nur die App und überträgt keine Daten.

Wenn du das Dashboard stattdessen als Chrome- oder Edge-App nutzen möchtest, lies [App installieren](phone-app.md).

## Der Roboter

Der Roboter verschwindet, solange das Fenster der App im Vordergrund ist. Er erscheint wieder, sobald ein anderes Fenster im Vordergrund ist oder du das App-Fenster minimierst oder schließt. Bei mehreren Monitoren steht er auf dem Monitor, auf dem sich das App-Fenster befindet, bis du ihn woanders hinziehst. Unter Hyprland, Sway und KDE steht er auf dem Hauptmonitor. Zum Ein- oder Ausschalten: Einstellungen (Strg+Komma oder auf dem Mac Befehl+Komma), Roboter anzeigen.

Die Benachrichtigungen der App richten sich nach der Spalte **Desktop** unter **Einstellungen** und **Benachrichtigungen** im Dashboard. Weitere Informationen findest du unter [Benachrichtigungen](notifications.md).
