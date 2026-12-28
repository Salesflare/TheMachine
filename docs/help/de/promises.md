---
title: Versprechen
area: cards
summary: Was du tun wolltest und was andere dir versprochen haben. Wird automatisch erfasst.
covers: promises
code: dashboard.html, assistant.py, machine/todos/refunds.py
order: 6
translated: 3985ea228eb4bb4d
---
Behalte im Blick, was du versprochen hast und was andere dir versprochen haben. Deine Machine erkennt Versprechen in deinen Nachrichten automatisch.

## Wo du sie findest

Auf der Seite „Aufgaben“ unter **Versprechen**:

- Was du tun wolltest und für wen: **Du hast versprochen**.
- Was andere tun wollten: **Dir versprochen**.

Bei jedem Eintrag gibt es ein Menü **⋯**:

- **Ausführen** bei deinen Versprechen: Sie werden sofort zu Aufgaben und deine Machine bereitet sie vor. **Erinnern** bei den Versprechen anderer: Deine Machine entwirft an der Stelle, an der sie es versprochen haben, eine kurze Nachfassnachricht. Du bleibst dabei in der Liste. Eine kurze Notiz informiert dich, dass sie unterwegs ist, und bietet **Aufgabe öffnen**. Beim Versprechen steht dann „jetzt eine Aufgabe“. Gesendet wird erst, wenn du es abschickst. Ist es bereits eine Aufgabe, öffnet sich diese.
- **Als erledigt markieren**: Das Versprechen wurde eingehalten.
- **Findet nicht statt**: Das Versprechen wird nicht eingehalten. Deine Machine verfolgt es nicht weiter und erstellt keine Aufgabe.

Ein offenes Versprechen wird rund um das angegebene Datum automatisch auch zu einer Aufgabe: deine am Morgen davor, damit du einen Tag Zeit hast, und das Versprechen anderer am Morgen danach, falls es noch offen ist. Am entsprechenden Tag erscheint es auch im [Kalender](calendar.md). Ist es jetzt eine Aufgabe, führt der Link zu ihr. Mit **Als erledigt markieren** oder **Findet nicht statt** wird auch diese Aufgabe geschlossen. Erkennt deine Machine, dass das Versprechen eingehalten wurde, schließt sie beides und fügt eine entsprechende Zeile hinzu.

Eine Antwort, die nur verspricht, die Aufgabe zu erledigen, etwa „Ich schicke die Dateien bis Dienstag“, schließt die Aufgabe nicht ab. Die Aufgabe bleibt mit diesem Datum offen und das Versprechen ist mit ihr verknüpft. Bei der Prüfung vor dem Senden wird darauf hingewiesen. Bearbeitest du die Antwort vorher, werden das alte Versprechen und Datum beim Senden entfernt. Anschließend prüft deine Machine den gesendeten Text und trägt alle Versprechen und Daten wieder ein, die darin noch enthalten sind.

Hast du etwas als Gegenleistung versprochen, etwa einen kostenlosen Monat, sobald die andere Person ihre Kommentare schickt? Das ist eine Aufgabe: Sie wartet auf den Beitrag der anderen Person und hält fest, dass deiner danach kommt. Sobald der Beitrag da ist, bist du als Nächstes dran.

Wurde das Versprechen bereits eingehalten, etwa durch eine gesendete Antwort oder ein entsprechendes Meeting? Es wird automatisch geschlossen, ohne eine Aufgabe zu erstellen.

Wenn jemand auf ein eigenes Versprechen antwortet, bleibt es offen, bis die Antwort zeigt, dass es eingehalten wurde. Ein „Klar“ oder die Erledigung eines Teils reicht nicht. War eine Erinnerungsnachricht zum Senden vorgemerkt, wird sie abgebrochen und die Aufgabe bleibt mit dem Hinweis „Die Person hat wieder geschrieben“ offen. Eine Abwesenheitsnotiz ändert nichts.

Wird später ein neues Datum genannt, etwa „stattdessen nächste Woche“? Dasselbe Versprechen wird verschoben, ebenso die zugehörige Aufgabe. Es wird keine zweite Aufgabe erstellt. Auf der Seite des Versprechens werden das neue Datum und die neuere Nachricht angezeigt.

Für ein Versprechen ohne Datum wird ein Tag zum Nachfassen festgelegt: drei Tage, nachdem du es gemacht hast, oder eine Woche, nachdem es jemand anderes gemacht hat. Ist es dann noch offen, wird es zu einer Aufgabe.

Bei Versprechen aus Slack wird der Name der Person angezeigt.

Ein per E-Mail gemachtes Versprechen von jemandem, dem du noch nie geschrieben hast, wird ebenfalls erfasst und als **Absender nicht bestätigt** markiert: Es beruht allein auf der Aussage dieser Person. Die Aufgabe beginnt mit „Nicht bestätigt: Du hast dieser Person noch nie geschrieben.“

## Rückerstattungen

Verspricht dir ein Geschäft, eine Fluggesellschaft, ein Vermieter oder ein Versicherer Geld zurück, etwa für eine stornierte Bestellung oder einen genehmigten Schadensfall, speichert deine Machine den Betrag, wer ihn zahlt und wann das Geld eingehen soll. Der Eintrag erscheint unter **Dir versprochen**. Das passiert nur, wenn aus der Nachricht alle drei Angaben hervorgehen.

Geht das Geld zuerst ein, etwa laut einer E-Mail mit „Rückerstattung bearbeitet“, einer Mitteilung des Zahlungsdienstes oder einer Benachrichtigung deiner Banking-App auf deinem Handy, wird der Eintrag automatisch geschlossen, ohne eine Aufgabe zu erstellen.

Bis zu diesem Tag nicht eingegangen? Dann wird unauffällig eine Aufgabe erstellt: „Bei … wegen der Rückerstattung über 42 € nachhaken“, mit einer kurzen E-Mail, die die Bestell- oder Vorgangsnummer nennt. Gesendet wird nichts, bis du es abschickst. Geht es um eine Buchung für eine deiner [Reisen](calendar.md#your-next-trip-above-your-to-dos), kann die Aufgabe die Reise nennen. Geht das Geld doch noch ein, wird die Aufgabe automatisch geschlossen. Mit **Rückgängig** wird sie für einen Tag wieder geöffnet.

Der [Wochenrückblick](weekly-recap.md) zählt eingehaltene und offene Versprechen. Auf deinem eigenen Computer listet `assistant promises` sie in einem Terminal auf.
