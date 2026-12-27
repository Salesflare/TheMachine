---
title: Seiten
area: graph
summary: Private Seiten, die du selbst gestaltest: mit deinen Boards, Aufgaben und deinem Kalender, Zahlen aus verbundenen Diensten, Tabellen aus deinen Nachrichten und eigenen Texten.
covers: tab:pages
code: machine/knowledge/living_pages.py, machine/knowledge/page_shape.py, machine/knowledge/page_figures.py, machine/app/page_own.py, machine/app/note_pages.py, dashboard/pages.js, dashboard/pages-blocks.js, dashboard/pages-change.js
order: 8
translated: 8f409055170ae96b
---
Die Funktion **Seiten** ist ein Experiment. Wenn sie für deine Machine aktiviert ist, erscheint sie in der Seitenleiste. Deine Seiten bleiben privat.

## Seite erstellen

Wähle **Neue Seite**. Schreib ins Feld unten, was sie anzeigen soll, in einer beliebigen Sprache, zum Beispiel „unsere Sichtbarkeit in KI-Antworten im Vergleich zu zwei Konkurrenten“ oder „eine Tabelle mit den Gartenangeboten“. Oder fang einfach an zu schreiben. Du kannst auch im Chat zu einer Aufgabe um eine Seite bitten.

Deine Machine erstellt daraus die bestmögliche Seite, die du dann weiter anpassen kannst. „Unsere zwei größten Konkurrenten“ wird anhand der Zahlen ermittelt. Wenn deine Machine nachfragt, antworte im selben Feld.

Eine Seite schaut sich zuerst an, was deine Machine selbst verwaltet: deine Boards, Projekte, Personen, Aufgaben, Ziele, Routinen und deinen Kalender. Schreib „wer sich durch die Testpipeline bewegt“, und die Seite findet das passende Board, auch wenn sein Name anders formuliert ist. Die Seite zeigt dann:

- wie viele Projekte sich in jeder Phase befinden und wie lange sie im Durchschnitt schon dort sind
- wer sich wann von welcher Phase in welche bewegt hat
- wer sich im gesamten Zeitraum nicht bewegt hat
- wer die letzte Phase erreicht hat und wie viele Tage das gedauert hat

Bei mehreren Boards kannst du neben dem Zeitraum ein anderes auswählen. Dann bezieht sich die ganze Seite auf dieses Board. Ein von der Seite selbst vergebener Name ändert sich mit, ein von dir vergebener bleibt. Der Name eines Projekts öffnet das Projekt.

Das Feld ändert nur die Seite. Für Ratschläge oder Aufgaben, etwa „Schick das jeden Montag per E-Mail“, bietet es **Im Chat öffnen** an: eine neue Aufgabe mit deinem Satz als Entwurf, die erst angelegt wird, wenn du sie hinzufügst.

## Seite ändern

Schreib ins selbe Feld, was du ändern möchtest: „letzte 90 Tage“, „Tabelle nach oben“ oder „Quellen entfernen“. Oder ändere die Seite selbst:

- **Zeitraum**: Wähl ihn unter dem Seitennamen aus. Ein Diagramm kann im eigenen ⋯-Menü einen anderen Zeitraum haben.
- **Vergleichen**: Füg einem Diagramm bis zu drei Konkurrenten hinzu. Mit × entfernst du einen davon.
- **⋯** bei einem Block: Zieh den Block an eine andere Stelle, oder tipp darauf, um ihn zu verschieben, umzubenennen oder zu entfernen oder ein Diagramm als Tabelle anzuzeigen.
- **Eigene Texte**: Schreib unter dem letzten Block. Zeilen, die mit einem Bindestrich anfangen, werden zu einer Liste. **Offene Aufgaben zu „Aufgaben“ hinzufügen** im ⋯-Menü der Liste erstellt daraus Aufgaben.
- **Tabellen**: Tipp auf eine Zelle in einer Tabelle aus deinen Nachrichten, um sie zu korrigieren. Deine Änderung bleibt erhalten.
- **Reihenfolge**: Schreib „nach Datum sortieren“. Die neuesten Einträge stehen dann zuerst. Wenn alle Einträge noch in der Zukunft liegen, stehen die frühesten zuerst. Schreib „älteste zuerst“, um die Reihenfolge umzukehren.

**Marken in KI-Antworten** und **Nach KI-Modell** zeigen den Durchschnitt des ausgewählten Zeitraums und ob der Wert im Vergleich zum vorherigen Zeitraum gestiegen oder gesunken ist. Gibt es zu wenige Tage für einen aussagekräftigen Vergleich, steht das in der Zelle. Ein Dienst, der für jedes KI-Modell nur den neuesten Wert liefert, zeigt nur diesen.

Wenn sich nichts ändert, erklärt das Feld warum: Die Seite zeigt es bereits, die Seite kann das nicht (und was sie stattdessen kann) oder es wurde nichts dazu gefunden.

Jede Änderung lässt sich mit **Rückgängig** rückgängig machen. Wenn etwas zu lange dauert oder fehlschlägt, bleibt alles unverändert und dein Satz im Feld. So kannst du es noch einmal versuchen.

## Woher die Daten stammen

Was deine Machine selbst verwaltet, wird jedes Mal, wenn du die Seite öffnest, anhand deiner eigenen Daten gezählt, ohne KI. Bewegungen auf einem Board sind ab der ersten gespeicherten Bewegung bekannt. Die Zeile unter dem Seitennamen zeigt, seit wann. Für einen früheren Zeitraum gibt es nichts zum Vergleichen. Deshalb werden nur Daten angezeigt, die gespeichert wurden.

Zahlen stammen aus verbundenen Diensten wie Rankshift, Trakkr, Stripe oder Salesforce und werden jedes Mal gelesen, wenn du die Seite öffnest. Tabellen werden aus deinen Nachrichten und Meetings erstellt. Sie werden anhand ihrer Wörter und ihrer Bedeutung gefunden und erneut eingelesen, wenn sich diese Nachrichten ändern.

Tipp auf die Zeile unter dem Seitennamen, um die Quellen und den aktuellen Stand zu sehen. Dein Browserverlauf wird niemals verwendet.

Während ein Ziel [Experimente](experiments.md) durchführt, kann eine Seite auch die Fragen anzeigen, die dein Dienst für Sichtbarkeit in KI-Antworten stellt. Fragen, in denen du am seltensten genannt wirst, stehen zuerst.

Wenn eine Seite einen Dienst benötigt, den du noch nicht verbunden hast, wird dir angezeigt, welcher das ist. Verbinde ihn direkt dort. Sobald der erste Abruf abgeschlossen ist, werden die Daten auf der Seite automatisch angezeigt.
