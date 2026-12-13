---
title: Verlauf
area: connections
summary: Standardmäßig ein Jahr ältere E-Mails, Besprechungen, Chats und Notion-Seiten oder alles davon. Durchsuche und lies sie, um mehr über deine Kontakte zu erfahren. Nie eine Aufgabe.
covers: history
code: machine/app/history.py, machine/store/history.py, machine/store/graph_history.py
keywords: older messages, backfill, archive, past emails, all history, how far back
translated: cfea7be482398132
---
## Was gespeichert wird

Deine Machine importiert etwa ein Jahr ältere E-Mails, Besprechungen, [Notion](notion.md)-Seiten sowie Nachrichten aus WhatsApp, Slack und Teams. Du kannst auch mehr auswählen (siehe „Wie weit zurück“, weiter unten). Die Suche findet diese Inhalte, auch nach ihrer Bedeutung. In Threads werden sie ebenfalls angezeigt und im [Kalender](calendar.md) siehst du vergangene Besprechungen.

Unter **Verbindungen** steht bei jeder Verbindung, wie weit sie zurückreicht, zum Beispiel **Verlauf: zurück bis** November 2025.

## Was zum Graph hinzukommt

Dein [Graph](graph.md) berücksichtigt diese Inhalte: wie eng du mit anderen verbunden bist, wann ihr zuletzt gesprochen habt, wer wen kennt und wer die Personen und Organisationen sind. Auch in der Timeline einer Person oder Organisation werden sie angezeigt, damit der letzte Kontakt immer zu sehen ist. Antworten deiner Fleet auf die Frage „Wer kennt wen?“ berücksichtigen diese Inhalte aus Arbeitskonten. Dabei gelten dieselben [Freigaberegeln](sharing-rules.md) wie für neue E-Mails.

Berücksichtigt werden etwa die letzten 13 Monate. Ältere Verläufe kannst du durchsuchen und lesen.

## Was es nie tut

Es erstellt nie eine Aufgabe oder ein Versprechen, zählt nie als neu, startet nie eine Prüfung und wird nie zu einem Projekt hinzugefügt. Persönlicher Verlauf bleibt persönlich, genau wie persönliche E-Mails.

Abgesehen von der Suche nach Bedeutung liest dein KI-Modell diese Inhalte nur an vier Stellen:

- in den Suchergebnissen, zum Beispiel bei einer Frage von dir oder wenn eine Aufgabe bearbeitet wird
- in E-Mails mit Buchungsdetails, für [Reisen und Veranstaltungen](calendar.md#trips-and-events)
- in einem [Briefing für Besprechungen](calendar.md#ready-for-your-meetings): Notizen zu früheren Besprechungen und einige ältere Nachrichten von den Personen, die du triffst
- in Nachrichten, die du selbst per E-Mail oder Chat geschrieben hast, um zu lernen, wie du arbeitest (siehe „Notizen aus deinen eigenen Nachrichten“ weiter unten)

## Wann es läuft

Der Vorgang beginnt nach dem ersten Durchlauf deiner Nachrichten. Für jede Verbindung startet er erst, wenn die erste Woche eingelesen ist, auch bei einer Verbindung, die du später hinzufügst. Er läuft langsam im Hintergrund und pausiert, während eine Prüfung oder Synchronisierung läuft, wenn ein Dienst um langsameres Arbeiten bittet oder wenn deiner Machine der Speicherplatz ausgeht. Neue Nachrichten haben immer Vorrang.

Sobald der Verlauf eines Postfachs eingelesen ist, liest deine Machine die gespeicherten E-Mails noch einmal nach Buchungs- und Ticketdetails durch. So werden auch ältere Buchungen unter [Reisen und Veranstaltungen](calendar.md#trips-and-events) angezeigt. Das geschieht ebenso langsam und pausiert aus denselben Gründen.

Dabei werden die Zugriffsrechte genutzt, die jede Verbindung bereits hat. Du musst nichts Neues genehmigen.

## Notizen aus deinen eigenen Nachrichten

Sobald der Verlauf eines Gmail-Postfachs und seine neuen Nachrichten eingelesen sind, liest deine Machine einmal die E-Mails durch, die du selbst geschrieben hast, und merkt sich, wie du arbeitest: deine Preise und Bedingungen, wie du Dinge erledigt haben möchtest und worum du dich kümmerst.

Es wird ausprobiert, auch Slack-, Teams-, WhatsApp-, Telegram-, Signal-, LinkedIn-, X- und andere E-Mails zu lesen und ungefähr einmal täglich zu berücksichtigen, was du schreibst, sobald es eingeht. Mit `history_notes_channels` im [Konfigurationshandbuch](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) kannst du das aktivieren.

Die Einträge erscheinen unter **Lernen**, **Was ich gelernt habe**. Bei jedem stehen, wo und wann du es geschrieben hast, und deine eigenen Worte. Du kannst sie **Bearbeiten** oder **Entfernen**. Ein entfernter Eintrag kommt nie wieder, auch dann nicht, wenn du ihn noch einmal erwähnst.

- Es zählen nur deine eigenen Worte. Was jemand anderes gefragt hat, sagt nichts darüber aus, wie du arbeitest. Dasselbe gilt für eine Reaktion, ein Zitat oder eine weitergeleitete Nachricht.
- Gespeichert wird nur, was dauerhaft gilt: „Ich nehme vor 10 Uhr nie Anrufe an“ bleibt erhalten, „Schick es morgen“ nicht.
- Was du einem Kunden gesagt hast, gilt nur für diesen Kunden. Nur was du ausschließlich deinen eigenen Kollegen gesagt hast, gilt für alle.
- Gelesen wird, was deine Machine bereits hat. Dafür werden keine Daten bei Slack, WhatsApp oder einem anderen Dienst abgefragt.
- Was du einem Kunden gesagt hast, bleibt auf dessen Graph-Seite. Für alle gilt es nur, wenn du es ausschließlich deinen eigenen Kollegen gesagt hast, per E-Mail oder Direktnachricht. Gruppenchats und Slack-Kanäle begründen nie eine Regel für alle. Mehrere Personen bei einem Kunden zählen weiterhin als ein Kunde. Ein Geschäft für einen Kunden bleibt diesem zugeordnet, auch wenn du einem Kollegen davon erzählt hast. Aus anderen Gruppenchats wird nur gespeichert, was sich auf eine Person bezieht, zum Beispiel wer eine Aufgabe übernimmt.
- Wenn eine neuere Nachricht von dir etwas ändert, gilt die neuere. Was dadurch ersetzt wird, verschwindet aus „Was ich gelernt habe“. Unter **Änderungen** kannst du es mit **Rückgängig** wiederherstellen. Eine ältere Nachricht, die später eingeht, ersetzt nie etwas Neueres.
- Jede Verbindung wird separat verarbeitet, in allen Sprachen, in denen du schreibst.
- Eine Regel, die du zweimal mit anderen Worten, aus zwei Blickwinkeln oder in Teilen geschrieben hast (zum Beispiel ein Ziel und sein Zielwert), wird nur einmal gespeichert.
- Bei einer Notiz, die sonst nur „er“ oder „sie“ sagen würde, wird aus deiner Nachricht ergänzt, um wen es geht. Andernfalls wird die Notiz weggelassen.
- Ob etwas beruflich oder persönlich ist, richtet sich danach, warum es so ist: Ein Abend, den du für deinen Chor freihältst, ist persönlich, auch wenn du es einem Kunden gesagt hast. Persönliche Notizen bleiben aus der Arbeit heraus.
- Nie eine Aufgabe, ein Versprechen oder eine Antwort. Was vorbei ist, bleibt vorbei.

Der Vorgang läuft nach dem ersten Durchlauf im Hintergrund. Er wartet, während eine Prüfung oder Aufgabe vorbereitet wird, berücksichtigt wie andere Hintergrundvorgänge die Grenzen deines Tarifs und verwendet pro Durchlauf höchstens 8 kleine Verarbeitungsschritte. Mit `history_notes: false` in der Einstellungsdatei kannst du ihn ausschalten.

## Wie weit zurück

Etwa ein Jahr. Um den Zeitraum für eine Verbindung zu ändern, öffne ihre Karte unter **Verbindungen**, dann **Details** und wähle **Verlauf**: **Aus**, **1 Jahr**, **2 Jahre** oder **Alle**. Bei einem längeren Zeitraum wird ab der Stelle weitergemacht, an der der Vorgang aufgehört hat. Bei einem kürzeren Zeitraum bleiben bereits importierte Inhalte erhalten. Auf deinem eigenen Computer gilt `history_days` in der Einstellungsdatei für alle Verbindungen. Mit 0 wird der Verlauf ausgeschaltet, oder du verwendest `"all"`. Telegram und andere Quellen importieren keine älteren Verläufe.

**Alle** reicht so weit zurück, wie es die Quelle erlaubt. Der Vorgang läuft ebenso langsam und beginnt erst nach neuen Nachrichten und nachdem bei jeder anderen Verbindung das erste oder zweite Jahr eingelesen wurde. Bei einem Postfach mit 100,000 E-Mails dauert es etwa eineinhalb Tage und benötigt 0.3 bis 1.5 GB Speicherplatz.

Nachrichten von LinkedIn und X reichen 90 Tage zurück. Sie werden sehr langsam gelesen: einige wenige kleine Lesevorgänge pro Stunde, nur tagsüber. Wenn die Website den Zugriff einschränkt, wird einen Tag lang nichts gelesen, damit dein Konto geschützt bleibt (`social_history_days`; mit 0 wird der Vorgang ausgeschaltet).
