---
title: Die Desktop-App
area: getting-started
summary: The Machine für Windows, Mac und Linux: dein Dashboard in einem eigenen Fenster und ein Roboter in einer Bildschirmecke.
code: desktop/README.md, desktop/src/record.rs, desktop/src/link.rs, dashboard/settings-desk-link.js, desktop/src/updates.rs, desktop/windows/hooks.nsh, desktop/linux/PKGBUILD, desktop/tools/version.py
order: 3
keywords: desktop, computer, record meeting, meeting notes, zoom, meet, teams, windows, mac, macos, mac app store, linux, omarchy, arch, ubuntu, debian, appimage, robot, download, install
translated: f4bcddceb220a592
---
Die Desktop-App öffnet dein Dashboard in einem eigenen Fenster. In einer Bildschirmecke sitzt ein kleiner Roboter: Klick darauf, um eine Aufgabe hinzuzufügen, Fragen zu deinen Nachrichten zu stellen oder zu sehen, was für dich ansteht. Die App ist ein Prototyp.

## Herunterladen

Unter jedem Link findest du immer die neueste Version:

- Windows 10 oder 11, 64-Bit: [the-machine-desktop-setup.exe](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-setup.exe)
- Mac mit macOS 14 oder neuer: der [Mac App Store](https://apps.apple.com/app/id6829875215). Für macOS 13 oder wenn du den Store nicht nutzen kannst: [the-machine-desktop-mac.zip](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-mac.zip)
- Linux, 64-Bit: das [AppImage](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-x86_64.AppImage), das [.deb](https://github.com/Salesflare/TheMachine/releases/latest/download/the-machine-desktop-amd64.deb) für Ubuntu und Debian oder das [PKGBUILD](https://github.com/Salesflare/TheMachine/releases/latest/download/PKGBUILD) für Arch und Omarchy

Du findest sie auch in deinem Dashboard. Auf einem Computer listet **Einstellungen** unter **Apps** alle drei auf. Bei deiner ist **Dieser Computer** angegeben. Auf dem Mac öffnet sich der Mac App Store. Die Aufgabe **Hol mehr aus The Machine heraus** enthält **Desktop-App herunterladen**. Damit lädst du die Version für deinen Computer herunter oder öffnest die Linux-Anleitung weiter unten. Die Aufgabe verschwindet, sobald du dich in der App bei deiner Machine anmeldest. Auf dem Handy und in der Desktop-App werden weder die Apps noch die Aufgabe angezeigt.

## Windows

Öffne das Installationsprogramm. Es wird nur für dich installiert, ohne Administratorrechte, und ist von Salesflare signiert. Wenn WebView2 auf deinem Computer noch nie verwendet wurde, dauert die Einrichtung ein paar Sekunden länger. Danach startet die App sofort. Die App aktualisiert sich selbst. Weitere Infos findest du unter „Updates“.

## Mac

Lade die App im Mac App Store herunter. Sie funktioniert mit macOS 14 oder neuer und Apple-Chips oder Intel-Prozessoren. Der Store hält sie auf dem neuesten Stand.

Die ZIP-Datei enthält dieselbe App für macOS 13 oder neuer. Entpacke sie, verschiebe The Machine in den Ordner „Programme“ und öffne sie dort. macOS fragt einmal nach, ob eine App aus dem Internet geöffnet werden darf. Wähle **Öffnen**. Die App ist signiert und notariell beglaubigt und aktualisiert sich selbst.

## Linux

- Beliebige Distribution: Mache das AppImage mit `chmod +x` ausführbar und starte es. Wenn die Meldung erscheint, dass FUSE fehlt, installiere `fuse3`.
- Ubuntu 22.04, Debian 12 oder neuer: `sudo apt install ./the-machine-desktop-amd64.deb`. WebKitGTK und gtk-layer-shell sind enthalten.
- Arch und Omarchy: Lege das PKGBUILD in einen leeren Ordner und führe dort `makepkg -si` aus. Der Befehl lädt die angegebene Version herunter, prüft sie anhand der Prüfsumme in der Datei und installiert sie. Unter Hyprland, wie bei Omarchy, bleibt der Roboter über anderen Fenstern, ohne ein eigenes Fenster zu haben.

Das AppImage und das .deb sind signiert. Das AppImage aktualisiert sich selbst, wenn es in einem Ordner von dir liegt, zum Beispiel in ~/Applications. Das .deb und das Arch-Paket aktualisierst du mit apt und pacman. Im Menü des Roboters erscheint **Update verfügbar …**, wenn eine neue Version vorliegt. Unter „Einstellungen“ findest du **Herunterladen** für das .deb oder PKGBUILD. Ein in einen Ordner entpacktes AppImage aktualisiert sich nicht selbst. Verwende das AppImage direkt.

## Updates

Unter Windows, auf einem Mac außerhalb des Stores und als AppImage sucht die App alle paar Stunden nach einer neuen Version und lädt sie herunter. Installiert wird das Update, sobald es nichts unterbricht: wenn du die App beendest, direkt nach dem Start oder sobald keines ihrer Fenster eine halbe Stunde lang geöffnet war. Ein Update wird nie installiert, während ein Fenster der App geöffnet ist oder sie eine Besprechung aufzeichnet. In diesem Fall wartet das Update, bis die Aufzeichnung beendet ist.

Um das Update sofort zu installieren, öffne das Menü über das App-Symbol neben der Uhr oder die Einstellungen der App. Nach einem Update wird das in den Einstellungen angezeigt.

## Download überprüfen

Für jede Datei gibt es einen GitHub-Build-Nachweis. Daraus geht hervor, dass sie mit dem eigenen Workflow aus dem Code von The Machine erstellt wurde. Mit der [GitHub CLI](https://cli.github.com): `gh attestation verify <file> -R Salesflare/TheMachine`.

Für das Linux-AppImage und das .deb gibt es außerdem eine Signaturdatei daneben, mit demselben Dateinamen und `.sig`. Sie stammt von dem Schlüssel, mit dem die Updates der App überprüft werden. Eine Anleitung zum Überprüfen mit minisign findest du in der [README der Desktop-App](https://github.com/Salesflare/TheMachine/blob/main/desktop/README.md#releases).

## Anmelden

Beim ersten Start öffnet sich ein Fenster, in dem du dich anmeldest. Bei einer gehosteten Machine oder einer auf The Machine Network wird dein Konto im Browser geöffnet und du kehrst anschließend zur App zurück. Bei einer selbst gehosteten Machine brauchst du ihre Adresse, die du von einem Computer in deinem Tailscale-Netzwerk abrufen kannst. Auf dem Computer, auf dem deine Machine selbst läuft, unter Linux oder macOS, meldet sich die App ohne Tailscale automatisch an.

Eine Seite deiner Machine kann die App über einen eigenen Link in den Vordergrund holen: `computer.themachine.desktop://open`. Der Link öffnet nur die App, eine deiner Aufgaben oder eine Anmeldung, die du gerade eingerichtet hast.

Wenn **Open in The Machine** oder **Chat** bei einer Aufgabe in Todoist, Microsoft To Do oder Google Tasks im Browser geöffnet wird und du auf dem Computer die Desktop-App verwendest, fragt die Seite **Diese Aufgabe in der Desktop-App öffnen?** Mit **Öffnen** wird die Aufgabe dort geöffnet. Die Seite im Browser funktioniert weiterhin.

Der Link **Open in The Machine** im Text einer TickTick-Kopie funktioniert genauso.

Wenn du das Dashboard stattdessen als Chrome- oder Edge-App nutzen möchtest, lies [App installieren](phone-app.md).

## Der Roboter

Der Roboter verschwindet, solange das Fenster der App im Vordergrund ist. Er kommt zurück, wenn ein anderes Fenster im Vordergrund ist oder du das Fenster minimierst oder schließt. Bei mehreren Monitoren steht er auf dem Monitor, auf dem sich das App-Fenster befindet, bis du ihn woandershin ziehst. Unter Hyprland, Sway und KDE steht er auf dem Hauptmonitor. Über „Einstellungen“ (Strg+Komma oder auf dem Mac Befehl+Komma) kannst du ihn mit **Roboter anzeigen** ein- oder ausschalten.

In seinem Fenster wird angezeigt, wenn deine Machine neu startet oder dreimal hintereinander nicht antwortet. Die Meldung verschwindet, sobald sie antwortet.

Wenn etwas, worum du gebeten hast, bereit ist, kann der Roboter statt einer Benachrichtigung die Hand heben. Das wird gerade ausprobiert. Mehr dazu unter [Benachrichtigungen](notifications.md#the-robot-raises-its-hand).

## Screenshot für eine Aufgabe

Wähle im Menü der App **Screenshot an The Machine**: unter Windows über das Symbol neben der Uhr, auf dem Mac in der Menüleiste. Die Option gibt es auch im Menü des Roboters auf allen Systemen. Klicke dazu mit der rechten Maustaste auf den Roboter. Wähle einen Bereich oder ein Fenster aus. Dann öffnet sich **Neue Aufgabe** mit dem Bild. Drückst du Escape, wird kein Screenshot aufgenommen. Hinzugefügt wird erst etwas, wenn du es hinzufügst.

Oder drück in einem beliebigen Programm Strg+Umschalt+9 (auf dem Mac Befehl-Umschalt-9). Unter **Einstellungen** kannst du diese Tasten deaktivieren. Unter Linux mit Wayland sind sie zunächst deaktiviert. Aktiviere sie unter **Einstellungen**, dann fragt dein Desktop zuerst nach. Wenn ein anderes Programm dieselben Tasten verwendet, bleiben sie diesem Programm zugewiesen.

Auf dem Mac fragt macOS einmal, ob The Machine den Bildschirm aufnehmen darf. Wenn du das abgelehnt hast, erlaube es unter **Systemeinstellungen** > **Datenschutz & Sicherheit** > **Bildschirm- und Systemaudioaufnahme**. Mit der App aus dem Mac App Store wählst du ein Fenster oder einen Bildschirm aus. macOS fragt dann nicht nach. Unter Windows kommt keine Nachfrage. Unter Linux fragt dein Desktop möglicherweise zuerst nach. Manche Desktops können keinen Screenshot aufnehmen. Dann gibt es die Option nicht im Menü.

## Besprechung aufzeichnen

Die App kann einen Anruf aufzeichnen, ohne dass ein Bot daran teilnimmt. Sie nimmt dein Mikrofon und die Tonausgabe deines Computers gemeinsam auf einer Spur auf. Das funktioniert unter Linux sowie unter Windows (64-Bit) und auf dem Mac, wenn deine Machine die Funktion aktiviert hat.

Um einen Anruf aufzuzeichnen, klicke mit der rechten Maustaste auf den Roboter oder öffne sein Fenster und klicke auf die drei Punkte. Wähle dann **Besprechung aufzeichnen**. Unter Windows findest du **Besprechung aufzeichnen** auch im Menü des App-Symbols neben der Uhr. Auf dem Mac findest du die Option im Menü des Symbols in der Menüleiste.

Wenn eine Zoom-, Meet- oder Teams-Besprechung aus deinem Kalender gerade stattfindet, fragt der Roboter, ob du sie aufzeichnen möchtest. Ohne Roboter erhältst du eine Benachrichtigung. Die Aufzeichnung beginnt erst, wenn du **Aufzeichnen** wählst. Besprechungen, deren Notizen bereits von Zoom, Meet oder Teams stammen, werden nicht angeboten. Eine Zoom-Besprechung, die jemand anderes veranstaltet, wird angeboten, denn Zoom gibt dir nur Notizen zu deinen eigenen Besprechungen.

Während der Aufzeichnung zeigt der Roboter einen roten Punkt und die Dauer an. Klicke darauf, um die Aufzeichnung anzuhalten oder zu beenden. Sie endet automatisch, wenn der Anruf vorbei ist oder nach 2 Stunden. Sag den anderen Teilnehmenden, dass du aufzeichnest.

Deine Machine erhält den Ton in 30-Sekunden-Clips, speichert nur den Text und erstellt Notizen und Aufgaben wie bei einer Aufzeichnung mit deiner [Uhr](wear-os.md). Ohne Internetverbindung bleiben die Clips auf deinem Computer. Nur du kannst sie lesen. Sobald wieder eine Verbindung besteht, werden sie übertragen. Eine Aufzeichnung wird immer nur an die Machine gesendet, bei der du angemeldet warst, als du sie erstellt hast.

Die Benachrichtigungen der App richten sich nach der Spalte **Desktop** unter **Einstellungen** > **Benachrichtigungen** im Dashboard. Weitere Infos findest du unter [Benachrichtigungen](notifications.md).
