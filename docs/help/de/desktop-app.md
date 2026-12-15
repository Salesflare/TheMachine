---
title: Die Desktop-App
area: getting-started
summary: The Machine unter Windows, Mac und Linux: dein Dashboard in einem eigenen Fenster und ein Roboter in einer Bildschirmecke.
code: desktop/README.md, desktop/src/record.rs, desktop/src/link.rs, dashboard/settings-desk-link.js, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, record meeting, meeting notes, zoom, meet, teams, windows, mac, macos, mac app store, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
translated: f50c30793d8fa77c
---
Die Desktop-App öffnet dein Dashboard in einem eigenen Fenster. Ein kleiner Roboter steht in einer Bildschirmecke. Klicke darauf, um eine Aufgabe hinzuzufügen, Fragen zu deinen Nachrichten zu stellen oder zu sehen, was für dich ansteht. Die App ist ein Prototyp.

## Herunterladen

Unter jedem Link findest du immer die neueste Version:

- Windows 10 oder 11, 64-Bit: [the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- Mac mit macOS 14 oder neuer: im [Mac App Store](https://apps.apple.com/app/id6829875215). Für macOS 13 oder ohne App Store: [the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)
- Linux, 64-Bit: die [AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage), das [.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb) für Ubuntu und Debian oder das [PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD) für Arch und Omarchy

Du findest die Downloads auch in deinem Dashboard. Am Computer listet **Einstellungen** unter **Apps** alle drei auf. Bei deinem Computer steht **Dieser Computer**; auf dem Mac öffnet der Eintrag den Mac App Store. Die Aufgabe **Hol mehr aus The Machine heraus** enthält die Option **Desktop-App herunterladen**. Damit lädst du die Version für deinen Computer herunter oder öffnest die Linux-Anleitung weiter unten. Die Aufgabe verschwindet, sobald die App bei deiner Machine angemeldet ist. Weder die Liste noch die Aufgabe wird auf dem Handy oder in der Desktop-App angezeigt.

## Windows

Öffne das Installationsprogramm. Es wird nur für dich installiert, ohne Administratorrechte, und ist von Salesflare signiert. Auf einem Computer, auf dem WebView2 noch nie verwendet wurde, dauert die Einrichtung ein paar Sekunden länger. Danach startet die App sofort. Die App aktualisiert sich selbst (siehe „Updates“ weiter unten).

## Mac

Lade die App im Mac App Store herunter. Sie läuft unter macOS 14 oder neuer auf Apple Silicon und Intel. Der App Store hält sie auf dem neuesten Stand.

Die ZIP-Datei enthält dieselbe App für macOS 13 oder neuer. Entpacke sie, ziehe The Machine in den Ordner „Programme“ und öffne sie von dort. macOS fragt einmal, ob eine App aus dem Internet geöffnet werden darf: Wähle „Öffnen“. Die App ist signiert und notarisiert und aktualisiert sich selbst.

## Linux

- Beliebige Distribution: Mach die AppImage mit `chmod +x` ausführbar und starte sie. Wenn eine Meldung besagt, dass FUSE fehlt, installiere `fuse3`.
- Ubuntu 22.04, Debian 12 oder neuer: `sudo apt install ./the-machine-desktop-amd64.deb`. WebKitGTK und gtk-layer-shell sind enthalten.
- Arch und Omarchy: Lege das PKGBUILD in einen leeren Ordner und führe dort `makepkg -si` aus. Der Befehl lädt die angegebene Version herunter, prüft sie anhand der Prüfsumme in der Datei und installiert sie. Unter Hyprland, wie bei Omarchy, bleibt der Roboter über anderen Fenstern, ohne ein eigenes Fenster zu haben.

Die AppImage aktualisiert sich selbst, wenn sie sich in einem deiner Ordner befindet, zum Beispiel ~/Applications. Das .deb und das Arch-Paket werden über apt und pacman aktualisiert. In den Einstellungen erfährst du, wenn eine neuere Version verfügbar ist. Dort kannst du sie mit „Download“ für dein .deb oder PKGBUILD herunterladen. Eine in einen Ordner entpackte AppImage aktualisiert sich nicht selbst. Verwende die AppImage, wie sie ist.

## Updates

Unter Windows, auf dem Mac außerhalb des App Store und als AppImage sucht die App alle paar Stunden nach einer neuen Version und lädt sie herunter. Installiert wird das Update, sobald es nichts unterbricht: wenn du die App beendest, direkt nach dem Start oder sobald keines ihrer Fenster eine halbe Stunde lang geöffnet war. Solange ein Fenster der App geöffnet ist, wird nie ein Update installiert.

Um ein Update sofort zu installieren, verwende das App-Symbol neben der Uhr oder die Einstellungen der App. Nach einem Update wird es in den Einstellungen angezeigt.

## Download überprüfen

Jede Datei enthält den Build-Provenance-Nachweis von GitHub. Er zeigt, dass die Datei mit The Machines eigenem Workflow aus dem Code von The Machine erstellt wurde. Mit der [GitHub CLI](https://cli.github.com): `gh attestation verify <file> -R Salesflare/TheMachine`.

## Anmelden

Beim ersten Start öffnet sich das Anmeldefenster. Bei einer gehosteten Machine oder einer Machine im The Machine Network öffnet sich dein Konto im Browser. Anschließend kehrt die App zurück. Für eine selbst gehostete Machine brauchst du ihre Adresse. Du findest sie auf einem Computer in deinem Tailscale-Netzwerk. Auf dem Computer, auf dem deine Machine selbst läuft (Linux oder macOS), meldet die App dich ohne Tailscale automatisch an.

Eine Seite deiner Machine kann die App über ihren eigenen Link in den Vordergrund holen: `computer.themachine.desktop://open`. Der Link öffnet nur die App oder eine deiner Aufgaben darin.

Wenn **In The Machine öffnen** oder **Chat** bei einer Aufgabe in Todoist, Microsoft To Do oder Google Tasks im Browser geöffnet wird und du auf dem Computer die Desktop-App verwendest, fragt die Seite: **Diese Aufgabe in der Desktop-App öffnen?** Mit **Öffnen** öffnest du sie in der App. Die Browserseite funktioniert weiterhin.

Wenn du das Dashboard stattdessen als Chrome- oder Edge-App verwenden möchtest, lies den Artikel [App installieren](phone-app.md).

## Der Roboter

Der Roboter wird ausgeblendet, wenn das Fenster der App im Vordergrund ist. Er erscheint wieder, wenn ein anderes Fenster im Vordergrund ist oder du das App-Fenster minimierst oder schließt. Wenn du mehrere Monitore verwendest, steht er auf dem Monitor, auf dem sich das App-Fenster befindet, bis du ihn an eine andere Stelle ziehst. Unter Hyprland, Sway und KDE steht er auf dem Hauptmonitor. Um ihn ein- oder auszuschalten, wähle in den Einstellungen (Ctrl+Komma oder Command-Komma auf dem Mac) **Roboter anzeigen**.

Im Feld des Roboters wird angezeigt, wenn deine Machine neu startet oder dreimal hintereinander nicht antwortet. Die Meldung verschwindet, sobald sie wieder antwortet.

## Besprechung aufzeichnen

Unter Linux kann die App einen Anruf aufzeichnen, ohne dass ein Bot daran teilnimmt: Dein Mikrofon und der Ton, den dein Computer wiedergibt, werden auf einer Spur zusammengeführt.

Während einer Zoom-, Meet- oder Teams-Besprechung in deinem Kalender fragt der Roboter, ob du sie aufzeichnen möchtest. Wenn der Roboter ausgeblendet ist, erhältst du stattdessen eine Benachrichtigung. Die Aufzeichnung beginnt erst, wenn du **Aufnehmen** auswählst. Besprechungen, deren Notizen bereits von Zoom, Meet oder Teams stammen, werden nicht angeboten. Mit **Besprechung aufzeichnen** im Robotermenü kannst du jeden Anruf aufzeichnen.

Während der Aufzeichnung zeigt der Roboter einen roten Punkt und die Dauer an. Klicke darauf, um die Aufzeichnung zu pausieren oder zu beenden. Sie endet automatisch, wenn der Anruf vorbei ist oder nach zwei Stunden. Sag den anderen Teilnehmenden, dass du aufzeichnest.

Deine Machine erhält den Ton in 30-Sekunden-Clips, behält nur den Text und erstellt daraus Notizen und Aufgaben, wie bei einer Aufzeichnung über deine [Uhr](wear-os.md). Ohne Verbindung werden die Clips auf deinem Computer gespeichert. Nur du kannst sie lesen. Sobald wieder eine Verbindung besteht, werden sie übertragen. Eine Aufzeichnung wird immer nur an die Machine gesendet, bei der du zum Zeitpunkt der Aufnahme angemeldet warst.

Die Benachrichtigungen der App richten sich nach der Spalte **Desktop** unter **Einstellungen** und **Benachrichtigungen** im Dashboard. Weitere Informationen findest du unter [Benachrichtigungen](notifications.md).
