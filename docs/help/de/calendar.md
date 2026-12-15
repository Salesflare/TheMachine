---
title: Kalender
area: calendar
summary: Die kommende Woche an einem Ort: Besprechungen, fällige Aufgaben, zurückgestellte Aufgaben und Versprechen.
covers: tab:calendar
code: dashboard.html, meeting_notes.py, meeting_writer.py, calendar_clashes.py, meeting_prep.py, trip_notes.py, event_notes.py, bookings.py
order: 1
translated: a3896a015dc23327
---
## Was angezeigt wird

Deine Tage ab heute mit:

- Besprechungen aus den Kalendern, die du verbunden hast,
- Aufgaben, die an diesem Tag fällig sind, und zurückgestellten Aufgaben an dem Tag, an dem sie wieder angezeigt werden,
- Nachfassnachrichten zu übergebenen Aufgaben,
- Versprechen mit einem Datum,
- [Reisen und Veranstaltungen](calendar.md#trips-and-events) aus Buchungs- und Ticket-Mails.

Eine Besprechung in zwei Kalendern wird nur einmal angezeigt. Ein Kalender, den jemand mit dir geteilt hat, zeigt die Termine der Person ausgegraut und mit ihrem Vornamen an. Daraus entstehen nie Aufgaben. Ganztägige und mehrtägige Termine werden an jedem ihrer Tage als ganztägig angezeigt. In der Agenda steht eine Reise an jedem ihrer Tage an erster Stelle. In der Wochen- und Monatsansicht wird sie als durchgehender Balken über ihre Tage angezeigt, zum Beispiel „Reise nach Lissabon“.

Ein gemeinsamer Plan ist ein Versprechen, das mit „Mit“ und dem Namen der anderen Person gekennzeichnet ist. Ein Versprechen zu einer Besprechung an diesem Tag mit derselben Person erscheint in der Zeile der Besprechung.

**Überfällig** steht ganz oben. Bei einer Besprechung mit einer offenen Aufgabe wird angezeigt, ob die **Vorbereitung bereit**, **Wird vorbereitet** oder eine **Aufgabe** verfügbar ist. Eine Aufgabe, die erledigt zu sein scheint, weil du schon geantwortet hast oder ihr Durchlauf ergeben hat, dass sie erledigt ist, wird nicht als **Fällig** angezeigt.

## Agenda, Woche oder Monat

- **Agenda** zeigt jeden Tag einzeln an. Scrolle nach unten zu späteren Tagen oder nach oben (oder wähle **Frühere Tage anzeigen**), um frühere Tage aufzurufen. Sie reicht eine Woche vor den Tag zurück, an dem du deinen Kalender verbunden hast. Oben steht, ab welchem Tag sie angezeigt wird. Sobald der [Verlauf](history.md) geladen ist, reicht sie ungefähr ein Jahr zurück.
- **Woche** zeigt eine Ansicht von Montag bis Sonntag. Auf dem Handy werden drei Tage angezeigt.
- **Monat** zeigt den ganzen Monat. Auf einem Computer werden bis zu drei Termine pro Tag angezeigt. Auf dem Handy siehst du Punkte. Tippe darauf, um die Termine des Tages aufzurufen.

Mit **Heute**, ‹ und › oben wechselst du zwischen Wochen oder Monaten. Die ausgewählte Ansicht wird auf diesem Gerät gespeichert.

In der Wochenansicht werden Termine zur selben Zeit nebeneinander angezeigt, damit sie lesbar bleiben. Die übrigen erscheinen als **+N**. Tippe darauf, um den Tag in der Agenda zu öffnen.

## Etwas öffnen

Klicke auf eine Zeile, um den Chat der Aufgabe, das Versprechen, die Reise oder Veranstaltung oder die Besprechung zu öffnen. Bei einer Besprechung, die du hier nicht ändern kannst, etwa einer Besprechung von jemand anderem oder einer mit Gästen, werden die Details angezeigt: wann und wo sie stattfindet und wer dabei ist. Personen, die dein Graph kennt, sowie Organisationen und Projekte, zu denen die Besprechung gehört, sind mit ihrer jeweiligen Seite verknüpft. Wird eine eingeladene Person ohne Namen angezeigt, erscheint der Name, unter dem dein Graph sie kennt, oder andernfalls ihre Adresse.

Mit **„In Google Calendar öffnen“** (oder **„In Outlook öffnen“**) im Menü **⋮** oben rechts öffnest du den Termin dort. Das Ansehen ändert nichts.

Ein für eine Besprechung gebuchter Besprechungsraum wird unter dem Ort angezeigt, nie als Person oder in deinem Graph.

Ein Besprechungslink wird mit dem Namen des Dienstes angezeigt, etwa Zoom, Google Meet oder Teams, oder als **Videoanruf**. Öffne die Besprechung, um teilzunehmen.

Dateien aus einer Google Calendar-Einladung werden unter **Dateien** angezeigt. Jede ist mit ihrem Speicherort verknüpft. Deine Machine speichert nur den Titel und den Link, nie die Datei.

## Reisen und Veranstaltungen

Wenn eine Flug-, Hotel-, Ferienwohnungs-, Zug-, Bus-, Fähr-, Mietwagen-, Taxi- oder Flughafenparkplatzbuchung in deinem Postfach eingeht, fügt deine Machine sie einer Reise hinzu. Buchungen für dieselbe Reise werden in einer Reise zusammengefasst, egal aus welchem deiner Postfächer sie stammen: die Zugfahrt zum Flughafen, die Flüge, das Auto, die Unterkunft und die Rückreise. Buchungen werden zusammengefasst, wenn sich ihre Tage überschneiden oder eine dort endet, wo die nächste beginnt.

Die Reise wird als durchgehender Balken über ihre Tage angezeigt. Öffne sie, um alle Buchungen in zeitlicher Reihenfolge mit ihren Uhrzeiten, Adressen, Buchungscodes und Sitzplätzen zu sehen.

Tickets für ein Konzert, ein Spiel, ein Festival oder eine Konferenz werden zu einer Veranstaltung zusammengefasst, jeweils eine pro Veranstaltung. Angezeigt werden der Ort, der Buchungscode, der Sitzplatz und die Anzahl der Tickets. Eine zweite Bestellung für dieselbe Veranstaltung wird derselben Veranstaltung hinzugefügt. Eine Veranstaltung, die über dein geschäftliches Postfach gebucht wurde, ist geschäftlich, andernfalls privat. Tickets für etwas, das während einer Reise stattfindet, werden stattdessen der Reise hinzugefügt.

Wenn eine bevorstehende Reise noch Lücken hat, zeigt deine Machine an, was fehlt, zum Beispiel **Keine Unterkunft für 2 Nächte gebucht** oder dass keine Fahrt vom Flughafen zum Hotel gebucht wurde. Diese Zeilen sind ausgegraut und mit **Keine Buchung** gekennzeichnet. Bei einer Reise ohne Unterkunft werden keine fehlenden Übernachtungen angezeigt.

- Jede Zeile nennt die Quelle der Buchung, zum Beispiel **Von Example Tickets**, und öffnet die entsprechende Mail.
- Wenn aus der Mail eine Aufgabe entstanden ist, etwa das Bezahlen der Tickets, wird sie über **Aufgabe öffnen** angezeigt.
- Eine geänderte Buchung aktualisiert ihre Zeile. Eine stornierte Buchung wird entfernt. Wenn alle Buchungen storniert sind, wird auch die Reise oder Veranstaltung entfernt.
- Eine Buchung für jemand anderen, etwa der Flug einer Kollegin oder eines Kollegen, der an dich weitergeleitet wurde, erscheint nicht bei deinen Reisen.

Die meisten Bestätigungen enthalten ihre Details in einem Format, das deine Machine ohne KI lesen kann. Bei Bestätigungen, die dieses Format nicht verwenden, etwa weitergeleiteten Mails oder Mails von einer kleinen Buchungsseite, liest dein [Modell](model.md) die Mail im Hintergrund, einige nach der anderen. Wenn du dich deinem Nutzungslimit näherst, wartet es. Buchungsmails aus dem Jahr des [Verlaufs](history.md), den deine Machine speichert, werden im Hintergrund gelesen, sobald der Verlauf geladen ist.

## Besprechungsnotizen und Transkript

Die Details einer Besprechung bestehen aus zwei Teilen. **Notizen** ist die Zusammenfassung mit Entscheidungen und Aufgaben. **Transkript** enthält wortgetreu, was gesagt wurde. Es ist zunächst eingeklappt und zeigt an, wie lang es ist. Mit **Anzeigen** öffnest du es.

Wenn die Inhalte nicht geladen werden, versucht es etwa eine halbe Minute lang automatisch erneut. Tippe danach auf **Erneut versuchen**.

Für Notizen und Transkript gibt es jeweils **Notizen hinzufügen** oder **Transkript hinzufügen**, **Datei hochladen** für eine Markdown- oder Textdatei sowie **Bearbeiten** und **Entfernen** (zweimal tippen). Was du einem Teil hinzufügst, bleibt dort. Bei einer Besprechung, die du ändern kannst, öffnet **Notizen** unter dem Formular die Notizen.

Wenn [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md), [Fireflies](fireflies.md) oder [Notion](notion.md) verbunden ist, erscheinen die Notizen des Dienstes unter „Notizen“ und das Transkript unter „Transkript“. Sie sind mit **Von Zoom**, **Von Google Meet**, **Aus Teams**, **Von Granola**, **Von Fireflies** oder **Aus Notion** gekennzeichnet. Sie ersetzen nie deine eigenen Inhalte. Wenn beides vorhanden ist, wird beides angezeigt.

Notizen können auch im Kalendereintrag der Besprechung selbst stehen, nach Beginn der Besprechung hinzugefügt oder per Mail von Zoom oder Gemini gesendet werden. Nach Ende der Besprechung erstellt The Machine daraus nur Aufgaben für eindeutig erkennbare nächste Schritte. Wenn dieselben Notizen auf zwei Wegen eingehen, entsteht nur eine Aufgabe. Als Quelle ist die Besprechung angegeben: „Quelle: Notizen aus“ der Besprechung.

Auch Versprechen, die dir in einer Besprechung gemacht werden, zählen, ebenso wie Notizen, die dir eine Teamkollegin oder ein Teamkollege weiterleitet. Zwei Fälle werden zuerst geprüft: wenn jemand, mit dem du bisher nichts zu tun hattest, behauptet, du hättest kostenloser Arbeit, einem niedrigeren Preis oder einer Zahlung zugestimmt, und wenn dich jemand bittet, etwas an eine Adresse zu senden, die du noch nie verwendet hast.

Wenn Notizen oder ein Transkript zu einer Besprechung eingehen, schreibt The Machine automatisch eigene Notizen. Sie sind mit **The Machine mit Kontext** gekennzeichnet. Sie erscheinen neben deinen Notizen und denen der App und ersetzen sie nicht.

Sie enthalten eine kurze Zusammenfassung, Entscheidungen und Aufgaben samt den zuständigen Personen in der Sprache der Besprechung sowie ein oder zwei Abschnitte, die für die jeweilige Art der Besprechung wichtig sind, etwa Einwände bei einem Verkaufsgespräch. Damit Namen und Rollen stimmen, liest The Machine das Transkript (oder, falls keines vorhanden ist, die Notizen der App), die eingeladenen Personen, wie dein Graph sie kennt, frühere Besprechungen mit ihnen und offene Versprechen.

Namen, die im Transkript falsch verstanden wurden, werden so geschrieben, wie dein Graph sie kennt. Wenn The Machine unsicher ist, sagt sie es dazu: „Dentrion (wahrscheinlich Deltrian)“. Personen ohne Namen bekommen nur dann einen Namen, wenn klar ist, wer sie sind. Der im Gespräch genannte Beruf oder die Organisation einer Person erscheint unter **Personen**, und dein Graph merkt sich die Information.

Unter **Mit dem Deck abgeglichen** stehen Zahlen, Namen oder Fakten, die in der Besprechung genannt wurden, aber von einer geteilten Datei abweichen. Geprüft werden Dateien, die rund um die Besprechung per Mail an die Gäste gesendet wurden, sowie deine eigenen passenden Dokumente aus [Docs](docs.md), [Notion](notion.md) oder [Obsidian](obsidian.md). Die geprüften Dateien werden genannt.

Die Prüfung läuft einmal pro Besprechung mit deinem günstigeren Hintergrundmodell und innerhalb deines Nutzungslimits. Während die Notizen geschrieben werden, steht bei der Besprechung **Notizen werden geschrieben…**. Falls das nicht geklappt hat, kannst du es mit **Erneut versuchen** noch einmal versuchen.

Du kannst The Machine auch bitten, Notizen oder ein Transkript hinzuzufügen. Frag in einer Aufgabe danach, zum Beispiel: „Füge dieses Transkript zur heutigen Teambesprechung hinzu.“ Ein Transkript landet unter „Transkript“, eine Zusammenfassung unter „Notizen“. Im Kalender wird bei einer Besprechung mit solchen Inhalten **Notizen** oder **Transkript** angezeigt.

The Machine liest beides, um die Nachfassnachrichten der Besprechung zu erkennen. Sie sind wie die Besprechung geschäftlich oder privat und werden nur dann dem Team zugewiesen, wenn die Besprechung dem Team zugewiesen ist.

Die Details einer Besprechung werden überall angezeigt, wo du sie öffnest: in einer Chronik, in einer Nachrichtensuche oder als Quelle einer Aufgabe. Über **„Ursprüngliche Einladung“** im Menü **⋮** oben rechts siehst du die Einladung so, wie sie eingegangen ist. Auf dem Handy wird sie als eigener Bildschirm geöffnet. Mit **„Zurück“** oben links oder der Zurück-Funktion deines Handys kehrst du zur vorherigen Ansicht zurück.

## Termin hinzufügen oder ändern

Deinen eigenen Google-Kalender kannst du hier ändern. Outlook und andere Kalender lassen sich nur ansehen. Mit **„Neuer Termin“** fügst du einen Termin hinzu (auf dem Handy über **+** in der oberen Leiste): Wähle den Kalender, einen Titel und die Uhrzeit aus. Klicke auf einen Termin ohne Gäste in diesem Kalender, um ihn zu ändern oder mit **„Löschen“** zu entfernen (zweimal tippen).

Unter **Ort** werden während der Eingabe Vorschläge angezeigt: zuerst Orte, die du bereits verwendet hast, und deine Organisationen, danach Adressen von [OpenStreetMap](https://www.openstreetmap.org), einem kostenlosen Kartendienst. Zur Suche werden nur die Wörter gesendet, die du eingibst. Wähle einen Vorschlag aus oder lass deinen eigenen Text stehen.

Über **Einladen** kannst du Personen aus deinem Graph oder eine beliebige E-Mail-Adresse hinzufügen. Das ist nur in deinem eigenen Kalender möglich. Wer eine Einladung erhält, steht über der Schaltfläche. Die Schaltfläche zeigt auch die Anzahl an: **Hinzufügen und 2 einladen**. Google versendet die Einladungen erst, wenn du darauf tippst. Ohne Gäste wird niemand eingeladen oder über Änderungen informiert.

Eine Aufgabe kann ebenfalls eine Änderung vorschlagen, etwa das Hinzufügen einer Abholung. Es wird genau angezeigt, was sich ändert. Erst wenn du **Hinzufügen**, **Speichern** oder **Löschen** auswählst, wird die Änderung vorgenommen.

Noch keine Besprechungen? Wenn du keinen Kalender verbunden hast, öffnet **Kalender verbinden** die Verbindungen. Verbinde dort [Google Kalender](google-calendar.md), [Outlook Calendar](microsoft.md) oder [einen anderen Kalender](other-calendars.md).

## Überschneidungen mit deinem anderen Kalender

Wenn sich eine geschäftliche Besprechung mit etwas in deinem privaten Kalender überschneidet oder umgekehrt, erstellt The Machine eine Aufgabe zur neueren der beiden. Sie kann eine kurze Nachricht verfassen, um den Termin zu verschieben, oder vorschlagen, ihn abzusagen. Nichts wird gesendet, bevor du es bestätigst.

Wenn sich ein Termin mit mehreren anderen überschneidet, wird eine Aufgabe dazu erstellt. Eine neue Überschneidung wird der Aufgabe hinzugefügt, solange sie offen ist. Sobald sie erledigt oder verworfen wurde, wird sie nur durch eine später erstellte oder geänderte Besprechung wieder geöffnet.

Ganztägige, als frei markierte und vorläufige Termine zählen nie. Jede Überschneidung wird nur einmal erfasst. Auch Googles Arbeitsort, Fokuszeit und Abwesenheit zählen nicht. Ebenso wenig zählen eigene Kalenderblöcke mit anderen Besprechungen, etwa ein Bürotag. Nur die Besprechungen innerhalb des Blocks können sich überschneiden. Ein Block ohne andere Personen und ohne Besprechungen, etwa ein Flug, kann sich dagegen mit einem Termin überschneiden, an dem andere Personen teilnehmen.

Eine geschäftliche Aufgabe erwähnt nur den Konflikt, damit dein Team den privaten Termin nie sieht. Nur du siehst, womit sich der Termin überschneidet: die ersten zwei Termine und danach die Anzahl der weiteren. Eine Aufgabe, bei der du nichts unternommen hast, wird automatisch geschlossen, wenn sich ihr Termin mit einer anderen Aufgabe überschneidet oder es sich doch nicht um eine Überschneidung handelte.

## Gut vorbereitet auf deine Besprechungen

Vor einer Besprechung mit Personen von außerhalb deines Unternehmens erstellt The Machine eine Aufgabe: **Vorbereiten auf** die Besprechung. Sie enthält ein kurzes Briefing:

- **Wer:** Wer die Personen sind, basierend auf deinem Graph und mit Informationen zu ihrem Hintergrund, sofern bekannt.
- **Organisation:** Was ihr Unternehmen für wen und zu welchem Preis anbietet, sofern das für die Besprechung wichtig ist.
- **Bisher:** Was besprochen, gefragt und angeboten wurde und wie der aktuelle Stand ist. Nach der Besprechung sind diese Nachrichten die Quellen der Aufgabe.
- **Früher vereinbart:**, **Seitdem geändert:** und **Noch offen:** Was bei früheren Besprechungen mit denselben Personen herauskam. Bei jeder Zeile ist die Besprechung oder Nachricht angegeben, aus der sie stammt.
- **Offene Versprechen:** Was du oder die anderen noch schulden, basierend auf den Versprechen auf deiner Machine.
- **Offene Fragen:** Was noch unbeantwortet ist.
- **Entscheiden oder mitbringen:** Was noch geklärt oder mitgebracht werden muss und was die anderen wahrscheinlich interessiert.

Das Briefing erscheint am Morgen eines Arbeitstags: am Besprechungstag selbst, wenn die Besprechung am Nachmittag stattfindet, andernfalls am vorherigen Arbeitstag. Es dient zum Lesen. Sobald du es gelesen hast, markierst du es als **Erledigt**. Ein Versprechen oder eine Frage darin, zu dem oder der du etwas tun musst, bekommt eine eigene Aufgabe.

Frag im Chat der Besprechung danach oder ergänze dein Wissen. The Machine antwortet oder baut deine Notiz ins Briefing ein, etwa unter **Entscheiden oder mitbringen**, und merkt sich die Information. Aus einem Briefing wird nichts gesendet.

Frühere Besprechungen zählen, wenn an beiden eine Person von außerhalb teilgenommen hat, egal wie die Besprechungen hießen oder welche Adresse die Person verwendet hat. The Machine liest die Notizen, die deine Machine gespeichert hat: deine eigenen, die deiner Besprechungs-App oder die dir per Mail gesendeten. Wenn es keine solchen Notizen gibt, liest sie das Transkript oder die Notizen im Kalendereintrag. Neuere Notizen zählen mehr. Was später geklärt wurde, wird nicht mehr als offen angezeigt.

Auch Notizen und Nachrichten aus dem [Verlauf](history.md) zählen. So enthält ein Briefing auch Informationen zu Besprechungen, die vor deiner Anmeldung stattgefunden haben.

Ein geschäftliches Briefing berücksichtigt keine privaten Notizen und nichts von der Machine einer anderen Person. Der Inhalt bleibt bei dir: Bei einer Übergabe wird er nicht mitübertragen und kann nicht zur Prüfung weitergegeben werden. Wenn keine Notizen vorhanden sind, fehlen diese Zeilen.

Das Briefing verwendet, was bereits auf deiner Machine steht. Bei einem ersten Treffen mit jemandem aus einem Unternehmen wird außerdem die Startseite der Unternehmenswebsite gelesen.

Zusätzlich sucht The Machine kurz im Web nach dem Namen der Person und ihrem Unternehmen. Verwendet wird der Suchanbieter, den du in OpenClaw eingerichtet hast, andernfalls deine eigene Anmeldung bei ChatGPT oder Claude. Dabei wird ein kleiner Teil des jeweiligen Kontingents verbraucht. Wenn du einen OpenAI-API-Schlüssel oder ein anderes Modell verwendest und keinen Suchanbieter eingerichtet hast, wird nichts gesucht. Wenn du nur die Suche über deine Anmeldung deaktivieren möchtest, setze `meeting_prep_signin_search` auf `false` in `config.json`.

An die Suche werden nur der öffentliche Name, der Unternehmensname und die Website übermittelt, nie deine Nachrichten. Die gefundenen Informationen werden mit einem Link angezeigt und 30 Tage lang wiederverwendet. Bei ChatGPT benennt das Modell den Link, ohne ihn zu überprüfen. Öffne ihn, bevor du dich auf die Angaben verlässt. Im Chat der Aufgabe wird **Hat im Web gesucht** angezeigt.

So kann es zu einer Besprechung, der du zugesagt hast, schon vor eurem ersten Gespräch ein Briefing geben: was das Unternehmen macht, was das für dich bedeutet und, sofern bekannt, wer die Person ist. Wenn nur der Vorname bekannt ist, werden Suchergebnisse nur dann übernommen, wenn sie eindeutig auf eine Person verweisen. Wenn **Arbeitskontakte nachschlagen** deaktiviert ist (Einstellungen, Sicherheit), wird nichts nachgeschlagen oder gesucht.

Für wiederkehrende Besprechungen wird nur dann ein Briefing erstellt, wenn es seit dem letzten Termin etwas Neues gibt: eine Nachricht, Notizen oder ein Versprechen. Es nennt nur die Neuigkeiten, nicht den Inhalt des letzten Briefings. Das Briefing erscheint, sobald der vorherige Termin vorbei ist. Für höchstens zwei wiederkehrende Besprechungen pro Tag wird ein Briefing erstellt.

Für Besprechungen nur mit deinem Team gibt es nur dann ein Briefing, wenn frühere Notizen aus derselben Besprechungsreihe (oder mit demselben Titel, wenn eine davon dazugehört) noch etwas für dich offenlassen: einen eigenen offenen Schritt, eine Frage an dich, eine noch zu treffende Entscheidung oder ein Versprechen von dir. Offene Aufgaben, die nur Kolleginnen oder Kollegen betreffen, reichen dafür nicht aus. The Machine recherchiert nicht zu deinen Kolleginnen und Kollegen. Wenn möglich, erscheint das Briefing am Morgen der Besprechung.

Wenn es nichts Nützliches zu sagen gibt, wird keine Aufgabe erstellt. Für private oder abgesagte Besprechungen gibt es kein Briefing. Wird eine Besprechung verschoben, bleibt ihre Aufgabe bestehen und wird auf die neue Uhrzeit gesetzt. Eine verworfene Aufgabe wird nicht erneut angezeigt. Die Aufgabe einer abgesagten Besprechung wird automatisch geschlossen.

Wenn eine Änderung neue Informationen für ein Briefing enthält, werden offene Briefings zu bevorstehenden Besprechungen einmal neu geschrieben. Titel, Quellen und Position in deiner Liste bleiben unverändert. Briefings, die du geändert, zurückgestellt oder geschlossen hast, bleiben unverändert. Das gilt auch für Briefings zu Besprechungen, die in den nächsten Minuten beginnen.

Die Details einer Besprechung zeigen die dazugehörige Aufgabe unter **Aufgabe**, einen Fingertipp vom Chat entfernt.
