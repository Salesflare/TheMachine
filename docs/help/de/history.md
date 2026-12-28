---
title: Verlauf
area: connections
summary: Standardmäßig ein Jahr ältere Mails, Meetings, Chats und Notion-Seiten oder alles davon. Durchsuche und lies sie und erfahre mehr über deine Kontakte. Daraus entstehen nie Aufgaben.
covers: history
code: machine/app/history.py, machine/store/history.py, machine/store/graph_history.py
keywords: older messages, backfill, archive, past emails, all history, how far back
translated: b6e949f4a44a7452
---
## Was gespeichert wird

Deine Machine lädt etwa ein Jahr ältere E-Mails, Meetings, [Notion](notion.md)-Seiten sowie WhatsApp-, Slack- und Teams-Nachrichten. Du kannst auch mehr auswählen (siehe „Wie weit zurück“, weiter unten). Du kannst danach suchen, auch nach Bedeutung. Threads zeigen sie ebenfalls an und der [Kalender](calendar.md) zeigt vergangene Meetings.

Bei jeder Verbindung unter **Verbindungen** steht, wie weit sie zurückreicht, zum Beispiel **Verlauf: zurück bis** November 2025.

## Was zu deinem Graph hinzukommt

Dein [Graph](graph.md) berücksichtigt, wie nah du Menschen stehst, wann du zuletzt mit ihnen gesprochen hast, wer wen kennt und wer die Menschen und Organisationen sind. Auch die Timeline einer Person oder Organisation zeigt das, damit der letzte Kontakt immer zu sehen ist. Die Antworten deiner Fleet auf die Frage, wer jemanden kennt, berücksichtigen Arbeitskonten. Dabei gelten dieselben [Freigaberegeln](sharing-rules.md) wie für neue Mails.

Berücksichtigt werden etwa die letzten 13 Monate. Ältere Nachrichten kannst du durchsuchen und lesen.

## Was der Verlauf nie tut

Allein aus dem Verlauf entstehen nie Aufgaben oder Versprechen. Er zählt nie als neu, startet nie eine Prüfung und wird nie zu einem Projekt hinzugefügt. Persönlicher Verlauf bleibt privat, wie persönliche Mails.

Auch eine Nachricht, die älter als einen Monat ist und erst jetzt auftaucht, zählt als Verlauf. Das gilt zum Beispiel für alte Mails, die du archivierst oder in einen anderen Ordner verschiebst. Aufgaben, die zuvor aus solchen Mails erstellt wurden und die du noch nicht bearbeitet hast, werden einmalig mit **Nicht nötig** geschlossen. Einen Tag lang kannst du das mit **Rückgängig** rückgängig machen.

Außer bei der Suche nach Bedeutung liest dein KI-Modell diese Inhalte an folgenden Stellen:

- in Suchergebnissen, zum Beispiel für eine Frage von dir oder für eine Aufgabe, an der gerade gearbeitet wird
- in Mails mit Buchungsdetails für [Reisen und Veranstaltungen](calendar.md#trips-and-events)
- in einem [Meeting-Briefing](calendar.md#ready-for-your-meetings): Notizen früherer Meetings und einige ältere Nachrichten mit den Personen, die du triffst
- in Nachrichten, die du selbst geschrieben hast, um zu lernen, wie du arbeitest. Dazu gehören dauerhafte Entscheidungen, deine Begründungen, Alternativen und Annahmen
- wenn du **Was hat sich geändert?** in [Routinen](routines.md) hinzufügst: ältere E-Mails und Chatnachrichten, die zu neuen Nachrichten auf derselben Seite passen, Arbeit oder Privat

## Wann der Verlauf verarbeitet wird

Die Verarbeitung beginnt nach dem ersten Durchlauf deiner Nachrichten. Für jede Verbindung startet sie erst, wenn die erste Woche verarbeitet wurde. Das gilt auch für Verbindungen, die du später hinzufügst. Die Verarbeitung läuft langsam im Hintergrund und pausiert während einer Prüfung oder Synchronisierung, wenn ein Dienst um eine langsamere Verarbeitung bittet oder wenn deiner Machine der Speicherplatz ausgeht. Neue Nachrichten haben immer Vorrang.

Sobald der Verlauf eines Postfachs verarbeitet wurde, liest deine Machine die gespeicherten Mails noch einmal nach Buchungs- und Ticketdetails durch. So erscheinen auch ältere Buchungen unter [Reisen und Veranstaltungen](calendar.md#trips-and-events). Die Verarbeitung läuft genauso langsam und pausiert aus denselben Gründen.

Dabei werden die Zugriffsrechte verwendet, die jede Verbindung bereits hat. Du musst nichts Neues freigeben.

## Nach einer Auszeit

Wenn eine Verbindung länger als eine Woche nicht gelesen werden konnte, zum Beispiel weil ein Computer über die Feiertage ausgeschaltet war, wird zuerst die letzte Woche verarbeitet. Danach liest deine Machine bis zu 90 Tage weit zurück, immer ein wenig auf einmal. Nachrichten, die weniger als einen Monat alt sind, können noch zu Aufgaben werden. Ältere Nachrichten bleiben als Verlauf erhalten.

## Notizen aus deinen eigenen Nachrichten

Sobald der Verlauf und die neuen Nachrichten eines Gmail-Postfachs verarbeitet wurden, liest deine Machine einmal die von dir selbst geschriebenen Mails. Dabei merkt sie sich, wie du arbeitest: deine Preise und Bedingungen, wie du Dinge gern erledigst und wofür du zuständig bist.

Es wird gerade ausprobiert, auch Slack-, Teams-, WhatsApp-, Telegram-, Signal-, LinkedIn-, X- und andere Nachrichten zu lesen sowie deine neuen Nachrichten etwa einmal täglich. `history_notes_channels` in der [Konfigurationsanleitung](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) aktiviert diese Funktion.

Die Notizen erscheinen unter **Lernen**, **Was ich gelernt habe**. Zu jeder steht, wo und wann du sie geschrieben hast, sowie dein eigener Wortlaut. Du kannst jede Notiz **Bearbeiten** oder **Entfernen**. Entfernte Notizen kommen nicht wieder, auch wenn du dasselbe noch einmal sagst.

- Es zählen nur deine eigenen Worte. Die Frage einer anderen Person sagt nichts darüber aus, wie du arbeitest. Dasselbe gilt für eine Reaktion, ein Zitat oder eine Weiterleitung.
- Gespeichert wird nur, was dauerhaft gilt: „Ich nehme nie vor 10 Uhr Anrufe an“ bleibt gespeichert, „Schick es morgen“ nicht.
- Was du einem Kunden gesagt hast, bleibt bei diesem Kunden. Nur was du deinen eigenen Kollegen gesagt hast und sonst niemandem, gilt für alle.
- Was du über dich selbst, dein Produkt oder dein Zuhause sagst, wird als deine Notiz unter „Was ich gelernt habe“ gespeichert, nie unter der Person, zu der du es gesagt hast. Auf deren Seite steht nur, was sie betrifft, zum Beispiel ihr Preis oder ihre Bestellung, wenn du sie namentlich erwähnt hast.
- Gelesen werden nur Inhalte, die deine Machine bereits hat. Dafür werden keine Informationen bei Slack, WhatsApp oder anderen Diensten angefordert.
- Was du einem Kunden gesagt hast, bleibt auf dessen Graph-Seite. Für alle gilt es nur, wenn du es ausschließlich deinen eigenen Kollegen gesagt hast, per E-Mail oder Direktnachricht. Gruppenchats und Slack-Kanäle führen nie zu einer Regel für alle. Mehrere Personen bei einem Kunden gelten weiterhin als ein Kunde. Ein Angebot für einen Kunden bleibt auch dann diesem Kunden zugeordnet, wenn du es einem Kollegen erzählt hast. Aus anderen Gruppenchats wird nur gespeichert, was sich auf eine einzelne Person bezieht, zum Beispiel wer eine Aufgabe erledigt.
- Wenn eine neuere Nachricht von dir etwas ändert, gilt die neuere Nachricht. Die ersetzte Information wird aus „Was ich gelernt habe“ entfernt. Unter **Änderungen** kannst du sie mit **Rückgängig** wiederherstellen. Eine ältere Nachricht, die später eintrifft, ersetzt nie eine neuere Information.
- Jede Verbindung wird einzeln verarbeitet, unabhängig davon, in welcher Sprache du schreibst.
- Eine Regel, die du zweimal mit anderen Worten oder aus zwei Blickwinkeln sagst, oder in Teilen nennst (ein Ziel und sein Sollwert), wird nur einmal gespeichert.
- Wenn eine Notiz nur „ihn“ oder „sie“ nennen würde, wird anhand deiner Nachricht ergänzt, um wen es geht. Andernfalls wird die Notiz ausgelassen.
- Arbeit oder Privat richtet sich danach, warum die Information wichtig ist: Ein Abend, den du für deinen Chor freihältst, ist privat, auch wenn du es einem Kunden erzählt hast. Private Notizen bleiben aus der Arbeit heraus.
- Vertrauliche Dinge werden nie gespeichert: Gesundheit, Liebesleben, Glaube, Politik, Gehalt, Ersparnisse oder Schulden, Passwörter und Codes sowie alles, was vertraulich gesagt wurde. Falls so etwas zuvor gespeichert wurde, wird es einmalig entfernt. Unter **Änderungen** steht die Anzahl. Du kannst es mit **Rückgängig** rückgängig machen.
- Nie entstehen daraus Aufgaben, Versprechen oder Antworten. Was vorbei ist, bleibt vorbei.

Die Verarbeitung läuft im Hintergrund nach dem ersten Durchlauf. Sie wartet, während eine Prüfung läuft oder eine Aufgabe vorbereitet wird, und hält sich wie andere Hintergrundprozesse an die Limits deines Plans. Pro Durchlauf verwendet sie höchstens 9 kurze Arbeitsschritte. `history_notes: false` in der Einstellungsdatei schaltet sie aus.

## Wie weit zurück

Etwa ein Jahr. Um den Zeitraum für eine einzelne Verbindung zu ändern, öffne deren Karte unter **Verbindungen** und dann **Details**. Wähle unter **Verlauf** **Aus**, **1 Jahr**, **2 Jahre** oder **Alle**. Bei einem längeren Zeitraum wird ab der Stelle weitergemacht, an der die Verarbeitung aufgehört hat. Bei einem kürzeren Zeitraum bleiben bereits verarbeitete Inhalte erhalten. Auf deinem eigenen Computer legt `history_days` in der Einstellungsdatei den Zeitraum für alle Verbindungen fest (0 schaltet ihn aus, oder `"all"`). Telegram und andere Quellen laden keinen älteren Verlauf.

**Alle** reicht so weit zurück, wie es die Quelle zulässt, und wird genauso langsam verarbeitet. Neue Nachrichten und das erste oder zweite Jahr jeder anderen Verbindung haben Vorrang. Ein Postfach mit 100,000 E-Mails braucht etwa anderthalb Tage und 0.3 bis 1.5 GB Speicherplatz.

LinkedIn- und X-Nachrichten reichen 90 Tage zurück. Sie werden sehr langsam gelesen: nur tagsüber, ein paar kurze Lesevorgänge pro Stunde. Wenn die Website dagegen vorgeht, wird die Verarbeitung einen Tag lang ausgesetzt, damit dein Konto geschützt bleibt (`social_history_days`, 0 schaltet sie aus).
