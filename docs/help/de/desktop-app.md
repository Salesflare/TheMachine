---
title: Die Desktop-App
area: getting-started
summary: The Machine unter Windows, Mac und Linux: dein Dashboard in einem eigenen Fenster und ein Roboter in einer Bildschirmecke.
code: desktop/README.md, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, windows, mac, macos, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
translated: 9bce7571aa3475f5
---
Die Desktop-App öffnet dein Dashboard in einem eigenen Fenster. Ein kleiner Roboter sitzt in einer Bildschirmecke: Klick darauf, um eine Aufgabe hinzuzufügen, nach deinen Nachrichten zu fragen oder zu sehen, was für dich ansteht. Die App ist ein Prototyp.

## Herunterladen

Jeder Link führt immer zur neuesten Version:

- Windows 10 oder 11, 64-Bit: [the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- Mac mit macOS 13 oder neuer: [the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)
- Linux, 64-Bit: das [AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage), das [.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb) für Ubuntu und Debian oder das [PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD) für Arch und Omarchy

Du findest die Downloads auch in deinem Dashboard. Am Computer zeigt **Einstellungen** > **Apps** alle drei an. Bei der App auf deinem Computer steht **Dieser Computer**. Die Aufgabe **Hol mehr aus The Machine heraus** enthält **Desktop-App herunterladen**. Damit lädst du die Version für deinen Computer herunter oder öffnest die Linux-Anleitung weiter unten. Die Aufgabe verschwindet, sobald die App bei deiner Machine angemeldet ist. Beides wird weder auf dem Handy noch in der Desktop-App angezeigt.

## Windows

Öffne das Installationsprogramm. Es wird nur für dich installiert, ohne Administratorrechte, und ist von Salesflare signiert. Auf einem Computer, auf dem WebView2 bisher nicht verwendet wurde, dauert die Einrichtung ein paar Sekunden länger. Danach startet die App sofort. Die App aktualisiert sich selbst. Unter **Einstellungen** siehst du, wenn eine neue Version verfügbar ist.

## Mac

Entpacke die ZIP-Datei, verschiebe The Machine in den Ordner „Programme“ und öffne sie dort. macOS fragt einmal, ob eine App aus dem Internet geöffnet werden darf. Wähle „Öffnen“. Die App ist signiert und notariell beglaubigt und aktualisiert sich selbst.

## Linux

- Für jede Distribution: Mache das AppImage mit `chmod +x` ausführbar und starte es. Wenn eine Meldung besagt, dass FUSE fehlt, installiere `fuse3`.
- Ubuntu 22.04, Debian 12 oder neuer: `sudo apt install ./the-machine-desktop-amd64.deb`. WebKitGTK und gtk-layer-shell sind darin enthalten.
- Arch und Omarchy: Lege das PKGBUILD in einen leeren Ordner und führe dort `makepkg -si` aus. Der Befehl lädt diese Version herunter, prüft sie anhand der Prüfsumme in der Datei und installiert sie. Unter Hyprland, wie bei Omarchy, bleibt der Roboter über anderen Fenstern, ohne ein eigenes Fenster zu haben.

Das AppImage aktualisiert sich selbst, wenn es sich in einem deiner Ordner befindet, zum Beispiel ~/Applications. Unter **Einstellungen** siehst du, wenn eine neue Version verfügbar ist. Das .deb und das Arch-Paket werden mit apt und pacman verwaltet. Unter **Einstellungen** siehst du, wenn eine neuere Version verfügbar ist. Über **Herunterladen** kannst du das .deb oder PKGBUILD herunterladen. Ein AppImage, das du in einen Ordner entpackst, aktualisiert sich nicht selbst. Verwende das AppImage direkt.

## Download überprüfen

Jede Datei enthält den Build-Herkunftsnachweis von GitHub. Er zeigt, dass sie anhand des Codes von The Machine mit dem zugehörigen Workflow erstellt wurde. Mit der [GitHub CLI](https://cli.github.com): `gh attestation verify <file> -R Salesflare/TheMachine`.

## Anmelden

Beim ersten Start öffnet sich ein Fenster, in dem du dich anmeldest. Bei einer gehosteten Machine oder einer auf The Machine Network öffnet sich dein Konto im Browser, danach kehrst du zur App zurück. Bei einer selbst gehosteten Machine gibst du ihre eigene Adresse ein, und zwar von einem Computer in deinem Tailscale-Netzwerk aus.

Eine Seite deiner Machine kann die App über einen eigenen Link in den Vordergrund holen: `computer.themachine.desktop://open`. Der Link öffnet nur die App und überträgt keine Daten.

Wenn du das Dashboard stattdessen als App in Chrome oder Edge nutzen möchtest, sieh dir [App installieren](phone-app.md) an.

## Der Roboter

Der Roboter wird ausgeblendet, wenn das Fenster der App im Vordergrund ist. Er erscheint wieder, sobald ein anderes Fenster im Vordergrund ist oder du das App-Fenster minimierst oder schließt. Bei mehreren Monitoren erscheint er auf dem Monitor, auf dem das App-Fenster geöffnet ist, bis du ihn an eine andere Stelle ziehst. Unter Hyprland, Sway und KDE erscheint er auf dem Hauptmonitor. Ein- oder ausschalten: **Einstellungen** (Ctrl+comma oder auf dem Mac Command-comma) > **Roboter anzeigen**.

Die Benachrichtigungen der App richten sich nach der Spalte **Desktop** unter **Einstellungen** > **Benachrichtigungen** im Dashboard. Siehe [Benachrichtigungen](notifications.md).
