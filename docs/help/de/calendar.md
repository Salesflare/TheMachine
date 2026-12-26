---
title: Kalender
area: calendar
summary: Die kommende Woche auf einen Blick: Meetings, fällige Aufgaben, zurückgestellte Aufgaben und Versprechen.
covers: tab:calendar
code: dashboard.html, machine/meetings/meeting_notes.py, machine/briefings/writer.py, machine/meetings/calendar_clashes.py, machine/briefings/prep.py, machine/briefings/rehearsal.py, machine/knowledge/trip_notes.py, machine/knowledge/event_notes.py, machine/meetings/bookings.py
order: 1
translated: 7157c7ccb8e64e7f
---
## Was angezeigt wird

Deine Tage ab heute mit:

- Meetings aus den Kalendern, die du verbunden hast,
- Aufgaben, die an diesem Tag fällig sind, und zurückgestellten Aufgaben an dem Tag, an dem sie wieder anstehen,
- Nachfassnachrichten zu übergebenen Aufgaben,
- Versprechen mit einem Datum,
- [Reisen und Veranstaltungen](calendar.md#trips-and-events) aus deinen Buchungs- und Ticket-Mails.

Ein Meeting in zwei Kalendern wird nur einmal angezeigt. Ein Kalender, den jemand mit dir geteilt hat, zeigt die Termine dieser Person ausgegraut und mit ihrem Vornamen an. Aus diesen Terminen entstehen nie Aufgaben. Ganztägige und mehrtägige Termine werden an jedem Tag, den sie umfassen, als ganztägig angezeigt. In der Agenda steht eine Reise an jedem ihrer Tage ganz oben. In der Wochen- und Monatsansicht erscheint sie als ein Balken über die betreffenden Tage, zum Beispiel „Reise nach Lissabon“.

Ein gemeinsamer Plan ist ein Versprechen, das mit „Mit“ und dem Namen der anderen Person gekennzeichnet ist. Ein Versprechen zu einem Meeting an diesem Tag mit derselben Person steht in der Zeile dieses Meetings.

**Überfällig** steht ganz oben. Bei einem Meeting mit einer offenen Aufgabe wird **Vorbereitung bereit**, **Wird vorbereitet**, während The Machine daran arbeitet, oder **Aufgabe** angezeigt. Eine Aufgabe, die erledigt zu sein scheint (du hast bereits geantwortet oder der Durchlauf hat festgestellt, dass sie erledigt ist), wird nicht als **Fällig** angezeigt.

## Agenda, Woche oder Monat

- **Agenda** zeigt die einzelnen Tage. Scrolle nach unten zu späteren Tagen oder nach oben zu früheren Tagen. Du kannst auch **Frühere Tage anzeigen** wählen. Die Ansicht reicht bis zu einer Woche vor dem Zeitpunkt zurück, an dem du deinen Kalender verbunden hast. Oben steht, ab welchem Tag die Ansicht beginnt. Sobald dein [Verlauf](history.md) geladen ist, reicht sie ungefähr ein Jahr zurück.
- **Woche** zeigt eine Ansicht von Montag bis Sonntag. Auf dem Handy werden drei Tage angezeigt.
- **Monat** zeigt den ganzen Monat. Auf einem Computer werden bis zu drei Einträge pro Tag angezeigt. Auf dem Handy siehst du Punkte. Tippe darauf, um die Termine des Tages aufzurufen.

Mit **Heute**, ‹ und › oben wechselst du zwischen Wochen oder Monaten. Die gewählte Ansicht wird auf diesem Gerät gespeichert.

In der Wochenansicht stehen Termine zur selben Zeit nebeneinander, sodass jeder lesbar bleibt. Die übrigen Termine werden als **+N** angezeigt. Damit öffnest du den betreffenden Tag in der Agenda.

## Etwas öffnen

Klicke auf eine Zeile, um den Chat zur Aufgabe, das Versprechen, die Reise oder Veranstaltung oder das Meeting zu öffnen. Bei einem Meeting, das du hier nicht ändern kannst, etwa weil es jemand anderem gehört oder Gäste hat, werden die Details angezeigt: wann, wo und wer. Personen, die dein Graph kennt, sowie die Organisationen und Projekte, zu denen das Meeting gehört, sind mit ihren jeweiligen Seiten verlinkt. Wird jemand in der Einladung nicht namentlich genannt, erscheint der Name, den dein Graph für die Person kennt, oder andernfalls ihre Adresse.

Bei einem Meeting mit einer Aufgabe öffnet ein Klick auf die Zeile das Meeting. Über die Bezeichnung (**Aufgabe**, **Vorbereitung bereit**) öffnest du die Aufgabe. Auf dem Handy öffnest du das Meeting und tippst unter **Aufgabe** auf die Aufgabe.

**In Google Calendar öffnen** (oder **In Outlook öffnen**) im Menü **⋮** oben rechts öffnet den Termin dort. Das ändert nichts.

Ein für ein Meeting gebuchter Besprechungsraum wird unter „Wo“ angezeigt, nie als Person oder in deinem Graph.

Ein Meeting-Link wird mit dem Namen des Dienstes angezeigt, etwa Zoom, Google Meet oder Teams, oder als **Videoanruf**. Öffne das Meeting, um teilzunehmen.

Dateien, die an eine Google Calendar-Einladung angehängt sind, werden unter **Dateien** angezeigt. Jede Datei ist mit ihrem Speicherort verlinkt. Deine Machine speichert nur den Titel und den Link, nicht die Datei.

## Reisen und Veranstaltungen

Wenn eine Flug-, Hotel-, Ferienhaus-, Zug-, Bus-, Fähr-, Mietwagen-, Taxi- oder Flughafenparkplatzbuchung in deinem Posteingang eingeht, fügt deine Machine sie einer Reise hinzu. Buchungen für dieselbe Reise werden zu einer Reise zusammengefasst, egal aus welchem deiner Postfächer sie stammen: die Zugfahrt zum Flughafen, die Flüge, das Auto, die Unterkunft und die Rückreise. Buchungen werden zusammengeführt, wenn sich ihre Tage überschneiden oder eine direkt an die andere anschließt.

Die Reise wird als ein Balken über die betreffenden Tage angezeigt. Öffne sie, um die einzelnen Buchungen chronologisch mit Uhrzeiten, Adresse, Buchungscode und Sitzplatz zu sehen.

Tickets für ein Konzert, ein Spiel, ein Festival oder eine Konferenz ergeben jeweils eine Veranstaltung mit Ort, Buchungscode, Sitzplatz und Anzahl der Tickets. Eine zweite Bestellung für dieselbe Veranstaltung wird derselben Veranstaltung hinzugefügt. Eine Veranstaltung, die über dein geschäftliches Postfach gebucht wurde, ist geschäftlich, andernfalls privat. Tickets für etwas, das während einer Reise stattfindet, werden stattdessen der Reise hinzugefügt.

Bei einer bevorstehenden Reise weist deine Machine auf fehlende Buchungen hin, zum Beispiel mit **Keine Unterkunft für 2 Nächte gebucht** oder dem Hinweis, dass nichts für die Fahrt vom Flughafen zum Hotel gebucht wurde. Diese Zeilen sind ausgegraut und mit **Keine Buchung** gekennzeichnet. Bei einer Reise ganz ohne Unterkunft gibt es keinen Hinweis auf fehlende Nächte.

- Jede Zeile nennt, von wem die Buchung stammt, zum Beispiel **Von Example Tickets**, und öffnet die entsprechende Mail.
- Wenn aus der Mail eine Aufgabe entstanden ist, etwa die Tickets zu bezahlen, wird sie über **Aufgabe öffnen** angezeigt.
- Eine geänderte Buchung aktualisiert die entsprechende Zeile. Eine stornierte Buchung wird entfernt. Wenn alle Buchungen storniert sind, wird auch die Reise oder Veranstaltung entfernt.
- Eine Buchung für jemand anderen, etwa der Flug einer Kollegin, den sie an dich weitergeleitet hat, wird nicht deinen Reisen hinzugefügt.

Die meisten Bestätigungen enthalten ihre Details in einem Format, das deine Machine ohne KI lesen kann. Bei Bestätigungen, die das nicht tun, etwa weitergeleiteten Mails oder Mails von kleinen Buchungsseiten, liest dein [Modell](model.md) die Mail im Hintergrund, einige auf einmal. Wenn du dich deinem Nutzungslimit näherst, wartet es. Buchungs-Mails aus dem Jahr deines [Verlaufs](history.md), das deine Machine speichert, werden im Hintergrund gelesen, sobald dieser Verlauf geladen ist.

## Meeting-Notizen und Transkript

Die Details eines Meetings bestehen aus zwei Teilen. **Notizen** enthalten die Zusammenfassung: Entscheidungen und Aufgaben. Das **Transkript** enthält wortwörtlich, was gesagt wurde. Es ist zunächst eingeklappt und zeigt an, wie lange es ist. Über **Anzeigen** kannst du es öffnen.

Wenn die Inhalte nicht geladen werden, versucht die App es etwa eine halbe Minute lang automatisch erneut. Danach kannst du auf **Erneut versuchen** tippen.

Für Notizen und Transkript gibt es jeweils eigene Optionen: **Notizen hinzufügen** oder **Transkript hinzufügen**, **Datei hochladen** für eine Markdown- oder Textdatei sowie **Bearbeiten** und **Entfernen**. Tippe zum Entfernen zweimal. Was du zu einem Teil hinzufügst, bleibt dort. Bei einem Meeting, das du ändern kannst, öffnest du die Notizen über **Notizen** unter dem Formular.

Wenn [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md), [Fireflies](fireflies.md) oder [Notion](notion.md) verbunden ist, werden die jeweiligen Notizen unter „Notizen“ und das Transkript unter „Transkript“ angezeigt. Sie sind mit **Von Zoom**, **Von Google Meet**, **Aus Teams**, **Von Granola**, **Von Fireflies** oder **Aus Notion** gekennzeichnet. Sie ersetzen nie deine eigenen Inhalte. Wenn beides vorhanden ist, wird beides angezeigt.

Notizen können auch im zugehörigen Kalendereintrag des Meetings stehen, nachdem es begonnen hat, oder per Mail von Zoom oder Gemini eingehen. Nach dem Meeting erstellt The Machine daraus nur dann Aufgaben, wenn die nächsten Schritte eindeutig sind. Dieselben Notizen, die auf zwei Wegen eingehen, ergeben eine einzige Aufgabe. Als Quelle ist das Meeting angegeben: „Quelle: Notizen von“ dem Meeting.

Auch Versprechen, die in einem Meeting für dich gemacht werden, zählen. Das gilt auch für Notizen, die dir ein Teammitglied weiterleitet. Bei zwei Dingen wird zuerst nachgefragt: wenn jemand, mit dem du noch nie zu tun hattest, behauptet, du hättest kostenloser Arbeit, einem niedrigeren Preis oder einer Zahlung zugestimmt, sowie bei einer Aufforderung, Dinge an eine Adresse zu senden, die du noch nie verwendet hast.

Wenn Notizen oder ein Transkript zu einem Meeting eingehen, erstellt The Machine automatisch eigene Notizen, die mit **The Machine mit Kontext** gekennzeichnet sind. Sie werden neben deinen und den Notizen der App angezeigt und ersetzen diese nie.

Sie enthalten eine kurze Zusammenfassung, Entscheidungen und Aufgaben mit den jeweils Verantwortlichen in der Sprache des Meetings sowie ein oder zwei Abschnitte, die zur Art des Meetings passen, zum Beispiel Einwände bei einem Verkaufsgespräch. Damit Namen und Rollen stimmen, liest The Machine das Transkript (oder die Notizen der App), wer laut deinem Graph eingeladen war, frühere Meetings mit diesen Personen und offene Versprechen.

Namen, die im Transkript falsch erkannt wurden, werden so geschrieben, wie dein Graph sie kennt. Wenn The Machine sich nicht sicher ist, sagt sie das dazu: „Dentrion (wahrscheinlich Deltrian)“. Personen ohne Namen bekommen nur dann einen Namen, wenn klar ist, wer sie sind. Der im Meeting genannte Beruf oder die Organisation einer Person wird unter **Personen** angezeigt und in deinem Graph gespeichert.

Unter **Mit dem Deck abgeglichen** werden Zahlen, Namen oder Fakten aufgelistet, die im Meeting genannt wurden, aber laut einer geteilten Datei nicht stimmen. Dabei werden Dateien überprüft, die rund um das Meeting mit den Gästen per Mail verschickt wurden, sowie passende Dokumente von dir aus [Docs](docs.md), [Notion](notion.md) oder [Obsidian](obsidian.md). Die überprüften Dateien werden aufgeführt.

Das passiert einmal pro Meeting, mit deinem günstigeren Hintergrundmodell und innerhalb deiner Nutzungslimits. Während die Notizen erstellt werden, steht beim Meeting **Notizen werden geschrieben…**. Wenn das nicht klappt, kannst du es über **Erneut versuchen** noch einmal probieren.

Du kannst sie auch von The Machine hinzufügen lassen. Frag in einer Aufgabe danach, zum Beispiel: „Füge dieses Transkript zum heutigen Board-Meeting hinzu.“ Ein Transkript wird unter „Transkript“ gespeichert, eine Zusammenfassung unter „Notizen“. Bei einem Meeting mit solchen Inhalten steht im Kalender **Notizen** oder **Transkript**.

The Machine liest beides, um die Nachfassnachrichten zum Meeting zu erstellen. Sie sind wie das Meeting geschäftlich oder privat und werden nur dann deinem Team zugewiesen, wenn das Meeting ebenfalls dem Team zugewiesen ist.

Ein Meeting wird mit diesen Details überall geöffnet, wo du es findest: in einer Zeitleiste, in einer Nachrichtensuche oder als Quelle einer Aufgabe. Über **Ursprüngliche Einladung** im Menü **⋮** oben rechts siehst du die Einladung so, wie sie eingegangen ist. Auf dem Handy wird sie auf einem eigenen Bildschirm geöffnet. Über **Zurück** oben links oder die Zurück-Funktion deines Handys kehrst du zur vorherigen Ansicht zurück.

## Termin hinzufügen oder ändern

Deinen eigenen Google-Kalender kannst du hier ändern. Outlook-Kalender und andere Kalender sind nur sichtbar. Über **Neuer Termin** fügst du einen Termin hinzu. Auf dem Handy findest du die Option unter **+** in der oberen Leiste. Wähle den Kalender, einen Titel und eine Uhrzeit aus. Klicke auf einen Termin ohne Gäste in diesem Kalender, um ihn zu ändern oder über **Löschen** zu entfernen. Tippe zum Löschen zweimal.

Unter „Wo“ werden beim Tippen Orte vorgeschlagen: zuerst Orte, die du bereits verwendet hast, und deine Organisationen, danach Adressen von [OpenStreetMap](https://www.openstreetmap.org), einer kostenlosen Karte. Nur die Wörter, die du eingibst, werden zur Suche übermittelt. Wähle einen Vorschlag aus oder lass deinen eigenen Text stehen.

Mit einer selbst gehosteten Machine kannst du auch eine eigene Photon-Adresssuche auswählen oder sie ausschalten: `place_search` in `config.json`.

Über **Einladen** kannst du Personen aus deinem Graph oder beliebige E-Mail-Adressen hinzufügen. Diese Option gibt es nur in deinem eigenen Kalender. Über der Schaltfläche werden die eingeladenen Personen aufgeführt. Die Schaltfläche zeigt ihre Anzahl an: **Hinzufügen und 2 einladen**. Google verschickt die Einladungen erst, wenn du darauf tippst. Ohne Gäste wird niemand eingeladen oder über Änderungen benachrichtigt.

Eine Aufgabe kann auch eine Änderung vorschlagen, zum Beispiel einen Abholtermin. Sie zeigt genau an, was geändert wird. Die Änderung erfolgt erst, wenn du auf **Hinzufügen**, **Speichern** oder **Löschen** tippst.

Noch keine Meetings? Wenn kein Kalender verbunden ist, öffnet **Kalender verbinden** die Verbindungen. Verbinde [Google Kalender](google-calendar.md), [Outlook Calendar](microsoft.md) oder [einen anderen Kalender](other-calendars.md).

## Überschneidungen mit deinem anderen Kalender

Wenn sich ein geschäftliches Meeting mit etwas in deinem privaten Kalender überschneidet oder umgekehrt, erstellt The Machine eine Aufgabe zum späteren der beiden Termine. Sie kann einen kurzen Text verfassen, um den Termin zu verschieben, oder anbieten, ihn abzusagen. Nichts wird verschickt, bevor du es bestätigst.

Überschneidet sich ein Termin mit mehreren anderen, gibt es eine einzige Aufgabe zu diesem Termin. Solange sie offen ist, werden neue Überschneidungen hinzugefügt. Sobald sie erledigt oder verworfen ist, wird sie nur durch ein Meeting erneut erstellt, das später angelegt oder geändert wurde.

Ganztägige, freie und vorläufige Termine zählen nie. Jede Überschneidung wird nur einmal erfasst. Auch Googles Arbeitsort, Fokuszeit und Abwesenheit zählen nicht. Ebenso wenig ein selbst erstellter Block, der andere Meetings enthält, etwa ein Bürotag. Nur die darin enthaltenen Meetings können sich überschneiden. Ein Block ohne weitere Personen und ohne Meetings, etwa ein Flug, kann sich dagegen mit einem Termin überschneiden, an dem andere beteiligt sind.

Eine geschäftliche Aufgabe weist nur auf einen Konflikt hin, damit dein Team den privaten Termin nie sieht. Nur du siehst, womit er sich überschneidet: zuerst die beiden ersten Termine, danach die Anzahl der weiteren. Eine Aufgabe, mit der du nichts gemacht hast, wird automatisch geschlossen, wenn die Überschneidung bereits zu einer anderen Aufgabe gehört oder gar keine war.

## Bereit für deine Meetings

Vor einem Meeting mit Personen außerhalb deines Unternehmens erstellt The Machine eine Aufgabe: **Vorbereiten auf** das Meeting. Sie enthält eine kurze Übersicht:

- **Wer:** wer die Personen sind, laut deinem Graph, mit Informationen zu ihrem Hintergrund, sofern bekannt.
- **Organisation:** was ihr Unternehmen macht, für wen und zu welchem Preis, sofern das für das Meeting wichtig ist.
- **Bisher:** was ihr besprochen, gefragt und angeboten habt und wo die Dinge stehen. Nach dem Meeting sind diese Nachrichten die Quellen der Aufgabe.
- **Früher vereinbart:**, **Seitdem geändert:** und **Noch offen:** die Ergebnisse früherer Meetings mit denselben Personen. Zu jeder Zeile gehört das Meeting oder die Nachricht, aus der sie stammt.
- **Offene Versprechen:** was du oder die anderen noch schulden, basierend auf den Versprechen in deiner Machine.
- **Offene Fragen:** was noch unbeantwortet ist.
- **Entscheiden oder mitbringen:** was zu klären oder mitzubringen ist und was den anderen wahrscheinlich wichtig ist.

Die Aufgabe erscheint am Morgen eines Arbeitstags: am Tag des Meetings, wenn es am Nachmittag stattfindet, andernfalls am vorherigen Arbeitstag. Sie ist zum Lesen gedacht. Wenn du sie gelesen hast, markiere sie als **Erledigt**. Ein Versprechen oder eine Frage darin, um die du dich kümmern musst, erhält eine eigene Aufgabe.

Frag im Chat zum Meeting danach oder ergänze dein Wissen: The Machine antwortet oder arbeitet deine Notiz in die Übersicht ein, zum Beispiel unter **Entscheiden oder mitbringen**, und lernt daraus. Aus einer Übersicht wird nichts verschickt.

**Dieses Meeting üben** ist eine frühe Vorschau und standardmäßig deaktiviert. Du kannst sie mit `meeting_practice` im [Konfigurationshandbuch](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) aktivieren.

Wenn die Funktion aktiviert ist und eine geschäftliche Übersicht frühere Informationen sowie etwas zu klären enthält, wähle **Dieses Meeting üben**. Wenn du möchtest, kannst du ein Ziel hinzufügen. Tippe oder nutze das Mikrofon, überprüfe den erkannten Text und tippe dann auf **Antworten**. Eine Simulation stellt basierend auf der Übersicht und deinen Antworten bis zu drei Fragen. Sie weiß nicht, was jemand denkt. Wenn eine lokale Stimme verfügbar ist, kann sie die Fragen vorlesen, nachdem du das Mikrofon benutzt hast.

Wenn du gerade erst über ein Meeting gemailt hast, gibt es oft schon eine Aufgabe. Dann wird keine Übersicht erstellt. **Dieses Meeting üben** steht stattdessen auf dieser Aufgabe zur Verfügung, bis das Meeting beginnt, und nutzt die Informationen aus der Aufgabe und den zugehörigen Nachrichten.

Wenn [Live sprechen](talk-live.md) eingerichtet ist, kannst du stattdessen **Per Sprache üben** wählen, um laut zu üben. Die simulierte Person spricht zuerst und reagiert auf deine Antworten. Das dauert höchstens 10 Minuten. Ihre Beiträge werden als **Simulation** angezeigt. Nichts Gesagtes wird im Chat der Aufgabe gespeichert.

Wähle nach einer Antwort **Feedback ansehen**, um eine verpasste Gelegenheit und eine bessere Antwort zu erhalten, sofern die Übersicht genug Informationen dafür enthält. Beim Üben werden deine Modell- und Spracheingabeeinstellungen verwendet. Dabei kann nichts bestätigt oder verschickt werden, es können keine Versprechen gemacht und keine Informationen für The Machine gespeichert werden. Schließe die Übung, um sie zu verwerfen. Verwende den normalen Chat, wenn du Änderungen dauerhaft übernehmen möchtest.

Frühere Meetings werden berücksichtigt, wenn jemand von außerhalb an beiden beteiligt war, unabhängig vom Titel des Meetings und der verwendeten Adresse. The Machine liest die Notizen, die deine Machine gespeichert hat: deine eigenen, die deiner Meeting-App oder die Notizen, die dir per Mail geschickt wurden. Andernfalls liest sie das Transkript oder die Notizen im Kalendereintrag. Neuere Informationen zählen stärker. Ein Punkt, der später geklärt wurde, wird nicht mehr als offen angezeigt.

Auch Notizen und Nachrichten aus dem [Verlauf](history.md) werden berücksichtigt. So weiß die Übersicht auch über Meetings Bescheid, die vor deinem Einstieg stattgefunden haben.

Eine geschäftliche Übersicht berücksichtigt keine privaten Notizen und nichts von der Machine einer anderen Person. Der Text bleibt bei dir: Bei einer Übergabe wird er nicht mitgeschickt und kann nicht zur Überprüfung weitergegeben werden. Wenn keine Notizen vorhanden sind, werden diese Zeilen nicht angezeigt.

Die Übersicht nutzt Informationen, die bereits in deiner Machine stehen. Bei einem ersten Meeting mit jemandem aus einem Unternehmen wird außerdem die Startseite der Unternehmenswebsite gelesen.

Zusätzlich wird kurz im Web nach dem Namen der Person und ihrem Unternehmen gesucht. Dafür wird deine eigene Anmeldung bei ChatGPT oder Claude verwendet, was einen kleinen Teil deines jeweiligen Tarifs beansprucht. Wenn du in OpenClaw einen Suchanbieter eingerichtet hast, wird dieser verwendet. Ohne Suchanbieter wird nichts gesucht, wenn du einen OpenAI-API-Schlüssel oder ein anderes Modell verwendest. Wenn du nur die Suche über die Anmeldung ausschalten möchtest, setze `meeting_prep_signin_search` in `config.json` auf `false`.

An die Suche werden nur der öffentliche Name, der Unternehmensname und die Website der Person übermittelt, niemals deine Nachrichten. Die Suchergebnisse werden mit einem Link angezeigt und 30 Tage lang wiederverwendet. Bei ChatGPT nennt das Modell den Link, aber die Angaben werden nicht überprüft. Öffne den Link, bevor du dich auf die Informationen verlässt. Im Chat der Aufgabe wird **Hat im Web gesucht** angezeigt.

So kann es auch für ein erstes Meeting, dem du zugesagt hast, eine Übersicht geben, bevor ihr ein Wort gewechselt habt: was das Unternehmen macht, was das für dich bedeutet und, sofern bekannt, wer die Person ist. Wenn nur ein Vorname vorliegt, werden Suchergebnisse nur dann übernommen, wenn sie eindeutig auf eine Person hindeuten. Wenn **Arbeitskontakte nachschlagen** unter „Einstellungen“ und „Sicherheit“ deaktiviert ist, wird nichts nachgeschlagen oder gesucht.

Für ein wiederkehrendes Meeting wird nur dann eine Übersicht erstellt, wenn es seit dem letzten Termin etwas Neues gab: eine Nachricht, Notizen oder ein Versprechen. Die Übersicht nennt die neuen Informationen, nicht die der letzten Übersicht. Sie wird erstellt, sobald der vorherige Termin vorbei ist, und höchstens für zwei wiederkehrende Meetings pro Tag.

Für ein Meeting nur mit deinem eigenen Team gibt es nur dann eine Übersicht, wenn frühere Notizen aus derselben Terminreihe (oder mit demselben Titel, an der eine Person aus dem Team beteiligt war) noch etwas für dich offenlassen: einen eigenen offenen Schritt, eine an dich gerichtete Frage, eine noch zu treffende Entscheidung oder ein Versprechen, das du gemacht hast. Offene Aufgaben, für die nur Kolleginnen oder Kollegen zuständig sind, führen zu keiner Übersicht. Deine Kolleginnen und Kollegen werden nicht nachgeschlagen. Wenn möglich, erscheint die Übersicht am Morgen des Meetings.

Wenn es nichts Sinnvolles zu sagen gibt, wird keine Aufgabe erstellt. Für private und abgesagte Meetings gibt es keine. Wird ein Meeting verschoben, bleibt es bei derselben Aufgabe, die dann zur neuen Uhrzeit erscheint. Eine verworfene Aufgabe wird nicht erneut erstellt. Die Aufgabe eines abgesagten Meetings wird automatisch geschlossen.

Wenn eine Aktualisierung den Inhalt einer Übersicht ändert, werden offene Übersichten für bevorstehende Meetings einmal in der neuen Form erstellt. Titel, Quellen und Position in deiner Liste bleiben gleich. Eine Übersicht, die du geändert, zurückgestellt oder geschlossen hast, bleibt unverändert. Dasselbe gilt für eine Übersicht zu einem Meeting, das in wenigen Minuten beginnt.

Die Details des Meetings zeigen die zugehörige Aufgabe unter **Aufgabe**. Von dort ist ihr Chat nur einen Fingertipp entfernt.
