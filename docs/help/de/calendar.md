---
title: Kalender
area: calendar
summary: Die kommende Woche an einem Ort: Termine, fällige Aufgaben, zurückgestellte Aufgaben und Versprechen.
covers: tab:calendar
code: dashboard.html, meeting_notes.py, meeting_writer.py, machine/meetings/calendar_clashes.py, meeting_prep.py, meeting_rehearsal.py, trip_notes.py, event_notes.py, machine/meetings/bookings.py
order: 1
translated: f652112c343adb18
---
## Was angezeigt wird

Deine Tage ab heute, mit:

- Terminen aus den Kalendern, die du verbunden hast,
- Aufgaben, die an diesem Tag fällig sind, und zurückgestellten Aufgaben an dem Tag, an dem sie wieder auftauchen,
- Nachfassnachrichten zu übergebenen Aufgaben,
- Versprechen mit Datum,
- [Reisen und Veranstaltungen](calendar.md#trips-and-events) aus Buchungs- und Ticketmails.

Ein Termin, der in zwei Kalendern steht, wird nur einmal angezeigt. Ein Kalender, den jemand mit dir geteilt hat, zeigt die Termine der Person dezent mit ihrem Vornamen an. Daraus entstehen nie Aufgaben. Ganztägige und mehrtägige Termine werden an jedem betroffenen Tag als ganztägig angezeigt. Eine Reise steht in der Agenda an jedem ihrer Tage ganz oben. In der Wochen- und Monatsansicht wird sie als durchgehender Balken angezeigt, zum Beispiel „Reise nach Lissabon“.

Ein gemeinsam geschmiedeter Plan ist ein Versprechen. Es ist mit „Mit“ und dem Namen der anderen Person gekennzeichnet. Ein Versprechen zu einem Termin an diesem Tag mit derselben Person steht in der Zeile des Termins.

**Überfällig** steht ganz oben. Bei einem Termin mit einer offenen Aufgabe wird deren Status angezeigt: **Vorbereitung bereit**, **Wird vorbereitet**, während The Machine daran arbeitet, oder **Aufgabe**. Eine Aufgabe, die erledigt zu sein scheint (du hast bereits geantwortet oder ihr Durchlauf hat ergeben, dass sie erledigt ist), wird nicht als **Fällig** angezeigt.

## Agenda, Woche oder Monat

- **Agenda** zeigt jeden Tag einzeln. Scrolle nach unten zu späteren Tagen oder nach oben zu früheren Tagen oder wähle **Frühere Tage anzeigen**. Die Ansicht reicht bis eine Woche vor dem Tag zurück, an dem du deinen Kalender verbunden hast. Oben steht, ab welchem Tag sie beginnt. Sobald der [Verlauf](history.md) verfügbar ist, reicht sie etwa ein Jahr zurück.
- **Woche** zeigt eine Übersicht von Montag bis Sonntag. Auf dem Handy werden drei Tage angezeigt.
- **Monat** zeigt den ganzen Monat. Auf einem Computer werden bis zu drei Einträge pro Tag angezeigt. Auf dem Handy siehst du Punkte. Tippe darauf, um die Einträge des Tages aufzulisten.

Mit **Heute** sowie ‹ und › oben wechselst du zwischen Wochen oder Monaten. Die gewählte Ansicht wird auf diesem Gerät gespeichert.

In der Wochenübersicht stehen Termine zur selben Zeit nebeneinander, bleiben aber gut lesbar. Weitere Termine werden als **+N** angezeigt. Tippe darauf, um den Tag in der Agenda zu öffnen.

## Etwas öffnen

Klicke auf eine Zeile, um den Chat zur Aufgabe, das Versprechen, die Reise oder Veranstaltung oder den Termin zu öffnen. Bei einem Termin, den du hier nicht ändern kannst, etwa weil er jemand anderem gehört oder Gäste hat, werden die Details angezeigt: wann, wo und wer. Personen, die dein Graph kennt, sowie Organisationen und Projekte, zu denen der Termin gehört, sind mit ihrer Seite verknüpft. Wenn eine Einladung keinen Namen für eine Person enthält, wird der Name angezeigt, unter dem dein Graph sie kennt, andernfalls ihre Adresse.

Bei einem Termin mit einer Aufgabe öffnet die Zeile den Termin. Über die Kennzeichnung (**Aufgabe**, **Vorbereitung bereit**) öffnest du die Aufgabe. Auf dem Handy öffnest du den Termin und tippst unter **Aufgabe** auf die Aufgabe.

Mit **In Google Kalender öffnen** (oder **In Outlook öffnen**) im Menü **⋮** oben rechts öffnest du den Termin dort. Beim Ansehen wird nichts geändert.

Ein für einen Termin gebuchter Besprechungsraum wird unter dem Ort angezeigt, nie als Person oder in deinem Graph.

Ein Meeting-Link wird mit dem Namen des Dienstes angezeigt, zum Beispiel Zoom, Google Meet oder Teams, oder als **Videoanruf**. Öffne den Termin, um beizutreten.

Dateien, die an eine Google-Kalender-Einladung angehängt sind, werden unter **Dateien** angezeigt. Jede Datei ist mit ihrem Speicherort verknüpft. Deine Machine speichert nur den Titel und den Link, niemals die Datei.

## Reisen und Veranstaltungen

Wenn eine Flug-, Hotel-, Ferienwohnungs-, Zug-, Bus-, Fähr-, Mietwagen-, Taxi- oder Flughafenparkplatzbuchung in deinem Postfach eingeht, fügt deine Machine sie einer Reise hinzu. Buchungen für dieselbe Reise werden in einer Reise zusammengefasst, auch wenn sie aus verschiedenen Postfächern stammen: der Zug zum Flughafen, die Flüge, das Auto, die Unterkunft und die Rückreise. Buchungen werden zusammengeführt, wenn sich ihre Tage überschneiden oder eine dort endet, wo die nächste beginnt.

Die Reise wird über ihre Tage als durchgehender Balken angezeigt. Öffne sie, um alle Buchungen in zeitlicher Reihenfolge samt Uhrzeit, Adresse, Buchungscode und Sitzplatz zu sehen.

Tickets für ein Konzert, ein Spiel, ein Festival oder eine Konferenz ergeben eine Veranstaltung. Für jede Veranstaltung gibt es einen Eintrag mit Ort, Buchungscode, Sitzplatz und Anzahl der Tickets. Eine zweite Bestellung für dieselbe Veranstaltung wird demselben Eintrag hinzugefügt. Eine Veranstaltung, die über dein geschäftliches Postfach gebucht wurde, ist geschäftlich, andernfalls privat. Tickets für Veranstaltungen während einer Reise werden stattdessen der Reise hinzugefügt.

Bei einer bevorstehenden Reise zeigt deine Machine an, was noch fehlt, zum Beispiel **Keine Unterkunft für 2 Nächte gebucht** oder dass für die Fahrt vom Flughafen zum Hotel nichts gebucht wurde. Diese Zeilen sind dezent dargestellt und mit **Keine Buchung** gekennzeichnet. Bei einer Reise ohne Übernachtungen wird nichts zu Nächten angezeigt.

- In jeder Zeile steht, woher die Buchung stammt, zum Beispiel **Von Example Tickets**. Tippe darauf, um die Mail zu öffnen.
- Wenn aus der Mail eine Aufgabe entstanden ist, zum Beispiel die Tickets zu bezahlen, wird sie über **Aufgabe öffnen** angezeigt.
- Eine geänderte Buchung aktualisiert ihre Zeile, eine stornierte Buchung wird entfernt. Wenn alle Buchungen storniert sind, wird auch die Reise oder Veranstaltung entfernt.
- Eine Buchung für jemand anderen, etwa der Flug einer Kollegin, der an dich weitergeleitet wurde, erscheint nicht in deinen Reisen.

Die meisten Bestätigungen enthalten ihre Angaben in einem Format, das deine Machine ohne KI lesen kann. Bei anderen, etwa weitergeleiteten Mails oder Buchungen über kleine Buchungsseiten, liest dein [Modell](model.md) die Mail im Hintergrund, einige auf einmal. Wenn du dich deinem Nutzungslimit näherst, wartet es. Buchungsmails aus dem Jahr des [Verlaufs](history.md), den deine Machine speichert, werden im Hintergrund gelesen, sobald dieser Verlauf verfügbar ist.

## Besprechungsnotizen und Transkript

Die Details eines Termins bestehen aus zwei Teilen. **Notizen** ist die Zusammenfassung mit Entscheidungen und Aufgaben. **Transkript** enthält wortwörtlich, was gesagt wurde. Es ist zunächst eingeklappt und zeigt an, wie lange es dauert. Über **Anzeigen** öffnest du es.

Wenn die Inhalte nicht geladen werden, versucht die App es etwa eine halbe Minute lang automatisch erneut. Tippe danach auf **Erneut versuchen**.

Für Notizen und Transkript gibt es jeweils **Notizen hinzufügen** oder **Transkript hinzufügen**, **Datei hochladen** für eine Markdown- oder Textdatei, **Bearbeiten** und **Entfernen** (zweimal tippen). Die Inhalte bleiben jeweils in ihrem Bereich. Bei einem Termin, den du ändern kannst, öffnest du sie über **Notizen** unter dem Formular.

Wenn [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md), [Fireflies](fireflies.md) oder [Notion](notion.md) verbunden ist, erscheinen die Notizen des jeweiligen Dienstes unter „Notizen“ und das Transkript unter „Transkript“. Sie sind mit **Von Zoom**, **Von Google Meet**, **Aus Teams**, **Von Granola**, **Von Fireflies** oder **Aus Notion** gekennzeichnet. Sie ersetzen nie deine eigenen Inhalte. Sind beide vorhanden, werden beide angezeigt.

Notizen können auch im Kalendereintrag des Termins selbst enthalten sein, nachdem der Termin begonnen hat, oder per Mail von Zoom oder Gemini eingehen. Nach dem Termin erstellt The Machine daraus nur dann Aufgaben, wenn es klare nächste Schritte gibt. Dieselben Notizen, die auf zwei Wegen eingehen, ergeben eine Aufgabe mit dem Termin als Quelle: „Quelle: Notizen aus“ dem Termin.

Versprechen, die bei einem Termin für dich gemacht werden, werden ebenfalls erfasst, auch in Notizen, die eine Teamkollegin weiterleitet. Zwei Dinge werden zuerst geprüft: wenn jemand, mit dem du noch nie zu tun hattest, behauptet, du hättest unbezahlter Arbeit, einem niedrigeren Preis oder einer Zahlung zugestimmt, und wenn jemand darum bittet, etwas an eine Adresse zu schicken, die du noch nie verwendet hast.

Wenn die Notizen oder das Transkript eines Termins eingehen, schreibt The Machine selbstständig eigene Notizen dazu. Sie sind mit **The Machine mit Kontext** gekennzeichnet. Sie erscheinen neben deinen Notizen und denen der App und ersetzen sie nie.

Die Notizen enthalten eine kurze Zusammenfassung, Entscheidungen und Aufgaben samt zuständiger Person in der Sprache des Termins sowie ein oder zwei Abschnitte, die zum Termin passen, etwa Einwände bei einem Verkaufsgespräch. Damit Namen und Rollen stimmen, liest The Machine das Transkript (andernfalls die Notizen der App), die eingeladenen Personen, wie dein Graph sie kennt, frühere Termine mit ihnen und offene Versprechen.

Namen, die im Transkript falsch verstanden wurden, werden so geschrieben, wie dein Graph sie kennt. Wenn The Machine sich nicht sicher ist, sagt sie es dazu: „Dentrion (wahrscheinlich Deltrian)“. Sprecher ohne Namen bekommen nur dann einen Namen, wenn klar ist, wer sie sind. Ein Beruf oder eine Organisation, die bei dem Termin erwähnt wird, erscheint unter **Personen** und wird von deinem Graph übernommen.

Unter **Mit dem Deck abgeglichen** werden Zahlen, Namen oder Fakten aufgeführt, die beim Termin genannt wurden, aber in einer geteilten Datei anders stehen. Dafür werden Dateien geprüft, die ungefähr zum Termin an Gäste gemailt wurden, sowie deine eigenen passenden Dokumente aus [Docs](docs.md), [Notion](notion.md) oder [Obsidian](obsidian.md). Die geprüften Dateien werden genannt.

Die Prüfung läuft einmal pro Termin mit deinem günstigeren Hintergrundmodell und innerhalb deiner Nutzungslimits. Während die Notizen erstellt werden, steht beim Termin **Notizen werden geschrieben…**. Falls es nicht klappt, kannst du es über **Erneut versuchen** noch einmal probieren.

The Machine kann die Notizen auch hinzufügen. Bitte sie in einer Aufgabe darum, zum Beispiel „Füge dieses Transkript zur heutigen Vorstandssitzung hinzu“. Ein Transkript kommt unter „Transkript“, eine Zusammenfassung unter „Notizen“. Bei einem Termin mit solchen Inhalten werden im Kalender **Notizen** oder **Transkript** angezeigt.

The Machine liest beides, um Nachfassnachrichten zum Termin zu erstellen. Sie sind wie der Termin geschäftlich oder privat und werden nur dann mit deinem Team geteilt, wenn auch der Termin geteilt wird.

Ein Termin lässt sich mit diesen Details überall öffnen, wo du ihn findest: in einer Zeitleiste, in einer Nachrichtensuche oder als Quelle einer Aufgabe. Über **Ursprüngliche Einladung** im Menü **⋮** oben rechts wird die Einladung so angezeigt, wie sie eingegangen ist. Auf dem Handy öffnet sie sich auf einem eigenen Bildschirm. Tippe oben links auf **Zurück** oder nutze die Zurück-Funktion deines Handys, um zur vorherigen Ansicht zurückzukehren.

## Termin hinzufügen oder ändern

Deinen eigenen Google-Kalender kannst du hier ändern. Outlook und andere Kalender sind schreibgeschützt. Über **Neuer Termin** fügst du einen Termin hinzu (auf dem Handy über **+** in der oberen Leiste): Wähle den Kalender, einen Titel und die Uhrzeit aus. Klicke auf einen Termin ohne Gäste in diesem Kalender, um ihn zu ändern oder über **Löschen** zu entfernen (zweimal tippen).

Unter **Ort** werden beim Tippen Orte vorgeschlagen: zuerst Orte, die du schon verwendet hast, und deine Organisationen, dann Adressen von [OpenStreetMap](https://www.openstreetmap.org), einer kostenlosen Karte. Zur Suche werden nur die Wörter gesendet, die du eingibst. Wähle einen Vorschlag aus oder lass deinen eigenen Text stehen.

Über **Einladen** kannst du Personen aus deinem Graph oder beliebige E-Mail-Adressen hinzufügen. Diese Option gibt es nur für deinen eigenen Kalender. Über der Schaltfläche werden die eingeladenen Personen aufgelistet. Die Schaltfläche zeigt ihre Anzahl an: **Hinzufügen und 2 einladen**. Google verschickt die Einladungen erst, wenn du darauf tippst. Ohne Gäste wird niemand eingeladen und erhält auch keine Aktualisierung.

Eine Aufgabe kann ebenfalls eine Änderung vorschlagen, etwa einen Abholtermin. Es wird genau angezeigt, was geändert wird. Erst über **Hinzufügen**, **Speichern** oder **Löschen** wird die Änderung vorgenommen.

Noch keine Termine? Wenn du keinen Kalender verbunden hast, öffnet **Kalender verbinden** die Verbindungen. Verbinde [Google Kalender](google-calendar.md), [Outlook Calendar](microsoft.md) oder [einen anderen Kalender](other-calendars.md).

## Überschneidungen mit deinem anderen Kalender

Wenn sich ein geschäftlicher Termin mit etwas in deinem privaten Kalender überschneidet oder umgekehrt, erstellt The Machine eine Aufgabe zum jeweils neueren der beiden Termine. Sie kann eine kurze Nachricht formulieren, um den Termin zu verschieben, oder anbieten, ihn abzusagen. Nichts wird verschickt, bis du es bestätigst.

Überschneidet sich ein Termin mit mehreren anderen, gibt es dafür eine einzige Aufgabe. Neue Überschneidungen werden hinzugefügt, solange die Aufgabe offen ist. Sobald sie erledigt oder verworfen wurde, wird sie nur durch einen später erstellten oder geänderten Termin erneut angelegt.

Ganztägige, freie und vorläufige Termine werden nie berücksichtigt. Jede Überschneidung wird nur einmal aufgegriffen. Auch der Arbeitsort, die Fokuszeit und die Abwesenheitsnotiz von Google zählen nicht. Ebenso wenig ein eigener Blocker, der andere Termine enthält, etwa ein Bürotag. Nur die darin enthaltenen Termine können sich überschneiden. Ein Blocker ohne andere Personen und ohne Termine darin, etwa ein Flug, kann sich dagegen mit einem Termin überschneiden, an dem andere Personen teilnehmen.

Eine geschäftliche Aufgabe weist nur auf einen Konflikt hin, damit dein Team den privaten Termin nie sieht. Nur du siehst, womit er sich überschneidet: zuerst die beiden ersten Termine, danach die Anzahl der übrigen. Eine Aufgabe, bei der du nichts unternommen hast, wird automatisch geschlossen, wenn die Überschneidung zu einem anderen Aufgabeneintrag gehört oder sich als unbegründet herausstellt.

## Gut vorbereitet auf deine Termine

Vor einem Termin mit Personen außerhalb deines Unternehmens erstellt The Machine eine Aufgabe: **Vorbereitung für** den Termin. Sie enthält eine kurze Zusammenfassung:

- **Wer:** Wer die Personen sind, laut deinem Graph, und, falls bekannt, etwas zu ihrem Hintergrund.
- **Organisation:** Was ihr Unternehmen macht, für wen und zu welchem Preis, sofern das für den Termin wichtig ist.
- **Bisher:** Was ihr besprochen, gefragt und angeboten habt und wie der Stand ist. Diese Nachrichten sind nach dem Termin die Quellen der Aufgabe.
- **Früher vereinbart:**, **Seitdem geändert:** und **Noch offen:** Was bei früheren Terminen mit denselben Personen besprochen wurde. Jede Zeile verweist auf den Termin oder die Nachricht, aus der sie stammt.
- **Offene Versprechen:** Was du oder die anderen noch erfüllen müssen, basierend auf den Versprechen auf deiner Machine.
- **Offene Fragen:** Was noch unbeantwortet ist.
- **Entscheiden oder mitbringen:** Was geklärt oder mitgebracht werden muss und was den anderen wahrscheinlich wichtig ist.

Die Vorbereitung erscheint am Morgen eines Arbeitstags: am selben Tag, wenn der Termin nachmittags stattfindet, andernfalls am vorherigen Arbeitstag. Sie dient zum Lesen: Wenn du sie gelesen hast, markierst du sie als **Erledigt**. Ein Versprechen oder eine Frage darin, um die du dich kümmern musst, bekommt eine eigene Aufgabe.

Frag im Chat des Termins danach oder ergänze dein Wissen. The Machine antwortet oder baut deine Notiz in die Zusammenfassung ein, zum Beispiel unter **Entscheiden oder mitbringen**, und lernt daraus. Aus einer Zusammenfassung wird nichts verschickt.

**Dieses Meeting üben** ist eine frühe Vorschau und standardmäßig ausgeschaltet. Aktiviere sie mit `meeting_practice` in der [Konfigurationsanleitung](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md).

Wenn die Funktion aktiviert ist und eine geschäftliche Zusammenfassung bereits Vorgeschichte und etwas zu klären enthält, wähle **Dieses Meeting üben**. Wenn du möchtest, kannst du ein Ziel hinzufügen. Tippe deine Antwort ein oder nutze das Mikrofon. Prüfe den erkannten Text und tippe dann auf **Antworten**. In einer Simulation werden anhand der Zusammenfassung und deiner Antworten bis zu drei Fragen gestellt. Die Simulation weiß nicht, was jemand denkt. Wenn eine lokale Stimme verfügbar ist, kann sie die Fragen vorlesen, nachdem du das Mikrofon verwendet hast.

Wenn [Live sprechen](talk-live.md) eingerichtet ist, kannst du stattdessen **Per Sprache üben** wählen, um laut zu üben. Die simulierte Person spricht zuerst und reagiert auf deine Antworten. Die Übung dauert bis zu 10 Minuten. Ihre Beiträge werden als **Simulation** angezeigt. Nichts Gesagtes wird im Chat der Aufgabe gespeichert.

Wähle nach einer Antwort **Feedback ansehen**, um einen verpassten Ansatzpunkt und eine bessere Antwort zu erhalten, sofern die Zusammenfassung dafür genügend Informationen enthält. Beim Üben werden deine Modell- und Spracheingabeeinstellungen verwendet. Die Funktion kann nichts bestätigen, keine Nachrichten senden, keine Versprechen machen und The Machine nichts beibringen. Schließe die Übung, um sie zu verwerfen. Nutze den normalen Chat für Änderungen, die du behalten möchtest.

Frühere Termine zählen, wenn an beiden eine Person von außerhalb teilgenommen hat. Dabei ist es egal, wie der Termin hieß und welche Adresse die Person verwendet hat. The Machine liest die gespeicherten Notizen deiner Machine: deine eigenen, die deiner Meeting-App oder Notizen, die dir per Mail zugeschickt wurden. Andernfalls verwendet sie das Transkript oder die Notizen im Kalendereintrag. Neuere Notizen zählen stärker. Ein Punkt, der später geklärt wurde, wird nicht mehr als offen angezeigt.

Auch Notizen und Nachrichten aus dem [Verlauf](history.md) werden berücksichtigt. So weiß die Vorbereitung auch von Terminen, die stattgefunden haben, bevor du angefangen hast.

Für eine geschäftliche Vorbereitung werden keine privaten Notizen und keine Inhalte von der Machine einer anderen Person gelesen. Der Text bleibt bei dir: Bei einer Übergabe wird er nicht mitgeschickt und kann nicht zur Prüfung weitergegeben werden. Wenn keine Notizen vorhanden sind, fehlen diese Zeilen.

Die Vorbereitung verwendet Inhalte, die sich bereits auf deiner Machine befinden. Bei einem ersten Termin mit einer Person eines Unternehmens liest sie außerdem die Startseite der Unternehmenswebsite.

The Machine sucht außerdem kurz im Web nach dem Namen der Person und ihrem Unternehmen. Dafür verwendet sie den Suchanbieter, den du in OpenClaw eingerichtet hast. Andernfalls nutzt sie deine ChatGPT- oder Claude-Anmeldung, was einen kleinen Teil deines Kontingents verbraucht. Wenn du einen OpenAI-API-Schlüssel oder ein anderes Modell, aber keinen Suchanbieter eingerichtet hast, wird nichts gesucht. Um nur die Suche über die Anmeldung auszuschalten, setze `meeting_prep_signin_search` in `config.json` auf `false`.

Bei der Suche werden nur der öffentliche Name, der Unternehmensname und die Website der Person verwendet, niemals deine Nachrichten. Die Suchergebnisse enthalten einen Link und werden 30 Tage lang wiederverwendet. Bei ChatGPT gibt das Modell den Link an, aber nichts überprüft ihn. Öffne ihn, bevor du dich auf die Angaben verlässt. Im Chat der Aufgabe wird **Hat im Web gesucht** angezeigt.

So kann schon vor dem ersten Wort eine Vorbereitung für einen Termin erscheinen, zu dem du zugesagt hast: Sie beschreibt, was das Unternehmen macht, was das für dich bedeutet und, sofern bekannt, wer die Person ist. Ist nur ein Vorname bekannt, übernimmt The Machine Suchergebnisse nur dann, wenn sie eindeutig auf eine Person verweisen. Wenn **Arbeitskontakte nachschlagen** unter „Einstellungen“ und „Sicherheit“ ausgeschaltet ist, wird nichts nachgeschlagen oder gesucht.

Für einen wiederkehrenden Termin wird nur dann eine Vorbereitung erstellt, wenn seit dem letzten Termin etwas passiert ist: eine Nachricht, Notizen oder ein Versprechen. Die Vorbereitung nennt nur die Neuigkeiten, nicht den Inhalt der letzten. Sie erscheint, sobald der vorherige Termin vorbei ist, und höchstens für zwei wiederkehrende Termine pro Tag.

Für einen Termin nur mit deinem eigenen Team gibt es nur dann eine Vorbereitung, wenn frühere Notizen derselben Terminreihe oder mit demselben Titel und einer teilnehmenden Person noch einen Punkt für dich enthalten: einen offenen Schritt von dir, eine an dich gerichtete Frage, eine noch zu treffende Entscheidung oder ein Versprechen von dir. Offene Aufgaben, die nur Kolleginnen oder Kollegen betreffen, lösen keine Vorbereitung aus. Die Vorbereitung sucht nicht nach deinen Kolleginnen und Kollegen und erscheint, wenn möglich, am Morgen des Termins.

Wenn es nichts Nützliches zu sagen gibt, wird keine Aufgabe erstellt. Für private und abgesagte Termine gibt es keine. Bei einer Terminverschiebung bleibt die zugehörige Aufgabe erhalten und wird zur neuen Uhrzeit angezeigt. Eine verworfene Aufgabe erscheint nicht erneut. Die Aufgabe zu einem abgesagten Termin wird automatisch geschlossen.

Wenn eine Aktualisierung den Inhalt einer Vorbereitung ändert, werden offene Vorbereitungen für bevorstehende Termine einmal mit den neuen Informationen erstellt. Titel, Quellen und Position in deiner Liste bleiben gleich. Eine Vorbereitung, die du geändert, zurückgestellt oder geschlossen hast, bleibt unverändert. Das gilt auch für eine Vorbereitung zu einem Termin, der in wenigen Minuten beginnt.

Die Details eines Termins zeigen die zugehörige Aufgabe unter **Aufgabe**. Du kannst sie von dort mit einem Tippen im Chat öffnen.
