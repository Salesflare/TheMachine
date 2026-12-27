---
title: Seiten
area: graph
summary: Private Seiten, die du selbst gestaltest: mit deinen Boards, Aufgaben und deinem Kalender, Kennzahlen aus verbundenen Diensten, Tabellen aus deinen Nachrichten und deinen eigenen Worten.
covers: tab:pages
code: machine/knowledge/living_pages.py, machine/knowledge/page_shape.py, machine/knowledge/page_figures.py, machine/app/page_own.py, machine/knowledge/page_work.py, machine/app/note_pages.py, dashboard/pages.js, dashboard/pages-blocks.js, dashboard/pages-change.js
order: 8
translated: c1d0540d73075552
---
**Seiten** ist ein Experiment. Wenn die Funktion für deine Machine aktiviert ist, erscheint sie in der Seitenleiste. Seiten bleiben privat.

## Seite erstellen

Wähle **Neue Seite**. Beschreibe im Feld unten in einer beliebigen Sprache, was angezeigt werden soll, zum Beispiel „unsere KI-Sichtbarkeit im Vergleich zu zwei Wettbewerbern“ oder „eine Tabelle mit den Gartenangeboten“. Oder leg einfach los. Du kannst auch im Chat einer Aufgabe nach einer Seite fragen.

Deine Machine erstellt daraus die bestmögliche Seite. Von dort aus kannst du sie anpassen. „Unsere zwei größten Wettbewerber“ wird in den Kennzahlen nachgeschlagen. Wenn die Seite eine Rückfrage stellt, antworte im selben Feld.

Eine Seite greift zuerst auf das zurück, was deine Machine selbst speichert: deine Boards, Projekte, Personen, Aufgaben, Ziele, Routinen und deinen Kalender. Sag zum Beispiel „wer bewegt sich durch die Tester-Pipeline“, und die Seite findet das passende Board, auch wenn sein Name anders formuliert ist. Die Seite zeigt dann:

- wie viele Projekte sich in jeder Phase befinden und wie lange sie dort durchschnittlich schon sind
- wer wann von welcher Phase in welche gewechselt ist
- wer sich im gesamten Zeitraum nicht bewegt hat
- wer die letzte Phase erreicht hat und wie viele Tage das gedauert hat

Wenn du mehrere Boards hast, wähle neben dem Zeitraum ein anderes aus. Dann bezieht sich die ganze Seite darauf. Einen Namen, den die Seite selbst vergeben hat, passt sie an. Ein Name, den du vergeben hast, bleibt unverändert. Wenn du auf den Namen eines Projekts tippst, öffnet sich das Projekt.

Was die Seite schon weiß, wird sofort angezeigt. Was sie in deinen Nachrichten, Notizen und Besprechungen nachschlagen muss, dauert länger, bis zu ein paar Minuten. Der Name der Seite und ihre Abschnitte erscheinen sofort. Jeder Abschnitt wird angezeigt, sobald er bereit ist. Über dem Feld siehst du, woran die Seite gerade arbeitet, und kannst **Stoppen** auswählen.

Du kannst die Seite verlassen, die App schließen oder sie währenddessen weiter bearbeiten. Wenn du im Feld etwas anderes eingibst, wird das ebenfalls berücksichtigt. In der Liste steht bei der Seite **Wird erstellt**. Du erhältst eine Benachrichtigung, wenn sie fertig ist und du sie gerade nicht ansiehst. Es wird immer nur eine Seite gleichzeitig erstellt.

Wenn etwas nicht gefunden werden kann, sagt die Seite, was fehlt. Wenn es möglicherweise mehr Ergebnisse gibt, als gefunden wurden, weist sie ebenfalls darauf hin. Unter jeder Tabelle steht, wie viele Nachrichten dafür gelesen wurden und aus welchem Zeitraum sie stammen. Wenn die Erstellung stoppt, obwohl noch Abschnitte fehlen, bleiben die bisherigen Ergebnisse erhalten. Mit **Weiter** wird der Rest erstellt. Wenn du das Limit deines KI-Tarifs erreichst, wartet die Seite und macht später automatisch weiter. Änderungen, für die nichts nachgeschlagen werden muss, funktionieren trotzdem.

Das Feld ändert nur die Seite. Wenn du um Rat oder um etwas zum Erledigen bittest, zum Beispiel „schick das jeden Montag per E-Mail“, wird **Im Chat öffnen** angeboten. Damit wird eine neue Aufgabe mit deinem Satz erstellt, die erst angelegt wird, wenn du sie hinzufügst.

## Seite bearbeiten

Beschreibe im selben Feld, was du ändern möchtest: „letzte 90 Tage“, „Tabelle an den Anfang stellen“, „Quellen entfernen“. Oder nimm die Änderungen manuell vor:

- **Zeitraum**: Wähle ihn unter dem Namen der Seite aus. Ein Diagramm kann einen eigenen Zeitraum haben, den du über das Menü ⋯ festlegst.
- **Vergleichen**: Füge einem Diagramm bis zu drei Wettbewerber hinzu. Mit × entfernst du einen Wettbewerber.
- **⋯** auf einem Block: Zieh den Block an eine andere Stelle oder tippe darauf, um ihn zu verschieben, umzubenennen oder zu entfernen oder ein Diagramm als Tabelle anzuzeigen.
- **Eigene Worte**: Schreib unter dem letzten Block. Zeilen, die mit einem Bindestrich beginnen, werden zu einer Liste. Über **Offene Aufgaben zu „Aufgaben“ hinzufügen** im Menü ⋯ der Liste machst du daraus Aufgaben.
- **Tabellen**: Tippe in einer Tabelle aus deinen Nachrichten auf eine Zelle, um sie zu korrigieren. Deine Version bleibt erhalten.
- **Reihenfolge**: Sag „nach Datum sortieren“. Die neuesten Einträge stehen zuerst. Wenn alles noch bevorsteht, stehen die zeitlich nächsten zuerst. Sag „älteste zuerst“, um die Reihenfolge umzukehren.

**Marken in KI-Antworten** und **Nach KI-Modell** zeigen den Durchschnitt des ausgewählten Zeitraums und ob der Wert im Vergleich zum vorherigen Zeitraum gestiegen oder gesunken ist. Gibt es zu wenige Tage für einen aussagekräftigen Vergleich, steht das in der Zelle. Ein Dienst, der für jedes KI-Modell nur den neuesten Wert liefert, zeigt nur diesen an.

Wenn sich nichts ändert, erklärt das Feld warum: Die Seite zeigt es bereits, eine Seite kann das nicht (und was sie stattdessen kann) oder es wurde nichts dazu gefunden.

Jede Änderung lässt sich mit **Rückgängig** rückgängig machen. Wenn dein Satz gerade nicht verstanden werden kann, bleibt alles unverändert und der Satz im Feld, damit du es noch einmal versuchen kannst.

## Woher die Daten kommen

Was deine Machine selbst speichert, wird jedes Mal, wenn du die Seite öffnest, anhand deiner eigenen Daten gezählt, ganz ohne KI. Änderungen auf einem Board sind ab der ersten gespeicherten Änderung bekannt. Unter dem Namen der Seite steht, seit wann. Wenn ein Zeitraum weiter zurückreicht, als Daten vorhanden sind, gibt es nichts zum Vergleichen. Angezeigt wird dann nur, was gespeichert wurde.

Kennzahlen stammen aus verbundenen Diensten wie Rankshift, Trakkr, Stripe oder Salesforce und werden jedes Mal abgerufen, wenn du die Seite öffnest. Tabellen werden aus deinen Nachrichten, Notizen und Besprechungen anhand von Wörtern und Bedeutungen erstellt.

Jede Zeile basiert auf Nachrichten, die deine Machine wiederfinden kann. Zahlen, die darin nicht vorkommen, werden ausgelassen. Wenn du eine Seite öffnest, werden Tabellen, die älter als einen Tag sind, erneut gelesen, falls sich ihre Nachrichten geändert haben. Beim Erstellen einer Seite werden Daten nur gelesen. Es wird nichts gesendet, geändert oder sonst irgendwo geöffnet.

Tippe auf die Zeile unter dem Namen der Seite, um die Quellen und den Zeitpunkt ihrer letzten Aktualisierung zu sehen. Dein Browserverlauf wird nie verwendet.

Während ein Ziel [Experimente](experiments.md) durchläuft, kann eine Seite auch die Fragen anzeigen, die dein KI-Sichtbarkeitsdienst stellt. Fragen, in denen du am seltensten genannt wirst, stehen zuerst.

Wenn die Seite einen Dienst benötigt, den du noch nicht verbunden hast, nennt sie ihn. Verbinde ihn direkt dort. Sobald der erste Abruf abgeschlossen ist, werden die Daten auf der Seite automatisch ergänzt.
