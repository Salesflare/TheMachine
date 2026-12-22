---
title: Die Desktop-App
area: getting-started
summary: The Machine unter Windows, Mac und Linux: dein Dashboard in einem eigenen Fenster und ein Roboter in einer Bildschirmecke.
code: desktop/README.md, desktop/src/record.rs, desktop/src/link.rs, dashboard/settings-desk-link.js, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, record meeting, meeting notes, zoom, meet, teams, windows, mac, macos, mac app store, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
translated: 6489e4a1534c66fc
---
Die Desktop-App öffnet dein Dashboard in einem eigenen Fenster. In einer Bildschirmecke sitzt ein kleiner Roboter: Klick darauf, um eine Aufgabe hinzuzufügen, Fragen zu deinen Nachrichten zu stellen oder zu sehen, was für dich ansteht. Die App ist ein Prototyp.

## Herunterladen

Jeder Link führt immer zur neuesten Version:

- Windows 10 oder 11, 64 Bit: [the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- Mac mit macOS 14 oder neuer: der [Mac App Store](https://apps.apple.com/app/id6829875215). Für macOS 13 oder ohne Store: [the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)
- Linux, 64 Bit: das [AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage), das [.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb) für Ubuntu und Debian oder das [PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD) für Arch und Omarchy

Du findest die Downloads auch in deinem Dashboard. Am Computer listet „**Einstellungen**“ > „**Apps**“ alle drei auf. Auf deinem Computer steht „**Dieser Computer**“ daneben. Auf dem Mac öffnet der Link den Mac App Store. Die Aufgabe „**Hol mehr aus The Machine heraus**“ enthält die Option „**Desktop-App herunterladen**“. Damit lädst du die Version für deinen Computer herunter oder öffnest die Linux-Anleitung weiter unten. Die Aufgabe verschwindet, sobald du dich in der App bei deiner Machine angemeldet hast. Auf einem Handy und in der Desktop-App selbst wird sie nicht angezeigt.

## Windows

Öffne das Installationsprogramm. Es wird nur für dich installiert, ohne Administratorrechte, und ist von Salesflare signiert. Wenn auf dem Computer WebView2 noch nie verwendet wurde, dauert die Einrichtung ein paar Sekunden länger. Danach startet die App sofort. Die App aktualisiert sich selbst (siehe „Updates“ weiter unten).

## Mac

Lade die App im Mac App Store herunter. Sie läuft unter macOS 14 oder neuer auf Apple-Prozessoren und Intel-Macs. Der Store hält sie auf dem neuesten Stand.

Die ZIP-Datei enthält dieselbe App für macOS 13 oder neuer. Entpacke sie, verschiebe The Machine in den Ordner „Programme“ und öffne sie von dort. macOS fragt einmal, ob eine App aus dem Internet geöffnet werden darf: Wähle „Öffnen“. Die App ist signiert und notariell beglaubigt und aktualisiert sich selbst.

## Linux

- Beliebige Distribution: Mach das AppImage mit `chmod +x` ausführbar und starte es. Wenn die Meldung erscheint, dass FUSE fehlt, installiere `fuse3`.
- Ubuntu 22.04, Debian 12 oder neuer: `sudo apt install ./the-machine-desktop-amd64.deb`. WebKitGTK und gtk-layer-shell sind darin enthalten.
- Arch und Omarchy: Lege das PKGBUILD in einen leeren Ordner und führe dort `makepkg -si` aus. Der Befehl lädt diese Version herunter, prüft sie anhand der Prüfsumme in der Datei und installiert sie. Unter Hyprland, wie bei Omarchy, bleibt der Roboter über anderen Fenstern, ohne ein eigenes Fenster zu haben.

Das AppImage und das .deb sind signiert. Das AppImage aktualisiert sich selbst, wenn es sich in einem Ordner von dir befindet, zum Beispiel ~/Applications. Das .deb und das Arch-Paket werden über apt und pacman aktualisiert. Im Menü des Roboters steht „Update verfügbar …“, sobald eine neue Version erscheint. In den Einstellungen findest du für das .deb oder PKGBUILD die Option „Herunterladen“. Ein AppImage, das in einen Ordner entpackt wurde, aktualisiert sich nicht selbst. Verwende das AppImage direkt.

## Updates

Unter Windows, auf einem Mac außerhalb des Stores und bei Verwendung des AppImage sucht die App alle paar Stunden nach einer neuen Version und lädt sie herunter. Installiert wird sie, wenn dadurch nichts unterbrochen wird: wenn du die App beendest, direkt nach dem Start oder sobald eine halbe Stunde lang keines ihrer Fenster geöffnet war. Die App installiert niemals ein Update, solange eines ihrer Fenster geöffnet ist.

Um das Update sofort zu installieren, verwende das App-Symbol neben der Uhr oder die Einstellungen der App. Nach einem Update weisen die Einstellungen darauf hin.

## Download überprüfen

Für jede Datei gibt es einen GitHub-Build-Nachweis. Daraus geht hervor, dass sie aus dem Code von The Machine mit dem eigenen Workflow erstellt wurde. Mit der [GitHub CLI](https://cli.github.com): `gh attestation verify <file> -R Salesflare/TheMachine`.

Zum Linux-AppImage und zum .deb gibt es außerdem eine Signaturdatei (mit demselben Dateinamen und `.sig`). Sie wurde mit dem Schlüssel erstellt, mit dem die Updates der App geprüft werden. Eine Anleitung zum Prüfen mit minisign findest du in der [README der Desktop-App](https://github.com/Salesflare/TheMachine/blob/main/desktop/README.md#releases).

## Anmelden

Beim ersten Start öffnet sich ein Fenster zur Anmeldung. Bei einer gehosteten Machine oder einer Machine im The Machine Network wird dein Konto im Browser geöffnet. Anschließend kehrst du zur App zurück. Bei einer selbst gehosteten Machine gibst du ihre Adresse ein. Du findest sie auf einem Computer in deinem Tailscale-Netzwerk. Auf dem Computer, auf dem deine Machine selbst läuft (Linux oder macOS), meldet sich die App ohne Tailscale automatisch an.

Über einen eigenen Link kann eine Seite deiner Machine die App nach vorn holen: `computer.themachine.desktop://open`. Der Link öffnet nur die App oder eine deiner Aufgaben darin.

Wenn du im Browser auf einem Computer, auf dem du die Desktop-App verwendest, bei einer Aufgabe in Todoist, Microsoft To Do oder Google Tasks auf „**In The Machine öffnen**“ oder „**Chat**“ klickst, fragt die Seite: „**Diese Aufgabe in der Desktop-App öffnen?**“ Mit „Öffnen“ wird sie dort geöffnet. Die Seite im Browser funktioniert weiterhin.

Der Link „**In The Machine öffnen**“ im Text einer TickTick-Kopie funktioniert genauso.

Wenn du dein Dashboard lieber als App in Chrome oder Edge verwenden möchtest, lies [App installieren](phone-app.md).

## Der Roboter

Der Roboter verschwindet, wenn das Fenster der App im Vordergrund ist. Er erscheint wieder, sobald ein anderes Fenster im Vordergrund ist oder du das Fenster minimierst oder schließt. Bei mehreren Monitoren bleibt er auf dem Monitor mit dem App-Fenster, bis du ihn woanders hinziehst. Unter Hyprland, Sway und KDE bleibt er auf dem Hauptmonitor. Zum Ein- oder Ausschalten: „**Einstellungen**“ (Strg+Komma oder auf dem Mac Befehlstaste+Komma) > „Roboter anzeigen“.

In seinem Feld siehst du, wenn deine Machine neu gestartet wird oder dreimal hintereinander nicht antwortet. Die Meldung verschwindet, sobald sie antwortet.

## Meeting aufnehmen

Die App kann einen Anruf aufnehmen, ohne dass ein Bot daran teilnimmt: dein Mikrofon und den Ton, den dein Computer wiedergibt, auf einer Spur. Das funktioniert unter Linux sowie unter Windows (64 Bit) und auf dem Mac, wenn die Funktion auf deiner Machine aktiviert ist.

Um einen Anruf aufzunehmen, klicke mit der rechten Maustaste auf den Roboter (oder öffne sein Feld und klicke auf die drei Punkte) und wähle „Meeting aufnehmen“. Unter Windows findest du „Meeting aufnehmen“ auch im App-Symbol neben der Uhr, auf dem Mac im App-Symbol in der Menüleiste.

Während eines Zoom-, Meet- oder Teams-Meetings aus deinem Kalender fragt der Roboter, ob du es aufnehmen möchtest. Ohne Roboter erhältst du stattdessen eine Benachrichtigung. Die Aufnahme beginnt erst, wenn du „Aufnehmen“ auswählst. Meetings, deren Notizen bereits von Zoom, Meet oder Teams kommen, werden nicht angeboten. Ein Zoom-Meeting, das jemand anderes veranstaltet, wird angeboten, da Zoom dir nur Notizen zu deinen eigenen Meetings bereitstellt.

Während der Aufnahme zeigt der Roboter einen roten Punkt und die Dauer an. Klicke darauf, um die Aufnahme zu pausieren oder zu beenden. Sie endet automatisch, wenn der Anruf vorbei ist oder nach 2 Stunden. Sag den anderen Teilnehmenden, dass du aufnimmst.

Deine Machine erhält den Ton in 30-Sekunden-Clips, speichert nur den Text und erstellt daraus Notizen und Aufgaben wie bei einer Aufnahme von deiner [Uhr](wear-os.md). Ohne Internetverbindung bleiben die Clips auf deinem Computer, sind nur für dich lesbar und werden später übertragen. Eine Aufnahme wird immer nur an die Machine gesendet, bei der du zum Aufnahmezeitpunkt angemeldet warst.

Die Benachrichtigungen der App richten sich nach der Spalte „**Desktop**“ unter „**Einstellungen**“ > „**Benachrichtigungen**“ im Dashboard. Weitere Informationen findest du unter [Benachrichtigungen](notifications.md).
