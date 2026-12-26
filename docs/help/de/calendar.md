---
title: Kalender
area: calendar
summary: Die kommende Woche an einem Ort: Meetings, fällige Aufgaben, zurückgestellte Aufgaben und Versprechen.
covers: tab:calendar
code: dashboard.html, machine/meetings/meeting_notes.py, machine/briefings/writer.py, machine/meetings/calendar_clashes.py, machine/briefings/prep.py, machine/briefings/rehearsal.py, machine/knowledge/trip_notes.py, machine/knowledge/event_notes.py, machine/meetings/bookings.py
order: 1
translated: 0b2ec3feb5d3bd0e
---
## Was angezeigt wird

Deine Tage ab heute mit:

- Meetings aus den Kalendern, die du verbunden hast,
- an diesem Tag fälligen Aufgaben und zurückgestellten Aufgaben an dem Tag, an dem sie wieder anstehen,
- Nachfassnachrichten zu übergebenen Aufgaben,
- Versprechen mit einem Datum,
- [Reisen und Veranstaltungen](calendar.md#trips-and-events) aus Buchungs- und Ticketmails.

Ein Meeting in zwei Kalendern wird nur einmal angezeigt. Ein Kalender, den jemand mit dir geteilt hat, zeigt die Termine dieser Person abgeblendet und mit ihrem Vornamen an. Daraus entstehen nie Aufgaben. Ganztägige und mehrtägige Termine werden an jedem betroffenen Tag als ganztägig angezeigt. Eine Reise steht in der Agenda an jedem ihrer Tage ganz oben. In der Wochen- und Monatsansicht erscheint sie als durchgehender Balken über diese Tage, zum Beispiel „Reise nach Lissabon“.

Ein gemeinsam gefasster Plan ist ein Versprechen. Es ist mit „Mit“ und dem Namen der anderen Person gekennzeichnet. Ein Versprechen zu einem Meeting an diesem Tag mit derselben Person steht in der Zeile des Meetings.

**Überfällig** steht an erster Stelle. Bei einem Meeting mit einer offenen Aufgabe wird **Vorbereitung bereit**, **Wird vorbereitet**, während The Machine daran arbeitet, oder **Aufgabe** angezeigt. Eine Aufgabe, die erledigt zu sein scheint, weil du schon geantwortet hast oder der Durchlauf sie als erledigt erkannt hat, wird nicht als **Fällig** angezeigt.

## Agenda, Woche oder Monat

- **Agenda** zeigt die einzelnen Tage. Scrolle nach unten zu späteren Tagen oder nach oben zu früheren Tagen beziehungsweise tippe auf **Frühere Tage anzeigen**. Die Ansicht reicht bis zu einer Woche vor dem Verbinden deines Kalenders zurück. Oben wird angezeigt, ab welchem Tag. Sobald der [Verlauf](history.md) geladen ist, reicht sie etwa ein Jahr zurück.
- **Woche** zeigt eine Übersicht von Montag bis Sonntag. Auf dem Handy werden drei Tage angezeigt.
- **Monat** zeigt den ganzen Monat. Auf einem Computer werden bis zu drei Einträge pro Tag angezeigt. Auf dem Handy siehst du Punkte. Tippe darauf, um die Einträge für diesen Tag aufzurufen.

Mit **Heute**, ‹ und › oben wechselst du zwischen Wochen oder Monaten. Deine gewählte Ansicht wird auf diesem Gerät gespeichert.

In der Wochenübersicht stehen Termine zur selben Zeit nebeneinander, sodass jeder gut lesbar bleibt. Die übrigen werden als **+N** angezeigt. Damit öffnest du diesen Tag in der Agenda.

## Eintrag öffnen

Klicke auf eine Zeile, um den Chat zur Aufgabe, das Versprechen, die Reise oder Veranstaltung oder das Meeting zu öffnen. Bei einem Meeting, das du hier nicht ändern kannst, etwa weil es jemand anderem gehört oder Gäste hat, werden die Details angezeigt: wann und wo es stattfindet und wer dabei ist. Personen, die dein Graph kennt, sowie die Organisationen und Projekte, zu denen das Meeting gehört, sind mit ihrer jeweiligen Seite verlinkt. Wenn in der Einladung kein Name steht, wird die Person mit dem Namen angezeigt, den dein Graph für sie kennt, andernfalls mit ihrer Adresse.

Bei einem Meeting mit einer Aufgabe öffnet die Zeile das Meeting. Über die Bezeichnung (**Aufgabe**, **Vorbereitung bereit**) öffnest du die Aufgabe. Auf dem Handy öffnest du das Meeting und tippst unter **Aufgabe** auf die Aufgabe.

Mit **In Google Kalender öffnen** (oder **In Outlook öffnen**) im Menü **⋮** oben rechts öffnest du den Eintrag dort. Beim Anzeigen wird nichts geändert.

Ein für ein Meeting gebuchter Meetingraum wird unter „Wo“ angezeigt, niemals als Person oder in deinem Graph.

Ein Meeting-Link wird mit dem jeweiligen Dienst angezeigt, etwa Zoom, Google Meet oder Teams, oder als **Videoanruf**. Öffne das Meeting, um teilzunehmen.

Dateien, die an eine Google-Kalender-Einladung angehängt sind, werden unter **Dateien** angezeigt. Jede Datei ist mit ihrem Speicherort verlinkt. Deine Machine speichert nur den Titel und den Link, nicht die Datei.

## Reisen und Veranstaltungen

Wenn eine Flug-, Hotel-, Ferienwohnungs-, Zug-, Bus-, Fähr-, Mietwagen-, Taxi- oder Flughafenparkplatzbuchung in deinem Postfach eingeht, fügt deine Machine sie einer Reise hinzu. Buchungen für dieselbe Reise werden zu einer Reise zusammengefasst, unabhängig davon, aus welchem deiner Postfächer sie stammen: die Zugfahrt zum Flughafen, die Flüge, das Auto, die Unterkunft und die Rückfahrt. Buchungen werden zusammengefasst, wenn sich ihre Tage überschneiden oder eine dort endet, wo die nächste beginnt.

Die Reise wird als durchgehender Balken über ihre Tage angezeigt. Öffne sie, um alle Buchungen in zeitlicher Reihenfolge mit Uhrzeiten, Adresse, Buchungscode und Sitzplatz zu sehen.

Tickets für ein Konzert, ein Spiel, ein Festival oder eine Konferenz ergeben jeweils eine Veranstaltung. Angezeigt werden der Veranstaltungsort, der Buchungscode, der Sitzplatz und die Anzahl der Tickets. Eine zweite Bestellung für dieselbe Veranstaltung wird derselben Veranstaltung hinzugefügt. Eine Veranstaltung, die über dein Arbeits-Postfach gebucht wurde, ist geschäftlich, andernfalls privat. Tickets für etwas, das während einer Reise stattfindet, werden stattdessen der Reise hinzugefügt.

Bei einer bevorstehenden Reise weist deine Machine auf fehlende Buchungen hin, etwa mit **Keine Unterkunft für 2 Nächte gebucht** oder dem Hinweis, dass keine Fahrt vom Flughafen zum Hotel gebucht ist. Diese Zeilen sind abgeblendet und mit **Keine Buchung** gekennzeichnet. Bei einer Reise ohne Übernachtungen gibt es keine Hinweise zu Nächten.

- In jeder Zeile steht, von wem die Buchung stammt, zum Beispiel **Von Example Tickets**. Öffne die Zeile, um die entsprechende Mail aufzurufen.
- Wenn aus der Mail eine Aufgabe entstanden ist, etwa die Tickets zu bezahlen, wird sie über **Aufgabe öffnen** angezeigt.
- Bei einer geänderten Buchung wird die Zeile aktualisiert, eine stornierte Buchung wird entfernt. Wenn alle Buchungen storniert sind, wird auch die Reise oder Veranstaltung entfernt.
- Eine Buchung für jemand anderen, etwa der Flug einer Kollegin, den sie an dich weitergeleitet hat, wird nicht zu deinen Reisen hinzugefügt.

Die meisten Bestätigungen enthalten ihre Details in einem Format, das deine Machine ohne KI lesen kann. Bei anderen, etwa weitergeleiteten Mails oder von kleineren Buchungsseiten, liest dein [Modell](model.md) die Mail im Hintergrund, jeweils einige auf einmal. Wenn du dich deinem Nutzungslimit näherst, wartet es. Buchungsmails aus dem Jahr des [Verlaufs](history.md), das deine Machine speichert, werden im Hintergrund gelesen, sobald dieser Verlauf geladen ist.

## Meetingnotizen und Transkript

Die Details eines Meetings bestehen aus zwei Teilen. **Notizen** sind die Zusammenfassung mit Entscheidungen und Aufgaben. Das **Transkript** enthält den gesprochenen Wortlaut. Es ist zunächst eingeklappt und zeigt an, wie lange es ist. Über **Anzeigen** öffnest du es.

Wenn sie nicht geladen werden, versucht die App es etwa eine halbe Minute lang automatisch erneut. Danach tippe auf **Erneut versuchen**.

Für Notizen und Transkript gibt es jeweils **Notizen hinzufügen** oder **Transkript hinzufügen**, **Datei hochladen** für eine Markdown- oder Textdatei sowie **Bearbeiten** und **Entfernen** (zweimal tippen). Was du in den einen Teil einfügst, bleibt dort. Bei einem Meeting, das du ändern kannst, öffnest du die Notizen über **Notizen** unter dem Formular.

Wenn [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md), [Fireflies](fireflies.md) oder [Notion](notion.md) verbunden ist, erscheinen die Notizen des jeweiligen Dienstes unter „Notizen“ und das Transkript unter „Transkript“. Sie sind mit **Von Zoom**, **Von Google Meet**, **Aus Teams**, **Von Granola**, **Von Fireflies** oder **Aus Notion** gekennzeichnet. Sie ersetzen niemals deine eigenen Inhalte. Wenn beides vorhanden ist, wird beides angezeigt.

Notizen können auch im Kalendereintrag des Meetings selbst, nach Beginn des Meetings, oder per Mail von Zoom oder Gemini eingehen. Nach dem Meeting erstellt The Machine daraus nur dann Aufgaben, wenn daraus eindeutige nächste Schritte hervorgehen. Wenn dieselben Notizen auf zwei Wegen eingehen, entsteht nur eine Aufgabe. Als Quelle wird das Meeting angegeben: „Quelle: Notizen aus“ dem Meeting.

Auch Versprechen, die andere in einem Meeting für dich machen, werden berücksichtigt, ebenso in Notizen, die dir ein Teammitglied weiterleitet. Zwei Dinge werden zuerst geprüft: Wenn jemand, mit dem du noch nie zu tun hattest, behauptet, du hättest unbezahlter Arbeit, einem niedrigeren Preis oder einer Zahlung zugestimmt, und wenn jemand darum bittet, etwas an eine Adresse zu schicken, die du noch nie verwendet hast.

Wenn die Notizen oder das Transkript eines Meetings eingehen, schreibt The Machine selbstständig eigene Notizen dazu. Sie sind mit **The Machine mit Kontext** gekennzeichnet. Sie werden neben deinen Notizen und denen der App angezeigt und ersetzen sie nicht.

Die Notizen enthalten eine kurze Zusammenfassung, Entscheidungen und Aufgaben mit den jeweils zuständigen Personen, in der Sprache des Meetings. Außerdem enthalten sie je nach Art des Meetings ein oder zwei zusätzliche Abschnitte, etwa zu Einwänden bei einem Verkaufsgespräch. Damit Namen und Rollen stimmen, liest The Machine das Transkript (andernfalls die Notizen der App), die eingeladenen Personen so, wie dein Graph sie kennt, frühere Meetings mit ihnen und offene Versprechen.

Falsch verstandene Namen aus dem Transkript werden so geschrieben, wie dein Graph sie kennt. Wenn sich The Machine nicht sicher ist, weist sie darauf hin: „Dentrion (wahrscheinlich Deltrian)“. Nicht benannte Sprecherinnen und Sprecher bekommen nur dann einen Namen, wenn klar ist, um wen es sich handelt. Ein im Meeting genannter Beruf oder eine Organisation wird unter **Personen** angezeigt und deinem Graph hinzugefügt.

Unter **Mit dem Deck abgeglichen** stehen Zahlen, Namen oder Fakten, die im Meeting genannt wurden, aber in einer geteilten Datei anders lauten. The Machine gleicht sie mit Dateien ab, die rund um das Meeting mit den Gästen per Mail verschickt wurden, sowie mit passenden eigenen Dokumenten aus [Docs](docs.md), [Notion](notion.md) oder [Obsidian](obsidian.md). Die geprüften Dateien werden genannt.

Der Abgleich läuft einmal pro Meeting auf deinem günstigeren Hintergrundmodell und innerhalb deiner Nutzungslimits. Während die Notizen erstellt werden, steht beim Meeting **Notizen werden geschrieben…**. Wenn das nicht klappt, kannst du es über **Erneut versuchen** noch einmal probieren.

Du kannst sie auch von The Machine hinzufügen lassen. Bitte sie in einer Aufgabe darum, zum Beispiel: „Füge das Transkript zum heutigen Vorstandstreffen hinzu.“ Ein Transkript kommt unter „Transkript“, eine Zusammenfassung unter „Notizen“. Bei einem Meeting mit solchen Inhalten wird im Kalender **Notizen** oder **Transkript** angezeigt.

The Machine liest beides, um Nachfassaufgaben für das Meeting zu finden. Sie sind geschäftlich oder privat, je nachdem, wie das Meeting eingestuft ist, und werden nur dann deinem Team zugeordnet, wenn das Meeting ebenfalls dazugehört.

Ein Meeting lässt sich überall mit diesen Details öffnen, egal, wo du es findest: auf einer Zeitleiste, in einer Nachrichtensuche oder als Quelle einer Aufgabe. Über **Ursprüngliche Einladung** im Menü **⋮** oben rechts wird die Einladung so angezeigt, wie sie eingegangen ist. Auf dem Handy öffnet sie sich in einem eigenen Bildschirm. Tippe oben links auf **Zurück** oder verwende die Zurück-Funktion deines Handys, um zur vorherigen Ansicht zurückzukehren.

## Termin hinzufügen oder ändern

Deinen eigenen Google-Kalender kannst du hier bearbeiten. Outlook und andere Kalender lassen sich nur ansehen. Mit **Neuer Termin** fügst du einen Termin hinzu (auf dem Handy über **+** in der oberen Leiste). Wähle den Kalender, einen Titel und die Uhrzeit aus. Klicke auf einen Termin ohne Gäste in diesem Kalender, um ihn zu ändern oder über **Löschen** zu entfernen (zweimal tippen).

Unter **Ort** werden während der Eingabe Orte vorgeschlagen: zuerst Orte, die du schon verwendet hast, und deine Organisationen, danach Adressen von [OpenStreetMap](https://www.openstreetmap.org), einem kostenlosen Kartendienst. Zur Suche wird nur der von dir eingegebene Text gesendet. Wähle einen Vorschlag aus oder verwende deinen eigenen Text.

Bei einer selbst gehosteten Machine kannst du auch eine eigene Photon-Adresssuche auswählen oder sie deaktivieren: `place_search` in `config.json`.

Über **Einladen** kannst du Personen aus deinem Graph oder beliebige E-Mail-Adressen hinzufügen. Diese Option gibt es nur in deinem eigenen Kalender. Die eingeladenen Personen stehen über der Schaltfläche. Die Schaltfläche zeigt ihre Anzahl an, zum Beispiel **Hinzufügen und 2 einladen**. Google versendet die Einladungen erst, wenn du darauf tippst. Ohne Gäste wird niemand eingeladen oder über Änderungen benachrichtigt.

Eine Aufgabe kann auch eine Änderung vorschlagen, etwa das Hinzufügen einer Abholung. Dabei wird genau angezeigt, was sich ändert. Erst wenn du auf **Hinzufügen**, **Speichern** oder **Löschen** tippst, wird die Änderung vorgenommen.

Noch keine Meetings? Wenn kein Kalender verbunden ist, öffnet **Kalender verbinden** die Verbindungen. Verbinde [Google Kalender](google-calendar.md), [Outlook Calendar](microsoft.md) oder [einen anderen Kalender](other-calendars.md).

## Überschneidungen mit deinem anderen Kalender

Wenn sich ein Arbeitsmeeting mit einem Termin in deinem privaten Kalender überschneidet oder umgekehrt, erstellt The Machine eine Aufgabe zum neueren der beiden Termine. Sie kann eine kurze Nachricht zum Verschieben formulieren oder anbieten, den Termin abzusagen. Es wird nichts versendet, bevor du es bestätigst.

Überschneidet sich ein Termin mit mehreren anderen, gibt es dafür eine Aufgabe. Solange sie offen ist, werden neue Überschneidungen hinzugefügt. Sobald die Aufgabe erledigt oder verworfen ist, wird sie nur dann wieder angezeigt, wenn ein später erstelltes oder geändertes Meeting die Überschneidung verursacht.

Ganztägige, freie und vorläufige Termine zählen nicht. Jede Überschneidung wird nur einmal gemeldet. Auch Googles Arbeitsort, Fokuszeit und Abwesenheitsnotizen zählen nicht. Dasselbe gilt für einen eigenen Zeitblock mit anderen Meetings, etwa einen Bürotag. Nur die einzelnen Meetings darin können sich überschneiden. Ein Zeitblock ohne andere Personen und ohne Meetings, etwa ein Flug, kann sich dagegen mit einem Termin überschneiden, an dem andere Personen beteiligt sind.

Eine geschäftliche Aufgabe weist nur auf einen Konflikt hin, damit dein Team den privaten Termin nie sieht. Nur du siehst, womit er sich überschneidet: zuerst die beiden ersten Termine und danach die Anzahl weiterer Termine. Eine Aufgabe, mit der du nichts gemacht hast, wird automatisch geschlossen, wenn ihre Überschneidung zu einer anderen Aufgabe gehört oder sich als nicht zutreffend herausstellt.

## Gut vorbereitet auf deine Meetings

Vor einem Meeting mit Personen außerhalb deines Unternehmens erstellt The Machine eine Aufgabe: **Vorbereiten auf** das Meeting. Sie enthält ein kurzes Briefing:

- **Wer:** Wer die Personen sind, soweit dein Graph sie kennt, und bei Bedarf Informationen zu ihrem Hintergrund.
- **Organisation:** Was ihr Unternehmen macht, für wen und zu welchem Preis, sofern das für das Meeting wichtig ist.
- **Bisher:** Was ihr besprochen, gefragt und angeboten habt und wo die Dinge stehen. Nach dem Meeting sind diese Nachrichten die Quellen der Aufgabe.
- **Früher vereinbart:**, **Seitdem geändert:** und **Noch offen:** Was bei früheren Meetings mit denselben Personen besprochen wurde. Bei jeder Zeile steht das zugehörige Meeting oder die Nachricht.
- **Offene Versprechen:** Was du oder die anderen noch tun müsst, basierend auf den Versprechen auf deiner Machine.
- **Offene Fragen:** Was noch unbeantwortet ist.
- **Entscheiden oder mitbringen:** Was geklärt oder mitgebracht werden sollte und worauf es den anderen wahrscheinlich ankommt.

Wenn später neue Nachrichten zum Meeting eingehen, werden ihre Inhalte oben unter **Seitdem geändert:** ergänzt. Der übrige Teil des Briefings bleibt bestehen.

Das Briefing erscheint am Morgen eines Arbeitstags: am Tag des Meetings, wenn es nachmittags stattfindet, andernfalls am vorherigen Arbeitstag. Es ist zum Lesen da. Wenn du es gelesen hast, markiere es als **Erledigt**. Ein Versprechen oder eine Frage darin, um die du dich kümmern musst, erhält eine eigene Aufgabe.

Frag im Chat zum Meeting danach oder ergänze dein Wissen. The Machine beantwortet deine Frage oder arbeitet deine Notiz in das Briefing ein, zum Beispiel unter **Entscheiden oder mitbringen**, und lernt daraus. Aus einem Briefing wird nichts versendet.

**Dieses Meeting üben** ist eine frühe Vorschau und standardmäßig deaktiviert. Aktiviere sie über `meeting_practice` in der [Konfigurationsanleitung](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md).

Wenn die Funktion aktiviert ist und ein geschäftliches Briefing Informationen aus früheren Meetings sowie offene Punkte enthält, kannst du **Dieses Meeting üben** auswählen. Bei Bedarf kannst du ein Ziel hinzufügen. Tippe deine Antwort ein oder verwende das Mikrofon. Prüfe den erkannten Text und tippe dann auf **Antworten**. Eine Simulation stellt auf Grundlage des Briefings und deiner Antworten bis zu drei Fragen. Sie weiß nicht, was jemand denkt. Wenn eine lokale Sprachfunktion verfügbar ist, kann sie die Fragen vorlesen, nachdem du das Mikrofon verwendet hast.

Wenn du gerade eine Mail zu einem Meeting geschickt hast, gibt es dafür oft schon eine Aufgabe. Dann wird kein Briefing erstellt. **Dieses Meeting üben** steht stattdessen bis zum Beginn des Meetings in der Aufgabe zur Verfügung und berücksichtigt die Angaben in der Aufgabe und ihren Nachrichten.

Wenn [Live sprechen](talk-live.md) eingerichtet ist, kannst du stattdessen **Per Sprache üben** auswählen und laut üben. Die simulierte Seite spricht zuerst und reagiert auf deine Antworten, bis zu 10 Minuten lang. Ihre Beiträge werden als **Simulation** angezeigt. Gesagtes wird nicht im Chat der Aufgabe gespeichert.

Wähle nach einer Antwort **Feedback ansehen**, um einen übersehenen Ansatzpunkt und eine bessere Antwort zu erhalten, sofern das Briefing genug Informationen dafür enthält. Beim Üben werden deine Einstellungen für Modell und Spracheingabe verwendet. Die Funktion kann nichts genehmigen, keine Nachrichten versenden, keine Versprechen machen und The Machine nichts beibringen. Schließe die Übung, um sie zu verwerfen. Verwende den regulären Chat, wenn du Änderungen behalten möchtest.

Frühere Meetings werden berücksichtigt, wenn mindestens eine Person von außerhalb bei beiden dabei war, unabhängig vom Titel des Meetings und der verwendeten Adresse. The Machine liest die Notizen, die auf deiner Machine vorhanden sind: deine eigenen, die deiner Meeting-App oder Notizen, die dir per Mail geschickt wurden. Falls es keine gibt, liest sie stattdessen das Transkript oder die Notizen im Kalendereintrag. Neuere Notizen zählen mehr. Punkte, die später geklärt wurden, werden nicht mehr als offen angezeigt.

Auch Notizen und Nachrichten aus dem [Verlauf](history.md) werden berücksichtigt. So weiß ein Briefing auch über Meetings Bescheid, die vor deinem Einstieg stattgefunden haben.

Ein geschäftliches Briefing verwendet keine privaten Notizen und keine Inhalte von der Machine einer anderen Person. Der Text bleibt bei dir: Bei einer Übergabe wird er nicht mitgeschickt und kann nicht zur Prüfung weitergeleitet werden. Wenn keine Notizen vorhanden sind, werden diese Zeilen nicht angezeigt.

Das Briefing verwendet Inhalte, die bereits auf deiner Machine vorhanden sind. Bei einem ersten Meeting mit einer Person aus einem Unternehmen liest The Machine außerdem die Startseite der Unternehmenswebsite.

The Machine sucht außerdem kurz im Web nach dem Namen der Person und ihrem Unternehmen. Dafür verwendet sie deine Anmeldung bei ChatGPT oder Claude, wodurch ein kleiner Teil deines jeweiligen Kontingents verbraucht wird. Wenn du in OpenClaw einen Suchanbieter eingerichtet hast, wird dieser verwendet. Ohne Suchanbieter wird nichts gesucht, wenn du einen OpenAI-API-Schlüssel oder ein anderes Modell verwendest. Wenn du nur die Suche über deine Anmeldung deaktivieren möchtest, setze `meeting_prep_signin_search` auf `false` in `config.json`.

An die Suche werden nur der öffentliche Name, der Unternehmensname und die Website der Person übermittelt, niemals deine Nachrichten. Die Suchergebnisse enthalten einen Link und werden 30 Tage lang wiederverwendet. Bei ChatGPT nennt das Modell den Link, aber nichts überprüft ihn. Öffne ihn, bevor du dich auf die Angaben verlässt. Im Chat der Aufgabe wird **Hat im Web gesucht** angezeigt.

So kann ein Briefing für ein erstes Meeting, dem du zugestimmt hast, bereits erstellt werden, bevor ihr euch ausgetauscht habt: mit Informationen zum Unternehmen, dazu, was es für dich bedeutet, und, falls bekannt, zur Person. Wenn nur ein Vorname vorhanden ist, übernimmt The Machine Suchergebnisse nur dann, wenn sie eindeutig auf eine Person hindeuten. Wenn **Arbeitskontakte nachschlagen** deaktiviert ist (Einstellungen, Sicherheit), werden keine Informationen nachgeschlagen oder im Web gesucht.

Für wiederkehrende Meetings wird nur dann ein Briefing erstellt, wenn es seit dem letzten Meeting etwas Neues gibt: eine Nachricht, Notizen oder ein Versprechen. Es fasst die neuen Informationen zusammen, nicht den Inhalt des letzten Briefings. Es wird erst erstellt, wenn der vorherige Termin vorbei ist, und höchstens für zwei wiederkehrende Meetings am Tag.

Für ein Meeting nur mit deinem Team gibt es nur dann ein Briefing, wenn frühere Notizen derselben Meetingreihe (oder desselben Titels, sofern eine entsprechende Person dabei war) einen offenen Punkt für dich enthalten: einen eigenen offenen Schritt, eine an dich gerichtete Frage, eine noch zu treffende Entscheidung oder ein Versprechen von dir. Offene Aufgaben, die nur Kolleginnen und Kollegen betreffen, reichen nicht aus. The Machine sucht nicht nach Informationen über deine Kolleginnen und Kollegen. Wenn möglich, erscheint das Briefing am Morgen des Meetings.

Wenn es nichts Nützliches zu sagen gibt, wird keine Aufgabe erstellt. Für private und abgesagte Meetings gibt es keine Briefings. Wird ein Meeting verschoben, bleibt die Aufgabe bestehen und wird auf die neue Zeit gelegt. Eine verworfene Aufgabe erscheint nicht erneut. Die Aufgabe zu einem abgesagten Meeting wird automatisch geschlossen.

Wenn eine Aktualisierung den Inhalt eines Briefings ändert, werden offene Briefings für noch bevorstehende Meetings einmal in der neuen Form verfasst. Titel, Quellen und Position in deiner Liste bleiben unverändert. Ein Briefing, das du geändert, zurückgestellt oder geschlossen hast, bleibt wie es ist. Dasselbe gilt für ein Briefing zu einem Meeting, das in den nächsten Minuten beginnt.

Die Details eines Meetings zeigen die zugehörige Aufgabe unter **Aufgabe**. Du kannst sie mit einem Tippen im Chat öffnen.
