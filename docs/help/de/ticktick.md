---
title: TickTick
area: connections
summary: Importiere deine TickTick-Aufgaben und halte sie mit deinen Aufgaben synchron.
covers: connector:ticktick
code: connectors/ticktick.py, task_sync.py, machine/app/task_sync.py
site: Sign in with TickTick
translated: b35692075fbbf8bc
---
## TickTick verbinden

Wähle unter **Verbindungen** erst **+ Hinzufügen** und dann **TickTick**. Wähle **Mit TickTick anmelden**, falls diese Option verfügbar ist. Öffne andernfalls in TickTick **Einstellungen**, dann **Konto** und anschließend **API Token**. Kopiere den Token und füge ihn in The Machine ein. Wähle **Weitere hinzufügen**, um ein anderes Konto hinzuzufügen. The Machine lehnt eine Anmeldung ab, wenn sie bereits mit einem verbundenen Konto verknüpft ist.

Wenn TickTick für deine Anmeldung ein Ablaufdatum festlegt, wirst du eine Woche vor Ablauf der Verbindung aufgefordert, sie erneut herzustellen. Melde dich mit demselben TickTick-Konto wieder an. Kann The Machine nicht bestätigen, dass es dasselbe Konto ist, behält sie die alte Anmeldung bei und fordert dich stattdessen auf, ein weiteres Konto hinzuzufügen.

Wenn The Machine deine selbst eingerichtete TickTick-Verbindung übernommen hat, liest sie weiterhin nur Aufgaben. Aktiviere **Aufgaben hinzufügen und abschließen** oder stelle die Verbindung erneut her, damit Änderungen synchronisiert werden.

Wenn du TickTick trennst, löscht The Machine die gespeicherte Anmeldung und bittet TickTick, sie zu widerrufen. Ein eingefügter API-Token bleibt bei TickTick gültig, bis du ihn dort ersetzt.

## Was übernommen wird

The Machine liest offene Aufgaben in deinen eigenen Projekten und im Posteingang, auch Aufgaben ohne Datum. Geteilte Projekte, Aufgaben, die anderen zugewiesen sind, und Notizen werden nicht übernommen. Kopien von Aufgaben aus The Machine werden nicht wieder als neue Aufgaben importiert.

Eine Aufgabe, die heute oder innerhalb der letzten zwei Wochen fällig ist, wird zu einer Aufgabe in The Machine. Das gilt auch für eine Aufgabe, die nach der ersten Prüfung neu entdeckt wird. TickTick teilt The Machine nicht mit, wann eine Aufgabe erstellt wurde. Deshalb kann The Machine nicht erkennen, welche undatierten Aufgaben schon vor dem Verbinden neu waren.

## Was zurücksynchronisiert wird

Wenn **Aufgaben hinzufügen und abschließen** aktiviert ist, werden von deinen übrigen Aufgaben Kopien in **Arbeit - The Machine** oder **Privat - The Machine** erstellt. Eine Kopie enthält den Titel, das Datum und, falls verfügbar, einen Link zurück zur Aufgabe. The Machine löscht niemals etwas in TickTick.

„Erledigt“, „Nicht nötig“ und das Wiedereröffnen werden synchronisiert, sofern TickTick diese Aktionen unterstützt. Änderungen am Titel oder Datum in TickTick werden auf die Aufgabe in The Machine übertragen. Wenn du eine Kopie aufschiebst, wird ihr Fälligkeitsdatum verschoben. Startdatum, Zeitzone und Einstellung für ganztägige Aufgaben bleiben unverändert. Wenn die Aufgabe zurückkommt, gilt wieder ihr vorheriges Fälligkeitsdatum, sofern du es nicht in TickTick geändert hast.

Wenn du deine eigene Aufgabe in TickTick löschst, bleibt die Aufgabe hier erhalten und ihre Verknüpfung wird aufgehoben. Wenn du eine Kopie löschst, kann die Aufgabe in The Machine als „Nicht nötig“ markiert werden, sofern The Machine den Löschvorgang bestätigen kann. Kann sie nicht erkennen, ob eine Aufgabe gelöscht oder nur nicht mehr sichtbar ist, bleibt die Aufgabe unverändert.

Wenn eine Aufgabe in ein anderes privates Projekt verschoben wird, bleibt ihre Verknüpfung erhalten, sofern The Machine die Verschiebung erkennt. Wenn du ein Projekt archivierst, werden die Verknüpfungen pausiert, bis du das Projekt wiederherstellst. Wird ein Projekt geteilt, verfolgt The Machine die darin enthaltenen Aufgaben nicht mehr.

## Was The Machine in TickTick nicht tun kann

The Machine kann Kopien innerhalb eines Projekts sortieren, aber TickTick lässt sie nicht in Abschnitte verschieben. Die Prüfungen finden etwa alle fünf Minuten statt. Wenn eine Prüfung nur einen Teil des Verlaufs zurückgibt, rät The Machine nicht, welche Aufgaben erledigt oder gelöscht wurden.

Bei einer wiederkehrenden Aufgabe wartet The Machine, bis du „Erledigt“ nicht mehr rückgängig machen kannst, bevor sie diesen Durchgang in TickTick abschließt. Die Serie wird dadurch nicht beendet. TickTick lässt The Machine nicht zu, einen abgeschlossenen Durchgang rückgängig zu machen oder ihn immer dem nächsten Durchgang zuzuordnen.

Die Browsererweiterung „Aufgaben“ von The Machine fügt TickTick keine Schaltflächen hinzu.
