---
title: Seiten
area: graph
summary: Private Seiten, die du selbst gestaltest, mit Menschen, die du kennst, deinen Boards und Aufgaben, Zahlen aus verbundenen Diensten, Tabellen aus deinen Nachrichten und deinen eigenen Worten.
covers: tab:pages
code: machine/knowledge/living_pages.py, machine/knowledge/page_making.py, machine/knowledge/page_query.py, machine/knowledge/page_shape.py, machine/knowledge/page_figures.py, machine/app/page_own.py, machine/knowledge/page_kept.py, machine/knowledge/page_work.py, machine/knowledge/page_fill.py, machine/knowledge/page_answer.py, machine/app/note_pages.py, dashboard/pages.js, dashboard/pages-blocks.js, dashboard/pages-change.js
order: 8
translated: ebe4e5387f5293db
---
**Seiten** ist ein Experiment. Wenn die Funktion für deine Machine aktiviert ist, erscheint sie in der Seitenleiste. Seiten bleiben privat.

## Seite erstellen

Wähle **Neue Seite**. Beschreibe im Feld unten in einer beliebigen Sprache, was angezeigt werden soll, zum Beispiel „unsere KI-Sichtbarkeit im Vergleich zu zwei Mitbewerbern“ oder „eine Tabelle mit den Gartenangeboten“. Oder fang einfach an zu schreiben. Du kannst auch im Chat einer Aufgabe nach einer Seite fragen.

Deine Machine erstellt daraus die bestmögliche Seite. Von dort aus kannst du sie korrigieren. „Unsere zwei größten Mitbewerber“ wird in den Zahlen nachgeschlagen. Wenn sie eine Rückfrage stellt, antworte im selben Feld.

Eine Seite greift zuerst auf das zurück, was deine Machine selbst speichert: deine Boards, Projekte, Personen, Organisationen, Geburtstage, Versprechen, geteilten Dokumente, Aufgaben, Ziele, Routinen und deinen Kalender. Nur was sie nicht selbst speichert, wird in deinen Nachrichten nachgeschlagen.

Frag nach Personen oder Organisationen, und sie zählt alle, die du kennst, oder listet sie auf: „meine LinkedIn-Kontakte nach Position“, „Unternehmen nach Branche“, „mit wem habe ich seit drei Monaten nicht gesprochen“. Sie kann nach Position, Organisation, Land, Branche, Tag, App, letztem Kontakt oder dem Jahr suchen, in dem ihr euch vernetzt habt.

Frag nach einer einzelnen Antwort, dann steht sie groß oben, darunter die Zeilen, aus denen sie stammt: „Wie viele Geburtstage kenne ich?“, „In welcher Woche gab es die meisten Besprechungen?“, „Wann ist mein nächster Flug?“, „Wie weit liegen wir hinter unserem größten Mitbewerber zurück?“ Deine Machine ermittelt die Antwort anhand dieser Zeilen und rät nie.

Rechnungen und andere Dinge, die sie in deinen Nachrichten findet, listet sie jeweils mit der zugehörigen Nachricht auf, zählt oder summiert sie aber nicht: Eine übersehene Rechnung würde die Gesamtsumme verfälschen. Wenn sich etwas nicht ermitteln lässt, sagt die Seite das.

Nenne ein Projekt, eine Phase oder eine Person, dann wird nur dieses angezeigt, zusammen mit der Gesamtzahl.

Tippe auf eine Zahl, um zu sehen, wer dazugehört. Auch Personen, über die sie nichts weiß, werden mitgezählt, damit die Zahlen zusammenpassen. Eine Liste zeigt die ersten 30 und gibt mit **Alle anzeigen** an, wie viele es insgesamt sind.

Sag zum Beispiel „wer bewegt sich durch die Tester-Pipeline“, und sie findet das passende Board, auch wenn es anders heißt. Die Seite zeigt dann:

- wie viele Projekte sich in jeder Phase befinden und wie lange sie im Durchschnitt schon dort sind
- wer von welcher Phase in welche gewechselt ist und wann
- wer sich während des gesamten Zeitraums nicht bewegt hat
- wer die letzte Phase erreicht hat, mit dem jeweiligen Wert, oder wie viele Tage das auf einem Board ohne Werte gedauert hat

Wenn es mehrere Boards gibt, kannst du neben dem Zeitraum ein anderes auswählen. Dann bezieht sich die ganze Seite auf dieses Board. Ändert die Seite selbst ihren Namen, wird er angepasst. Einen Namen, den du vergeben hast, behält sie bei. Der Name eines Projekts öffnet das Projekt.

Was sie schon weiß, erscheint sofort auf der Seite. Was sie in deinen Nachrichten, Notizen und Besprechungen nachschlagen muss, dauert länger: meistens etwa zehn Sekunden, manchmal ein paar Minuten. Name und Abschnitte der Seite werden sofort angezeigt. Jeder Abschnitt wird ergänzt, sobald er fertig ist. Über dem Feld siehst du, was gerade passiert, und **Stoppen**.

Du kannst die Seite verlassen, die App schließen oder sie währenddessen weiter bearbeiten. Schreib etwas anderes ins Feld, und sie bezieht es mit ein. In der Liste steht bei der Seite **Wird erstellt**. Wenn sie fertig ist und du sie gerade nicht ansiehst, erhältst du eine Benachrichtigung. Es wird immer nur eine Seite gleichzeitig erstellt.

Sie sucht mit deinen Worten, mit anderen Wörtern für dasselbe und in den anderen Sprachen, in denen dir geschrieben wird. Frag zum Beispiel nach Geburtstagswünschen. Dann zählt sie auch, wie viele über welche App kamen und wem du noch nicht geantwortet hast. Dafür prüft sie, ob du in derselben Unterhaltung zurückgeschrieben hast.

Bevor eine Seite meldet, dass sich etwas nicht finden lässt, prüft deine Machine noch einmal, was sie selbst gespeichert hat. Wenn es mehr geben könnte, als sie gefunden hat, weist die Seite darauf hin. **Noch mal ansehen** sucht dann weiter. Das dauert länger.

Unter jeder Tabelle steht, wie viele Nachrichten dafür gelesen wurden und aus welchem Zeitraum sie stammen. Wenn der Vorgang endet, obwohl noch Abschnitte ergänzt werden müssen, bleiben die bisherigen Ergebnisse erhalten. Mit **Weiter** wird der Rest fortgesetzt. Wenn du das Limit deines KI-Tarifs erreichst, wartet die Seite und macht später von selbst weiter. Änderungen, für die nichts nachgeschlagen werden muss, funktionieren trotzdem.

Das Feld ändert nur die Seite. Wenn du Rat möchtest oder etwas erledigt werden soll, zum Beispiel „schick das jeden Montag per E-Mail“, bietet sie **Im Chat öffnen** an. Dadurch wird eine neue Aufgabe mit deinem Satz erstellt. Sie wird erst ausgeführt, wenn du sie hinzufügst.

## Seiten mit deiner Haupt-KI

Das wird zuerst auf einigen wenigen Machines ausprobiert. Dort sucht deine Haupt-KI Schritt für Schritt zusammen, was eine neue Seite braucht: Sie zählt, summiert und vergleicht deine eigenen Daten und liest bei Bedarf Nachrichten. Auch Fragen mit mehreren Teilen sind möglich, zum Beispiel „alles über Oak Joinery mit offenen Aufgaben und den letzten E-Mails“.

Eine Seite braucht meistens etwa eine Minute, eine umfangreiche bis zu drei Minuten. Über dem Feld siehst du, was gerade passiert. Nach etwa zehn Sekunden erscheinen die ersten Zeilen auf der Seite. Du kannst sie verlassen. Sobald sie fertig ist, erhältst du eine Benachrichtigung, wenn du sie gerade nicht ansiehst.

Zahlen werden anhand deiner Daten ermittelt und nie von der KI eingetragen. Wenn eine Woche oder ein Monat nur teilweise gezählt wurde oder in einer Liste Nachrichten fehlen könnten, weist die Seite darauf hin. Was sie nicht finden konnte, steht unten.

Sag im Feld, was du ändern möchtest. Die Seite wird dann entsprechend neu erstellt. Die bisherige Version bleibt erhalten, bis die neue fertig ist. Sie bleibt auch erhalten, wenn die Änderung nicht klappt oder du **Stoppen** drückst. Was du selbst auf der Seite geschrieben hast, bleibt erhalten. Entfernte Abschnitte bleiben entfernt. Mit **Rückgängig** holst du die letzte Version zurück. Wenn es nicht klappt, erklärt die Seite das und bietet **Erneut versuchen** an.

Wenn du eine Seite öffnest, die älter als einen Tag ist, wird sie neu erstellt. Währenddessen siehst du die letzte Version. Eine von Hand geänderte Seite wird nur neu erstellt, wenn du darum bittest.

Eine bestehende Seite wird wie oben beschrieben geändert, bis du oben unter **⋯** **Erneut erstellen** auswählst. Dann wird sie anhand deiner ursprünglichen Anfrage neu erstellt. Deine eigenen Worte bleiben erhalten. Mit **Rückgängig** holst du die letzte Version zurück.

Funktioniert mit einem ChatGPT-Abo und GPT-6.2 Sol. Mit einer anderen KI werden Seiten wie oben beschrieben erstellt und geändert.

## Seite ändern

Schreib im selben Feld, was du ändern möchtest: „letzte 90 Tage“, „Tabelle an den Anfang setzen“, „Quellen entfernen“. Oder ändere die Seite selbst:

- **Zeitraum**: Wähle ihn unter dem Seitennamen aus. Ein Diagramm kann einen eigenen Zeitraum haben. Du findest ihn im Menü ⋯.
- **Vergleichen**: Füge einem Diagramm bis zu drei Mitbewerber hinzu. Mit × entfernst du einen davon.
- **⋯** auf einem Block: Zieh den Block, um ihn zu verschieben, oder tippe darauf, um ihn zu verschieben, umzubenennen oder zu entfernen oder ein Diagramm als Tabelle anzuzeigen.
- **Eigene Worte**: Schreib unter dem letzten Block. Zeilen, die mit einem Bindestrich beginnen, werden zu einer Liste. Mit **Offene Aufgaben zu „Aufgaben“ hinzufügen** im Menü ⋯ der Liste werden daraus Aufgaben.
- **Tabellen**: Tippe auf eine Zelle in einer Tabelle aus deinen Nachrichten, um sie zu korrigieren. Deine Version bleibt erhalten.
- **Bestellung**: Sag „nach Datum sortieren“. Neueste Einträge stehen zuerst, bei Einträgen, die alle noch anstehen, die nächstgelegenen. Sag „älteste zuerst“, um die Reihenfolge umzukehren.

**Marken in KI-Antworten** und **Nach KI-Modell** zeigen den Durchschnitt des ausgewählten Zeitraums und ob der Wert gegenüber dem vorherigen Zeitraum gestiegen oder gesunken ist. Wenn es zu wenige Tage für einen aussagekräftigen Vergleich gibt, steht das in der Zelle. Ein Dienst, der pro KI-Modell nur den jeweils aktuellen Wert liefert, zeigt nur diesen an.

Wenn sich nichts ändert, erklärt das Feld warum: Die Seite zeigt es bereits, eine Seite kann das nicht (und was sie stattdessen kann) oder es wurde nichts dazu gefunden.

Jede Änderung lässt sich mit **Rückgängig** rückgängig machen. Wenn dein Satz gerade nicht verstanden werden kann, wird nichts geändert und der Text bleibt im Feld, damit du es noch einmal versuchen kannst.

## Woher die Daten stammen

Was deine Machine selbst speichert, wird jedes Mal, wenn du die Seite öffnest, anhand deiner eigenen Daten gezählt, ohne KI. Nur Berufsbezeichnungen werden von KI sortiert, jeweils einmal und ohne Namen. So werden „Founder“ und „Oprichter“ als dieselbe Tätigkeit erkannt.

Wechsel auf einem Board sind ab dem ersten gespeicherten Wechsel bekannt. Unter dem Seitennamen steht, seit wann. Für einen Zeitraum, der weiter zurückreicht, gibt es nichts zum Vergleichen. Deshalb zeigt die Seite nur, was gespeichert wurde.

Die Zahlen stammen aus verbundenen Diensten wie Rankshift, Trakkr, Stripe oder Salesforce. Sie werden jedes Mal abgerufen, wenn du die Seite öffnest. Meldet ein Dienst seitdem nur noch dieselben Zahlen, endet das Diagramm am letzten Tag mit abweichenden Zahlen und weist darauf hin.

Die Seite öffnet sich sofort mit den zuletzt verfügbaren Zahlen. Sobald die aktuellen Zahlen abgerufen wurden, werden sie direkt aktualisiert. Dauert das lange oder klappt es nicht, bleibt die Seite bestehen und zeigt an, von wann die Zahlen stammen. Tabellen werden aus deinen Nachrichten, Notizen und Besprechungen erstellt. Dabei wird nach Wörtern und ihrer Bedeutung gesucht.

Jede Zeile stammt aus Nachrichten, die deine Machine wiederfinden kann. Zahlen, die darin nicht vorkommen, werden ausgelassen. Wenn du eine Seite öffnest, wird eine Tabelle, die älter als einen Tag ist, erneut gelesen, falls sich ihre Nachrichten geändert haben. Beim Erstellen einer Seite werden Daten nur gelesen. Dabei wird nichts gesendet, geändert oder anderweitig geöffnet.

Tippe auf die Zeile unter dem Seitennamen, um die Quellen und ihren Aktualitätsstand zu sehen. Dein Browserverlauf wird nie verwendet.

Während ein Ziel [Experimente](experiments.md) durchläuft, kann eine Seite auch die Fragen deines KI-Sichtbarkeitsdienstes anzeigen. Fragen, in denen du am seltensten genannt wirst, stehen zuerst.

Wenn eine Seite einen Dienst benötigt, den du noch nicht verbunden hast, wird angezeigt, welcher das ist. Verbinde ihn direkt dort. Die Seite wird von selbst ergänzt, sobald der erste Abruf abgeschlossen ist.
