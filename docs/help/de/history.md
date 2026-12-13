---
title: Verlauf
area: connections
summary: Standardmäßig ein Jahr ältere E-Mails, Besprechungen, Chats und Notion-Seiten oder alles davon. Durchsuche und lies sie und erfahre mehr über deine Kontakte. Sie werden nie zu Aufgaben.
covers: history
code: machine/app/history.py, machine/store/history.py, machine/store/graph_history.py
keywords: older messages, backfill, archive, past emails, all history, how far back
translated: feadb24218b6c38a
---
## Was gespeichert wird

Deine Machine importiert etwa ein Jahr ältere E-Mails, Besprechungen, [Notion](notion.md)-Seiten sowie WhatsApp-, Slack- und Teams-Nachrichten. Wenn du möchtest, auch mehr (siehe „Wie weit zurück“, weiter unten). Du kannst danach suchen, auch nach Bedeutung. Threads zeigen sie ebenfalls an, und der [Kalender](calendar.md) zeigt vergangene Besprechungen.

Bei jeder Verbindung unter **Verbindungen** steht, wie weit sie zurückreicht, zum Beispiel **Verlauf: zurück bis** November 2025.

## Was zum Graph hinzukommt

Dein [Graph](graph.md) berücksichtigt diese Daten: wie nah du Menschen stehst, wann du zuletzt mit ihnen gesprochen hast, wer wen kennt sowie die Personen und Organisationen selbst. Auch in der Timeline einer Person oder Organisation erscheinen sie, damit der letzte Kontakt immer sichtbar ist. Antworten deiner Fleet auf die Frage „Wer kennt jemanden?“ beziehen die Daten aus Arbeitskonten ein. Dabei gelten dieselben [Freigaberegeln](sharing-rules.md) wie für neue E-Mails.

Berücksichtigt werden etwa die letzten 13 Monate. Ältere Verläufe kannst du durchsuchen und lesen.

## Was damit nie passiert

Daraus wird nie eine Aufgabe oder ein Versprechen. Die Daten gelten nie als neu, lösen nie eine Prüfung aus und werden nie zu einem Projekt hinzugefügt. Persönliche Verläufe bleiben persönlich, genau wie persönliche E-Mails.

Abgesehen von der Suche nach Bedeutung liest dein KI-Modell diese Daten nur an vier Stellen:

- in den Suchergebnissen, zum Beispiel bei einer Frage von dir oder einer bearbeiteten Aufgabe
- in E-Mails mit Buchungsdetails, für [Reisen und Veranstaltungen](calendar.md#trips-and-events)
- in einem [Besprechungsbriefing](calendar.md#ready-for-your-meetings): Notizen früherer Besprechungen und ein paar ältere Nachrichten mit den Personen, die du triffst
- in den E-Mails, die du selbst geschrieben hast, um zu lernen, wie du arbeitest (siehe „Notizen aus deinen eigenen Nachrichten“ weiter unten)

## Wann es läuft

Der Vorgang beginnt nach dem ersten Durchsehen deiner Nachrichten. Bei jeder Verbindung startet er erst, wenn deren erste Woche verarbeitet wurde. Das gilt auch für Verbindungen, die du später hinzufügst. Er läuft langsam im Hintergrund und pausiert, während eine Prüfung oder Synchronisierung läuft, wenn ein Dienst darum bittet, langsamer vorzugehen, oder wenn deiner Machine der Speicherplatz knapp wird. Neue Nachrichten haben immer Vorrang.

Sobald der Verlauf eines Postfachs importiert wurde, liest deine Machine die gespeicherten E-Mails noch einmal, um Buchungs- und Ticketdetails zu finden. So erscheinen auch ältere Buchungen unter [Reisen und Veranstaltungen](calendar.md#trips-and-events). Der Vorgang läuft ebenso langsam und pausiert aus denselben Gründen.

Dabei werden die Zugriffsrechte genutzt, die die jeweilige Verbindung bereits hat. Du musst nichts Neues freigeben.

## Notizen aus deinen eigenen Nachrichten

Sobald der Verlauf und die neuen Nachrichten eines Gmail-Postfachs importiert wurden, liest deine Machine einmal die E-Mails, die du selbst geschrieben hast, und merkt sich, wie du arbeitest: deine Preise und Konditionen, wie du Dinge erledigt haben möchtest und wofür du zuständig bist.

Das Lesen von Slack-, Teams-, WhatsApp-, Telegram-, Signal-, LinkedIn-, X- und anderen Nachrichten sowie das ungefähr tägliche Auswerten deiner neu geschriebenen Nachrichten wird gerade erprobt: Mit `history_notes_channels` im [Konfigurationsleitfaden](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) kannst du es aktivieren.

Die Erkenntnisse erscheinen unter **Lernen** und **Was ich gelernt habe**. Bei jeder stehen, wo und wann du sie geschrieben hast, sowie deine eigenen Worte. Du kannst sie **Bearbeiten** oder **Entfernen**. Entfernte Erkenntnisse kommen nie zurück, auch dann nicht, wenn du sie noch einmal erwähnst.

- Es zählen nur deine eigenen Worte. Was jemand anderes gefragt hat, sagt nichts darüber aus, wie du arbeitest. Das gilt auch für Reaktionen, Zitate und weitergeleitete Nachrichten.
- Gespeichert wird nur, was dauerhaft gilt: „Ich nehme nie vor 10 Uhr Anrufe an“ bleibt erhalten, „schick es morgen“ nicht.
- Was du einem Kunden gesagt hast, bleibt bei diesem Kunden. Nur was du ausschließlich deinen eigenen Kolleginnen und Kollegen gesagt hast, gilt für alle.
- Gelesen wird, was deine Machine bereits hat. Dafür werden keine Daten bei Slack, WhatsApp oder einem anderen Dienst angefragt.
- Was du einem Kunden gesagt hast, bleibt auf der Graph-Seite dieses Kunden. Für alle gilt es nur, wenn du es ausschließlich deinen eigenen Kolleginnen und Kollegen per E-Mail oder Direktnachricht gesagt hast. Gruppenchats und Slack-Kanäle legen nie eine Regel für alle fest. Mehrere Personen bei einem Kunden zählen weiterhin als ein Kunde. Ein Geschäft für einen Kunden bleibt diesem zugeordnet, auch wenn du es einer Kollegin oder einem Kollegen erzählt hast. Aus anderen Gruppenchats wird nur gespeichert, was sich auf eine einzelne Person bezieht, etwa wer eine Aufgabe erledigt.
- Wenn eine neuere Nachricht von dir etwas ändert, gilt die neuere Version. Die ersetzte Erkenntnis wird aus „Was ich gelernt habe“ entfernt. Unter **Änderungen** kannst du sie mit **Rückgängig** wiederherstellen. Eine ältere Nachricht, die später eingeht, ersetzt nie eine neuere Erkenntnis.
- Jede Verbindung wird separat ausgewertet, unabhängig davon, in welcher Sprache du schreibst.
- Eine Regel, die du zweimal mit anderen Worten, aus zwei Perspektiven oder in Teilen geschrieben hast, etwa ein Ziel und dessen Zielwert, wird nur einmal gespeichert.
- Wenn eine Notiz nur „ihn“ oder „sie“ enthalten würde, wird anhand deiner Nachricht ergänzt, um wen es geht, oder die Notiz wird weggelassen.
- Ob etwas beruflich oder privat ist, hängt davon ab, warum es so ist: Ein Abend, den du für deinen Chor freihältst, ist privat, auch wenn du es einem Kunden gesagt hast. Private Notizen werden nicht in der Arbeit verwendet.
- Nie eine Aufgabe, ein Versprechen oder eine Antwort. Was vorbei ist, bleibt vorbei.

Der Vorgang läuft nach dem ersten Durchsehen im Hintergrund. Er wartet, während eine Prüfung läuft oder eine Aufgabe vorbereitet wird. Wie andere Hintergrundprozesse hält er sich an die Grenzen deines Tarifs und verwendet höchstens 8 kurze Verarbeitungsschritte pro Durchlauf. Mit `history_notes: false` in der Einstellungsdatei kannst du ihn ausschalten.

## Wie weit zurück

Etwa ein Jahr. Um den Zeitraum für eine Verbindung zu ändern, öffne ihre Karte unter **Verbindungen** und dann **Details**. Wähle anschließend unter **Verlauf** eine Option: **Aus**, **1 Jahr**, **2 Jahre** oder **Alle**. Bei einem längeren Zeitraum wird ab der Stelle weitergemacht, an der der Import aufgehört hat. Bei einem kürzeren Zeitraum bleiben die bereits importierten Daten erhalten. Auf deinem eigenen Computer gilt `history_days` in der Einstellungsdatei für alle Verbindungen. Mit 0 schaltest du den Import aus, oder du verwendest `"all"`. Telegram und andere Quellen importieren keine älteren Verläufe.

**Alle** reicht so weit zurück, wie es die Quelle zulässt. Der Import läuft ebenso langsam und beginnt erst nach neuen Nachrichten sowie nach dem ersten oder zweiten Jahr jeder anderen Verbindung. Für ein Postfach mit 100,000 E-Mails dauert es ungefähr anderthalb Tage und benötigt 0.3 bis 1.5 GB Speicherplatz.

LinkedIn- und X-Nachrichten reichen 90 Tage zurück und werden sehr langsam gelesen: ein paar kleine Abrufe pro Stunde, nur tagsüber. Wenn die Website den Zugriff einschränkt, wird einen Tag lang nichts abgerufen. So bleibt dein Konto geschützt (`social_history_days`, mit 0 schaltest du den Import aus).
