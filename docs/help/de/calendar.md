---
title: Kalender
area: calendar
summary: Die kommende Woche an einem Ort: Meetings, fällige Aufgaben, zurückgestellte Aufgaben und Versprechen.
covers: tab:calendar
code: dashboard.html, meeting_notes.py, meeting_writer.py, calendar_clashes.py, meeting_prep.py, meeting_rehearsal.py, trip_notes.py, event_notes.py, bookings.py
order: 1
translated: 75a3160ccefb6b3e
---
## Was angezeigt wird

Deine Tage ab heute, mit:

- Meetings aus den Kalendern, die du verbunden hast,
- an diesem Tag fälligen Aufgaben und zurückgestellten Aufgaben an dem Tag, an dem sie wieder anstehen,
- Rückfragen zu übergebenen Aufgaben,
- Versprechen mit Datum,
- [Reisen und Veranstaltungen](calendar.md#trips-and-events) aus Buchungs- und Ticketmails.

Ein Meeting in zwei Kalendern wird nur einmal angezeigt. Ein Kalender, den jemand mit dir geteilt hat, zeigt die Termine dieser Person abgeschwächt und mit ihrem Vornamen an. Daraus entstehen nie Aufgaben. Ganztägige und mehrtägige Termine werden an jedem betroffenen Tag als ganztägig angezeigt. In der Agenda steht eine Reise an jedem ihrer Tage ganz oben. In der Wochen- und Monatsansicht wird sie als ein Balken über ihre Tage angezeigt, zum Beispiel „Reise nach Lissabon“.

Ein gemeinsam geschmiedeter Plan zählt als ein Versprechen und ist mit „Mit“ und dem Namen der anderen Person gekennzeichnet. Ein Versprechen über ein Meeting an diesem Tag mit derselben Person erscheint in der Zeile des Meetings.

**Überfällig** steht an erster Stelle. Bei einem Meeting mit einer offenen Aufgabe wird angezeigt, ob sie **Vorbereitung bereit**, **Wird vorbereitet** oder **Aufgabe** ist. Eine Aufgabe, die erledigt zu sein scheint, weil du bereits geantwortet hast oder ihr Durchlauf sie als erledigt erkannt hat, wird nicht als **Fällig** angezeigt.

## Agenda, Woche oder Monat

- **Agenda** listet jeden Tag einzeln auf. Scrolle nach unten zu späteren Tagen oder nach oben beziehungsweise über **Frühere Tage anzeigen** zu früheren Tagen. Sie reicht bis eine Woche vor dem Verbinden deines Kalenders zurück. Oben steht, ab welchem Tag sie beginnt. Sobald der [Verlauf](history.md) geladen ist, reicht sie ungefähr ein Jahr zurück.
- **Woche** zeigt eine Übersicht von Montag bis Sonntag. Auf dem Handy werden drei Tage angezeigt.
- **Monat** zeigt den ganzen Monat. Auf einem Computer werden bis zu drei Einträge pro Tag angezeigt. Auf dem Handy erscheinen Punkte. Tippe auf einen Tag, um seine Einträge zu sehen.

Mit **Heute** sowie ‹ und › oben wechselst du zwischen Wochen oder Monaten. Die ausgewählte Ansicht wird auf diesem Gerät gespeichert.

In der Wochenübersicht stehen Termine zur selben Zeit nebeneinander, bleiben aber gut lesbar. Weitere Termine werden als **+N** angezeigt. Tippe darauf, um den Tag in der Agenda zu öffnen.

## Etwas öffnen

Klicke auf eine Zeile, um den Chat zur Aufgabe, das Versprechen, die Reise oder Veranstaltung oder das Meeting zu öffnen. Bei einem Meeting, das du hier nicht ändern kannst, etwa einem Termin von jemand anderem oder einem mit Gästen, werden die Details angezeigt: wann, wo und wer. Personen, die dein Graph kennt, sowie Organisationen und Projekte, zu denen das Meeting gehört, sind mit ihren Seiten verknüpft. Bei Personen, deren Einladung keinen Namen enthält, wird der Name angezeigt, unter dem dein Graph sie kennt, oder andernfalls ihre Adresse.

Über **„In Google Kalender öffnen“** oder **„In Outlook öffnen“** im Menü **⋮** oben rechts öffnest du den Termin dort. Das bloße Öffnen ändert nichts.

Ein für ein Meeting gebuchter Konferenzraum wird unter dem Ort angezeigt, nie als Person oder in deinem Graph.

Ein Meeting-Link wird mit dem zugehörigen Dienst angezeigt, zum Beispiel Zoom, Google Meet oder Teams, oder als **Videoanruf**. Öffne das Meeting, um teilzunehmen.

Dateien, die an eine Google-Kalendereinladung angehängt sind, erscheinen unter **Dateien**. Jede Datei ist mit ihrem Speicherort verknüpft. Deine Machine speichert nur den Titel und den Link, nicht die Datei.

## Reisen und Veranstaltungen

Wenn eine Flug-, Hotel-, Ferienwohnungs-, Zug-, Bus-, Fähr-, Mietwagen-, Taxi- oder Flughafenparkplatzbuchung in deinen Mails eingeht, fügt deine Machine sie einer Reise hinzu. Buchungen für dieselbe Reise werden einer Reise zugeordnet, egal aus welchem deiner Postfächer sie stammen: der Zug zum Flughafen, die Flüge, das Auto, die Unterkunft und die Rückreise. Buchungen werden zusammengefasst, wenn sich ihre Tage überschneiden oder eine dort beginnt, wo die andere endet.

Die Reise wird als ein Balken über ihre Tage angezeigt. Öffne sie, um alle Buchungen in zeitlicher Reihenfolge mit Uhrzeiten, Adresse, Buchungscode und Sitzplatz zu sehen.

Tickets für ein Konzert, ein Spiel, ein Festival oder eine Konferenz ergeben jeweils eine Veranstaltung mit Ort, Buchungscode, Sitzplatz und Anzahl der Tickets. Eine zweite Bestellung für dieselbe Veranstaltung wird derselben Veranstaltung zugeordnet. Eine Veranstaltung, die über dein berufliches Postfach gebucht wurde, ist „Arbeit“, andernfalls „Privat“. Tickets für etwas, das während einer Reise stattfindet, werden stattdessen der Reise zugeordnet.

Bei einer bevorstehenden Reise zeigt deine Machine an, was noch fehlt, zum Beispiel **Keine Unterkunft für 2 Nächte gebucht** oder dass keine Fahrt vom Flughafen zum Hotel gebucht ist. Diese Zeilen sind abgeschwächt dargestellt und mit **Keine Buchung** gekennzeichnet. Bei einer Reise ohne Übernachtungen gibt es keinen Hinweis zu Nächten.

- In jeder Zeile steht, von wem die Buchung stammt, zum Beispiel **Von Example Tickets**. Tippe darauf, um die Mail zu öffnen.
- Wenn aus der Mail eine Aufgabe entstanden ist, etwa die Tickets zu bezahlen, wird sie über **Aufgabe öffnen** angezeigt.
- Bei einer geänderten Buchung wird die Zeile aktualisiert. Eine stornierte Buchung wird entfernt. Wenn alle Buchungen storniert sind, wird auch die Reise oder Veranstaltung entfernt.
- Buchungen für andere Personen, etwa der Flug einer Kollegin, der an dich weitergeleitet wurde, erscheinen nicht bei deinen Reisen.

Die meisten Bestätigungen enthalten ihre Details in einem Format, das deine Machine ohne KI auslesen kann. Bei Bestätigungen, bei denen das nicht geht, etwa weitergeleiteten Mails oder kleinen Buchungsseiten, liest dein [Modell](model.md) die Mail im Hintergrund, einige nach der anderen. Wenn du dich deinem Nutzungslimit näherst, wartet es. Buchungsmails aus dem Jahr des [Verlaufs](history.md), den deine Machine speichert, werden im Hintergrund gelesen, sobald der Verlauf geladen ist.

## Meetingnotizen und Transkript

Die Details eines Meetings bestehen aus zwei Teilen. **Notizen** enthalten die Zusammenfassung: Entscheidungen und Aufgaben. Das **Transkript** gibt Wort für Wort wieder, was gesagt wurde. Es ist zunächst eingeklappt und zeigt die Dauer an. Über **Anzeigen** kannst du es öffnen.

Wenn die Inhalte nicht geladen werden, versucht es etwa eine halbe Minute lang automatisch erneut. Danach tippe auf **Erneut versuchen**.

Für Notizen und Transkript gibt es jeweils die Optionen **Notizen hinzufügen** oder **Transkript hinzufügen**, **Datei hochladen** für eine Markdown- oder Textdatei, **Bearbeiten** und **Entfernen**. Tippe zum Entfernen zweimal. Was du zum einen hinzufügst, bleibt dort. Bei einem Meeting, das du ändern kannst, öffnet **Notizen** unter dem Formular die Notizen.

Wenn [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md), [Fireflies](fireflies.md) oder [Notion](notion.md) verbunden ist, erscheinen die jeweiligen Notizen unter „Notizen“ und das Transkript unter „Transkript“. Sie sind mit **Von Zoom**, **Von Google Meet**, **Aus Teams**, **Von Granola**, **Von Fireflies** oder **Aus Notion** gekennzeichnet. Sie ersetzen nie deine eigenen Einträge. Wenn beides vorhanden ist, wird beides angezeigt.

Notizen können auch im Kalendereintrag des Meetings selbst, nach Beginn des Meetings, oder per Mail von Zoom oder Gemini eingehen. Nach dem Meeting erstellt The Machine daraus nur dann Aufgaben, wenn die nächsten Schritte eindeutig sind. Wenn dieselben Notizen auf zwei Wegen eingehen, entsteht eine einzige Aufgabe mit dem Meeting als Quelle: „Quelle: Notizen aus“ dem Meeting.

Auch Versprechen, die dir in einem Meeting gegeben werden, zählen dazu. Das gilt auch für Notizen, die eine Teamkollegin oder ein Teamkollege weiterleitet. Zwei Dinge werden zuerst geprüft: wenn jemand, mit dem du bisher nie zu tun hattest, behauptet, du hättest unbezahlter Arbeit, einem niedrigeren Preis oder einer Zahlung zugestimmt, und wenn jemand dich bittet, etwas an eine Adresse zu senden, die du noch nie verwendet hast.

Wenn Notizen oder ein Transkript zu einem Meeting eingehen, schreibt The Machine selbstständig eigene Notizen dazu. Sie sind mit **The Machine mit Kontext** gekennzeichnet. Sie erscheinen neben deinen Notizen und denen der App und ersetzen diese nicht.

Die Notizen enthalten eine kurze Zusammenfassung, Entscheidungen und Aufgaben mit den jeweils zuständigen Personen in der Sprache des Meetings. Dazu kommen ein oder zwei Abschnitte, die zur Art des Meetings passen, etwa Einwände bei einem Verkaufsgespräch. Damit Namen und Rollen stimmen, liest The Machine das Transkript oder, falls keines vorliegt, die Notizen der App, die eingeladenen Personen, wie dein Graph sie kennt, frühere Meetings mit ihnen und offene Versprechen.

Falsch verstandene Namen aus dem Transkript werden so geschrieben, wie dein Graph sie kennt. Wenn The Machine sich nicht sicher ist, sagt sie das dazu: „Dentrion (wahrscheinlich Deltrian)“. Personen ohne Namen bekommen nur dann einen Namen, wenn klar ist, wer sie sind. Der im Meeting genannte Beruf oder die Organisation einer Person wird unter **Personen** angezeigt und von deinem Graph übernommen.

Unter **Mit dem Deck abgeglichen** stehen Zahlen, Namen oder Fakten, die im Meeting genannt wurden, aber von Angaben in einer geteilten Datei abweichen. The Machine prüft Dateien, die im Umfeld des Meetings per Mail an die Gäste geschickt wurden, sowie passende eigene Dokumente aus [Docs](docs.md), [Notion](notion.md) oder [Obsidian](obsidian.md). Die geprüften Dateien werden genannt.

Die Notizen werden einmal pro Meeting mit deinem günstigeren Hintergrundmodell erstellt und unterliegen deinen Nutzungslimits. Währenddessen steht beim Meeting **Notizen werden geschrieben…**. Falls das nicht klappt, kannst du **Erneut versuchen**.

The Machine kann die Notizen auch hinzufügen. Bitte sie in einer Aufgabe darum, zum Beispiel: „Füge dieses Transkript zum heutigen Board-Meeting hinzu.“ Ein Transkript kommt unter „Transkript“, eine Zusammenfassung unter „Notizen“. Bei einem Meeting mit hinzugefügten Notizen wird im Kalender **Notizen** oder **Transkript** angezeigt.

The Machine liest beides, um Nachfassnachrichten für das Meeting zu erstellen. Sie sind wie das Meeting als „Arbeit“ oder „Privat“ gekennzeichnet und werden nur dann mit deinem Team geteilt, wenn das Meeting ebenfalls mit deinem Team geteilt wird.

Du findest die Details eines Meetings überall dort, wo du es öffnest: in einer Zeitleiste, in einer Nachrichtensuche oder als Quelle einer Aufgabe. Über **Ursprüngliche Einladung** im Menü **⋮** oben rechts wird die Einladung so angezeigt, wie sie eingegangen ist. Auf dem Handy öffnet sie sich als eigener Bildschirm. Über **Zurück** oben links oder die Zurück-Taste deines Handys kommst du wieder zur vorherigen Ansicht.

## Termin hinzufügen oder ändern

Deinen eigenen Google-Kalender kannst du hier ändern. Outlook und andere Kalender werden nur angezeigt. Über **Neuer Termin** fügst du einen Termin hinzu. Auf dem Handy findest du die Option unter **+** in der oberen Leiste. Wähle den Kalender, einen Titel und eine Uhrzeit aus. Klicke auf einen Termin ohne Gäste in diesem Kalender, um ihn zu ändern oder über **Löschen** zu entfernen. Tippe zum Löschen zweimal.

Unter **Wo** werden während der Eingabe Orte vorgeschlagen: zuerst bereits verwendete Orte und deine Organisationen, danach Adressen von [OpenStreetMap](https://www.openstreetmap.org), einem kostenlosen Kartendienst. Zum Suchen werden nur die von dir eingegebenen Wörter gesendet. Wähle einen Vorschlag aus oder verwende deinen eigenen Text.

Über **Einladen** kannst du Personen aus deinem Graph oder beliebige E-Mail-Adressen hinzufügen. Die Option gibt es nur in deinem eigenen Kalender. Über der Schaltfläche siehst du, wer eine Einladung erhält. Auf der Schaltfläche steht die Anzahl, zum Beispiel **Hinzufügen und 2 Personen einladen**. Google sendet die Einladungen erst, wenn du darauf tippst. Ohne Gäste wird niemand eingeladen oder über Änderungen informiert.

Eine Aufgabe kann auch eine Änderung vorschlagen, etwa einen Abholtermin, den du hinzufügen kannst. Es wird genau angezeigt, was sich ändert. Erst wenn du auf **Hinzufügen**, **Speichern** oder **Löschen** tippst, wird die Änderung vorgenommen.

Noch keine Meetings? Wenn du keinen Kalender verbunden hast, öffnet **Kalender verbinden** die Verbindungen. Verbinde [Google Kalender](google-calendar.md), [Outlook-Kalender](microsoft.md) oder [einen anderen Kalender](other-calendars.md).

## Konflikte mit deinem anderen Kalender

Wenn sich ein Arbeitsmeeting mit einem Termin in deinem persönlichen Kalender überschneidet oder umgekehrt, erstellt The Machine eine Aufgabe zum neueren der beiden Termine. Sie kann eine kurze Nachricht zum Verschieben entwerfen oder vorschlagen, den Termin abzusagen. Nichts wird gesendet, bis du es bestätigst.

Wenn sich ein Termin mit mehreren anderen überschneidet, wird eine einzige Aufgabe zu diesem Termin erstellt. Solange sie offen ist, wird jede neue Überschneidung hinzugefügt. Sobald die Aufgabe erledigt oder verworfen ist, erscheint sie erst wieder, wenn ein späterer Termin erstellt oder geändert wird.

Ganztägige, als frei markierte und vorläufige Termine zählen nie. Jeder Konflikt wird nur einmal angezeigt. Auch Googles Arbeitsort, Fokuszeit und Abwesenheit zählen nicht. Ebenso wenig zählen eigene Zeitblöcke, die andere Meetings enthalten, etwa ein Bürotag. Nur die Meetings darin können zu Konflikten führen. Ein Zeitblock ohne weitere Personen und ohne Meetings, etwa ein Flug, kann sich dagegen mit einem Termin überschneiden, an dem andere beteiligt sind.

Eine Aufgabe vom Typ „Arbeit“ weist nur auf einen Konflikt hin. Dein Team sieht daher nie den persönlichen Termin. Nur du siehst, womit sich der Termin überschneidet: die ersten beiden Einträge und anschließend die Anzahl weiterer. Eine Aufgabe, für die du nichts unternommen hast, wird automatisch geschlossen, wenn der Konflikt einen anderen Termin betrifft oder sich herausstellt, dass gar keiner vorlag.

## Vorbereitung auf deine Meetings

Vor einem Meeting mit Personen außerhalb deines Unternehmens erstellt The Machine eine Aufgabe: **Vorbereiten auf** das Meeting. Sie enthält ein kurzes Briefing:

- **Wer:** Wer die Personen sind, basierend auf deinem Graph und, falls bekannt, mit Informationen zu ihrem Hintergrund.
- **Organisation:** Was ihr Unternehmen anbietet, für wen und zu welchem Preis, sofern das für das Meeting wichtig ist.
- **Bisher:** Was besprochen, gefragt und angeboten wurde und wie der aktuelle Stand ist. Nach dem Meeting werden diese Nachrichten als Quellen der Aufgabe angezeigt.
- **Früher vereinbart:**, **Seitdem geändert:** und **Noch offen:** Was sich aus früheren Meetings mit denselben Personen ergeben hat. Jede Zeile verweist auf das betreffende Meeting oder die Nachricht.
- **Offene Versprechen:** Was du oder die anderen noch schulden, basierend auf den Versprechen in deiner Machine.
- **Offene Fragen:** Was noch unbeantwortet ist.
- **Entscheiden oder mitbringen:** Was zu klären oder mitzubringen ist und was den anderen wahrscheinlich wichtig ist.

Das Briefing erscheint am Morgen eines Arbeitstags: am Tag des Meetings, wenn es nachmittags stattfindet, andernfalls am vorherigen Arbeitstag. Es ist zum Lesen da. Wenn du es gelesen hast, markiere es als **Erledigt**. Versprechen oder Fragen darin, für die etwas getan werden muss, erhalten eine eigene Aufgabe.

Frag im Chat des Meetings danach oder ergänze dein Wissen. The Machine antwortet oder arbeitet deine Notiz in das Briefing ein, zum Beispiel unter **Entscheiden oder mitbringen**, und lernt daraus. Aus einem Briefing wird nichts gesendet.

**Dieses Meeting üben** ist eine frühe Vorschau und standardmäßig deaktiviert. Du kannst die Funktion mit `meeting_practice` in der [Konfigurationsanleitung](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) aktivieren.

Wenn die Funktion aktiviert ist und ein Arbeitsbriefing Verlauf enthält sowie etwas geklärt werden muss, wähle **Dieses Meeting üben**. Wenn du möchtest, kannst du ein Ziel hinzufügen. Tippe deine Antwort ein oder verwende das Mikrofon. Überprüfe den erkannten Text und tippe dann auf **Antworten**. Eine Simulation stellt anhand des Briefings und deiner Antworten bis zu drei Fragen. Sie weiß nicht, was jemand denkt. Wenn eine lokale Stimme verfügbar ist, kann sie die Fragen vorlesen, nachdem du das Mikrofon verwendet hast.

Wenn [Live sprechen](talk-live.md) eingerichtet ist, kannst du stattdessen **Per Sprache üben** wählen, um laut zu üben. Die simulierte Person beginnt das Gespräch und reagiert auf deine Antworten, bis zu 10 Minuten lang. Ihre Äußerungen sind mit **Simulation** gekennzeichnet. Gesprochenes wird nicht im Chat der Aufgabe gespeichert.

Wähle nach einer Antwort **Feedback ansehen**, um eine verpasste Gelegenheit und eine bessere Antwort zu erhalten, sofern das Briefing genügend Informationen enthält. Für die Übung werden deine Modell- und Spracheingabeeinstellungen verwendet. Sie kann nichts genehmigen, keine Nachrichten senden, keine Versprechen machen und The Machine nichts beibringen. Schließe die Übung, um sie zu verwerfen. Für Änderungen, die du behalten möchtest, verwende den normalen Chat.

Frühere Meetings werden berücksichtigt, wenn bei beiden mindestens eine Person von außerhalb dabei war, unabhängig vom Namen des Meetings und der verwendeten Adresse. The Machine liest die Notizen, die deine Machine gespeichert hat: deine eigenen, die deiner Meeting-App oder per Mail erhaltene Notizen. Falls es keine gibt, liest sie das Transkript oder die Notizen im Kalendereintrag. Neuere Notizen zählen stärker. Ein Punkt, der später geklärt wurde, wird nicht mehr als offen angezeigt.

Auch Notizen und Nachrichten aus dem [Verlauf](history.md) zählen. So kann ein Briefing frühere Meetings berücksichtigen, die vor deinem Start stattgefunden haben.

Ein Arbeitsbriefing liest keine persönlichen Notizen und nichts von der Machine einer anderen Person. Der Text bleibt bei dir: Bei einer Übergabe wird er nicht mitgegeben und kann nicht zur Prüfung weitergegeben werden. Wenn keine Notizen vorhanden sind, werden diese Zeilen nicht angezeigt.

Das Briefing verwendet Informationen, die bereits auf deiner Machine stehen. Bei einem ersten Meeting mit jemandem aus einem Unternehmen liest The Machine außerdem die Startseite der Unternehmenswebsite.

Zusätzlich führt The Machine eine kurze Websuche nach dem Namen der Person und dem Unternehmen durch. Dabei verwendet sie den Suchanbieter, den du in OpenClaw eingerichtet hast, oder andernfalls deine eigene Anmeldung bei ChatGPT oder Claude. Das verbraucht einen kleinen Teil des jeweiligen Kontingents. Wenn du einen OpenAI-API-Schlüssel oder ein anderes Modell ohne Suchanbieter verwendest, wird nichts gesucht. Um nur die Suche über die Anmeldung zu deaktivieren, setze `meeting_prep_signin_search` in `config.json` auf `false`.

An die Suche werden nur der öffentliche Name, der Firmenname und die Website übermittelt, niemals deine Nachrichten. Die Suchergebnisse werden mit einem Link angezeigt und 30 Tage lang wiederverwendet. Bei ChatGPT gibt das Modell den Link an. Die Angaben werden nicht geprüft. Öffne den Link, bevor du dich darauf verlässt. Im Chat der Aufgabe steht **Hat im Web gesucht**.

So kann ein Briefing für ein erstes Meeting, dem du bereits zugesagt hast, entstehen, bevor ihr ein Wort gewechselt habt. Es enthält Informationen dazu, was das Unternehmen macht, was das für dich bedeutet und, sofern bekannt, wer die Person ist. Wenn nur ein Vorname vorliegt, übernimmt The Machine Suchergebnisse nur, wenn sie eindeutig auf eine Person verweisen. Wenn **Arbeitskontakte nachschlagen** unter Einstellungen und Sicherheit deaktiviert ist, werden weder Kontakte nachgeschlagen noch Suchanfragen durchgeführt.

Für wiederkehrende Meetings wird nur dann ein Briefing erstellt, wenn es seit dem letzten Termin etwas Neues gibt: eine Nachricht, Notizen oder ein Versprechen. Es nennt die Neuigkeiten, nicht den Inhalt des letzten Briefings. Das Briefing erscheint erst, wenn der vorherige Termin vorbei ist. Für höchstens zwei wiederkehrende Meetings pro Tag wird ein Briefing erstellt.

Für ein Meeting nur mit deinem Team gibt es nur dann ein Briefing, wenn frühere Notizen aus derselben Serie oder mit demselben Titel, an der beziehungsweise dem mindestens eine der beteiligten Personen teilgenommen hat, einen offenen Punkt für dich enthalten: eine eigene offene Aufgabe, eine an dich gerichtete Frage, eine noch zu treffende Entscheidung oder ein von dir gegebenes Versprechen. Aufgaben, die nur Kolleginnen oder Kollegen betreffen, lösen kein Briefing aus. The Machine schlägt deine Kolleginnen und Kollegen nicht nach. Wenn möglich, erscheint das Briefing am Morgen des Meetings.

Wenn es nichts Nützliches zu sagen gibt, wird keine Aufgabe erstellt. Für private oder abgesagte Meetings gibt es keine Briefings. Wird ein Meeting verschoben, bleibt die zugehörige Aufgabe erhalten und wird auf die neue Uhrzeit aktualisiert. Eine verworfene Aufgabe erscheint nicht erneut. Die Aufgabe für ein abgesagtes Meeting wird automatisch geschlossen.

Wenn eine Aktualisierung den Inhalt eines Briefings ändert, werden offene Briefings für bevorstehende Meetings einmal neu erstellt. Titel, Quellen und Position in deiner Liste bleiben gleich. Ein Briefing, das du geändert, zurückgestellt oder geschlossen hast, bleibt unverändert. Das gilt auch für Briefings zu Meetings, die in wenigen Minuten beginnen.

Die Details des Meetings zeigen die zugehörige Aufgabe unter **Aufgabe**. Tippe darauf, um direkt zu ihrem Chat zu gelangen.
