---
title: Kalender
area: calendar
summary: Die kommende Woche an einem Ort: Meetings, fällige Aufgaben, zurückgestellte Aufgaben und Versprechen.
covers: tab:calendar
code: dashboard.html, machine/meetings/meeting_notes.py, machine/briefings/writer.py, machine/meetings/calendar_clashes.py, machine/briefings/prep.py, machine/briefings/rehearsal.py, machine/knowledge/trip_notes.py, machine/knowledge/event_notes.py, machine/meetings/bookings.py
order: 1
translated: f5880a11037237d0
---
## Was angezeigt wird

Deine Tage ab heute, mit:

- Meetings aus den Kalendern, die du verbunden hast,
- an diesem Tag fälligen Aufgaben und zurückgestellten Aufgaben an dem Tag, an dem sie wieder anstehen,
- Nachfassnachrichten zu übergebenen Aufgaben,
- datierten Versprechen,
- [Reisen und Veranstaltungen](calendar.md#trips-and-events) aus Buchungs- und Ticketmails.

Ein Meeting, das in zwei Kalendern steht, wird nur einmal angezeigt. Ein Kalender, den jemand mit dir geteilt hat, zeigt die Termine dieser Person ausgegraut und mit ihrem Vornamen an. Daraus entstehen nie Aufgaben. Ganztägige und mehrtägige Termine werden an jedem Tag, den sie umfassen, als ganztägig angezeigt. In der Agenda steht eine Reise an jedem ihrer Tage ganz oben. In der Wochen- und Monatsansicht wird sie als ein durchgehender Balken über diese Tage angezeigt, zum Beispiel „Reise nach Lissabon“.

Ein gemeinsam geschmiedeter Plan ist ein Versprechen. Es ist mit „Mit“ und dem Namen der anderen Person gekennzeichnet. Ein Versprechen zu einem Meeting an diesem Tag mit derselben Person steht in der Zeile des Meetings.

**Überfällig** wird zuerst angezeigt. Bei einem Meeting mit einer offenen Aufgabe wird deren Status angezeigt: **Vorbereitung bereit**, **Wird vorbereitet**, während The Machine daran arbeitet, oder **Aufgabe**. Eine Aufgabe, die erledigt zu sein scheint, weil du bereits geantwortet hast oder ihr Durchlauf sie als erledigt erkannt hat, wird nicht als **Fällig** angezeigt.

## Agenda, Woche oder Monat

- **Agenda** listet die einzelnen Tage auf. Scrolle nach unten zu späteren Tagen oder nach oben zu früheren Tagen. Du kannst auch **Frühere Tage anzeigen** auswählen. Die Ansicht reicht bis eine Woche vor dem Zeitpunkt zurück, an dem du deinen Kalender verbunden hast. Oben steht, ab welchem Tag sie beginnt. Sobald der [Verlauf](history.md) verfügbar ist, reicht sie ungefähr ein Jahr zurück.
- **Woche** zeigt eine Übersicht von Montag bis Sonntag. Auf dem Handy werden drei Tage angezeigt.
- **Monat** zeigt den ganzen Monat. Auf einem Computer werden bis zu drei Einträge pro Tag angezeigt. Auf dem Handy siehst du Punkte. Tippe darauf, um die Termine des Tages aufzurufen.

Mit **Heute**, ‹ und › oben kannst du zwischen Wochen oder Monaten wechseln. Die ausgewählte Ansicht wird auf diesem Gerät gespeichert.

In der Wochenübersicht stehen Termine zur selben Zeit nebeneinander, bleiben aber lesbar. Die übrigen werden als **+N** angezeigt. Tippe darauf, um den Tag in der Agenda zu öffnen.

## Etwas öffnen

Klicke auf eine Zeile, um den Chat der Aufgabe, das Versprechen, die Reise oder Veranstaltung oder das Meeting zu öffnen. Bei einem Meeting, das du hier nicht ändern kannst, etwa weil es jemand anderem gehört oder Gäste hat, werden die Details angezeigt: wann, wo und wer. Personen, die dein Graph kennt, sowie Organisationen und Projekte, zu denen das Meeting gehört, sind mit ihren jeweiligen Seiten verlinkt. Wenn in der Einladung kein Name steht, wird der Name angezeigt, den dein Graph für die Person kennt, andernfalls ihre Adresse.

Bei einem Meeting mit einer Aufgabe öffnet die Zeile das Meeting. Über die Bezeichnung (**Aufgabe**, **Vorbereitung bereit**) öffnest du die Aufgabe. Auf dem Handy öffnest du das Meeting und tippst unter **Aufgabe** auf die Aufgabe.

Über **„In Google Kalender öffnen“** (oder **„In Outlook öffnen“**) im Menü **⋮** oben rechts öffnest du den Termin dort. Das Ansehen ändert nichts.

Ein für ein Meeting gebuchter Raum wird unter „Wo“ angezeigt, niemals als Person oder in deinem Graph.

Ein Meeting-Link wird mit dem jeweiligen Dienst angezeigt, zum Beispiel Zoom, Google Meet oder Teams, oder als **Videoanruf**. Öffne das Meeting, um teilzunehmen.

Dateien, die an eine Google-Kalender-Einladung angehängt sind, werden unter **Dateien** angezeigt. Jede Datei verlinkt auf ihren Speicherort. Deine Machine speichert nur den Titel und den Link, niemals die Datei.

## Reisen und Veranstaltungen

Wenn eine Flug-, Hotel-, Ferienwohnungs-, Zug-, Bus-, Fähr-, Mietwagen-, Taxi- oder Flughafenparkplatzbuchung in deinem Postfach eingeht, fügt deine Machine sie einer Reise hinzu. Buchungen für dieselbe Reise werden in einer Reise zusammengefasst, auch wenn sie aus unterschiedlichen Postfächern stammen: die Zugfahrt zum Flughafen, die Flüge, das Auto, die Unterkunft und die Rückfahrt. Buchungen werden zusammengefasst, wenn sich ihre Tage überschneiden oder eine direkt an die andere anschließt.

Die Reise wird als ein durchgehender Balken über ihre Tage angezeigt. Öffne sie, um die einzelnen Buchungen in zeitlicher Reihenfolge mit Uhrzeiten, Adresse, Buchungscode und Sitzplatz anzuzeigen.

Tickets für ein Konzert, ein Spiel, ein Festival oder eine Konferenz ergeben eine Veranstaltung, eine pro Veranstaltung. Angezeigt werden der Veranstaltungsort, der Buchungscode, der Sitzplatz und die Anzahl der Tickets. Eine zweite Bestellung für dieselbe Veranstaltung wird derselben Veranstaltung hinzugefügt. Eine Veranstaltung, die über dein Arbeitskonto gebucht wurde, ist Arbeit, andernfalls Privat. Tickets für etwas, das während einer Reise stattfindet, werden stattdessen der Reise hinzugefügt.

Bei einer bevorstehenden Reise weist deine Machine auf fehlende Buchungen hin, zum Beispiel **Für 2 Nächte keine Unterkunft gebucht** oder darauf, dass keine Fahrt vom Flughafen zum Hotel gebucht ist. Diese Zeilen sind ausgegraut und mit **Keine Buchung** gekennzeichnet. Bei einer Reise ohne Übernachtungen gibt es keine Hinweise zu Nächten.

- In jeder Zeile steht, von wem die Buchung stammt, zum Beispiel **Von Example Tickets**. Tippe darauf, um die Mail zu öffnen.
- Wenn aus der Mail eine Aufgabe entstanden ist, zum Beispiel die Tickets zu bezahlen, wird sie über **Aufgabe öffnen** angezeigt.
- Bei einer geänderten Buchung wird die Zeile aktualisiert, eine stornierte Buchung wird entfernt. Wenn alle Buchungen storniert sind, wird auch die Reise oder Veranstaltung entfernt.
- Eine Buchung für jemand anderen, zum Beispiel der an dich weitergeleitete Flug einer Kollegin, wird nicht zu deinen Reisen hinzugefügt.

Die meisten Bestätigungen enthalten ihre Angaben in einem Format, das deine Machine ohne KI lesen kann. Bei anderen, zum Beispiel weitergeleiteten Mails oder Mails von kleineren Buchungsseiten, liest dein [Modell](model.md) die Mail im Hintergrund, einige auf einmal. Wenn du dich deinem Nutzungslimit näherst, wartet es. Buchungsmails aus dem Jahr des [Verlaufs](history.md), das deine Machine speichert, werden im Hintergrund gelesen, sobald der Verlauf verfügbar ist.

## Meeting-Notizen und Transkript

Die Details eines Meetings bestehen aus zwei Teilen. **Notizen** sind die Zusammenfassung: Entscheidungen und Aufgaben. **Transkript** enthält das Gesagte Wort für Wort. Es ist zunächst eingeklappt und zeigt die Laufzeit an. Über **Anzeigen** öffnest du es.

Wenn die Inhalte nicht geladen werden, wird es etwa eine halbe Minute lang automatisch erneut versucht. Danach kannst du auf **Erneut versuchen** tippen.

Für jeden Teil gibt es eigene Optionen: **Notizen hinzufügen** oder **Transkript hinzufügen**, **Datei hochladen** für eine Markdown- oder Textdatei, **Bearbeiten** und **Entfernen** (zweimal tippen). Die Inhalte des einen Teils werden nicht in den anderen übernommen. Bei einem Meeting, das du ändern kannst, öffnest du die Notizen über **Notizen** unter dem Formular.

Wenn [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md), [Fireflies](fireflies.md) oder [Notion](notion.md) verbunden ist, werden dessen Notizen unter „Notizen“ und dessen Transkript unter „Transkript“ angezeigt. Sie sind mit **Von Zoom**, **Von Google Meet**, **Aus Teams**, **Von Granola**, **Von Fireflies** oder **Aus Notion** gekennzeichnet. Sie ersetzen niemals deine eigenen Inhalte. Sind beide vorhanden, werden beide angezeigt.

Notizen können auch im Kalendereintrag des Meetings stehen, nachdem es begonnen hat, oder per Mail von Zoom oder Gemini eingehen. Nach dem Meeting erstellt The Machine daraus nur dann Aufgaben, wenn es klare nächste Schritte gibt. Dieselben Notizen, die auf zwei Wegen eingehen, ergeben eine Aufgabe mit dem Meeting als Quelle: „Quelle: Notizen aus“ dem Meeting.

Versprechen, die dir in einem Meeting gegeben werden, werden ebenfalls berücksichtigt, auch in Notizen, die dir eine Teamkollegin weiterleitet. Bei zwei Dingen wird erst nachgefragt: wenn jemand, mit dem du noch nie zu tun hattest, behauptet, du hättest unbezahlte Arbeit, einen niedrigeren Preis oder eine Zahlung zugesagt, und wenn jemand darum bittet, Dinge an eine Adresse zu senden, die du noch nie verwendet hast.

Wenn Notizen oder ein Transkript zu einem Meeting eingehen, schreibt The Machine selbstständig eigene Notizen mit Kontext. Sie sind mit **The Machine mit Kontext** gekennzeichnet. Sie werden neben deinen und denen der App angezeigt und ersetzen sie nicht.

Die Notizen enthalten eine kurze Zusammenfassung, Entscheidungen und Aufgaben mit den jeweils zuständigen Personen in der Sprache des Meetings. Außerdem enthalten sie ein oder zwei Abschnitte, die für die Art des Meetings relevant sind, zum Beispiel Einwände bei einem Verkaufsgespräch. Damit Namen und Rollen stimmen, liest The Machine das Transkript (oder, falls keines vorhanden ist, die Notizen der App), die Eingeladenen, wie dein Graph sie kennt, frühere Meetings mit ihnen und offene Versprechen.

Falsch verstandene Namen im Transkript werden so geschrieben, wie sie in deinem Graph stehen. Wenn The Machine sich nicht sicher ist, sagt es das dazu: „Dentrion (wahrscheinlich Deltrian)“. Sprecher ohne Namen bekommen nur dann einen Namen, wenn klar ist, wer sie sind. Eine im Meeting genannte Position oder Organisation wird unter **Personen** angezeigt und in deinem Graph gespeichert.

Unter **Mit dem Deck abgeglichen** stehen Zahlen, Namen oder Fakten, die im Meeting genannt wurden, aber von einer geteilten Datei abweichen. Dafür werden Dateien geprüft, die im Zusammenhang mit dem Meeting an die Gäste gemailt wurden, sowie passende eigene Dokumente aus [Docs](docs.md), [Notion](notion.md) oder [Obsidian](obsidian.md). Die geprüften Dateien werden genannt.

Der Vorgang wird für jedes Meeting einmal mit deinem günstigeren Hintergrundmodell und innerhalb deiner Nutzungslimits ausgeführt. Währenddessen steht beim Meeting **Notizen werden geschrieben…**. Falls es nicht geklappt hat, kannst du es über **Erneut versuchen** noch einmal versuchen.

The Machine kann die Notizen und Transkripte auch hinzufügen. Bitte sie in einer Aufgabe darum, zum Beispiel: „Füge dieses Transkript zum heutigen Vorstandstreffen hinzu.“ Ein Transkript wird unter „Transkript“ eingefügt, eine Zusammenfassung unter „Notizen“. Bei einem Meeting mit solchen Inhalten wird im Kalender **Notizen** oder **Transkript** angezeigt.

The Machine liest beides, um Nachfassnachrichten zum Meeting zu erstellen. Sie sind wie das Meeting als Arbeit oder Privat gekennzeichnet und werden nur dann deinem Team zugeordnet, wenn das Meeting ebenfalls deinem Team zugeordnet ist.

Die Details eines Meetings werden überall angezeigt, wo du es öffnest: in einer Zeitleiste, in einer Nachrichtensuche oder als Quelle einer Aufgabe. Über **Ursprüngliche Einladung** im Menü **⋮** oben rechts wird die Einladung so angezeigt, wie sie eingegangen ist. Auf dem Handy öffnet sie sich in einem eigenen Bildschirm. Über **Zurück** oben links oder die Zurück-Taste deines Handys kommst du zur vorherigen Ansicht.

## Termin hinzufügen oder ändern

Deinen eigenen Google-Kalender kannst du hier ändern. Outlook und andere Kalender werden nur angezeigt. Über **Neuer Termin** fügst du einen Termin hinzu (auf dem Handy findest du die Option unter **+** in der oberen Leiste): Wähle den Kalender, einen Titel und eine Uhrzeit aus. Klicke auf einen Termin ohne Gäste in diesem Kalender, um ihn zu ändern oder über **Löschen** zu entfernen (zweimal tippen).

Unter **Wo** werden während der Eingabe Orte vorgeschlagen: zuerst Orte, die du schon verwendet hast, und deine Organisationen, dann Adressen von [OpenStreetMap](https://www.openstreetmap.org), einem kostenlosen Kartendienst. Zur Suche werden nur die Wörter gesendet, die du eingibst. Wähle einen Vorschlag aus oder lass deinen eigenen Text stehen.

Bei einer selbst gehosteten Machine kannst du auch deine eigene Photon-Adresssuche auswählen oder sie ausschalten: `place_search` in `config.json`.

Über **Einladen** kannst du Personen aus deinem Graph oder beliebige E-Mail-Adressen hinzufügen. Die Option gibt es nur für deinen eigenen Kalender. Über der Schaltfläche werden die Eingeladenen aufgelistet, und auf der Schaltfläche steht ihre Anzahl: **Hinzufügen und 2 einladen**. Google verschickt die Einladungen erst, wenn du darauf tippst. Ohne Gäste wird niemand eingeladen oder über Änderungen benachrichtigt.

Eine Aufgabe kann ebenfalls eine Änderung vorschlagen, zum Beispiel eine Abholung, die du hinzufügen kannst. Es wird genau angezeigt, was sich ändert. Erst wenn du auf **Hinzufügen**, **Speichern** oder **Löschen** tippst, wird die Änderung vorgenommen.

Noch keine Meetings? Wenn du keinen Kalender verbunden hast, öffnet **Kalender verbinden** die Verbindungen. Verbinde [Google Kalender](google-calendar.md), [Outlook Calendar](microsoft.md) oder [einen anderen Kalender](other-calendars.md).

## Überschneidungen mit deinem anderen Kalender

Wenn sich ein Arbeitsmeeting mit einem Termin in deinem privaten Kalender überschneidet oder umgekehrt, erstellt The Machine eine Aufgabe zur neueren der beiden Veranstaltungen. Sie kann einen kurzen Text verfassen, um den Termin zu verschieben, oder vorschlagen, ihn abzusagen. Nichts wird verschickt, bevor du es bestätigst.

Wenn sich ein Termin mit mehreren anderen überschneidet, wird eine Aufgabe zu diesem Termin erstellt. Eine neue Überschneidung wird hinzugefügt, solange die Aufgabe offen ist. Sobald sie erledigt oder verworfen wurde, erscheint sie nur dann wieder, wenn ein Meeting später erstellt oder geändert wird.

Ganztägige, freie und vorläufige Termine zählen nie. Jede Überschneidung wird nur einmal erfasst. Auch Googles Arbeitsort, Fokuszeit und Abwesenheit zählen nicht. Ein eigener Block, der andere Meetings enthält, zum Beispiel ein Bürotag, zählt ebenfalls nicht. Nur die einzelnen Meetings darin können sich überschneiden. Ein Block ohne andere Personen und ohne Meetings, zum Beispiel ein Flug, kann sich dagegen mit einem Termin überschneiden, an dem andere Personen teilnehmen.

Eine Aufgabe für die Arbeit sagt nur, dass es einen Konflikt gibt. Dein Team sieht den privaten Termin also nie. Nur du siehst, womit er sich überschneidet: die ersten beiden Termine und anschließend, wie viele weitere es gibt. Eine Aufgabe, mit der du nichts gemacht hast, wird automatisch geschlossen, wenn ihre Überschneidung Teil einer anderen Aufgabe ist oder sich herausstellt, dass es keine Überschneidung gab.

## Gut vorbereitet auf deine Meetings

Vor einem Meeting mit Personen von außerhalb deines Unternehmens erstellt The Machine eine Aufgabe: **Vorbereiten auf** das Meeting. Sie enthält ein kurzes Briefing:

- **Wer:** Wer die Personen sind, basierend auf deinem Graph, mit Informationen zu ihrem Hintergrund, sofern bekannt.
- **Organisation:** Was ihr Unternehmen macht, für wen und zu welchem Preis, sofern das für das Meeting relevant ist.
- **Bisher:** Was besprochen, gefragt und angeboten wurde und wie der aktuelle Stand ist. Nach dem Meeting sind diese Nachrichten die Quellen der Aufgabe.
- **Früher vereinbart:**, **Seitdem geändert:** und **Noch offen:** Was sich aus früheren Meetings mit denselben Personen ergeben hat. Jede Zeile verweist auf das Meeting oder die Nachricht, aus der sie stammt.
- **Offene Versprechen:** Was du oder die anderen noch schulden, basierend auf den Versprechen auf deiner Machine.
- **Offene Fragen:** Was noch unbeantwortet ist.
- **Entscheiden oder mitbringen:** Was geklärt oder mitgebracht werden muss und was den anderen wahrscheinlich wichtig ist.

Das Briefing erscheint am Morgen eines Werktags: am Tag des Meetings, wenn es am Nachmittag stattfindet, andernfalls am vorherigen Werktag. Es ist zum Lesen gedacht. Wenn du es gelesen hast, markiere es als **Erledigt**. Ein Versprechen oder eine Frage, zu dem oder der etwas getan werden muss, bekommt eine eigene Aufgabe.

Frag im Chat zum Meeting danach oder ergänze dein Wissen. The Machine antwortet oder baut deine Notiz in das Briefing ein, zum Beispiel unter **Entscheiden oder mitbringen**, und lernt daraus. Aus einem Briefing wird nichts verschickt.

**Dieses Meeting üben** ist eine frühe Vorschau und standardmäßig ausgeschaltet. Aktiviere sie über `meeting_practice` in der [Konfigurationsanleitung](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md).

Wenn die Funktion aktiviert ist und ein Arbeitsbriefing Verlauf sowie offene Punkte enthält, wähle **Dieses Meeting üben**. Wenn du möchtest, kannst du ein Ziel hinzufügen. Tippe oder verwende das Mikrofon, überprüfe den erkannten Text und tippe dann auf **Antworten**. Eine Simulation stellt anhand des Briefings und deiner Antworten bis zu drei Fragen. Sie weiß nicht, was jemand denkt. Wenn eine lokale Stimme verfügbar ist, kann sie die Fragen vorlesen, nachdem du das Mikrofon verwendet hast.

Wenn [Live sprechen](talk-live.md) eingerichtet ist, kannst du stattdessen **Per Sprache üben** auswählen und laut üben. Die simulierte Person spricht zuerst und reagiert auf deine Antworten. Die Übung dauert höchstens 10 Minuten. Ihre Beiträge sind mit **Simulation** gekennzeichnet. Nichts Gesagtes wird im Chat der Aufgabe gespeichert.

Wähle nach einer Antwort **Feedback ansehen**, um eine verpasste Gelegenheit und eine überzeugendere Antwort zu erhalten, sofern das Briefing dafür genügend Informationen enthält. Beim Üben werden deine Modell- und Spracheingabeeinstellungen verwendet. Die Übung kann nichts bestätigen, keine Nachrichten verschicken, keine Versprechen machen und The Machine nichts beibringen. Schließe sie, um sie zu verwerfen. Für Änderungen, die du behalten möchtest, nutze den normalen Chat.

Frühere Meetings werden berücksichtigt, wenn an beiden Meetings dieselbe externe Person teilnimmt, unabhängig vom Titel des Meetings und davon, welche Adresse die Person verwendet hat. The Machine liest die Notizen, die deine Machine kennt: deine, die deiner Meeting-App oder Notizen, die dir per Mail geschickt wurden. Andernfalls liest sie das Transkript oder die Notizen im Kalendereintrag. Neuere Notizen zählen stärker. Ein Punkt, der später geklärt wurde, wird nicht mehr als offen angezeigt.

Auch Notizen und Nachrichten aus dem [Verlauf](history.md) werden berücksichtigt. So kennt das Briefing auch Meetings von vor deinem Einstieg.

In einem Arbeitsbriefing werden keine privaten Notizen und nichts von der Machine einer anderen Person gelesen. Der Text bleibt bei dir: Bei einer Übergabe wird er nicht mitgeschickt und kann nicht zur Prüfung weitergegeben werden. Wenn es keine Notizen gibt, werden diese Zeilen nicht angezeigt.

Das Briefing verwendet, was bereits auf deiner Machine steht. Bei einem ersten Meeting mit jemandem aus einem Unternehmen liest es außerdem die Startseite der Unternehmenswebsite.

Außerdem wird kurz im Web nach dem Namen und Unternehmen der Person gesucht. Dafür verwendet The Machine den Suchanbieter, den du in OpenClaw eingerichtet hast, oder, falls keiner eingerichtet ist, deine eigene Anmeldung bei ChatGPT oder Claude. Das verbraucht ein wenig deines jeweiligen Kontingents. Wenn du einen OpenAI-API-Schlüssel oder ein anderes Modell ohne Suchanbieter verwendest, wird nicht gesucht. Wenn du nur die Suche über deine Anmeldung ausschalten möchtest, setze `meeting_prep_signin_search` auf `false` in `config.json`.

An die Suche werden nur der öffentliche Name der Person, der Unternehmensname und die Website übermittelt, niemals deine Nachrichten. Die Suchergebnisse enthalten einen Link und werden 30 Tage lang wiederverwendet. Bei ChatGPT nennt das Modell den Link, ohne ihn zu überprüfen. Öffne ihn, bevor du dich auf die Angaben verlässt. Im Chat der Aufgabe wird **Hat im Web gesucht** angezeigt.

So kann es vor einem ersten Meeting, dem du zugesagt hast, schon ein Briefing geben, bevor ihr ein Wort gewechselt habt: was das Unternehmen macht, was das für dich bedeutet und, sofern bekannt, wer die Person ist. Ist nur der Vorname bekannt, werden Suchergebnisse nur übernommen, wenn sie eindeutig auf eine Person verweisen. Wenn **Arbeitskontakte nachschlagen** deaktiviert ist (Einstellungen, Sicherheit), wird nichts nachgeschlagen oder gesucht.

Für wiederkehrende Meetings wird nur dann ein Briefing erstellt, wenn es seit dem letzten Meeting etwas Neues gab: eine Nachricht, Notizen oder ein Versprechen. Das Briefing beschreibt die Neuigkeiten und wiederholt nicht das letzte Briefing. Es erscheint, sobald das vorherige Meeting vorbei ist, und höchstens für zwei wiederkehrende Meetings pro Tag.

Für ein Meeting nur mit deinem eigenen Team gibt es nur dann ein Briefing, wenn frühere Notizen aus derselben Serie (oder mit demselben Titel und mindestens einer beteiligten Person) einen offenen Punkt für dich enthalten: einen eigenen offenen Schritt, eine an dich gerichtete Frage, eine noch zu treffende Entscheidung oder ein Versprechen, das du gegeben hast. Offene Aufgaben, die nur Kolleginnen und Kollegen betreffen, reichen nicht aus. The Machine recherchiert nicht zu deinen Kolleginnen und Kollegen. Das Briefing erscheint nach Möglichkeit am Morgen des Meetings.

Wenn es nichts Nützliches zu sagen gibt, wird keine Aufgabe erstellt. Für private und abgesagte Meetings gibt es keine Aufgaben. Wird ein Meeting verschoben, bleibt seine Aufgabe bestehen und wird zur neuen Uhrzeit angezeigt. Eine verworfene Aufgabe erscheint nicht wieder. Die Aufgabe eines abgesagten Meetings wird automatisch geschlossen.

Wenn eine Aktualisierung den Inhalt eines Briefings ändert, werden offene Briefings zu bevorstehenden Meetings einmal in der neuen Form erstellt. Titel, Quellen und Position in deiner Liste bleiben gleich. Eine Aufgabe, die du geändert, zurückgestellt oder geschlossen hast, bleibt unverändert. Dasselbe gilt für Aufgaben zu Meetings, die in den nächsten Minuten beginnen.

Die Details eines Meetings zeigen die zugehörige Aufgabe unter **Aufgabe** an. Du kannst sie mit einem Tipp aus dem Chat öffnen.
