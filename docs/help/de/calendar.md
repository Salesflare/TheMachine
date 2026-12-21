---
title: Kalender
area: calendar
summary: Die kommende Woche auf einen Blick: Meetings, fällige und zurückgestellte Aufgaben sowie Versprechen.
covers: tab:calendar
code: dashboard.html, meeting_notes.py, meeting_writer.py, calendar_clashes.py, meeting_prep.py, meeting_rehearsal.py, trip_notes.py, event_notes.py, bookings.py
order: 1
translated: 77b3a5bd165b1311
---
## Was angezeigt wird

Deine Tage ab heute, mit:

- Meetings aus den Kalendern, die du verbunden hast,
- Aufgaben, die an diesem Tag fällig sind, und zurückgestellten Aufgaben an dem Tag, an dem sie wieder angezeigt werden,
- Nachfassnachrichten zu übergebenen Aufgaben,
- Versprechen mit einem Datum,
- [Reisen und Veranstaltungen](calendar.md#trips-and-events) aus Buchungs- und Ticketmails.

Ein Meeting, das in zwei Kalendern steht, wird nur einmal angezeigt. Ein Kalender, den jemand mit dir geteilt hat, zeigt die Termine dieser Person blasser und mit ihrem Vornamen an. Daraus entstehen nie Aufgaben. Ganztägige und mehrtägige Termine werden an jedem Tag, den sie umfassen, als ganztägig angezeigt. Eine Reise steht in der Agenda an jedem ihrer Tage zuerst und wird in Woche und Monat als ein Balken über alle Reisetage angezeigt, zum Beispiel „Lissabonreise“.

Ein gemeinsam geschmiedeter Plan ist ein Versprechen. Er ist mit „Mit“ und dem Namen der anderen Person gekennzeichnet. Ein Versprechen zu einem Meeting an diesem Tag mit derselben Person erscheint in der Zeile des Meetings.

**Überfällig** steht an erster Stelle. Bei einem Meeting mit einer offenen Aufgabe wird der Status angezeigt: **Vorbereitung bereit**, **Wird vorbereitet**, solange The Machine daran arbeitet, oder **Aufgabe**. Eine Aufgabe, die erledigt zu sein scheint, weil du schon geantwortet hast oder bei der die Ausführung ergeben hat, dass sie erledigt ist, wird nicht als **Fällig** angezeigt.

## Agenda, Woche oder Monat

- **Agenda** listet die einzelnen Tage auf. Scrolle nach unten zu späteren Tagen oder nach oben zu früheren Tagen. Du kannst auch **Frühere Tage anzeigen** auswählen. Die Ansicht reicht bis zu einer Woche vor dem Tag zurück, an dem du deinen Kalender verbunden hast. Oben steht eine Zeile mit dem ersten angezeigten Tag. Sobald der [Verlauf](history.md) geladen ist, reicht die Ansicht etwa ein Jahr zurück.
- **Woche** zeigt eine Ansicht von Montag bis Sonntag. Auf dem Handy werden drei Tage angezeigt.
- **Monat** zeigt den ganzen Monat. Auf dem Computer werden bis zu drei Einträge pro Tag angezeigt. Auf dem Handy siehst du Punkte. Tippe darauf, um alle Einträge für den Tag zu sehen.

Mit **Heute**, ‹ und › oben wechselst du zwischen Wochen oder Monaten. Die ausgewählte Ansicht wird auf diesem Gerät gespeichert.

In der Wochenansicht stehen Termine zur selben Zeit nebeneinander und bleiben gut lesbar. Die übrigen Termine werden als **+N** angezeigt. Damit öffnest du den Tag in der Agenda.

## Etwas öffnen

Klicke auf eine Zeile, um den Chat der Aufgabe, das Versprechen, die Reise oder Veranstaltung oder das Meeting zu öffnen. Bei einem Meeting, das du hier nicht ändern kannst, etwa weil es jemand anderem gehört oder Gäste hat, werden die Details angezeigt: wann, wo und wer. Personen, die dein Graph kennt, sowie Organisationen und Projekte, in denen das Meeting stattfindet, sind mit ihrer jeweiligen Seite verlinkt. Wird eine Person in der Einladung nicht namentlich genannt, erscheint der Name, den dein Graph für sie kennt, oder andernfalls ihre Adresse.

Bei einem Meeting mit einer Aufgabe öffnet die Zeile das Meeting. Über das Label (**Aufgabe**, **Vorbereitung bereit**) öffnest du die Aufgabe. Auf dem Handy öffnest du das Meeting und tippst unter **Aufgabe** auf die Aufgabe.

Mit **In Google Kalender öffnen** (oder **In Outlook öffnen**) im Menü **⋮** oben rechts öffnest du den Termin dort. Wenn du ihn ansiehst, wird nichts geändert.

Ein für ein Meeting gebuchter Besprechungsraum wird unter „Wo“ angezeigt, nie als Person oder in deinem Graph.

Ein Meetinglink wird mit dem jeweiligen Dienst angezeigt, zum Beispiel Zoom, Google Meet oder Teams, oder als **Videoanruf**. Öffne das Meeting, um teilzunehmen.

Dateien, die einer Google-Kalendereinladung angehängt sind, werden unter **Dateien** angezeigt. Jede Datei führt als Link zu ihrem Speicherort. Deine Machine speichert nur den Titel und den Link, niemals die Datei.

## Reisen und Veranstaltungen

Wenn eine Buchung für einen Flug, ein Hotel, ein Ferienhaus, einen Zug, Bus, eine Fähre, einen Mietwagen, ein Taxi oder einen Flughafenparkplatz in deiner Mail eingeht, fügt deine Machine sie einer Reise hinzu. Buchungen für dieselbe Reise werden zu einer Reise zusammengefasst, unabhängig davon, aus welchem deiner Postfächer sie stammen: die Zugfahrt zum Flughafen, die Flüge, das Auto, die Unterkunft und die Rückfahrt. Buchungen werden zusammengefasst, wenn sich ihre Tage überschneiden oder eine direkt an die andere anschließt.

Die Reise wird als ein Balken über alle Reisetage angezeigt. Öffne sie, um alle Buchungen in zeitlicher Reihenfolge mit Uhrzeiten, Adresse, Buchungscode und Sitzplatz anzusehen.

Tickets für ein Konzert, ein Spiel, ein Festival oder eine Konferenz ergeben eine Veranstaltung. Pro Veranstaltung gibt es einen Eintrag mit Veranstaltungsort, Buchungscode, Sitzplatz und Anzahl der Tickets. Eine zweite Bestellung für dieselbe Veranstaltung wird dem Eintrag hinzugefügt. Eine Veranstaltung, die über dein Arbeitspostfach gebucht wurde, ist Arbeit, andernfalls privat. Tickets für etwas, das während einer Reise stattfindet, werden stattdessen der Reise hinzugefügt.

Bei einer bevorstehenden Reise zeigt deine Machine an, was noch fehlt, zum Beispiel **Keine Unterkunft für 2 Nächte gebucht** oder dass keine Fahrt vom Flughafen zum Hotel gebucht wurde. Diese Zeilen sind blasser dargestellt und mit **Keine Buchung** gekennzeichnet. Bei einer Reise ohne Übernachtungen wird nichts zu Nächten angezeigt.

- In jeder Zeile steht, von wem die Buchung stammt, zum Beispiel **Von Example Tickets**. Wenn du darauf klickst, wird die Mail geöffnet.
- Wenn aus der Mail eine Aufgabe entstanden ist, etwa die Tickets zu bezahlen, wird sie über **Aufgabe öffnen** angezeigt.
- Wird eine Buchung geändert, aktualisiert sich ihre Zeile. Wird sie storniert, verschwindet sie. Wenn alle Buchungen storniert sind, verschwindet auch die Reise oder Veranstaltung.
- Eine Buchung für jemand anderen, etwa der Flug einer Kollegin, den sie dir weitergeleitet hat, erscheint nicht bei deinen Reisen.

Die meisten Bestätigungen enthalten ihre Details in einem Format, das deine Machine ohne KI lesen kann. Bei einer Bestätigung, die dieses Format nicht hat, zum Beispiel einer weitergeleiteten Mail oder einer kleinen Buchungsseite, liest dein [Modell](model.md) die Mail im Hintergrund, einige auf einmal. Wenn du dich deinem Nutzungslimit näherst, wartet es. Buchungsmails aus dem Jahr des [Verlaufs](history.md), das deine Machine speichert, werden im Hintergrund gelesen, sobald dieser Verlauf geladen ist.

## Meetingnotizen und Transkript

Die Details zu einem Meeting haben zwei Bereiche. **Notizen** enthält die Zusammenfassung mit Entscheidungen und Aufgaben. **Transkript** enthält wortgetreu, was gesagt wurde. Das Transkript ist zunächst eingeklappt und zeigt an, wie lange es dauert. Mit **Anzeigen** öffnest du es.

Wenn die Inhalte nicht geladen werden, versucht die App es etwa eine halbe Minute lang automatisch erneut. Danach kannst du auf **Erneut versuchen** tippen.

Für jeden Bereich gibt es eigene Optionen: **Notizen hinzufügen** oder **Transkript hinzufügen**, **Datei hochladen** für eine Markdown- oder Textdatei, **Bearbeiten** und **Entfernen**. Tippe zum Entfernen zweimal. Inhalte in einem Bereich bleiben dort. Bei einem Meeting, das du ändern kannst, öffnest du die Notizen über **Notizen** unter dem Formular.

Wenn [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md), [Fireflies](fireflies.md) oder [Notion](notion.md) verbunden ist, erscheinen die Notizen des jeweiligen Dienstes unter „Notizen“ und das Transkript unter „Transkript“. Sie sind mit **Von Zoom**, **Von Google Meet**, **Aus Teams**, **Von Granola**, **Von Fireflies** oder **Aus Notion** gekennzeichnet. Sie ersetzen niemals deine eigenen Inhalte. Sind beide vorhanden, werden beide angezeigt.

Notizen können auch im Kalendereintrag des Meetings selbst, nach Beginn des Meetings, oder per Mail von Zoom oder Gemini eingehen. Nach dem Meeting erstellt The Machine daraus nur dann Aufgaben, wenn klare nächste Schritte festgehalten wurden. Werden dieselben Notizen auf zwei Wegen übermittelt, entsteht nur eine Aufgabe. Als Quelle ist das Meeting angegeben: „Quelle: Notizen von“ dem Meeting.

Auch Versprechen, die in einem Meeting für dich gemacht wurden, zählen. Das gilt auch für Notizen, die dir ein Teammitglied weiterleitet. Zwei Dinge werden zuerst geprüft: Wenn jemand, mit dem du noch nie zu tun hattest, behauptet, du hättest unbezahlter Arbeit, einem niedrigeren Preis oder einer Zahlung zugestimmt, und wenn jemand darum bittet, Dinge an eine Adresse zu senden, die du noch nie verwendet hast.

Wenn Notizen oder ein Transkript zu einem Meeting eingehen, schreibt The Machine selbstständig eigene Notizen dazu. Sie sind mit **The Machine mit Kontext** gekennzeichnet. Sie erscheinen neben deinen und den Notizen der App und ersetzen diese nicht.

Die Notizen enthalten eine kurze Zusammenfassung, Entscheidungen und Aufgaben samt Zuständigkeiten in der Sprache des Meetings. Dazu kommen ein oder zwei Abschnitte, die für die jeweilige Art des Meetings wichtig sind, zum Beispiel Einwände bei einem Verkaufsgespräch. Um Namen und Rollen richtig zuzuordnen, liest The Machine das Transkript oder, falls keines vorhanden ist, die Notizen der App. Außerdem berücksichtigt sie, wer eingeladen wurde, wie dein Graph diese Personen kennt, frühere Meetings mit ihnen und offene Versprechen.

Namen, die im Transkript falsch erkannt wurden, werden so geschrieben, wie sie in deinem Graph stehen. Wenn The Machine sich nicht sicher ist, sagt sie es dazu: „Dentrion (wahrscheinlich Deltrian)“. Unbenannte Sprecher bekommen nur dann einen Namen, wenn klar ist, wer sie sind. Ein Beruf oder eine Organisation, die im Meeting erwähnt wird, erscheint unter **Personen** und wird in deinem Graph gespeichert.

Unter **Mit dem Deck abgeglichen** werden Zahlen, Namen oder Fakten aufgelistet, die im Meeting genannt wurden und von denen eine geteilte Datei abweicht. Dafür prüft The Machine Dateien, die rund um das Meeting mit den Gästen gemailt wurden, und deine eigenen passenden Dokumente aus [Docs](docs.md), [Notion](notion.md) oder [Obsidian](obsidian.md). Die geprüften Dateien werden genannt.

Die Prüfung läuft einmal pro Meeting mit deinem günstigeren Hintergrundmodell und innerhalb deiner Nutzungslimits. Während die Notizen geschrieben werden, steht im Meeting **Notizen werden geschrieben…**. Wenn das nicht klappt, kannst du es über **Erneut versuchen** erneut versuchen.

The Machine kann die Notizen auch hinzufügen. Bitte sie in einer Aufgabe darum, zum Beispiel: „Füge dieses Transkript zum heutigen Board-Meeting hinzu“. Ein Transkript wird unter „Transkript“, eine Zusammenfassung unter „Notizen“ abgelegt. Bei einem Meeting mit solchen Inhalten werden im Kalender **Notizen** oder **Transkript** angezeigt.

The Machine liest beides, um Nachfassnachrichten für das Meeting zu erstellen. Sie werden wie das Meeting als Arbeit oder privat eingeordnet und nur dann deinem Team zugewiesen, wenn auch das Meeting deinem Team zugewiesen ist.

Ein Meeting lässt sich mit diesen Details überall öffnen, wo du es findest: in einer Timeline, in der Nachrichtensuche oder als Quelle einer Aufgabe. Über **Ursprüngliche Einladung** im Menü **⋮** oben rechts wird die Einladung so angezeigt, wie sie eingegangen ist. Auf dem Handy öffnet sie sich als eigener Bildschirm. Über **Zurück** oben links oder die Zurück-Taste deines Handys kommst du zur vorherigen Ansicht zurück.

## Termin hinzufügen oder ändern

Deinen eigenen Google-Kalender kannst du hier ändern. Outlook und andere Kalender lassen sich nur ansehen. Mit **Neuer Termin** fügst du einen Termin hinzu. Auf dem Handy findest du die Option unter **+** in der oberen Leiste. Wähle den Kalender, einen Titel und die Uhrzeit aus. Klicke auf einen Termin ohne Gäste in diesem Kalender, um ihn zu ändern oder über **Löschen** zu entfernen. Tippe zum Löschen zweimal.

Unter **Wo** werden dir beim Tippen Orte vorgeschlagen: zuerst Orte, die du schon verwendet hast, und deine Organisationen, danach Adressen von [OpenStreetMap](https://www.openstreetmap.org), einer kostenlosen Karte. Zur Suche werden nur die Wörter gesendet, die du eingibst. Wähle einen Vorschlag aus oder behalte deinen eigenen Text.

Über **Einladen** fügst du Personen aus deinem Graph oder beliebige E-Mail-Adressen hinzu. Diese Option gibt es nur in deinem eigenen Kalender. Über der Schaltfläche steht, wer eine Einladung bekommt, und auf der Schaltfläche, wie viele Personen es sind: **Hinzufügen und 2 einladen**. Google verschickt die Einladungen erst, wenn du darauf tippst. Ohne Gäste wird niemand eingeladen oder über Änderungen benachrichtigt.

Eine Aufgabe kann ebenfalls eine Änderung vorschlagen, zum Beispiel einen Termin zur Abholung. Sie zeigt genau an, was geändert wird. Erst wenn du auf **Hinzufügen**, **Speichern** oder **Löschen** tippst, wird die Änderung vorgenommen.

Noch keine Meetings? Wenn kein Kalender verbunden ist, öffnet **Kalender verbinden** die Verbindungen. Verbinde [Google Kalender](google-calendar.md), [Outlook-Kalender](microsoft.md) oder [einen anderen Kalender](other-calendars.md).

## Konflikte mit deinem anderen Kalender

Wenn sich ein Arbeitsmeeting mit einem Termin in deinem persönlichen Kalender überschneidet oder umgekehrt, erstellt The Machine eine Aufgabe zum neueren der beiden Termine. Sie kann einen kurzen Text verfassen, um den Termin zu verschieben, oder vorschlagen, ihn abzusagen. Nichts wird versendet, bevor du es freigibst.

Überschneidet sich ein Termin mit mehreren anderen, gibt es nur eine Aufgabe zu diesem Termin. Solange sie offen ist, werden neue Überschneidungen hinzugefügt. Sobald die Aufgabe erledigt oder verworfen ist, führt nur ein Meeting, das später erstellt oder geändert wurde, dazu, dass sie wieder angezeigt wird.

Ganztägige, freie und vorläufige Termine zählen nie. Jeder Konflikt wird nur einmal angezeigt. Auch Googles Arbeitsort, Fokuszeit und Abwesenheit zählen nicht. Ebenso wenig ein eigener Block, der andere Meetings umfasst, etwa ein Bürotag. Nur die Meetings innerhalb des Blocks können einen Konflikt verursachen. Ein Block ohne andere Personen und ohne Meetings, zum Beispiel ein Flug, steht dagegen mit einem Termin im Konflikt, an dem andere teilnehmen.

Eine Arbeitsaufgabe weist nur auf einen Konflikt hin. Dein Team sieht den persönlichen Termin also nie. Nur du siehst, womit sich der Termin überschneidet: zuerst die ersten zwei Einträge, danach die Anzahl der übrigen. Eine Aufgabe, bei der du nichts unternommen hast, wird automatisch geschlossen, wenn sich ihr Termin mit einer anderen Aufgabe überschneidet oder sich herausstellt, dass es gar keinen Konflikt gab.

## Bereit für deine Meetings

Vor einem Meeting mit Personen außerhalb deines Unternehmens erstellt The Machine eine Aufgabe: **Vorbereitung für** das Meeting. Sie enthält ein kurzes Briefing:

- **Wer:** Wer die Personen sind, laut deinem Graph, und, falls bekannt, etwas zu ihrem Hintergrund.
- **Organisation:** Was ihr Unternehmen macht, für wen und zu welchem Preis, sofern das für das Meeting wichtig ist.
- **Bisher:** Was ihr besprochen, gefragt und angeboten habt und wie der aktuelle Stand ist. Diese Nachrichten sind nach dem Meeting die Quellen der Aufgabe.
- **Früher vereinbart:**, **Seitdem geändert:** und **Noch offen:** Was sich aus früheren Meetings mit denselben Personen ergeben hat. Jede Zeile verweist auf das Meeting oder die Nachricht, aus der sie stammt.
- **Offene Versprechen:** Was du oder die anderen noch zu erledigen habt, basierend auf den Versprechen auf deiner Machine.
- **Offene Fragen:** Was noch unbeantwortet ist.
- **Entscheiden oder mitbringen:** Was geklärt oder mitgebracht werden muss und was den anderen wahrscheinlich wichtig ist.

Das Briefing erscheint morgens an einem Arbeitstag: am Tag des Meetings, wenn es nachmittags stattfindet, sonst am vorherigen Arbeitstag. Es dient zum Lesen. Wenn du es gelesen hast, markiere es als **Erledigt**. Ein Versprechen oder eine Frage darin, um die du dich kümmern musst, erhält eine eigene Aufgabe.

Frag im Chat des Meetings danach oder ergänze dein Wissen. The Machine beantwortet deine Frage oder arbeitet deine Notiz in das Briefing ein, zum Beispiel unter **Entscheiden oder mitbringen**, und lernt daraus. Aus einem Briefing wird nichts versendet.

**Dieses Meeting üben** ist eine frühe Vorschau. Die Funktion ist deaktiviert, bis du sie über `meeting_practice` in der [Konfigurationsanleitung](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) aktivierst.

Wenn die Funktion aktiviert ist, kannst du bei einem Arbeitsbriefing mit Verlauf und einer anstehenden Entscheidung **Dieses Meeting üben** auswählen. Wenn du möchtest, kannst du ein Ziel hinzufügen. Tippe oder verwende das Mikrofon, überprüfe den Text und tippe dann auf **Antworten**. In einer Simulation werden anhand des Briefings und deiner Antworten bis zu drei Fragen gestellt. Die Simulation weiß nicht, was jemand denkt. Wenn eine lokale Stimme verfügbar ist, kann sie die Fragen laut vorlesen, nachdem du das Mikrofon verwendet hast.

Wenn [Live sprechen](talk-live.md) eingerichtet ist, kannst du stattdessen **Per Sprache üben** auswählen, um das Gespräch laut zu üben. Die simulierte Gesprächspartnerin spricht zuerst und reagiert auf deine Aussagen, bis zu 10 Minuten lang. Ihre Beiträge werden als **Simulation** angezeigt. Gesagtes wird nicht im Chat der Aufgabe gespeichert.

Wähle nach einer Antwort **Feedback ansehen**, um eine verpasste Gelegenheit und eine bessere Antwort zu erhalten, sofern das Briefing dafür genug Informationen enthält. Beim Üben werden deine Modell- und Spracheingabeeinstellungen verwendet. Die Funktion kann nichts freigeben, keine Nachrichten senden, keine Versprechen machen und The Machine nichts beibringen. Schließe die Übung, um sie zu verwerfen. Für Änderungen, die du behalten möchtest, nutze den normalen Chat.

Frühere Meetings werden berücksichtigt, wenn eine Person von außerhalb bei beiden dabei war, unabhängig davon, wie das Meeting hieß oder welche Adresse die Person verwendet hat. The Machine liest die gespeicherten Notizen auf deiner Machine: deine Notizen, die deiner Meeting-App oder Notizen, die dir per Mail geschickt wurden. Wenn keine davon vorhanden sind, liest sie das Transkript oder die Notizen im Kalendereintrag. Die neuesten Notizen zählen am meisten. Ein Punkt, der später geklärt wurde, wird nicht mehr als offen angezeigt.

Auch Notizen und Nachrichten aus dem [Verlauf](history.md) zählen. So kennt das Briefing auch Meetings von vor deinem Einstieg.

Ein Arbeitsbriefing liest keine privaten Notizen und nichts von der Machine einer anderen Person. Der Text bleibt bei dir: Bei einer Übergabe wird er nicht mitübergeben und kann nicht zur Überprüfung weitergegeben werden. Wenn es keine Notizen gibt, werden diese Zeilen nicht angezeigt.

Das Briefing nutzt, was bereits auf deiner Machine gespeichert ist. Bei einem ersten Meeting mit jemandem aus einem Unternehmen liest The Machine zusätzlich die Startseite der Unternehmenswebsite.

The Machine führt außerdem eine kurze Websuche nach dem Namen und dem Unternehmen der anderen Person durch. Dafür verwendet sie den Suchanbieter, den du in OpenClaw eingerichtet hast. Andernfalls nutzt sie deine eigene Anmeldung bei ChatGPT oder Claude, was einen kleinen Teil deines jeweiligen Tarifs verbraucht. Wenn du einen OpenAI-API-Schlüssel oder ein anderes Modell und keinen Suchanbieter hast, wird nichts gesucht. Um nur die Suche über deine Anmeldung auszuschalten, setze `meeting_prep_signin_search` in `config.json` auf `false`.

An die Suche werden nur der öffentliche Name, der Unternehmensname und die Website der anderen Person übermittelt, niemals deine Nachrichten. Die Suchergebnisse werden mit einem Link angezeigt und 30 Tage lang wiederverwendet. Bei ChatGPT nennt das Modell den Link, aber nichts überprüft ihn. Öffne den Link, bevor du dich auf die Angaben verlässt. Im Chat der Aufgabe wird **Hat im Web gesucht** angezeigt.

So kann auch für ein erstes Meeting, dem du zugestimmt hast, ein Briefing erstellt werden, bevor ihr ein Wort gewechselt habt: Was das Unternehmen macht, was das für dich bedeutet und, wenn bekannt, wer die Person ist. Wenn nur ein Vorname bekannt ist, werden Suchergebnisse nur übernommen, wenn sie eindeutig auf eine Person verweisen. Ist **Arbeitskontakte nachschlagen** deaktiviert (unter „Einstellungen“, „Sicherheit“), werden keine Kontakte nachgeschlagen und es wird keine Suche durchgeführt.

Ein wiederkehrendes Meeting erhält nur dann ein Briefing, wenn es seit dem letzten Termin etwas Neues gibt: eine Nachricht, Notizen oder ein Versprechen. Das Briefing beschreibt die Neuigkeiten und nicht den Inhalt des letzten Briefings. Es wird erstellt, sobald der vorherige Termin vorbei ist, höchstens für zwei wiederkehrende Meetings pro Tag.

Ein Meeting nur mit deinem Team erhält nur dann ein Briefing, wenn frühere Notizen derselben Serie oder desselben Titels, an dem eine Person aus dem Team beteiligt war, einen Punkt für dich enthalten: einen eigenen offenen Schritt, eine an dich gerichtete Frage, eine noch zu treffende Entscheidung oder ein Versprechen, das du gemacht hast. Offene Aufgaben, für die nur Kolleginnen und Kollegen zuständig sind, führen zu keinem Briefing. The Machine sucht nicht nach Informationen über deine Kolleginnen und Kollegen. Das Briefing erscheint, wenn möglich, am Morgen des Meetings.

Wenn es nichts Nützliches zu sagen gibt, wird keine Aufgabe erstellt. Für private oder abgelehnte Meetings gibt es keine Briefings. Wird ein Meeting verschoben, bleibt seine Aufgabe erhalten und wird zur neuen Uhrzeit angezeigt. Eine verworfene Aufgabe erscheint nicht erneut. Die Aufgabe zu einem abgesagten Meeting wird automatisch geschlossen.

Wenn eine Aktualisierung den Inhalt eines Briefings ändert, werden offene Briefings für bevorstehende Meetings einmal in der neuen Fassung erstellt. Titel, Quellen und Position in deiner Liste bleiben gleich. Ein Briefing, das du geändert, zurückgestellt oder geschlossen hast, bleibt unverändert. Dasselbe gilt für Briefings zu Meetings, die in den nächsten Minuten beginnen.

Die Details des Meetings zeigen die zugehörige Aufgabe unter **Aufgabe**, einen Tipp vom Chat entfernt.
