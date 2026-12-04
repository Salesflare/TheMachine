---
title: Probleme auf deinem Computer
area: troubleshooting
summary: Deine Machine liest die Systemprotokolle ihres Computers und informiert dich über echte Probleme samt Ursache und Lösung. Eine Lösung wird nur ausgeführt, wenn du auf **„Ausführen“** tippst.
covers: computer-logs
code: machine/system_logs.py, machine/sources/gateway.py, onboarding.py
keywords: logs, journal, journalctl, crash, coredump, systemd, Hyprland, Omarchy, bar
order: 3
translated: 00dbdbaa6b4518f3
---
## Was sie liest

Unter Linux mit systemd liest deine Machine das Protokoll deiner eigenen Benutzersitzung: die Protokolle deiner eigenen Dienste und die Absturzberichte deiner eigenen Programme. Unter Omarchy prüft sie auch Hyprland und die Leiste. Sie liest nie das Protokoll des gesamten Systems und fordert nie mehr Zugriffsrechte an.

Sie liest, welcher Dienst angehalten wurde, wie er beendet wurde und welches Programm abgestürzt ist. Den Inhalt einzelner Protokollzeilen liest sie nie. So werden keine Protokolltexte gespeichert oder verlassen deinen Computer.

## Was als Problem gilt

Ein Dienst, der immer wieder neu startet, mehrmals am Tag fehlschlägt oder nicht mehr läuft, ein Dienst, dem der Speicher ausgegangen ist, und ein abgestürztes Programm. Unter Omarchy zählen auch Abstürze von Hyprland oder der Leiste sowie Fehler in deinen Hyprland-Einstellungen dazu.

Ein einzelner Neustart oder ein einzelner fehlgeschlagener Lauf ist normal und wird nicht gemeldet. Das gilt auch für einen Dienst, der ein paar Mal fehlschlägt und dann wieder normal läuft, etwa wenn er wegen eines Netzwerkausfalls unterbrochen wurde und danach wieder verfügbar ist. Ebenfalls nicht gemeldet wird ein fehlgeschlagener Dienst, dessen Start niemand anfordert: ein Dienst, der nicht aktiviert ist und auch nicht von einem anderen Dienst oder Timer gestartet wird.

Browser, die von Tests und Agents gesteuert werden (headless, Playwright, Puppeteer, CI), werden nicht gemeldet. Das gilt auch für ein Programm, das beendet wird, während sein Dienst angehalten oder neu gestartet wird. Entwicklerläufe werden ebenfalls nicht gemeldet: was ein Coding-Agent ausführt, Tests und Programme, die aus einem temporären Ordner oder Cache-Ordner gestartet werden. Ein Programm, das immer wieder abstürzt, erstellt eine Aufgabe mit Angaben dazu, wie oft und wann es passiert ist.

Ein Skript wird unter seinem eigenen Namen aufgeführt, zum Beispiel backup.py, nicht unter python3 oder node. Ein Dienst, den deine Machine für eine deiner Verbindungen ausführt, wird nach der Verbindung benannt, zum Beispiel Signal.

## Was du bekommst

Eine Aufgabe, die in einfachen Worten erklärt, was passiert ist, warum es wichtig ist und was du tun kannst. Die Befehle, die den Grund zeigen, findest du unter **„Mehr anzeigen“**. Bei einem Dienst, der immer wieder neu startet, untersucht der Chat der Aufgabe die Ursache für dich. Frag im Chat danach, und The Machine untersucht sie. Alles, was sie ändert, geschieht erst nach deinem OK, genau wie bei **„Ausführen“**.

Wenn es eine sichere Lösung gibt, enthält die Aufgabe die Schaltfläche **„Ausführen“**. Bei einem deiner Dienste, der nicht mehr läuft, startet sie ihn erneut. Unter Omarchy bringt sie außerdem die Leiste zurück. **„Ausführen“** führt nur diesen Befehl aus. Das Ergebnis wird im Chat der Aufgabe angezeigt. Die eigenen Dienste von The Machine und das OpenClaw Gateway rührt sie nie an.

Für dasselbe Problem gibt es höchstens alle zwei Wochen eine Aufgabe, und nie, solange die vorherige noch offen ist. Pro Tag gibt es höchstens zwei neue Aufgaben. Eine Aufgabe zu einem Dienst, der nicht läuft, wird automatisch geschlossen, sobald der Dienst wieder läuft oder das Problem behoben ist. Eine Aufgabe zu einem Dienst, der immer wieder fehlschlägt oder neu startet, wird automatisch geschlossen, sobald er 30 Minuten lang normal gelaufen ist, es sei denn, du chattest gerade darin.

## Im Terminal

`assistant doctor` listet dieselben Probleme aus den letzten 24 Stunden auf.

## Andere Computer

Unter macOS und Windows sowie auf Computern ohne systemd liest sie nichts und weist in `assistant doctor` darauf hin.

Bei einer gehosteten Machine kümmern wir uns darum, dass der Server weiterläuft. Probleme damit gehen an das Team von The Machine und werden dir nicht als Aufgaben angezeigt.

## Ausschalten

Setze `"computer_logs": false` in config.json und starte den Dienst neu.
