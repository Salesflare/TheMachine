---
title: Versprechen
area: cards
summary: Was du erledigen wolltest und was andere dir versprochen haben. Wird automatisch erfasst.
covers: promises
code: dashboard.html, assistant.py, refunds.py
order: 6
translated: 71fbee94b04d6244
---
Erfasse, was du versprochen hast und was andere dir versprochen haben. Deine Machine erkennt Versprechen in deinen Nachrichten automatisch.

## Wo du sie findest

Auf der Seite „Aufgaben“ unter **Versprechen**:

- Was du erledigen wolltest und für wen: **Du hast versprochen**.
- Was andere erledigen wollten: **Dir versprochen**.

Für jedes Versprechen gibt es ein Menü **⋯**:

- **Ausführen** bei deinen Versprechen: Es wird sofort zu einer Aufgabe, und deine Machine bereitet sie vor. **Erinnern** bei den Versprechen anderer: Deine Machine verfasst einen kurzen Entwurf für eine Nachfassnachricht an der Stelle, an der die Person das Versprechen abgegeben hat. Du bleibst dabei in der Liste. Ein kurzer Hinweis sagt, dass die Nachricht unterwegs ist, und bietet **Aufgabe öffnen** an. Beim Versprechen steht dann „jetzt eine Aufgabe“. Gesendet wird nichts, bis du es abschickst. Ist es bereits eine Aufgabe, öffnet sich diese.
- **Als erledigt markieren**: Das Versprechen wurde eingehalten.
- **Findet nicht statt**: Es wird nicht passieren. Deine Machine erfasst es nicht weiter und erstellt keine Aufgabe.

Ein offenes Versprechen wird rund um das angegebene Datum automatisch auch zu einer Aufgabe. Bei deinen Versprechen geschieht das am Morgen des Vortags, damit du einen Tag Zeit hast, es zu erledigen. Bei den Versprechen anderer geschieht es am Morgen danach, falls es noch offen ist. Es erscheint am jeweiligen Tag im [Kalender](calendar.md). Ist es jetzt eine Aufgabe, führt der Link zu dieser Aufgabe. **Als erledigt markieren** oder **Findet nicht statt** schließt dann auch die Aufgabe. Wenn deine Machine erkennt, dass das Versprechen eingehalten wurde, schließt sie beides und zeigt dazu einen Hinweis an.

Eine Antwort, die nur die Arbeit verspricht, etwa „Ich schicke die Dateien bis Dienstag“, erledigt die Aufgabe nicht. Die Aufgabe bleibt mit diesem Datum offen, und das Versprechen ist mit ihr verknüpft. Vor dem Abschicken weist die Prüfansicht darauf hin. Änderst du den Text zuerst, werden das alte Versprechen und das Datum entfernt. Die Aufgabe bleibt offen, bis deine Machine erkennt, dass die Arbeit erledigt ist. Ein Versprechen in deiner Nachricht wird dann mit der Aufgabe verknüpft.

Hast du im Gegenzug etwas versprochen, etwa einen kostenlosen Monat, sobald die andere Person ihre Kommentare schickt? Daraus wird eine Aufgabe: Sie wartet auf den Beitrag der anderen Person und weist darauf hin, dass dein Teil danach kommt. Sobald der Beitrag da ist, steht dein Teil an.

Wurde das Versprechen bereits eingehalten, etwa durch eine Antwort, die du geschickt hast, oder ein Meeting, in dem es erledigt wurde? Dann wird es automatisch geschlossen, ohne eine Aufgabe zu erstellen.

Wenn jemand auf ein eigenes Versprechen antwortet, bleibt es offen, bis aus der Antwort hervorgeht, dass das Versprechen eingehalten wurde. Ein „Klar“ oder eine Teilerledigung reicht nicht. War eine Nachfassnachricht zum Senden vorgemerkt, wird sie abgebrochen. Die Aufgabe bleibt offen und zeigt „Sie haben wieder geschrieben“. Eine Abwesenheitsnotiz ändert nichts.

Wird ein neues, späteres Datum genannt, etwa „stattdessen nächste Woche“? Dasselbe Versprechen und seine Aufgabe werden verschoben, es wird keine zweite Aufgabe angelegt. Auf der Seite des Versprechens stehen das neue Datum und die neuere Nachricht.

Bei einem Versprechen ohne Datum wird ein Nachfasstag festgelegt: drei Tage, nachdem du es abgegeben hast, und eine Woche, nachdem die andere Person es abgegeben hat. Ist es dann noch offen, wird es zu einer Aufgabe.

Bei Versprechen aus Slack wird der Name der Person angezeigt.

Ein Versprechen per E-Mail von jemandem, dem du noch nie geschrieben hast, wird ebenfalls erfasst und als **Absender nicht bestätigt** markiert: Es beruht allein auf dessen Aussage. Die Aufgabe beginnt mit „Nicht bestätigt: Du hast der Person noch nie geschrieben.“

## Rückerstattungen

Verspricht dir ein Geschäft, eine Fluggesellschaft, ein Vermieter oder ein Versicherer eine Rückzahlung, etwa für eine stornierte Bestellung oder einen genehmigten Antrag, erfasst deine Machine den Betrag, wer zahlt und wann das Geld eingehen soll. Das Versprechen erscheint unter **Dir versprochen**. Nur wenn aus der Nachricht alle drei Angaben klar hervorgehen.

Geht das Geld zuerst ein, etwa laut einer E-Mail mit dem Hinweis „Rückerstattung bearbeitet“, einer Benachrichtigung eines Zahlungsdienstes oder einer Mitteilung deiner Banking-App auf deinem Handy, wird das Versprechen automatisch geschlossen, ohne eine Aufgabe zu erstellen.

Ist das Geld bis zu diesem Tag nicht eingegangen? Dann erscheint unauffällig eine Aufgabe: „Frag wegen der Rückerstattung über 42 € bei … nach“. Dazu gibt es einen kurzen E-Mail-Entwurf, in dem die Bestell- oder Vorgangsnummer genannt wird. Gesendet wird nichts, bis du es abschickst. Geht das Geld doch noch ein, wird die Aufgabe automatisch geschlossen. Mit **Rückgängig** kannst du sie einen Tag lang wiederherstellen.

Die [Wochenübersicht](weekly-recap.md) zählt eingehaltene und offene Versprechen. Auf deinem eigenen Computer listet `assistant promises` sie in einem Terminal auf.
