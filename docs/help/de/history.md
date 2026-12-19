---
title: Verlauf
area: connections
summary: Standardmäßig ein Jahr ältere E-Mails, Meetings, Chats und Notion-Seiten oder alles davon: zum Suchen, Lesen und um deine Kontakte besser kennenzulernen. Nie eine Aufgabe.
covers: history
code: machine/app/history.py, machine/store/history.py, machine/store/graph_history.py
keywords: older messages, backfill, archive, past emails, all history, how far back
translated: c246491e3006d55d
---
## Was gespeichert wird

Deine Machine holt etwa ein Jahr ältere E-Mails, Meetings, [Notion](notion.md)-Seiten sowie Nachrichten aus WhatsApp, Slack und Teams ab. Wenn du möchtest, auch mehr (siehe „Wie weit zurück“, weiter unten). Du kannst sie suchen, auch nach Bedeutung. In Threads werden sie angezeigt, und der [Kalender](calendar.md) zeigt vergangene Meetings.

Bei jeder Verbindung unter **Verbindungen** siehst du, wie weit sie zurückreicht, zum Beispiel **Verlauf: zurück bis** November 2025.

## Was zum Graph hinzukommt

Dein [Graph](graph.md) berücksichtigt, wie nah du den Leuten stehst, wann du zuletzt mit ihnen gesprochen hast, wer wen kennt und die Personen und Organisationen selbst. Auch auf der Timeline einer Person oder Organisation ist das zu sehen, damit der letzte Kontakt immer angezeigt wird. Die Antworten deiner Fleet auf die Frage „Wer kennt jemanden?“ berücksichtigen den Verlauf aus Arbeitskonten. Dabei gelten dieselben [Freigaberegeln](sharing-rules.md) wie für neue E-Mails.

Berücksichtigt werden etwa die letzten 13 Monate. Ältere Nachrichten kannst du suchen und lesen.

## Was der Verlauf nie macht

Der Verlauf allein erstellt nie eine Aufgabe oder ein Versprechen, zählt nie als neu, startet nie eine Prüfung und wird nie zu einem Projekt hinzugefügt. Dein privater Verlauf bleibt privat, genau wie private E-Mails.

E-Mails, die älter als einen Monat sind und erst jetzt auftauchen, zählen ebenfalls zum Verlauf, zum Beispiel alte Nachrichten, die du archivierst oder in einen anderen Ordner verschiebst. Aufgaben, die zuvor aus solchen E-Mails erstellt wurden und die du nicht bearbeitet hast, werden einmalig als **Nicht nötig** geschlossen. Einen Tag lang kannst du das mit **Rückgängig** rückgängig machen.

Abgesehen von der Suche nach Bedeutung liest dein KI-Modell den Verlauf an diesen Stellen:

- bei Suchergebnissen, zum Beispiel für eine Frage oder eine Aufgabe, an der gerade gearbeitet wird
- bei E-Mails mit Buchungsdetails, für [Reisen und Veranstaltungen](calendar.md#trips-and-events)
- für ein [Meeting-Briefing](calendar.md#ready-for-your-meetings): Notizen zu früheren Meetings und einige ältere Nachrichten mit den Personen, die du triffst
- in deinen eigenen Nachrichten, um zu lernen, wie du arbeitest. Dazu gehören dauerhafte Entscheidungen, die Gründe dafür, Alternativen und Annahmen, die du genannt hast
- wenn du in [Routinen](routines.md) **Was hat sich geändert?** hinzufügst: ältere E-Mails, die zu neuen E-Mails im selben Postfach passen

## Wann der Verlauf eingelesen wird

Der Vorgang beginnt nach dem ersten Durchsehen deiner Nachrichten. Für jede Verbindung startet er erst, wenn deren erste Woche vergangen ist. Das gilt auch für Verbindungen, die du später hinzufügst. Er läuft langsam im Hintergrund und pausiert, während eine Prüfung oder Synchronisierung läuft, wenn ein Dienst ihn bremst oder wenn deiner Machine der Speicherplatz ausgeht. Neue Nachrichten haben immer Vorrang.

Sobald der Verlauf eines Postfachs eingelesen ist, liest deine Machine die gespeicherten E-Mails noch einmal, um Buchungs- und Ticketdetails zu finden. So werden ältere Buchungen ebenfalls unter [Reisen und Veranstaltungen](calendar.md#trips-and-events) angezeigt. Das läuft genauso langsam und pausiert aus denselben Gründen.

Es werden die Zugriffsrechte verwendet, die für die jeweilige Verbindung bereits gelten. Du musst nichts Neues freigeben.

## Notizen aus deinen eigenen Nachrichten

Sobald der Verlauf und die neuen Nachrichten eines Gmail-Postfachs eingelesen sind, liest deine Machine einmal die E-Mails, die du selbst geschrieben hast, und merkt sich, wie du arbeitest: deine Preise und Bedingungen, wie du Dinge gern erledigst und worum du dich kümmerst.

Auch Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X und andere E-Mails einzulesen sowie ungefähr einmal am Tag neu eingehende Nachrichten von dir auszuwerten, wird gerade getestet: Mit `history_notes_channels` in der [Konfigurationsanleitung](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) kannst du es einschalten.

Die Erkenntnisse findest du unter **Lernen**, **Was ich gelernt habe**. Zu jeder Erkenntnis siehst du, wo und wann du etwas geschrieben hast, sowie deine eigenen Worte. Du kannst sie **Bearbeiten** oder **Entfernen**. Entfernte Erkenntnisse kommen nicht wieder, auch wenn du etwas noch einmal sagst.

- Es zählen nur deine eigenen Worte. Was jemand anderes gefragt hat, sagt nichts darüber aus, wie du arbeitest. Das gilt auch für Reaktionen, Zitate und weitergeleitete Nachrichten.
- Gespeichert wird nur, was Bestand hat: „Ich nehme vor 10 Uhr nie Anrufe an“ bleibt erhalten, „Schick es morgen“ nicht.
- Was du einem Kunden mitgeteilt hast, bleibt bei diesem Kunden. Nur was du deinen eigenen Kolleginnen und Kollegen und niemandem sonst gesagt hast, gilt für alle.
- Was du über dich selbst, dein Produkt oder dein Zuhause sagst, wird als deine eigene Erkenntnis gespeichert, nie unter der Person, der du es gesagt hast. Auf deren Seite steht nur, was sich auf die Person bezieht, etwa ihr Preis oder ihre Bestellung, wenn du sie namentlich erwähnt hast.
- Eingelesen wird, was deine Machine bereits hat. Dafür werden keine Informationen bei Slack, WhatsApp oder einem anderen Dienst angefragt.
- Was du einem Kunden gesagt hast, bleibt auf dessen Graph-Seite. Für alle gilt es nur, wenn du es ausschließlich deinen eigenen Kolleginnen und Kollegen gesagt hast, per E-Mail oder Direktnachricht. Gruppenchats und Slack-Kanäle begründen nie eine Regel für alle. Mehrere Personen bei einem Kunden zählen weiterhin als ein Kunde. Ein Angebot für einen Kunden bleibt diesem Kunden zugeordnet, auch wenn du es einer Kollegin oder einem Kollegen mitgeteilt hast. Aus anderen Gruppenchats wird nur übernommen, was sich auf eine einzelne Person bezieht, zum Beispiel wer eine Aufgabe übernimmt.
- Wenn eine neuere Nachricht von dir etwas ändert, gilt die neuere Nachricht. Die ersetzte Erkenntnis wird aus **Was ich gelernt habe** entfernt. Unter **Änderungen** kannst du sie mit **Rückgängig** wiederherstellen. Eine ältere Nachricht, die erst später eingeht, ersetzt nie etwas Neueres.
- Jede Verbindung wird einzeln ausgewertet, unabhängig davon, in welcher Sprache du schreibst.
- Eine Regel, die du zweimal mit anderen Worten, aus zwei Blickwinkeln oder in Teilen formulierst, etwa ein Ziel und der dazugehörige Zielwert, wird nur einmal gespeichert.
- Wenn eine Notiz sonst nur „er“ oder „sie“ enthalten würde, wird anhand deiner Nachricht ergänzt, um wen es geht, oder die Notiz wird weggelassen.
- Ob etwas beruflich oder privat ist, richtet sich nach dem Grund: Ein Abend, den du für deinen Chor freihältst, ist privat, auch wenn du es einem Kunden gesagt hast. Private Notizen bleiben aus der Arbeit heraus.
- Nie eine Aufgabe, ein Versprechen oder eine Antwort. Was vorbei ist, bleibt vorbei.

Der Vorgang läuft nach dem ersten Durchsehen im Hintergrund. Er wartet, während eine Prüfung läuft oder eine Aufgabe vorbereitet wird, und hält sich wie andere Hintergrundaufgaben an die Grenzen deines Tarifs. Pro Durchlauf verwendet er höchstens 8 kleine Verarbeitungsschritte. Mit `history_notes: false` in der Einstellungsdatei kannst du ihn ausschalten.

## Wie weit zurück

Etwa ein Jahr. Um den Zeitraum für eine Verbindung zu ändern, öffne ihre Karte unter **Verbindungen** und dann **Details**. Wähle **Verlauf** und anschließend **Aus**, **1 Jahr**, **2 Jahre** oder **Alle**. Bei einem längeren Zeitraum wird ab der Stelle weiter eingelesen, an der der Vorgang aufgehört hat. Bei einem kürzeren Zeitraum bleiben bereits eingelesene Nachrichten erhalten. Auf deinem eigenen Computer legt `history_days` in der Einstellungsdatei den Zeitraum für alle Verbindungen fest. Mit 0 schaltest du ihn aus, andernfalls verwendest du `"all"`. Telegram und andere Quellen holen keine älteren Nachrichten ab.

Mit **Alle** wird so weit zurückgegangen, wie es die Quelle zulässt. Das geschieht im selben langsamen Tempo, nach neuen Nachrichten und erst, wenn der erste oder zweite Jahreszeitraum aller anderen Verbindungen eingelesen wurde. Bei einem Postfach mit 100,000 E-Mails dauert es etwa anderthalb Tage und benötigt 0.3 bis 1.5 GB Speicherplatz.

Nachrichten aus LinkedIn und X reichen 90 Tage zurück und werden sehr langsam eingelesen: ein paar kleine Abrufe pro Stunde, nur tagsüber. Wenn die Website sich wehrt, wird einen Tag lang nichts abgerufen, damit dein Konto geschützt bleibt (`social_history_days`, mit 0 schaltest du es aus).
