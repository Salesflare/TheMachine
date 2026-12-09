---
title: Kalender
area: calendar
summary: Die kommende Woche auf einen Blick: Meetings, fällige Aufgaben, zurückgestellte Aufgaben und Versprechen.
covers: tab:calendar
code: dashboard.html, meeting_notes.py, meeting_writer.py, calendar_clashes.py, meeting_prep.py, trip_notes.py, event_notes.py, bookings.py
order: 1
translated: fb0b3b6b5cf171be
---
## Was angezeigt wird

Deine Tage ab heute mit:

- Meetings aus den Kalendern, die du verbunden hast,
- an diesem Tag fälligen Aufgaben und zurückgestellten Aufgaben an dem Tag, an dem sie wieder anstehen,
- Nachfassnachrichten zu übergebenen Aufgaben,
- datierten Versprechen,
- [Reisen und Veranstaltungen](calendar.md#trips-and-events) aus Buchungs- und Ticketmails.

Ein Meeting in zwei Kalendern wird nur einmal angezeigt. Ein Kalender, den jemand mit dir geteilt hat, zeigt die Termine der Person ausgegraut und mit ihrem Vornamen an. Daraus entstehen nie Aufgaben. Ganztägige und mehrtägige Termine werden an jedem betreffenden Tag als ganztägig angezeigt. Eine Reise steht in der Agenda an jedem ihrer Tage zuerst und erscheint in Woche und Monat als ein durchgehender Balken über diese Tage, zum Beispiel „Reise nach Lissabon“.

Ein gemeinsam geschmiedeter Plan ist ein Versprechen. Er ist mit „Mit“ und dem Namen der anderen Person markiert. Ein Versprechen zu einem Meeting an diesem Tag mit derselben Person erscheint in der Zeile des Meetings.

**Überfällig** steht ganz oben. Bei einem Meeting mit einer offenen Aufgabe wird angezeigt, ob die **Vorbereitung bereit**, **Wird vorbereitet** oder eine **Aufgabe** ist. Eine Aufgabe, die erledigt aussieht, weil du schon geantwortet hast oder ihr Durchlauf sie als erledigt erkannt hat, wird nicht als **Fällig** angezeigt.

## Agenda, Woche oder Monat

- **Agenda** listet jeden Tag einzeln auf. Scrolle nach unten zu späteren Tagen oder nach oben zu früheren Tagen. Du kannst auch auf **Frühere Tage anzeigen** tippen. Die Ansicht reicht bis eine Woche vor dem Verbinden deines Kalenders zurück und zeigt oben eine Linie mit dem Anfangsdatum. Sobald der [Verlauf](history.md) eingelesen ist, reicht sie etwa ein Jahr zurück.
- **Woche** zeigt eine Übersicht von Montag bis Sonntag. Auf dem Handy werden drei Tage angezeigt.
- **Monat** zeigt den ganzen Monat. Auf einem Computer werden bis zu drei Einträge pro Tag angezeigt. Auf dem Handy erscheinen Punkte. Tippe auf einen Tag, um seine Einträge zu sehen.

Mit **Heute**, ‹ und › oben kannst du zwischen Wochen oder Monaten wechseln. Die ausgewählte Ansicht wird auf diesem Gerät gespeichert.

In der Wochenansicht werden gleichzeitige Termine nebeneinander angezeigt, sodass jeder lesbar bleibt. Die übrigen erscheinen als **+N**. Tippe darauf, um den Tag in der Agenda zu öffnen.

## Etwas öffnen

Klicke auf eine Zeile, um den Chat zur Aufgabe, das Versprechen, die Reise oder Veranstaltung oder das Meeting zu öffnen. Bei einem Meeting, das du hier nicht ändern kannst, etwa dem einer anderen Person oder einem mit Gästen, werden die Details angezeigt: wann, wo und wer. Personen, die deinem Graph bekannt sind, sowie Organisationen und Projekte, zu denen das Meeting gehört, sind mit ihrer Seite verlinkt. Wird eine Person in der Einladung nicht namentlich genannt, erscheint sie unter dem Namen, den dein Graph für sie kennt, andernfalls unter ihrer Adresse.

Über **„In Google Kalender öffnen“** oder **„In Outlook öffnen“** im Menü **⋮** oben rechts wird der Termin dort geöffnet. Durch das Öffnen wird nichts geändert.

Ein für ein Meeting gebuchter Raum wird unter dem Ort angezeigt, niemals als Person oder in deinem Graph.

Ein Meeting-Link wird mit dem jeweiligen Dienst angezeigt, zum Beispiel Zoom, Google Meet oder Teams, oder als **Videoanruf**. Öffne das Meeting, um teilzunehmen.

Dateien, die an eine Google-Kalender-Einladung angehängt sind, erscheinen unter **Dateien**. Jede ist mit ihrem Speicherort verlinkt. Deine Machine speichert nur den Titel und den Link, niemals die Datei.

## Reisen und Veranstaltungen

Wenn eine Flug-, Hotel-, Ferienunterkunfts-, Zug-, Bus-, Fähr-, Mietwagen-, Taxi- oder Flughafenparkplatzbuchung in deinem Posteingang eingeht, fügt deine Machine sie einer Reise hinzu. Buchungen für eine Reise landen auf derselben Reise, egal aus welchem deiner Postfächer sie stammen: die Zugfahrt zum Flughafen, die Flüge, das Auto, die Unterkunft und die Rückfahrt. Buchungen werden zusammengefasst, wenn sich ihre Tage überschneiden oder eine dort beginnt, wo die andere endet.

Die Reise wird als ein durchgehender Balken über ihre Tage angezeigt. Öffne sie, um alle Buchungen in zeitlicher Reihenfolge mit Uhrzeiten, Adresse, Buchungscode und Sitzplatz zu sehen.

Tickets für ein Konzert, ein Spiel, ein Festival oder eine Konferenz ergeben jeweils eine Veranstaltung mit Veranstaltungsort, Buchungscode, Sitzplatz und Ticketanzahl. Eine weitere Bestellung für dieselbe Veranstaltung wird derselben hinzugefügt. Eine Veranstaltung, die über dein geschäftliches Postfach gebucht wurde, ist beruflich, andernfalls privat. Tickets für etwas, das während einer Reise stattfindet, werden stattdessen der Reise hinzugefügt.

Bei einer bevorstehenden Reise zeigt deine Machine an, was noch fehlt, zum Beispiel **Keine Unterkunft für 2 Nächte gebucht** oder dass vom Flughafen zum Hotel nichts gebucht ist. Diese Zeilen sind ausgegraut und mit **Keine Buchung** markiert. Wenn für eine Reise gar keine Unterkünfte gebucht sind, wird nichts zu Übernachtungen angezeigt.

- Jede Zeile nennt, von wem die Buchung stammt, zum Beispiel **Von Example Tickets**, und öffnet die entsprechende Mail.
- Wenn aus der Mail eine Aufgabe entstanden ist, zum Beispiel die Tickets zu bezahlen, wird sie über **Aufgabe öffnen** angezeigt.
- Eine geänderte Buchung aktualisiert ihre Zeile, eine stornierte wird entfernt. Wenn alle Buchungen storniert sind, wird auch die Reise oder Veranstaltung entfernt.
- Eine Buchung für jemand anderen, etwa der an dich weitergeleitete Flug einer Kollegin, erscheint nicht bei deinen Reisen.

Die meisten Bestätigungen enthalten ihre Details in einem Format, das deine Machine ohne KI lesen kann. Bei Bestätigungen, die kein solches Format haben, etwa weitergeleiteten Mails oder Mails kleiner Buchungsseiten, liest dein [Modell](model.md) die Mail im Hintergrund, einige auf einmal. Wenn du dich deinem Nutzungslimit näherst, wartet es. Buchungsmails aus dem Jahr des [Verlaufs](history.md), das deine Machine speichert, werden im Hintergrund eingelesen, sobald der Verlauf verfügbar ist.

## Meetingnotizen und Transkript

Die Details eines Meetings haben zwei Teile. **Notizen** ist die Zusammenfassung mit Entscheidungen und Aufgaben. **Transkript** enthält wortwörtlich, was gesagt wurde. Es ist zunächst eingeklappt und zeigt die Dauer an. Über **Anzeigen** wird es geöffnet.

Wenn die Inhalte nicht geladen werden, versucht es etwa eine halbe Minute lang automatisch erneut. Tippe danach auf **Erneut versuchen**.

Für Notizen und Transkript gibt es jeweils **Notizen hinzufügen** oder **Transkript hinzufügen**, **Datei hochladen** für eine Markdown- oder Textdatei, **Bearbeiten** und **Entfernen** (zweimal tippen). Die Inhalte bleiben jeweils getrennt. Bei einem Meeting, das du ändern kannst, öffnet **Notizen** unter dem Formular die Notizen.

Wenn [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md) oder [Notion](notion.md) verbunden ist, werden die Notizen des Dienstes unter „Notizen“ und das Transkript unter „Transkript“ angezeigt. Sie sind mit **Von Zoom**, **Von Google Meet**, **Aus Teams**, **Von Granola** oder **Aus Notion** markiert. Sie ersetzen niemals deine eigenen Inhalte. Wenn beides vorhanden ist, wird beides angezeigt.

Notizen können auch im Kalendereintrag des Meetings selbst enthalten sein, nach dem Start des Meetings hinzugefügt oder per Mail von Zoom oder Gemini gesendet werden. Nach Ende des Meetings erstellt The Machine daraus nur dann Aufgaben, wenn die nächsten Schritte eindeutig sind. Wenn dieselben Notizen auf zwei Wegen eingehen, entsteht eine einzige Aufgabe mit dem Meeting als Quelle: „Quelle: Notizen aus“ dem Meeting.

Bei einem Meeting mit Transkript, aber ohne Notizen, gibt es die Option **Notizen erstellen**. The Machine erstellt aus dem Transkript eine kurze Zusammenfassung, Entscheidungen und Aufgaben samt Zuständigkeiten, und zwar in der Sprache des Meetings.

Dabei wird **Notizen werden geschrieben…** angezeigt. Die Erstellung läuft weiter, wenn du das Meeting schließt. Bei einem langen Meeting dauert es mit deinem eigenen Modell ein paar Minuten. Die Notizen sind mit **Von The Machine geschrieben** markiert und ersetzen niemals Notizen, die du hinzugefügt hast.

The Machine kann Notizen auch selbst hinzufügen. Bitte sie im Chat einer Aufgabe darum, zum Beispiel: „Füge das Transkript zum heutigen Board-Meeting hinzu.“ Ein Transkript landet unter „Transkript“, eine Zusammenfassung unter „Notizen“. Bei einem Meeting mit Notizen oder Transkript wird im Kalender **Notizen** oder **Transkript** angezeigt.

The Machine liest beides, um Nachfassaufgaben zum Meeting zu erstellen. Sie sind beruflich oder privat, je nachdem, wie das Meeting eingestuft ist. Nur wenn das Meeting für dein Team bestimmt ist, werden sie auch dem Team zugewiesen.

Die Meetingdetails sind überall verfügbar, wo du das Meeting findest: in einer Zeitleiste, in einer Nachrichtensuche oder als Quelle einer Aufgabe. Über **Ursprüngliche Einladung** im Menü **⋮** oben rechts wird die Einladung so angezeigt, wie sie eingegangen ist. Auf dem Handy öffnet sie sich in einem eigenen Bildschirm. Tippe oben links auf **Zurück** oder nutze die Zurück-Funktion deines Handys, um zur vorherigen Ansicht zurückzukehren.

## Termin hinzufügen oder ändern

Deinen eigenen Google-Kalender kannst du hier ändern. Outlook-Kalender und andere Kalender lassen sich nur ansehen. Über **Neuer Termin** kannst du einen Termin hinzufügen. Auf dem Handy findest du die Option unter **+** in der oberen Leiste. Wähle den Kalender, einen Titel und die Uhrzeit aus. Klicke auf einen Termin ohne Gäste in diesem Kalender, um ihn zu ändern oder **Löschen** zu wählen (zweimal tippen).

Unter **Wo** werden während der Eingabe Orte vorgeschlagen: zuerst Orte, die du schon verwendet hast, und deine Organisationen, dann Adressen von [OpenStreetMap](https://www.openstreetmap.org), einem kostenlosen Kartendienst. Zur Suche werden nur die Wörter gesendet, die du eingibst. Wähle einen Vorschlag aus oder behalte deinen eigenen Text.

Über **Einladen** kannst du Personen aus deinem Graph oder beliebige E-Mail-Adressen hinzufügen. Die Option gibt es nur in deinem eigenen Kalender. Über der Schaltfläche werden die eingeladenen Personen aufgelistet. Die Schaltfläche zeigt ihre Anzahl an: **Hinzufügen und 2 einladen**. Google verschickt die Einladungen erst, wenn du darauf tippst. Ohne Gäste wird niemand eingeladen und niemand über Änderungen benachrichtigt.

Eine Aufgabe kann ebenfalls eine Terminänderung vorschlagen, zum Beispiel einen Abholtermin. Dabei wird genau angezeigt, was sich ändert. Erst wenn du auf **Hinzufügen**, **Speichern** oder **Löschen** tippst, wird die Änderung vorgenommen.

Noch keine Meetings? Wenn kein Kalender verbunden ist, öffnet **Kalender verbinden** die Verbindungen. Verbinde [Google Kalender](google-calendar.md), [Outlook Calendar](microsoft.md) oder [einen anderen Kalender](other-calendars.md).

## Überschneidungen mit deinem anderen Kalender

Wenn sich ein geschäftliches Meeting mit etwas in deinem privaten Kalender überschneidet oder umgekehrt, erstellt The Machine eine Aufgabe zur neueren der beiden Veranstaltungen. Sie kann einen kurzen Entwurf für eine Verschiebung schreiben oder anbieten, abzusagen. Es wird nichts gesendet, bevor du es bestätigst.

Überschneidet sich ein Termin mit mehreren anderen, entsteht eine Aufgabe für diesen Termin. Solange sie offen ist, werden neue Überschneidungen hinzugefügt. Sobald die Aufgabe erledigt oder verworfen wurde, entsteht sie nur dann erneut, wenn später ein Meeting erstellt oder geändert wird.

Ganztägige, freie und vorläufige Termine zählen nie. Jede Überschneidung wird nur einmal aufgegriffen. Auch Googles Arbeitsort, Fokuszeit und Abwesenheit zählen nicht. Ebenso wenig ein eigener Block mit anderen Meetings, etwa einem Bürotag. Nur die Meetings innerhalb dieses Blocks können sich überschneiden. Ein Block ohne weitere Personen und ohne Meetings, etwa ein Flug, kann sich dagegen mit einem Termin überschneiden, an dem andere Personen teilnehmen.

Eine berufliche Aufgabe weist nur auf einen Konflikt hin, damit dein Team den privaten Termin nicht sieht. Nur du siehst, womit er sich überschneidet: zuerst die ersten beiden Termine, dann die Anzahl der weiteren. Eine Aufgabe, mit der du nichts gemacht hast, wird automatisch geschlossen, wenn ihre Überschneidung zu einer anderen Aufgabe gehört oder sich herausstellt, dass es gar keine Überschneidung gab.

## Bereit für deine Meetings

Vor einem Meeting mit Personen außerhalb deines Unternehmens erstellt The Machine eine Aufgabe: **Vorbereiten auf** das Meeting. Sie enthält ein kurzes Briefing:

- **Wer:** Wer die Personen sind, laut deinem Graph, sowie etwas aus ihrem Hintergrund, falls bekannt.
- **Organisation:** Was ihr Unternehmen tut, für wen und zu welchem Preis, sofern das für das Meeting relevant ist.
- **Bisher:** Was besprochen, gefragt und angeboten wurde und wie der aktuelle Stand ist. Diese Nachrichten werden nach dem Meeting als Quellen der Aufgabe aufgeführt.
- **Früher vereinbart:**, **Seitdem geändert:** und **Noch offen:** Was aus früheren Meetings mit denselben Personen hervorgegangen ist. Zu jeder Zeile gehört das Meeting oder die Nachricht, aus der sie stammt.
- **Offene Versprechen:** Was du oder die anderen noch schulden, basierend auf den Versprechen auf deiner Machine.
- **Offene Fragen:** Was noch unbeantwortet ist.
- **Entscheiden oder mitbringen:** Was geklärt oder mitgebracht werden muss und was den anderen wahrscheinlich wichtig ist.

Das Briefing erscheint am Morgen eines Arbeitstags: am Tag des Meetings, wenn es nachmittags stattfindet, andernfalls am vorhergehenden Arbeitstag. Es dient zum Lesen. Wenn du es gelesen hast, markiere es als **Erledigt**. Für ein Versprechen oder eine Frage, die erledigt werden muss, gibt es eine eigene Aufgabe.

Frag im Chat des Meetings danach oder ergänze, was du weißt. The Machine antwortet oder baut deine Notiz in das Briefing ein, zum Beispiel unter **Entscheiden oder mitbringen**, und lernt daraus. Aus einem Briefing wird nichts gesendet.

Frühere Meetings zählen, wenn an beiden eine Person von außerhalb teilnimmt, unabhängig vom Titel des Meetings und davon, welche Adresse die Person verwendet hat. Das Briefing nutzt die vorhandenen Notizen auf deiner Machine: deine eigenen, die deiner Meeting-App oder die dir per Mail zugesandten. Wenn es keine davon gibt, nutzt es das Transkript oder die Notizen im Kalendereintrag. Neuere Notizen zählen stärker. Ein später geklärter Punkt wird nicht mehr als offen angezeigt.

Auch Notizen und Nachrichten aus dem [Verlauf](history.md) werden berücksichtigt. So enthält ein Briefing auch Informationen zu Meetings, die vor deinem Start stattgefunden haben.

Ein geschäftliches Briefing liest keine privaten Notizen und nichts von der Machine einer anderen Person. Der Text bleibt bei dir: Bei einer Übergabe wird er nicht mitgegeben und kann nicht zur Überprüfung weitergeleitet werden. Gibt es keine Notizen, werden diese Zeilen nicht angezeigt.

Das Briefing verwendet, was bereits auf deiner Machine ist. Bei einem ersten Meeting mit einer Person aus einem Unternehmen wird auch die Startseite der Unternehmenswebsite gelesen.

Außerdem wird kurz im Web nach dem Namen und dem Unternehmen der Person gesucht. Dafür wird der Suchanbieter verwendet, den du in OpenClaw eingerichtet hast. Andernfalls wird deine eigene Anmeldung bei ChatGPT oder Claude genutzt, wodurch ein wenig von deinem jeweiligen Kontingent verbraucht wird. Wenn du einen OpenAI-API-Schlüssel oder ein anderes Modell ohne Suchanbieter verwendest, wird nichts gesucht. Um nur die Suche über deine Anmeldung zu deaktivieren, setze `meeting_prep_signin_search` auf `false` in `config.json`.

An die Suche werden nur der öffentliche Name, der Unternehmensname und die Website der Person übermittelt, niemals deine Nachrichten. Die gefundenen Informationen werden mit einem Link angezeigt und 30 Tage lang wiederverwendet. Bei ChatGPT nennt das Modell den Link, aber niemand überprüft ihn. Öffne ihn, bevor du dich auf die Angaben verlässt. Im Chat der Aufgabe wird **Hat im Web gesucht** angezeigt.

So kann ein Meeting, zu dem du erstmals zugesagt hast, schon vor eurem ersten Gespräch ein Briefing erhalten: was das Unternehmen tut, was das für dich bedeutet und, sofern bekannt, wer die Person ist. Wenn nur ein Vorname bekannt ist, werden Suchergebnisse nur dann übernommen, wenn sie eindeutig auf eine Person verweisen. Wenn **Arbeitskontakte nachschlagen** deaktiviert ist (Einstellungen, Sicherheit), wird nichts nachgeschlagen oder gesucht.

Für ein wiederkehrendes Meeting wird nur dann ein Briefing erstellt, wenn es seit dem letzten Treffen etwas Neues gab: eine Nachricht, Notizen oder ein Versprechen. Das Briefing zeigt die Neuigkeiten, nicht den Inhalt des letzten Briefings. Es wird erstellt, sobald das vorherige Meeting vorbei ist, und höchstens für zwei wiederkehrende Meetings pro Tag.

Für ein Meeting nur mit deinem Team gibt es nur dann ein Briefing, wenn frühere Notizen aus derselben Reihe oder mit demselben Titel, an denen mindestens eine der Personen teilgenommen hat, einen offenen Punkt für dich enthalten: eine eigene offene Aufgabe, eine Frage an dich, eine noch zu treffende Entscheidung oder ein Versprechen von dir. Offene Aufgaben, die nur Kolleginnen und Kollegen betreffen, lösen kein Briefing aus. Deine Kolleginnen und Kollegen werden nicht nachgeschlagen. Wenn möglich, erscheint das Briefing am Morgen des Meetings.

Wenn es nichts Nützliches zu sagen gibt, wird keine Aufgabe erstellt. Für private und abgesagte Meetings gibt es keine. Wird ein Meeting verschoben, bleibt seine Aufgabe bestehen und wird auf die neue Uhrzeit aktualisiert. Eine verworfene Aufgabe erscheint nicht erneut. Die Aufgabe für ein abgesagtes Meeting wird automatisch geschlossen.

Wenn eine Aktualisierung den Inhalt eines Briefings ändert, werden offene Briefings für noch bevorstehende Meetings einmal in der neuen Form geschrieben. Titel, Quellen und Position in deiner Liste bleiben gleich. Ein von dir geändertes, zurückgestelltes oder geschlossenes Briefing bleibt unverändert. Dasselbe gilt für ein Briefing zu einem Meeting, das in den nächsten Minuten beginnt.

Die Meetingdetails zeigen die Aufgabe unter **Aufgabe** an. Du kannst sie mit einem Tippen im Chat öffnen.
