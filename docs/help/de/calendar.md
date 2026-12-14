---
title: Kalender
area: calendar
summary: Die kommende Woche an einem Ort: Meetings, fällige Aufgaben, zurückgestellte Aufgaben und Versprechen.
covers: tab:calendar
code: dashboard.html, meeting_notes.py, meeting_writer.py, calendar_clashes.py, meeting_prep.py, trip_notes.py, event_notes.py, bookings.py
order: 1
translated: 20ceba23bd9a451f
---
## Was angezeigt wird

Deine Tage ab heute mit:

- Meetings aus den Kalendern, die du verbunden hast,
- Aufgaben, die an diesem Tag fällig sind, und zurückgestellten Aufgaben an dem Tag, an dem sie wieder auftauchen,
- Nachfragen zu übergebenen Aufgaben,
- Versprechen mit einem Datum,
- [Reisen und Veranstaltungen](calendar.md#trips-and-events) aus Buchungs- und Ticketmails.

Ein Meeting, das in zwei Kalendern steht, wird nur einmal angezeigt. Ein Kalender, den jemand mit dir geteilt hat, zeigt die Termine der Person in gedämpfter Darstellung und mit ihrem Vornamen. Daraus entstehen nie Aufgaben. Ganztägige und mehrtägige Termine werden an jedem Tag, den sie umfassen, als ganztägig angezeigt. In der Agenda steht eine Reise an jedem ihrer Tage ganz oben. In der Wochen- und Monatsansicht wird sie als durchgehender Balken über diese Tage angezeigt, zum Beispiel als „Reise nach Lissabon“.

Ein gemeinsam gemachter Plan ist ein Versprechen. Es ist mit „Mit“ und dem Namen der anderen Person gekennzeichnet. Ein Versprechen zu einem Meeting an diesem Tag mit derselben Person steht in der Zeile des Meetings.

**Überfällig** steht ganz oben. Bei einem Meeting mit einer offenen Aufgabe wird deren Status angezeigt: **Vorbereitung bereit**, **Wird vorbereitet** oder **Aufgabe**. Eine Aufgabe, die erledigt aussieht, weil du schon geantwortet hast oder ihr Durchlauf sie als erledigt erkannt hat, wird nicht als **Fällig** angezeigt.

## Agenda, Woche oder Monat

- **Agenda** listet die einzelnen Tage auf. Scrolle nach unten zu späteren Tagen oder nach oben zu früheren Tagen. Du kannst auch **Frühere Tage anzeigen** auswählen. Die Agenda reicht bis zu einer Woche vor dem Verbinden deines Kalenders zurück. Oben steht, ab welchem Tag sie beginnt. Sobald dein [Verlauf](history.md) geladen ist, reicht sie etwa ein Jahr zurück.
- **Woche** zeigt eine Übersicht von Montag bis Sonntag. Auf dem Handy werden drei Tage angezeigt.
- **Monat** zeigt den ganzen Monat. Auf einem Computer werden pro Tag bis zu drei Einträge angezeigt. Auf dem Handy siehst du Punkte. Tippe auf einen Tag, um dessen Einträge zu sehen.

Mit **Heute**, ‹ und › oben wechselst du zwischen Wochen oder Monaten. Die ausgewählte Ansicht wird auf diesem Gerät gespeichert.

In der Wochenübersicht stehen Termine zur selben Zeit nebeneinander, ohne dass sie schwer lesbar werden. Die übrigen Termine werden als **+N** angezeigt. Tippe darauf, um den Tag in der Agenda zu öffnen.

## Etwas öffnen

Klicke auf eine Zeile, um den Chat der Aufgabe, das Versprechen, die Reise oder Veranstaltung oder das Meeting zu öffnen. Ein Meeting, das du hier nicht ändern kannst, etwa weil es jemand anderem gehört oder Gäste hat, zeigt seine Details: wann, wo und mit wem. Personen, die dein Graph kennt, sowie Organisationen und Projekte, zu denen das Meeting gehört, führen zu deren Seiten. Wenn in der Einladung kein Name steht, wird die Person mit dem Namen angezeigt, den dein Graph für sie hat, oder andernfalls mit ihrer Adresse.

**In Google Kalender öffnen** (oder **In Outlook öffnen**) im Menü **⋮** oben rechts öffnet den Termin dort. Das Ansehen ändert nichts.

Ein zu einem Meeting gebuchter Besprechungsraum wird unter „Wo“ angezeigt, aber nie als Person oder in deinem Graph.

Ein Meeting-Link wird mit dem Namen des jeweiligen Dienstes angezeigt, etwa Zoom, Google Meet oder Teams, oder als **Videoanruf**. Öffne das Meeting, um teilzunehmen.

Dateien, die an eine Google-Kalender-Einladung angehängt sind, werden unter **Dateien** angezeigt. Jede Datei verlinkt auf ihren Speicherort. Deine Machine speichert nur den Titel und den Link, nicht die Datei.

## Reisen und Veranstaltungen

Wenn eine Flug-, Hotel-, Ferienhaus-, Zug-, Bus-, Fähr-, Mietwagen-, Taxi- oder Flughafenparkplatzbuchung in deinem Postfach eingeht, fügt deine Machine sie einer Reise hinzu. Buchungen für dieselbe Reise werden in einer Reise zusammengefasst, auch wenn sie aus verschiedenen Postfächern stammen: die Zugfahrt zum Flughafen, die Flüge, das Auto, die Unterkunft und die Rückreise. Buchungen werden zusammengefasst, wenn sich ihre Tage überschneiden oder eine dort endet, wo die nächste beginnt.

Die Reise wird als durchgehender Balken über ihre Tage angezeigt. Öffne sie, um alle Buchungen in zeitlicher Reihenfolge mit Uhrzeiten, Adresse, Buchungscode und Sitzplatz zu sehen.

Tickets für ein Konzert, ein Spiel, ein Festival oder eine Konferenz werden zu einer Veranstaltung zusammengefasst, jeweils eine pro Veranstaltung, mit Ort, Buchungscode, Sitzplatz und Anzahl der Tickets. Eine weitere Bestellung für dieselbe Veranstaltung wird derselben Veranstaltung hinzugefügt. Eine Veranstaltung, die über dein geschäftliches Postfach gebucht wurde, ist geschäftlich, andernfalls privat. Tickets für eine Veranstaltung während einer Reise werden stattdessen der Reise hinzugefügt.

Bei einer bevorstehenden Reise weist deine Machine auf fehlende Buchungen hin, zum Beispiel **Für 2 Nächte keine Unterkunft gebucht** oder darauf, dass nichts für die Fahrt vom Flughafen zum Hotel gebucht ist. Diese Zeilen sind gedämpft dargestellt und mit **Keine Buchung** gekennzeichnet. Wenn für eine Reise gar keine Unterkunft gebucht ist, wird nichts zu den Übernachtungen angezeigt.

- In jeder Zeile steht, von wem die Buchung stammt, zum Beispiel **Von Example Tickets**. Öffne die Zeile, um die Mail aufzurufen.
- Wenn aus der Mail eine Aufgabe entstanden ist, etwa die Tickets zu bezahlen, wird sie über **Aufgabe öffnen** angezeigt.
- Bei einer geänderten Buchung wird die Zeile aktualisiert. Eine stornierte Buchung wird entfernt. Wenn alle Buchungen storniert sind, wird auch die Reise oder Veranstaltung entfernt.
- Eine Buchung für jemand anderen, etwa ein Flug eines Kollegen, der an dich weitergeleitet wurde, erscheint nicht bei deinen Reisen.

Die meisten Bestätigungen enthalten Details in einem Format, das deine Machine ohne KI lesen kann. Bei Bestätigungen, die das nicht tun, etwa weitergeleiteten Mails oder von kleinen Buchungsseiten, liest dein [Modell](model.md) die Mail im Hintergrund. Es verarbeitet nur einige auf einmal und wartet, wenn du dein Nutzungslimit fast erreicht hast. Buchungsmails aus dem Jahr deines [Verlaufs](history.md), das deine Machine speichert, werden im Hintergrund gelesen, sobald der Verlauf geladen ist.

## Meetingnotizen und Transkript

Die Details eines Meetings bestehen aus zwei Teilen. **Notizen** ist die Zusammenfassung mit Entscheidungen und Aufgaben. **Transkript** enthält Wort für Wort, was gesagt wurde. Es ist zunächst eingeklappt und zeigt an, wie lang es ist. Mit **Anzeigen** klappst du es auf.

Wenn die Inhalte nicht geladen werden, versucht es die App etwa eine halbe Minute lang automatisch erneut. Tippe danach auf **Erneut versuchen**.

Für Notizen und Transkript gibt es jeweils **Notizen hinzufügen** oder **Transkript hinzufügen**, **Datei hochladen** für eine Markdown- oder Textdatei, **Bearbeiten** und **Entfernen**. Tippe zum Entfernen zweimal. Was du zu einem Teil hinzufügst, bleibt dort. Bei einem Meeting, das du ändern kannst, öffnet **Notizen** unter dem Formular die Notizen.

Wenn [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md), [Fireflies](fireflies.md) oder [Notion](notion.md) verbunden ist, werden die Notizen des Dienstes unter „Notizen“ und das Transkript unter „Transkript“ angezeigt. Sie sind als **Von Zoom**, **Von Google Meet**, **Aus Teams**, **Von Granola**, **Von Fireflies** oder **Aus Notion** gekennzeichnet. Sie ersetzen nie deine eigenen Inhalte: Sind beide vorhanden, werden beide angezeigt.

Notizen können auch im Kalendereintrag des Meetings selbst stehen, wenn sie nach Beginn des Meetings hinzugefügt wurden, oder per Mail von Zoom oder Gemini kommen. Nach dem Meeting erstellt The Machine daraus nur dann Aufgaben, wenn daraus klare nächste Schritte hervorgehen. Wenn dieselben Notizen auf zwei Wegen eingehen, entsteht nur eine Aufgabe. Als Quelle ist das Meeting angegeben: „Quelle: Notizen aus“ dem Meeting.

Versprechen, die dir in einem Meeting gegeben werden, zählen auch dann, wenn ein Teammitglied Notizen dazu weiterleitet. Zwei Dinge werden zuerst geprüft: Wenn jemand, mit dem du noch nie zu tun hattest, behauptet, du hättest kostenloser Arbeit, einem Rabatt oder einer Zahlung zugestimmt, und wenn jemand darum bittet, Dinge an eine Adresse zu schicken, die du noch nie verwendet hast.

Wenn Notizen oder ein Transkript für ein Meeting eingehen, erstellt The Machine automatisch eigene Notizen, gekennzeichnet als **The Machine mit Kontext**. Sie werden neben deinen Notizen und denen der App angezeigt und ersetzen diese nie.

Die Notizen enthalten eine kurze Zusammenfassung, Entscheidungen und Aufgaben mit den jeweils zuständigen Personen in der Sprache des Meetings sowie ein oder zwei Abschnitte, die für die Art des Meetings wichtig sind, etwa Einwände bei einem Verkaufsgespräch. Um Namen und Rollen richtig zuzuordnen, liest The Machine das Transkript (oder, falls keines vorhanden ist, die Notizen der App), die eingeladenen Personen so, wie dein Graph sie kennt, frühere Meetings mit ihnen und offene Versprechen.

Namen, die im Transkript falsch verstanden wurden, werden so geschrieben, wie dein Graph sie kennt. Wenn The Machine sich nicht sicher ist, sagt sie es dazu: „Dentrion (wahrscheinlich Deltrian)“. Personen ohne Namen bekommen nur dann einen Namen, wenn klar ist, wer sie sind. Ein Beruf oder eine Organisation, die im Meeting erwähnt wird, erscheint unter **Personen** und wird deinem Graph hinzugefügt.

Unter **Mit dem Deck abgeglichen** werden Zahlen, Namen oder Fakten aufgeführt, die im Meeting genannt wurden, aber von einer geteilten Datei abweichen. Dafür werden Dateien geprüft, die rund um das Meeting mit den Gästen per Mail geteilt wurden, sowie deine eigenen passenden Dokumente aus [Docs](docs.md), [Notion](notion.md) oder [Obsidian](obsidian.md). Die geprüften Dateien werden genannt.

Die Prüfung läuft einmal pro Meeting mit deinem günstigeren Hintergrundmodell und innerhalb deiner Nutzungslimits. Während die Notizen erstellt werden, steht beim Meeting **Notizen werden geschrieben…**. Wenn das nicht geklappt hat, kannst du auf **Erneut versuchen** tippen.

The Machine kann sie auch hinzufügen. Bitte sie in einer Aufgabe darum, zum Beispiel: „Füge dieses Transkript zum heutigen Board-Meeting hinzu.“ Ein Transkript wird unter „Transkript“ eingefügt, eine Zusammenfassung unter „Notizen“. Bei einem Meeting mit diesen Inhalten steht im Kalender **Notizen** oder **Transkript**.

The Machine liest beides, um Nachfassnachrichten zum Meeting zu erstellen. Sie sind geschäftlich oder privat, je nachdem, wie das Meeting eingestuft ist. Sie werden nur dann mit deinem Team geteilt, wenn auch das Meeting mit ihm geteilt wird.

Ein Meeting lässt sich überall mit diesen Details öffnen, wo du es findest: in einer Zeitleiste, in einer Nachrichtensuche oder als Quelle einer Aufgabe. Über **Ursprüngliche Einladung** im Menü **⋮** oben rechts wird die Einladung so angezeigt, wie sie eingegangen ist. Auf dem Handy öffnet sie sich als eigener Bildschirm. Über **Zurück** oben links oder die Zurück-Taste des Handys kommst du wieder dorthin, wo du vorher warst.

## Termin hinzufügen oder ändern

Deinen eigenen Google-Kalender kannst du hier bearbeiten. Outlook und andere Kalender lassen sich nur ansehen. Mit **Neuer Termin** fügst du einen Termin hinzu. Auf dem Handy findest du die Option unter **+** in der oberen Leiste. Wähle den Kalender, einen Titel und die Uhrzeit aus. Klicke auf einen Termin ohne Gäste in diesem Kalender, um ihn zu ändern, oder tippe zweimal auf **Löschen**, um ihn zu löschen.

**Wo** schlägt dir während der Eingabe Orte vor: zuerst Orte, die du schon verwendet hast, und deine Organisationen, danach Adressen von [OpenStreetMap](https://www.openstreetmap.org), einer kostenlosen Karte. Zur Suche werden nur die Wörter gesendet, die du eingibst. Wähle einen Vorschlag aus oder behalte deinen eigenen Text.

Mit **Einladen** fügst du Personen aus deinem Graph oder eine beliebige E-Mail-Adresse hinzu. Die Option gibt es nur in deinem eigenen Kalender. Über der Schaltfläche werden die eingeladenen Personen aufgeführt. Die Schaltfläche zeigt ihre Anzahl an: **Hinzufügen und 2 einladen**. Google sendet die Einladungen erst, wenn du darauf tippst. Ohne Gäste wird niemand eingeladen oder über Änderungen informiert.

Eine Aufgabe kann auch eine Änderung vorschlagen, etwa einen Abholtermin, den du hinzufügen kannst. Es wird genau angezeigt, was geändert wird. Erst wenn du auf **Hinzufügen**, **Speichern** oder **Löschen** tippst, wird die Änderung vorgenommen.

Noch keine Meetings? Wenn du keinen Kalender verbunden hast, öffnet **Kalender verbinden** die Verbindungen. Verbinde [Google Kalender](google-calendar.md), [Outlook Calendar](microsoft.md) oder [einen anderen Kalender](other-calendars.md).

## Überschneidungen mit deinem anderen Kalender

Wenn sich ein geschäftliches Meeting mit einem Termin in deinem persönlichen Kalender überschneidet oder umgekehrt, erstellt The Machine eine Aufgabe zum neueren der beiden Termine. Sie kann einen kurzen Entwurf schreiben, um den Termin zu verschieben, oder anbieten, ihn abzusagen. Es wird nichts verschickt, bevor du es bestätigst.

Wenn sich ein Termin mit mehreren anderen überschneidet, wird nur eine Aufgabe dazu erstellt. Eine neue Überschneidung wird der Aufgabe hinzugefügt, solange sie offen ist. Sobald sie erledigt oder verworfen wurde, wird sie nur durch ein später erstelltes oder geändertes Meeting wieder angezeigt.

Ganztägige, als frei markierte und vorläufige Termine zählen nie. Jede Überschneidung wird nur einmal angezeigt. Auch Googles Arbeitsort, Fokuszeit und Abwesenheit zählen nicht. Ein selbst erstellter Block, in dem andere Meetings stattfinden, etwa ein Bürotagsblock, zählt ebenfalls nicht. Nur die darin enthaltenen Meetings können sich überschneiden. Ein Block ohne weitere Personen und ohne Meetings, etwa ein Flug, kann sich trotzdem mit einem Termin überschneiden, zu dem andere Personen eingeladen sind.

Eine geschäftliche Aufgabe weist nur auf einen Konflikt hin. Dein Team sieht daher nie den persönlichen Termin. Nur du siehst, womit er sich überschneidet: die ersten beiden Termine und anschließend die Anzahl der weiteren. Eine Aufgabe, mit der du nichts gemacht hast, wird automatisch geschlossen, wenn die Überschneidung zu einer anderen Aufgabe gehört oder sich herausstellt, dass es gar keine Überschneidung gab.

## Bereit für deine Meetings

Vor einem Meeting mit Personen außerhalb deines Unternehmens erstellt The Machine eine Aufgabe: **Vorbereiten auf** das Meeting. Sie enthält ein kurzes Briefing:

- **Wer:** Wer die Personen sind, laut deinem Graph, mit Informationen zu ihrem Hintergrund, sofern bekannt.
- **Organisation:** Was ihr Unternehmen anbietet, für wen und zu welchem Preis, sofern das für das Meeting relevant ist.
- **Bisher:** Was besprochen, erfragt und angeboten wurde und wo die Dinge stehen. Nach dem Meeting sind diese Nachrichten die Quellen der Aufgabe.
- **Früher vereinbart:**, **Seitdem geändert:** und **Noch offen:** Was sich aus früheren Meetings mit denselben Personen ergeben hat. In jeder Zeile steht das Meeting oder die Nachricht, aus der die Information stammt.
- **Offene Versprechen:** Was du oder die anderen noch zu tun haben, basierend auf den Versprechen auf deiner Machine.
- **Offene Fragen:** Was noch unbeantwortet ist.
- **Entscheiden oder mitbringen:** Was geklärt oder mitgebracht werden sollte und was für die anderen wahrscheinlich wichtig ist.

Das Briefing erscheint am Morgen eines Arbeitstags: am Tag des Meetings, wenn es nachmittags stattfindet, sonst am vorherigen Arbeitstag. Es dient zum Lesen. Wenn du es gelesen hast, steht dort **Erledigt**. Ein Versprechen oder eine Frage, um die du dich kümmern musst, bekommt eine eigene Aufgabe.

Frag im Chat des Meetings danach oder ergänze dein Wissen. The Machine beantwortet deine Frage oder baut deine Notiz in das Briefing ein, zum Beispiel unter **Entscheiden oder mitbringen**, und lernt daraus. Aus einem Briefing wird nichts verschickt.

Frühere Meetings werden berücksichtigt, wenn an beiden Meetings dieselbe Person von außerhalb teilgenommen hat, unabhängig davon, wie das Meeting hieß und welche Adresse die Person verwendet hat. The Machine liest die Notizen, die deine Machine hat: deine eigenen, die deiner Meeting-App oder Notizen, die sie dir per Mail geschickt hat. Wenn keine davon vorhanden sind, verwendet sie das Transkript oder die Notizen im Kalendereintrag. Neuere Informationen zählen stärker. Ein Punkt, der später geklärt wurde, wird nicht mehr als offen angezeigt.

Auch Notizen und Nachrichten aus dem [Verlauf](history.md) werden berücksichtigt. So enthält ein Briefing auch Informationen zu Meetings, die vor deinem Einstieg stattgefunden haben.

Ein geschäftliches Briefing berücksichtigt keine persönlichen Notizen und nichts von der Machine einer anderen Person. Der Text bleibt bei dir: Bei einer Übergabe wird er nicht mitgeschickt und kann nicht zur Prüfung weitergegeben werden. Wenn es keine Notizen gibt, werden diese Zeilen nicht angezeigt.

Das Briefing nutzt die Informationen, die bereits auf deiner Machine sind. Beim ersten Meeting mit jemandem aus einem Unternehmen wird außerdem die Startseite der Unternehmenswebsite gelesen.

Zusätzlich wird kurz im Web nach dem Namen und dem Unternehmen gesucht. Dabei wird der Suchanbieter verwendet, den du in OpenClaw eingerichtet hast. Falls es keinen gibt, wird dein eigener ChatGPT- oder Claude-Login verwendet, was einen kleinen Teil deines Abos verbraucht. Wenn du einen OpenAI-API-Schlüssel oder ein anderes Modell, aber keinen Suchanbieter hast, wird nichts gesucht. Um nur die Suche über deinen Login auszuschalten, setze `meeting_prep_signin_search` auf `false` in `config.json`.

An die Suche werden nur der öffentliche Name, der Unternehmensname und die Website der Person gesendet, niemals deine Nachrichten. Die Suchergebnisse enthalten einen Link und werden 30 Tage lang wiederverwendet. Bei ChatGPT nennt das Modell den Link, aber niemand überprüft ihn. Öffne ihn, bevor du dich auf die Angaben verlässt. Im Chat der Aufgabe steht **Hat im Web gesucht**.

So kann es für ein erstes Meeting, zu dem du zugesagt hast, schon ein Briefing geben, bevor ihr ein Wort gewechselt habt: was das Unternehmen macht, was das für dich bedeutet und, sofern bekannt, wer die Person ist. Wenn nur ein Vorname bekannt ist, werden Suchergebnisse nur übernommen, wenn sie eindeutig auf eine Person hinweisen. Wenn **Arbeitskontakte nachschlagen** deaktiviert ist (Einstellungen, Sicherheit), wird weder nachgeschlagen noch gesucht.

Für wiederkehrende Meetings wird nur dann ein Briefing erstellt, wenn es seit dem letzten Meeting etwas Neues gibt: eine Nachricht, Notizen oder ein Versprechen. Es enthält nur die neuen Informationen, nicht den Inhalt des letzten Briefings. Es erscheint, sobald das vorherige Meeting vorbei ist, und höchstens für zwei wiederkehrende Meetings pro Tag.

Für ein Meeting nur mit deinem eigenen Team gibt es nur dann ein Briefing, wenn frühere Notizen aus derselben Meetingreihe (oder mit demselben Titel, an dem eines der Meetings teilgenommen hat) noch etwas offenlassen, das dich betrifft: eine offene Aufgabe von dir, eine an dich gerichtete Frage, eine noch ausstehende Entscheidung oder ein Versprechen von dir. Offene Aufgaben, die nur Kollegen betreffen, lösen kein Briefing aus. The Machine sucht nicht nach Informationen über deine Kollegen. Wenn möglich, erscheint das Briefing am Morgen des Meetings.

Wenn es nichts Nützliches zu sagen gibt, wird keine Aufgabe erstellt. Für private und abgesagte Meetings gibt es keine. Wird ein Meeting verschoben, bleibt die Aufgabe erhalten und wird zur neuen Uhrzeit angezeigt. Eine verworfene Aufgabe erscheint nicht wieder. Die Aufgabe eines abgesagten Meetings wird automatisch geschlossen.

Wenn eine Aktualisierung den Inhalt eines Briefings ändert, werden offene Briefings für bevorstehende Meetings einmal in der neuen Form erstellt. Titel, Quellen und Position in deiner Liste bleiben erhalten. Ein Briefing, das du geändert, zurückgestellt oder geschlossen hast, bleibt unverändert. Das gilt auch für Briefings zu Meetings, die in den nächsten Minuten beginnen.

Die Details des Meetings zeigen die zugehörige Aufgabe unter **Aufgabe**. Tippe darauf, um direkt zu ihrem Chat zu gelangen.
