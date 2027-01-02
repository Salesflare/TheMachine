---
title: Kalender
area: calendar
summary: Die kommende Woche an einem Ort: Termine, fällige Aufgaben, zurückgestellte Aufgaben und Versprechen.
covers: tab:calendar
code: dashboard.html, dashboard/todos-trips.js, machine/meetings/meeting_notes.py, machine/briefings/writer.py, machine/meetings/calendar_clashes.py, machine/briefings/prep.py, machine/knowledge/trip_notes.py, machine/knowledge/event_notes.py, machine/meetings/bookings.py, machine/app/plan_todos.py, machine/app/plan_later.py, dashboard/todos-cal-edit.js, dashboard/calendar-conversations.js, machine/meetings/conversations.py
order: 1
translated: e84b8d21f2bf83d6
---
## Was angezeigt wird

Deine Tage ab heute, mit:

- Terminen aus den Kalendern, die du verbunden hast,
- Aufgaben, die an diesem Tag fällig sind, und zurückgestellten Aufgaben an dem Tag, an dem sie wieder anstehen,
- Rückfragen zu übergebener Arbeit,
- Versprechen mit einem Datum,
- [Reisen und Veranstaltungen](calendar.md#trips-and-events) aus deinen Buchungs- und Ticket-E-Mails.

Ein Termin in zwei Kalendern wird nur einmal angezeigt. Ein Kalender, den jemand mit dir geteilt hat, zeigt die Termine der Person abgeschwächt und mit ihrem Vornamen an. Daraus entstehen nie Aufgaben. Ganztägige und mehrtägige Termine werden an jedem betroffenen Tag als ganztägig angezeigt. Eine Reise steht in der Agenda an jedem ihrer Tage ganz oben. In der Wochen- und Monatsansicht wird sie als ein Balken über alle Reisetage hinweg angezeigt, zum Beispiel „Reise nach Lissabon“.

Ein gemeinsamer Plan ist ein Versprechen, gekennzeichnet mit „Mit“ und dem Namen der anderen Person. Ein Versprechen über einen Termin an diesem Tag mit derselben Person steht in der Zeile des Termins.

**Überfällig** steht ganz oben. Bei einem Termin mit einer offenen Aufgabe wird der Status angezeigt: **Vorbereitung bereit**, **Wird vorbereitet**, während The Machine daran arbeitet, oder **Aufgabe**. Eine Aufgabe, die erledigt zu sein scheint, weil du bereits geantwortet hast oder ihr Durchlauf sie als erledigt erkannt hat, wird nicht als **Fällig** angezeigt.

## Agenda, Woche oder Monat

- **Agenda** zeigt jeden Tag einzeln. Scrolle nach unten zu späteren Tagen und nach oben oder über **Frühere Tage anzeigen** zu früheren. Sie reicht bis eine Woche vor dem Verbinden deines Kalenders zurück. Oben steht, ab welchem Tag. Sobald dein [Verlauf](history.md) geladen ist, reicht sie etwa ein Jahr zurück. Dein Kalender wird 30 Tage im Voraus gelesen. Spätere Tage werden in jeder Ansicht erst geladen, wenn du sie öffnest. Kann ein Kalender dann nicht gelesen werden, wird sein Name mit **Erneut versuchen** angezeigt.
- **Woche** zeigt ein Raster von Montag bis Sonntag. Auf dem Handy werden drei Tage angezeigt.
- **Monat** zeigt den ganzen Monat. Auf einem Computer werden bis zu drei Einträge pro Tag angezeigt. Auf dem Handy sind es Punkte. Tippe auf einen Tag, um seine Einträge zu sehen.

Mit **Heute**, ‹ und › oben wechselst du zwischen Wochen oder Monaten. Die ausgewählte Ansicht wird auf diesem Gerät gespeichert.

Im Wochenraster stehen Termine zur selben Zeit nebeneinander, bleiben aber lesbar. Die übrigen werden als **+N** angezeigt. Damit öffnest du den Tag in der Agenda.

## Etwas öffnen

Klicke auf eine Zeile, um den Chat der Aufgabe, das Versprechen, die Reise oder Veranstaltung oder den Termin zu öffnen. Bei einem Termin, den du hier nicht ändern kannst, etwa dem Termin einer anderen Person oder einem Termin mit Gästen, werden die Details angezeigt: wann, wo und wer. Personen, die dein Graph kennt, sowie Organisationen und Projekte, zu denen der Termin gehört, sind mit ihren Seiten verlinkt. Wird eine eingeladene Person ohne Namen angezeigt, erscheint der Name, den dein Graph für sie kennt, andernfalls ihre Adresse.

Bei einem Termin mit einer Aufgabe öffnet die Zeile den Termin. Über die Bezeichnung (**Aufgabe**, **Vorbereitung bereit**) öffnest du die Aufgabe. Auf dem Handy öffnest du den Termin und tippst unter **Aufgabe** auf die Aufgabe.

**In Google Calendar öffnen** (oder **In Outlook öffnen**) im Menü **⋮** oben rechts öffnet den Termin dort. Das Ansehen ändert nichts.

Ein für einen Termin gebuchter Besprechungsraum wird unter „Wo“ angezeigt, niemals als Person oder in deinem Graph.

Ein Meeting-Link wird mit dem Namen des Dienstes angezeigt, zum Beispiel Zoom, Google Meet oder Teams, oder als **Videoanruf**. Öffne den Termin, um teilzunehmen.

Dateien, die an eine Google-Calendar-Einladung angehängt sind, werden unter **Dateien** angezeigt. Jede Datei ist mit ihrem Speicherort verlinkt. Deine Machine speichert nur den Titel und den Link, niemals die Datei.

## Reisen und Veranstaltungen

Wenn eine Flug-, Hotel-, Ferienwohnungs-, Zug-, Bus-, Fähr-, Mietwagen-, Taxi- oder Flughafenparkplatzbuchung in deinen E-Mails eingeht, fügt deine Machine sie einer Reise hinzu. Buchungen für eine Reise werden in einer Reise zusammengefasst, auch wenn sie aus verschiedenen Postfächern stammen: die Zugfahrt zum Flughafen, die Flüge, das Auto, die Unterkunft und die Rückfahrt. Buchungen werden zusammengeführt, wenn sich ihre Tage überschneiden oder die eine dort beginnt, wo die andere endet.

Die Reise wird als ein Balken über alle Reisetage angezeigt. Öffne ihn, um alle Buchungen in zeitlicher Reihenfolge mit Uhrzeit, Adresse, Buchungscode und Sitzplatz zu sehen.

Tickets für ein Konzert, ein Spiel, ein Festival oder eine Konferenz ergeben eine Veranstaltung pro Event mit Veranstaltungsort, Buchungscode, Sitzplatz und Anzahl der Tickets. Eine zweite Bestellung für dieselbe Veranstaltung wird derselben Veranstaltung hinzugefügt. Wird eine Veranstaltung über dein geschäftliches Postfach gebucht, ist sie geschäftlich, andernfalls privat. Tickets für etwas, das während einer Reise stattfindet, werden stattdessen der Reise hinzugefügt.

Bei einer bevorstehenden Reise zeigt deine Machine an, was noch fehlt, zum Beispiel **Für 2 Nächte keine Unterkunft gebucht**, oder dass nichts für die Fahrt vom Flughafen zum Hotel gebucht ist. Diese Zeilen werden abgeschwächt und mit **Keine Buchung** gekennzeichnet. Wenn es für eine Reise gar keine Unterkunft gibt, steht auf ihrer Seite nur **Keine Unterkunft in deinen E-Mails gefunden**. Vielleicht übernachtest du ja bei Freunden.

- In jeder Zeile steht, von wem die Buchung stammt, zum Beispiel **Von Example Tickets**. Über die Zeile öffnest du die entsprechende E-Mail.
- Wenn aus der E-Mail eine Aufgabe entstanden ist, zum Beispiel die Tickets zu bezahlen, wird sie über **Aufgabe öffnen** angezeigt.
- Eine geänderte Buchung aktualisiert ihre Zeile. Eine stornierte Buchung wird entfernt. Wenn alle Buchungen storniert sind, wird auch die Reise oder Veranstaltung entfernt.
- Buchungen für andere Personen, zum Beispiel ein an dich weitergeleiteter Flug einer Kollegin oder eines Kollegen, werden nicht zu deinen Reisen hinzugefügt.

### Deine nächste Reise über deinen Aufgaben

Das wird noch getestet und ist ausgeschaltet. Auf einer Machine, die du selbst betreibst, schaltet `trip_line` in `config.json` die Funktion ein.

Ab einer Woche vor Reisebeginn bis zum Ende der Reise wird eine Zeile über deinen Aufgaben angezeigt. Darin stehen die Reisedaten und anschließend der Flug, Zug, Bus oder die Fähre von morgen oder heute mit Uhrzeit und Sitzplatz. Wenn sich eine Uhrzeit durch eine E-Mail ändert, zeigt die Zeile zwei Tage lang die neue und die alte Uhrzeit.

Wenn du für manche Nächte eine Unterkunft hast und für andere nicht, erscheint die Zeile bereits zwei Wochen vorher und nennt die Anzahl, zum Beispiel **1 Nacht ohne Unterkunft**. Der Balken im Kalender zeigt diese Anzahl ebenfalls.

Wenn diese Zeile aktiviert ist, werden auf der Seite einer Reise auch stornierte Buchungen angezeigt:

- Eine stornierte Buchung bleibt auf der Seite, abgeschwächt und mit **Storniert: …**, während die restliche Reise weiterläuft.
- Eine für eine Buchung zugesagte [Rückerstattung](promises.md#refunds) erscheint in der Zeile der Buchung: mit dem erwarteten Zeitpunkt, als überfällig oder als eingegangen. Für eine überfällige Rückerstattung gibt es eine Aufgabe, in der die Reise genannt wird. Über **Aufgabe öffnen** öffnest du sie.

Tippe auf die Zeile, um die Reise zu öffnen. **×** blendet sie für diese Reise auf all deinen Geräten aus. Daraus entsteht keine Aufgabe und es wird nie eine Benachrichtigung gesendet.

### So werden Buchungen gelesen

Die meisten Bestätigungen enthalten ihre Details in einem Format, das deine Machine ohne KI auslesen kann. Bei einer Buchung, die das nicht tut, zum Beispiel einer weitergeleiteten E-Mail oder einer kleinen Buchungsseite, liest dein [Modell](model.md) die E-Mail im Hintergrund, einige auf einmal. Wenn du dich deinem Nutzungslimit näherst, wartet es. Buchungs-E-Mails aus dem Jahr des [Verlaufs](history.md), das deine Machine speichert, werden im Hintergrund gelesen, sobald der Verlauf geladen ist.

## Meetingnotizen und Transkript

Die Details eines Termins bestehen aus zwei Teilen. **Notizen** enthalten die Zusammenfassung: Entscheidungen und Aufgaben. Das **Transkript** gibt Wort für Wort wieder, was gesagt wurde. Es ist zunächst eingeklappt und zeigt an, wie lange es ist. Über **Anzeigen** öffnest du es.

Wenn die Inhalte nicht geladen werden, versucht es die App etwa eine halbe Minute lang selbst erneut. Danach kannst du auf **Erneut versuchen** tippen.

Für beide gibt es jeweils **Notizen hinzufügen** oder **Transkript hinzufügen**, **Datei hochladen** für eine Markdown- oder Textdatei sowie **Bearbeiten** und **Entfernen**. Zum Entfernen zweimal tippen. Die Inhalte bleiben jeweils getrennt. Bei einem Termin, den du ändern kannst, öffnet **Notizen** unter dem Formular die Notizen.

Wenn [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md), [Fireflies](fireflies.md) oder [Notion](notion.md) verbunden ist, werden die zugehörigen Notizen unter „Notizen“ und das Transkript unter „Transkript“ angezeigt. Sie sind mit **Von Zoom**, **Von Google Meet**, **Aus Teams**, **Von Granola**, **Von Fireflies** oder **Aus Notion** gekennzeichnet. Sie ersetzen niemals deine eigenen Inhalte. Sind beide vorhanden, werden beide angezeigt.

Notizen können auch im Kalendereintrag des Termins selbst stehen, nachdem der Termin begonnen hat, oder per E-Mail von Zoom oder Gemini eingehen. Nach dem Termin erstellt The Machine daraus nur Aufgaben für eindeutige nächste Schritte. Wenn dieselben Notizen auf zwei Wegen eingehen, entsteht nur eine Aufgabe, mit dem Termin als Quelle: „Quelle: Notizen aus“ dem Termin.

Versprechen, die dir in einem Termin gegeben werden, zählen auch dann, wenn eine Kollegin oder ein Kollege die Notizen weiterleitet. Zwei Dinge werden zuerst überprüft: wenn jemand, mit dem du noch nie zu tun hattest, behauptet, du hättest unbezahlter Arbeit, einem niedrigeren Preis oder einer Zahlung zugestimmt, und wenn jemand darum bittet, etwas an eine Adresse zu senden, die du noch nie verwendet hast.

Wenn Notizen oder ein Transkript eines Termins eingehen, verfasst The Machine selbstständig eigene Notizen, gekennzeichnet mit **The Machine mit Kontext**. Sie werden neben deinen Notizen und denen der App angezeigt und ersetzen diese niemals.

Sie enthalten eine kurze Zusammenfassung, Entscheidungen und Aufgaben mit den jeweils zuständigen Personen in der Sprache des Termins. Je nach Art des Termins kommen ein oder zwei passende Abschnitte dazu, etwa Einwände bei einem Verkaufsgespräch. Damit Namen und Rollen stimmen, liest The Machine das Transkript, oder, falls keines vorliegt, die Notizen der App, außerdem die eingeladenen Personen, wie dein Graph sie kennt, frühere Termine mit ihnen und offene Versprechen.

Namen, die im Transkript falsch verstanden wurden, werden so geschrieben, wie dein Graph sie kennt. Wenn sich The Machine nicht sicher ist, steht das dabei: „Dentrion (wahrscheinlich Deltrian)“. Namenlose Sprecher bekommen nur dann einen Namen, wenn klar ist, wer sie sind. Ein Beruf oder eine Organisation, der oder die im Termin erwähnt wird, erscheint unter **Personen** und wird von deinem Graph übernommen.

Unter **Mit dem Deck abgeglichen** stehen Zahlen, Namen oder Fakten aus dem Termin, denen eine geteilte Datei widerspricht. Dafür werden Dateien geprüft, die rund um den Termin an Gäste gemailt wurden, sowie passende eigene Dokumente aus [Docs](docs.md), [Notion](notion.md) oder [Obsidian](obsidian.md). Die geprüften Dateien werden genannt.

Die Prüfung wird einmal pro Termin mit deinem günstigeren Hintergrundmodell und innerhalb deiner Nutzungslimits ausgeführt. Währenddessen steht beim Termin **Notizen werden geschrieben…**. Wenn es nicht geklappt hat, kannst du es über **Erneut versuchen** noch einmal probieren.

The Machine kann die Notizen auch hinzufügen. Bitte sie in einer Aufgabe darum, zum Beispiel: „Füge dieses Transkript dem heutigen Termin zur Vorstandssitzung hinzu.“ Ein Transkript kommt unter „Transkript“, eine Zusammenfassung unter „Notizen“. Bei einem Termin mit Notizen wird im Kalender **Notizen** oder **Transkript** angezeigt.

The Machine liest beides, um die Nachfassnachrichten zum Termin zu finden. Sie sind wie der Termin geschäftlich oder privat und werden nur dann deinem Team zugeordnet, wenn der Termin ebenfalls dem Team zugeordnet ist.

Die Details eines Termins werden überall angezeigt, wo du ihn öffnest: in einer Zeitleiste, über die Nachrichtensuche oder als Quelle einer Aufgabe. Über **Ursprüngliche Einladung** im Menü **⋮** oben rechts siehst du die Einladung so, wie sie eingegangen ist. Auf dem Handy wird sie auf einem eigenen Bildschirm geöffnet. Über **Zurück** oben links oder die Zurück-Funktion deines Handys kehrst du zur vorherigen Ansicht zurück.

### Unterhaltungen außerhalb eines Meetings

Eine Aufzeichnung von deiner Uhr, deinem Handy oder deinem Computer, die keinem Meeting zugeordnet wurde, erscheint am Tag und zur Uhrzeit ihres Beginns als dünne, abgeschwächte Zeile mit ihrem Titel. Sie nimmt nie Platz von einem Termin weg, macht dich nicht beschäftigt und wird nicht zur Tagesanzahl gezählt. In der Monatsansicht erscheint sie nicht im Raster. Nur du siehst diese Aufzeichnungen, auch wenn du einen Kalender teilst.

Bei mehr als drei an einem Tag erscheint eine Zeile, zum Beispiel **12 Unterhaltungen**. Tippe darauf, um sie einzeln zu sehen.

Tippe auf eine Aufzeichnung, um ihre Notizen zu öffnen. Das **Transkript** ist darunter eingeklappt. **Löschen** im Menü **⋮** entfernt die Notizen und das Transkript zusammen mit allem, was daraus zitiert. Du musst das einmal bestätigen. Über die Suche gefundene Aufzeichnungen lassen sich genauso öffnen.

## Termin hinzufügen oder ändern

Deinen eigenen Google-Kalender kannst du hier nur ändern, wenn die Anmeldung Schreibzugriff hat. Die Kalender, die The Machine einrichtet, sind schreibgeschützt. Termine änderst du dann direkt in Google Calendar. [Welche Anmeldung Schreibzugriff hat](google-calendar.md#what-it-can-do). Outlook und andere Kalender werden nur angezeigt.

Mit einer Anmeldung mit Schreibzugriff fügst du über **Neuer Termin** einen Termin hinzu. Auf dem Handy findest du die Option unter **+** in der oberen Leiste. Wähle den Kalender, einen Titel und die Uhrzeit aus. Klicke auf einen Termin ohne Gäste in diesem Kalender, um ihn zu ändern oder über **Löschen** zu löschen. Tippe zum Löschen zweimal.

Unter „Wo“ werden während der Eingabe Orte vorgeschlagen: zuerst Orte, die du schon verwendet hast, und deine Organisationen, danach Adressen von [OpenStreetMap](https://www.openstreetmap.org), einer kostenlosen Karte. Zur Suche werden nur die Wörter gesendet, die du eingibst. Wähle einen Vorschlag aus oder behalte deinen eigenen Text.

Mit einer selbst betriebenen Machine kannst du auch deine eigene Photon-Adresssuche auswählen oder sie ausschalten: `place_search` in `config.json`.

**Einladen** fügt Personen aus deinem Graph oder beliebige E-Mail-Adressen hinzu. Die Einladung gilt nur für deinen eigenen Kalender. Über der Schaltfläche siehst du, wer eingeladen wird. Auf der Schaltfläche steht, wer oder wie viele eingeladen werden, zum Beispiel **Hinzufügen und Kim einladen** oder **Hinzufügen und 2 einladen**. Google verschickt die Einladungen erst, wenn du darauf tippst. Ohne Gäste wird niemand eingeladen und niemand erhält eine Aktualisierung.

Eine Aufgabe kann ebenfalls eine Änderung vorschlagen, zum Beispiel das Hinzufügen einer Abholung. Es wird genau angezeigt, was sich ändert. Erst mit **Hinzufügen**, **Speichern** oder **Löschen** wird die Änderung übernommen. In deinem eigenen Google-Kalender kannst du außerdem über eine Aufgabe [Personen einladen](google-calendar.md#invite-people-from-a-to-do).

**Bearbeiten** ändert zuerst den Titel, den Tag, die Uhrzeit, den Ort oder die Notizen. Bei einem neuen Termin wählst du außerdem den Kalender aus. Übernommen wird, was beim Tippen auf dem Bildschirm steht. Ohne Endzeit dauert ein Termin eine Stunde. Schließt du ihn, ohne ihn hinzuzufügen, steht in der Aufgabe **Bearbeitet, nicht hinzugefügt**. Öffne sie erneut, dann sind deine Änderungen noch da.

Mit **Einladen** im selben Formular fügst du Personen hinzu, wie auf der Kalenderseite: bei einem neuen Termin und bei einem Termin, den du organisierst und der noch keine Gäste hat. Tippe auf ×, um jemanden zu entfernen. Ein Kalender, der keine Einladungen verschicken kann, weist darauf hin und lässt die Personen weg.

Bei einem privaten Termin werden bis zu zwei Personen vorgeschlagen, die du oft mitnimmst, zum Beispiel **Kim einladen**: dein Partner oder deine Partnerin, wenn du deiner Machine gesagt hast, wer das ist, und die Person, die du im letzten Jahr am häufigsten eingeladen hast. Es wird nichts verschickt, bevor du auf **Hinzufügen und Kim einladen** tippst.

Noch keine Termine? Wenn du keinen Kalender verbunden hast, öffnet **Kalender verbinden** die Verbindungen. Verbinde [Google Kalender](google-calendar.md), [Outlook Calendar](microsoft.md) oder [einen anderen Kalender](other-calendars.md).

## Schultage

Wenn in einer E-Mail von einer Schule, Kita, einem Verein oder einem Ferienlager steht, dass schulfrei ist, früher Schluss ist oder dein Kind einen Ausflug, ein Spiel oder einen Auftritt hat, kann deine Machine den Tag eintragen. Sie liest auch solche E-Mails, die dir dein Partner oder deine Partnerin weiterleitet. Der Tag steht hier in deinem Kalender, zum Beispiel als „Schule geschlossen“ oder „Ausflug zur Willow Farm“. In deiner Morgenübersicht stehen die Termine für heute und morgen.

Eine Aufgabe wird erstellt, wenn ein schulfreier Tag auf einen deiner Arbeitstage fällt oder an dem Tag etwas ansteht: dein Kind früher abholen, etwas mitbringen, unterschreiben oder bezahlen. Sie wird zwei Wochen vorher erstellt, nie zweimal und nicht, wenn aus dieser E-Mail bereits eine andere Aufgabe entstanden ist.

Derselbe Tag in mehreren E-Mails wird nur einmal angezeigt. Wenn eine spätere E-Mail den Tag verschiebt oder absagt, wird dein Kalender entsprechend aktualisiert. Eine Aufgabe, um die du dich nicht gekümmert hast, wird automatisch geschlossen. Wenn deine Machine weiß, in welche Klasse dein Kind geht, weil du es ihr gesagt hast, lässt sie die anderen Klassen weg. Wenn nicht, nennt der Tag die Klasse aus der E-Mail. Sie rät nie, um welches Kind es geht.

Klicke auf einen Tag, um die dazugehörige E-Mail zu lesen. Der Eintrag ist immer **Privat** und wird nie mit deinem Team geteilt. Diese Tage werden nie automatisch zu deinem Google- oder Outlook-Kalender hinzugefügt.

Das wird noch getestet und ist ausgeschaltet. Auf einer Machine, die du selbst betreibst, schaltet `school_days` in `config.json` die Funktion ein. Pro Tag werden höchstens fünf E-Mails von dem [Modell](model.md) gelesen, das du für deine Arbeit verwendest, oder bei Enthaltene KI von dessen größerem Modell. Das geht so lange, bis 80 % des Monatskontingents verbraucht sind. Auf einem kleinen Modell läuft die Funktion nicht.

## Pläne aus deinen Chats

Das wird noch getestet und ist ausgeschaltet. Auf einer Machine, die du selbst betreibst, schaltet `chat_plans` in `config.json` die Funktion ein.

Wenn du dich mit jemandem in einem Chat auf etwas an einem bestimmten Tag einigst, zum Beispiel „Samstag um 14 Uhr bei uns“ und „Ja!“, kann deine Machine eine Aufgabe erstellen, die den Termin für deinen Google-Kalender vorschlägt. Neben der Nachricht, aus der sie stammt, steht der Tag ausgeschrieben, zum Beispiel „Dienstag, 12. Januar“. **Zum Kalender hinzufügen** fügt den Termin hinzu. Erst wenn du darauf tippst, wird etwas hinzugefügt. Eingeladen wird niemand, außer du fügst die Person unter **Einladen** hinzu.

Dafür muss eine Person im Chat fragen und die andere zusagen. Eine der beiden Personen musst du sein. Ein Vielleicht, ein Scherz oder eine Verabredung zwischen anderen in einer Gruppe führt zu nichts. Zwei Verabredungen in einem Chat ergeben zwei Aufgaben. Jede Verabredung wird nur einmal angezeigt und gar nicht, wenn sie bereits in einem Kalender steht. Wird die Verabredung abgesagt, verschoben oder von dir selbst hinzugefügt, wird ihre Aufgabe geschlossen. Einen Termin, den du bereits hinzugefügt hast, lässt du im Kalender stehen und änderst ihn dort.

Wenn eine spätere Nachricht die Uhrzeit oder den Ort nennt oder ändert, wird die offene Aufgabe entsprechend aktualisiert. Dazu kommt eine Zeile, aus der hervorgeht, worauf die Änderung beruht, zum Beispiel „Sam: 13 Uhr würde passen“. Wurde es nur vorgeschlagen und hast du noch nicht geantwortet, steht in der Zeile, dass es vorgeschlagen wurde. Bei einer Absage wird die Änderung rückgängig gemacht.

Wenn du den Termin selbst bearbeitet hast, bleibt deine Version bestehen. Über einen Button kannst du die vorgeschlagene Version übernehmen, zum Beispiel **Auf 13:00 ändern**. Wenn du den Termin bereits hinzugefügt hast, bietet eine neue Aufgabe an, denselben Termin zu ändern.

Manche Formulierungen können zwei Tage bedeuten: „in 8 Tagen“ meint auf Deutsch, Französisch und Niederländisch eine Woche ab heute. Dann fragt die Aufgabe, auf welchen Tag ihr euch geeinigt habt. Wähle einen Tag aus, um **Zum Kalender hinzufügen** zu sehen.

Wenn niemand gesagt hat, wie lange es dauert, wird eine Stunde angesetzt. Ohne Uhrzeit gilt der Termin für den ganzen Tag. Eine offene Wahl, bei der sich niemand festgelegt hat, etwa „Park oder Schwimmbad?“, wird nicht ausgefüllt. Während GPT-6.2 Sol deine Nachrichten liest, zeigt die Aufgabe die Frage als noch offen an. Ein Emoji auf eine Nachricht kann Zustimmung bedeuten, entscheidet aber nie zwischen zwei Möglichkeiten.

Die Funktion läuft, während GPT-6.2 Sol deine Nachrichten liest, oder mit [Enthaltene KI](model.md), also mit den [Modellen](model.md), die in unseren Tests gut genug abgeschnitten haben. Bei Enthaltene KI wird ein Chat, in dem es möglicherweise um eine Verabredung geht, ein weiteres Mal gelesen. Das zählt zu deinem Monatskontingent und endet, sobald 80 % davon verbraucht sind.

## Überschneidungen mit deinem anderen Kalender

Wenn sich ein geschäftlicher Termin mit etwas in deinem persönlichen Kalender überschneidet oder umgekehrt, erstellt The Machine eine Aufgabe zum neueren der beiden Termine. Sie kann eine kurze Nachricht entwerfen, um den Termin zu verschieben, oder vorschlagen, ihn abzusagen. Nichts wird gesendet, bevor du es bestätigst.

Überschneidet sich ein Termin mit mehreren anderen, gibt es nur eine Aufgabe für diesen Termin. Solange sie offen ist, werden weitere Überschneidungen hinzugefügt. Sobald sie erledigt oder verworfen ist, wird sie nur durch einen später erstellten oder geänderten Termin erneut angelegt.

Ganztägige, freie und vorläufige Termine zählen nie. Jede Überschneidung erscheint nur einmal, sofern sie nicht erst verschwindet und später wieder auftritt.

Auch Googles Arbeitsort, Fokuszeit und Abwesenheit zählen nicht. Ebenso wenig zählt ein eigener Block mit anderen Meetings, etwa ein Bürotag: Nur die Meetings darin können sich überschneiden. Ein Block ohne weitere Personen und ohne Meetings, etwa ein Flug, überschneidet sich dagegen mit einem Termin, an dem andere Personen teilnehmen.

Eine Aufgabe im Bereich Arbeit weist nur auf den Konflikt hin. Dein Team sieht den privaten Termin also nie. Nur du siehst, womit er sich überschneidet: die ersten beiden Termine und die Anzahl weiterer Termine. Eine Aufgabe, mit der du nichts gemacht hast, wird automatisch geschlossen, wenn du einen der beiden Termine verschiebst, absagst oder ablehnst, wenn die Überschneidung in einer anderen Aufgabe steht oder wenn sich herausstellt, dass es gar keine Überschneidung gab.

## Bereit für deine Termine

Vor einem Termin mit Personen von außerhalb deines Unternehmens erstellt The Machine eine Aufgabe: **Vorbereiten auf** den Termin. Sie enthält eine kurze Übersicht:

- **Wer:** Wer die Personen sind, basierend auf deinem Graph, sowie Informationen zu ihrem Hintergrund, sofern diese bekannt sind.
- **Organisation:** Was ihr Unternehmen macht, für wen und zu welchem Preis, wenn das für den Termin wichtig ist.
- **Bisher:** Was ihr besprochen, gefragt und angeboten habt und wo die Dinge stehen. Diese Nachrichten werden nach dem Termin als Quellen der Aufgabe angezeigt.
- **Früher vereinbart:**, **Seitdem geändert:** und **Noch offen:** Was aus früheren Terminen mit denselben Personen hervorgegangen ist. Jede Zeile verweist auf den Termin oder die Nachricht, aus der sie stammt.
- **Offene Versprechen:** Was du oder die anderen noch schulden, basierend auf den Versprechen auf deiner Machine.
- **Offene Fragen:** Was noch unbeantwortet ist.
- **Entscheiden oder mitbringen:** Was zu klären oder mitzubringen ist und was den anderen wahrscheinlich wichtig ist.

Wenn später neue Nachrichten zum Termin eingehen, werden ihre Inhalte oben unter **Seitdem geändert:** angezeigt. Der Rest der Übersicht bleibt bestehen.

Die Übersicht erscheint am Morgen eines Werktags: am Tag des Termins, wenn er nachmittags stattfindet, andernfalls am vorherigen Werktag. Sie ist zum Lesen da. Wenn du sie gelesen hast, markiere sie als **Erledigt**. Ein Versprechen oder eine Frage, um die du dich kümmern musst, bekommt eine eigene Aufgabe.

Frag im Chat des Termins danach oder ergänze dein Wissen. The Machine antwortet oder arbeitet deine Notiz in die Übersicht ein, zum Beispiel unter **Entscheiden oder mitbringen**, und lernt daraus. Aus einer Übersicht wird nichts gesendet.

Frühere Termine zählen, wenn an beiden mindestens eine Person von außerhalb teilnimmt, unabhängig davon, wie der Termin hieß und welche Adresse verwendet wurde. The Machine liest die Notizen, die deine Machine gespeichert hat: deine eigenen, die deiner Meeting-App oder die Notizen aus einer E-Mail. Wenn keine davon vorliegen, liest sie das Transkript oder die Notizen im Kalendereintrag. Neuere Notizen zählen stärker. Was später geklärt wurde, wird nicht mehr als offen angezeigt.

Auch Notizen und Nachrichten aus dem [Verlauf](history.md) zählen. So berücksichtigt eine Übersicht auch Termine aus der Zeit, bevor du angefangen hast.

Eine geschäftliche Übersicht liest keine privaten Notizen und nichts von der Machine einer anderen Person. Vielleicht liest du sie auf einem geteilten Bildschirm. Deshalb werden auch E-Mails in deinem geschäftlichen Postfach nicht berücksichtigt, aus denen nur private Aufgaben entstanden sind, etwa eine Frage zu Fotos für eine Party. Der Inhalt bleibt bei dir: Eine Übergabe nimmt ihn nicht mit und er kann nicht zur Überprüfung weitergegeben werden. Ohne Notizen erscheinen diese Zeilen nicht.

Die Übersicht verwendet, was bereits auf deiner Machine ist. Bei einem ersten Termin mit jemandem aus einem Unternehmen wird außerdem die Startseite der Unternehmenswebsite gelesen.

Außerdem sucht sie kurz im Web nach dem Namen und dem Unternehmen der Person. Dafür verwendet sie deine eigene ChatGPT- oder Claude-Anmeldung. Das verbraucht einen kleinen Teil deines jeweiligen Abos. Wenn du in OpenClaw einen Suchanbieter eingerichtet hast, verwendet sie diesen. Mit Enthaltene KI, einem OpenAI-API-Schlüssel oder einem anderen Modell und ohne Suchanbieter wird nichts gesucht. Um nur die Suche über die Anmeldung auszuschalten, setze `meeting_prep_signin_search` in `config.json` auf `false`.

Bei der Suche werden nur der öffentliche Name, der Firmenname und die Website übermittelt, niemals deine Nachrichten. Die Suchergebnisse enthalten einen Link und werden 30 Tage lang wiederverwendet. Bei ChatGPT nennt das Modell den Link, aber die Angaben werden nicht überprüft. Öffne den Link, bevor du dich darauf verlässt. Im Chat der Aufgabe steht **Hat im Web gesucht**.

So kann es für einen ersten Termin, dem du zugesagt hast, schon eine Übersicht geben, bevor ihr miteinander gesprochen habt: was das Unternehmen macht, was das für dich bedeutet und, sofern bekannt, wer die Personen sind. Ist nur ein Vorname bekannt, übernimmt The Machine Suchergebnisse nur, wenn sie eindeutig auf eine Person verweisen. Wenn **Arbeitskontakte nachschlagen** ausgeschaltet ist (unter Einstellungen > Sicherheit), wird nichts nachgeschlagen oder gesucht.

Für einen wiederkehrenden Termin wird nur dann eine Übersicht erstellt, wenn es seit dem letzten Termin etwas Neues gibt: eine Nachricht, Notizen oder ein Versprechen. Sie nennt nur die Neuigkeiten, nicht den Inhalt der letzten Übersicht. Sie erscheint, sobald der vorherige Termin vorbei ist, und höchstens für zwei wiederkehrende Termine pro Tag.

Für einen Termin nur mit deinem eigenen Team gibt es nur dann eine Übersicht, wenn frühere Notizen aus derselben Terminreihe oder mit demselben Titel, an der eine der Personen teilnahm, noch etwas für dich offenlassen: einen eigenen offenen Schritt, eine Frage an dich, eine noch zu treffende Entscheidung oder ein Versprechen von dir. Offene Schritte, für die nur Kolleginnen oder Kollegen zuständig sind, reichen nicht aus. The Machine sucht nicht nach Informationen über deine Kolleginnen und Kollegen. Die Übersicht erscheint nach Möglichkeit am Morgen des Termins.

Wenn es nichts Nützliches zu sagen gibt, wird keine Aufgabe erstellt. Für private und abgelehnte Meetings gibt es keine Aufgabe. Wird ein Meeting verschoben, bleibt die Aufgabe bestehen und zeigt die neue Uhrzeit an. Eine verworfene Aufgabe wird nicht erneut erstellt. Wenn du ein Meeting ablehnst oder es abgesagt wird, wird die Aufgabe automatisch geschlossen.

Wenn eine Aktualisierung den Inhalt einer Übersicht ändert, werden offene Übersichten für bevorstehende Termine einmal in der neuen Form erstellt. Titel, Quellen und Position in deiner Liste bleiben gleich. Eine von dir geänderte, zurückgestellte oder geschlossene Übersicht bleibt unverändert. Das gilt auch für eine Übersicht zu einem Termin, der in wenigen Minuten beginnt.

Die Details des Termins zeigen die zugehörige Aufgabe unter **Aufgabe**. Du erreichst sie mit einem Tippen über den Chat.
