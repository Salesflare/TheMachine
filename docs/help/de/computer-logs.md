---
title: Probleme auf deinem Computer
area: troubleshooting
summary: Deine Machine liest ihre eigenen Computerprotokolle und weist dich mit Ursache und Lösung auf echte Probleme hin. Eine Lösung wird nur ausgeführt, wenn du auf „Ausführen“ tippst.
covers: computer-logs
code: machine/system_logs.py, machine/sources/gateway.py, onboarding.py
keywords: logs, journal, journalctl, crash, coredump, systemd, Hyprland, Omarchy, bar
order: 3
translated: 7a1bf9b097359e17
---
## Was sie liest

Unter Linux mit systemd liest deine Machine das Protokoll deiner eigenen Benutzersitzung: deine eigenen Dienste und die Absturzberichte deiner eigenen Programme. Unter Omarchy prüft sie außerdem Hyprland und die Leiste. Sie liest niemals das Protokoll des gesamten Systems und fordert keine zusätzlichen Zugriffsrechte an.

Sie liest, welcher Dienst angehalten wurde, wie er beendet wurde und welches Programm abgestürzt ist. Aber niemals den Inhalt einer Protokollzeile. So werden keine Protokolltexte gespeichert oder von deinem Computer übertragen.

## Was als Problem gilt

Ein Dienst, der immer wieder neu startet, mehrmals am Tag fehlschlägt oder nicht mehr läuft, ein Dienst, dem der Speicher ausgegangen ist, und ein abgestürztes Programm. Unter Omarchy außerdem ein Absturz von Hyprland oder der Leiste sowie Fehler in deinen Hyprland-Einstellungen.

Ein einzelner Neustart oder ein einzelner fehlgeschlagener Lauf ist normal und bleibt unerwähnt. Das gilt auch für einen Dienst, der ein paar Mal fehlschlägt und danach wieder normal läuft, etwa wenn er wegen eines Netzwerkausfalls unterbrochen wurde und anschließend wieder lief. Unerwähnt bleibt auch ein fehlgeschlagener Dienst, der von nichts benötigt wird: Er ist nicht aktiviert und wird von keinem anderen Dienst oder Timer gestartet.

Ein Job, der nur von einem Timer gestartet wird, gilt nicht als ausgefallen, während er auf den nächsten geplanten Lauf wartet. Eine Aufgabe erscheint, wenn der Job zweimal hintereinander oder dreimal an einem Tag fehlschlägt. Ein späterer erfolgreicher Lauf schließt die Aufgabe, auch wenn der Job zwischen den Läufen inaktiv ist.

Browser, die von Tests und Agenten gesteuert werden (headless, Playwright, Puppeteer, CI), bleiben unerwähnt. Das gilt auch für ein Programm, das beendet wird, während sein Dienst angehalten oder neu gestartet wird. Unerwähnt bleiben auch Entwicklungsläufe: Was ein Programmieragent ausführt, Tests und Programme, die aus einem temporären Ordner oder einem Cache-Ordner gestartet werden. Stürzt ein Programm immer wieder ab, wird eine einzige Aufgabe erstellt, in der steht, wie oft und wann das passiert ist.

Ein Skript wird unter seinem eigenen Namen aufgeführt, zum Beispiel machine/backup/core.py, nicht unter python3 oder node. Ein Dienst, den deine Machine für eine deiner Verbindungen ausführt, wird nach der Verbindung benannt, zum Beispiel Signal.

## Was du bekommst

Eine Aufgabe, die in einfachen Worten erklärt, was passiert ist, warum es wichtig ist und was du tun kannst. Die Befehle, die den Grund anzeigen, findest du unter **„Mehr anzeigen“**. Bei einem Dienst, der immer wieder neu startet, untersucht der Chat das für dich. Frag im Chat danach, dann schaut The Machine sich das an. Änderungen werden erst nach deiner Bestätigung ausgeführt, auch bei **„Ausführen“**.

Wenn es eine sichere Lösung gibt, enthält die Aufgabe die Schaltfläche **„Ausführen“**. Läuft einer deiner Dienste nicht mehr, startet sie ihn damit erneut. Unter Omarchy bringt sie außerdem die Leiste zurück. **„Ausführen“** führt nur diesen Befehl aus. Das Ergebnis erscheint im Chat der Aufgabe. Die eigenen Dienste von The Machine und das OpenClaw Gateway werden dabei nie verändert.

Für dasselbe Problem wird höchstens alle zwei Wochen eine Aufgabe erstellt, und nie, solange die entsprechende Aufgabe noch offen ist. Pro Tag werden höchstens zwei neue Aufgaben erstellt. Eine Aufgabe zu einem ausgefallenen Dienst wird bei der nächsten Zustandsprüfung deiner Machine geschlossen, sobald der Dienst wieder läuft oder bereinigt wurde.

Bei einem Dienst, der weiterläuft, wird eine Aufgabe zu früheren Fehlern oder Neustarts geschlossen, sobald der Dienst mindestens 30 Minuten störungsfrei gelaufen ist. Eine Aufgabe zu früheren Fehlern bleibt offen, solange der Chat dazu verwendet wird.

## Im Terminal

`assistant doctor` listet dieselben Probleme aus dem letzten Tag auf.

## Andere Computer

Unter macOS, Windows und auf Computern ohne systemd liest sie nichts und weist in `assistant doctor` darauf hin.

Bei einer gehosteten Machine kümmern wir uns darum, dass der Server läuft. Probleme werden an das Team von The Machine weitergeleitet und nicht als Aufgaben an dich.

## Ausschalten

Setze `"computer_logs": false` in config.json und starte den Dienst neu.
