---
title: Kalender
area: calendar
summary: Die kommende Woche auf einen Blick: Besprechungen, fällige Aufgaben, zurückgestellte Aufgaben und Versprechen.
covers: tab:calendar
code: dashboard.html, machine/meetings/meeting_notes.py, machine/briefings/writer.py, machine/meetings/calendar_clashes.py, machine/briefings/prep.py, machine/knowledge/trip_notes.py, machine/knowledge/event_notes.py, machine/meetings/bookings.py
order: 1
translated: 18e2b2c51bcdccd9
---
## Was angezeigt wird

Deine Tage ab heute, mit:

- Besprechungen aus den Kalendern, die du verbunden hast,
- Aufgaben, die an diesem Tag fällig sind, und zurückgestellten Aufgaben an dem Tag, an dem sie wieder anstehen,
- Rückfragen zu übergebenen Aufgaben,
- Versprechen mit einem Datum,
- [Reisen und Veranstaltungen](calendar.md#trips-and-events) aus Buchungs- und Ticketmails.

Eine Besprechung, die in zwei Kalendern steht, wird nur einmal angezeigt. Ein Kalender, den jemand mit dir geteilt hat, zeigt die Termine der anderen Person ausgegraut und mit ihrem Vornamen an. Daraus entstehen keine Aufgaben. Ganztägige und mehrtägige Termine werden an jedem Tag, den sie umfassen, als ganztägig angezeigt. Eine Reise steht in der Agenda an jedem ihrer Tage zuerst und erscheint in Woche und Monat als ein Balken über diese Tage, zum Beispiel „Reise nach Lissabon“.

Ein gemeinsam geschmiedeter Plan ist ein Versprechen, gekennzeichnet mit „Mit“ und dem Namen der anderen Person. Ein Versprechen zu einer Besprechung an diesem Tag mit derselben Person steht in der Zeile der Besprechung.

**Überfällig** steht ganz oben. Bei einer Besprechung mit einer offenen Aufgabe wird deren Status angezeigt: **Vorbereitung bereit**, **Wird vorbereitet**, während The Machine daran arbeitet, oder **Aufgabe**. Eine Aufgabe, die erledigt zu sein scheint (du hast bereits geantwortet oder ihr Ablauf hat ergeben, dass sie erledigt ist), wird nicht als **Fällig** angezeigt.

## Agenda, Woche oder Monat

- **Agenda** listet die einzelnen Tage auf. Scrolle nach unten zu späteren Tagen oder nach oben zu früheren Tagen. Du kannst auch **Frühere Tage anzeigen** auswählen. Die Agenda reicht bis eine Woche vor dem Tag zurück, an dem du deinen Kalender verbunden hast. Oben wird angezeigt, ab welchem Tag sie zurückreicht. Sobald der [Verlauf](history.md) geladen ist, reicht sie etwa ein Jahr zurück.
- **Woche** zeigt eine Wochenübersicht von Montag bis Sonntag. Auf dem Handy werden drei Tage angezeigt.
- **Monat** zeigt den ganzen Monat. Auf einem Computer werden bis zu drei Einträge pro Tag angezeigt. Auf dem Handy erscheinen Punkte. Tippe auf einen Tag, um dessen Einträge zu sehen.

Mit **Heute**, ‹ und › oben wechselst du zwischen Wochen oder Monaten. Die ausgewählte Ansicht bleibt auf diesem Gerät gespeichert.

In der Wochenübersicht stehen Termine zur selben Zeit nebeneinander, ohne dass sie unleserlich werden. Weitere Termine werden als **+N** angezeigt. Tippe darauf, um den Tag in der Agenda zu öffnen.

## Etwas öffnen

Klicke auf eine Zeile, um den Chat zur Aufgabe, das Versprechen, die Reise oder Veranstaltung oder die Besprechung zu öffnen. Bei einer Besprechung, die du hier nicht ändern kannst, zum Beispiel einer Besprechung von jemand anderem oder einer mit Gästen, werden die Details angezeigt: wann, wo und wer. Personen, die dein Graph kennt, sowie Organisationen und Projekte, zu denen die Besprechung gehört, sind mit ihrer jeweiligen Seite verlinkt. Wenn die Einladung keinen Namen für eine Person enthält, wird der Name angezeigt, unter dem dein Graph sie kennt, andernfalls ihre Adresse.

Bei einer Besprechung mit einer Aufgabe öffnet die Zeile die Besprechung. Über deren Kennzeichnung (**Aufgabe**, **Vorbereitung bereit**) öffnest du die Aufgabe. Auf dem Handy öffnest du die Besprechung und tippst unter **Aufgabe** auf die Aufgabe.

Über **In Google Kalender öffnen** (oder **In Outlook öffnen**) im Menü **⋮** oben rechts öffnest du den Termin dort. Das ändert nichts.

Ein Besprechungsraum, der für eine Besprechung gebucht wurde, steht unter „Wo“, niemals als Person oder in deinem Graph.

Ein Besprechungslink wird mit dem jeweiligen Dienst angezeigt, zum Beispiel Zoom, Google Meet oder Teams, oder als **Videoanruf**. Öffne die Besprechung, um teilzunehmen.

Dateien, die an eine Google-Kalendereinladung angehängt sind, werden unter **Dateien** angezeigt. Jede Datei ist mit ihrem Speicherort verlinkt. Deine Machine speichert nur den Titel und den Link, niemals die Datei.

## Reisen und Veranstaltungen

Wenn eine Flug-, Hotel-, Ferienwohnungs-, Zug-, Bus-, Fähr-, Mietwagen-, Taxi- oder Flughafenparkplatzbuchung in deinem Postfach eingeht, fügt deine Machine sie einer Reise hinzu. Buchungen für eine Reise landen auf derselben Reise, aus allen deinen Postfächern: die Zugfahrt zum Flughafen, die Flüge, das Auto, die Unterkunft und die Rückfahrt. Buchungen werden zusammengefasst, wenn sich ihre Tage überschneiden oder eine dort endet, wo die nächste beginnt.

Die Reise wird als ein Balken über ihre Tage angezeigt. Öffne sie, um alle Buchungen in zeitlicher Reihenfolge mit Uhrzeiten, Adresse, Buchungscode und Sitzplatz zu sehen.

Tickets für ein Konzert, ein Spiel, ein Festival oder eine Konferenz ergeben jeweils eine Veranstaltung mit Veranstaltungsort, Buchungscode, Sitzplatz und Anzahl der Tickets. Eine zweite Bestellung für dieselbe Veranstaltung wird derselben Veranstaltung hinzugefügt. Eine Veranstaltung, die über dein geschäftliches Postfach gebucht wurde, ist geschäftlich, ansonsten privat. Tickets für eine Veranstaltung während einer Reise werden stattdessen der Reise hinzugefügt.

Bei einer bevorstehenden Reise zeigt deine Machine an, was noch fehlt, zum Beispiel **Für 2 Nächte ist keine Unterkunft gebucht** oder dass nichts für die Fahrt vom Flughafen zum Hotel gebucht ist. Diese Hinweise werden ausgegraut und mit **Keine Buchung** gekennzeichnet. Bei einer Reise ohne Übernachtungen werden keine Übernachtungshinweise angezeigt.

- In jeder Zeile steht, von wem die Buchung stammt, zum Beispiel **Von Example Tickets**. Wenn du darauf klickst, wird die Mail geöffnet.
- Wenn aus der Mail eine Aufgabe entstanden ist, etwa die Tickets zu bezahlen, wird sie über **Aufgabe öffnen** angezeigt.
- Eine geänderte Buchung aktualisiert ihre Zeile. Eine stornierte Buchung wird entfernt. Wenn alle Buchungen storniert sind, wird auch die Reise oder Veranstaltung entfernt.
- Eine Buchung für jemand anderen, zum Beispiel der an dich weitergeleitete Flug einer Kollegin, wird nicht zu deinen Reisen hinzugefügt.

Die meisten Buchungsbestätigungen enthalten ihre Details in einem Format, das deine Machine ohne KI lesen kann. Bei Bestätigungen, die das nicht tun, etwa weitergeleiteten Mails oder kleinen Buchungsseiten, liest dein [Modell](model.md) die Mail im Hintergrund, einige auf einmal. Wenn du dich deinem Nutzungslimit näherst, wartet es. Buchungsmails aus dem Jahr, das deine Machine im [Verlauf](history.md) aufbewahrt, werden im Hintergrund gelesen, sobald der Verlauf geladen ist.

## Besprechungsnotizen und Transkript

Die Details einer Besprechung bestehen aus zwei Teilen. **Notizen** sind die Zusammenfassung: Entscheidungen und Aufgaben. Das **Transkript** enthält den Gesprächsverlauf Wort für Wort. Es ist zunächst eingeklappt und zeigt die Dauer an. Über **Anzeigen** öffnest du es.

Wenn sie nicht geladen werden, versucht die App etwa eine halbe Minute lang automatisch, es erneut zu laden. Danach tippst du auf **Erneut versuchen**.

Für beides gibt es jeweils **Notizen hinzufügen** oder **Transkript hinzufügen**, **Datei hochladen** für eine Markdown- oder Textdatei sowie **Bearbeiten** und **Entfernen** (zweimal tippen). Was du an einer Stelle hinzufügst, bleibt dort. Bei einer Besprechung, die du ändern kannst, öffnet **Notizen** unter dem Formular die Notizen.

Wenn [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md), [Fireflies](fireflies.md) oder [Notion](notion.md) verbunden ist, werden die Notizen des Dienstes unter „Notizen“ und das Transkript unter „Transkript“ angezeigt. Sie sind mit **Von Zoom**, **Von Google Meet**, **Aus Teams**, **Von Granola**, **Von Fireflies** oder **Aus Notion** gekennzeichnet. Sie ersetzen niemals deine eigenen Inhalte: Sind beide vorhanden, werden beide angezeigt.

Notizen können auch im Kalendereintrag der Besprechung selbst enthalten sein, nachdem sie begonnen hat, oder per Mail von Zoom oder Gemini eingehen. Nach der Besprechung erstellt The Machine daraus nur dann Aufgaben, wenn es sich um eindeutige nächste Schritte handelt. Wenn dieselben Notizen auf zwei Wegen eingehen, entsteht nur eine Aufgabe. Als Quelle wird die Besprechung angegeben: „Quelle: Notizen aus“ der Besprechung.

In einer Besprechung für dich abgegebene Versprechen werden ebenfalls erfasst, auch in Notizen, die eine Teamkollegin weiterleitet. Zwei Dinge werden zuerst geprüft: Wenn jemand, mit dem du noch nie zu tun hattest, behauptet, du hättest kostenloser Arbeit, einem niedrigeren Preis oder einer Zahlung zugestimmt, und wenn jemand darum bittet, Dinge an eine Adresse zu senden, die du noch nie verwendet hast.

Wenn die Notizen oder das Transkript einer Besprechung eingehen, erstellt The Machine selbstständig eigene Notizen, gekennzeichnet mit **The Machine mit Kontext**. Sie werden neben deinen Notizen und denen der App angezeigt und ersetzen sie niemals.

Sie enthalten eine kurze Zusammenfassung, Entscheidungen und Aufgaben mit den jeweils Zuständigen in der Sprache der Besprechung sowie ein oder zwei zusätzliche Abschnitte, die zur Art der Besprechung passen, etwa Einwände bei einem Verkaufsgespräch. Damit Namen und Rollen stimmen, liest The Machine das Transkript (oder, falls es keines gibt, die Notizen der App), die eingeladenen Personen so, wie dein Graph sie kennt, frühere Besprechungen mit ihnen und offene Versprechen.

Falsch erkannte Namen aus dem Transkript werden so geschrieben, wie dein Graph sie kennt. Wenn The Machine sich nicht sicher ist, sagt sie das dazu: „Dentrion (wahrscheinlich Deltrian)“. Namenlose Sprecherinnen und Sprecher bekommen nur dann einen Namen, wenn klar ist, wer sie sind. Ein Beruf oder eine Organisation, die in der Besprechung erwähnt werden, erscheinen unter **Personen** und werden in deinem Graph gespeichert.

Unter **Mit dem Deck abgeglichen** werden Zahlen, Namen oder Fakten aufgeführt, die in der Besprechung genannt wurden und von Angaben in einer geteilten Datei abweichen. Dafür prüft The Machine Dateien, die rund um die Besprechung mit den Gästen geteilt wurden, sowie deine eigenen passenden Dokumente aus [Docs](docs.md), [Notion](notion.md) oder [Obsidian](obsidian.md). Die geprüften Dateien werden genannt.

Die Prüfung läuft einmal pro Besprechung mit deinem günstigeren Hintergrundmodell und innerhalb deiner Nutzungslimits. Während die Notizen erstellt werden, steht bei der Besprechung **Notizen werden geschrieben…**. Wenn das nicht geklappt hat, kannst du es über **Erneut versuchen** noch einmal versuchen.

The Machine kann die Notizen auch hinzufügen. Bitte sie in einer Aufgabe darum, zum Beispiel: „Füge dieses Transkript der heutigen Vorstandsbesprechung hinzu.“ Ein Transkript wird unter „Transkript“, eine Zusammenfassung unter „Notizen“ hinzugefügt. Bei einer Besprechung mit solchen Inhalten werden im Kalender **Notizen** oder **Transkript** angezeigt.

The Machine liest beides, um Nachfassnachrichten zur Besprechung zu erstellen. Sie sind geschäftlich oder privat, je nachdem, wie die Besprechung eingestuft ist, und werden nur dann deinem Team zugewiesen, wenn die Besprechung ebenfalls zu deinem Team gehört.

Die Details einer Besprechung werden überall angezeigt, wo du sie öffnest: in einer Zeitleiste, in einer Nachrichtensuche oder als Quelle einer Aufgabe. Über **Ursprüngliche Einladung** im Menü **⋮** oben rechts wird die Einladung so angezeigt, wie sie eingegangen ist. Auf dem Handy wird sie als eigener Bildschirm geöffnet. Über **Zurück** oben links oder die Zurück-Taste des Handys kehrst du zur vorherigen Ansicht zurück.

## Termin hinzufügen oder ändern

Deinen eigenen Google-Kalender kannst du hier ändern. Outlook und andere Kalender werden nur angezeigt. Über **Neuer Termin** fügst du einen Termin hinzu (auf dem Handy über **+** in der oberen Leiste): Wähle den Kalender, einen Titel und die Uhrzeit aus. Klicke auf einen Termin ohne Gäste in diesem Kalender, um ihn zu ändern oder über **Löschen** zu entfernen (zweimal tippen).

Unter **Wo** werden während der Eingabe Orte vorgeschlagen: zuerst Orte, die du bereits verwendet hast, und deine Organisationen, dann Adressen von [OpenStreetMap](https://www.openstreetmap.org), einem kostenlosen Kartendienst. Zur Suche werden nur die Wörter gesendet, die du eingibst. Wähle einen Vorschlag aus oder behalte deinen eigenen Text.

Bei einer selbst gehosteten Machine kannst du auch Photon für die Adresssuche auswählen oder sie ausschalten: `place_search` in `config.json`.

Über **Einladen** fügst du Personen aus deinem Graph oder eine beliebige E-Mail-Adresse hinzu. Diese Option gibt es nur in deinem eigenen Kalender. Über der Schaltfläche stehen die eingeladenen Personen. Auf der Schaltfläche wird ihre Anzahl angezeigt, zum Beispiel: **Hinzufügen und 2 einladen**. Google versendet die Einladungen erst, wenn du darauf tippst. Ohne Gäste wird niemand eingeladen und niemand erhält eine Aktualisierung.

Eine Aufgabe kann auch eine Änderung vorschlagen, zum Beispiel einen Abholtermin. Sie zeigt genau an, was geändert wird. Erst wenn du auf **Hinzufügen**, **Speichern** oder **Löschen** tippst, wird die Änderung vorgenommen. In deinem eigenen Google-Kalender kann sie auch [Personen einladen](google-calendar.md#invite-people-from-a-to-do).

Noch keine Besprechungen? Wenn du keinen Kalender verbunden hast, öffnet **Kalender verbinden** die Verbindungen. Verbinde [Google Kalender](google-calendar.md), [Outlook-Kalender](microsoft.md) oder [einen anderen Kalender](other-calendars.md).

## Konflikte mit deinem anderen Kalender

Wenn sich eine geschäftliche Besprechung mit etwas in deinem privaten Kalender überschneidet oder umgekehrt, erstellt The Machine eine Aufgabe zur neueren der beiden Veranstaltungen. Sie kann eine kurze Nachricht verfassen, um den Termin zu verschieben, oder anbieten, abzusagen. Nichts wird versendet, bis du es bestätigst.

Wenn sich ein Termin mit mehreren anderen überschneidet, gibt es dazu nur eine Aufgabe. Solange sie offen ist, werden neue Überschneidungen hinzugefügt. Sobald sie erledigt oder verworfen ist, wird sie nur durch eine später erstellte oder geänderte Besprechung erneut geöffnet.

Ganztägige, als verfügbar markierte und vorläufige Termine werden nie berücksichtigt. Jeder Konflikt wird nur einmal erfasst. Auch der Arbeitsort, die Fokuszeit und die Abwesenheitszeiten in Google zählen nicht. Ebenso wenig zählen eigene Zeitblöcke mit mehreren Besprechungen, etwa ein Bürotag: Nur die Besprechungen darin können zu Konflikten führen. Ein Zeitblock ohne weitere Personen und ohne Besprechungen, etwa ein Flug, kann sich dagegen mit einem Termin überschneiden, an dem andere Personen teilnehmen.

Eine geschäftliche Aufgabe weist nur auf einen Konflikt hin. So sieht dein Team niemals den privaten Termin. Nur du siehst, womit sich der Termin überschneidet: zuerst die ersten beiden Einträge, danach die Anzahl der weiteren. Eine Aufgabe, an der du nichts geändert hast, wird automatisch geschlossen, wenn der Konflikt bereits in einer anderen Aufgabe erfasst ist oder gar keiner war.

## Bereit für deine Besprechungen

Vor einer Besprechung mit Personen außerhalb deines Unternehmens erstellt The Machine eine Aufgabe: **Vorbereiten auf** die Besprechung. Sie enthält ein kurzes Briefing:

- **Wer:** wer die Personen sind, laut deinem Graph, mit Informationen aus ihrem beruflichen Werdegang, sofern diese bekannt sind.
- **Organisation:** was ihr Unternehmen macht, für wen und zu welchem Preis, sofern das für die Besprechung wichtig ist.
- **Bisher:** was ihr besprochen, gefragt und angeboten habt und wie der aktuelle Stand ist. Diese Nachrichten werden nach der Besprechung als Quellen der Aufgabe aufgeführt.
- **Früher vereinbart:**, **Seitdem geändert:** und **Noch offen:** Was aus früheren Besprechungen mit denselben Personen hervorgegangen ist. Zu jeder Zeile gehört die Besprechung oder Nachricht, aus der sie stammt.
- **Offene Versprechen:** Was du oder die anderen noch schulden, basierend auf den Versprechen auf deiner Machine.
- **Offene Fragen:** Was noch unbeantwortet ist.
- **Entscheiden oder mitbringen:** Was geklärt oder mitgebracht werden muss und worauf die anderen wahrscheinlich Wert legen.

Wenn später neue Nachrichten zur Besprechung eingehen, werden ihre Inhalte oben unter **Seitdem geändert:** ergänzt. Der Rest des Briefings bleibt erhalten.

Das Briefing erscheint am Morgen eines Werktags: am Tag der Besprechung, wenn sie nachmittags stattfindet, andernfalls am Werktag davor. Es ist zum Lesen da: Sobald du es gelesen hast, markierst du es als **Erledigt**. Ein Versprechen oder eine Frage darin, um die du dich kümmern musst, erhält eine eigene Aufgabe.

Frag im Chat der Besprechung danach oder ergänze dein Wissen. The Machine beantwortet deine Frage oder arbeitet deine Notiz in das Briefing ein, etwa unter **Entscheiden oder mitbringen**, und lernt daraus. Aus einem Briefing wird nichts versendet.

Frühere Besprechungen werden berücksichtigt, wenn an beiden mindestens eine Person von außerhalb teilnimmt, unabhängig vom Titel der Besprechung und davon, welche Adresse die Person verwendet hat. The Machine liest die Notizen, die deine Machine gespeichert hat: deine eigenen, die deiner Besprechungs-App oder Notizen, die dir per Mail geschickt wurden. Falls es keine gibt, liest sie das Transkript oder die Notizen im Kalendereintrag. Neuere Notizen sind wichtiger. Ein später geklärter Punkt wird nicht mehr als offen angezeigt.

Auch Notizen und Nachrichten aus dem [Verlauf](history.md) werden berücksichtigt. So enthält ein Briefing auch Informationen zu Besprechungen, die vor deiner Anmeldung stattfanden.

Ein geschäftliches Briefing liest keine privaten Notizen und nichts von der Machine einer anderen Person. Vielleicht liest du es auf einem geteilten Bildschirm. Deshalb werden auch Mails in deinem geschäftlichen Postfach ausgeschlossen, aus denen nur private Aufgaben entstanden sind, etwa eine Frage zu Partyfotos. Der Text bleibt bei dir: Bei einer Übergabe wird er nicht mitgeschickt und kann nicht zur Prüfung weitergegeben werden. Ohne Notizen erscheinen diese Zeilen nicht.

Das Briefing nutzt Informationen, die bereits auf deiner Machine gespeichert sind. Bei einer ersten Besprechung mit jemandem aus einem Unternehmen wird außerdem die Startseite der Unternehmenswebsite gelesen.

Zusätzlich wird kurz im Web nach dem Namen und Unternehmen der Person gesucht. Dafür wird deine Anmeldung bei ChatGPT oder Claude verwendet, was einen kleinen Teil deines jeweiligen Kontingents beansprucht. Wenn du in OpenClaw einen Suchanbieter eingerichtet hast, wird dieser verwendet. Wenn du einen OpenAI-API-Schlüssel oder ein anderes Modell, aber keinen Suchanbieter eingerichtet hast, wird nichts gesucht. Wenn du nur die Suche über deine Anmeldung deaktivieren möchtest, setze `meeting_prep_signin_search` in `config.json` auf `false`.

An die Suche werden nur der öffentliche Name, der Unternehmensname und die Website der Person übermittelt, niemals deine Nachrichten. Die Ergebnisse enthalten einen Link und werden 30 Tage lang wiederverwendet. Bei ChatGPT nennt das Modell den Link, aber nichts überprüft ihn. Öffne ihn, bevor du dich auf die Angaben verlässt. Im Chat der Aufgabe wird **Hat im Web gesucht** angezeigt.

So kann ein Briefing bereits vor dem ersten Wortwechsel für eine Besprechung erstellt werden, der du zugestimmt hast: Was das Unternehmen macht, was das für dich bedeutet und, sofern bekannt, wer die Person ist. Bei einem Vornamen werden Suchergebnisse nur dann übernommen, wenn sie eindeutig auf eine Person hinweisen. Wenn **Arbeitskontakte nachschlagen** deaktiviert ist (unter Einstellungen > Sicherheit), werden keine Kontakte nachgeschlagen und keine Websuche durchgeführt.

Für eine wiederkehrende Besprechung wird nur dann ein Briefing erstellt, wenn es seit dem letzten Termin etwas Neues gibt: eine Nachricht, Notizen oder ein Versprechen. Es wird nur das Neue aufgeführt, nicht der Inhalt des letzten Briefings. Das neue Briefing wird erstellt, sobald der vorherige Termin vorbei ist, und höchstens für zwei wiederkehrende Besprechungen pro Tag.

Für eine Besprechung nur mit deinem eigenen Team gibt es nur dann ein Briefing, wenn frühere Notizen aus derselben Besprechungsreihe (oder mit demselben Titel und einer der Personen darin) noch etwas für dich offenlassen: eine eigene offene Aufgabe, eine Frage an dich, eine noch zu treffende Entscheidung oder ein Versprechen von dir. Aufgaben, die nur Kolleginnen oder Kollegen schulden, führen zu keinem Briefing. Deine Kolleginnen und Kollegen werden nicht nachgeschlagen. Das Briefing erscheint nach Möglichkeit am Morgen der Besprechung.

Wenn es nichts Nützliches zu sagen gibt, wird keine Aufgabe erstellt. Für private und abgesagte Besprechungen gibt es keine. Wird eine Besprechung verschoben, bleibt ihre Aufgabe bestehen und wird auf die neue Uhrzeit gesetzt. Eine verworfene Aufgabe wird nicht erneut angezeigt. Die Aufgabe einer abgesagten Besprechung wird automatisch geschlossen.

Wenn eine Aktualisierung den Inhalt eines Briefings ändert, werden offene Briefings für bevorstehende Besprechungen einmal in ihrer neuen Form erstellt. Titel, Quellen und Position in deiner Liste bleiben gleich. Ein Briefing, das du geändert, zurückgestellt oder geschlossen hast, bleibt unverändert. Das gilt auch für Briefings von Besprechungen, die in den nächsten Minuten beginnen.

Die Details der Besprechung zeigen ihre Aufgabe unter **Aufgabe** an. Du erreichst sie mit einem Tipp im Chat der Besprechung.
