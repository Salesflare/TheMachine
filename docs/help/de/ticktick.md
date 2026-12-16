---
title: TickTick
area: connections
summary: Importiere deine TickTick-Aufgaben und halte sie mit deinen Aufgaben synchron.
covers: connector:ticktick
code: connectors/ticktick.py, task_sync.py, machine/app/task_sync.py
site: Sign in with TickTick
translated: 5be66ce5c5184b25
---
## TickTick verbinden

Wähle unter **Verbindungen** erst **+ Hinzufügen** und dann **TickTick**. Wähle **Mit TickTick anmelden**, falls diese Option verfügbar ist. Oder öffne in TickTick **Einstellungen**, dann **Konto** und anschließend **API-Token**. Kopiere den Token und füge ihn in The Machine ein. Wähle **Weitere hinzufügen**, um ein anderes Konto hinzuzufügen. The Machine lehnt Anmeldungen ab, die sie als bereits verbunden erkennt.

Wenn TickTick für deine Anmeldung ein Ablaufdatum festlegt, bittet dich die Verbindung eine Woche vor Ablauf, sie wiederherzustellen. Melde dich wieder mit demselben TickTick-Konto an. Wenn The Machine nicht bestätigen kann, dass es dasselbe Konto ist, behält sie die alte Anmeldung bei und bittet dich stattdessen, ein weiteres Konto hinzuzufügen.

Wenn The Machine deine selbst erstellte TickTick-Verbindung übernommen hat, liest sie weiterhin nur Aufgaben. Aktiviere **Aufgaben hinzufügen und abschließen** oder verbinde TickTick erneut, um Änderungen zurückzusynchronisieren.

Wenn du TickTick trennst, löscht The Machine die gespeicherte Anmeldung und bittet TickTick, sie zu widerrufen. Ein eingefügter API-Token bleibt in TickTick gültig, bis du ihn dort ersetzt.

## Was übernommen wird

The Machine liest offene Aufgaben in deinen eigenen Projekten und im Posteingang, auch Aufgaben ohne Datum. Geteilte Projekte, Aufgaben, die anderen zugewiesen sind, und Notizen werden nicht übernommen. Kopien von The Machine werden nicht erneut als Aufgaben importiert.

Eine Aufgabe, die heute oder in den letzten zwei Wochen fällig ist, wird zu einer Aufgabe. Das gilt auch für eine neu entdeckte Aufgabe nach der ersten Prüfung.

Wenn du eine Aufgabe in TickTick abh akst, wird die verknüpfte Aufgabe normalerweise innerhalb von ein oder zwei Minuten geschlossen, auch bei wiederkehrenden Aufgaben. Wenn du das Datum einer wiederkehrenden Aufgabe verschiebst oder überspringst, ohne sie abzuhaken, ändert sich nur das Datum.

## Was zurücksynchronisiert wird

Wenn **Aufgaben hinzufügen und abschließen** aktiviert ist, werden Kopien deiner anderen Aufgaben in **Arbeit - The Machine** oder **Privat - The Machine** erstellt. Eine Kopie enthält den Titel, das Datum und, falls verfügbar, einen Link zurück zur Aufgabe. The Machine löscht niemals etwas in TickTick.

„Erledigt“, „Nicht nötig“ und das Wiederöffnen werden synchronisiert, sofern TickTick das unterstützt. Eine Umbenennung oder Datumsänderung in TickTick wird auf die Aufgabe übertragen. Wenn du eine Kopie zurückstellst, ändert sich ihr Fälligkeitsdatum. Startdatum, Zeitzone und Ganztageseinstellung bleiben unverändert. Wenn die Aufgabe zurückkommt, gilt wieder ihr vorheriges Fälligkeitsdatum, sofern du es nicht in TickTick geändert hast.

Wenn du deine eigene Aufgabe in TickTick löschst, bleibt die Aufgabe hier erhalten und ihre Verknüpfung wird aufgehoben. Wenn du eine Kopie löschst, kann die Aufgabe auf „Nicht nötig“ gesetzt werden, sofern The Machine das Löschen bestätigen kann. Wenn nicht klar ist, ob eine Aufgabe gelöscht oder aus der Ansicht verschoben wurde, bleibt die Aufgabe unverändert.

Wenn eine Aufgabe in ein anderes privates Projekt verschoben wird, bleibt ihre Verknüpfung bestehen, sobald The Machine die Verschiebung erkennt. Wenn ein Projekt archiviert wird, werden seine Verknüpfungen pausiert, bis du es wiederherstellst. The Machine verfolgt keine Aufgaben mehr in einem Projekt, das geteilt wird.

## Was The Machine in TickTick nicht tun kann

The Machine kann Kopien innerhalb eines Projekts sortieren, aber TickTick lässt sie nicht in Abschnitte verschieben. Vollständige Prüfungen finden etwa alle fünf Minuten statt. Wenn eine Prüfung nicht bestätigen kann, was mit einer Aufgabe geschehen ist, bleibt die Aufgabe unverändert.

Bei einer wiederkehrenden Aufgabe wartet The Machine, bis du „Erledigt“ nicht mehr rückgängig machen kannst, bevor sie diesen Termin in TickTick abschließt. Die Aufgabenreihe wird dadurch nicht beendet. The Machine kann einen abgeschlossenen Termin in TickTick nicht rückgängig machen. Wenn ein abgeschlossener Termin zu mehr als einer Aufgabenreihe gehören könnte, bleibt die Aufgabe unverändert, sofern das vorherige Fälligkeitsdatum keine Klarheit schafft.

Die Browsererweiterung The Machine: Tasks fügt TickTick keine Schaltflächen hinzu.
