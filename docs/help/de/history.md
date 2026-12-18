---
title: Verlauf
area: connections
summary: Standardmäßig ein Jahr ältere Mails, Besprechungen, Chats und Notion-Seiten oder alles davon. Durchsuchen, lesen und mehr über deine Kontakte erfahren. Niemals eine Aufgabe.
covers: history
code: machine/app/history.py, machine/store/history.py, machine/store/graph_history.py
keywords: older messages, backfill, archive, past emails, all history, how far back
translated: 18f25c02a31809b0
---
## Was gespeichert wird

Deine Machine übernimmt etwa ein Jahr ältere E-Mails, Besprechungen, [Notion](notion.md)-Seiten sowie Nachrichten aus WhatsApp, Slack und Teams. Du kannst auch mehr auswählen (siehe „Wie weit zurück“, weiter unten). Über die Suche findest du sie, auch nach Bedeutung. In Threads werden sie ebenfalls angezeigt und im [Kalender](calendar.md) siehst du vergangene Besprechungen.

Bei jeder Verbindung unter **Verbindungen** steht, wie weit sie zurückreicht, zum Beispiel **Verlauf: zurück bis** November 2025.

## Was zum Graph hinzukommt

Dein [Graph](graph.md) berücksichtigt diese Informationen: wie eng deine Kontakte sind, wann du zuletzt mit ihnen gesprochen hast, wer wen kennt sowie die Personen und Organisationen selbst. Auch die Timeline einer Person oder Organisation zeigt sie an, damit immer sichtbar ist, wann zuletzt Kontakt bestand. Die Antworten deiner Fleet auf die Frage „Wer kennt wen?“ greifen auf Informationen aus Arbeitskonten zurück. Dabei gelten dieselben [Freigaberegeln](sharing-rules.md) wie für neue Mails.

Berücksichtigt werden etwa die letzten 13 Monate. Ältere Informationen kannst du durchsuchen und lesen.

## Was niemals passiert

Es wird niemals eine Aufgabe oder ein Versprechen daraus erstellt. Die Informationen zählen nie als neu, lösen nie eine Prüfung aus und werden keinem Projekt hinzugefügt. Persönlicher Verlauf bleibt persönlich, genau wie persönliche Mails.

Auch Mails, die älter als einen Monat sind und erst jetzt auftauchen, zählen als Verlauf. Das gilt zum Beispiel für alte Nachrichten, die du archivierst oder in einen anderen Ordner verschiebst.

Abgesehen von der Suche nach Bedeutung liest dein KI-Modell diese Informationen nur an vier Stellen:

- in Suchergebnissen, zum Beispiel bei einer Frage von dir oder während eine Aufgabe bearbeitet wird
- in Mails mit Buchungsdetails für [Reisen und Veranstaltungen](calendar.md#trips-and-events)
- in einem [Briefing für Besprechungen](calendar.md#ready-for-your-meetings): Notizen aus früheren Besprechungen und einige ältere Nachrichten mit den Personen, die du triffst
- in den Mails, die du selbst geschrieben hast, um zu lernen, wie du arbeitest (siehe „Notizen aus deinen eigenen Nachrichten“ weiter unten)

## Wann es läuft

Der Vorgang beginnt nach dem ersten Durchsehen deiner Nachrichten. Für jede Verbindung startet er erst, wenn deren erste Woche eingelesen wurde. Das gilt auch für Verbindungen, die du später hinzufügst. Er läuft langsam im Hintergrund und hält an, solange eine Prüfung oder Synchronisierung läuft, ein Dienst ihn bremst oder deiner Machine der Speicherplatz ausgeht. Neue Nachrichten haben immer Vorrang.

Sobald der Verlauf eines Postfachs eingelesen ist, liest deine Machine die gespeicherten Mails noch einmal, um Buchungs- und Ticketdetails zu finden. So werden auch ältere Buchungen unter [Reisen und Veranstaltungen](calendar.md#trips-and-events) angezeigt. Dieser Vorgang läuft genauso langsam und hält aus denselben Gründen an.

Verwendet werden die Berechtigungen, die jede Verbindung bereits hat. Du musst nichts Neues freigeben.

## Notizen aus deinen eigenen Nachrichten

Sobald der Verlauf und die neuen Nachrichten eines Gmail-Postfachs eingelesen sind, liest deine Machine einmal die Mails, die du selbst geschrieben hast, und merkt sich, wie du arbeitest: deine Preise und Bedingungen, wie du Dinge erledigt haben möchtest und wofür du zuständig bist.

Auch Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X und andere Mails einzulesen sowie deine neuen Nachrichten etwa einmal täglich auszuwerten, wird gerade getestet: Mit `history_notes_channels` in der [Konfigurationsanleitung](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) schaltest du die Funktion ein.

Die Einträge erscheinen unter **Lernen**, **Was ich gelernt habe**. Bei jedem steht, wo und wann du es geschrieben hast, zusammen mit deinen eigenen Worten. Du kannst jeden Eintrag **Bearbeiten** oder **Entfernen**. Entfernte Einträge kommen nie wieder, auch wenn du sie noch einmal erwähnst.

- Es zählen nur deine eigenen Worte. Was jemand anderes gefragt hat, sagt nichts darüber aus, wie du arbeitest. Dasselbe gilt für eine Reaktion, ein Zitat oder eine weitergeleitete Nachricht.
- Gespeichert wird nur, was dauerhaft gilt: „Ich nehme nie vor 10 Uhr Anrufe an“ bleibt erhalten, „Schick es morgen“ nicht.
- Was du einem Kunden gesagt hast, bleibt bei diesem Kunden. Nur was du deinen eigenen Kollegen und sonst niemandem gesagt hast, gilt für alle.
- Was du über dich selbst, dein Produkt oder dein Zuhause sagst, wird als deine Information gespeichert, unter „Was ich gelernt habe“, niemals unter der Person, der du es gesagt hast. Auf deren Seite stehen nur Informationen über sie, zum Beispiel ihr Preis oder ihre Bestellung, die du ausdrücklich ihr zugeordnet hast.
- Deine Machine liest, was sie bereits gespeichert hat. Dafür werden Slack, WhatsApp oder andere Dienste nicht extra abgefragt.
- Was du einem Kunden gesagt hast, bleibt auf dessen Graph-Seite. Für alle gilt etwas nur, wenn du es ausschließlich deinen eigenen Kollegen gesagt hast, per E-Mail oder Direktnachricht. Gruppenchats und Slack-Kanäle legen nie Regeln für alle fest. Mehrere Personen bei einem Kunden zählen weiterhin als ein Kunde. Ein Angebot für einen Kunden bleibt auch dann bei ihm, wenn du es einem Kollegen erzählt hast. Aus anderen Gruppenchats wird nur gespeichert, was sich auf eine einzelne Person bezieht, zum Beispiel wer eine Aufgabe erledigt.
- Wenn eine neuere Nachricht von dir etwas ändert, gilt die neuere Version. Die ersetzte Information wird aus „Was ich gelernt habe“ entfernt. Unter **Änderungen** kannst du sie mit **Rückgängig** wiederherstellen. Eine ältere Nachricht, die später eintrifft, ersetzt nie etwas Neueres.
- Jede Verbindung wird einzeln ausgewertet, unabhängig davon, in welcher Sprache du schreibst.
- Eine Regel, die du zweimal mit anderen Worten oder aus zwei Blickwinkeln sagst, oder in Teilen (ein Ziel und sein Sollwert), wird nur einmal gespeichert.
- Bei einer Notiz, in der nur „er“ oder „sie“ stehen würde, wird anhand deiner Nachricht ergänzt, um wen es geht, oder die Notiz wird weggelassen.
- Ob etwas Arbeit oder Persönliches ist, hängt davon ab, warum es gilt: Ein Abend, den du für deinen Chor freihältst, ist persönlich, auch wenn du es einem Kunden gesagt hast. Persönliche Notizen bleiben aus der Arbeit heraus.
- Niemals eine Aufgabe, ein Versprechen oder eine Antwort. Was vorbei ist, bleibt vorbei.

Der Vorgang läuft nach dem ersten Durchsehen im Hintergrund. Während eine Prüfung läuft oder eine Aufgabe vorbereitet wird, wartet er. Wie andere Hintergrundvorgänge hält er sich an die Grenzen deines Tarifs und verwendet pro Durchlauf höchstens 8 kurze Verarbeitungsschritte. Mit `history_notes: false` in der Einstellungsdatei schaltest du ihn aus.

## Wie weit zurück

Etwa ein Jahr. Um den Zeitraum für eine Verbindung zu ändern, öffne ihre Karte unter **Verbindungen**, tippe dann auf **Details** und wähle **Verlauf**: **Aus**, **1 Jahr**, **2 Jahre** oder **Alle**. Bei einem längeren Zeitraum wird dort weitergemacht, wo der Vorgang aufgehört hat. Bei einem kürzeren Zeitraum bleiben die bereits eingelesenen Informationen erhalten. Auf deinem eigenen Computer legst du den Zeitraum für alle Verbindungen mit `history_days` in der Einstellungsdatei fest (0 schaltet ihn aus, oder `"all"`). Telegram und andere Quellen übernehmen keinen älteren Verlauf.

Mit **Alle** wird so weit zurückgegangen, wie es die Quelle zulässt. Das geschieht im selben langsamen Tempo, nach neuen Nachrichten und erst, wenn bei allen anderen Verbindungen das erste oder zweite Jahr eingelesen wurde. Bei einem Postfach mit 100.000 E-Mails dauert es etwa anderthalb Tage und benötigt 0,3 bis 1,5 GB Speicherplatz.

Nachrichten aus LinkedIn und X reichen 90 Tage zurück und werden sehr langsam eingelesen: tagsüber nur einige kurze Abrufe pro Stunde. Wenn die Website sich dagegen wehrt, wird einen Tag lang gar nichts abgerufen, damit dein Konto sicher bleibt (`social_history_days`, 0 schaltet es aus).
