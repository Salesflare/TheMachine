---
title: Probleme auf deinem Computer
area: troubleshooting
summary: Deine Machine liest die Protokolle ihres Computers und informiert dich über echte Probleme, ihre Ursache und eine Lösung. Eine Lösung wird nur ausgeführt, wenn du auf **Ausführen** tippst.
covers: computer-logs
code: machine/system_logs.py, machine/sources/gateway.py, onboarding.py
keywords: logs, journal, journalctl, crash, coredump, systemd, Hyprland, Omarchy, bar
order: 3
translated: 66d4ade9c371d949
---
## Was sie liest

Unter Linux mit systemd liest deine Machine das Protokoll deiner eigenen Benutzersitzung: deine eigenen Dienste und die Absturzberichte deiner eigenen Programme. Unter Omarchy prüft sie außerdem Hyprland und die Leiste. Sie liest niemals das Protokoll des gesamten Systems und fordert keinen zusätzlichen Zugriff an.

Sie liest, welcher Dienst angehalten wurde, wie er beendet wurde und welches Programm abgestürzt ist. Nicht den Inhalt einzelner Protokollzeilen. So werden keine Protokolltexte gespeichert oder von deinem Computer übertragen.

## Was als Problem gilt

Ein Dienst, der immer wieder neu startet, mehrmals an einem Tag fehlgeschlagen ist oder ausgefallen bleibt, ein Dienst, dem der Speicher ausgegangen ist, und ein abgestürztes Programm. Unter Omarchy zählen auch Abstürze von Hyprland oder der Leiste sowie Fehler in deinen Hyprland-Einstellungen dazu.

Ein einzelner Neustart oder ein einzelner fehlgeschlagener Lauf ist normal und bleibt unerwähnt. Dasselbe gilt für einen Dienst, der ein paar Mal fehlgeschlagen ist und danach wieder einwandfrei lief, zum Beispiel wenn er wegen eines Netzwerkausfalls abbrach und wieder anlief. Auch ein fehlgeschlagener Dienst, den nichts zu starten versucht, bleibt unerwähnt: etwa ein Dienst, der nicht aktiviert ist und den kein anderer Dienst und kein Timer startet.

Ein Job, der nur von einem Timer gestartet wird, gilt nicht als ausgefallen, solange er auf den nächsten geplanten Lauf wartet. Eine Aufgabe wird erstellt, wenn der Job zweimal hintereinander oder dreimal an einem Tag fehlschlägt. Ein späterer erfolgreicher Lauf schließt die Aufgabe, auch wenn der Job zwischen den Läufen inaktiv ist.

Browser, die von Tests und Agenten gesteuert werden (headless, Playwright, Puppeteer, CI), bleiben unerwähnt. Dasselbe gilt für ein Programm, das angehalten wird, während sein Dienst gestoppt oder neu gestartet wird. Auch Entwicklerläufe bleiben unerwähnt: was ein Coding-Agent ausführt, Tests und Programme aus einem temporären Ordner oder Cache-Ordner. Bei einem Programm, das immer wieder abstürzt, wird eine einzelne Aufgabe erstellt, die angibt, wie oft und wann das passiert ist.

Ein Skript wird mit seinem eigenen Namen aufgeführt, zum Beispiel backup.py, nicht als python3 oder node. Ein Dienst, den deine Machine für eine deiner Verbindungen ausführt, wird nach dieser Verbindung benannt, zum Beispiel Signal.

## Was du bekommst

Eine Aufgabe, die in einfachen Worten erklärt, was passiert ist, warum es wichtig ist und was du tun kannst. Die Befehle, die den Grund zeigen, findest du unter **Mehr anzeigen**. Bei einem Dienst, der immer wieder neu startet, untersucht der Chat das für dich. Frag im Chat danach, und The Machine untersucht es. Änderungen nimmt sie erst nach deinem OK vor, genauso wie bei **Ausführen**.

Wenn es eine sichere Lösung gibt, enthält die Aufgabe die Option **Ausführen**. Bei einem deiner Dienste, der ausgefallen bleibt, startet sie ihn erneut. Unter Omarchy bringt sie außerdem die Leiste wieder zum Laufen. **Ausführen** führt nur diesen Befehl aus. Das Ergebnis wird im Chat der Aufgabe angezeigt. Die eigenen Dienste von The Machine und das OpenClaw Gateway fasst sie niemals an.

Für dasselbe Problem wird höchstens alle zwei Wochen eine Aufgabe erstellt, und nie, solange die entsprechende Aufgabe noch offen ist. Pro Tag werden höchstens zwei neue Aufgaben erstellt. Eine Aufgabe zu einem ausgefallenen Dienst wird bei der nächsten Machine-Integritätsprüfung geschlossen, sobald der Dienst wieder läuft oder der Eintrag bereinigt wurde.

Bei einem weiterhin laufenden Dienst wird eine Aufgabe zu früheren Fehlern oder Neustarts geschlossen, sobald der Dienst mindestens 30 Minuten lang einwandfrei gelaufen ist. Eine Aufgabe zu früheren Fehlern bleibt offen, solange ihr Chat verwendet wird.

## Im Terminal

`assistant doctor` listet dieselben Probleme aus den letzten 24 Stunden auf.

## Andere Computer

Unter macOS und Windows sowie auf Computern ohne systemd liest sie nichts und weist in `assistant doctor` darauf hin.

Bei einer gehosteten Machine sorgen wir dafür, dass der Server läuft. Probleme damit meldet sie dem Team von The Machine und nicht dir als Aufgaben.

## Deaktivieren

Setze `"computer_logs": false` in config.json und starte den Dienst neu.
