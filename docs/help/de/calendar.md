---
title: Kalender
area: calendar
summary: Die kommende Woche auf einen Blick: Meetings, fällige und zurückgestellte Aufgaben sowie Versprechen.
covers: tab:calendar
code: dashboard.html, meeting_notes.py, meeting_writer.py, calendar_clashes.py, meeting_prep.py, trip_notes.py, event_notes.py, bookings.py
order: 1
translated: 7adc4b04bbed9455
---
## Was angezeigt wird

Deine Tage ab heute, mit:

- Meetings aus den Kalendern, die du verbunden hast,
- Aufgaben, die an dem Tag fällig sind, und zurückgestellte Aufgaben an dem Tag, an dem sie wieder anstehen,
- Nachfassnachrichten zu übergebenen Aufgaben,
- Versprechen mit einem Datum,
- [Reisen und Veranstaltungen](calendar.md#trips-and-events) aus Buchungs- und Ticketmails.

Ein Meeting, das in zwei Kalendern steht, wird nur einmal angezeigt. In einem Kalender, den jemand mit dir geteilt hat, werden die Termine der Person ausgegraut und mit ihrem Vornamen angezeigt. Daraus entstehen nie Aufgaben. Ganztägige und mehrtägige Termine werden an jedem ihrer Tage als ganztägig angezeigt. In der Agenda steht eine Reise an jedem ihrer Tage ganz oben. In der Wochen- und Monatsansicht wird sie als durchgehender Balken angezeigt, zum Beispiel „Reise nach Lissabon“.

Ein gemeinsam gefasster Plan ist ein einzelnes Versprechen, gekennzeichnet mit „Mit“ und dem Namen der anderen Person. Ein Versprechen zu einem Meeting an diesem Tag mit derselben Person steht in der Zeile des Meetings.

**Überfällig** steht ganz oben. Bei einem Meeting mit einer offenen Aufgabe wird deren Status angezeigt: **Vorbereitung bereit**, **Wird vorbereitet** oder **Aufgabe**. Eine Aufgabe, die erledigt aussieht, weil du bereits geantwortet hast oder ihr Durchlauf sie als erledigt erkannt hat, wird nicht als **Fällig** angezeigt.

## Agenda, Woche oder Monat

- **Agenda** zeigt jeden Tag einzeln an. Scrolle nach unten zu späteren Tagen oder nach oben beziehungsweise tippe auf **Frühere Tage anzeigen**, um frühere Tage anzusehen. Die Ansicht reicht bis eine Woche vor dem Zeitpunkt zurück, an dem du deinen Kalender verbunden hast. Oben steht, ab welchem Tag sie angezeigt wird. Sobald dein [Verlauf](history.md) geladen ist, reicht sie ungefähr ein Jahr zurück.
- **Woche** zeigt eine Übersicht von Montag bis Sonntag. Auf dem Handy werden drei Tage angezeigt.
- **Monat** zeigt den ganzen Monat. Auf einem Computer werden bis zu drei Termine pro Tag angezeigt. Auf dem Handy siehst du Punkte. Tippe auf einen Tag, um seine Termine aufzurufen.

Mit **Heute**, ‹ und › oben wechselst du zwischen Wochen oder Monaten. Deine Auswahl wird auf diesem Gerät gespeichert.

In der Wochenübersicht stehen Termine zur selben Zeit nebeneinander und bleiben dabei gut lesbar. Weitere Termine werden als **+N** angezeigt. Tippe darauf, um den Tag in der Agenda zu öffnen.

## Etwas öffnen

Klicke auf eine Zeile, um den Chat der Aufgabe, das Versprechen, die Reise oder Veranstaltung oder das Meeting zu öffnen. Bei einem Meeting, das du hier nicht ändern kannst, zum Beispiel einem Meeting einer anderen Person oder einem mit Gästen, werden die Details angezeigt: wann, wo und mit wem. Personen, die dein Graph kennt, sowie die Organisationen und Projekte, zu denen das Meeting gehört, sind mit ihrer jeweiligen Seite verlinkt. Wird eine Person in der Einladung nicht benannt, erscheint stattdessen der Name, unter dem dein Graph sie kennt, oder ihre Adresse.

Mit **In Google Calendar öffnen** (oder **In Outlook öffnen**) im Menü **⋮** oben rechts öffnest du den Termin dort. Das Ansehen ändert nichts.

Ein für ein Meeting gebuchter Besprechungsraum wird unter „Wo“ angezeigt, aber nie als Person oder in deinem Graph.

Ein Meeting-Link wird mit dem Namen des Dienstes angezeigt, zum Beispiel Zoom, Google Meet oder Teams, oder als **Videoanruf**. Öffne das Meeting, um teilzunehmen.

Dateien, die an eine Google Calendar-Einladung angehängt sind, werden unter **Dateien** angezeigt. Jede Datei ist mit ihrem Speicherort verlinkt. Deine Machine speichert nur den Titel und den Link, nie die Datei selbst.

## Reisen und Veranstaltungen

Wenn eine Buchung für einen Flug, ein Hotel, eine Ferienwohnung, einen Zug, Bus, eine Fähre, einen Mietwagen, ein Taxi oder einen Flughafenparkplatz in deinem Postfach eingeht, fügt deine Machine sie einer Reise hinzu. Buchungen für dieselbe Reise werden in einer Reise zusammengefasst, unabhängig davon, aus welchem deiner Postfächer sie stammen: die Zugfahrt zum Flughafen, die Flüge, das Auto, die Unterkunft und die Rückfahrt. Buchungen werden zusammengeführt, wenn sich ihre Tage überschneiden oder eine Buchung dort endet, wo die nächste beginnt.

Die Reise wird über ihre Tage hinweg als ein Balken angezeigt. Öffne sie, um alle Buchungen in zeitlicher Reihenfolge mit Uhrzeit, Adresse, Buchungscode und Sitzplatz zu sehen.

Tickets für ein Konzert, ein Spiel, ein Festival oder eine Konferenz werden als Veranstaltung erfasst, jeweils eine pro Veranstaltung. Angezeigt werden der Ort, der Buchungscode, der Sitzplatz und die Anzahl der Tickets. Eine zweite Bestellung für dieselbe Veranstaltung wird derselben Veranstaltung hinzugefügt. Eine Veranstaltung, die über dein geschäftliches Postfach gebucht wurde, ist geschäftlich, andernfalls privat. Tickets für etwas, das während einer Reise stattfindet, werden stattdessen der Reise hinzugefügt.

Bei einer bevorstehenden Reise zeigt deine Machine an, was noch fehlt, zum Beispiel **Für 2 Nächte keine Unterkunft gebucht** oder dass nichts für die Fahrt vom Flughafen zum Hotel gebucht ist. Diese Zeilen sind ausgegraut und mit **Keine Buchung** gekennzeichnet. Bei einer Reise ohne Unterkunft wird nichts zu Übernachtungen angezeigt.

- Jede Zeile zeigt, von wem die Buchung stammt, zum Beispiel **Von Example Tickets**, und öffnet die entsprechende Mail.
- Wenn aus der Mail eine Aufgabe erstellt wurde, zum Beispiel die Tickets zu bezahlen, wird sie über **Aufgabe öffnen** angezeigt.
- Eine geänderte Buchung aktualisiert die entsprechende Zeile. Eine stornierte Buchung wird entfernt. Wenn alle Buchungen storniert sind, wird auch die Reise oder Veranstaltung entfernt.
- Eine Buchung für jemand anderen, zum Beispiel der Flug einer Kollegin, der an dich weitergeleitet wurde, erscheint nicht bei deinen Reisen.

Die meisten Bestätigungen enthalten ihre Details in einem Format, das deine Machine ohne KI lesen kann. Bei Bestätigungen, die das nicht tun, zum Beispiel weitergeleiteten Mails oder Mails von kleineren Buchungsseiten, liest dein [Modell](model.md) die Mail im Hintergrund, einige nach der anderen. Wenn du dich deinem Nutzungslimit näherst, wartet es. Buchungsmails aus dem Jahr deines [Verlaufs](history.md), das deine Machine speichert, werden im Hintergrund gelesen, sobald der Verlauf geladen ist.

## Meetingnotizen und Transkript

Die Details eines Meetings bestehen aus zwei Teilen. **Notizen** ist die Zusammenfassung mit Entscheidungen und Aufgaben. Das **Transkript** gibt Wort für Wort wieder, was gesagt wurde. Es ist zunächst eingeklappt und zeigt an, wie lange es dauert. Mit **Anzeigen** öffnest du es.

Wenn die Inhalte nicht geladen werden, versucht es etwa eine halbe Minute lang automatisch erneut. Tippe danach auf **Erneut versuchen**.

Für beide gibt es eigene Optionen: **Notizen hinzufügen** oder **Transkript hinzufügen**, **Datei hochladen** für eine Markdown- oder Textdatei, **Bearbeiten** und **Entfernen** (zweimal tippen). Was du zu einem Teil hinzufügst, bleibt dort. Bei einem Meeting, das du ändern kannst, öffnet **Notizen** unter dem Formular die Notizen.

Wenn [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md) oder [Notion](notion.md) verbunden ist, erscheinen die Notizen des Dienstes unter „Notizen“ und das Transkript unter „Transkript“. Sie sind mit **Von Zoom**, **Von Google Meet**, **Aus Teams**, **Von Granola** oder **Aus Notion** gekennzeichnet. Sie ersetzen nie deine eigenen Inhalte. Wenn beides vorhanden ist, wird beides angezeigt.

Notizen können auch im Kalendereintrag des Meetings selbst stehen, nachdem das Meeting begonnen hat hinzugefügt werden oder per Mail von Zoom oder Gemini kommen. Nach dem Meeting erstellt The Machine daraus nur dann Aufgaben, wenn klare nächste Schritte enthalten sind. Wenn dieselben Notizen auf zwei Wegen eingehen, entsteht nur eine Aufgabe. Als Quelle wird das Meeting angegeben: „Quelle: Notizen aus“ dem Meeting.

Versprechen, die dir in einem Meeting gegeben werden, zählen ebenfalls, auch in Notizen, die eine Teamkollegin weiterleitet. Zwei Dinge werden zuerst überprüft: Wenn jemand, mit dem du noch nie zu tun hattest, behauptet, du hättest kostenloser Arbeit, einem Rabatt oder einer Zahlung zugestimmt, und wenn jemand dich bittet, etwas an eine Adresse zu senden, die du noch nie verwendet hast.

Wenn die Notizen oder das Transkript eines Meetings eingehen, schreibt The Machine automatisch eigene Notizen dazu, gekennzeichnet mit **The Machine mit Kontext**. Sie erscheinen neben deinen Notizen und denen der App und ersetzen diese nicht.

Sie enthalten eine kurze Zusammenfassung, Entscheidungen und Aufgaben samt den zuständigen Personen in der Sprache des Meetings sowie ein oder zwei weitere Abschnitte, die für die Art des Meetings wichtig sind, zum Beispiel Einwände bei einem Verkaufsgespräch. Um Namen und Rollen richtig zuzuordnen, liest The Machine das Transkript (andernfalls die Notizen der App), die eingeladenen Personen, wie dein Graph sie kennt, frühere Meetings mit ihnen und offene Versprechen.

Namen, die im Transkript falsch verstanden wurden, werden so geschrieben, wie dein Graph sie kennt. Wenn The Machine sich nicht sicher ist, steht das dabei: „Dentrion (wahrscheinlich Deltrian)“. Personen, die nicht namentlich genannt werden, bekommen nur dann einen Namen, wenn klar ist, wer sie sind. Eine im Meeting genannte Position oder Organisation einer Person erscheint unter **Personen** und wird von deinem Graph übernommen.

**Mit dem Deck abgeglichen** listet Zahlen, Namen oder Fakten auf, die im Meeting genannt wurden und denen eine geteilte Datei widerspricht. Dafür werden Dateien geprüft, die den Gästen rund um das Meeting per Mail geschickt wurden, sowie deine eigenen passenden Dokumente aus [Docs](docs.md), [Notion](notion.md) oder [Obsidian](obsidian.md). Die geprüften Dateien werden genannt.

Der Abgleich wird einmal pro Meeting mit deinem günstigeren Hintergrundmodell und innerhalb deiner Nutzungslimits ausgeführt. Währenddessen wird beim Meeting **Notizen werden geschrieben…** angezeigt. Wenn der Abgleich nicht abgeschlossen werden konnte, kannst du auf **Erneut versuchen** tippen.

Du kannst die Notizen auch von The Machine hinzufügen lassen. Bitte sie in einer Aufgabe darum, zum Beispiel: „Füge dieses Transkript zum heutigen Board-Meeting hinzu“. Ein Transkript kommt unter „Transkript“, eine Zusammenfassung unter „Notizen“. Bei einem Meeting mit solchen Inhalten wird im Kalender **Notizen** oder **Transkript** angezeigt.

The Machine liest beides, um Nachfassnachrichten für das Meeting zu erstellen. Sie sind wie das Meeting geschäftlich oder privat und gehen nur dann an dein Team, wenn das Meeting ebenfalls dorthin gehört.

Ein Meeting lässt sich überall mit diesen Details öffnen, wo du es findest: in einer Zeitleiste, in einer Nachrichtensuche oder als Quelle einer Aufgabe. Über **Ursprüngliche Einladung** im Menü **⋮** oben rechts wird die Einladung so angezeigt, wie sie eingegangen ist. Auf dem Handy öffnet sie sich in einem eigenen Bildschirm. Über **Zurück** oben links oder die Zurück-Taste deines Handys kehrst du zur vorherigen Ansicht zurück.

## Termin hinzufügen oder ändern

Deinen eigenen Google-Kalender kannst du hier ändern. Outlook und andere Kalender werden nur angezeigt. Über **Neuer Termin** fügst du einen Termin hinzu (auf dem Handy findest du die Option unter **+** in der oberen Leiste): Wähle den Kalender, einen Titel und die Uhrzeit aus. Klicke auf einen Termin ohne Gäste in diesem Kalender, um ihn zu ändern oder über **Löschen** zu entfernen (zweimal tippen).

Unter **Wo** werden beim Tippen Orte vorgeschlagen: zuerst Orte, die du bereits verwendet hast, und deine Organisationen, danach Adressen aus [OpenStreetMap](https://www.openstreetmap.org), einem kostenlosen Kartendienst. Für die Suche werden nur die Wörter gesendet, die du eingibst. Wähle einen Vorschlag aus oder lass deinen eigenen Text stehen.

Über **Einladen** fügst du Personen aus deinem Graph oder beliebige E-Mail-Adressen hinzu. Die Option gibt es nur in deinem eigenen Kalender. Über dem Button werden die eingeladenen Personen aufgelistet. Der Button zeigt ihre Anzahl an: **Hinzufügen und 2 einladen**. Google versendet die Einladungen erst, wenn du darauf tippst. Ohne Gäste wird niemand eingeladen und niemand erhält eine Aktualisierung.

Eine Aufgabe kann ebenfalls eine Änderung vorschlagen, zum Beispiel einen Abholtermin. Es wird genau angezeigt, was geändert wird. Erst wenn du auf **Hinzufügen**, **Speichern** oder **Löschen** tippst, wird die Änderung vorgenommen.

Noch keine Meetings? Wenn kein Kalender verbunden ist, öffnet **Kalender verbinden** die Verbindungen. Verbinde [Google Kalender](google-calendar.md), [Outlook Calendar](microsoft.md) oder [einen anderen Kalender](other-calendars.md).

## Überschneidungen mit deinem anderen Kalender

Wenn sich ein geschäftliches Meeting mit etwas in deinem privaten Kalender überschneidet oder umgekehrt, erstellt The Machine eine Aufgabe zum späteren der beiden Termine. Sie kann eine kurze Nachricht zum Verschieben entwerfen oder vorschlagen, den Termin abzusagen. Nichts wird gesendet, bevor du es bestätigst.

Wenn sich ein Termin mit mehreren anderen überschneidet, gibt es nur eine Aufgabe dazu. Eine neue Überschneidung wird ihr hinzugefügt, solange sie offen ist. Sobald sie erledigt oder verworfen wurde, erscheint sie nur dann wieder, wenn ein Meeting später erstellt oder geändert wird.

Ganztägige, als frei markierte und vorläufige Termine zählen nie. Jede Überschneidung wird nur einmal erfasst. Auch der Arbeitsort, die Fokuszeit und die Abwesenheit in Google zählen nicht. Ebenso wenig zählen eigene Zeitblöcke mit anderen Meetings, zum Beispiel ein Bürotag. Nur die Meetings innerhalb solcher Blöcke können sich überschneiden. Ein Block ohne weitere Personen und Meetings, zum Beispiel ein Flug, überschneidet sich weiterhin mit einem Termin, an dem andere Personen teilnehmen.

Eine geschäftliche Aufgabe weist nur auf den Konflikt hin. Dein Team sieht den privaten Termin daher nie. Nur du siehst, womit er sich überschneidet: die ersten beiden Termine und dann die Anzahl der weiteren. Eine Aufgabe, mit der du nichts gemacht hast, wird automatisch geschlossen, wenn die Überschneidung zu einer anderen Aufgabe gehört oder sich herausstellt, dass es gar keine Überschneidung gab.

## Bereit für deine Meetings

Vor einem Meeting mit Personen von außerhalb deines Unternehmens erstellt The Machine eine Aufgabe: **Vorbereiten auf** das Meeting. Sie enthält ein kurzes Briefing:

- **Wer:** Wer die Personen sind, laut deinem Graph, ergänzt um Informationen zu ihrem Hintergrund, sofern bekannt.
- **Organisation:** Was ihr Unternehmen anbietet, für wen und zu welchem Preis, wenn das für das Meeting wichtig ist.
- **Bisher:** Was ihr besprochen, angefragt und angeboten habt und wie der aktuelle Stand ist. Nach dem Meeting sind diese Nachrichten Quellen der Aufgabe.
- **Früher vereinbart:**, **Seitdem geändert:** und **Noch offen:** Was bei früheren Meetings mit denselben Personen besprochen wurde. Jede Zeile verweist auf das Meeting oder die Nachricht, aus der sie stammt.
- **Offene Versprechen:** Was du oder die anderen noch erfüllen müsst, laut den Versprechen auf deiner Machine.
- **Offene Fragen:** Was noch unbeantwortet ist.
- **Entscheiden oder mitbringen:** Was geklärt oder mitgebracht werden sollte und was den anderen wahrscheinlich wichtig ist.

Das Briefing erscheint am Morgen eines Arbeitstags: am Tag des Meetings, wenn es nachmittags stattfindet, andernfalls am vorherigen Arbeitstag. Es ist zum Lesen gedacht. Sobald du es gelesen hast, wird es als **Erledigt** markiert. Ein darin enthaltenes Versprechen oder eine Frage, zu dem oder der du etwas unternehmen musst, bekommt eine eigene Aufgabe.

Frag im Chat des Meetings danach oder ergänze dein Wissen. The Machine antwortet oder arbeitet deine Notiz in das Briefing ein, zum Beispiel unter **Entscheiden oder mitbringen**, und lernt daraus. Aus einem Briefing wird nichts gesendet.

Frühere Meetings zählen, wenn eine externe Person bei beiden dabei ist, unabhängig davon, wie das Meeting hieß oder welche Adresse die Person verwendet hat. The Machine liest die Notizen, die deine Machine hat: deine eigenen, die deiner Meeting-App oder die Notizen, die sie dir per Mail geschickt hat. Andernfalls liest sie das Transkript oder die Notizen im Kalendereintrag. Neuere Notizen zählen stärker. Was später geklärt wurde, wird nicht mehr als offen angezeigt.

Auch Notizen und Nachrichten aus dem [Verlauf](history.md) zählen. So weiß das Briefing auch über Meetings Bescheid, die vor deinem Einstieg stattgefunden haben.

Ein geschäftliches Briefing liest keine privaten Notizen und nichts von der Machine einer anderen Person. Der Text bleibt bei dir: Bei einer Übergabe wird er nicht mitgegeben und kann nicht zur Prüfung weitergegeben werden. Wenn keine Notizen vorhanden sind, erscheinen diese Zeilen nicht.

Das Briefing verwendet Informationen, die bereits auf deiner Machine vorhanden sind. Bei einem ersten Meeting mit jemandem aus einem Unternehmen wird zusätzlich die Startseite der Unternehmenswebsite gelesen.

Außerdem wird kurz im Web nach dem Namen und Unternehmen der Person gesucht. Verwendet wird der Suchanbieter, den du in OpenClaw eingerichtet hast. Andernfalls wird deine eigene ChatGPT- oder Claude-Anmeldung verwendet, wodurch ein kleiner Teil deines Kontingents verbraucht wird. Wenn du einen OpenAI API-Schlüssel oder ein anderes Modell, aber keinen Suchanbieter eingerichtet hast, wird nicht gesucht. Um nur die Suche über die Anmeldung zu deaktivieren, setze `meeting_prep_signin_search` auf `false` in `config.json`.

An die Suche werden nur der öffentliche Name, der Unternehmensname und die Website der Person übermittelt, niemals deine Nachrichten. Die Suchergebnisse werden mit einem Link angezeigt und 30 Tage lang wiederverwendet. Bei ChatGPT nennt das Modell den Link, aber nichts überprüft ihn. Öffne ihn, bevor du dich auf die Angaben verlässt. Im Chat der Aufgabe wird **Hat im Web gesucht** angezeigt.

So kann ein Briefing schon vor dem ersten Wortwechsel für ein Meeting erscheinen, zu dem du bereits zugesagt hast. Es enthält Informationen dazu, was das Unternehmen macht, was das für dich bedeutet und, falls bekannt, wer die Person ist. Wenn nur der Vorname bekannt ist, werden Suchergebnisse nur übernommen, wenn sie eindeutig auf eine Person verweisen. Wenn **Arbeitskontakte nachschlagen** deaktiviert ist (Einstellungen, Sicherheit), wird nichts nachgeschlagen oder gesucht.

Für ein wiederkehrendes Meeting wird nur dann ein Briefing erstellt, wenn seit dem letzten Termin etwas passiert ist: eine Nachricht, Notizen oder ein Versprechen. Es beschreibt die Neuerungen und nicht den Inhalt des letzten Briefings. Es erscheint, sobald der vorherige Termin vorbei ist, und höchstens für zwei wiederkehrende Meetings pro Tag.

Für ein Meeting nur mit deinem Team gibt es nur dann ein Briefing, wenn frühere Notizen aus derselben Reihe (oder mit demselben Titel, sofern eine Person an beiden Meetings teilgenommen hat) noch etwas für dich offenlassen: einen eigenen offenen Schritt, eine an dich gerichtete Frage, eine noch zu treffende Entscheidung oder ein Versprechen von dir. Offene Aufgaben, die nur Kolleginnen und Kollegen betreffen, reichen dafür nicht aus. Das Briefing sucht nicht nach Informationen über deine Kolleginnen und Kollegen und erscheint, wenn möglich, am Morgen des Meetings.

Wenn es nichts Nützliches zu sagen gibt, wird keine Aufgabe erstellt. Für private und abgesagte Meetings gibt es keine. Wird ein Meeting verschoben, bleibt die Aufgabe erhalten und wird auf die neue Uhrzeit angepasst. Eine verworfene Aufgabe erscheint nicht wieder. Die Aufgabe eines abgesagten Meetings wird automatisch geschlossen.

Wenn eine Aktualisierung den Inhalt eines Briefings verändert, werden offene Briefings für bevorstehende Meetings einmal in der neuen Form erstellt. Titel, Quellen und Position in deiner Liste bleiben gleich. Ein Briefing, das du geändert, zurückgestellt oder geschlossen hast, bleibt unverändert. Das gilt auch für Briefings zu Meetings, die in den nächsten Minuten beginnen.

Die Details des Meetings zeigen die zugehörige Aufgabe unter **Aufgabe**, einen Tipp vom Chat der Aufgabe entfernt.
