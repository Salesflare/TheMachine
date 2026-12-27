---
title: Probleme auf deinem Computer
area: troubleshooting
summary: Deine Machine liest die Protokolle ihres Computers und meldet echte Probleme mit Ursache und Lösung. Eine Lösung wird erst ausgeführt, wenn du auf **Ausführen** tippst.
covers: computer-logs
code: machine/system_logs.py, machine/sources/gateway.py, onboarding.py
keywords: logs, journal, journalctl, crash, coredump, systemd, Hyprland, Omarchy, bar
order: 3
translated: 4db69f6f57a21bea
---
## Was sie liest

Unter Linux mit systemd liest deine Machine das Protokoll deiner eigenen Benutzersitzung: deine eigenen Dienste und die Absturzberichte deiner eigenen Programme. Unter Omarchy prüft sie außerdem Hyprland und die Leiste. Sie liest nie das Protokoll des gesamten Systems und fordert nie mehr Zugriff an.

Sie liest, welcher Dienst angehalten wurde, wie er beendet wurde und welches Programm abgestürzt ist. Den Inhalt einzelner Protokollzeilen liest sie nie. Daher werden keine Protokolltexte gespeichert oder verlassen deinen Computer.

## Was als Problem gilt

Ein Dienst, der ständig neu startet, mehrmals an einem Tag fehlgeschlagen ist oder weiterhin nicht läuft, ein Dienst, dem der Speicher ausgegangen ist, und ein abgestürztes Programm. Unter Omarchy zählen auch Abstürze von Hyprland oder der Leiste sowie Fehler in deinen Hyprland-Einstellungen dazu.

Ein einzelner Neustart oder ein einzelner fehlgeschlagener Start ist normal und bleibt unbemerkt. Dasselbe gilt für einen Dienst, der einige Male fehlgeschlagen ist oder dem der Speicher ausgegangen ist, der danach aber wieder normal lief. Dazu gehört auch ein Dienst, der wegen eines Netzwerkabbruchs ausgefallen und wieder gestartet ist, sowie ein fehlgeschlagener Dienst, dessen Start niemand anfordert: Er ist nicht aktiviert und wird von keinem anderen Dienst oder Timer gestartet.

Ein Auftrag, der nur von einem Timer gestartet wird, gilt nicht als ausgefallen, während er auf den nächsten geplanten Start wartet. Eine Aufgabe wird erstellt, wenn er zweimal hintereinander oder dreimal an einem Tag fehlschlägt. Ein späterer erfolgreicher Start schließt die Aufgabe, auch wenn der Auftrag zwischen den Starts inaktiv ist.

Browser, die von Tests und Agents gesteuert werden (headless, Playwright, Puppeteer, CI), bleiben unbemerkt. Dasselbe gilt für ein Programm, das beendet wird, während sein Dienst angehalten oder neu gestartet wird. Entwicklerläufe bleiben ebenfalls unbemerkt: Was ein Coding-Agent ausführt, Tests und Programme, die aus einem temporären Ordner oder Cache-Ordner gestartet werden. Stürzt ein Programm immer wieder ab, wird dafür eine Aufgabe erstellt, die angibt, wie oft und wann das passiert ist.

Ein Skript wird unter seinem eigenen Namen aufgeführt, etwa machine/backup/core.py, nicht als python3 oder node. Ein Dienst, den deine Machine für eine deiner Verbindungen ausführt, wird nach der Verbindung benannt, etwa Signal.

## Was du bekommst

Eine Aufgabe beschreibt in einfachen Worten, was passiert ist, warum es wichtig ist und was du tun kannst. Die Befehle, die den Grund zeigen, findest du unter **Mehr anzeigen**. Bei einem Dienst, der ständig neu startet, untersucht der Chat das für dich. Frag im Chat dazu nach, dann untersucht The Machine das. Alles, was sie ändert, wartet auf dein OK, genau wie bei **Ausführen**.

Gibt es eine sichere Lösung, enthält die Aufgabe **Ausführen**. Bei einem deiner Dienste, der nicht mehr läuft, startet die Funktion ihn erneut. Unter Omarchy startet sie die Leiste neu. **Ausführen** führt nur diesen Befehl aus. Das Ergebnis erscheint im Chat der Aufgabe. Die Funktion ändert nie etwas an den eigenen Diensten von The Machine oder an einem OpenClaw Gateway, falls du einen hast.

Sag mit **Nicht nötig**, warum die Aufgabe nicht gebraucht wird. Deine Auswahl gilt auch beim nächsten Mal: „Keine Aufgabe, wenn ich nichts dagegen tun kann“ sorgt dafür, dass diese Art von Problem für diesen Dienst oder für alle Dienste ungemeldet bleibt, je nachdem, was du damit meinst. Ein Dienst, der weiterhin nicht funktioniert, wird trotzdem gemeldet, außer du sagst, dass du das auch nicht möchtest. Unter **Erkenntnisse** siehst du, was gespeichert wurde. Wenn du dort etwas vergisst, werden diese Aufgaben wieder angezeigt.

Dasselbe Problem führt höchstens alle zwei Wochen zu einer Aufgabe und nie, solange die dazugehörige Aufgabe noch offen ist. Es gibt höchstens zwei neue Aufgaben pro Tag. Eine Aufgabe zu einem ausgefallenen Dienst wird bei der nächsten Machine-Zustandsprüfung geschlossen, sobald der Dienst wieder läuft oder der Fehler behoben ist.

Bei einem Dienst, der weiterläuft, wird eine Aufgabe zu früheren Fehlern, Neustarts oder Speicherproblemen geschlossen, sobald der Dienst mindestens 30 Minuten lang normal gelaufen ist. Eine Aufgabe zu früheren Fehlern bleibt offen, solange der Chat dazu verwendet wird.

## Im Terminal

`assistant doctor` listet dieselben Probleme aus dem letzten Tag auf.

## Andere Computer

Unter macOS, Windows und auf Computern ohne systemd liest sie nichts. Das steht auch in `assistant doctor`.

Bei einer gehosteten Machine kümmern wir uns darum, dass der Server läuft. Seine Probleme werden an das Team von The Machine gemeldet und nicht als Aufgaben an dich.

## Ausschalten

Setze `"computer_logs": false` in config.json und starte den Dienst neu.
