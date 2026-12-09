---
title: Die Desktop-App
area: getting-started
summary: The Machine unter Windows, Mac und Linux: dein Dashboard in einem eigenen Fenster und ein Roboter in einer Bildschirmecke.
code: desktop/README.md, desktop/src/record.rs, desktop/src/link.rs, dashboard/settings-desk-link.js, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, record meeting, meeting notes, zoom, meet, teams, windows, mac, macos, mac app store, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
translated: 3ee2f50cee6b5d7c
---
Die Desktop-App öffnet dein Dashboard in einem eigenen Fenster. In einer Bildschirmecke steht ein kleiner Roboter: Klick darauf, um eine Aufgabe hinzuzufügen, Fragen zu deinen Nachrichten zu stellen oder zu sehen, was für dich ansteht. Die App ist ein Prototyp.

## Herunterladen

Unter jedem Link findest du immer die neueste Version:

- Windows 10 oder 11, 64-Bit: [the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- Mac mit macOS 14 oder neuer: im [Mac App Store](https://apps.apple.com/app/id6829875215). Für macOS 13 oder ohne Store: [the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)
- Linux, 64-Bit: [AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage), [.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb) für Ubuntu und Debian oder [PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD) für Arch und Omarchy

Du findest die Downloads auch in deinem Dashboard. Am Computer zeigt **Einstellungen** unter **Apps** alle drei Optionen an. Auf deinem Computer steht **Dieser Computer** daneben. Auf dem Mac öffnet sich der Mac App Store. Die Aufgabe **Hol mehr aus The Machine heraus** enthält die Option **Desktop-App herunterladen**. Damit lädst du die passende Version für deinen Computer herunter oder öffnest die Linux-Schritte weiter unten. Die Option verschwindet, sobald du dich in der App bei deiner Machine anmeldest. Auf dem Handy und in der Desktop-App werden die Optionen nicht angezeigt.

## Windows

Öffne das Installationsprogramm. Es wird nur für dich installiert, ohne Administratorrechte, und ist von Salesflare signiert. Auf einem Computer, auf dem WebView2 bisher nicht verwendet wurde, dauert die Einrichtung ein paar Sekunden länger. Danach startet die App sofort. Sie aktualisiert sich selbst (siehe „Updates“ weiter unten).

## Mac

Lade die App aus dem Mac App Store herunter. Sie läuft mit macOS 14 oder neuer auf Apple silicon und Intel. Der Store hält sie auf dem neuesten Stand.

Die ZIP-Datei enthält dieselbe App für macOS 13 oder neuer. Entpacke sie, verschiebe The Machine in den Ordner „Programme“ und öffne sie dort. macOS fragt einmal, ob eine App aus dem Internet geöffnet werden soll: Wähle „Öffnen“. Die App ist signiert und notariell beglaubigt und aktualisiert sich selbst.

## Linux

- Alle Distributionen: Mach die AppImage mit `chmod +x` ausführbar und starte sie. Wenn eine Meldung besagt, dass FUSE fehlt, installiere `fuse3`.
- Ubuntu 22.04, Debian 12 oder neuer: `sudo apt install ./the-machine-desktop-amd64.deb`. WebKitGTK und gtk-layer-shell sind darin enthalten.
- Arch und Omarchy: Lege die PKGBUILD in einen leeren Ordner und führe dort `makepkg -si` aus. Der Befehl lädt die Version herunter, prüft sie anhand der Prüfsumme in der Datei und installiert sie. Unter Hyprland, wie es bei Omarchy eingerichtet ist, bleibt der Roboter über anderen Fenstern, ohne ein eigenes Fenster zu haben.

Die AppImage aktualisiert sich selbst, wenn sie sich in einem deiner Ordner befindet, zum Beispiel in ~/Applications. Das .deb und das Arch-Paket werden über apt und pacman aktualisiert. In den Einstellungen erfährst du, wenn eine neuere Version verfügbar ist. Dort findest du auch „Herunterladen“ für das .deb oder die PKGBUILD. Eine AppImage, die in einen Ordner entpackt wurde, aktualisiert sich nicht selbst. Verwende die AppImage direkt.

## Updates

Unter Windows, auf einem Mac außerhalb des Stores und als AppImage sucht die App alle paar Stunden nach einer neuen Version und lädt sie herunter. Installiert wird sie, sobald dadurch nichts unterbrochen wird: wenn du die App beendest, direkt nach dem Start oder sobald seit einer halben Stunde keines ihrer Fenster geöffnet war. Solange ein Fenster der App geöffnet ist, wird nie ein Update installiert.

Um das Update sofort zu installieren, verwende das App-Symbol neben der Uhr oder öffne die Einstellungen der App. Nach einem Update wird dir das in den Einstellungen angezeigt.

## Einen Download überprüfen

Für jede Datei gibt es einen GitHub-Build-Nachweis. Er zeigt, dass sie mit The Machines Code durch den eigenen Workflow erstellt wurde. Mit der [GitHub CLI](https://cli.github.com): `gh attestation verify <file> -R Salesflare/TheMachine`.

## Anmelden

Beim ersten Start öffnet sich ein Fenster zur Anmeldung. Bei einer gehosteten Machine oder einer auf The Machine Network öffnet sich dein Konto im Browser. Danach kehrst du zur App zurück. Bei einer selbst gehosteten Machine brauchst du ihre eigene Adresse. Du findest sie auf einem Computer in deinem Tailscale-Netzwerk.

Eine Seite deiner Machine kann die App über einen eigenen Link in den Vordergrund holen: `computer.themachine.desktop://open`. Der Link öffnet nur die App oder eine deiner Aufgaben darin.

Wenn **In The Machine öffnen** oder **Chat** bei einer Aufgabe in Todoist, Microsoft To Do oder Google Tasks im Browser geöffnet wird und du auf dem Computer die Desktop-App verwendest, fragt die Seite: **Diese Aufgabe in der Desktop-App öffnen?** Mit **Öffnen** wird die Aufgabe dort geöffnet. Die Browserseite funktioniert weiterhin.

Wenn du das Dashboard stattdessen als Chrome- oder Edge-App nutzen möchtest, findest du unter [App installieren](phone-app.md) weitere Informationen.

## Der Roboter

Der Roboter wird ausgeblendet, solange das Fenster der App im Vordergrund ist. Er erscheint wieder, wenn ein anderes Fenster im Vordergrund ist oder du das App-Fenster minimierst oder schließt. Bei mehreren Monitoren steht er auf dem Monitor, auf dem sich das App-Fenster befindet, bis du ihn an eine andere Stelle ziehst. Unter Hyprland, Sway und KDE steht er auf dem Hauptmonitor. So schaltest du ihn ein oder aus: Öffne die Einstellungen (Strg+Komma oder auf dem Mac Befehlstaste+Komma) und wähle „Roboter anzeigen“.

In seiner Box wird angezeigt, wenn deine Machine neu gestartet wird oder dreimal hintereinander nicht antwortet. Die Meldung verschwindet, sobald sie antwortet.

## Ein Meeting aufnehmen

Unter Linux kann die App einen Anruf aufnehmen, ohne dass ein Bot daran teilnimmt. Dabei werden dein Mikrofon und der Ton deines Computers auf einer Spur aufgenommen.

Während eines Zoom-, Meet- oder Teams-Meetings in deinem Kalender fragt der Roboter, ob du es aufnehmen möchtest. Wenn der Roboter ausgeschaltet ist, erhältst du eine Benachrichtigung. Die Aufnahme beginnt erst, wenn du **Aufnehmen** auswählst. Meetings, deren Notizen bereits von Zoom, Meet oder Teams stammen, werden nicht angeboten. Mit „Meeting aufnehmen“ im Menü des Roboters kannst du jeden Anruf aufnehmen.

Während der Aufnahme zeigt der Roboter einen roten Punkt und die Dauer an. Klick darauf, um die Aufnahme anzuhalten oder zu beenden. Sie endet automatisch, wenn der Anruf vorbei ist oder nach zwei Stunden. Informiere die anderen Personen im Meeting, dass du aufnimmst.

Deine Machine erhält den Ton in 30-Sekunden-Clips, behält nur den Text und erstellt daraus Notizen und Aufgaben, wie bei einer Aufnahme von deiner [Uhr](wear-os.md). Ohne Verbindung werden die Clips auf deinem Computer gespeichert. Nur du kannst sie lesen. Sobald wieder eine Verbindung besteht, werden sie übertragen. Eine Aufnahme wird immer nur an die Machine gesendet, bei der du angemeldet warst, als du sie erstellt hast.

Die Benachrichtigungen der App richten sich nach der Spalte **Desktop** unter **Einstellungen** > **Benachrichtigungen** im Dashboard. Weitere Informationen findest du unter [Benachrichtigungen](notifications.md).
