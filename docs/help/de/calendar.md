---
title: Kalender
area: calendar
summary: Die kommende Woche auf einen Blick: Meetings, fällige Aufgaben, zurückgestellte Aufgaben und Versprechen.
covers: tab:calendar
code: dashboard.html, machine/meetings/meeting_notes.py, machine/briefings/writer.py, machine/meetings/calendar_clashes.py, machine/briefings/prep.py, machine/briefings/rehearsal.py, machine/knowledge/trip_notes.py, machine/knowledge/event_notes.py, machine/meetings/bookings.py
order: 1
translated: 6d364ba0821a501c
---
## Was angezeigt wird

Deine Tage ab heute mit:

- Meetings aus den Kalendern, die du verbunden hast,
- Aufgaben, die an diesem Tag fällig sind, und zurückgestellten Aufgaben an dem Tag, an dem sie wieder anstehen,
- Nachfragen zu übergebenen Aufgaben,
- Versprechen mit Datum,
- [Reisen und Events](calendar.md#trips-and-events) aus Buchungs- und Ticketmails.

Ein Meeting in zwei Kalendern wird nur einmal angezeigt. Ein Kalender, den jemand mit dir geteilt hat, zeigt die Termine der Person abgeblendet und mit ihrem Vornamen an. Diese Termine werden nie zu einer Aufgabe. Ganztägige und mehrtägige Termine werden an jedem betroffenen Tag als ganztägig angezeigt. Eine Reise steht in der Agenda an jedem ihrer Tage zuerst. In der Wochen- und Monatsansicht erscheint sie als ein Balken über die Reisetage, zum Beispiel „Reise nach Lissabon“.

Ein gemeinsamer Plan ist ein Versprechen, das mit „Mit“ und dem Namen der anderen Person markiert ist. Ein Versprechen zu einem Meeting an diesem Tag mit derselben Person erscheint in der Zeile des Meetings.

**Überfällig** steht an erster Stelle. Bei einem Meeting mit einer offenen Aufgabe wird **Vorbereitung bereit**, **Wird vorbereitet**, während The Machine daran arbeitet, oder **Aufgabe** angezeigt. Eine Aufgabe, die erledigt zu sein scheint (du hast bereits geantwortet oder ein Durchlauf hat sie als erledigt erkannt), wird nicht als **Fällig** angezeigt.

## Agenda, Woche oder Monat

- **Agenda** zeigt die einzelnen Tage. Scrolle nach unten zu späteren Tagen oder nach oben (oder wähle **Frühere Tage anzeigen**) zu früheren Tagen. Die Ansicht reicht bis eine Woche vor dem Verbinden deines Kalenders zurück. Oben steht eine Zeile mit dem Startdatum. Sobald der [Verlauf](history.md) geladen ist, reicht sie etwa ein Jahr zurück.
- **Woche** zeigt eine Übersicht von Montag bis Sonntag. Auf dem Handy werden drei Tage angezeigt.
- **Monat** zeigt den ganzen Monat. Am Computer werden bis zu drei Einträge pro Tag angezeigt, auf dem Handy Punkte. Tippe auf einen Tag, um seine Einträge zu sehen.

Mit **Heute**, ‹ und › oben wechselst du zwischen Wochen oder Monaten. Die gewählte Ansicht wird auf diesem Gerät gespeichert.

In der Wochenübersicht stehen Termine zur selben Zeit nebeneinander, bleiben aber lesbar. Weitere Termine werden als **+N** angezeigt. Tippe darauf, um den Tag in der Agenda zu öffnen.

## Eintrag öffnen

Klicke auf eine Zeile, um den Chat zur Aufgabe, das Versprechen, die Reise oder das Event oder das Meeting zu öffnen. Ein Meeting, das du hier nicht ändern kannst, zum Beispiel das einer anderen Person oder eines mit Gästen, zeigt seine Details: wann, wo und wer. Personen, die dein Graph kennt, sowie die Organisationen und Projekte, zu denen das Meeting gehört, sind mit ihren Seiten verknüpft. Wird eine eingeladene Person ohne Namen angezeigt, erscheint stattdessen der Name, den dein Graph für sie gespeichert hat, oder ihre Adresse.

Bei einem Meeting mit einer Aufgabe öffnet die Zeile das Meeting. Über die Bezeichnung (**Aufgabe**, **Vorbereitung bereit**) öffnest du die Aufgabe. Auf dem Handy öffnest du das Meeting und tippst unter **Aufgabe** auf die Aufgabe.

Über **In Google Calendar öffnen** (oder **In Outlook öffnen**) im Menü **⋮** oben rechts öffnest du den Termin dort. Das Öffnen ändert nichts.

Ein für ein Meeting gebuchter Besprechungsraum wird unter „Wo“ angezeigt, nie als Person oder in deinem Graph.

Ein Meeting-Link wird mit dem jeweiligen Dienst angezeigt, zum Beispiel Zoom, Google Meet oder Teams, oder als **Videoanruf**. Öffne das Meeting, um teilzunehmen.

Dateien, die an eine Google Calendar-Einladung angehängt sind, werden unter **Dateien** angezeigt. Jede Datei ist mit ihrem Speicherort verknüpft. Deine Machine speichert nur den Titel und den Link, nie die Datei.

## Reisen und Events

Wenn eine Flug-, Hotel-, Ferienhaus-, Zug-, Bus-, Fähr-, Mietwagen-, Taxi- oder Flughafenparkplatzbuchung in deinem Postfach eingeht, fügt deine Machine sie einer Reise hinzu. Buchungen für eine Reise werden in einer Reise zusammengefasst, auch wenn sie aus verschiedenen Postfächern stammen: die Zugfahrt zum Flughafen, die Flüge, das Auto, die Unterkunft und die Rückreise. Buchungen werden zusammengefasst, wenn sich ihre Tage überschneiden oder eine direkt an die andere anschließt.

Die Reise wird als ein Balken über ihre Tage angezeigt. Öffne sie, um die einzelnen Buchungen in zeitlicher Reihenfolge mit Uhrzeiten, Adresse, Buchungscode und Sitzplatz zu sehen.

Tickets für ein Konzert, ein Spiel, ein Festival oder eine Konferenz werden zu einem Event pro Veranstaltung. Angezeigt werden der Ort, der Buchungscode, der Sitzplatz und die Anzahl der Tickets. Eine zweite Bestellung für dasselbe Event wird demselben Event hinzugefügt. Ein Event, das über dein Arbeits-Postfach gebucht wurde, ist Arbeit, ansonsten ist es privat. Tickets für etwas, das während einer Reise stattfindet, werden stattdessen der Reise hinzugefügt.

Bei einer bevorstehenden Reise zeigt deine Machine an, was noch fehlt, zum Beispiel **Für 2 Nächte keine Unterkunft gebucht** oder dass für die Fahrt vom Flughafen zum Hotel nichts gebucht ist. Diese Zeilen sind abgeblendet und mit **Keine Buchung** markiert. Bei einer Reise ohne Übernachtungen gibt es keinen Hinweis zu Nächten.

- In jeder Zeile steht, von wem die Buchung stammt, zum Beispiel **Von Example Tickets**. Öffne sie, um die zugehörige Mail aufzurufen.
- Wenn aus der Mail eine Aufgabe entstanden ist, zum Beispiel das Bezahlen der Tickets, öffnet **Aufgabe öffnen** sie.
- Bei einer geänderten Buchung wird die Zeile aktualisiert. Eine stornierte Buchung wird entfernt. Wenn alle Buchungen storniert sind, wird auch die Reise oder das Event entfernt.
- Buchungen für andere Personen, zum Beispiel der weitergeleitete Flug einer Kollegin oder eines Kollegen, erscheinen nicht in deinen Reisen.

Die meisten Bestätigungen enthalten ihre Details in einem Format, das deine Machine ohne KI lesen kann. Bei Buchungen, die das nicht tun, etwa weitergeleiteten Mails oder kleinen Buchungsseiten, liest dein [Modell](model.md) die Mail im Hintergrund, einige auf einmal. In der Nähe deines Nutzungslimits wartet es. Buchungsmails aus dem Jahr des [Verlaufs](history.md), das deine Machine speichert, werden im Hintergrund gelesen, sobald der Verlauf geladen ist.

## Meetingnotizen und Transkript

Die Details eines Meetings bestehen aus zwei Teilen. **Notizen** sind die Zusammenfassung: Entscheidungen und Aufgaben. Das **Transkript** enthält wortwörtlich, was gesagt wurde. Es ist zunächst eingeklappt und zeigt seine Länge an. Mit **Anzeigen** öffnest du es.

Wenn die Inhalte nicht geladen werden, versucht die App es etwa eine halbe Minute lang automatisch erneut. Tippe danach auf **Erneut versuchen**.

Für beide gibt es jeweils **Notizen hinzufügen** oder **Transkript hinzufügen**, **Datei hochladen** für eine Markdown- oder Textdatei, **Bearbeiten** und **Entfernen** (zweimal tippen). Inhalte bleiben jeweils dort, wo du sie hinzugefügt hast. Bei einem Meeting, das du ändern kannst, öffnet **Notizen** unter dem Formular die Notizen.

Wenn [Zoom](zoom.md), [Google Meet](google-meet.md), [Teams](teams.md), [Granola](granola.md), [Fireflies](fireflies.md) oder [Notion](notion.md) verbunden ist, werden die Notizen des jeweiligen Dienstes unter „Notizen“ und das Transkript unter „Transkript“ angezeigt. Sie sind mit **Von Zoom**, **Von Google Meet**, **Aus Teams**, **Von Granola**, **Von Fireflies** oder **Aus Notion** gekennzeichnet. Sie ersetzen nie deine eigenen Inhalte. Wenn beide vorhanden sind, werden beide angezeigt.

Notizen können auch im Kalendereintrag des Meetings selbst stehen, nachdem das Meeting begonnen hat, oder per Mail von Zoom oder Gemini eingehen. Nach dem Meeting erstellt The Machine daraus nur dann Aufgaben, wenn klare nächste Schritte festgehalten sind. Kommen dieselben Notizen auf zwei Wegen an, wird daraus eine Aufgabe mit dem Meeting als Quelle: „Quelle: Notizen aus“ dem Meeting.

Versprechen, die dir in einem Meeting gegeben werden, zählen ebenfalls, auch in Notizen, die ein Teammitglied weiterleitet. Zwei Dinge werden zuerst geprüft: Wenn jemand, mit dem du noch nie zu tun hattest, behauptet, du hättest kostenloser Arbeit, einem niedrigeren Preis oder einer Zahlung zugestimmt, sowie Aufforderungen, etwas an eine Adresse zu senden, die du noch nie verwendet hast.

Wenn Notizen oder ein Transkript zu einem Meeting eingehen, erstellt The Machine automatisch eigene Notizen, gekennzeichnet mit **The Machine mit Kontext**. Sie werden neben deinen und den Notizen der App angezeigt und ersetzen diese nicht.

Sie enthalten eine kurze Zusammenfassung, Entscheidungen und Aufgaben mit den jeweils zuständigen Personen in der Sprache des Meetings. Dazu kommen ein oder zwei Abschnitte, die zur Art des Meetings passen, zum Beispiel Einwände bei einem Verkaufsgespräch. Damit Namen und Rollen stimmen, liest The Machine das Transkript (oder, falls keines vorhanden ist, die Notizen der App), wer laut deinem Graph eingeladen war, frühere Meetings mit diesen Personen und offene Versprechen.

Falsch verstandene Namen aus dem Transkript werden so geschrieben, wie sie in deinem Graph stehen. Wenn sich The Machine nicht sicher ist, sagt sie das dazu: „Dentrion (wahrscheinlich Deltrian)“. Personen, die im Transkript nicht benannt werden, bekommen nur dann einen Namen, wenn klar ist, wer sie sind. Ein Beruf oder eine Organisation, die im Meeting genannt wird, erscheint unter **Personen** und wird von deinem Graph gelernt.

Unter **Mit dem Deck abgeglichen** werden Zahlen, Namen oder Fakten aufgeführt, die im Meeting anders genannt wurden als in einer geteilten Datei. Geprüft werden Dateien, die ungefähr zum Meeting-Zeitpunkt mit den Gästen per Mail verschickt wurden, sowie deine eigenen passenden Dokumente aus [Docs](docs.md), [Notion](notion.md) oder [Obsidian](obsidian.md). Die geprüften Dateien werden benannt.

Die Funktion läuft einmal pro Meeting mit deinem günstigeren Hintergrundmodell und innerhalb deiner Nutzungslimits. Während die Notizen erstellt werden, wird im Meeting **Notizen werden geschrieben…** angezeigt. Falls das nicht klappt, steht **Erneut versuchen** zur Verfügung.

The Machine kann die Notizen auch hinzufügen. Bitte sie in einer Aufgabe darum, zum Beispiel: „Füge dieses Transkript zum heutigen Board-Meeting hinzu.“ Ein Transkript kommt unter „Transkript“, eine Zusammenfassung unter „Notizen“. Bei einem Meeting mit solchen Inhalten wird im Kalender **Notizen** oder **Transkript** angezeigt.

The Machine liest beides, um Nachfassnachrichten zum Meeting zu erstellen. Sie sind wie das Meeting als Arbeit oder privat gekennzeichnet und werden nur dann deinem Team zugewiesen, wenn auch das Meeting deinem Team zugewiesen ist.

Ein Meeting lässt sich überall mit denselben Details öffnen, egal ob du es in einer Chronik, in einer Nachrichtensuche oder als Quelle einer Aufgabe findest. Über **Ursprüngliche Einladung** im Menü **⋮** oben rechts wird die Einladung so angezeigt, wie sie eingegangen ist. Auf dem Handy wird sie als eigener Bildschirm geöffnet. Mit **Zurück** oben links oder der Zurück-Funktion deines Handys kehrst du zur vorherigen Ansicht zurück.

## Ein Event hinzufügen oder ändern

Deinen eigenen Google-Kalender kannst du hier ändern. Outlook und andere Kalender werden nur angezeigt. Mit **Neuer Termin** fügst du einen Termin hinzu (auf dem Handy findest du die Option unter **+** in der oberen Leiste): Wähle den Kalender, einen Titel und die Uhrzeit. Klicke auf einen Termin ohne Gäste in diesem Kalender, um ihn zu ändern oder über **Löschen** zu entfernen (zweimal tippen).

Unter **Wo** werden während der Eingabe Orte vorgeschlagen: zuerst Orte, die du bereits verwendet hast, und deine Organisationen, dann Adressen von [OpenStreetMap](https://www.openstreetmap.org), einer kostenlosen Karte. Nur die eingegebenen Wörter werden zur Suche gesendet. Wähle einen Vorschlag aus oder behalte deinen eigenen Text.

Mit einer selbst gehosteten Machine kannst du auch eine eigene Photon-Adresssuche auswählen oder sie ausschalten: `place_search` in `config.json`.

Mit **Einladen** fügst du Personen aus deinem Graph oder beliebige E-Mail-Adressen hinzu. Die Option gibt es nur in deinem eigenen Kalender. Über der Schaltfläche werden die eingeladenen Personen aufgelistet. Die Schaltfläche zeigt ihre Anzahl an: **Hinzufügen und 2 einladen**. Google verschickt die Einladungen erst, wenn du darauf tippst. Ohne Gäste wird niemand eingeladen oder über Änderungen informiert.

Eine Aufgabe kann ebenfalls eine Änderung vorschlagen, zum Beispiel einen Abholtermin. Sie zeigt genau, was geändert wird. Erst wenn du auf **Hinzufügen**, **Speichern** oder **Löschen** tippst, wird die Änderung vorgenommen.

Noch keine Meetings? Wenn kein Kalender verbunden ist, öffnet **Kalender verbinden** die Verbindungen. Verbinde [Google Kalender](google-calendar.md), [Outlook Calendar](microsoft.md) oder [einen anderen Kalender](other-calendars.md).

## Überschneidungen mit deinem anderen Kalender

Wenn sich ein Arbeitsmeeting mit einem Termin in deinem privaten Kalender überschneidet oder umgekehrt, erstellt The Machine eine Aufgabe zum neueren der beiden Termine. Sie kann einen kurzen Entwurf schreiben, um den Termin zu verschieben, oder vorschlagen, ihn abzusagen. Nichts wird verschickt, bevor du es freigibst.

Überschneidet sich ein Termin mit mehreren anderen, wird eine Aufgabe dazu erstellt. Solange sie offen ist, werden neue Überschneidungen hinzugefügt. Sobald sie erledigt oder verworfen ist, wird sie nur durch ein später erstelltes oder geändertes Meeting wieder geöffnet.

Ganztägige, freie und vorläufige Termine zählen nie. Jede Überschneidung wird nur einmal berücksichtigt. Auch Googles Arbeitsort, Fokuszeit und Abwesenheitsnotizen zählen nicht. Das gilt ebenfalls für einen selbst erstellten Block mit anderen Meetings, zum Beispiel einem Bürotag: Nur die Meetings darin können sich überschneiden. Ein Block ohne andere Personen und ohne Meetings, zum Beispiel ein Flug, kann sich dagegen mit einem Termin überschneiden, an dem andere Personen teilnehmen.

Eine Arbeitsaufgabe weist nur auf einen Konflikt hin, damit dein Team den privaten Termin nie sieht. Nur du siehst, womit er sich überschneidet: zuerst die beiden ersten Termine, danach die Anzahl weiterer Termine. Eine Aufgabe, mit der du nichts gemacht hast, wird automatisch geschlossen, wenn die Überschneidung zu einer anderen Aufgabe gehört oder doch keine Überschneidung war.

## Bereit für deine Meetings

Vor einem Meeting mit Personen außerhalb deines Unternehmens erstellt The Machine eine Aufgabe: **Vorbereiten auf** das Meeting. Sie enthält eine kurze Zusammenfassung:

- **Wer:** Wer die Personen sind, basierend auf deinem Graph. Wenn bekannt, ergänzt The Machine Informationen zu ihrem Hintergrund.
- **Organisation:** Was ihr Unternehmen macht, für wen und zu welchem Preis, wenn das für das Meeting relevant ist.
- **Bisher:** Was ihr besprochen, gefragt und angeboten habt und wie der aktuelle Stand ist. Nach dem Meeting werden die entsprechenden Nachrichten als Quellen der Aufgabe angezeigt.
- **Früher vereinbart:**, **Seitdem geändert:** und **Noch offen:** Was aus früheren Meetings mit denselben Personen hervorgegangen ist. Jede Zeile verweist auf das entsprechende Meeting oder die Nachricht.
- **Offene Versprechen:** Was du oder die anderen Personen noch erledigen müssen, basierend auf den Versprechen auf deiner Machine.
- **Offene Fragen:** Was noch unbeantwortet ist.
- **Entscheiden oder mitbringen:** Was geklärt oder mitgebracht werden muss und was den anderen wahrscheinlich wichtig ist.

Die Aufgabe wird am Morgen eines Arbeitstags erstellt: am Tag des Meetings, wenn es nachmittags stattfindet, andernfalls am vorhergehenden Arbeitstag. Sie ist zum Lesen gedacht. Sobald du sie gelesen hast, wird sie **Erledigt**. Ein Versprechen oder eine Frage, für die etwas getan werden muss, bekommt eine eigene Aufgabe.

Frag im Chat zum Meeting danach oder ergänze, was du weißt. The Machine antwortet oder arbeitet deine Notiz in die Zusammenfassung ein, zum Beispiel unter **Entscheiden oder mitbringen**, und lernt daraus. Aus einer Zusammenfassung wird nichts verschickt.

**Dieses Meeting üben** ist eine frühe Vorschau und standardmäßig deaktiviert. Aktiviere sie über `meeting_practice` in der [Konfigurationsanleitung](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md).

Wenn die Funktion aktiviert ist, kannst du bei einer Arbeitszusammenfassung mit Verlauf und etwas zu klären **Dieses Meeting üben** auswählen. Wenn du möchtest, kannst du ein Ziel hinzufügen. Tippe oder verwende das Mikrofon, prüfe den Text und tippe dann auf **Antworten**. In einer Simulation werden bis zu drei Fragen gestellt, basierend auf der Zusammenfassung und deinen Antworten. Die Simulation weiß nicht, was andere denken. Wenn eine lokale Stimme verfügbar ist, kann sie die Fragen vorlesen, nachdem du das Mikrofon verwendet hast.

Wenn [Live sprechen](talk-live.md) eingerichtet ist, wähle **Per Sprache üben**, um stattdessen laut zu üben. Die simulierte Person spricht zuerst und reagiert auf deine Antworten. Die Übung dauert höchstens 10 Minuten. Ihre Beiträge werden als **Simulation** angezeigt. Gesagtes wird nicht im Aufgabenchat gespeichert.

Wähle nach einer Antwort **Feedback ansehen**, um eine verpasste Gelegenheit und eine bessere Antwort zu erhalten, sofern die Zusammenfassung genügend Informationen dafür enthält. Zum Üben werden deine Modell- und Spracheingabeeinstellungen verwendet. Die Funktion kann nichts freigeben, keine Nachrichten senden, keine Versprechen machen und The Machine nichts beibringen. Schließe die Übung, um sie zu verwerfen. Für Änderungen, die du behalten möchtest, nutze den normalen Chat.

Frühere Meetings werden berücksichtigt, wenn eine Person von außerhalb an beiden teilgenommen hat, unabhängig vom Titel des Meetings und der verwendeten Adresse. The Machine liest die gespeicherten Notizen auf deiner Machine: deine eigenen, die deiner Meeting-App oder Notizen, die dir per Mail zugeschickt wurden. Wenn keine davon vorhanden sind, liest sie das Transkript oder die Notizen im Kalendereintrag. Neuere Inhalte zählen stärker. Ein später geklärter Punkt wird nicht mehr als offen angezeigt.

Auch Notizen und Nachrichten aus dem [Verlauf](history.md) werden berücksichtigt. So kennt die Zusammenfassung auch Meetings von vor deinem Start.

Eine Arbeitszusammenfassung liest keine privaten Notizen und nichts von der Machine einer anderen Person. Der Inhalt bleibt bei dir: Bei einer Übergabe wird er nicht mitgeschickt und kann nicht zur Prüfung weitergegeben werden. Ohne Notizen werden diese Zeilen nicht angezeigt.

Die Zusammenfassung nutzt Informationen, die bereits auf deiner Machine stehen. Bei einem ersten Meeting mit jemandem aus einem Unternehmen liest sie außerdem die Startseite der Unternehmenswebsite.

Zusätzlich wird kurz im Web nach dem Namen und Unternehmen der Person gesucht. Dafür wird dein ChatGPT- oder Claude-Konto verwendet, was einen kleinen Teil des jeweiligen Kontingents verbraucht. Wenn du in OpenClaw einen Suchanbieter eingerichtet hast, wird dieser verwendet. Ohne Suchanbieter wird nichts gesucht, wenn du einen OpenAI-API-Schlüssel oder ein anderes Modell verwendest. Um nur die Suche über das angemeldete Konto auszuschalten, setze `meeting_prep_signin_search` in `config.json` auf `false`.

Bei der Suche werden nur der öffentliche Name, der Unternehmensname und die Website der Person verwendet, niemals deine Nachrichten. Die Suchergebnisse enthalten einen Link und werden 30 Tage lang wiederverwendet. Bei ChatGPT nennt das Modell den Link. Die Angaben werden nicht überprüft. Öffne den Link, bevor du dich auf die Informationen verlässt. Im Aufgabenchat wird **Hat im Web gesucht** angezeigt.

So kann es schon vor dem ersten Austausch eine Zusammenfassung zu einem Meeting geben, zu dem du zugesagt hast: was das Unternehmen macht, was das für dich bedeutet und, wenn bekannt, wer die Person ist. Bei nur einem Vornamen werden Suchergebnisse nur dann übernommen, wenn sie eindeutig auf eine Person hindeuten. Wenn **Arbeitskontakte nachschlagen** deaktiviert ist (Einstellungen, Sicherheit), werden keine Informationen nachgeschlagen oder gesucht.

Für wiederkehrende Meetings wird nur dann eine Zusammenfassung erstellt, wenn seit dem letzten Meeting etwas passiert ist: eine Nachricht, Notizen oder ein Versprechen. Sie enthält die Neuigkeiten, nicht den Inhalt der letzten Zusammenfassung. Sie wird erstellt, sobald das vorherige Meeting beendet ist, und höchstens für zwei wiederkehrende Meetings pro Tag.

Für ein Meeting nur mit deinem Team gibt es nur dann eine Zusammenfassung, wenn frühere Notizen derselben Serie (oder desselben Titels, wenn du an einem davon teilgenommen hast) noch einen Punkt für dich offenlassen: einen eigenen offenen Schritt, eine an dich gerichtete Frage, eine noch zu treffende Entscheidung oder ein Versprechen von dir. Schritte, die nur Kolleginnen oder Kollegen betreffen, führen nicht zu einer Zusammenfassung. Die Funktion sucht keine Informationen über deine Kolleginnen und Kollegen. Die Zusammenfassung erscheint möglichst am Morgen des Meetings.

Wenn es nichts Nützliches zu sagen gibt, wird keine Aufgabe erstellt. Für private und abgelehnte Meetings gibt es keine Zusammenfassung. Wird ein Meeting verschoben, bleibt seine Aufgabe erhalten und wird auf die neue Uhrzeit aktualisiert. Eine verworfene Aufgabe wird nicht erneut erstellt. Die Aufgabe zu einem abgesagten Meeting wird automatisch geschlossen.

Wenn eine Aktualisierung den Inhalt einer Zusammenfassung ändert, werden offene Zusammenfassungen für bevorstehende Meetings einmal in der neuen Form erstellt. Titel, Quellen und Position in deiner Liste bleiben unverändert. Eine Zusammenfassung, die du geändert, zurückgestellt oder geschlossen hast, bleibt unverändert. Das gilt auch für Zusammenfassungen zu Meetings, die in den nächsten Minuten beginnen.

Die Details des Meetings zeigen die zugehörige Aufgabe unter **Aufgabe** an. Tippe darauf, um zum Chat der Aufgabe zu gelangen.
