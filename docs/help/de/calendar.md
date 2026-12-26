---
title: Kalender
area: calendar
summary: Die kommende Woche an einem Ort: Meetings, fällige Aufgaben, zurückgestellte Aufgaben und Versprechen.
covers: tab:calendar
code: dashboard.html, machine/meetings/meeting_notes.py, machine/briefings/writer.py, machine/meetings/calendar_clashes.py, machine/briefings/prep.py, machine/briefings/rehearsal.py, machine/knowledge/trip_notes.py, machine/knowledge/event_notes.py, machine/meetings/bookings.py
order: 1
translated: 5e21b7b7c1096954
---
## Was angezeigt wird

Deine Tage ab heute mit:

- Meetings aus den Kalendern, die du verbunden hast,
- an diesem Tag fälligen Aufgaben und zurückgestellten Aufgaben an dem Tag, an dem sie wieder erscheinen,
- Nachfragen zu übergebenen Aufgaben,
- datierten Versprechen,
- [Reisen und Terminen](calendar.md#trips-and-events) aus deinen Buchungs- und Ticketmails.

Ein Meeting in zwei Kalendern wird nur einmal angezeigt. Ein Kalender, den jemand mit dir geteilt hat, zeigt die Termine der Person dezent und mit ihrem Vornamen an. Daraus entstehen nie Aufgaben. Ganztägige und mehrtägige Termine werden an jedem Tag, den sie umfassen, als ganztägig angezeigt. In der Agenda steht eine Reise an jedem ihrer Tage ganz oben. In der Wochen- und Monatsansicht erstreckt sie sich als ein Balken über die betreffenden Tage, zum Beispiel „Reise nach Lissabon“.

Ein gemeinsam gefasster Plan ist ein Versprechen. Es ist mit „Mit“ und dem Namen der anderen Person gekennzeichnet. Ein Versprechen über ein Meeting an diesem Tag mit derselben Person erscheint in der Zeile des Meetings.

**Überfällig** steht ganz oben. Bei einem Meeting mit einer offenen Aufgabe wird angezeigt: **Vorbereitung bereit**, **Wird vorbereitet**, während The Machine daran arbeitet, oder **Aufgabe**. Eine Aufgabe, die offenbar erledigt ist (du hast schon geantwortet oder der Durchlauf hat ergeben, dass sie erledigt ist), wird nicht als **Fällig** angezeigt.

## Agenda, Woche oder Monat

- **Agenda** listet jeden Tag auf. Scrolle nach unten, um spätere Tage zu sehen, oder nach oben (oder tippe auf **Frühere Tage anzeigen**), um frühere Tage zu sehen. Die Ansicht reicht bis zu einer Woche vor dem Verbinden deines Kalenders zurück. Oben steht eine Zeile mit dem Startdatum. Sobald der [Verlauf](history.md) geladen ist, reicht sie etwa ein Jahr zurück.
- **Woche** zeigt eine Übersicht von Montag bis Sonntag. Auf dem Handy werden drei Tage angezeigt.
- **Monat** zeigt den ganzen Monat. Auf einem Computer werden bis zu drei Einträge pro Tag angezeigt. Auf dem Handy siehst du Punkte. Tippe auf einen Tag, um seine Einträge aufzurufen.

Mit **Heute**, ‹ und › oben wechselst du zwischen Wochen oder Monaten. Die ausgewählte Ansicht wird auf diesem Gerät gespeichert.

In der Wochenübersicht stehen gleichzeitige Termine nebeneinander, damit jeder lesbar bleibt. Die übrigen Termine werden als **+N** angezeigt. Tippe darauf, um den Tag in der Agenda zu öffnen.

## Etwas öffnen

Klicke auf eine Zeile, um den Chat zur Aufgabe, das Versprechen, die Reise oder den Termin oder das Meeting zu öffnen. Bei einem Meeting, das du hier nicht ändern kannst, etwa weil es jemand anderem gehört oder Gäste hat, werden die Details angezeigt: wann und wo es stattfindet und wer dabei ist. Personen, die dein Graph kennt, sowie die Organisationen und Projekte, zu denen das Meeting gehört, sind mit ihren Seiten verlinkt. Wird jemand in der Einladung nicht namentlich genannt, erscheint der Name, den dein Graph für die Person kennt, oder andernfalls ihre Adresse.

Bei einem Meeting mit einer Aufgabe öffnet die Zeile das Meeting. Die Kennzeichnung (**Aufgabe**, **Vorbereitung bereit**) öffnet die Aufgabe. Auf dem Handy öffnest du das Meeting und tippst unter **Aufgabe** auf die Aufgabe.

Mit **„In Google Kalender öffnen“** (oder **„In Outlook öffnen“**) im Menü **⋮** oben rechts öffnest du den Termin dort. Beim bloßen Ansehen wird nichts geändert.

Ein für ein Meeting gebuchter Meetingraum wird unter „Wo“ angezeigt, nie als Person oder in deinem Graph.

Ein Meeting-Link wird mit dem jeweiligen Dienst angezeigt, zum Beispiel Zoom, Google Meet oder Teams, oder als **Videoanruf**. Öffne das Meeting, um teilzunehmen.

Dateien, die an eine Google-Kalender-Einladung angehängt sind, erscheinen unter **Dateien**. Jede Datei ist mit ihrem Speicherort verlinkt. Deine Machine speichert nur den Titel und den Link, niemals die Datei.

## Reisen und Termine

Wenn eine Flug-, Hotel-, Ferienhaus-, Zug-, Bus-, Fähr-, Mietwagen-, Taxi- oder Flughafenparkplatzbuchung in deinem Postfach eingeht, fügt deine Machine sie einer Reise hinzu. Buchungen für dieselbe Reise werden zu einer Reise zusammengefasst, auch wenn sie aus verschiedenen Postfächern stammen: die Zugfahrt zum Flughafen, die Flüge, das Auto, die Unterkunft und die Rückfahrt. Buchungen werden zusammengefasst, wenn sich ihre Tage überschneiden oder eine direkt nach der anderen stattfindet.

Die Reise wird als ein Balken über die betreffenden Tage angezeigt. Öffne sie, um alle Buchungen in zeitlicher Reihenfolge mit Uhrzeit, Adresse, Buchungscode und Sitzplatz zu sehen.

Tickets für ein Konzert, ein Spiel, ein Festival oder eine Konferenz ergeben je Veranstaltung einen Termin mit Veranstaltungsort, Buchungscode, Sitzplatz und Anzahl der Tickets. Eine zweite Bestellung für dieselbe Veranstaltung wird demselben Termin hinzugefügt. Eine Veranstaltung, die über dein Arbeitskonto gebucht wurde, ist „Arbeit“, andernfalls „Privat“. Tickets für eine Veranstaltung während einer Reise werden stattdessen der Reise hinzugefügt.

Bei einer bevorstehenden Reise zeigt deine Machine an, was noch fehlt, zum Beispiel **Keine Unterkunft für 2 Nächte gebucht** oder dass keine Fahrt vom Flughafen zum Hotel gebucht wurde. Diese Zeilen sind dezent dargestellt und mit **Keine Buchung** gekennzeichnet. Bei einer Reise ohne gebuchte Unterkunft gibt es keinen Hinweis auf Übernachtungen.

- Jede Zeile zeigt, von wem die Buchung stammt, zum Beispiel **Von Example Tickets**, und öffnet die entsprechende Mail.
- Wenn aus der Mail eine Aufgabe entstanden ist, etwa das Bezahlen der Tickets, wird sie über **Aufgabe öffnen** angezeigt.
- Eine geänderte Buchung aktualisiert die entsprechende Zeile. Eine stornierte Buchung wird entfernt. Wenn alle Buchungen storniert sind, wird auch die Reise oder Veranstaltung entfernt.
- Buchungen für andere Personen, zum Beispiel der weitergeleitete Flug einer Kollegin oder eines Kollegen, erscheinen nicht bei deinen Reisen.

Die meisten Bestätigungen enthalten ihre Details in einem Format, das deine Machine ohne KI lesen kann. Bei anderen, etwa weitergeleiteten Mails oder Buchungen von kleinen Anbietern, liest dein [Modell](model.md) die Mail im Hintergrund, einige auf einmal. Wenn du dich deinem Nutzungslimit näherst, wartet es. Buchungsmails aus dem Jahr des [Verlaufs](history.md), den deine Machine speichert, werden im Hintergrund gelesen, sobald der Verlauf geladen ist.

## Meetingnotizen und Transkript

Die Details eines Meetings bestehen aus zwei Teilen. **Notizen** sind die Zusammenfassung: Entscheidungen und Aufgaben. **Transkript** ist das wortgetreu Gesagte. Es ist zunächst eingeklappt und zeigt die Dauer an. Mit **Anzeigen** wird es geöffnet.

Wenn die Inhalte nicht geladen werden, versucht die App es etwa eine halbe Minute lang automatisch erneut. Danach kannst du auf **Erneut versuchen** tippen.

Für jeden Teil gibt es eigene Optionen: **Notizen hinzufügen** oder **Transkript hinzufügen**, **Datei hochladen** für eine Markdown- oder Textdatei, **Bearbeiten** und **Entfernen** (zweimal tippen). Die Inhalte eines Teils bleiben dort. Bei einem Meeting, das du ändern kannst, öffnet **Notizen** unter dem Formular die Notizen.

Wenn [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md), [Fireflies](fireflies.md) oder [Notion](notion.md) verbunden ist, erscheinen die Notizen des jeweiligen Dienstes unter „Notizen“ und das Transkript unter „Transkript“. Sie sind mit **Von Zoom**, **Von Google Meet**, **Aus Teams**, **Von Granola**, **Von Fireflies** oder **Aus Notion** gekennzeichnet. Sie ersetzen nie deine eigenen Inhalte. Sind beide vorhanden, werden beide angezeigt.

Notizen können auch im Kalendereintrag des Meetings selbst enthalten sein, nachdem das Meeting begonnen hat, oder per Mail von Zoom oder Gemini eingehen. Nach dem Meeting erstellt The Machine daraus nur bei eindeutigen nächsten Schritten Aufgaben. Wenn dieselben Notizen auf zwei Wegen eingehen, wird nur eine Aufgabe erstellt. Als Quelle wird das Meeting angegeben: „Quelle: Notizen aus“ dem Meeting.

Versprechen, die du in einem Meeting gegeben hast, werden ebenfalls erfasst, auch in Notizen, die dir jemand aus dem Team weiterleitet. Zwei Dinge werden zuerst überprüft: Wenn jemand, mit dem du bisher nicht zu tun hattest, behauptet, du hättest kostenloser Arbeit, einem niedrigeren Preis oder einer Zahlung zugestimmt, und wenn jemand darum bittet, etwas an eine Adresse zu schicken, die du noch nie verwendet hast.

Wenn Notizen oder ein Transkript zu einem Meeting eingehen, schreibt The Machine selbstständig eigene Notizen dazu. Sie sind mit **The Machine mit Kontext** gekennzeichnet. Sie erscheinen neben deinen Notizen und denen der App, ersetzen diese aber nie.

Die Notizen enthalten eine kurze Zusammenfassung, Entscheidungen und Aufgaben mit den jeweils zuständigen Personen in der Sprache des Meetings sowie ein oder zwei Abschnitte, die für die Art des Meetings wichtig sind, zum Beispiel Einwände bei einem Verkaufsgespräch. Damit Namen und Rollen stimmen, liest The Machine das Transkript (oder andernfalls die Notizen der App), die eingeladenen Personen, wie dein Graph sie kennt, frühere Meetings mit ihnen und offene Versprechen.

Im Transkript falsch verstandene Namen werden so geschrieben, wie dein Graph sie kennt. Wenn The Machine sich nicht sicher ist, sagt sie das dazu: „Dentrion (wahrscheinlich Deltrian)“. Personen, die nicht namentlich genannt werden, bekommen nur dann einen Namen, wenn klar ist, wer sie sind. Der im Meeting genannte Beruf oder die Organisation einer Person erscheint unter **Personen** und wird in deinem Graph gespeichert.

Unter **Mit dem Deck abgeglichen** werden Zahlen, Namen oder Fakten aufgeführt, die im Meeting anders genannt wurden als in einer geteilten Datei. Überprüft werden Dateien, die Gäste rund um das Meeting per Mail geschickt haben, sowie passende eigene Dokumente aus [Docs](docs.md), [Notion](notion.md) oder [Obsidian](obsidian.md). Die überprüften Dateien werden genannt.

Die Verarbeitung läuft einmal pro Meeting auf deinem günstigeren Hintergrundmodell und innerhalb deiner Nutzungslimits. Während die Notizen geschrieben werden, steht beim Meeting **Notizen werden geschrieben…**. Wenn das nicht geklappt hat, kannst du auf **Erneut versuchen** tippen.

Du kannst sie auch von The Machine hinzufügen lassen. Bitte sie in einer Aufgabe darum, zum Beispiel: „Füge dieses Transkript zum heutigen Meeting des Boards hinzu“. Ein Transkript kommt unter „Transkript“, eine Zusammenfassung unter „Notizen“. Bei einem Meeting mit solchen Inhalten stehen im Kalender **Notizen** oder **Transkript**.

The Machine liest beides, um Nachfassnachrichten zum Meeting zu erstellen. Sie sind wie das Meeting entweder Arbeit oder Privat und werden nur dann mit deinem Team geteilt, wenn auch das Meeting geteilt wird.

Ein Meeting öffnet sich mit diesen Details überall dort, wo du es findest: in einer Zeitleiste, in einer Nachrichtensuche oder als Quelle einer Aufgabe. **Ursprüngliche Einladung** im Menü **⋮** oben rechts zeigt die Einladung so, wie sie eingegangen ist. Auf dem Handy wird sie auf einem eigenen Bildschirm geöffnet. Mit **Zurück** oben links oder der Zurück-Taste deines Handys kehrst du zur vorherigen Ansicht zurück.

## Einen Termin hinzufügen oder ändern

Deinen eigenen Google-Kalender kannst du hier ändern. Outlook und andere Kalender lassen sich nur ansehen. Mit **Neuer Termin** fügst du einen Termin hinzu (auf dem Handy über **+** in der oberen Leiste): Wähle den Kalender, einen Titel und eine Uhrzeit aus. Klicke auf einen Termin ohne Gäste in diesem Kalender, um ihn zu ändern oder **Löschen** (zweimal tippen).

Unter „Wo“ werden während der Eingabe Orte vorgeschlagen: zuerst Orte, die du bereits verwendet hast, und deine Organisationen, danach Adressen von [OpenStreetMap](https://www.openstreetmap.org), einer kostenlosen Karte. Nur die eingegebenen Wörter werden zur Suche gesendet. Wähle einen Vorschlag aus oder behalte deinen eigenen Text.

Mit einer selbst gehosteten Machine kannst du auch Photon für die Adresssuche auswählen oder die Suche deaktivieren: `place_search` in `config.json`.

Mit **Einladen** fügst du Personen aus deinem Graph oder eine beliebige E-Mail-Adresse hinzu. Die Option gibt es nur für deinen eigenen Kalender. Wer eine Einladung erhält, wird oberhalb der Schaltfläche aufgeführt. Die Schaltfläche zeigt die Anzahl an: **Hinzufügen und 2 einladen**. Google versendet die Einladungen erst, wenn du darauf tippst. Ohne Gäste wird niemand eingeladen oder benachrichtigt.

Eine Aufgabe kann auch eine Änderung vorschlagen, zum Beispiel einen Abholtermin. Genau angezeigt wird, was geändert wird. Die Änderung erfolgt erst, wenn du auf **Hinzufügen**, **Speichern** oder **Löschen** tippst.

Noch keine Meetings? Wenn du keinen Kalender verbunden hast, öffnet **Kalender verbinden** die Verbindungen. Verbinde [Google Kalender](google-calendar.md), [Outlook-Kalender](microsoft.md) oder [einen anderen Kalender](other-calendars.md).

## Überschneidungen mit deinem anderen Kalender

Wenn sich ein Meeting bei der Arbeit mit einem Termin in deinem privaten Kalender überschneidet oder umgekehrt, erstellt The Machine eine Aufgabe zum späteren der beiden Termine. Sie kann eine kurze Nachricht zum Verschieben entwerfen oder anbieten, den Termin abzusagen. Nichts wird versendet, bevor du es bestätigst.

Überschneidet sich ein Termin mit mehreren anderen, wird eine Aufgabe zu diesem Termin erstellt. Solange sie offen ist, kommen neue Überschneidungen dazu. Sobald sie erledigt oder verworfen ist, erscheint sie nur wieder, wenn später ein Meeting erstellt oder geändert wird.

Ganztägige, freie und vorläufige Termine werden nie berücksichtigt. Jede Überschneidung wird nur einmal erfasst. Auch der Arbeitsort, die Fokuszeit und „Abwesend“ in Google zählen nicht. Ebenso wenig ein eigener Block, der andere Meetings umfasst, etwa ein Bürotag: Nur die darin enthaltenen Meetings können sich überschneiden. Ein Block ohne andere Personen und Meetings, etwa ein Flug, überschneidet sich weiterhin mit einem Termin, an dem andere Personen teilnehmen.

Eine Aufgabe für die Arbeit weist nur auf einen Konflikt hin. Dein Team sieht daher nie den privaten Termin. Nur du siehst, womit er sich überschneidet: zuerst die beiden ersten Termine, dann die Anzahl der übrigen. Eine Aufgabe, die du nicht bearbeitet hast, wird automatisch geschlossen, wenn sich ihr Termin mit einer anderen Aufgabe überschneidet oder doch kein Konflikt vorlag.

## Für deine Meetings bereit sein

Vor einem Meeting mit Personen außerhalb deines Unternehmens erstellt The Machine eine Aufgabe: **Vorbereiten auf** das Meeting. Sie enthält eine kurze Übersicht:

- **Wer:** Wer die Personen sind, laut deinem Graph, und, sofern bekannt, etwas zu ihrem Hintergrund.
- **Organisation:** Was ihr Unternehmen macht, für wen und zu welchem Preis, sofern das für das Meeting wichtig ist.
- **Bisher:** Was ihr besprochen, gefragt und angeboten habt und wo es gerade steht. Nach dem Meeting sind diese Nachrichten die Quellen der Aufgabe.
- **Früher vereinbart:**, **Seitdem geändert:** und **Noch offen:** Was bei früheren Meetings mit denselben Personen besprochen wurde. Jede Zeile verweist auf das Meeting oder die Nachricht, aus der sie stammt.
- **Offene Versprechen:** Was du oder die anderen noch zu tun habt, basierend auf den Versprechen auf deiner Machine.
- **Offene Fragen:** Was noch unbeantwortet ist.
- **Entscheiden oder mitbringen:** Was zu klären oder mitzubringen ist und was den anderen wahrscheinlich wichtig ist.

Wenn später neue Nachrichten zum Meeting eingehen, stehen ihre Inhalte oben unter **Seitdem geändert:**. Der Rest der Übersicht bleibt erhalten.

Die Übersicht erscheint am Morgen eines Arbeitstags: am Tag des Meetings, wenn es nachmittags stattfindet, andernfalls am vorherigen Arbeitstag. Sie ist zum Lesen da: Tippe auf **Erledigt**, wenn du sie gelesen hast. Ein Versprechen oder eine Frage, um die du dich kümmern musst, erhält eine eigene Aufgabe.

Frag im Chat des Meetings danach oder ergänze dein Wissen: The Machine antwortet oder verarbeitet deine Notiz in der Übersicht, zum Beispiel unter **Entscheiden oder mitbringen**, und lernt daraus. Aus einer Übersicht wird nichts versendet.

**Dieses Meeting üben** ist eine frühe Vorschau und standardmäßig deaktiviert. Aktiviere sie mit `meeting_practice` im [Konfigurationsleitfaden](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md).

Wenn die Funktion aktiviert ist und eine Arbeitsübersicht Verlauf und offene Punkte enthält, kannst du **Dieses Meeting üben** auswählen. Wenn du möchtest, kannst du ein Ziel hinzufügen. Tippe oder verwende das Mikrofon, überprüfe den erkannten Text und tippe dann auf **Antworten**. Eine Simulation stellt bis zu drei Fragen, basierend auf der Übersicht und deinen Antworten. Sie weiß nicht, was jemand denkt. Wenn eine lokale Stimme verfügbar ist, kann sie die Fragen vorlesen, nachdem du das Mikrofon verwendet hast.

Wenn du gerade eine Mail zum Meeting geschickt hast, gibt es oft schon eine Aufgabe. Dann wird keine Übersicht erstellt. Stattdessen findest du **Dieses Meeting üben** auf dieser Aufgabe, bis das Meeting beginnt. Die Übung berücksichtigt die Angaben in der Aufgabe und ihren Nachrichten.

Wenn [Live sprechen](talk-live.md) eingerichtet ist, kannst du **Per Sprache üben** auswählen, um laut zu üben. Die simulierte Person spricht zuerst und reagiert auf deine Antworten. Die Übung dauert höchstens 10 Minuten. Ihre Beiträge sind mit **Simulation** gekennzeichnet. Wenn sie stumm bleibt, sagt The Machine innerhalb weniger Sekunden Bescheid. Wähle dann **Erneut versuchen**. Gesprochenes wird nicht im Chat der Aufgabe gespeichert.

Wähle nach einer Antwort **Feedback ansehen**, um eine verpasste Gelegenheit und eine bessere Antwort zu erhalten, sofern die Übersicht genug Informationen enthält. Für die Übung gelten deine Modell- und Spracheingabeeinstellungen. Sie kann nichts bestätigen, keine Nachrichten senden, keine Versprechen machen und The Machine nichts beibringen. Wähle **Noch einmal üben** für eine weitere Runde oder schließe die Übung, um sie zu verwerfen. Verwende den normalen Chat, wenn du Änderungen behalten möchtest.

Frühere Meetings werden berücksichtigt, wenn an beiden eine Person von außerhalb teilgenommen hat, egal wie das Meeting hieß oder welche Adresse die Person verwendet hat. The Machine liest die Notizen, die deine Machine gespeichert hat: deine, die deiner Meeting-App oder die Notizen, die dir per Mail geschickt wurden. Gibt es keine, werden das Transkript oder die Notizen im Kalendereintrag herangezogen. Neuere Notizen haben mehr Gewicht. Ein Punkt, der später geklärt wurde, wird nicht mehr als offen angezeigt.

Auch Notizen und Nachrichten aus dem [Verlauf](history.md) werden berücksichtigt. So kann die Übersicht auch frühere Meetings einbeziehen.

Eine Arbeitsübersicht liest keine privaten Notizen und nichts von der Machine einer anderen Person. Vielleicht liest du sie auf einem geteilten Bildschirm. Deshalb werden auch Mails in deinem Arbeitskonto nicht berücksichtigt, wenn daraus nur private Aufgaben entstanden sind, zum Beispiel eine Frage zu Partyfotos. Der Text bleibt bei dir: Bei einer Übergabe wird er nicht mitgeschickt und kann nicht zur Überprüfung weitergegeben werden. Ohne Notizen erscheinen diese Zeilen nicht.

Die Übersicht verwendet, was bereits auf deiner Machine ist. Bei einem ersten Meeting mit jemandem aus einem Unternehmen liest sie außerdem die Startseite der Unternehmenswebsite.

Zusätzlich führt sie eine kurze Websuche nach dem Namen und Unternehmen der anderen Person durch. Dafür nutzt sie deine Anmeldung bei ChatGPT oder Claude und verbraucht einen kleinen Teil deines Kontingents. Wenn du in OpenClaw einen Suchanbieter eingerichtet hast, wird dieser verwendet. Wenn du einen OpenAI-API-Schlüssel oder ein anderes Modell, aber keinen Suchanbieter eingerichtet hast, wird nichts gesucht. Um nur die Suche über die Anmeldung zu deaktivieren, setze `meeting_prep_signin_search` in `config.json` auf `false`.

An die Suche werden nur der öffentliche Name, der Unternehmensname und die Website der Person übermittelt, niemals deine Nachrichten. Die Suchergebnisse werden mit einem Link angezeigt und 30 Tage lang wiederverwendet. Bei ChatGPT nennt das Modell den Link. Die Angaben werden nicht überprüft. Öffne den Link, bevor du dich darauf verlässt. Im Chat der Aufgabe wird **Hat im Web gesucht** angezeigt.

So kann eine Übersicht für ein erstes Meeting, dem du zugesagt hast, schon bereitstehen, bevor ihr ein Wort gewechselt habt: Sie enthält Informationen dazu, was das Unternehmen macht, was das für dich bedeutet und, sofern bekannt, wer die andere Person ist. Ist nur der Vorname bekannt, behält die Suche nur dann Ergebnisse bei, wenn sie auf genau eine Person hindeuten. Wenn **Arbeitskontakte nachschlagen** deaktiviert ist (unter Einstellungen, Sicherheit), wird nichts nachgeschlagen oder gesucht.

Für ein wiederkehrendes Meeting wird nur dann eine Übersicht erstellt, wenn seit dem letzten Mal etwas passiert ist: eine Nachricht, Notizen oder ein Versprechen. Sie enthält die Neuigkeiten, nicht den Inhalt der letzten Übersicht. Sie erscheint erst, wenn der vorherige Termin vorbei ist. Pro Tag werden höchstens zwei wiederkehrende Meetings berücksichtigt.

Ein Meeting nur mit deinem Team erhält nur dann eine Übersicht, wenn frühere Notizen derselben Reihe (oder mit demselben Titel, wenn jemand an einem davon teilgenommen hat) einen offenen Punkt für dich enthalten: eine eigene offene Aufgabe, eine an dich gerichtete Frage, eine noch zu treffende Entscheidung oder ein Versprechen, das du gegeben hast. Offene Aufgaben anderer Kolleginnen und Kollegen reichen nicht aus. Die Übersicht sucht nicht nach Informationen über deine Kolleginnen und Kollegen. Wenn möglich, erscheint sie am Morgen des Meetings.

Wenn es nichts Nützliches zu berichten gibt, wird keine Aufgabe erstellt. Für private und abgesagte Meetings gibt es keine Übersicht. Wird ein Meeting verschoben, bleibt seine Aufgabe erhalten und zeigt die neue Uhrzeit. Eine verworfene Aufgabe erscheint nicht erneut. Die Aufgabe zu einem abgesagten Meeting wird automatisch geschlossen.

Wenn eine Aktualisierung den Inhalt einer Übersicht ändert, werden offene Übersichten für bevorstehende Meetings einmal neu erstellt. Titel, Quellen und Position in deiner Liste bleiben gleich. Eine von dir geänderte, zurückgestellte oder geschlossene Übersicht bleibt unverändert. Dasselbe gilt für eine Übersicht zu einem Meeting, das in den nächsten Minuten beginnt.

Die Meetingdetails zeigen die Aufgabe unter **Aufgabe** an. Tippe darauf, um zum Chat der Aufgabe zu gelangen.
