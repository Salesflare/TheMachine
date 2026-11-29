---
title: Verlauf
area: connections
summary: Etwa ein Jahr ältere E-Mails, Termine sowie WhatsApp-, Slack- und Teams-Nachrichten zum Durchsuchen und Lesen und um deine Kontakte besser kennenzulernen. Nie eine Aufgabe.
covers: history
code: machine/app/history.py, machine/store/history.py, machine/store/graph_history.py
keywords: older messages, backfill, archive, past emails
translated: d3a8872155938421
---
## Was gespeichert wird

Deine Machine holt etwa ein Jahr ältere E-Mails, Termine sowie WhatsApp-, Slack- und Teams-Nachrichten. Über die Suche findest du sie auch nach Bedeutung, Threads zeigen sie an und der [Kalender](calendar.md) zeigt vergangene Termine.

Unter **Verbindungen** siehst du bei jeder Verbindung, wie weit sie zurückreicht, zum Beispiel **Verlauf: zurück bis** November 2025.

## Was zu deinem Graph hinzukommt

Dein [Graph](graph.md) erfasst, wie nah du Menschen stehst, wann du zuletzt mit ihnen gesprochen hast, wer wen kennt und die Menschen und Organisationen selbst. Auch auf der Timeline einer Person oder Organisation erscheinen diese Informationen, damit der letzte Kontakt immer zu sehen ist. Die Antworten deiner Fleet auf die Frage „Wer kennt wen?“ beziehen sie aus Arbeitskonten ein. Dabei gelten dieselben [Freigaberegeln](sharing-rules.md) wie für neue E-Mails.

## Was nie passiert

Daraus wird nie eine Aufgabe oder ein Versprechen. Die Nachrichten zählen nie als neu, lösen nie eine Prüfung aus und werden nie einem Projekt hinzugefügt. Persönlicher Verlauf bleibt persönlich, wie persönliche E-Mails.

Abgesehen von der Suche nach Bedeutung liest dein KI-Modell diese Nachrichten nur an vier Stellen:

- in den Suchergebnissen, zum Beispiel für eine Frage, die du stellst, oder eine Aufgabe, an der gerade gearbeitet wird
- bei E-Mails mit Buchungsdetails, für [Reisen und Veranstaltungen](calendar.md#trips-and-events)
- in einem [Terminbriefing](calendar.md#ready-for-your-meetings): Notizen zu früheren Terminen und einige ältere Nachrichten mit den Personen, die du triffst
- einmal pro Postfach die E-Mails, die du selbst geschrieben hast, um zu lernen, wie du arbeitest (siehe „Notizen aus älteren E-Mails“ weiter unten)

## Wann es läuft

Es beginnt nach der ersten Durchsicht deiner Nachrichten. Bei jeder Verbindung startet es erst, wenn deren erste Woche vorbei ist, auch bei einer Verbindung, die du später hinzufügst. Es läuft langsam im Hintergrund und pausiert, solange eine Prüfung oder Synchronisierung läuft, ein Dienst darum bittet, langsamer zu machen, oder deiner Machine der Speicherplatz ausgeht. Neue Nachrichten haben immer Vorrang.

Sobald der Verlauf eines Postfachs eingelesen ist, liest deine Machine die gespeicherten E-Mails noch einmal nach Buchungs- und Ticketdetails durch. So erscheinen auch ältere Buchungen unter [Reisen und Veranstaltungen](calendar.md#trips-and-events). Dieser Vorgang läuft genauso langsam und pausiert aus denselben Gründen.

Dabei werden die Zugriffsrechte genutzt, die jede Verbindung bereits hat. Du musst nichts Neues genehmigen.

## Notizen aus älteren E-Mails

Sobald der Verlauf und neue E-Mails eines Postfachs eingelesen sind, liest deine Machine einmal die E-Mails durch, die du selbst darin geschrieben hast, und merkt sich, wie du arbeitest: deine Preise und Konditionen, wie du Dinge gern erledigst und was du übernimmst. Die Erkenntnisse erscheinen unter **Lernen**, **Was ich gelernt habe**, jeweils mit dem Datum, an dem du sie geschrieben hast, und deinen eigenen Worten. Du kannst jede davon **Bearbeiten** oder **Entfernen**. Entfernte Erkenntnisse kommen nicht wieder.

- Es zählen nur deine eigenen Worte. Was jemand anderes gefragt hat, sagt nicht aus, wie du arbeitest.
- Was du einem Kunden gesagt hast, bleibt auf dessen Graph-Seite, es sei denn, aus deinen Worten geht hervor, dass du grundsätzlich so arbeitest, oder du hast es nur deinen eigenen Kolleginnen und Kollegen gesagt. Mehrere Personen bei einem Kunden zählen weiterhin als ein Kunde. Ein Angebot für einen Kunden bleibt auch dann diesem Kunden zugeordnet, wenn du es einer Kollegin oder einem Kollegen erzählt hast.
- Wenn eine neuere E-Mail von dir etwas ändert, gilt die neuere Aussage.
- Jedes Postfach wird separat durchgesehen, unabhängig davon, in welcher Sprache du schreibst.
- Eine Regel, die du zweimal mit anderen Worten oder aus zwei Blickwinkeln oder in Teilen geschrieben hast, zum Beispiel ein Ziel und dessen Vorgabe, wird nur einmal gespeichert.
- Eine Notiz, in der nur „ihm“ oder „ihr“ stehen würde, nennt anhand deiner Nachricht die Person oder lässt sie weg.
- Ob etwas beruflich oder privat ist, richtet sich danach, warum es so ist: Ein Abend, den du für deinen Chor freihältst, ist privat, auch wenn du es einem Kunden gesagt hast. Eine private Notiz bleibt aus dem Arbeitsbereich heraus.
- Nie eine Aufgabe, ein Versprechen oder eine Antwort. Was vorbei ist, bleibt vorbei.

Der Vorgang läuft nach der ersten Durchsicht im Hintergrund, hält sich wie andere Hintergrundaktivitäten an die Grenzen deines Tarifs und umfasst höchstens 8 kurze Durchläufe pro Postfach. Mit `history_notes: false` in der Einstellungsdatei schaltest du ihn aus.

## Wie weit der Verlauf zurückreicht

Etwa ein Jahr. Auf deinem eigenen Computer kannst du das mit `history_days` in der Einstellungsdatei ändern (0 schaltet es aus, bis zu 730). Telegram und andere Quellen holen keinen älteren Verlauf.

LinkedIn- und X-Nachrichten reichen 90 Tage zurück. Sie werden sehr langsam eingelesen: ein paar kurze Abrufe pro Stunde, nur tagsüber und einen ganzen Tag lang gar nicht, wenn die Website sich dagegen wehrt. So bleibt dein Konto geschützt (`social_history_days`, 0 schaltet es aus).
