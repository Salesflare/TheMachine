---
title: Versprechen
area: cards
summary: Was du tun wolltest und was andere dir versprochen haben. Wird automatisch erfasst.
covers: promises
code: dashboard.html, assistant.py, refunds.py
order: 6
translated: 48a2a0715e5edde3
---
Behalte im Blick, was du versprochen hast und was andere dir versprochen haben. Deine Machine erkennt Versprechen in deinen Nachrichten automatisch.

## Wo du sie findest

Auf der Seite „Aufgaben“ unter **Versprechen**:

- Was du tun wolltest und für wen: **Du hast versprochen**.
- Was andere tun wollten: **Dir versprochen**.

Jedes Versprechen hat ein Menü **⋯**:

- **Ausführen** bei deinen Versprechen: Daraus wird sofort eine Aufgabe, die deine Machine vorbereitet. **Erinnern** bei den Versprechen anderer: Deine Machine entwirft im Gespräch, in dem die Person es versprochen hat, eine kurze Nachfassnachricht. Du bleibst dabei in der Liste. Eine kurze Notiz sagt, dass sie unterwegs ist, mit **Aufgabe öffnen**. Beim Versprechen steht dann „jetzt eine Aufgabe“. Gesendet wird nichts, bis du es abschickst. Ist es bereits eine Aufgabe, wird diese geöffnet.
- **Als erledigt markieren**: Das Versprechen wurde eingehalten.
- **Findet nicht statt**: Es wird nicht passieren. Deine Machine verfolgt das Versprechen nicht weiter und erstellt keine Aufgabe.

Ein offenes Versprechen wird um sein Datum herum automatisch zu einer Aufgabe: bei deinen Versprechen am Morgen davor, damit du einen Tag Zeit hast, es zu erledigen, bei den Versprechen anderer am Morgen danach, wenn es noch offen ist. Es wird an diesem Tag auch im [Kalender](calendar.md) angezeigt. Ist es bereits eine Aufgabe, führt der Link dorthin. Mit **Als erledigt markieren** oder **Findet nicht statt** wird auch diese Aufgabe geschlossen. Erkennt deine Machine, dass es erledigt ist, werden beide geschlossen und eine entsprechende Notiz angezeigt.

Eine Antwort, in der nur die Arbeit versprochen wird, zum Beispiel „Ich schicke die Dateien bis Dienstag“, erledigt die Aufgabe nicht. Die Aufgabe bleibt mit diesem Datum offen und das Versprechen ist damit verknüpft. Bei der Prüfung vor dem Senden wird darauf hingewiesen. Bearbeitest du die Nachricht vorher, werden das alte Versprechen und Datum beim Senden entfernt. Anschließend prüft deine Machine den gesendeten Text und fügt alle Versprechen und Daten wieder hinzu, die darin noch enthalten sind.

Hast du etwas im Gegenzug versprochen, zum Beispiel einen kostenlosen Monat, sobald die andere Person ihre Kommentare schickt? Daraus wird eine Aufgabe: Sie wartet auf den Beitrag der anderen Person und hält fest, dass deiner danach kommt. Sobald der Beitrag da ist, bist du an der Reihe.

Wurde das Versprechen bereits eingehalten, etwa durch eine gesendete Antwort oder ein Gespräch, in dem es geklärt wurde? Dann wird es automatisch geschlossen, ohne Aufgabe.

Wenn jemand auf ein eigenes Versprechen antwortet, bleibt es offen, bis aus der Antwort hervorgeht, dass es eingehalten wurde. Ein „Klar“ oder ein Teilergebnis reicht nicht. War eine Nachfassnachricht zum Senden vorgemerkt, wird sie abgebrochen. Die Aufgabe bleibt mit dem Hinweis „Sie haben wieder geschrieben“ offen. Eine Abwesenheitsnotiz ändert nichts.

Wird ein neues, späteres Datum genannt, etwa „dann doch nächste Woche“? Dasselbe Versprechen wird verschoben, ebenso die dazugehörige Aufgabe. Eine zweite Aufgabe wird nicht erstellt. Auf der Seite des Versprechens stehen das neue Datum und die neuere Nachricht.

Versprechen ohne Datum erhalten einen **Nachfasstag**: drei Tage nach deinem Versprechen, eine Woche nach dem Versprechen anderer. Ist es dann noch offen, wird daraus eine Aufgabe.

Bei Versprechen aus Slack wird der Name der Person angezeigt.

Auch ein Versprechen per E-Mail von jemandem, dem du noch nie geschrieben hast, wird erfasst und als **Absender nicht bestätigt** gekennzeichnet: Es beruht nur auf der Aussage dieser Person. Die Aufgabe beginnt mit „Nicht bestätigt: Du hast der Person noch nie geschrieben.“

## Rückerstattungen

Verspricht dir ein Geschäft, eine Fluggesellschaft, ein Vermieter oder ein Versicherer Geld zurück, zum Beispiel eine Rückerstattung für eine stornierte Bestellung oder einen genehmigten Anspruch, erfasst deine Machine den Betrag, den Zahlungspflichtigen und das voraussichtliche Eingangsdatum. Das Versprechen erscheint unter **Dir versprochen**. Das passiert nur, wenn die Nachricht alle drei Angaben eindeutig enthält.

Kommt das Geld zuerst zurück, zum Beispiel durch eine E-Mail mit dem Hinweis „Rückerstattung bearbeitet“, eine Mitteilung eines Zahlungsdienstes oder eine Benachrichtigung deiner Bank-App auf deinem Handy, wird das Versprechen automatisch geschlossen, ohne Aufgabe.

Ist das Geld bis zu diesem Tag nicht eingegangen? Dann wird eine unaufdringliche Aufgabe erstellt: „Die Rückerstattung über 42 € bei … nachverfolgen“. Dazu gehört eine kurze E-Mail an die betreffende Stelle, in der die Bestell- oder Fallnummer genannt wird. Gesendet wird nichts, bis du es abschickst. Geht das Geld doch noch ein, wird die Aufgabe automatisch geschlossen. Mit **Rückgängig** kannst du sie innerhalb eines Tages wiederherstellen.

Die [wöchentliche Zusammenfassung](weekly-recap.md) zählt eingehaltene und offene Versprechen. Auf deinem eigenen Computer listet `assistant promises` sie in einem Terminal auf.
