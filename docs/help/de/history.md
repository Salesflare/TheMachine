---
title: Verlauf
area: connections
summary: Standardmäßig ein Jahr ältere E-Mails, Meetings, Chats und Notion-Seiten, oder alles davon. Durchsuche und lies sie, um deine Kontakte besser kennenzulernen. Niemals eine Aufgabe.
covers: history
code: machine/app/history.py, machine/store/history.py, machine/store/graph_history.py
keywords: older messages, backfill, archive, past emails, all history, how far back
translated: 84c4557052fc89d5
---
## Was gespeichert wird

Deine Machine importiert etwa ein Jahr ältere E-Mails, Meetings, [Notion](notion.md)-Seiten sowie Nachrichten aus WhatsApp, Slack und Teams. Wenn du es auswählst, importiert sie auch mehr (siehe „Wie weit zurück“, weiter unten). Über die Suche findest du diese Inhalte auch nach ihrer Bedeutung. Threads zeigen sie ebenfalls an, und der [Kalender](calendar.md) zeigt vergangene Meetings.

Bei jeder Verbindung unter **Verbindungen** steht, wie weit zurück sie reicht, zum Beispiel **Verlauf: bis zurück zu** November 2025.

## Was zum Graph hinzukommt

Dein [Graph](graph.md) berücksichtigt diese Inhalte: wie nah du anderen Personen stehst, wann du zuletzt mit ihnen gesprochen hast, wer wen kennt und wer die Personen und Organisationen sind. Auch die Timeline einer Person oder Organisation zeigt diese Inhalte an, damit der letzte Kontakt immer zu sehen ist. Die Antworten deiner Fleet auf die Frage „Wer kennt jemanden?“ berücksichtigen die Inhalte aus Arbeitskonten. Dabei gelten dieselben [Freigaberegeln](sharing-rules.md) wie für neue E-Mails.

Berücksichtigt werden etwa die letzten 13 Monate. Ältere Inhalte kannst du durchsuchen und lesen.

## Was nie passiert

Die Inhalte werden nie zu einer Aufgabe oder einem Versprechen, gelten nie als neu, starten nie eine Prüfung und werden keinem Projekt hinzugefügt. Persönlicher Verlauf bleibt persönlich, genau wie persönliche E-Mails.

Abgesehen von der Suche nach Bedeutung liest dein KI-Modell diese Inhalte nur an vier Stellen:

- in den Ergebnissen einer Suche, zum Beispiel zu einer Frage von dir oder zu einer Aufgabe, die gerade bearbeitet wird
- in E-Mails mit Buchungsdetails, für [Reisen und Veranstaltungen](calendar.md#trips-and-events)
- in einem [Meeting-Briefing](calendar.md#ready-for-your-meetings): Notizen zu früheren Meetings und einige ältere Nachrichten von den Personen, die du triffst
- in den E-Mails, die du selbst geschrieben hast, um zu lernen, wie du arbeitest (siehe „Notizen aus deinen eigenen Nachrichten“ weiter unten)

## Wann es läuft

Der Import beginnt nach dem ersten Durchsehen deiner Nachrichten. Bei jeder Verbindung beginnt er erst, wenn deren erste Woche importiert wurde. Das gilt auch für Verbindungen, die du später hinzufügst. Der Import läuft langsam im Hintergrund und pausiert, solange eine Prüfung oder Synchronisierung läuft, ein Dienst darum bittet, langsamer zu machen, oder auf deiner Machine der Speicherplatz knapp ist. Neue Nachrichten haben immer Vorrang.

Sobald der Verlauf eines Postfachs importiert ist, liest deine Machine die gespeicherten E-Mails noch einmal, um Buchungs- und Ticketdetails zu finden. So erscheinen auch ältere Buchungen unter [Reisen und Veranstaltungen](calendar.md#trips-and-events). Dieser Vorgang läuft genauso langsam und pausiert aus denselben Gründen.

Verwendet werden die Berechtigungen, die jede Verbindung bereits hat. Du musst nichts Neues freigeben.

## Notizen aus deinen eigenen Nachrichten

Sobald der Verlauf und die neuen Nachrichten eines Gmail-Postfachs importiert sind, liest deine Machine einmal die E-Mails, die du selbst geschrieben hast, und merkt sich, wie du arbeitest: deine Preise und Bedingungen, wie du Dinge erledigt haben möchtest und wofür du zuständig bist.

Es wird ausprobiert, auch Slack-, Teams-, WhatsApp-, Telegram-, Signal-, LinkedIn-, X- und andere Nachrichten zu lesen sowie etwa einmal täglich neue Nachrichten, die du schreibst: Mit `history_notes_channels` in der [Konfigurationsanleitung](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) kannst du das aktivieren.

Die Notizen erscheinen unter **Lernen**, **Was ich gelernt habe**. Jede enthält, wo und wann du etwas geschrieben hast, sowie deine eigenen Worte. Du kannst sie **Bearbeiten** oder **Entfernen**. Entfernte Notizen kommen nie wieder, auch wenn du etwas erneut sagst.

- Es zählen nur deine eigenen Worte. Was jemand anderes gefragt hat, sagt nicht aus, wie du arbeitest. Dasselbe gilt für eine Reaktion, ein Zitat oder eine weitergeleitete Nachricht.
- Gespeichert wird nur, was langfristig gilt: „Ich nehme nie vor 10 Uhr Anrufe entgegen“ bleibt erhalten, „schick es morgen“ nicht.
- Was du einem einzelnen Kunden gesagt hast, gilt nur für diesen Kunden. Nur was du deinen eigenen Kolleginnen und Kollegen gesagt hast und sonst niemandem, gilt für alle.
- Was du über dich selbst, dein Produkt oder dein Zuhause sagst, wird als deine eigene Notiz gespeichert, unter „Was ich gelernt habe“, niemals unter der Person, zu der du es gesagt hast. Auf deren Seite steht nur, was sie betrifft, zum Beispiel ihr Preis oder ihre Bestellung, wenn du sie namentlich erwähnt hast.
- Gelesen wird nur, was deine Machine bereits gespeichert hat. Dafür werden keine Informationen von Slack, WhatsApp oder anderen Diensten angefragt.
- Was du einem einzelnen Kunden gesagt hast, bleibt auf dessen Graph-Seite. Für alle gilt es nur, wenn du es ausschließlich deinen eigenen Kolleginnen und Kollegen gesagt hast, per E-Mail oder Direktnachricht. Gruppenchats und Slack-Kanäle legen nie eine Regel für alle fest. Mehrere Personen bei einem Kunden gelten weiterhin als ein Kunde. Ein Angebot für einen Kunden bleibt auch dann nur für diesen Kunden bestimmt, wenn du es einer Kollegin oder einem Kollegen gesagt hast. Aus anderen Gruppenchats wird nur gespeichert, was sich auf eine einzelne Person bezieht, zum Beispiel, wer eine Aufgabe übernimmt.
- Wenn eine neuere Nachricht von dir etwas ändert, gilt die neuere Nachricht. Was sie ersetzt, wird aus „Was ich gelernt habe“ entfernt. Unter **Änderungen** kannst du es **Rückgängig** machen. Eine ältere Nachricht, die später importiert wird, ersetzt nie eine neuere.
- Jede Verbindung wird einzeln verarbeitet, unabhängig davon, in welcher Sprache du schreibst.
- Eine Regel, die du zweimal mit anderen Worten, aus zwei Blickwinkeln oder in Teilen (zum Beispiel ein Ziel und dessen Sollwert) geschrieben hast, wird nur einmal gespeichert.
- Wenn eine Notiz sonst nur „er“ oder „sie“ enthalten würde, wird anhand deiner Nachricht ergänzt, um wen es geht, oder die Notiz wird ausgelassen.
- Ob etwas beruflich oder privat ist, richtet sich danach, warum es so ist: Ein Abend, den du für deinen Chor freihältst, ist privat, auch wenn du das einem Kunden gesagt hast. Private Notizen werden nicht für die Arbeit verwendet.
- Niemals eine Aufgabe, ein Versprechen oder eine Antwort. Was vorbei ist, bleibt vorbei.

Der Vorgang läuft nach dem ersten Durchsehen im Hintergrund. Er wartet, solange eine Prüfung läuft oder eine Aufgabe vorbereitet wird, hält wie andere Hintergrundarbeiten die Grenzen deines Tarifs ein und verwendet pro Durchlauf höchstens 8 kleine Arbeitsschritte. Mit `history_notes: false` in der Einstellungsdatei kannst du ihn ausschalten.

## Wie weit zurück

Etwa ein Jahr. Um das für eine einzelne Verbindung zu ändern, öffne deren Karte unter **Verbindungen**, dann **Details**, und wähle **Verlauf**: **Aus**, **1 Jahr**, **2 Jahre** oder **Alle**. Bei einem längeren Zeitraum wird ab der Stelle weitergemacht, an der der Import aufgehört hat. Bei einem kürzeren Zeitraum bleiben die bereits importierten Inhalte erhalten. Auf deinem eigenen Computer legst du mit `history_days` in der Einstellungsdatei den Zeitraum für alle Verbindungen fest (0 schaltet ihn aus, oder `"all"`). Telegram und andere Quellen importieren keinen älteren Verlauf.

**Alle** reicht so weit zurück, wie die Quelle es zulässt, und läuft genauso langsam. Neue Nachrichten werden zuerst verarbeitet. Außerdem beginnt der Import erst, wenn bei jeder anderen Verbindung das erste oder zweite Jahr importiert wurde. Ein Postfach mit 100.000 E-Mails braucht etwa anderthalb Tage und 0,3 bis 1,5 GB Speicherplatz auf der Festplatte.

LinkedIn- und X-Nachrichten reichen 90 Tage zurück und werden sehr langsam gelesen: ein paar kleine Lesevorgänge pro Stunde, nur tagsüber. Wenn die Website sich dagegen wehrt, wird einen Tag lang nichts gelesen, damit dein Konto sicher bleibt (`social_history_days`, 0 schaltet es aus).
