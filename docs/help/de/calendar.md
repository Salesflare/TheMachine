---
title: Kalender
area: calendar
summary: Die kommende Woche auf einen Blick: Meetings, fällige Aufgaben, zurückgestellte Aufgaben und Versprechen.
covers: tab:calendar
code: dashboard.html, meeting_notes.py, meeting_writer.py, machine/meetings/calendar_clashes.py, meeting_prep.py, meeting_rehearsal.py, trip_notes.py, event_notes.py, machine/meetings/bookings.py
order: 1
translated: 1c012dc82573c0b0
---
## Was angezeigt wird

Deine Tage ab heute, mit:

- Meetings aus den Kalendern, die du verbunden hast,
- Aufgaben, die an diesem Tag fällig sind, und zurückgestellten Aufgaben an dem Tag, an dem sie wieder anstehen,
- Rückfragen zu übergebener Arbeit,
- Versprechen mit einem Datum,
- [Reisen und Veranstaltungen](calendar.md#trips-and-events) aus Buchungs- und Ticketmails.

Ein Meeting, das in zwei Kalendern steht, wird nur einmal angezeigt. Ein Kalender, den jemand mit dir geteilt hat, zeigt die Termine der Person dezent und mit ihrem Vornamen an. Daraus entstehen nie Aufgaben. Ganztägige und mehrtägige Termine werden an jedem Tag, den sie umfassen, als ganztägig angezeigt. In der Agenda steht eine Reise an jedem ihrer Tage ganz oben. In der Wochen- und Monatsansicht wird sie als ein Balken über ihre Tage angezeigt, zum Beispiel „Lissabon-Reise“.

Ein gemeinsamer Plan zählt als ein Versprechen und ist mit „Mit“ und dem Namen der anderen Person markiert. Ein Versprechen zu einem Meeting an diesem Tag mit derselben Person steht in der Zeile des Meetings.

**Überfällig** steht ganz oben. Bei einem Meeting mit einer offenen Aufgabe wird angezeigt, ob **Vorbereitung bereit** ist, ob sie **Wird vorbereitet**, während The Machine daran arbeitet, oder ob es eine **Aufgabe** gibt. Eine Aufgabe, die erledigt aussieht, weil du schon geantwortet hast oder ihr Durchlauf sie als erledigt erkannt hat, wird nicht als **Fällig** angezeigt.

## Agenda, Woche oder Monat

- **Agenda** zeigt die einzelnen Tage. Scrolle nach unten zu späteren Tagen oder nach oben zu früheren. Über **Frühere Tage anzeigen** gelangst du ebenfalls zu früheren Tagen. Die Ansicht reicht bis eine Woche vor dem Verbinden deines Kalenders zurück. Oben steht, ab welchem Tag sie angezeigt wird. Sobald der [Verlauf](history.md) geladen ist, reicht sie ungefähr ein Jahr zurück.
- **Woche** zeigt eine Übersicht von Montag bis Sonntag. Auf dem Handy werden drei Tage angezeigt.
- **Monat** zeigt den ganzen Monat. Auf dem Computer werden bis zu drei Einträge pro Tag angezeigt. Auf dem Handy erscheinen Punkte. Tippe auf einen Tag, um die Einträge für diesen Tag zu sehen.

Mit **Heute**, ‹ und › oben wechselst du zwischen Wochen oder Monaten. Die ausgewählte Ansicht wird auf diesem Gerät gespeichert.

In der Wochenübersicht stehen gleichzeitige Termine nebeneinander, ohne dass sie unleserlich werden. Weitere Termine werden als **+N** angezeigt. Damit öffnest du diesen Tag in der Agenda.

## Etwas öffnen

Wähle eine Zeile aus, um den Chat der Aufgabe, das Versprechen, die Reise oder Veranstaltung oder das Meeting zu öffnen. Bei einem Meeting, das du hier nicht ändern kannst, zum Beispiel dem Meeting einer anderen Person oder einem Meeting mit Gästen, werden die Details angezeigt: wann und wo es stattfindet und wer dabei ist. Personen, die dein Graph kennt, sowie die Organisationen und Projekte des Meetings sind mit ihren jeweiligen Seiten verknüpft. Wird eine Person in der Einladung nicht namentlich genannt, erscheint der Name, den dein Graph für sie gespeichert hat, oder andernfalls ihre Adresse.

Bei einem Meeting mit einer Aufgabe öffnet die Zeile das Meeting. Über das Label (**Aufgabe**, **Vorbereitung bereit**) öffnest du die Aufgabe. Auf dem Handy öffnest du das Meeting und tippst unter **Aufgabe** auf die Aufgabe.

Über **In Google Calendar öffnen** (oder **In Outlook öffnen**) im Menü **⋮** oben rechts öffnest du den Termin dort. Beim Ansehen wird nichts geändert.

Ein für ein Meeting gebuchter Meetingraum wird unter dem Ort angezeigt, nie als Person oder in deinem Graph.

Ein Meeting-Link wird mit seinem Dienst angezeigt, zum Beispiel Zoom, Google Meet oder Teams, oder als **Videoanruf**. Öffne das Meeting, um teilzunehmen.

Dateien, die an eine Google-Calendar-Einladung angehängt sind, werden unter **Dateien** angezeigt. Jede Datei ist mit ihrem Speicherort verknüpft. Deine Machine speichert nur den Titel und den Link, nie die Datei selbst.

## Reisen und Veranstaltungen

Wenn eine Flug-, Hotel-, Ferienwohnungs-, Zug-, Bus-, Fähr-, Mietwagen-, Taxi- oder Flughafenparkplatzbuchung in deinem Postfach eingeht, fügt deine Machine sie einer Reise hinzu. Buchungen für dieselbe Reise werden zu einer Reise zusammengefasst, unabhängig davon, aus welchem deiner Postfächer sie stammen: der Zug zum Flughafen, die Flüge, das Auto, die Unterkunft und die Rückfahrt. Buchungen werden zusammengefasst, wenn sich ihre Tage überschneiden oder eine dort beginnt, wo die andere endet.

Die Reise wird als ein Balken über ihre Tage angezeigt. Öffne sie, um alle Buchungen in zeitlicher Reihenfolge mit Uhrzeit, Adresse, Buchungscode und Sitzplatz zu sehen.

Tickets für ein Konzert, ein Spiel, ein Festival oder eine Konferenz werden als eine Veranstaltung pro Event zusammengefasst. Angezeigt werden der Veranstaltungsort, der Buchungscode, der Sitzplatz und die Anzahl der Tickets. Eine zweite Bestellung für dieselbe Veranstaltung wird derselben Veranstaltung hinzugefügt. Eine Veranstaltung, die über dein berufliches Postfach gebucht wurde, ist als Arbeit gekennzeichnet, alle anderen als Privat. Tickets für etwas, das während einer Reise stattfindet, werden stattdessen der Reise hinzugefügt.

Bei einer bevorstehenden Reise weist deine Machine auf fehlende Buchungen hin, zum Beispiel **Für 2 Nächte keine Unterkunft gebucht** oder darauf, dass keine Fahrt vom Flughafen zum Hotel gebucht ist. Diese Zeilen werden dezent angezeigt und mit **Keine Buchung** gekennzeichnet. Bei einer Reise ganz ohne Unterkunft gibt es keinen Hinweis auf fehlende Übernachtungen.

- In jeder Zeile steht, woher die Buchung stammt, zum Beispiel **Von Example Tickets**. Öffne die Zeile, um die Mail aufzurufen.
- Wenn aus der Mail eine Aufgabe entstanden ist, zum Beispiel die Tickets zu bezahlen, wird sie über **Aufgabe öffnen** angezeigt.
- Änderungen an einer Buchung werden in ihrer Zeile übernommen. Stornierte Buchungen werden entfernt. Wenn alle Buchungen storniert sind, wird auch die Reise oder Veranstaltung entfernt.
- Eine Buchung für jemand anderen, zum Beispiel ein Flug einer Kollegin, der an dich weitergeleitet wurde, erscheint nicht bei deinen Reisen.

Die meisten Bestätigungen enthalten ihre Details in einem Format, das deine Machine ohne KI lesen kann. Bei anderen, zum Beispiel weitergeleiteten Mails oder Mails kleiner Buchungsseiten, liest dein [Modell](model.md) die Mail im Hintergrund, einige nach der anderen. Wenn du dich deinem Nutzungslimit näherst, wartet es. Buchungsmails aus dem Jahr des [Verlaufs](history.md), das deine Machine speichert, werden im Hintergrund gelesen, sobald der Verlauf geladen ist.

## Meetingnotizen und Transkript

Die Details eines Meetings bestehen aus zwei Teilen. **Notizen** enthalten die Zusammenfassung: Entscheidungen und Aufgaben. Das **Transkript** enthält wortwörtlich, was gesagt wurde. Es ist zunächst eingeklappt und zeigt an, wie lang es ist. Über **Anzeigen** öffnest du es.

Wenn die Inhalte nicht geladen werden, versucht es etwa eine halbe Minute lang automatisch erneut. Danach kannst du auf **Erneut versuchen** tippen.

Für jeden Teil gibt es eine eigene Option **Notizen hinzufügen** oder **Transkript hinzufügen** sowie **Datei hochladen** für eine Markdown- oder Textdatei, **Bearbeiten** und **Entfernen** (tippe zweimal). Was du zum einen Teil hinzufügst, bleibt dort. Bei einem Meeting, das du ändern kannst, öffnest du die Notizen über **Notizen** unter dem Formular.

Wenn [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md), [Fireflies](fireflies.md) oder [Notion](notion.md) verbunden ist, erscheinen die Notizen unter „Notizen“ und das Transkript unter „Transkript“. Sie sind mit **Von Zoom**, **Von Google Meet**, **Aus Teams**, **Von Granola**, **Von Fireflies** oder **Aus Notion** gekennzeichnet. Sie ersetzen nie deine eigenen Inhalte. Sind beide vorhanden, werden beide angezeigt.

Notizen können auch im Kalendereintrag des Meetings selbst stehen, nachdem es begonnen hat, oder per Mail von Zoom oder Gemini eingehen. Nach dem Meeting erstellt The Machine daraus nur dann Aufgaben, wenn daraus klare nächste Schritte hervorgehen. Dieselben Notizen, die auf zwei Wegen eingehen, ergeben nur eine Aufgabe. Als Quelle wird das Meeting angegeben: „Quelle: Notizen aus“ dem Meeting.

Versprechen, die in einem Meeting für dich gemacht werden, werden ebenfalls erfasst, auch in Notizen, die eine Teamkollegin weiterleitet. Bei zwei Dingen wird zuerst geprüft: wenn jemand, mit dem du noch nie zu tun hattest, behauptet, du hättest unbezahlter Arbeit, einem niedrigeren Preis oder einer Zahlung zugestimmt, oder wenn du gebeten wirst, etwas an eine Adresse zu senden, die du noch nie verwendet hast.

Wenn Notizen oder ein Transkript zu einem Meeting eingehen, erstellt The Machine automatisch eigene Notizen. Sie sind mit **The Machine mit Kontext** gekennzeichnet. Sie erscheinen neben deinen Notizen und denen der App und ersetzen sie nie.

Sie enthalten eine kurze Zusammenfassung, Entscheidungen und Aufgaben mit den jeweils zuständigen Personen, in der Sprache des Meetings. Hinzu kommen ein oder zwei Abschnitte, die zur Art des Meetings passen, zum Beispiel Einwände bei einem Verkaufsgespräch. Damit Namen und Rollen stimmen, liest The Machine das Transkript (andernfalls die Notizen der App), die eingeladenen Personen, wie dein Graph sie kennt, frühere Meetings mit ihnen und offene Versprechen.

Namen, die im Transkript falsch verstanden wurden, werden so geschrieben, wie dein Graph sie kennt. Wenn The Machine sich nicht sicher ist, sagt sie das dazu: „Dentrion (wahrscheinlich Deltrian)“. Personen ohne Namen bekommen nur dann einen Namen, wenn klar ist, wer sie sind. Ein im Meeting genannter Beruf oder eine Organisation wird unter **Personen** angezeigt und von deinem Graph übernommen.

Unter **Mit dem Deck abgeglichen** werden Zahlen, Namen oder Fakten aufgelistet, die im Meeting genannt wurden, aber von einer geteilten Datei abweichen. Dafür werden Dateien geprüft, die rund um das Meeting mit den Gästen per Mail geteilt wurden, sowie passende eigene Dokumente aus [Docs](docs.md), [Notion](notion.md) oder [Obsidian](obsidian.md). Die geprüften Dateien werden genannt.

Die Prüfung läuft pro Meeting einmal auf deinem günstigeren Hintergrundmodell und innerhalb deiner Nutzungslimits. Während die Notizen erstellt werden, steht beim Meeting **Notizen werden geschrieben…**. Falls es nicht geklappt hat, kannst du es über **Erneut versuchen** erneut starten.

The Machine kann die Notizen auch hinzufügen. Bitte sie in einer Aufgabe darum, zum Beispiel mit „Füge das Transkript zum heutigen Board-Meeting hinzu“. Ein Transkript kommt unter „Transkript“, eine Zusammenfassung unter „Notizen“. Bei einem Meeting mit solchen Inhalten steht im Kalender **Notizen** oder **Transkript**.

The Machine liest beides, um die Nachfassnachrichten des Meetings zu erfassen. Sie sind wie das Meeting als Arbeit oder privat gekennzeichnet und werden nur dann mit deinem Team geteilt, wenn das Meeting ebenfalls geteilt wird.

Ein Meeting wird überall mit diesen Details geöffnet, wo du es findest: in einer Timeline, in einer Nachrichtensuche oder als Quelle einer Aufgabe. Über **Ursprüngliche Einladung** im Menü **⋮** oben rechts wird die Einladung so angezeigt, wie sie eingegangen ist. Auf dem Handy öffnet sie sich in einem eigenen Bildschirm. Über **Zurück** oben links oder die Zurück-Funktion deines Handys kehrst du zur vorherigen Ansicht zurück.

## Termin hinzufügen oder ändern

Deinen eigenen Google-Kalender kannst du hier ändern. Outlook und andere Kalender werden nur angezeigt. Über **Neuer Termin** fügst du einen Termin hinzu. Auf dem Handy findest du die Option unter **+** in der oberen Leiste. Wähle den Kalender, einen Titel und die Uhrzeit aus. Wähle einen Termin ohne Gäste in diesem Kalender aus, um ihn zu ändern oder über **Löschen** zu entfernen (tippe zweimal).

Unter **Ort** werden während der Eingabe passende Orte vorgeschlagen: zuerst Orte, die du schon verwendet hast, und deine Organisationen, dann Adressen von [OpenStreetMap](https://www.openstreetmap.org), einem kostenlosen Kartendienst. Zur Suche werden nur die Wörter gesendet, die du eingibst. Wähle einen Vorschlag aus oder behalte deinen eigenen Text.

Bei einer selbst gehosteten Machine kannst du auch deine eigene Photon-Adresssuche auswählen oder sie ausschalten: `place_search` in `config.json`.

Über **Einladen** fügst du Personen aus deinem Graph oder eine beliebige E-Mail-Adresse hinzu. Das ist nur in deinem eigenen Kalender möglich. Über der Schaltfläche stehen die eingeladenen Personen. Die Schaltfläche zeigt ihre Anzahl an: **Hinzufügen und 2 einladen**. Google verschickt die Einladungen erst, wenn du darauf tippst. Ohne Gäste wird niemand eingeladen und niemand erhält eine Aktualisierung.

Eine Aufgabe kann ebenfalls eine Änderung vorschlagen, zum Beispiel einen Abholtermin. Es wird genau angezeigt, was geändert wird. Erst wenn du **Hinzufügen**, **Speichern** oder **Löschen** auswählst, wird die Änderung vorgenommen.

Noch keine Meetings? Wenn du keinen Kalender verbunden hast, öffnet **Kalender verbinden** die Verbindungen. Verbinde [Google Kalender](google-calendar.md), [Outlook Calendar](microsoft.md) oder [einen anderen Kalender](other-calendars.md).

## Konflikte mit deinem anderen Kalender

Wenn sich ein berufliches Meeting mit etwas in deinem persönlichen Kalender überschneidet oder umgekehrt, erstellt The Machine eine Aufgabe zum neueren der beiden Termine. Sie kann eine kurze Nachricht verfassen, um den Termin zu verschieben, oder anbieten, ihn abzusagen. Es wird nichts verschickt, bevor du es bestätigst.

Überschneidet sich ein Termin mit mehreren anderen, gibt es dafür nur eine Aufgabe. Solange sie offen ist, werden weitere Überschneidungen hinzugefügt. Sobald sie erledigt oder verworfen wurde, wird sie nur durch ein Meeting wieder geöffnet, das später erstellt oder geändert wird.

Ganztägige, freie und vorläufige Termine werden nie berücksichtigt. Jeder Konflikt wird nur einmal gemeldet. Auch Googles Arbeitsort, Fokuszeit und Abwesenheit werden nicht berücksichtigt. Das gilt ebenso für einen eigenen Terminblock mit anderen Meetings darin, zum Beispiel einen Bürotag. Nur die Meetings innerhalb des Blocks können zu Konflikten führen. Ein Block ohne andere Personen und ohne Meetings, zum Beispiel ein Flug, kann sich dagegen mit einem Termin überschneiden, an dem andere Personen teilnehmen.

Eine Aufgabe für die Arbeit weist nur auf einen Konflikt hin. Dein Team sieht den persönlichen Termin daher nie. Nur du siehst, womit er kollidiert: die ersten beiden Termine und anschließend die Anzahl weiterer. Eine Aufgabe, mit der du nichts gemacht hast, wird automatisch geschlossen, wenn ihr Konflikt inzwischen zu einer anderen Aufgabe gehört oder sich als gegenstandslos herausgestellt hat.

## Bereit für deine Meetings

Vor einem Meeting mit Personen außerhalb deines Unternehmens erstellt The Machine eine Aufgabe: **Vorbereiten auf** das Meeting. Sie enthält ein kurzes Briefing:

- **Wer:** Wer die Personen sind, basierend auf den Informationen in deinem Graph, ergänzt um Angaben zu ihrem Hintergrund, sofern bekannt.
- **Organisation:** Was das Unternehmen der Personen für wen und zu welchem Preis anbietet, sofern das für das Meeting wichtig ist.
- **Bisher:** Was besprochen, gefragt und angeboten wurde und wie der aktuelle Stand ist. Nach dem Meeting sind diese Nachrichten die Quellen der Aufgabe.
- **Früher vereinbart:**, **Seitdem geändert:** und **Noch offen:** Ergebnisse früherer Meetings mit denselben Personen. Jede Zeile verweist auf das Meeting oder die Nachricht, aus der sie stammt.
- **Offene Versprechen:** Was du oder die anderen noch erledigen müsst, basierend auf den Versprechen auf deiner Machine.
- **Offene Fragen:** Was noch unbeantwortet ist.
- **Entscheiden oder mitbringen:** Was geklärt oder mitgebracht werden sollte und was den anderen wahrscheinlich wichtig ist.

Das Briefing erscheint am Morgen eines Werktags: am Tag des Meetings, wenn es nachmittags stattfindet, andernfalls am Werktag davor. Es dient zum Lesen und wird als **Erledigt** markiert, sobald du es gelesen hast. Ein Versprechen oder eine Frage darin, das oder die erledigt werden muss, erhält eine eigene Aufgabe.

Frag im Chat des Meetings danach oder ergänze dein Wissen. The Machine beantwortet deine Frage oder arbeitet deine Notiz in das Briefing ein, zum Beispiel unter **Entscheiden oder mitbringen**, und lernt daraus. Aus einem Briefing wird nichts verschickt.

**Dieses Meeting üben** ist eine frühe Vorschau. Die Funktion ist ausgeschaltet, bis `meeting_practice` im [Konfigurationsleitfaden](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) sie einschaltet.

Wenn die Funktion eingeschaltet ist und ein Briefing für die Arbeit bereits frühere Informationen enthält sowie etwas geklärt werden muss, wähle **Dieses Meeting üben**. Wenn du möchtest, kannst du ein Ziel hinzufügen. Tippe oder verwende das Mikrofon, überprüfe den erkannten Text und tippe dann auf **Antworten**. Eine Simulation stellt bis zu drei Fragen, die auf dem Briefing und deinen Antworten basieren. Sie weiß nicht, was jemand denkt. Wenn eine lokale Stimme verfügbar ist, kann sie die Fragen vorlesen, nachdem du das Mikrofon verwendet hast.

Wenn [Live sprechen](talk-live.md) eingerichtet ist, kannst du stattdessen **Per Sprache üben** auswählen und laut üben. Die simulierte Person spricht zuerst und reagiert auf das, was du sagst. Die Übung dauert bis zu 10 Minuten. Ihre Beiträge werden als **Simulation** angezeigt. Gesagtes wird nicht im Chat der Aufgabe gespeichert.

Wähle nach einer Antwort **Feedback ansehen**, um eine verpasste Gelegenheit und eine bessere Antwort zu erhalten, sofern das Briefing genügend Informationen enthält. Für die Übung gelten deine Modell- und Spracheingabeeinstellungen. Sie kann nichts genehmigen, keine Nachrichten senden, keine Versprechen machen und The Machine nichts beibringen. Schließe die Übung, um sie zu verwerfen. Verwende den normalen Chat für Änderungen, die du behalten möchtest.

Frühere Meetings zählen, wenn bei beiden eine Person von außerhalb dabei ist, unabhängig davon, wie das Meeting hieß und welche Adresse verwendet wurde. The Machine liest die Notizen, die deine Machine gespeichert hat: deine, die deiner Meeting-App oder Notizen, die dir per Mail geschickt wurden. Andernfalls liest sie das Transkript oder die Notizen im Kalendereintrag. Die neuesten Informationen zählen am meisten. Was später geklärt wurde, wird nicht mehr als offen angezeigt.

Auch Notizen und Nachrichten aus dem [Verlauf](history.md) werden berücksichtigt. So enthält ein Briefing Informationen zu Meetings, die vor deinem Einstieg stattgefunden haben.

Ein Briefing für die Arbeit liest keine persönlichen Notizen und nichts von der Machine einer anderen Person. Der Text bleibt bei dir: Bei einer Übergabe wird er nicht mitgeschickt und kann nicht zur Prüfung weitergegeben werden. Ohne Notizen werden diese Zeilen nicht angezeigt.

Das Briefing verwendet Informationen, die bereits auf deiner Machine gespeichert sind. Bei einem ersten Meeting mit jemandem aus einem Unternehmen wird zusätzlich die Startseite der Unternehmenswebsite gelesen.

Außerdem wird eine kurze Websuche nach dem Namen der Person und dem Unternehmen durchgeführt. Dafür wird der Suchanbieter verwendet, den du in OpenClaw eingerichtet hast. Andernfalls wird deine eigene Anmeldung bei ChatGPT oder Claude verwendet, was einen kleinen Teil deines Tarifs beansprucht. Wenn du einen OpenAI-API-Schlüssel oder ein anderes Modell verwendest und keinen Suchanbieter eingerichtet hast, wird nichts gesucht. Wenn du nur die Suche über die Anmeldung deaktivieren möchtest, setze `meeting_prep_signin_search` in `config.json` auf `false`.

An die Suche werden nur der öffentliche Name, der Unternehmensname und die Website der Person übermittelt, nie deine Nachrichten. Die Suchergebnisse enthalten einen Link und werden 30 Tage lang wiederverwendet. Bei ChatGPT gibt das Modell den Link an, und die Angaben werden nicht überprüft. Öffne den Link, bevor du dich auf die Angaben verlässt. Im Chat der Aufgabe wird **Hat im Web gesucht** angezeigt.

So kann ein Meeting, dem du zum ersten Mal zugesagt hast, schon vor eurem ersten Gespräch ein Briefing erhalten: was das Unternehmen macht, was das für dich bedeutet und, sofern bekannt, wer die Person ist. Ist nur ein Vorname bekannt, werden Suchergebnisse nur übernommen, wenn sie auf genau eine Person verweisen. Wenn **Arbeitskontakte nachschlagen** ausgeschaltet ist (Einstellungen, Sicherheit), werden keine Kontakte nachgeschlagen und keine Suchanfragen durchgeführt.

Für ein wiederkehrendes Meeting wird nur dann ein Briefing erstellt, wenn es seit dem letzten Termin etwas Neues gibt: eine Nachricht, Notizen oder ein Versprechen. Es enthält die Neuigkeiten, nicht den Inhalt des letzten Briefings. Es erscheint, sobald der vorherige Termin vorbei ist. Pro Tag werden höchstens zwei wiederkehrende Meetings berücksichtigt.

Für ein Meeting nur mit deinem eigenen Team gibt es nur dann ein Briefing, wenn frühere Notizen derselben Serie (oder mit demselben Titel, an dem eine Person aus der Serie teilgenommen hat) einen offenen Punkt für dich enthalten: einen eigenen offenen Schritt, eine an dich gerichtete Frage, eine noch zu treffende Entscheidung oder ein Versprechen, das du gemacht hast. Schritte, die nur Kolleginnen und Kollegen erledigen müssen, lösen kein Briefing aus. Deine Kolleginnen und Kollegen werden nicht nachgeschlagen. Wenn möglich, erscheint das Briefing am Morgen des Meetings.

Wenn es nichts Nützliches zu sagen gibt, wird keine Aufgabe erstellt. Für private und abgelehnte Meetings gibt es keine Briefings. Wird ein Meeting verschoben, bleibt die Aufgabe bestehen und erscheint zur neuen Uhrzeit. Ein verworfenes Briefing kommt nicht wieder. Die Aufgabe eines abgesagten Meetings wird automatisch geschlossen.

Wenn eine Aktualisierung den Inhalt eines Briefings verändert, werden offene Briefings für noch bevorstehende Meetings einmal neu erstellt. Titel, Quellen und Position in der Liste bleiben gleich. Ein Briefing, das du geändert, zurückgestellt oder geschlossen hast, bleibt unverändert. Dasselbe gilt für Meetings, die in den nächsten Minuten beginnen.

Die Details des Meetings zeigen die dazugehörige Aufgabe unter **Aufgabe** an. Du kannst sie mit einem Tippen im Chat öffnen.
