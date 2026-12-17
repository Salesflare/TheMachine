---
title: Die Desktop-App
area: getting-started
summary: The Machine unter Windows, Mac und Linux: dein Dashboard in einem eigenen Fenster und ein Roboter in einer Bildschirmecke.
code: desktop/README.md, desktop/src/record.rs, desktop/src/link.rs, dashboard/settings-desk-link.js, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, record meeting, meeting notes, zoom, meet, teams, windows, mac, macos, mac app store, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
translated: 7e4f0a4921c98af6
---
Die Desktop-App öffnet dein Dashboard in einem eigenen Fenster. In einer Bildschirmecke steht ein kleiner Roboter: Klicke darauf, um eine Aufgabe hinzuzufügen, nach deinen Nachrichten zu fragen oder zu sehen, was für dich ansteht. Die App ist ein Prototyp.

## Herunterladen

Unter jedem Link findest du immer die neueste Version:

- Windows 10 oder 11, 64-Bit: [the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- Mac mit macOS 14 oder neuer: im [Mac App Store](https://apps.apple.com/app/id6829875215). Für macOS 13 oder ohne Store: [the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)
- Linux, 64-Bit: das [AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage), das [.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb) für Ubuntu und Debian oder das [PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD) für Arch und Omarchy

Du findest die Downloads auch in deinem Dashboard. Am Computer werden unter **Einstellungen** und **Apps** alle drei angezeigt. Bei deinem Computer steht **Dieser Computer**; auf dem Mac öffnet sich der Mac App Store. Die Aufgabe **Hol mehr aus The Machine heraus** enthält **Desktop-App herunterladen**. Damit lädst du die Version für deinen Computer herunter oder öffnest die Linux-Schritte weiter unten. Die Aufgabe verschwindet, sobald die App bei deiner Machine angemeldet ist. Auf dem Handy und in der Desktop-App wird sie nicht angezeigt.

## Windows

Öffne das Installationsprogramm. Es wird nur für dich installiert, ohne Administratorrechte, und ist von Salesflare signiert. Auf einem Computer, auf dem WebView2 noch nie verwendet wurde, dauert die Einrichtung ein paar Sekunden länger. Danach startet die App sofort. Die App aktualisiert sich selbst (siehe „Updates“ weiter unten).

## Mac

Lade die App aus dem Mac App Store herunter. Sie läuft unter macOS 14 oder neuer auf Apple-Chips oder Intel-Prozessoren. Der Store hält sie auf dem neuesten Stand.

Das Zip enthält dieselbe App für macOS 13 oder neuer. Entpacke es, verschiebe The Machine in den Ordner „Applications“ und öffne sie dort. macOS fragt einmal, ob eine App aus dem Internet geöffnet werden darf: Wähle **Öffnen**. Die App ist signiert und notariell beglaubigt und aktualisiert sich selbst.

## Linux

- Jede Distribution: Mache das AppImage mit `chmod +x` ausführbar und starte es. Wenn eine Meldung besagt, dass FUSE fehlt, installiere `fuse3`.
- Ubuntu 22.04, Debian 12 oder neuer: `sudo apt install ./the-machine-desktop-amd64.deb`. WebKitGTK und gtk-layer-shell sind darin enthalten.
- Arch und Omarchy: Lege das PKGBUILD in einen leeren Ordner und führe dort `makepkg -si` aus. Damit wird die Version heruntergeladen, mit der Prüfsumme in der Datei abgeglichen und installiert. Unter Hyprland, wie bei Omarchy, bleibt der Roboter über anderen Fenstern, ohne ein eigenes Fenster zu haben.

Das AppImage aktualisiert sich selbst, wenn es sich in einem deiner Ordner befindet, zum Beispiel ~/Applications. Das .deb und das Arch-Paket werden über apt und pacman aktualisiert. In den Einstellungen wird angezeigt, wenn eine neuere Version verfügbar ist, mit einem Download für das .deb oder PKGBUILD. Ein in einen Ordner entpacktes AppImage aktualisiert sich nicht selbst. Verwende das AppImage so, wie es ist.

## Updates

Unter Windows, auf einem Mac außerhalb des Stores und als AppImage sucht die App alle paar Stunden nach einer neuen Version und lädt sie herunter. Sie installiert das Update, sobald dadurch nichts unterbrochen wird: wenn du die App beendest, direkt nach dem Start oder sobald eine halbe Stunde lang keines ihrer Fenster geöffnet war. Solange ein Fenster der App geöffnet ist, wird kein Update installiert.

Um das Update sofort zu installieren, verwende das App-Symbol neben der Uhr oder die Einstellungen der App. Nach einem Update wird das dort angezeigt.

## Download überprüfen

Für jede Datei gibt es GitHubs Build-Provenienz. Sie zeigt, dass die Datei mit The Machines Code und dem eigenen Workflow erstellt wurde. Mit der [GitHub CLI](https://cli.github.com): `gh attestation verify <file> -R Salesflare/TheMachine`.

## Anmelden

Beim ersten Start öffnet sich ein Fenster zum Anmelden. Bei einer gehosteten Machine oder einer im The Machine Network öffnet sich dein Konto im Browser und die App kehrt danach zurück. Bei einer selbst gehosteten Machine brauchst du ihre Adresse, die du von einem Computer in deinem Tailscale-Netzwerk abrufen kannst. Auf dem Computer, auf dem deine Machine selbst läuft (Linux oder macOS), meldet sich die App automatisch an, ohne Tailscale.

Eine Seite deiner Machine kann die App über einen eigenen Link in den Vordergrund holen, `computer.themachine.desktop://open`. Der Link öffnet nur die App oder eine deiner Aufgaben darin.

Wenn **In The Machine öffnen** oder **Chat** bei einer Aufgabe in Todoist, Microsoft To Do oder Google Tasks im Browser geöffnet wird, fragt die Seite auf einem Computer, auf dem du die Desktop-App verwendest: **Diese Aufgabe in der Desktop-App öffnen?** Mit **Öffnen** wird sie dort geöffnet. Die Browserseite funktioniert weiterhin.

Der Link **In The Machine öffnen** im Text einer TickTick-Kopie funktioniert genauso.

Wenn du dein Dashboard lieber als Chrome- oder Edge-App verwenden möchtest, lies [App installieren](phone-app.md).

## Der Roboter

Der Roboter verschwindet, wenn das Fenster der App im Vordergrund ist, und erscheint wieder, sobald ein anderes Fenster im Vordergrund ist oder du das App-Fenster minimierst oder schließt. Bei mehreren Monitoren erscheint er auf dem Monitor, auf dem sich das App-Fenster befindet, bis du ihn woanders hinziehst (unter Hyprland, Sway und KDE auf dem Hauptmonitor). So kannst du ihn ein- oder ausschalten: Einstellungen (Strg+Komma oder auf dem Mac Befehlstaste+Komma), Roboter anzeigen.

In seiner Box steht, wenn deine Machine neu startet oder drei Versuche hintereinander nicht antwortet. Die Meldung verschwindet, sobald sie antwortet.

## Besprechung aufzeichnen

Unter Linux kann die App einen Anruf aufzeichnen, ohne dass ein Bot daran teilnimmt: dein Mikrofon und den Ton, den dein Computer wiedergibt, auf einer Spur.

Wenn in deinem Kalender gerade ein Zoom-, Meet- oder Teams-Meeting läuft, fragt der Roboter, ob du es aufzeichnen möchtest (wenn der Roboter nicht zu sehen ist, erhältst du eine Benachrichtigung). Die Aufzeichnung beginnt erst, wenn du auf „Aufzeichnen“ klickst. Meetings, deren Notizen bereits von Zoom, Meet oder Teams stammen, werden nicht angeboten. Mit „Besprechung aufzeichnen“ im Menü des Roboters kannst du jeden Anruf aufzeichnen.

Während der Aufzeichnung zeigt der Roboter einen roten Punkt und die Dauer an. Klicke darauf, um die Aufzeichnung zu pausieren oder zu beenden. Sie endet automatisch, wenn der Anruf vorbei ist oder nach 2 Stunden. Sag den anderen im Meeting, dass du aufzeichnest.

Deine Machine erhält den Ton in 30-Sekunden-Clips, behält nur den Text und erstellt Notizen und Aufgaben wie bei einer Aufzeichnung von deiner [Wear OS](wear-os.md). Ohne Verbindung bleiben die Clips auf deinem Computer. Nur du kannst sie lesen. Sobald die Verbindung wieder da ist, werden sie übertragen. Eine Aufzeichnung wird immer nur an die Machine gesendet, bei der du zum Zeitpunkt der Aufzeichnung angemeldet warst.

Die Benachrichtigungen der App richten sich nach der Spalte **Desktop** unter **Einstellungen** und **Benachrichtigungen** im Dashboard. Weitere Informationen findest du unter [Benachrichtigungen](notifications.md).
