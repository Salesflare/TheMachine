---
title: Probleme auf deinem Computer
area: troubleshooting
summary: Deine Machine liest die Systemprotokolle deines Computers und informiert dich über echte Probleme, ihre Ursache und eine Lösung. Eine Lösung wird nur ausgeführt, wenn du auf **„Ausführen“** tippst.
covers: computer-logs
code: machine/system_logs.py, machine/sources/gateway.py, onboarding.py
keywords: logs, journal, journalctl, crash, coredump, systemd, Hyprland, Omarchy, bar
order: 3
translated: 527cddec92cef746
---
## Was sie liest

Unter Linux mit systemd liest deine Machine die Protokolle deiner eigenen Benutzersitzung: die deiner eigenen Dienste und die Absturzberichte deiner eigenen Programme. Unter Omarchy prüft sie außerdem Hyprland und die Leiste. Sie liest nie die Protokolle des gesamten Systems und fordert nie mehr Zugriffsrechte an.

Sie liest, welcher Dienst angehalten wurde, wie er beendet wurde und welches Programm abgestürzt ist. Nie, was in einer Protokollzeile steht. Daher werden keine Protokolltexte gespeichert oder von deinem Computer übertragen.

## Was als Problem gilt

Ein Dienst, der immer wieder neu startet, mehrmals an einem Tag fehlgeschlagen ist oder nicht mehr läuft, ein Dienst, dem der Speicher ausgegangen ist, und ein abgestürztes Programm. Unter Omarchy außerdem ein Absturz von Hyprland oder der Leiste sowie Fehler in deinen Hyprland-Einstellungen.

Ein einzelner Neustart oder ein einzelner fehlgeschlagener Lauf ist normal und bleibt ungemeldet. Das gilt auch für einen Dienst, der ein paar Mal fehlgeschlagen ist und danach wieder problemlos lief, sowie für einen fehlgeschlagenen Dienst, den nichts starten soll: einen, der nicht aktiviert ist und auch von keinem anderen Dienst oder Timer gestartet wird.

Von Tests und Agenten gesteuerte Browser (headless, Playwright, Puppeteer, CI) bleiben ungemeldet. Das gilt auch für ein Programm, das angehalten wird, während sein Dienst gestoppt oder neu gestartet wird. Entwicklerprozesse bleiben ebenfalls ungemeldet: Programme, die ein Programmieragent ausführt, Tests und Programme, die aus einem temporären Ordner oder Cache-Ordner gestartet werden. Ein Programm, das immer wieder abstürzt, erstellt eine Aufgabe mit Angaben dazu, wie oft und wann es abgestürzt ist.

Ein Skript wird unter seinem eigenen Namen aufgeführt, zum Beispiel backup.py, nicht unter python3 oder node. Ein Dienst, den deine Machine für eine deiner Verbindungen ausführt, wird nach dieser Verbindung benannt, zum Beispiel Signal.

## Was du bekommst

Eine Aufgabe, die in einfachen Worten erklärt, was passiert ist, warum es wichtig ist und was du tun kannst. Die Befehle, die den Grund zeigen, findest du unter **„Mehr anzeigen“**. Bei einem Dienst, der immer wieder neu startet, untersucht der Chat das für dich. Frag im Chat danach, und The Machine schaut sich das an. Änderungen werden erst mit deinem OK vorgenommen, auch bei **„Ausführen“**.

Wenn es eine sichere Lösung gibt, enthält die Aufgabe die Option **„Ausführen“**. Läuft einer deiner Dienste nicht mehr, wird er damit neu gestartet. Unter Omarchy wird die Leiste wiederhergestellt. **„Ausführen“** führt nur diesen Befehl aus. Das Ergebnis erscheint im Chat der Aufgabe. Die eigenen Dienste von The Machine und das OpenClaw Gateway werden nie verändert.

Dasselbe Problem erstellt höchstens alle zwei Wochen eine Aufgabe, und nie, solange die Aufgabe noch offen ist. Pro Tag werden höchstens zwei neue Aufgaben erstellt. Eine Aufgabe zu einem ausgefallenen Dienst wird automatisch geschlossen, sobald der Dienst wieder läuft oder der Fehler behoben ist.

## In einem Terminal

`assistant doctor` listet dieselben Probleme der letzten 24 Stunden auf.

## Andere Computer

Unter macOS und Windows sowie auf Computern ohne systemd wird nichts gelesen. Das steht auch in `assistant doctor`.

Bei einer gehosteten Machine kümmern wir uns darum, dass der Server läuft. Probleme damit gehen an das Team von The Machine und nicht als Aufgaben an dich.

## Ausschalten

Setze `"computer_logs": false` in config.json und starte den Dienst neu.
