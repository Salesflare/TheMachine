---
title: Kalender
area: calendar
summary: Die kommende Woche an einem Ort: Termine, fällige und zurückgestellte Aufgaben sowie Versprechen.
covers: tab:calendar
code: dashboard.html, dashboard/todos-trips.js, machine/meetings/meeting_notes.py, machine/briefings/writer.py, machine/meetings/calendar_clashes.py, machine/briefings/prep.py, machine/knowledge/trip_notes.py, machine/knowledge/event_notes.py, machine/meetings/bookings.py
order: 1
translated: 7f64182a89928d0b
---
## Was angezeigt wird

Deine Tage ab heute mit:

- Terminen aus den Kalendern, die du verbunden hast,
- Aufgaben, die an diesem Tag fällig sind, und zurückgestellten Aufgaben an dem Tag, an dem sie wieder anstehen,
- Nachfassnachrichten zu Aufgaben, die du übergeben hast,
- Versprechen mit einem Datum,
- [Reisen und Veranstaltungen](calendar.md#trips-and-events) aus deinen Buchungs- und Ticket-E-Mails.

Ein Termin in zwei Kalendern wird nur einmal angezeigt. Ein Kalender, den jemand mit dir geteilt hat, zeigt die Termine der Person ausgegraut und mit ihrem Vornamen an. Daraus entstehen nie Aufgaben. Ganztägige und mehrtägige Termine werden an jedem betreffenden Tag als ganztägig angezeigt. Eine Reise wird in der Agenda an jedem ihrer Tage zuerst angezeigt. In der Wochen- und Monatsansicht erscheint sie als durchgehender Balken über die Reisetage, zum Beispiel „Reise nach Lissabon“.

Ein gemeinsamer Plan zählt als ein Versprechen. Er ist mit „Mit“ und dem Namen der anderen Person gekennzeichnet. Ein Versprechen zu einem Termin an diesem Tag mit derselben Person steht in der Zeile des Termins.

**Überfällig** steht ganz oben. Bei einem Termin mit einer offenen Aufgabe wird **Vorbereitung bereit**, **Wird vorbereitet**, während The Machine daran arbeitet, oder **Aufgabe** angezeigt. Eine Aufgabe, die erledigt zu sein scheint, weil du schon geantwortet hast oder sie bei der Bearbeitung als erledigt erkannt wurde, wird nicht als **Fällig** angezeigt.

## Agenda, Woche oder Monat

- **Agenda** zeigt jeden Tag einzeln. Scrolle nach unten zu späteren Tagen oder nach oben beziehungsweise tippe auf **Frühere Tage anzeigen**, um frühere Tage zu sehen. Die Ansicht reicht bis eine Woche vor dem Verbinden deines Kalenders zurück. Oben steht, ab welchem Tag sie beginnt. Sobald der [Verlauf](history.md) geladen ist, reicht sie etwa ein Jahr zurück.
- **Woche** zeigt eine Übersicht von Montag bis Sonntag. Auf dem Handy werden drei Tage angezeigt.
- **Monat** zeigt den ganzen Monat. Auf einem Computer werden bis zu drei Einträge pro Tag angezeigt. Auf dem Handy siehst du Punkte. Tippe auf einen Tag, um die Einträge dafür zu sehen.

Mit **Heute**, ‹ und › oben wechselst du zwischen Wochen oder Monaten. Deine Auswahl wird auf diesem Gerät gespeichert.

In der Wochenübersicht stehen Termine zur selben Uhrzeit nebeneinander, solange sie lesbar bleiben. Die übrigen werden als **+N** angezeigt. Tippe darauf, um den Tag in der Agenda zu öffnen.

## Etwas öffnen

Klicke auf eine Zeile, um den Chat zur Aufgabe, das Versprechen, die Reise oder Veranstaltung beziehungsweise den Termin zu öffnen. Bei einem Termin, den du hier nicht ändern kannst, etwa dem Termin einer anderen Person oder einem mit Gästen, werden die Details angezeigt: wann, wo und wer. Personen, die dein Graph kennt, sowie die Organisationen und Projekte des Termins verlinken auf ihre jeweilige Seite. Wird eine eingeladene Person ohne Namen angezeigt, erscheint der Name, den dein Graph für sie kennt, oder andernfalls ihre Adresse.

Bei einem Termin mit einer Aufgabe öffnet die Zeile den Termin. Das Label (**Aufgabe**, **Vorbereitung bereit**) öffnet die Aufgabe. Auf dem Handy kannst du den Termin öffnen und unter **Aufgabe** auf die Aufgabe tippen.

Mit **In Google Calendar öffnen** (oder **In Outlook öffnen**) im Menü **⋮** oben rechts öffnest du den Termin dort. Beim Ansehen wird nichts geändert.

Ein für einen Termin gebuchter Besprechungsraum wird unter „Wo“ angezeigt, aber nie als Person oder in deinem Graph.

Ein Meeting-Link wird mit dem jeweiligen Dienst angezeigt, zum Beispiel Zoom, Google Meet oder Teams, oder als **Videoanruf**. Öffne den Termin, um teilzunehmen.

Dateien, die an eine Google Calendar-Einladung angehängt sind, werden unter **Dateien** angezeigt. Jede verlinkt zum Speicherort. Deine Machine speichert nur den Titel und den Link, nie die Datei.

## Reisen und Veranstaltungen

Wenn die Buchung eines Flugs, Hotels, Ferienhauses, Zuges, Busses, einer Fähre, eines Mietwagens, Taxis oder Flughafenparkplatzes in deinen E-Mails eingeht, fügt deine Machine sie einer Reise hinzu. Buchungen für dieselbe Reise werden zu einer Reise zusammengefasst, auch wenn sie aus verschiedenen Postfächern kommen: der Zug zum Flughafen, die Flüge, das Auto, die Unterkunft und die Rückfahrt. Buchungen werden zusammengefasst, wenn sich ihre Tage überschneiden oder eine direkt an die andere anschließt.

Die Reise wird als durchgehender Balken über die Reisetage angezeigt. Öffne sie, um alle Buchungen in zeitlicher Reihenfolge mit Uhrzeiten, Adresse, Buchungscode und Sitzplatz zu sehen.

Tickets für ein Konzert, Spiel, Festival oder eine Konferenz ergeben jeweils eine Veranstaltung mit Veranstaltungsort, Buchungscode, Sitzplatz und Ticketanzahl. Eine zweite Bestellung für dieselbe Veranstaltung wird derselben Veranstaltung hinzugefügt. Eine Veranstaltung, die über dein geschäftliches Postfach gebucht wurde, ist „Work“, andernfalls „Personal“. Tickets für etwas, das während einer Reise stattfindet, werden stattdessen der Reise hinzugefügt.

Wenn eine Reise noch bevorsteht, zeigt deine Machine an, was noch fehlt, zum Beispiel **Für 2 Nächte keine Unterkunft gebucht** oder dass nichts für die Fahrt vom Flughafen zum Hotel gebucht wurde. Diese Zeilen sind ausgegraut und mit **Keine Buchung** markiert. Bei einer Reise ohne Unterkunft wird nur auf der Reiseseite **Keine Unterkunft in deinen E-Mails gefunden** angezeigt, da du vielleicht bei Freunden übernachtest.

- In jeder Zeile steht, von wem die Buchung stammt, zum Beispiel **Von Example Tickets**. Klicke darauf, um die E-Mail zu öffnen.
- Wenn aus der E-Mail eine Aufgabe entstanden ist, etwa die Tickets zu bezahlen, wird sie über **Aufgabe öffnen** angezeigt.
- Wird eine Buchung geändert, wird ihre Zeile aktualisiert. Wird sie storniert, verschwindet sie. Wenn alle Buchungen storniert sind, verschwindet auch die Reise oder Veranstaltung.
- Bei einer verspäteten Rückerstattung wird eine eigene Aufgabe erstellt. Wenn darin der Buchungscode einer Buchung der Reise genannt wird, erscheint **Aufgabe öffnen** in der entsprechenden Zeile.
- Buchungen für jemand anderen, etwa der an dich weitergeleitete Flug eines Kollegen, werden nicht zu deinen Reisen hinzugefügt.

### Deine nächste Reise über deinen Aufgaben

Ab einer Woche vor Reisebeginn bis zum Ende der Reise wird eine Zeile über deinen Aufgaben angezeigt. Sie zeigt die Reisedaten und dann den Flug, Zug, Bus oder die Fähre von morgen beziehungsweise heute mit Uhrzeit und Sitzplatz. Wenn eine E-Mail eine Uhrzeit ändert, zeigt die Zeile zwei Tage lang die neue und die alte Uhrzeit.

Wenn du für manche Nächte eine Unterkunft hast und für andere nicht, erscheint die Zeile zwei Wochen im Voraus und zählt die Nächte, zum Beispiel **1 Nacht ohne Unterkunft**. Diese Anzahl wird auch im Balken des Kalenders angezeigt.

Tippe auf die Zeile, um die Reise zu öffnen. Mit **×** blendest du sie auf all deinen Geräten für diese Reise aus. Sie ist keine Aufgabe und löst nie eine Benachrichtigung aus. Auf einer selbst betriebenen Machine kannst du sie mit `trip_line` in `config.json` aktivieren.

### So werden Buchungen gelesen

Die meisten Bestätigungen enthalten ihre Details in einem Format, das deine Machine ohne KI lesen kann. Bei einer Bestätigung, bei der das nicht möglich ist, etwa einer weitergeleiteten E-Mail oder von einer kleinen Buchungsseite, liest dein [Modell](model.md) die E-Mail im Hintergrund, einige auf einmal. Wenn du dich deinem Nutzungslimit näherst, wartet es. Buchungs-E-Mails aus dem Jahr des [Verlaufs](history.md), das deine Machine speichert, werden im Hintergrund gelesen, sobald der Verlauf geladen ist.

## Meeting-Notizen und Transkript

Die Details eines Termins bestehen aus zwei Teilen. **Notizen** sind die Zusammenfassung mit Entscheidungen und Aufgaben. **Transkript** ist das wortgetreue Gesagte. Es ist zunächst eingeklappt und zeigt die Dauer an. Mit **Anzeigen** öffnest du es.

Wenn die Inhalte nicht geladen werden, versucht es die App etwa eine halbe Minute lang automatisch erneut. Danach kannst du auf **Erneut versuchen** tippen.

Für jeden Teil gibt es eigene Optionen: **Notizen hinzufügen** oder **Transkript hinzufügen**, **Datei hochladen** für eine Markdown- oder Textdatei, **Bearbeiten** und **Entfernen** (zweimal tippen). Die Inhalte bleiben jeweils getrennt. Bei einem Termin, den du ändern kannst, öffnet **Notizen** unter dem Formular die Notizen.

Wenn [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md), [Fireflies](fireflies.md) oder [Notion](notion.md) verbunden ist, erscheinen die Notizen unter „Notizen“ und das Transkript unter „Transkript“. Sie sind mit **Von Zoom**, **Von Google Meet**, **Aus Teams**, **Von Granola**, **Von Fireflies** oder **Aus Notion** gekennzeichnet. Sie ersetzen nie deine eigenen Inhalte. Wenn beide vorhanden sind, werden beide angezeigt.

Notizen können auch im Kalendereintrag des Termins selbst hinzugefügt werden, nachdem er begonnen hat, oder per E-Mail von Zoom oder Gemini kommen. Nach dem Termin erstellt The Machine daraus nur dann Aufgaben, wenn klare nächste Schritte genannt werden. Wenn dieselben Notizen auf zwei Wegen eingehen, wird nur eine Aufgabe erstellt. Als Quelle ist der Termin angegeben: „Quelle: Notizen aus“ dem Termin.

Versprechen, die dir in einem Termin gegeben werden, werden ebenfalls erfasst, auch in Notizen, die dir ein Teammitglied weiterleitet. Zwei Dinge werden zuerst überprüft: wenn jemand, mit dem du noch nie zu tun hattest, behauptet, du hättest kostenloser Arbeit, einem niedrigeren Preis oder einer Zahlung zugestimmt, und wenn du gebeten wirst, etwas an eine Adresse zu senden, die du noch nie verwendet hast.

Wenn die Notizen oder das Transkript eines Termins eingehen, verfasst The Machine selbstständig eigene Notizen, die mit **The Machine mit Kontext** gekennzeichnet sind. Sie werden neben deinen Notizen und denen der App angezeigt und ersetzen diese nie.

Sie enthalten eine kurze Zusammenfassung, Entscheidungen und Aufgaben mit den jeweils zuständigen Personen in der Sprache des Termins sowie ein oder zwei zusätzliche Abschnitte, die für diese Art von Termin wichtig sind, zum Beispiel Einwände bei einem Verkaufsgespräch. Damit Namen und Rollen stimmen, liest The Machine das Transkript oder andernfalls die Notizen der App, die eingeladenen Personen so, wie dein Graph sie kennt, frühere Termine mit ihnen und offene Versprechen.

Namen, die im Transkript falsch verstanden wurden, werden so geschrieben, wie dein Graph sie kennt. Wenn etwas unklar ist, wird das kenntlich gemacht: „Dentrion (wahrscheinlich Deltrian)“. Personen ohne Namen bekommen nur dann einen Namen, wenn klar ist, wer sie sind. Ein im Termin genannter Beruf oder eine Organisation wird unter **Personen** angezeigt und deinem Graph hinzugefügt.

Unter **Mit dem Deck abgeglichen** stehen Zahlen, Namen oder Fakten, die im Termin anders genannt wurden als in einer geteilten Datei. Dafür werden Dateien geprüft, die rund um den Termin mit den Gästen per E-Mail geteilt wurden, sowie passende eigene Dokumente aus [Docs](docs.md), [Notion](notion.md) oder [Obsidian](obsidian.md). Die geprüften Dateien werden genannt.

Die Prüfung findet einmal pro Termin mit deinem günstigeren Hintergrundmodell und innerhalb deiner Nutzungslimits statt. Währenddessen wird beim Termin **Notizen werden geschrieben…** angezeigt. Wenn es nicht geklappt hat, kannst du auf **Erneut versuchen** tippen.

Du kannst sie auch von The Machine hinzufügen lassen. Bitte sie in einer Aufgabe darum, zum Beispiel: „Füge das Transkript zur heutigen Vorstandssitzung hinzu.“ Ein Transkript wird unter „Transkript“, eine Zusammenfassung unter „Notizen“ hinzugefügt. Bei einem Termin mit Notizen oder Transkript wird im Kalender **Notizen** oder **Transkript** angezeigt.

The Machine liest beides, um die Nachfassaufgaben zum Termin zu erstellen. Sie sind wie der Termin entweder „Work“ oder „Personal“ und werden nur dann deinem Team zugewiesen, wenn auch der Termin dem Team zugewiesen ist.

Ein Termin wird mit diesen Details überall geöffnet, wo du ihn findest: in einem Zeitstrahl, in der Nachrichtensuche oder als Quelle einer Aufgabe. Über **Ursprüngliche Einladung** im Menü **⋮** oben rechts wird die Einladung so angezeigt, wie sie eingegangen ist. Auf dem Handy öffnet sie sich in einem eigenen Bildschirm. Tippe oben links auf **Zurück** oder nutze die Zurück-Funktion deines Handys, um zur vorherigen Ansicht zurückzukehren.

## Termin hinzufügen oder ändern

Dein eigener Google-Kalender lässt sich von hier aus ändern. Outlook und andere Kalender lassen sich nur ansehen. Mit **Neuer Termin** fügst du einen Termin hinzu (auf dem Handy findest du die Option unter **+** in der oberen Leiste): Wähle den Kalender, einen Titel und eine Uhrzeit aus. Klicke auf einen Termin ohne Gäste in diesem Kalender, um ihn zu ändern oder über **Löschen** zu löschen (zweimal tippen).

Unter „Wo“ werden beim Tippen passende Orte vorgeschlagen: zuerst Orte, die du schon verwendet hast, und deine Organisationen, danach Adressen von [OpenStreetMap](https://www.openstreetmap.org), einem kostenlosen Kartendienst. Zur Suche werden nur die Wörter gesendet, die du eintippst. Wähle einen Vorschlag aus oder behalte deinen eigenen Text.

Mit einer selbst gehosteten Machine kannst du auch deinen eigenen Photon-Dienst für die Adresssuche auswählen oder die Suche deaktivieren: `place_search` in `config.json`.

Mit **Einladen** fügst du Personen aus deinem Graph oder beliebige E-Mail-Adressen hinzu. Diese Option gibt es nur für deinen eigenen Kalender. Über der Schaltfläche werden die eingeladenen Personen aufgelistet. Die Schaltfläche zeigt ihre Anzahl an, zum Beispiel **Hinzufügen und 2 einladen**. Google verschickt die Einladungen erst, wenn du darauf tippst. Ohne Gäste wird niemand eingeladen oder über eine Änderung benachrichtigt.

Eine Aufgabe kann ebenfalls eine Änderung vorschlagen, zum Beispiel das Hinzufügen einer Abholung. Es wird genau angezeigt, was geändert wird. Erst wenn du auf **Hinzufügen**, **Speichern** oder **Löschen** tippst, wird die Änderung vorgenommen. In deinem eigenen Google-Kalender kannst du auch [Personen einladen](google-calendar.md#invite-people-from-a-to-do).

Noch keine Termine? Wenn kein Kalender verbunden ist, öffnet **Kalender verbinden** die Verbindungen. Verbinde [Google Kalender](google-calendar.md), [Outlook Calendar](microsoft.md) oder [einen anderen Kalender](other-calendars.md).

## Konflikte mit deinem anderen Kalender

Wenn sich ein geschäftlicher Termin mit etwas in deinem persönlichen Kalender überschneidet oder umgekehrt, erstellt The Machine eine Aufgabe zum neueren der beiden Termine. The Machine kann eine kurze Nachricht zum Verschieben entwerfen oder anbieten, den Termin abzusagen. Es wird nichts verschickt, bevor du es bestätigst.

Überschneidet sich ein Termin mit mehreren anderen, wird nur eine Aufgabe zu diesem Termin erstellt. Solange sie offen ist, werden neue Überschneidungen hinzugefügt. Sobald sie erledigt oder verworfen wurde, wird sie nur durch einen später erstellten oder geänderten Termin wieder geöffnet.

Ganztägige, freie und vorläufige Termine zählen nie. Jeder Konflikt wird nur einmal gemeldet. Auch Googles Arbeitsort, Fokuszeit und Abwesenheit zählen nicht. Ebenso wenig ein von dir selbst angelegter Zeitblock mit mehreren Terminen, etwa ein Bürotag. Nur die einzelnen Termine darin können zu Konflikten führen. Ein Zeitblock ohne andere Personen und ohne Termine darin, etwa ein Flug, kann sich dagegen mit einem Termin überschneiden, an dem andere Personen teilnehmen.

Eine geschäftliche Aufgabe sagt nur, dass ein Konflikt besteht. Dein Team sieht den persönlichen Termin daher nie. Nur du siehst, womit er sich überschneidet: zuerst die beiden ersten Termine und dann die Anzahl der übrigen. Eine Aufgabe, mit der du nichts gemacht hast, wird automatisch geschlossen, wenn der Konflikt mit einer anderen Aufgabe besteht oder sich als gegenstandslos herausstellt.

## Gut vorbereitet auf deine Termine

Vor einem Termin mit Personen von außerhalb deines Unternehmens erstellt The Machine eine Aufgabe: **Vorbereitung für** den Termin. Sie enthält eine kurze Übersicht:

- **Wer:** wer die Personen sind, laut deinem Graph, und bei bekannten Informationen etwas zu ihrem Hintergrund.
- **Organisation:** was ihr Unternehmen tut, für wen und zu welchem Preis, sofern das für den Termin wichtig ist.
- **Bisher:** was besprochen, gefragt und angeboten wurde und wo die Dinge stehen. Nach dem Termin werden diese Nachrichten als Quellen der Aufgabe angezeigt.
- **Früher vereinbart:**, **Seitdem geändert:** und **Noch offen:** die Ergebnisse früherer Termine mit denselben Personen. Jede Zeile verweist auf den zugehörigen Termin oder die Nachricht.
- **Offene Versprechen:** was du oder die anderen noch erfüllen müsst, laut den Versprechen auf deiner Machine.
- **Offene Fragen:** was noch unbeantwortet ist.
- **Entscheiden oder mitbringen:** was geklärt oder mitgebracht werden muss und was den anderen wahrscheinlich wichtig ist.

Wenn später neue Nachrichten zum Termin eingehen, werden ihre Inhalte oben unter **Seitdem geändert:** angezeigt. Der übrige Teil der Übersicht bleibt erhalten.

Die Übersicht erscheint am Morgen eines Arbeitstags: am Tag des Termins, wenn er nachmittags stattfindet, andernfalls am vorherigen Arbeitstag. Sie ist zum Lesen gedacht: Tippe auf **Erledigt**, wenn du sie gelesen hast. Ein Versprechen oder eine Frage, für das beziehungsweise die etwas getan werden muss, bekommt eine eigene Aufgabe.

Frag im Chat des Termins danach oder ergänze dein Wissen. The Machine antwortet oder baut deine Notiz in die Übersicht ein, zum Beispiel unter **Entscheiden oder mitbringen**, und lernt daraus. Aus einer Übersicht wird nichts verschickt.

Frühere Termine zählen, wenn bei beiden jemand von außerhalb dabei war, unabhängig vom Titel des Termins und der verwendeten Adresse. The Machine liest die Notizen, die auf deiner Machine gespeichert sind: deine Notizen, die deiner Meeting-App oder Notizen, die dir per E-Mail geschickt wurden. Andernfalls liest sie das Transkript oder die Notizen im Kalendereintrag. Neuere Notizen zählen stärker. Was später geklärt wurde, wird nicht mehr als offen angezeigt.

Auch Notizen und Nachrichten aus dem [Verlauf](history.md) werden berücksichtigt. So kennt die Übersicht auch Termine von vor deinem Start.

Eine geschäftliche Übersicht liest keine persönlichen Notizen und nichts von der Machine einer anderen Person. Vielleicht liest du sie auf einem geteilten Bildschirm. Deshalb werden auch E-Mails aus deinem geschäftlichen Postfach ausgelassen, aus denen nur persönliche Aufgaben entstanden sind, zum Beispiel eine Frage zu Fotos für eine Party. Der Text bleibt bei dir: Bei einer Übergabe wird er nicht mitgeschickt und kann nicht zur Prüfung verschickt werden. Wenn es keine Notizen gibt, erscheinen diese Zeilen nicht.

Die Übersicht verwendet, was bereits auf deiner Machine gespeichert ist. Bei einem ersten Termin mit jemandem aus einem Unternehmen liest sie außerdem die Startseite der Unternehmenswebsite.

Zusätzlich führt sie eine kurze Websuche nach dem Namen der Person und dem Unternehmen durch. Dafür nutzt sie deine ChatGPT- oder Claude-Anmeldung, was einen kleinen Teil deines jeweiligen Tarifs verbraucht. Wenn du in OpenClaw einen Suchanbieter eingerichtet hast, wird dieser verwendet. Ohne Suchanbieter wird nichts gesucht, wenn du einen OpenAI-API-Schlüssel oder ein anderes Modell nutzt. Um nur die Suche über die Anmeldung auszuschalten, setze `meeting_prep_signin_search` in `config.json` auf `false`.

Bei der Suche werden nur der öffentliche Name, der Unternehmensname und die Website übermittelt, niemals deine Nachrichten. Die Suchergebnisse werden mit einem Link angezeigt und 30 Tage lang wiederverwendet. Bei ChatGPT wählt das Modell den Link aus, ohne ihn zu prüfen. Öffne ihn, bevor du dich auf die Angaben verlässt. Im Chat der Aufgabe wird **Hat im Web gesucht** angezeigt.

So kann es zu einem ersten Termin, dem du zugestimmt hast, schon eine Übersicht geben, bevor du ein Wort gewechselt hast: was das Unternehmen tut, was das für dich bedeutet und, falls bekannt, wer die Person ist. Wenn nur ein Vorname bekannt ist, werden Suchergebnisse nur übernommen, wenn sie eindeutig auf eine Person verweisen. Ist **Arbeitskontakte nachschlagen** deaktiviert (Einstellungen, Sicherheit), wird nichts nachgeschlagen oder gesucht.

Bei wiederkehrenden Terminen wird nur dann eine Übersicht erstellt, wenn es seit dem letzten Termin etwas Neues gibt: eine Nachricht, Notizen oder ein Versprechen. Die Übersicht beschreibt die neuen Informationen und wiederholt nicht die letzte Übersicht. Sie erscheint erst nach dem vorherigen Termin und höchstens für zwei wiederkehrende Termine pro Tag.

Für einen Termin nur mit deinem eigenen Team gibt es nur dann eine Übersicht, wenn frühere Notizen derselben Terminreihe (oder desselben Titels, wenn eine Person bei beiden Terminen dabei war) noch etwas für dich offenlassen: einen eigenen offenen Schritt, eine an dich gerichtete Frage, eine noch zu treffende Entscheidung oder ein Versprechen von dir. Aufgaben, für die nur Kollegen zuständig sind, führen zu keiner Übersicht. Die Übersicht schlägt nicht nach, wer deine Kollegen sind, und erscheint, wenn möglich, am Morgen des Termins.

Wenn es nichts Nützliches zu sagen gibt, wird keine Aufgabe erstellt. Für persönliche und abgesagte Termine gibt es keine. Wird ein Termin verschoben, bleibt seine Aufgabe bestehen und wird zur neuen Uhrzeit angezeigt. Eine verworfene Aufgabe wird nicht erneut erstellt. Die Aufgabe zu einem abgesagten Termin wird automatisch geschlossen.

Wenn eine Aktualisierung den Inhalt einer Übersicht verändert, werden offene Übersichten zu noch bevorstehenden Terminen einmal neu erstellt. Titel, Quellen und Position in deiner Liste bleiben gleich. Eine Übersicht, die du geändert, zurückgestellt oder geschlossen hast, bleibt unverändert. Dasselbe gilt für Termine, die in den nächsten Minuten beginnen.

Die Aufgabendetails des Termins findest du unter **Aufgabe**, einen Fingertipp vom Chat entfernt.
