---
title: Kalender
area: calendar
summary: Die kommende Woche auf einen Blick: Meetings, fällige und zurückgestellte Aufgaben sowie Versprechen.
covers: tab:calendar
code: dashboard.html, meeting_notes.py, meeting_writer.py, calendar_clashes.py, meeting_prep.py, trip_notes.py, event_notes.py, bookings.py
order: 1
translated: 1d7cb1717eb3c888
---
## Was angezeigt wird

Deine Tage ab heute mit:

- Meetings aus den Kalendern, die du verbunden hast,
- Aufgaben, die an diesem Tag fällig sind, und zurückgestellten Aufgaben an dem Tag, an dem sie wieder anstehen,
- Nachfassnachrichten zu übergebenen Aufgaben,
- datierten Versprechen,
- [Reisen und Veranstaltungen](calendar.md#trips-and-events) aus Buchungs- und Ticketmails.

Ein Meeting in zwei Kalendern wird nur einmal angezeigt. Ein Kalender, den jemand mit dir geteilt hat, zeigt die Termine der Person gedimmt und mit ihrem Vornamen an. Daraus entstehen keine Aufgaben. Ganztägige und mehrtägige Termine werden an jedem ihrer Tage als ganztägig angezeigt. Eine Reise erscheint in der Agenda an jedem ihrer Tage zuerst und wird in der Wochen- und Monatsansicht als ein durchgehender Balken über alle Tage angezeigt, zum Beispiel „Reise nach Lissabon“.

Ein gemeinsamer Plan ist ein einziges Versprechen. Es ist mit „Mit“ und dem Namen der anderen Person gekennzeichnet. Ein Versprechen zu einem Meeting an diesem Tag mit derselben Person erscheint in der Zeile des Meetings.

**Überfällig** steht ganz oben. Bei einem Meeting mit einer offenen Aufgabe wird deren Status angezeigt: **Vorbereitung bereit**, **Wird vorbereitet** oder **Aufgabe**. Eine Aufgabe, die erledigt zu sein scheint, weil du bereits geantwortet hast oder ihr Durchlauf sie als erledigt erkannt hat, wird nicht als **Fällig** angezeigt.

## Agenda, Woche oder Monat

- **Agenda** listet die einzelnen Tage auf. Scrolle nach unten zu späteren Tagen oder nach oben zu früheren Tagen oder tippe auf **Frühere Tage anzeigen**. Die Ansicht reicht bis eine Woche vor dem Verbinden deines Kalenders zurück. Oben steht, ab welchem Tag sie beginnt. Sobald der [Verlauf](history.md) vollständig ist, reicht sie ungefähr ein Jahr zurück.
- **Woche** zeigt eine Ansicht von Montag bis Sonntag. Auf dem Handy werden drei Tage angezeigt.
- **Monat** zeigt den ganzen Monat. Auf einem Computer werden bis zu drei Einträge pro Tag angezeigt. Auf dem Handy erscheinen Punkte. Tippe auf einen Tag, um seine Einträge zu sehen.

Mit **Heute**, ‹ und › oben wechselst du zwischen Wochen und Monaten. Die ausgewählte Ansicht wird auf diesem Gerät gespeichert.

In der Wochenansicht stehen Termine zur selben Zeit nebeneinander, bleiben aber lesbar. Die übrigen werden als **+N** angezeigt. Tippe darauf, um den Tag in der Agenda zu öffnen.

## Etwas öffnen

Klicke auf eine Zeile, um den Chat zur Aufgabe, das Versprechen, die Reise oder Veranstaltung oder das Meeting zu öffnen. Bei einem Meeting, das du hier nicht ändern kannst, etwa dem einer anderen Person oder einem Meeting mit Gästen, werden die Details angezeigt: wann und wo es stattfindet und wer dabei ist. Personen, die deinem Graph bekannt sind, sowie Organisationen und Projekte, zu denen das Meeting gehört, sind mit ihren jeweiligen Seiten verlinkt. Wenn in der Einladung kein Name steht, wird die Person mit dem Namen angezeigt, den dein Graph für sie kennt, oder andernfalls mit ihrer Adresse.

**In Google Calendar öffnen** (oder **In Outlook öffnen**) im Menü **⋮** oben rechts öffnet den Termin dort. Beim Ansehen wird nichts geändert.

Ein für ein Meeting gebuchter Meetingraum wird unter dem Ort angezeigt, nie als Person oder in deinem Graph.

Ein Meetinglink wird mit dem jeweiligen Dienst angezeigt, etwa Zoom, Google Meet oder Teams, oder als **Videoanruf**. Öffne das Meeting, um teilzunehmen.

Dateien, die an eine Google Calendar-Einladung angehängt sind, werden unter **Dateien** angezeigt. Jede Datei verlinkt auf ihren Speicherort. Deine Machine speichert nur den Titel und den Link, niemals die Datei selbst.

## Reisen und Veranstaltungen

Wenn eine Buchung für einen Flug, ein Hotel, eine Ferienwohnung, einen Zug, Bus, eine Fähre, einen Mietwagen, ein Taxi oder einen Flughafenparkplatz in deinem Postfach eingeht, fügt deine Machine sie einer Reise hinzu. Buchungen für dieselbe Reise werden in einer Reise zusammengefasst, unabhängig davon, aus welchem deiner Postfächer sie stammen: die Zugfahrt zum Flughafen, die Flüge, das Auto, die Unterkunft und die Rückreise. Buchungen werden zusammengeführt, wenn sich ihre Tage überschneiden oder eine direkt an die andere anschließt.

Die Reise wird als ein durchgehender Balken über alle zugehörigen Tage angezeigt. Öffne ihn, um alle Buchungen in zeitlicher Reihenfolge mit Uhrzeiten, Adresse, Buchungscode und Sitzplatz zu sehen.

Tickets für ein Konzert, ein Spiel, ein Festival oder eine Konferenz ergeben eine Veranstaltung pro Event. Angezeigt werden der Veranstaltungsort, der Buchungscode, der Sitzplatz und die Anzahl der Tickets. Eine zweite Bestellung für dieselbe Veranstaltung wird derselben hinzugefügt. Eine Veranstaltung, die über dein geschäftliches Postfach gebucht wurde, ist „Arbeit“, andernfalls „Privat“. Tickets für etwas, das während einer Reise stattfindet, werden stattdessen der Reise hinzugefügt.

Bei einer bevorstehenden Reise zeigt deine Machine, was noch fehlt, zum Beispiel **Keine Unterkunft für 2 Nächte gebucht** oder dass keine Fahrt vom Flughafen zum Hotel gebucht wurde. Diese Zeilen werden gedimmt und mit **Keine Buchung** gekennzeichnet. Bei einer Reise ganz ohne Übernachtungen wird nichts zu den Nächten angezeigt.

- In jeder Zeile steht, von wem die Buchung stammt, etwa **Von Example Tickets**. Klicke darauf, um die Mail zu öffnen.
- Wenn aus der Mail eine Aufgabe entstanden ist, etwa die Tickets zu bezahlen, wird sie über **Aufgabe öffnen** angezeigt.
- Eine geänderte Buchung aktualisiert ihre Zeile, eine stornierte wird entfernt. Sobald alle Buchungen storniert sind, wird auch die Reise oder Veranstaltung entfernt.
- Buchungen für andere Personen, etwa der an dich weitergeleitete Flug eines Kollegen, erscheinen nicht bei deinen Reisen.

Die meisten Bestätigungen enthalten ihre Details in einem Format, das deine Machine ohne KI lesen kann. Bei Bestätigungen, die das nicht tun, etwa weitergeleiteten Mails oder von kleineren Buchungsseiten, liest dein [Modell](model.md) die Mail im Hintergrund. Dabei werden nur einige auf einmal verarbeitet. Wenn du dich deinem Nutzungslimit näherst, wartet es. Buchungsmails aus dem Jahr des [Verlaufs](history.md), den deine Machine speichert, werden im Hintergrund gelesen, sobald der Verlauf vollständig ist.

## Meetingnotizen und Transkript

Die Details eines Meetings bestehen aus zwei Teilen. **Notizen** ist die Zusammenfassung mit Entscheidungen und Aufgaben. **Transkript** enthält wortwörtlich, was gesagt wurde. Es ist zunächst eingeklappt und zeigt an, wie lange es dauert. Mit **Anzeigen** öffnest du es.

Wenn die Inhalte nicht geladen werden, wird es etwa eine halbe Minute lang automatisch erneut versucht. Tippe danach auf **Erneut versuchen**.

Für beide gibt es eigene Schaltflächen: **Notizen hinzufügen** und **Transkript hinzufügen**. Über **Datei hochladen** kannst du eine Markdown- oder Textdatei hinzufügen. Außerdem gibt es **Bearbeiten** und **Entfernen**. Zum Entfernen musst du zweimal tippen. Was du zu einem Teil hinzufügst, bleibt dort. Bei einem Meeting, das du ändern kannst, öffnet **Notizen** unter dem Formular die Notizen.

Wenn [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md) oder [Notion](notion.md) verbunden ist, werden die Notizen des jeweiligen Dienstes unter „Notizen“ und das Transkript unter „Transkript“ angezeigt. Sie sind mit **Von Zoom**, **Von Google Meet**, **Aus Teams**, **Von Granola** oder **Aus Notion** gekennzeichnet. Sie ersetzen niemals deine eigenen Inhalte. Sind beide vorhanden, werden beide angezeigt.

Notizen können auch im Kalendereintrag des Meetings selbst hinzugefügt werden, nachdem es begonnen hat, oder per Mail von Zoom oder Gemini eingehen. Nach dem Meeting erstellt The Machine daraus nur dann Aufgaben, wenn sich klare nächste Schritte ergeben. Gehen dieselben Notizen auf zwei Wegen ein, entsteht nur eine Aufgabe. Als Quelle wird das Meeting angegeben: „Quelle: Notizen aus“ dem Meeting.

Versprechen, die dir in einem Meeting gegeben werden, werden ebenfalls erfasst, auch in Notizen, die ein Teammitglied weiterleitet. Zwei Dinge werden zuerst überprüft: wenn jemand, mit dem du noch nie zu tun hattest, behauptet, du hättest unbezahlte Arbeit, einen Rabatt oder eine Zahlung zugesagt, und wenn du gebeten wirst, etwas an eine Adresse zu senden, die du noch nie verwendet hast.

Bei einem Meeting mit Transkript, aber ohne Notizen, gibt es **Notizen erstellen**. The Machine erstellt aus dem Transkript eine kurze Zusammenfassung mit Entscheidungen und Aufgaben samt zuständiger Person, und zwar in der Sprache des Meetings.

Es wird **Notizen werden geschrieben…** angezeigt. Die Erstellung läuft weiter, wenn du das Meeting schließt. Bei einem langen Meeting dauert sie einige Minuten und verwendet dein eigenes Modell. Die Notizen sind mit **Von The Machine geschrieben** gekennzeichnet und ersetzen niemals von dir hinzugefügte Notizen.

The Machine kann die Notizen auch hinzufügen. Bitte sie in einem Aufgabenchats zum Beispiel: „Füge dieses Transkript zum heutigen Teammeeting hinzu.“ Ein Transkript kommt unter „Transkript“, eine Zusammenfassung unter „Notizen“. Bei einem Meeting mit solchen Inhalten wird im Kalender **Notizen** oder **Transkript** angezeigt.

The Machine liest beide Inhalte, um Nachfassnachrichten zum Meeting zu erstellen. Sie sind wie das Meeting als „Arbeit“ oder „Privat“ gekennzeichnet und werden nur dann mit deinem Team geteilt, wenn das Meeting selbst mit dem Team geteilt wird.

Ein Meeting lässt sich überall mit denselben Details öffnen: in einer Timeline, in einer Nachrichtensuche oder als Quelle einer Aufgabe. Über **Ursprüngliche Einladung** im Menü **⋮** oben rechts wird die Einladung so angezeigt, wie sie eingegangen ist. Auf dem Handy wird sie als eigener Bildschirm geöffnet. Mit **Zurück** oben links oder der Zurück-Funktion deines Handys kehrst du zur vorherigen Ansicht zurück.

## Termin hinzufügen oder ändern

Deinen eigenen Google-Kalender kannst du hier ändern. Outlook-Kalender und andere Kalender lassen sich nur ansehen. Über **Neuer Termin** fügst du einen Termin hinzu. Auf dem Handy findest du die Schaltfläche unter **+** in der oberen Leiste. Wähle den Kalender, einen Titel und die Uhrzeit aus. Klicke auf einen Termin ohne Gäste in diesem Kalender, um ihn zu ändern oder über **Löschen** zu entfernen. Zum Löschen musst du zweimal tippen.

Unter **Wo** werden während der Eingabe Orte vorgeschlagen: zuerst zuvor verwendete Orte und deine Organisationen, dann Adressen von [OpenStreetMap](https://www.openstreetmap.org), einer kostenlosen Karte. Zur Suche werden nur die Wörter gesendet, die du eingibst. Wähle einen Vorschlag aus oder behalte deinen eigenen Text.

Über **Einladen** fügst du Personen aus deinem Graph oder beliebige E-Mail-Adressen hinzu. Die Schaltfläche ist nur in deinem eigenen Kalender verfügbar. Über ihr werden die eingeladenen Personen aufgeführt und auf der Schaltfläche steht ihre Anzahl: **Hinzufügen und 2 Personen einladen**. Google sendet die Einladungen erst, wenn du darauf tippst. Ohne Gäste wird niemand eingeladen oder über Änderungen benachrichtigt.

Eine Aufgabe kann auch eine Änderung vorschlagen, etwa das Hinzufügen einer Abholung. Es wird genau angezeigt, was sich ändert. Die Änderung wird erst vorgenommen, wenn du auf **Hinzufügen**, **Speichern** oder **Löschen** tippst.

Noch keine Meetings? Wenn du keinen Kalender verbunden hast, öffnet **Kalender verbinden** die Verbindungen. Verbinde [Google Kalender](google-calendar.md), [Outlook Calendar](microsoft.md) oder [einen anderen Kalender](other-calendars.md).

## Überschneidungen mit deinem anderen Kalender

Wenn sich ein geschäftliches Meeting mit einem Termin in deinem persönlichen Kalender überschneidet oder umgekehrt, erstellt The Machine eine Aufgabe zum neueren der beiden Termine. Sie kann eine kurze Nachricht zum Verschieben entwerfen oder vorschlagen, den Termin abzusagen. Nichts wird gesendet, bevor du es bestätigst.

Überschneidet sich ein Termin mit mehreren anderen, gibt es dafür nur eine Aufgabe. Solange sie offen ist, wird jede neue Überschneidung hinzugefügt. Sobald die Aufgabe erledigt oder verworfen ist, wird sie nur durch ein später erstelltes oder geändertes Meeting wieder geöffnet.

Ganztägige, als frei markierte und vorläufige Termine zählen nicht. Jede Überschneidung wird nur einmal erfasst. Auch Googles Arbeitsort, Fokuszeit und Abwesenheit zählen nicht. Ebenso wenig ein eigener Blocker, der andere Meetings umfasst, etwa ein Bürotag: Nur die Meetings darin können sich überschneiden. Ein Blocker ohne weitere Personen und Meetings, etwa ein Flug, kann sich trotzdem mit einem Termin überschneiden, an dem andere Personen teilnehmen.

Eine Arbeitsaufgabe weist nur auf den Konflikt hin, damit dein Team den privaten Termin nicht sieht. Nur du siehst, womit er sich überschneidet: zunächst die ersten beiden Termine, dann die Anzahl der übrigen. Eine Aufgabe, mit der du nichts gemacht hast, wird automatisch geschlossen, wenn sich ihr Termin mit einer anderen Aufgabe überschneidet oder sich herausstellt, dass gar kein Konflikt vorlag.

## Gut vorbereitet auf deine Meetings

Vor einem Meeting mit Personen außerhalb deines Unternehmens erstellt The Machine eine Aufgabe: **Vorbereiten auf** das Meeting. Sie enthält ein kurzes Briefing:

- **Wer:** Wer die Personen sind, basierend auf deinem Graph, und, falls bekannt, Informationen zu ihrem Hintergrund.
- **Organisation:** Was ihr Unternehmen anbietet, für wen und zu welchem Preis, sofern das für das Meeting relevant ist.
- **Bisher:** Was ihr besprochen, gefragt und angeboten habt und wie der aktuelle Stand ist. Nach dem Meeting werden diese Nachrichten als Quellen der Aufgabe aufgeführt.
- **Früher vereinbart:**, **Seitdem geändert:** und **Noch offen:** Was aus früheren Meetings mit denselben Personen hervorgegangen ist. Bei jedem Punkt ist das Meeting oder die Nachricht angegeben, aus dem oder der er stammt.
- **Offene Versprechen:** Was du oder die anderen noch zu erfüllen habt, basierend auf den Versprechen auf deiner Machine.
- **Offene Fragen:** Was noch unbeantwortet ist.
- **Entscheiden oder mitbringen:** Was zu klären oder mitzubringen ist und was für die anderen wahrscheinlich wichtig ist.

Das Briefing erscheint am Morgen eines Werktags: am Tag des Meetings, wenn es nachmittags stattfindet, andernfalls am vorherigen Werktag. Es dient zum Lesen und wird danach als **Erledigt** markiert. Ein Versprechen oder eine Frage im Briefing, für die etwas erledigt werden muss, bekommt eine eigene Aufgabe.

Frag im Chat des Meetings danach oder ergänze dein Wissen: The Machine antwortet oder arbeitet deine Notiz in das Briefing ein, zum Beispiel unter **Entscheiden oder mitbringen**, und lernt daraus. Aus einem Briefing wird nichts versendet.

Frühere Meetings werden berücksichtigt, wenn bei beiden eine Person von außerhalb dabei ist, unabhängig vom Titel des Meetings und davon, welche Adresse sie verwendet hat. The Machine liest die Notizen, die deine Machine gespeichert hat: deine eigenen, die deiner Meeting-App oder Notizen, die dir per Mail geschickt wurden. Wenn es keine gibt, liest sie stattdessen das Transkript oder die Notizen aus dem Kalendereintrag. Neuere Notizen zählen stärker. Ein Punkt, der später geklärt wurde, wird nicht mehr als offen angezeigt.

Auch Notizen und Nachrichten aus dem [Verlauf](history.md) werden berücksichtigt. So kann ein Briefing frühere Meetings einbeziehen, die vor deinem Start stattgefunden haben.

Ein geschäftliches Briefing liest keine privaten Notizen und nichts von der Machine einer anderen Person. Der Inhalt bleibt bei dir: Bei einer Übergabe wird er nicht mitgegeben und kann nicht zur Überprüfung weitergeleitet werden. Gibt es keine Notizen, werden diese Abschnitte nicht angezeigt.

Das Briefing nutzt, was bereits auf deiner Machine gespeichert ist. Bei einem ersten Meeting mit jemandem aus einem Unternehmen liest The Machine zusätzlich die Startseite der Unternehmenswebsite.

Außerdem führt sie eine kurze Websuche nach dem Namen der Person und dem Unternehmen durch. Dafür verwendet sie den Suchanbieter, den du in OpenClaw eingerichtet hast. Ist keiner eingerichtet, nutzt sie deine eigene ChatGPT- oder Claude-Anmeldung, wodurch ein kleiner Teil deines Kontingents verbraucht wird. Wenn du einen OpenAI-API-Schlüssel oder ein anderes Modell, aber keinen Suchanbieter eingerichtet hast, wird nichts gesucht. Um nur die Suche über deine Anmeldung zu deaktivieren, setze `meeting_prep_signin_search` auf `false` in `config.json`.

An die Suche werden nur der öffentliche Name der Person, der Unternehmensname und die Website übermittelt, niemals deine Nachrichten. Die Suchergebnisse enthalten einen Link und werden 30 Tage lang wiederverwendet. Bei ChatGPT nennt das Modell den Link, aber niemand überprüft ihn. Öffne ihn, bevor du dich auf die Angaben verlässt. Im Chat der Aufgabe wird **Hat im Web gesucht** angezeigt.

So kann ein Briefing für ein erstes Meeting, dem du zugestimmt hast, schon bereitstehen, bevor ihr ein Wort gewechselt habt: mit Informationen zum Unternehmen, dazu, was das für dich bedeutet, und, sofern bekannt, zur Person. Ist nur ein Vorname bekannt, übernimmt The Machine Suchergebnisse nur dann, wenn sie eindeutig auf eine Person verweisen. Wenn **Arbeitskontakte nachschlagen** in den Einstellungen unter „Sicherheit“ deaktiviert ist, werden keine Kontakte nachgeschlagen und keine Suchanfragen durchgeführt.

Bei einem wiederkehrenden Meeting wird nur dann ein Briefing erstellt, wenn es seit dem letzten Meeting etwas Neues gibt: eine Nachricht, Notizen oder ein Versprechen. Es enthält die Neuigkeiten, nicht den Inhalt des letzten Briefings. Es wird erstellt, sobald der vorherige Termin vorbei ist, und höchstens für zwei wiederkehrende Meetings pro Tag.

Für ein Meeting nur mit deinem eigenen Team wird nur dann ein Briefing erstellt, wenn frühere Notizen aus derselben Terminreihe oder mit demselben Titel, an der eine der betreffenden Personen teilgenommen hat, noch etwas für dich offenlassen: einen eigenen offenen Schritt, eine Frage an dich, eine noch ausstehende Entscheidung oder ein Versprechen, das du gemacht hast. Offene Aufgaben, die nur Kolleginnen und Kollegen erfüllen müssen, reichen dafür nicht aus. The Machine sucht nicht nach Informationen über deine Kolleginnen und Kollegen. Wenn möglich, erscheint das Briefing am Morgen des Meetings.

Wenn es nichts Hilfreiches zu berichten gibt, wird keine Aufgabe erstellt. Für private und abgesagte Meetings gibt es keine. Wird ein Meeting verschoben, bleibt die Aufgabe bestehen und wird auf die neue Uhrzeit angepasst. Eine verworfene Aufgabe wird nicht erneut erstellt. Die Aufgabe zu einem abgesagten Meeting wird automatisch geschlossen.

Wenn eine Aktualisierung den Inhalt eines Briefings verändert, werden offene Briefings für bevorstehende Meetings einmal in der neuen Fassung erstellt. Titel, Quellen und Position in deiner Liste bleiben gleich. Ein Briefing, das du geändert, zurückgestellt oder geschlossen hast, bleibt unverändert. Dasselbe gilt für ein Meeting, das in den nächsten Minuten beginnt.

Die Details des Meetings zeigen die zugehörige Aufgabe unter **Aufgabe**, einen Fingertipp vom Chat entfernt.
