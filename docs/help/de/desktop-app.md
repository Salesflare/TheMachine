---
title: Die Desktop-App
area: getting-started
summary: The Machine unter Windows, Mac und Linux: dein Dashboard in einem eigenen Fenster und ein Roboter in einer Bildschirmecke.
code: desktop/README.md, desktop/src/record.rs, desktop/src/link.rs, dashboard/settings-desk-link.js, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, record meeting, meeting notes, zoom, meet, teams, windows, mac, macos, mac app store, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
translated: e3cbd7fcb2423cc4
---
Die Desktop-App öffnet dein Dashboard in einem eigenen Fenster. In einer Bildschirmecke steht ein kleiner Roboter: Klick darauf, um eine Aufgabe hinzuzufügen, Fragen zu deinen Nachrichten zu stellen oder zu sehen, was für dich ansteht. Die App ist ein Prototyp.

## Herunterladen

Unter jedem Link findest du immer die neueste Version:

- Windows 10 oder 11, 64-Bit: [the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- Mac mit macOS 14 oder neuer: der [Mac App Store](https://apps.apple.com/app/id6829875215). Für macOS 13 oder ohne den Store: [the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)
- Linux, 64-Bit: das [AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage), das [.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb) für Ubuntu und Debian oder das [PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD) für Arch und Omarchy

Du findest sie auch auf deinem Dashboard. Öffne an einem Computer **Einstellungen** und dann **Apps**. Dort sind alle drei aufgeführt. Auf deinem Computer steht **Dieser Computer** daneben. Beim Mac öffnet sich der Mac App Store. In der Aufgabe **Hol mehr aus The Machine heraus** findest du **Desktop-App herunterladen**. Damit lädst du die Version für deinen Computer herunter oder öffnest die Linux-Anleitung weiter unten. Die Aufgabe verschwindet, sobald du dich in der App bei deiner Machine angemeldet hast. Auf dem Handy und in der Desktop-App wird sie nicht angezeigt.

## Windows

Öffne das Installationsprogramm. Es wird nur für dich installiert, ohne Administratorrechte, und ist von Salesflare signiert. Wenn WebView2 auf dem Computer noch nie verwendet wurde, dauert die Einrichtung ein paar Sekunden länger. Danach startet die App sofort. Sie aktualisiert sich selbst (siehe „Updates“ weiter unten).

## Mac

Lade die App aus dem Mac App Store herunter. Sie läuft ab macOS 14 auf Macs mit Apple silicon oder Intel. Der Store hält sie auf dem neuesten Stand.

Die ZIP-Datei enthält dieselbe App für macOS 13 oder neuer. Entpacke sie, verschiebe The Machine in den Ordner „Applications“ und öffne sie von dort. macOS fragt einmal, ob eine App aus dem Internet geöffnet werden darf: Wähle **Öffnen**. Die App ist signiert und notarisiert und aktualisiert sich selbst.

## Linux

- Beliebige Distribution: Mach das AppImage mit `chmod +x` ausführbar und starte es. Wenn eine Meldung besagt, dass FUSE fehlt, installiere `fuse3`.
- Ubuntu 22.04, Debian 12 oder neuer: `sudo apt install ./the-machine-desktop-amd64.deb`. WebKitGTK und gtk-layer-shell sind darin enthalten.
- Arch und Omarchy: Lege das PKGBUILD in einen leeren Ordner und führe dort `makepkg -si` aus. Der Befehl lädt die Version herunter, prüft sie anhand der Prüfsumme in der Datei und installiert sie. Unter Hyprland, wie es bei Omarchy eingerichtet ist, bleibt der Roboter über anderen Fenstern, ohne ein eigenes Fenster zu haben.

Das AppImage und das .deb sind signiert. Das AppImage aktualisiert sich selbst, wenn es in einem Ordner liegt, der dir gehört, zum Beispiel ~/Applications. Das .deb und das Arch-Paket werden über apt und pacman verwaltet. Im Menü des Roboters steht **Update verfügbar …**, wenn eine neuere Version bereitsteht. In den Einstellungen findest du **Herunterladen** für das .deb oder PKGBUILD. Ein in einen Ordner entpacktes AppImage aktualisiert sich nicht selbst. Verwende das AppImage so, wie es ist.

## Updates

Unter Windows, auf einem Mac außerhalb des Stores und als AppImage sucht die App alle paar Stunden nach einer neuen Version und lädt sie herunter. Installiert wird sie, wenn dadurch nichts unterbrochen wird: wenn du die App beendest, direkt nach dem Start oder sobald eine halbe Stunde lang keines ihrer Fenster geöffnet war. Solange ein Fenster der App geöffnet ist, wird nie ein Update installiert.

Um ein Update sofort zu installieren, nutze das App-Symbol neben der Uhr oder die Einstellungen der App. Nach einem Update wird es in den Einstellungen angezeigt.

## Einen Download überprüfen

Für jede Datei gibt es einen Build-Provenienz-Nachweis von GitHub. Er zeigt, dass die Datei mit dem eigenen Workflow aus dem Code von The Machine erstellt wurde. Mit der [GitHub CLI](https://cli.github.com): `gh attestation verify <file> -R Salesflare/TheMachine`.

Zum Linux-AppImage und .deb gehört außerdem jeweils eine Signaturdatei (mit demselben Dateinamen und `.sig`). Sie wurde mit dem Schlüssel erstellt, mit dem die Updates der App überprüft werden. Eine Anleitung zum Überprüfen mit minisign findest du in der [README der Desktop-App](https://github.com/Salesflare/TheMachine/blob/main/desktop/README.md#releases).

## Anmelden

Beim ersten Start öffnet sich das Anmeldefenster. Bei einer gehosteten Machine oder einer Machine im The Machine Network öffnet sich dein Konto im Browser. Danach kehrst du zur App zurück. Bei einer selbst gehosteten Machine brauchst du ihre Adresse, die du auf einem Computer in deinem Tailscale-Netzwerk findest. Auf dem Computer, auf dem deine Machine selbst läuft (Linux oder macOS), meldet sich die App ohne Tailscale automatisch an.

Eine Seite deiner Machine kann die App über einen eigenen Link nach vorn holen: `computer.themachine.desktop://open`. Der Link öffnet nur die App oder eine deiner Aufgaben darin.

Wenn du in Todoist, Microsoft To Do oder Google Tasks bei einer Aufgabe **In The Machine öffnen** oder **Chat** auswählst, öffnet sich die Seite im Browser. Auf einem Computer, auf dem du die Desktop-App verwendest, fragt die Seite **Diese Aufgabe in der Desktop-App öffnen?**. Mit **Öffnen** öffnest du sie dort. Die Seite im Browser funktioniert weiterhin.

Der Link **In The Machine öffnen** im Text einer TickTick-Kopie funktioniert genauso.

Wenn du das Dashboard lieber als Chrome- oder Edge-App verwenden möchtest, lies [App installieren](phone-app.md).

## Der Roboter

Der Roboter verschwindet, solange das Fenster der App im Vordergrund ist. Er erscheint wieder, wenn ein anderes Fenster im Vordergrund ist oder du das App-Fenster minimierst oder schließt. Bei mehreren Bildschirmen steht er auf dem Bildschirm, auf dem sich das App-Fenster befindet, bis du ihn woandershin ziehst (unter Hyprland, Sway und KDE auf dem Hauptbildschirm). So schaltest du ihn ein oder aus: **Einstellungen** (Strg+Komma oder auf dem Mac Befehlstaste+Komma), **Roboter anzeigen**.

In seinem Kästchen steht, wenn deine Machine neu startet oder dreimal hintereinander nicht antwortet. Sobald sie antwortet, verschwindet der Hinweis.

## Ein Meeting aufzeichnen

Unter Linux kann die App einen Anruf aufzeichnen, ohne dass ein Bot daran teilnimmt: dein Mikrofon und den Ton, den dein Computer abspielt, auf einer Tonspur.

Wenn gerade ein Zoom-, Meet- oder Teams-Meeting aus deinem Kalender stattfindet, fragt der Roboter, ob er es aufzeichnen soll (ohne Roboter erscheint eine Benachrichtigung). Die Aufzeichnung beginnt erst, wenn du **Aufnehmen** auswählst. Meetings, deren Notizen bereits von Zoom, Meet oder Teams stammen, werden nicht angeboten. Mit „Meeting aufzeichnen“ im Menü des Roboters kannst du jeden Anruf aufnehmen.

Während der Aufzeichnung zeigt der Roboter einen roten Punkt und die Dauer an. Klick darauf, um die Aufzeichnung zu pausieren oder zu beenden. Sie endet automatisch, wenn der Anruf endet oder nach 2 Stunden. Sag den anderen im Meeting, dass du aufzeichnest.

Deine Machine erhält den Ton in 30-Sekunden-Clips, speichert nur den Text und erstellt Notizen und Aufgaben wie bei einer Aufzeichnung von deiner [Uhr](wear-os.md). Wenn keine Verbindung besteht, bleiben die Clips auf deinem Computer und sind nur für dich lesbar. Sie werden später übertragen. Eine Aufzeichnung geht immer nur an die Machine, bei der du angemeldet warst, als du sie erstellt hast.

Die Benachrichtigungen der App richten sich nach der Spalte **Desktop** unter **Einstellungen** > **Benachrichtigungen** auf dem Dashboard. Siehe [Benachrichtigungen](notifications.md).
