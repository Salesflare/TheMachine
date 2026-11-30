---
title: Kalender
area: calendar
summary: Die kommende Woche auf einen Blick: Meetings, fällige Aufgaben, zurückgestellte Aufgaben und Versprechen.
covers: tab:calendar
code: dashboard.html, meeting_notes.py, meeting_writer.py, calendar_clashes.py, meeting_prep.py, trip_notes.py, event_notes.py, bookings.py
order: 1
translated: 907fe573ce632e69
---
## Was angezeigt wird

Deine Tage ab heute, mit:

- Meetings aus den Kalendern, die du verbunden hast,
- Aufgaben, die an diesem Tag fällig sind, und zurückgestellten Aufgaben an dem Tag, an dem sie wieder anstehen,
- Nachfassnachrichten zu übergebenen Aufgaben,
- Versprechen mit einem Datum,
- [Reisen und Terminen](calendar.md#trips-and-events) aus Buchungs- und Ticketmails.

Ein Meeting, das in zwei Kalendern steht, wird nur einmal angezeigt. Ein Kalender, den jemand mit dir geteilt hat, zeigt die Termine dieser Person ausgegraut und mit ihrem Vornamen an. Daraus entstehen nie Aufgaben. Ganztägige und mehrtägige Termine werden an jedem Tag, den sie umfassen, als ganztägig angezeigt. Eine Reise steht in der Agenda an jedem ihrer Tage ganz oben und wird in Woche und Monat als ein Balken über die entsprechenden Tage angezeigt, zum Beispiel „Reise nach Lissabon“.

Ein gemeinsam gemachtes Versprechen wird als ein Versprechen angezeigt, mit „Mit“ und dem Namen der anderen Person. Ein Versprechen zu einem Meeting mit derselben Person am selben Tag steht in der Zeile des Meetings.

**Überfällig** steht an erster Stelle. Bei einem Meeting mit einer offenen Aufgabe wird angezeigt, ob **Vorbereitung bereit**, **Wird vorbereitet** oder **Aufgabe** gilt. Eine Aufgabe, die erledigt zu sein scheint, weil du bereits geantwortet hast oder ihr Durchlauf sie als erledigt erkannt hat, wird nicht als **Fällig** angezeigt.

## Agenda, Woche oder Monat

- **Agenda** listet jeden Tag auf. Scrolle nach unten zu späteren Tagen oder nach oben (oder wähle **Frühere Tage anzeigen**) zu früheren Tagen. Die Ansicht reicht bis zu einer Woche vor dem Verbinden deines Kalenders zurück. Oben steht eine Zeile mit dem Startdatum. Sobald dein [Verlauf](history.md) geladen ist, reicht sie etwa ein Jahr zurück.
- **Woche** zeigt ein Raster von Montag bis Sonntag. Auf dem Handy werden drei Tage angezeigt.
- **Monat** zeigt den ganzen Monat. Auf dem Computer werden pro Tag bis zu drei Einträge angezeigt. Auf dem Handy siehst du Punkte. Tippe darauf, um die Einträge des Tages aufzulisten.

Mit **Heute**, ‹ und › oben wechselst du zwischen Wochen oder Monaten. Die ausgewählte Ansicht bleibt auf diesem Gerät gespeichert.

Im Wochenraster stehen Termine zur selben Zeit nebeneinander und bleiben lesbar. Die übrigen werden als **+N** angezeigt. Damit öffnest du den jeweiligen Tag in der Agenda.

## Etwas öffnen

Klicke auf eine Zeile, um den Chat zur Aufgabe, das Versprechen, die Reise oder den Termin beziehungsweise das Meeting zu öffnen. Bei einem Meeting, das du hier nicht ändern kannst, zum Beispiel dem einer anderen Person oder einem Meeting mit Gästen, werden Details angezeigt: wann und wo es stattfindet und wer dabei ist. Personen, die dein Graph kennt, sowie Organisationen und Projekte, zu denen das Meeting gehört, sind mit ihrer jeweiligen Seite verknüpft. Über **In Google Kalender öffnen** (oder **In Outlook öffnen**) darunter öffnest du den Termin dort. Beim Ansehen wird nichts geändert.

Ein für ein Meeting gebuchter Besprechungsraum wird unter „Wo“ angezeigt, niemals als Person oder in deinem Graph.

Ein Meeting-Link wird mit dem jeweiligen Dienst angezeigt, zum Beispiel Zoom, Google Meet oder Teams, oder als **Videoanruf**. Öffne das Meeting, um teilzunehmen.

Dateien, die an eine Google-Kalendereinladung angehängt sind, werden unter **Dateien** angezeigt. Jede Datei ist mit ihrem Speicherort verknüpft. Deine Machine speichert nur den Titel und den Link, niemals die Datei.

## Reisen und Termine

Wenn eine Flug-, Hotel-, Ferienhaus-, Zug-, Bus-, Fähr-, Mietwagen-, Taxi- oder Flughafenparkplatzbuchung in deinem Posteingang eingeht, fügt deine Machine sie einer Reise hinzu. Buchungen für dieselbe Reise werden zu einer Reise zusammengefasst, egal aus welchem deiner Postfächer sie stammen: die Zugfahrt zum Flughafen, die Flüge, das Auto, die Unterkunft und die Rückfahrt. Buchungen werden zusammengefasst, wenn sich ihre Tage überschneiden oder eine dort endet, wo die nächste beginnt.

Die Reise wird als ein Balken über ihre Tage angezeigt. Öffne sie, um alle Buchungen nach Uhrzeit sortiert mit Uhrzeiten, Adresse, Buchungscode und Sitzplatz anzusehen.

Tickets für ein Konzert, ein Spiel, ein Festival oder eine Konferenz ergeben jeweils einen eigenen Termin mit Veranstaltungsort, Buchungscode, Sitzplatz und Anzahl der Tickets. Eine zweite Bestellung für dieselbe Veranstaltung wird demselben Termin hinzugefügt. Eine Veranstaltung, die über dein geschäftliches Postfach gebucht wurde, ist geschäftlich, andernfalls privat. Tickets für eine Veranstaltung während einer Reise werden stattdessen der Reise hinzugefügt.

Bei einer bevorstehenden Reise weist deine Machine auf fehlende Buchungen hin, zum Beispiel mit **Keine Unterkunft für 2 Nächte gebucht** oder wenn keine Fahrt vom Flughafen zum Hotel gebucht ist. Diese Zeilen werden ausgegraut und mit **Keine Buchung** gekennzeichnet. Bei einer Reise ohne Übernachtungen gibt es keinen Hinweis zu Nächten.

- Jede Zeile zeigt, woher die Buchung stammt, zum Beispiel **Von Example Tickets**, und öffnet die entsprechende Mail.
- Wenn aus der Mail eine Aufgabe entstanden ist, etwa die Tickets zu bezahlen, wird sie über **Aufgabe öffnen** angezeigt.
- Bei einer geänderten Buchung wird die Zeile aktualisiert, eine stornierte Buchung wird entfernt. Wenn alle Buchungen storniert sind, wird auch die Reise oder Veranstaltung entfernt.
- Eine Buchung für jemand anderen, etwa der Flug einer Kollegin, den sie dir weitergeleitet hat, erscheint nicht bei deinen Reisen.

Die meisten Bestätigungen enthalten ihre Details in einem Format, das deine Machine ohne KI lesen kann. Bei anderen, etwa weitergeleiteten Mails oder Buchungen über eine kleine Buchungsseite, liest dein [Modell](model.md) die Mail im Hintergrund, jeweils einige auf einmal. Wenn du dich deinem Nutzungslimit näherst, wartet es. Buchungsmails aus dem Jahr deines [Verlaufs](history.md), das deine Machine aufbewahrt, werden im Hintergrund gelesen, sobald der Verlauf geladen ist.

## Meeting-Notizen und Transkript

Die Details eines Meetings bestehen aus zwei Teilen. **Notizen** ist die Zusammenfassung mit Entscheidungen und Aufgaben. Das **Transkript** enthält Wort für Wort, was gesagt wurde. Es ist zunächst eingeklappt und zeigt an, wie lange es dauert. Mit **Anzeigen** öffnest du es.

Wenn die Inhalte nicht geladen werden, versucht es etwa eine halbe Minute lang selbstständig erneut. Tippe danach auf **Erneut versuchen**.

Für beide gibt es jeweils **Notizen hinzufügen** oder **Transkript hinzufügen**, **Datei hochladen** für eine Markdown- oder Textdatei sowie **Bearbeiten** und **Entfernen** (zweimal tippen). Was du zu einem Teil hinzufügst, bleibt dort. Bei einem Meeting, das du ändern kannst, öffnet **Notizen** unter dem Formular die Notizen.

Wenn [Zoom](zoom.md), [Google Meet](google-meet.md) oder [Granola](granola.md) verbunden ist, werden die Notizen unter „Notizen“ und das Transkript unter „Transkript“ angezeigt, gekennzeichnet mit **Von Zoom**, **Von Google Meet** oder **Von Granola**. Sie ersetzen niemals Inhalte, die du hinzugefügt hast. Wenn beides vorhanden ist, wird beides angezeigt.

Notizen können auch im Kalendereintrag des Meetings selbst enthalten sein, nachdem es begonnen hat, oder per Mail von Zoom oder Gemini eingehen. Nach dem Meeting erstellt The Machine daraus nur dann Aufgaben, wenn die nächsten Schritte klar sind. Wenn dieselben Notizen auf zwei Wegen eingehen, entsteht nur eine Aufgabe. Als Quelle ist das Meeting angegeben: „Quelle: Notizen zu“ dem Meeting.

Bei einem Meeting mit Transkript, aber ohne Notizen, gibt es **Notizen erstellen**. The Machine erstellt sie anhand des Transkripts: eine kurze Zusammenfassung, Entscheidungen und Aufgaben mit den jeweils zuständigen Personen, in der Sprache des Meetings.

Der Status **Notizen werden geschrieben…** wird angezeigt. Die Erstellung läuft weiter, wenn du das Meeting schließt. Bei einem langen Transkript dauert es einige Minuten und verwendet dein eigenes Modell. Die Notizen sind mit **Von The Machine geschrieben** gekennzeichnet und ersetzen niemals Notizen, die du hinzugefügt hast.

The Machine kann auch selbst Notizen hinzufügen. Bitte sie in einem Aufgaben-Chat darum, zum Beispiel mit „Füge das Transkript zum heutigen Board-Meeting hinzu“. Ein Transkript wird unter „Transkript“ eingefügt, eine Zusammenfassung unter „Notizen“. Bei Meetings mit solchen Inhalten wird im Kalender **Notizen** oder **Transkript** angezeigt.

The Machine liest beides, um die Nachfassnachrichten zum Meeting zu finden. Sie sind wie das Meeting geschäftlich oder privat und werden nur dann mit deinem Team geteilt, wenn das Meeting ebenfalls geteilt wird.

Das Meeting lässt sich überall mit diesen Details öffnen: auf einer Zeitleiste, in einer Nachrichtensuche oder als Quelle einer Aufgabe. Über **Ursprüngliche Einladung** unten wird die Einladung so angezeigt, wie sie eingegangen ist.

## Termin hinzufügen oder ändern

Deinen eigenen Google-Kalender kannst du hier ändern. Outlook und andere Kalender werden nur angezeigt. Über **Neuer Termin** fügst du einen Termin hinzu (auf dem Handy über **+** in der oberen Leiste): Wähle den Kalender, einen Titel und die Uhrzeit aus. Klicke auf einen Termin ohne Gäste in diesem Kalender, um ihn zu ändern oder über **Löschen** zu löschen (zweimal tippen).

**Wo** schlägt während der Eingabe Orte vor: zuerst Orte, die du bereits verwendet hast, und deine Organisationen, danach Adressen von [OpenStreetMap](https://www.openstreetmap.org), einem kostenlosen Kartendienst. Nur die von dir eingegebenen Wörter werden zur Suche gesendet. Wähle einen Vorschlag aus oder behalte deinen eigenen Text.

Über **Einladen** kannst du Personen aus deinem Graph oder beliebige E-Mail-Adressen hinzufügen. Diese Option gibt es nur in deinem eigenen Kalender. Über der Schaltfläche steht, wer eingeladen wird. Die Schaltfläche zeigt die Anzahl an: **Hinzufügen und 2 einladen**. Google verschickt die Einladungen erst, wenn du darauf tippst. Ohne Gäste wird niemand eingeladen oder über Änderungen benachrichtigt.

Eine Aufgabe kann ebenfalls eine Änderung vorschlagen, zum Beispiel eine Abholung, die du hinzufügen kannst. Es wird genau angezeigt, was sich ändert. Die Änderung erfolgt erst, wenn du auf **Hinzufügen**, **Speichern** oder **Löschen** tippst.

Noch keine Meetings? Wenn kein Kalender verbunden ist, öffnet **Kalender verbinden** die Verbindungen. Verbinde [Google Kalender](google-calendar.md), [Outlook-Kalender](microsoft.md) oder [einen anderen Kalender](other-calendars.md).

## Überschneidungen mit deinem anderen Kalender

Wenn sich ein geschäftliches Meeting mit einem Termin in deinem persönlichen Kalender überschneidet oder umgekehrt, erstellt The Machine eine Aufgabe zum neueren der beiden Termine. Sie kann einen kurzen Text zum Verschieben entwerfen oder vorschlagen, den Termin abzusagen. Es wird nichts gesendet, bevor du es bestätigst.

Wenn sich ein Termin mit mehreren anderen überschneidet, gibt es eine Aufgabe zu diesem Termin. Solange sie offen ist, werden neue Überschneidungen hinzugefügt. Sobald sie erledigt oder verworfen ist, wird sie nur wieder erstellt, wenn ein Meeting später erstellt oder geändert wird.

Ganztägige, freie und vorläufige Termine zählen nie. Jede Überschneidung wird nur einmal angezeigt. Auch Googles Arbeitsort, Fokuszeit und Abwesenheit zählen nicht. Ebenso wenig ein eigener Blocker mit mehreren Meetings, zum Beispiel ein Bürotag. Nur die Meetings darin können sich überschneiden. Ein Blocker ohne andere Personen und ohne Meetings, etwa ein Flug, kann sich weiterhin mit einem Termin überschneiden, an dem andere Personen teilnehmen.

Eine geschäftliche Aufgabe weist nur auf einen Konflikt hin, damit dein Team den persönlichen Termin nicht sieht. Nur du siehst, womit er sich überschneidet: die ersten beiden Termine und dann die Anzahl weiterer. Eine Aufgabe, bei der du nichts unternommen hast, wird automatisch geschlossen, wenn der Konflikt zu einem anderen Termin gehört oder sich herausstellt, dass es gar keiner war.

## Vorbereitung auf deine Meetings

Vor einem Meeting mit Personen von außerhalb deines Unternehmens erstellt The Machine eine Aufgabe: **Vorbereiten auf** das Meeting. Sie enthält ein kurzes Briefing:

- **Wer:** Wer die Personen sind, basierend auf deinem Graph, und, wenn bekannt, mit Informationen zu ihrem Hintergrund.
- **Organisation:** Was ihr Unternehmen tut, für wen und zu welchem Preis, sofern das für das Meeting relevant ist.
- **Bisher:** Was besprochen, gefragt und angeboten wurde und wo die Dinge stehen. Nach dem Meeting werden diese Nachrichten als Quellen der Aufgabe angezeigt.
- **Früher vereinbart:**, **Seitdem geändert:** und **Noch offen:** Ergebnisse früherer Meetings mit denselben Personen. Jede Zeile verweist auf das Meeting oder die Nachricht, aus der sie stammt.
- **Offene Versprechen:** Was du oder die anderen Personen noch schulden, basierend auf den Versprechen auf deiner Machine.
- **Offene Fragen:** Was noch unbeantwortet ist.
- **Entscheiden oder mitbringen:** Was geklärt oder mitgebracht werden muss und was den anderen Personen wahrscheinlich wichtig ist.

Das Briefing wird an einem Werktag morgens erstellt: am Tag des Meetings, wenn es nachmittags stattfindet, andernfalls am vorherigen Werktag. Es ist zum Lesen gedacht: Wenn du es gelesen hast, markiere es als **Erledigt**. Ein Versprechen oder eine Frage darin, für das oder die etwas getan werden muss, erhält eine eigene Aufgabe.

Frag im Chat zum Meeting danach oder ergänze dein Wissen: The Machine antwortet oder fügt deine Notiz in das Briefing ein, zum Beispiel unter **Entscheiden oder mitbringen**, und lernt daraus. Aus einem Briefing wird nichts gesendet.

Frühere Meetings werden berücksichtigt, wenn an beiden Personen von außerhalb teilnehmen. Dabei spielen weder der Name des Meetings noch die verwendete Adresse eine Rolle. The Machine liest die Notizen, die deine Machine gespeichert hat: deine Notizen, die deiner Meeting-App oder Notizen, die dir per Mail geschickt wurden. Wenn es keine solchen Notizen gibt, liest sie das Transkript oder die Notizen im Kalendereintrag. Die neuesten Inhalte zählen am meisten. Ein Punkt, der später geklärt wurde, wird nicht mehr als offen angezeigt.

Auch Notizen und Nachrichten aus dem [Verlauf](history.md) zählen. So kennt das Briefing auch Meetings von vor deinem Einstieg.

Ein geschäftliches Briefing liest keine privaten Notizen und keine Inhalte von der Machine einer anderen Person. Der Text bleibt bei dir: Bei einer Übergabe wird er nicht mitgegeben und kann nicht zur Prüfung verschickt werden. Wenn keine Notizen vorhanden sind, werden diese Zeilen nicht angezeigt.

Das Briefing verwendet, was bereits auf deiner Machine gespeichert ist. Bei einem ersten Meeting mit jemandem aus einem Unternehmen liest es außerdem die Startseite der Unternehmenswebsite.

Zusätzlich wird kurz im Web nach dem Namen und dem Unternehmen gesucht. Dafür wird der Suchanbieter verwendet, den du in OpenClaw eingerichtet hast. Andernfalls wird deine eigene Anmeldung bei ChatGPT oder Claude verwendet, wodurch ein kleiner Teil deines jeweiligen Tarifs verbraucht wird. Wenn du einen OpenAI-API-Schlüssel oder ein anderes Modell verwendest und keinen Suchanbieter eingerichtet hast, wird nichts gesucht. Um nur die Suche über deine Anmeldung zu deaktivieren, setze `meeting_prep_signin_search` auf `false` in `config.json`.

An die Suche werden nur der öffentliche Name, der Unternehmensname und die Website der Person übermittelt, niemals deine Nachrichten. Die Suchergebnisse enthalten einen Link und werden 30 Tage lang wiederverwendet. Bei ChatGPT nennt das Modell den Link, aber nichts überprüft ihn. Öffne ihn, bevor du dich auf die Angaben verlässt. Im Aufgaben-Chat wird **Hat im Web gesucht** angezeigt.

So kann ein erstes Meeting, zu dem du zugesagt hast, ein Briefing erhalten, bevor ihr ein Wort gewechselt habt: Was das Unternehmen tut, was das für dich bedeutet und, wenn bekannt, wer die Person ist. Wenn nur ein Vorname vorliegt, werden Suchergebnisse nur übernommen, wenn sie auf genau eine Person hindeuten. Wenn **Arbeitskontakte nachschlagen** deaktiviert ist (Einstellungen, Sicherheit), wird nichts nachgeschlagen oder gesucht.

Bei wiederkehrenden Meetings wird nur dann ein Briefing erstellt, wenn es seit dem letzten Meeting etwas Neues gibt: eine Nachricht, Notizen oder ein Versprechen. Das Briefing hebt die Neuigkeiten hervor und wiederholt nicht das letzte Briefing. Es wird erstellt, sobald das vorherige Meeting vorbei ist, höchstens für zwei wiederkehrende Meetings pro Tag.

Ein Meeting nur mit deinem Team erhält nur dann ein Briefing, wenn frühere Notizen derselben Serie (oder desselben Titels, sofern eine Person aus deinem Team teilgenommen hat) noch etwas für dich offenlassen: einen eigenen offenen Schritt, eine an dich gerichtete Frage, eine noch zu treffende Entscheidung oder ein Versprechen von dir. Offene Schritte, für die nur Kolleginnen oder Kollegen zuständig sind, reichen nicht aus. Es werden keine Informationen zu deinen Kolleginnen und Kollegen nachgeschlagen. Wenn möglich, kommt das Briefing am Morgen des Meetings.

Wenn es nichts Hilfreiches zu sagen gibt, wird keine Aufgabe erstellt. Für private und abgesagte Meetings gibt es kein Briefing. Wird ein Meeting verschoben, bleibt die Aufgabe erhalten und zeigt die neue Uhrzeit. Ein verworfenes Briefing wird nicht erneut erstellt. Die Aufgabe zu einem abgesagten Meeting wird automatisch geschlossen.

Wenn eine Aktualisierung den Inhalt eines Briefings ändert, werden offene Briefings zu bevorstehenden Meetings einmal neu erstellt. Titel, Quellen und Position in deiner Liste bleiben gleich. Briefings, die du geändert, zurückgestellt oder geschlossen hast, bleiben unverändert. Das gilt auch für Briefings zu Meetings, die in den nächsten Minuten beginnen.

Die Details eines Meetings zeigen die zugehörige Aufgabe unter **Aufgabe**, direkt vom Chat aus erreichbar.
