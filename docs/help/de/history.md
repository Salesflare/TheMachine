---
title: Verlauf
area: connections
summary: Etwa ein Jahr ältere Mails, Termine, Chats und Notion-Seiten sind standardmäßig verfügbar, oder alles davon, wenn du möchtest. So kannst du suchen, lesen und deine Kontakte besser kennenlernen. Daraus entstehen nie Aufgaben.
covers: history
code: machine/app/history.py, machine/store/history.py, machine/store/graph_history.py
keywords: older messages, backfill, archive, past emails, all history, how far back
translated: 3bf6c3e240485640
---
## Was gespeichert wird

Deine Machine lädt etwa ein Jahr ältere E-Mails, Termine, [Notion](notion.md)-Seiten und Nachrichten aus WhatsApp, Slack und Teams ein. Wenn du möchtest, auch mehr (siehe „Wie weit zurück“, weiter unten). Du kannst sie durchsuchen, auch nach Bedeutung. In Threads werden sie ebenfalls angezeigt, und im [Kalender](calendar.md) siehst du vergangene Termine.

Unter **Verbindungen** siehst du für jede Verbindung, wie weit sie zurückreicht, zum Beispiel **Verlauf: zurück bis** November 2025.

## Was zu deinem Graph hinzugefügt wird

Dein [Graph](graph.md) berücksichtigt, wie nah du anderen Menschen stehst, wann du zuletzt mit ihnen gesprochen hast, wer wen kennt und welche Personen und Organisationen es gibt. Auch auf der Timeline einer Person oder Organisation wird das angezeigt. So ist immer zu sehen, wann der letzte Kontakt war. Antworten deiner Fleet auf die Frage „Wer kennt jemanden?“ berücksichtigen die Daten aus Arbeitskonten. Dabei gelten dieselben [Freigaberegeln](sharing-rules.md) wie für neue Mails.

Berücksichtigt werden etwa die letzten 13 Monate. Ältere Einträge kannst du durchsuchen und lesen.

## Was nie passiert

Es entstehen nie Aufgaben oder Versprechen. Ältere Einträge zählen nie als neu, starten keine Prüfung und werden keinem Projekt hinzugefügt. Persönlicher Verlauf bleibt privat, genau wie persönliche Mails.

Mails, die älter als einen Monat sind und erst jetzt auftauchen, zählen ebenfalls als Verlauf. Das gilt zum Beispiel für alte Nachrichten, die du archivierst oder in einen anderen Ordner verschiebst. Aufgaben, die vorher aus solchen Mails erstellt wurden und die du nicht bearbeitet hast, werden einmalig als **Nicht nötig** geschlossen. Einen Tag lang kannst du sie mit **Rückgängig** wiederherstellen.

Abgesehen von der semantischen Suche liest dein KI-Modell diese Inhalte nur an vier Stellen:

- bei Suchergebnissen, zum Beispiel für eine Frage von dir oder eine Aufgabe, an der gerade gearbeitet wird
- bei Mails mit Buchungsdetails, für [Reisen und Veranstaltungen](calendar.md#trips-and-events)
- für ein [Meeting-Briefing](calendar.md#ready-for-your-meetings): Notizen zu früheren Meetings und einige ältere Nachrichten mit den Personen, die du triffst
- bei Mails, die du selbst geschrieben hast, um zu lernen, wie du arbeitest (siehe „Notizen aus deinen eigenen Nachrichten“, weiter unten)

## Wann es läuft

Der Vorgang startet nach dem ersten Durchsehen deiner Nachrichten. Für jede Verbindung beginnt er erst, wenn deren erste Woche vollständig ist. Das gilt auch für Verbindungen, die du später hinzufügst. Er läuft langsam im Hintergrund und pausiert, während eine Prüfung oder Synchronisierung läuft, wenn ein Dienst darum bittet, langsamer zu machen, oder wenn deiner Machine der Speicherplatz ausgeht. Neue Nachrichten haben immer Vorrang.

Sobald der Verlauf eines Postfachs eingelesen ist, liest deine Machine die gespeicherten Mails noch einmal, um Buchungs- und Ticketdetails zu finden. So werden auch ältere Buchungen unter [Reisen und Veranstaltungen](calendar.md#trips-and-events) angezeigt. Das passiert genauso langsam und pausiert aus denselben Gründen.

Es werden die Berechtigungen genutzt, die die jeweilige Verbindung bereits hat. Du musst nichts Neues freigeben.

## Notizen aus deinen eigenen Nachrichten

Sobald der Verlauf und die neuen Nachrichten eines Gmail-Postfachs eingelesen sind, liest deine Machine einmal die Mails, die du selbst geschrieben hast, und merkt sich, wie du arbeitest: deine Preise und Konditionen, wie du Dinge erledigt haben möchtest und worum du dich kümmerst.

Es wird ausprobiert, auch Slack-, Teams-, WhatsApp-, Telegram-, Signal-, LinkedIn-, X- und andere Nachrichten sowie deine neuen Nachrichten etwa einmal täglich zu lesen. Mit `history_notes_channels` in der [Konfigurationsanleitung](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) kannst du das einschalten.

Die Einträge erscheinen unter **Lernen**, **Was ich gelernt habe**. Bei jedem Eintrag siehst du, wo und wann du ihn geschrieben hast, sowie deinen eigenen Wortlaut. Du kannst jeden Eintrag **Bearbeiten** oder **Entfernen**. Entfernte Einträge kommen nie wieder, auch wenn du dasselbe noch einmal sagst.

- Es zählen nur deine eigenen Worte. Was jemand anderes gefragt hat, sagt nichts darüber aus, wie du arbeitest. Das gilt auch für eine Reaktion, ein Zitat oder eine Weiterleitung.
- Gespeichert wird nur, was Bestand hat: „Ich nehme nie vor 10 Uhr Anrufe an“ bleibt erhalten, „Schick es morgen“ nicht.
- Was du einem Kunden gesagt hast, bleibt bei diesem Kunden. Nur was du ausschließlich deinen eigenen Kolleginnen und Kollegen gesagt hast, gilt für alle.
- Was du über dich selbst, dein Produkt oder dein Zuhause sagst, wird dir zugeordnet und unter „Was ich gelernt habe“ gespeichert, nie unter der Person, zu der du es gesagt hast. Auf deren Seite stehen nur Angaben über diese Person, zum Beispiel ihr Preis oder ihre Bestellung, die du namentlich über sie gemacht hast.
- Gelesen wird, was deine Machine bereits gespeichert hat. Dafür werden Slack, WhatsApp oder andere Dienste nicht abgefragt.
- Was du einem Kunden gesagt hast, bleibt auf dessen Graph-Seite. Es gilt nur dann für alle, wenn du es ausschließlich deinen eigenen Kolleginnen und Kollegen gesagt hast, per E-Mail oder Direktnachricht. Gruppenchats und Slack-Kanäle legen nie eine Regel für alle fest. Mehrere Personen bei einem Kunden zählen weiterhin als ein Kunde. Ein Angebot für einen Kunden bleibt diesem zugeordnet, auch wenn du es einer Kollegin oder einem Kollegen gesagt hast. Aus anderen Gruppenchats wird nur gespeichert, was sich auf eine einzelne Person bezieht, zum Beispiel wer eine Aufgabe erledigt.
- Wenn eine neuere Nachricht von dir etwas ändert, gilt die neuere Angabe. Die ersetzte Angabe wird aus „Was ich gelernt habe“ entfernt. Unter **Änderungen** kannst du sie mit **Rückgängig** wiederherstellen. Eine ältere Nachricht, die später eintrifft, ersetzt nie eine neuere Angabe.
- Jede Verbindung wird einzeln verarbeitet, unabhängig davon, in welcher Sprache du schreibst.
- Eine Regel, die du zweimal mit anderen Worten oder aus zwei Blickwinkeln formulierst, oder in Teilen angibst, zum Beispiel ein Ziel und dessen Zielwert, wird nur einmal gespeichert.
- Wenn eine Notiz nur „ihm“ oder „ihr“ sagen würde, wird anhand deiner Nachricht ergänzt, um wen es geht, oder die Notiz wird ausgelassen.
- Ob etwas Arbeit oder Privat ist, richtet sich danach, warum es so ist. Ein freier Abend für deinen Chor ist privat, auch wenn du es einem Kunden gesagt hast. Private Notizen bleiben aus der Arbeit heraus.
- Es entstehen nie Aufgaben, Versprechen oder Antworten. Was vorbei ist, bleibt vorbei.

Der Vorgang läuft nach dem ersten Durchsehen im Hintergrund. Er wartet, während eine Prüfung läuft oder eine Aufgabe vorbereitet wird, hält sich wie andere Hintergrundvorgänge an die Grenzen deines Tarifs und verwendet höchstens 8 kurze Schritte pro Durchlauf. Mit `history_notes: false` in der Einstellungsdatei kannst du ihn ausschalten.

## Wie weit zurück

Etwa ein Jahr. Um den Zeitraum für eine einzelne Verbindung zu ändern, öffne ihre Karte unter **Verbindungen**, tippe auf **Details** und wähle **Verlauf**: **Aus**, **1 Jahr**, **2 Jahre** oder **Alle**. Bei einem längeren Zeitraum wird ab der Stelle weitergemacht, an der der Vorgang aufgehört hat. Bei einem kürzeren Zeitraum bleiben die bereits eingelesenen Inhalte erhalten. Auf deinem eigenen Computer legst du den Zeitraum für alle Verbindungen mit `history_days` in der Einstellungsdatei fest. Mit 0 schaltest du ihn aus, oder du verwendest `"all"`. Telegram und andere Quellen laden keinen älteren Verlauf ein.

**Alle** reicht so weit zurück, wie es die Quelle zulässt. Der Vorgang läuft dabei genauso langsam, nach neuen Nachrichten und nachdem der Verlauf des ersten oder zweiten Jahres jeder anderen Verbindung eingelesen wurde. Bei 100.000 E-Mails dauert es etwa eineinhalb Tage und der Vorgang benötigt 0,3 bis 1,5 GB Speicherplatz.

Nachrichten aus LinkedIn und X reichen 90 Tage zurück. Sie werden sehr langsam eingelesen: ein paar kleine Abrufe pro Stunde, nur tagsüber. Wenn die Website den Zugriff einschränkt, wird einen Tag lang nichts abgerufen. So bleibt dein Konto geschützt (`social_history_days`; mit 0 schaltest du den Vorgang aus).
