---
title: Kalender
area: calendar
summary: Die kommende Woche an einem Ort: Termine, fällige Aufgaben, zurückgestellte Aufgaben und Versprechen.
covers: tab:calendar
code: dashboard.html, meeting_notes.py, meeting_writer.py, calendar_clashes.py, meeting_prep.py, trip_notes.py, event_notes.py, bookings.py
order: 1
translated: a4eab43b6e90404d
---
## Was angezeigt wird

Deine Tage ab heute, mit:

- Terminen aus den Kalendern, die du verbunden hast,
- an diesem Tag fälligen Aufgaben und zurückgestellten Aufgaben an dem Tag, an dem sie wieder anstehen,
- Rückfragen zu übergebener Arbeit,
- Versprechen mit einem Datum,
- [Reisen und Veranstaltungen](calendar.md#trips-and-events) aus Buchungs- und Ticket-Mails.

Ein Termin, der in zwei Kalendern steht, wird nur einmal angezeigt. Ein Kalender, den jemand mit dir geteilt hat, zeigt die Termine dieser Person abgeblendet und mit ihrem Vornamen. Daraus entstehen nie Aufgaben. Ganztägige und mehrtägige Termine werden an jedem betroffenen Tag als ganztägig angezeigt. Eine Reise steht in der Agenda an jedem ihrer Tage an erster Stelle. In der Wochen- und Monatsansicht erstreckt sie sich als ein Balken über die jeweiligen Tage, zum Beispiel „Reise nach Lissabon“.

Ein gemeinsam gefasster Plan ist ein Versprechen. Es ist mit „Mit“ und dem Namen der anderen Person gekennzeichnet. Ein Versprechen zu einem Termin an diesem Tag mit derselben Person steht in der Zeile des Termins.

**Überfällig** steht an erster Stelle. Bei einem Termin mit einer offenen Aufgabe wird angezeigt, ob die **Vorbereitung bereit** ist, **Wird vorbereitet** oder **Aufgabe**. Eine Aufgabe, die erledigt aussieht, weil du bereits geantwortet hast oder ihr Durchlauf sie als erledigt erkannt hat, wird nicht als **Fällig** angezeigt.

## Agenda, Woche oder Monat

- **Agenda** zeigt die einzelnen Tage. Scrolle nach unten zu späteren Tagen oder nach oben zu früheren Tagen. Du kannst auch **Frühere Tage anzeigen** auswählen. Die Ansicht reicht eine Woche vor den Zeitpunkt zurück, an dem du deinen Kalender verbunden hast. Oben steht, ab welchem Tag sie angezeigt wird. Sobald dein [Verlauf](history.md) eingelesen ist, reicht sie etwa ein Jahr zurück.
- **Woche** zeigt ein Raster von Montag bis Sonntag. Auf dem Handy werden drei Tage angezeigt.
- **Monat** zeigt den ganzen Monat. Auf einem Computer werden bis zu drei Einträge pro Tag angezeigt. Auf dem Handy siehst du Punkte. Tippe auf einen Tag, um die Einträge dafür anzusehen.

Mit **Heute**, ‹ und › oben wechselst du zwischen Wochen oder Monaten. Die ausgewählte Ansicht wird auf diesem Gerät gespeichert.

Im Wochenraster stehen Termine zur selben Uhrzeit nebeneinander, bleiben aber lesbar. Weitere Termine werden als **+N** angezeigt. Tippe darauf, um den Tag in der Agenda zu öffnen.

## Etwas öffnen

Klicke auf eine Zeile, um den Chat zur Aufgabe, das Versprechen, die Reise oder Veranstaltung oder den Termin zu öffnen. Bei einem Termin, den du hier nicht ändern kannst, etwa einem Termin einer anderen Person oder einem Termin mit Gästen, werden die Details angezeigt: wann, wo und wer. Personen, die deine Graph kennt, sowie Organisationen und Projekte, zu denen der Termin gehört, sind mit ihrer jeweiligen Seite verlinkt. **In Google Kalender öffnen** (oder **In Outlook öffnen**) darunter öffnet den Termin dort. Beim Ansehen wird nichts geändert.

Ein für einen Termin gebuchter Besprechungsraum wird unter dem Ort angezeigt, nie als Person oder in deiner Graph.

Ein Terminlink wird mit dem Namen des Dienstes angezeigt, etwa Zoom, Google Meet oder Teams, oder als **Videoanruf**. Öffne den Termin, um teilzunehmen.

Dateien, die an eine Google-Kalender-Einladung angehängt sind, werden unter **Dateien** angezeigt. Jede Datei ist mit ihrem Speicherort verlinkt. Deine Machine speichert nur den Titel und den Link, nie die Datei selbst.

## Reisen und Veranstaltungen

Wenn eine Buchung für einen Flug, ein Hotel, eine Ferienwohnung, einen Zug, Bus, eine Fähre, einen Mietwagen, ein Taxi oder einen Flughafenparkplatz in deinem Postfach eingeht, fügt deine Machine sie einer Reise hinzu. Buchungen für eine Reise werden zu einer Reise zusammengefasst, egal in welchem deiner Postfächer sie eingehen: der Zug zum Flughafen, die Flüge, das Auto, die Unterkunft und die Rückfahrt. Buchungen werden zusammengefasst, wenn sich ihre Tage überschneiden oder eine dort endet, wo die andere beginnt.

Die Reise wird an ihren Tagen als ein Balken angezeigt. Öffne sie, um alle Buchungen in zeitlicher Reihenfolge mit Uhrzeiten, Adresse, Buchungscode und Sitzplatz anzusehen.

Tickets für ein Konzert, ein Spiel, ein Festival oder eine Konferenz ergeben jeweils eine Veranstaltung mit Ort, Buchungscode, Sitzplatz und Anzahl der Tickets. Eine zweite Bestellung für dieselbe Veranstaltung wird derselben Veranstaltung hinzugefügt. Eine Veranstaltung, die über dein Arbeits-Postfach gebucht wurde, ist geschäftlich, andernfalls privat. Tickets für eine Veranstaltung während einer Reise werden stattdessen der Reise hinzugefügt.

Bei einer bevorstehenden Reise zeigt deine Machine an, was noch fehlt, etwa **Für 2 Nächte ist keine Unterkunft gebucht** oder dass nichts für die Fahrt vom Flughafen zum Hotel gebucht ist. Diese Zeilen sind abgeblendet und mit **Keine Buchung** gekennzeichnet. Bei einer Reise ohne Unterkunft wird nichts zu Übernachtungen angezeigt.

- In jeder Zeile steht, woher die Buchung stammt, zum Beispiel **Von Example Tickets**. Wenn du darauf klickst, wird die entsprechende Mail geöffnet.
- Wenn aus der Mail eine Aufgabe entstanden ist, etwa die Tickets zu bezahlen, wird sie mit **Aufgabe öffnen** angezeigt.
- Wird eine Buchung geändert, wird die entsprechende Zeile aktualisiert. Wird sie storniert, wird sie entfernt. Wenn alle Buchungen storniert sind, wird auch die Reise oder Veranstaltung entfernt.
- Eine Buchung für jemand anderen, zum Beispiel der Flug einer Kollegin, der an dich weitergeleitet wurde, wird nicht zu deinen Reisen hinzugefügt.

Die Details der meisten Bestätigungen liegen in einem Format vor, das deine Machine ohne KI lesen kann. Bei anderen, etwa weitergeleiteten Mails oder Buchungen von kleineren Websites, liest dein [Modell](model.md) die Mail im Hintergrund, einige nach der anderen. Wenn du dich deinem Nutzungslimit näherst, wartet es. Buchungs-Mails aus dem Jahr deines [Verlaufs](history.md), das deine Machine speichert, werden im Hintergrund gelesen, sobald dein Verlauf eingelesen ist.

## Besprechungsnotizen und Transkript

Die Details eines Termins bestehen aus zwei Teilen. **Notizen** ist die Zusammenfassung mit Entscheidungen und Aufgaben. **Transkript** enthält Wort für Wort, was gesagt wurde. Es ist zunächst eingeklappt und zeigt die Länge an. Mit **Anzeigen** öffnest du es.

Wenn sie nicht geladen werden, versucht die App es etwa eine halbe Minute lang automatisch erneut. Tippe danach auf **Erneut versuchen**.

Für beides gibt es die Optionen **Notizen hinzufügen** oder **Transkript hinzufügen**, **Datei hochladen** für eine Markdown- oder Textdatei, **Bearbeiten** und **Entfernen** (zweimal tippen). Was du in einen Teil einfügst, bleibt dort. Bei einem Termin, den du ändern kannst, öffnet **Notizen** unter dem Formular die Notizen.

Wenn [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md) oder [Notion](notion.md) verbunden ist, werden die Notizen unter „Notizen“ und das Transkript unter „Transkript“ angezeigt. Sie sind mit **Von Zoom**, **Von Google Meet**, **Aus Teams**, **Von Granola** oder **Aus Notion** gekennzeichnet. Sie ersetzen nie deine eigenen Ergänzungen. Wenn beides vorhanden ist, wird beides angezeigt.

Notizen können auch im Kalendereintrag des Termins selbst stehen, nach Beginn des Termins hinzugefügt oder per Mail von Zoom oder Gemini eingehen. Nach dem Ende des Termins erstellt The Machine daraus nur bei eindeutigen nächsten Schritten Aufgaben. Wenn dieselben Notizen auf zwei Wegen eingehen, entsteht nur eine Aufgabe. Als Quelle wird der Termin angegeben: „Quelle: Notizen aus“ dem Termin.

Bei einem Termin mit Transkript, aber ohne Notizen, gibt es die Option **Notizen erstellen**. The Machine erstellt sie anhand des Transkripts: eine kurze Zusammenfassung, Entscheidungen und Aufgaben mit den jeweils zuständigen Personen, in der Sprache des Termins.

Die App zeigt **Notizen werden geschrieben…** an und macht weiter, wenn du den Termin schließt. Bei einem langen Termin dauert es mit deinem eigenen Modell ein paar Minuten. Die Notizen sind mit **Von The Machine geschrieben** gekennzeichnet und ersetzen nie Notizen, die du hinzugefügt hast.

The Machine kann Notizen auch selbst hinzufügen. Bitte sie in einem Chat zu einer Aufgabe darum, zum Beispiel: „Füge dieses Transkript zum heutigen Team-Briefing hinzu.“ Ein Transkript kommt unter „Transkript“, eine Zusammenfassung unter „Notizen“. Bei einem Termin mit Notizen oder Transkript wird im Kalender **Notizen** oder **Transkript** angezeigt.

The Machine liest beides, um Nachfassaufgaben zum Termin zu erstellen. Sie sind geschäftlich oder privat, wie der Termin selbst, und werden nur dann mit deinem Team geteilt, wenn auch der Termin geteilt wird.

Der Termin lässt sich überall mit denselben Details öffnen, egal, wo du ihn findest: auf einer Zeitleiste, in einer Nachrichtensuche oder als Quelle einer Aufgabe. Unter **Ursprüngliche Einladung** findest du unten die Einladung so, wie sie eingegangen ist.

## Einen Termin hinzufügen oder ändern

Deinen eigenen Google-Kalender kannst du hier ändern. Outlook und andere Kalender werden nur angezeigt. Mit **Neuer Termin** fügst du einen Termin hinzu (auf dem Handy findest du die Option unter **+** in der oberen Leiste): Wähle den Kalender, einen Titel und die Uhrzeit aus. Klicke auf einen Termin ohne Gäste in diesem Kalender, um ihn zu ändern oder mit **Löschen** zu entfernen (zweimal tippen).

Unter **Wo** werden während der Eingabe Orte vorgeschlagen: zuerst die Orte, die du schon verwendet hast, und deine Organisationen, danach Adressen aus [OpenStreetMap](https://www.openstreetmap.org), einer kostenlosen Karte. Zur Suche werden nur die Wörter gesendet, die du eingibst. Wähle einen Vorschlag aus oder behalte deinen eigenen Text.

Mit **Einladen** kannst du Personen aus deiner Graph oder beliebige E-Mail-Adressen hinzufügen. Die Option gibt es nur in deinem eigenen Kalender. Über der Schaltfläche werden die eingeladenen Personen aufgelistet. Die Schaltfläche zeigt ihre Anzahl an: **Hinzufügen und 2 Personen einladen**. Google verschickt die Einladungen erst, wenn du darauf tippst. Ohne Gäste wird niemand eingeladen und niemand erhält eine Aktualisierung.

Eine Aufgabe kann ebenfalls eine Änderung vorschlagen, etwa eine Abholung, die hinzugefügt werden soll. Es wird genau angezeigt, was sich ändert. Erst mit **Hinzufügen**, **Speichern** oder **Löschen** wird die Änderung vorgenommen.

Noch keine Termine? Wenn du keinen Kalender verbunden hast, öffnet **Kalender verbinden** die Verbindungen. Verbinde [Google Kalender](google-calendar.md), [Outlook Kalender](microsoft.md) oder [einen anderen Kalender](other-calendars.md).

## Überschneidungen mit deinem anderen Kalender

Wenn sich ein geschäftlicher Termin mit etwas in deinem privaten Kalender überschneidet oder umgekehrt, erstellt The Machine eine Aufgabe zum neueren der beiden Termine. Sie kann einen kurzen Text zum Verschieben entwerfen oder vorschlagen, den Termin abzusagen. Nichts wird verschickt, bevor du es bestätigst.

Überschneidet sich ein Termin mit mehreren anderen, wird eine Aufgabe dazu erstellt. Solange sie offen ist, wird jeder neue Konflikt hinzugefügt. Sobald sie erledigt oder verworfen ist, wird sie nur durch einen Termin erneut ausgelöst, der später erstellt oder geändert wurde.

Ganztägige, freie und vorläufige Termine zählen nie. Jeder Konflikt wird nur einmal angezeigt. Auch Googles Arbeitsort, Fokuszeit und Abwesenheitsnotiz zählen nicht. Ein eigener Block, der andere Termine enthält, etwa ein Bürotag, zählt ebenfalls nicht. Nur die Termine darin können sich überschneiden. Ein Block ohne andere Personen und ohne Termine darin, etwa ein Flug, kann sich weiterhin mit einem Termin überschneiden, an dem andere teilnehmen.

Eine geschäftliche Aufgabe weist nur auf einen Konflikt hin. So sieht dein Team nie den privaten Termin. Nur du siehst, womit er sich überschneidet: die ersten beiden Termine und dann die Anzahl der weiteren. Eine Aufgabe, mit der du nichts gemacht hast, wird automatisch geschlossen, wenn der Konflikt eine andere Aufgabe betrifft oder doch keiner war.

## Für deine Termine vorbereitet

Vor einem Termin mit Personen von außerhalb deines Unternehmens erstellt The Machine eine Aufgabe: **Vorbereiten auf** den Termin. Sie enthält ein kurzes Briefing:

- **Wer:** Wer die Personen sind, basierend auf deiner Graph, mit Informationen zu ihrem Hintergrund, wenn diese bekannt sind.
- **Organisation:** Was ihr Unternehmen macht, für wen und zu welchem Preis, wenn das für den Termin wichtig ist.
- **Bisher:** Was ihr besprochen, gefragt und angeboten habt und wie der aktuelle Stand ist. Nach dem Termin werden diese Nachrichten als Quellen der Aufgabe angezeigt.
- **Früher vereinbart:**, **Seitdem geändert:** und **Noch offen:** Was bei früheren Terminen mit denselben Personen herauskam. Bei jeder Zeile steht der Termin oder die Nachricht, aus der sie stammt.
- **Offene Versprechen:** Was du oder die anderen noch zu tun habt, basierend auf den Versprechen auf deiner Machine.
- **Offene Fragen:** Was noch unbeantwortet ist.
- **Entscheiden oder mitbringen:** Was geklärt oder mitgebracht werden muss und worauf es den anderen wahrscheinlich ankommt.

Das Briefing wird morgens an einem Arbeitstag erstellt: am Tag des Termins, wenn er nachmittags stattfindet, sonst am vorherigen Arbeitstag. Es ist zum Lesen gedacht. Wenn du es gelesen hast, markiere es als **Erledigt**. Ein Versprechen oder eine Frage, das oder die erledigt werden muss, bekommt eine eigene Aufgabe.

Frag im Chat des Termins danach oder ergänze, was du weißt. The Machine antwortet oder arbeitet deine Notiz in das Briefing ein, zum Beispiel unter **Entscheiden oder mitbringen**, und lernt daraus. Aus einem Briefing wird nichts verschickt.

Frühere Termine zählen, wenn an beiden eine Person von außerhalb teilnimmt, unabhängig davon, wie der Termin hieß und welche Adresse die Person verwendet hat. The Machine liest die Notizen, die deine Machine gespeichert hat: deine, die aus deiner Besprechungs-App oder die, die dir per Mail zugeschickt wurden. Falls es keine gibt, liest sie das Transkript oder die Notizen im Kalendereintrag. Neuere Notizen zählen stärker. Ein Punkt, der später geklärt wurde, wird nicht mehr als offen angezeigt.

Notizen und Nachrichten aus dem [Verlauf](history.md) zählen ebenfalls. So berücksichtigt das Briefing auch Termine von vor deinem Einstieg.

Ein geschäftliches Briefing liest keine privaten Notizen und nichts von der Machine einer anderen Person. Der Text bleibt bei dir: Bei einer Übergabe wird er nicht mitgegeben und er kann nicht zur Prüfung verschickt werden. Wenn keine Notizen vorhanden sind, werden diese Zeilen nicht angezeigt.

Das Briefing nutzt, was sich bereits auf deiner Machine befindet. Bei einem ersten Termin mit einer Person in einem Unternehmen wird auch die Startseite der Unternehmenswebsite gelesen.

Außerdem wird kurz im Web nach dem Namen und dem Unternehmen der Person gesucht. Dabei wird der Suchanbieter verwendet, den du in OpenClaw eingerichtet hast. Andernfalls wird deine Anmeldung bei ChatGPT oder Claude verwendet, was einen kleinen Teil deines Kontingents beansprucht. Wenn du einen OpenAI-API-Schlüssel oder ein anderes Modell, aber keinen Suchanbieter hast, wird nichts gesucht. Um nur die Suche über deine Anmeldung zu deaktivieren, setze `meeting_prep_signin_search` auf `false` in `config.json`.

An die Suche werden nur der öffentliche Name, der Unternehmensname und die Website der Person übermittelt, nie deine Nachrichten. Die Suchergebnisse werden mit einem Link angezeigt und 30 Tage lang wiederverwendet. Bei ChatGPT gibt das Modell den Link an. Es wird nichts überprüft. Öffne den Link, bevor du dich auf die Angaben verlässt. Im Chat der Aufgabe wird **Hat im Web gesucht** angezeigt.

So kann ein Briefing schon vor dem ersten Wort erstellt werden, wenn du einem ersten Termin zugestimmt hast: Es enthält Informationen dazu, was das Unternehmen macht, was das für dich bedeutet und, falls bekannt, wer die Person ist. Wenn nur der Vorname bekannt ist, übernimmt das Briefing Suchergebnisse nur, wenn sie auf genau eine Person hinweisen. Wenn **Arbeitskontakte nachschlagen** deaktiviert ist (Einstellungen, Sicherheit), wird nichts nachgeschlagen oder gesucht.

Für einen wiederkehrenden Termin wird nur dann ein Briefing erstellt, wenn seit dem letzten Termin etwas passiert ist: eine Nachricht, Notizen oder ein Versprechen. Es enthält neue Informationen, nicht die des letzten Briefings. Es wird erstellt, sobald der vorherige Termin vorbei ist, und höchstens für zwei wiederkehrende Termine pro Tag.

Für einen Termin nur mit deinem eigenen Team gibt es nur dann ein Briefing, wenn aus früheren Notizen derselben Terminreihe oder mit demselben Titel, an denen eine Person aus der Reihe teilgenommen hat, noch etwas für dich offen ist: eine eigene offene Aufgabe, eine an dich gerichtete Frage, eine noch zu treffende Entscheidung oder ein Versprechen, das du gegeben hast. Offene Aufgaben, die nur Kolleginnen und Kollegen betreffen, lösen kein Briefing aus. Deine Kolleginnen und Kollegen werden nicht nachgeschlagen. Wenn möglich, kommt das Briefing am Morgen des Termins.

Wenn es nichts Hilfreiches zu sagen gibt, wird keine Aufgabe erstellt. Für private und abgesagte Termine gibt es keine. Wird ein Termin verschoben, bleibt die Aufgabe erhalten und wird auf die neue Uhrzeit gesetzt. Eine verworfene Aufgabe kommt nicht wieder. Die Aufgabe zu einem abgesagten Termin wird automatisch geschlossen.

Wenn eine Aktualisierung den Inhalt eines Briefings ändert, werden offene Briefings zu bevorstehenden Terminen einmal neu geschrieben. Titel, Quellen und Platz in deiner Liste bleiben erhalten. Ein Briefing, das du geändert, zurückgestellt oder geschlossen hast, bleibt unverändert. Das gilt auch für ein Briefing zu einem Termin, der in den nächsten Minuten beginnt.

Die Details des Termins zeigen die zugehörige Aufgabe unter **Aufgabe**, einen Fingertipp vom Chat entfernt.
