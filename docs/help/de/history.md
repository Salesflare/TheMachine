---
title: Verlauf
area: connections
summary: Standardmäßig ein Jahr ältere E-Mails, Besprechungen, Chats und Notion-Seiten oder alles davon, um danach zu suchen, sie zu lesen und deine Kontakte besser zu kennen. Nie eine Aufgabe.
covers: history
code: machine/app/history.py, machine/store/history.py, machine/store/graph_history.py
keywords: older messages, backfill, archive, past emails, all history, how far back
translated: 178f1cc22d06b1fe
---
## Was gespeichert wird

Deine Machine importiert etwa ein Jahr ältere E-Mails, Besprechungen, [Notion](notion.md)-Seiten sowie Nachrichten aus WhatsApp, Slack und Teams oder mehr, wenn du es auswählst (siehe „Wie weit zurück“ weiter unten). Du findest sie über die Suche, auch nach Bedeutung. Threads zeigen sie ebenfalls an, und im [Kalender](calendar.md) siehst du vergangene Besprechungen.

Bei jeder Verbindung unter **Verbindungen** steht, wie weit sie zurückreicht, zum Beispiel **Verlauf: zurück bis** November 2025.

## Was deinem Graph hinzugefügt wird

Dein [Graph](graph.md) berücksichtigt, wie nahe du anderen Menschen stehst, wann du zuletzt mit ihnen gesprochen hast, wer wen kennt und wer die Personen und Organisationen sind. Auch in der Timeline einer Person oder Organisation ist das zu sehen. So bleibt immer erkennbar, wann es zuletzt Kontakt gab. Die Antworten deiner Fleet auf die Frage, „wer jemanden kennt“, beziehen Daten aus Arbeitskonten ein. Dabei gelten dieselben [Freigaberegeln](sharing-rules.md) wie für neue E-Mails.

Berücksichtigt werden etwa die letzten 13 Monate. Ältere Verläufe kannst du durchsuchen und lesen.

## Was der Verlauf nie tut

Allein aus dem Verlauf wird nie eine Aufgabe oder ein Versprechen erstellt. Er gilt nie als neu, löst nie eine Prüfung aus und wird keinem Projekt hinzugefügt. Persönlicher Verlauf bleibt persönlich, wie persönliche E-Mails.

Auch E-Mails, die älter als einen Monat sind und erst jetzt auftauchen, zählen zum Verlauf. Das gilt zum Beispiel für alte Nachrichten, die du archivierst oder in einen anderen Ordner verschiebst. Aufgaben, die zuvor aus solchen E-Mails erstellt wurden und die du nicht bearbeitet hast, werden einmalig als „Nicht nötig“ geschlossen. Einen Tag lang kannst du das rückgängig machen.

Abgesehen von der Suche nach Bedeutung liest dein KI-Modell den Verlauf an diesen Stellen:

- in Suchergebnissen, zum Beispiel bei einer Frage von dir oder einer Aufgabe, an der gerade gearbeitet wird
- in E-Mails mit Buchungsdetails, für [Reisen und Veranstaltungen](calendar.md#trips-and-events)
- für ein [Besprechungsbriefing](calendar.md#ready-for-your-meetings): Notizen zu früheren Besprechungen und einige ältere Nachrichten mit den Personen, die du triffst
- in Nachrichten, die du selbst geschrieben hast, um zu lernen, wie du arbeitest. Dazu gehören dauerhafte Entscheidungen, deine Gründe, Alternativen und Annahmen
- wenn du in [Routinen](routines.md) **Was hat sich geändert?** hinzufügst: ältere E-Mails und Chatnachrichten, die auf derselben Seite wie neue Nachrichten passen, also Arbeit oder Privat

## Wann der Verlauf geladen wird

Der Vorgang beginnt nach dem ersten Durchsehen deiner Nachrichten. Für jede Verbindung startet er erst, wenn deren erste Woche geladen ist. Das gilt auch für Verbindungen, die du später hinzufügst. Der Verlauf wird langsam im Hintergrund geladen. Der Vorgang pausiert, während eine Prüfung oder Synchronisierung läuft, wenn ein Dienst darum bittet, langsamer zu machen, oder wenn auf deiner Machine nur noch wenig Speicherplatz verfügbar ist. Neue Nachrichten haben immer Vorrang.

Sobald der Verlauf eines Postfachs geladen ist, liest deine Machine die gespeicherten E-Mails noch einmal nach Buchungs- und Ticketdetails durch. So erscheinen auch ältere Buchungen unter [Reisen und Veranstaltungen](calendar.md#trips-and-events). Das geschieht ebenso langsam und mit denselben Pausen.

Dabei werden die Zugriffsrechte genutzt, die die jeweilige Verbindung bereits hat. Du musst nichts Neues genehmigen.

## Notizen aus deinen eigenen Nachrichten

Sobald der Verlauf und die neuen Nachrichten eines Gmail-Postfachs geladen sind, liest deine Machine einmal die E-Mails durch, die du selbst geschrieben hast, und merkt sich, wie du arbeitest: deine Preise und Bedingungen, wie du Dinge gern erledigst und worum du dich kümmerst.

Auch Nachrichten aus Slack, Teams, WhatsApp, Telegram, Signal, LinkedIn, X und anderen E-Mail-Diensten zu lesen sowie ungefähr einmal täglich neu eingehende Nachrichten von dir auszuwerten, wird gerade ausprobiert: Mit `history_notes_channels` in der [Konfigurationsanleitung](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) kannst du es aktivieren.

Die Einträge erscheinen unter **Lernen**, **Was ich gelernt habe**. Bei jedem Eintrag siehst du, wo und wann du ihn geschrieben hast und deine eigenen Worte. Du kannst jeden Eintrag **Bearbeiten** oder **Entfernen**. Entfernte Einträge kommen nicht wieder, auch wenn du dasselbe noch einmal sagst.

- Es zählen nur deine eigenen Worte. Was andere gefragt haben, sagt nicht aus, wie du arbeitest. Dasselbe gilt für Reaktionen, Zitate und weitergeleitete Nachrichten.
- Es zählen nur dauerhafte Dinge: „Ich nehme nie vor 10 Uhr Anrufe an“ bleibt erhalten, „Schick es morgen“ nicht.
- Was du einem Kunden gesagt hast, bleibt bei diesem Kunden. Nur das, was du deinen eigenen Kollegen und sonst niemandem gesagt hast, gilt für alle.
- Was du über dich selbst, dein Produkt oder dein Zuhause sagst, bleibt als deine Aussage erhalten, unter „Was ich gelernt habe“, nie unter der Person, zu der du es gesagt hast. Auf deren Seite stehen nur Informationen über sie, zum Beispiel ihr Preis oder ihre Bestellung, die du ausdrücklich ihr zugeordnet hast.
- Gelesen wird nur, was deine Machine bereits hat. Dafür werden keine Nachrichten bei Slack, WhatsApp oder einem anderen Dienst abgerufen.
- Was du einem Kunden gesagt hast, bleibt auf dessen Graph-Seite. Für alle gilt es nur, wenn du es ausschließlich deinen eigenen Kollegen gesagt hast, per E-Mail oder Direktnachricht. Gruppenchats und Slack-Kanäle legen nie eine Regel für alle fest. Mehrere Personen bei einem Kunden zählen weiterhin als ein Kunde. Ein Angebot für einen Kunden bleibt auch dann nur für diesen Kunden gültig, wenn du es einem Kollegen mitgeteilt hast. Aus anderen Gruppenchats bleibt nur erhalten, was sich auf eine einzelne Person bezieht, zum Beispiel wer eine Aufgabe erledigt.
- Wenn eine neuere Nachricht von dir etwas ändert, gilt die neuere Nachricht. Das Ersetzte wird aus „Was ich gelernt habe“ entfernt. Unter **Änderungen** kannst du es mit **Rückgängig** wiederherstellen. Eine ältere Nachricht, die später eingeht, ersetzt nie etwas Neueres.
- Jede Verbindung wird einzeln ausgewertet, unabhängig davon, in welcher Sprache du schreibst.
- Dieselbe Regel, die du zweimal mit anderen Worten, aus zwei Perspektiven oder in Teilen nennst, zum Beispiel ein Ziel und dessen Zielwert, wird nur einmal gespeichert.
- Wenn eine Notiz sonst nur „er“ oder „sie“ sagen würde, wird anhand deiner Nachricht ergänzt, um wen es geht. Andernfalls wird die Notiz weggelassen.
- Ob etwas Arbeit oder privat ist, richtet sich nach dem Grund: Ein Abend, den du für deinen Chor freihältst, ist privat, auch wenn du es einem Kunden gesagt hast. Private Notizen bleiben aus der Arbeit heraus.
- Daraus wird nie eine Aufgabe, ein Versprechen oder eine Antwort. Was vorbei ist, bleibt vorbei.

Der Vorgang läuft im Hintergrund nach dem ersten Durchsehen. Während eine Prüfung läuft oder eine Aufgabe vorbereitet wird, wartet er. Wie andere Hintergrundvorgänge hält er sich an die Limits deines Tarifs und nutzt pro Durchlauf höchstens 8 kurze Arbeitsschritte. Mit `history_notes: false` in der Einstellungsdatei kannst du ihn ausschalten.

## Wie weit zurück

Etwa ein Jahr. Um den Zeitraum für eine Verbindung zu ändern, öffne ihre Karte unter **Verbindungen** und dann **Details**. Wähle **Verlauf** und anschließend **Aus**, **1 Jahr**, **2 Jahre** oder **Alle**. Bei einem längeren Zeitraum wird ab der Stelle weitergeladen, an der der Vorgang aufgehört hat. Bei einem kürzeren Zeitraum bleiben die bereits geladenen Daten erhalten. Auf deinem eigenen Computer legt `history_days` in der Einstellungsdatei den Zeitraum für alle Verbindungen fest. Mit 0 schaltest du ihn aus, andernfalls kannst du `"all"` verwenden. Telegram und andere Quellen laden keine älteren Verläufe.

Mit **Alle** wird so weit zurückgegangen, wie es die Quelle zulässt. Das geschieht ebenso langsam und erst nach neuen Nachrichten sowie nach dem ersten Jahr oder den ersten zwei Jahren jeder anderen Verbindung. Bei einem Postfach mit 100,000 E-Mails dauert es ungefähr anderthalb Tage und benötigt auf der Festplatte 0.3 bis 1.5 GB.

Nachrichten aus LinkedIn und X reichen 90 Tage zurück und werden sehr langsam gelesen: nur tagsüber, einige kurze Lesevorgänge pro Stunde. Wenn die Website den Zugriff einschränkt, wird einen Tag lang gar nichts gelesen. So bleibt dein Konto geschützt (`social_history_days`, mit 0 schaltest du es aus).
