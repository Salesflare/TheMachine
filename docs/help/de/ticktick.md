---
title: TickTick
area: connections
summary: Importiere deine TickTick-Aufgaben und halte sie mit deinen Aufgaben in The Machine auf dem Laufenden.
covers: connector:ticktick
code: connectors/ticktick.py, machine/todos/task_sync.py, machine/app/task_sync.py
site: Sign in with TickTick
translated: 09ba3d17b03bb4af
---
## TickTick verbinden

Öffne unter **Verbindungen** den Bereich **Projekte und Aufgaben** und dann **TickTick**. Wähle **Mit TickTick anmelden**, falls diese Option verfügbar ist. Öffne alternativ in TickTick **Einstellungen**, dann **Konto** und anschließend **API-Token**. Kopiere den Token und füge ihn in The Machine ein. Für ein anderes Konto wählst du **Weitere hinzufügen**. The Machine lehnt Anmeldeversuche ab, wenn sie erkennt, dass das Konto bereits verbunden ist.

Wenn TickTick für deine Anmeldung ein Ablaufdatum festlegt, fordert dich die Verbindung eine Woche vor Ablauf dazu auf, sie erneut herzustellen. Melde dich wieder mit demselben TickTick-Konto an. Kann The Machine nicht bestätigen, dass es dasselbe Konto ist, behält sie die bisherige Anmeldung bei und fordert dich auf, stattdessen ein weiteres Konto hinzuzufügen.

Wenn The Machine deine selbst eingerichtete TickTick-Verbindung übernommen hat, liest sie weiterhin nur Aufgaben. Aktiviere **Aufgaben hinzufügen und abschließen** oder stelle die Verbindung erneut her, um Änderungen zurückzusynchronisieren.

Wenn du TickTick trennst, löscht The Machine die gespeicherte Anmeldung und bittet TickTick, sie zu widerrufen. Ein eingefügter API-Token bleibt in TickTick gültig, bis du ihn dort ersetzt.

## Was übernommen wird

The Machine liest offene Aufgaben in deinen eigenen Projekten und im Posteingang, auch Aufgaben ohne Datum. Geteilte Projekte, Aufgaben, die anderen zugewiesen sind, und Notizen werden nicht übernommen. Die Kopien von The Machine werden nicht als neue Aufgaben zurückgespielt.

Eine Aufgabe, die heute oder in den letzten zwei Wochen fällig ist, wird zu einer Aufgabe in The Machine. Das gilt auch für eine neu entdeckte Aufgabe nach der ersten Prüfung.

Wenn du eine Aufgabe in TickTick abhaken, wird die verknüpfte Aufgabe in der Regel innerhalb von ein bis zwei Minuten abgeschlossen, auch bei wiederkehrenden Aufgaben. Wenn du das Datum einer wiederkehrenden Aufgabe verschiebst oder sie überspringst, ohne sie abzuhaken, ändert sich nur das Datum.

## Was zurückgespielt wird

Wenn **Aufgaben hinzufügen und abschließen** aktiviert ist, erhalten deine übrigen Aufgaben Kopien in **Work - The Machine** oder **Personal - The Machine**. Eine Kopie enthält den Titel, das Datum und, falls verfügbar, einen Link zurück. The Machine löscht niemals etwas in TickTick.

„Erledigt“, „Nicht nötig“ und das Wiederöffnen werden synchronisiert, sofern TickTick dies unterstützt. Wenn du eine Aufgabe in TickTick umbenennst oder ihr Datum änderst, wird die Änderung in The Machine übernommen. Wenn du eine Kopie zurückstellst, wird ihr Fälligkeitsdatum verschoben. Startdatum, Zeitzone und Ganztägig-Einstellung bleiben unverändert. Wird sie zurückgespielt, gilt wieder ihr vorheriges Fälligkeitsdatum, sofern du es nicht in TickTick geändert hast.

Wenn du deine eigene Aufgabe in TickTick löschst, bleibt sie hier erhalten und ihre Verknüpfung wird aufgehoben. Wenn du eine Kopie löschst, kann die Aufgabe auf „Nicht nötig“ gesetzt werden, sofern The Machine die Löschung bestätigen kann. Kann sie nicht feststellen, ob eine Aufgabe gelöscht oder aus der Ansicht verschoben wurde, lässt sie die Aufgabe unverändert.

Wenn eine Aufgabe in ein anderes privates Projekt verschoben wird, bleibt ihre Verknüpfung erhalten, sobald The Machine die Verschiebung erkennt. Beim Archivieren eines Projekts werden die Verknüpfungen pausiert, bis du das Projekt wiederherstellst. Wird ein Projekt geteilt, verfolgt The Machine die darin enthaltenen Aufgaben nicht mehr.

## Was The Machine in TickTick nicht kann

The Machine kann Kopien in einem Projekt sortieren, aber TickTick lässt sie nicht in Abschnitte verschieben. Vollständige Prüfungen finden etwa alle fünf Minuten statt. Kann eine Prüfung nicht bestätigen, was mit einer Aufgabe passiert ist, lässt The Machine sie unverändert.

Bei einer wiederkehrenden Aufgabe wartet The Machine, bis du „Erledigt“ nicht mehr rückgängig machen kannst, bevor sie diesen Durchlauf in TickTick abschließt. Die Serie wird dadurch nicht beendet. TickTick lässt The Machine einen abgeschlossenen Durchlauf nicht rückgängig machen. Könnte ein abgeschlossener Durchlauf zu mehr als einer Serie gehören, lässt The Machine die Aufgabe unverändert, sofern das vorherige Fälligkeitsdatum keine eindeutige Zuordnung ermöglicht.

Die Browsererweiterung The Machine: Tasks fügt TickTick keine Schaltflächen hinzu.
