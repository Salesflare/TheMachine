---
title: Probleme auf deinem Computer
area: troubleshooting
summary: Deine Machine liest die Protokolle ihres Computers und nennt dir echte Probleme samt Ursache und Lösung. Eine Lösung wird nur ausgeführt, wenn du auf **„Ausführen“** tippst.
covers: computer-logs
code: machine/system_logs.py, machine/sources/gateway.py, onboarding.py
keywords: logs, journal, journalctl, crash, coredump, systemd, Hyprland, Omarchy, bar
order: 3
translated: aa3804300707a8ae
---
## Was sie liest

Unter Linux mit systemd liest deine Machine das Protokoll deiner eigenen Benutzersitzung: deine eigenen Dienste und die Absturzberichte deiner eigenen Programme. Unter Omarchy prüft sie auch Hyprland und die Leiste. Sie liest niemals das Protokoll des ganzen Systems und verlangt niemals zusätzliche Zugriffsrechte.

Sie liest, welcher Dienst angehalten wurde, wie er beendet wurde und welches Programm abgestürzt ist. Nicht aber den Inhalt einzelner Protokollzeilen. Der Text der Protokolle wird also weder gespeichert noch verlässt er deinen Computer.

## Was als Problem gilt

Ein Dienst, der immer wieder neu startet, mehrmals am Tag fehlschlägt oder dauerhaft nicht läuft, ein Dienst, dem der Speicher ausgeht, und ein abgestürztes Programm. Unter Omarchy außerdem ein Absturz von Hyprland oder der Leiste sowie Fehler in deinen Hyprland-Einstellungen.

Ein einzelner Neustart oder ein einzelner fehlgeschlagener Lauf ist normal und bleibt unbemerkt. Das gilt auch für einen Dienst, der ein paarmal fehlschlägt und danach wieder problemlos läuft, etwa weil er mit deiner Netzwerkverbindung ausfällt und wieder startet. Ebenfalls unbemerkt bleibt ein fehlgeschlagener Dienst, den niemand starten will: also ein Dienst, der nicht aktiviert ist und den auch kein anderer Dienst oder Timer startet.

Ein Job, der nur von einem Timer gestartet wird, gilt während der Wartezeit bis zum nächsten geplanten Lauf nicht als ausgefallen. Eine Aufgabe wird erstellt, wenn der Job zweimal hintereinander oder dreimal an einem Tag fehlschlägt. Ein späterer erfolgreicher Lauf schließt diese Aufgabe, auch wenn der Job zwischen den Läufen inaktiv ist.

Browser, die von Tests und Agenten gesteuert werden (headless, Playwright, Puppeteer, CI), bleiben unberücksichtigt. Das gilt auch für ein Programm, das beendet wird, während sein Dienst gestoppt oder neu gestartet wird. Entwicklungsprozesse bleiben ebenfalls unberücksichtigt: Was ein Programmieragent ausführt, Tests und Programme, die aus einem temporären Ordner oder Cache-Ordner gestartet werden. Wenn ein Programm immer wieder abstürzt, wird eine Aufgabe erstellt, die angibt, wie oft und wann das passiert ist.

Ein Skript wird unter seinem eigenen Namen aufgeführt, etwa machine/backup/core.py, nicht unter python3 oder node. Ein Dienst, den deine Machine für eine deiner Verbindungen ausführt, wird nach der Verbindung benannt, etwa Signal.

## Was du bekommst

Eine Aufgabe, die in einfachen Worten erklärt, was passiert ist, warum es wichtig ist und was du tun kannst. Die Befehle, die den Grund anzeigen, findest du unter **„Mehr anzeigen“**. Bei einem Dienst, der immer wieder neu startet, untersucht der Chat der Aufgabe das Problem für dich. Frag im Chat nach, und The Machine untersucht es. Alles, was sie ändert, wartet auf deine Zustimmung, wie bei **„Ausführen“**.

Wenn es eine sichere Lösung gibt, enthält die Aufgabe die Option **„Ausführen“**. Bei einem deiner Dienste, der dauerhaft nicht läuft, startet sie den Dienst erneut. Unter Omarchy bringt sie die Leiste wieder zurück. **„Ausführen“** führt nur diesen Befehl aus. Das Ergebnis wird im Chat der Aufgabe angezeigt. Die eigenen Dienste von The Machine oder ein OpenClaw Gateway, falls du eines hast, werden dabei niemals angefasst.

Dasselbe Problem führt höchstens alle zwei Wochen zu einer Aufgabe und niemals, solange die entsprechende Aufgabe noch offen ist. Pro Tag werden höchstens zwei neue Aufgaben erstellt. Eine Aufgabe zu einem ausgefallenen Dienst wird bei der nächsten Zustandsprüfung von Machine geschlossen, sobald der Dienst wieder läuft oder der Fehler behoben ist.

Bei einem Dienst, der weiterläuft, wird eine Aufgabe zu früheren Fehlern oder Neustarts geschlossen, sobald der Dienst mindestens 30 Minuten problemlos gelaufen ist. Eine Aufgabe zu früheren Fehlern bleibt offen, solange der Chat dazu verwendet wird.

## Im Terminal

`assistant doctor` listet dieselben Probleme aus den letzten 24 Stunden auf.

## Andere Computer

Unter macOS, Windows und auf Computern ohne systemd liest sie nichts. Das wird in `assistant doctor` angezeigt.

Bei einer gehosteten Machine kümmern wir uns um den Serverbetrieb. Probleme damit gehen an das Team von The Machine, nicht als Aufgaben an dich.

## Ausschalten

Setze `"computer_logs": false` in config.json und starte den Dienst neu.
