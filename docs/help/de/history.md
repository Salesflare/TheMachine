---
title: Verlauf
area: connections
summary: Standardmäßig ein Jahr ältere E-Mails, Meetings, Chats und Notion-Seiten oder alles, um danach zu suchen, sie zu lesen und deine Kontakte besser kennenzulernen. Nie eine Aufgabe.
covers: history
code: machine/app/history.py, machine/store/history.py, machine/store/graph_history.py
keywords: older messages, backfill, archive, past emails, all history, how far back
translated: 87395620bfa90c43
---
## Was gespeichert wird

Deine Machine lädt etwa ein Jahr ältere E-Mails, Meetings, [Notion](notion.md)-Seiten sowie Nachrichten aus WhatsApp, Slack und Teams. Wenn du möchtest, lädt sie auch mehr, siehe „Wie weit zurück“ weiter unten. Du kannst danach suchen, auch nach Bedeutung. Sie werden in Threads angezeigt, und im [Kalender](calendar.md) siehst du vergangene Meetings.

Bei jeder Verbindung unter **Verbindungen** steht, wie weit sie zurückreicht, zum Beispiel **Verlauf: bis November 2025**.

## Was deinem Graph hinzugefügt wird

Dein [Graph](graph.md) berücksichtigt, wie nah du anderen Menschen stehst, wann du zuletzt mit ihnen gesprochen hast, wer wen kennt und welche Personen und Organisationen es gibt. Auch in der Timeline einer Person oder Organisation werden die Daten angezeigt, damit der letzte Kontakt immer zu sehen ist. Antworten deiner Fleet auf die Frage „Wer kennt wen?“ berücksichtigen Daten aus Arbeitskonten. Dabei gelten dieselben [Freigaberegeln](sharing-rules.md) wie für neue E-Mails.

Berücksichtigt werden etwa die letzten 13 Monate. Ältere Daten kannst du durchsuchen und lesen.

## Was nie passiert

Aus älteren Daten wird nie eine Aufgabe oder ein Versprechen erstellt. Sie zählen nie als neu, lösen nie eine Prüfung aus und werden nie einem Projekt hinzugefügt. Persönliche Daten bleiben privat, wie persönliche E-Mails.

Abgesehen von der Suche nach Bedeutung liest dein KI-Modell diese Daten nur an vier Stellen:

- wenn eine Suche etwas findet, zum Beispiel für eine Frage oder eine gerade bearbeitete Aufgabe
- bei E-Mails mit Buchungsdetails, für [Reisen und Veranstaltungen](calendar.md#trips-and-events)
- für ein [Briefing vor Meetings](calendar.md#ready-for-your-meetings): Notizen zu früheren Meetings und einige ältere Nachrichten mit den Personen, die du triffst
- einmal pro Postfach die E-Mails, die du selbst geschrieben hast, um zu erkennen, wie du arbeitest. Siehe „Notizen aus älteren E-Mails“ weiter unten.

## Wann es läuft

Der Vorgang beginnt, nachdem deine Nachrichten zum ersten Mal geprüft wurden. Für jede Verbindung startet er erst, wenn deren erste Woche abgeschlossen ist. Das gilt auch für Verbindungen, die du später hinzufügst. Er läuft langsam im Hintergrund und pausiert, während eine Prüfung oder Synchronisierung läuft, wenn ein Dienst ihn zum Verlangsamen auffordert oder wenn auf deiner Machine wenig Speicherplatz frei ist. Neue Nachrichten haben immer Vorrang.

Sobald der Verlauf eines Postfachs geladen ist, liest deine Machine die gespeicherten E-Mails noch einmal, um Buchungs- und Ticketdetails zu erfassen. So werden auch ältere Buchungen unter [Reisen und Veranstaltungen](calendar.md#trips-and-events) angezeigt. Das läuft genauso langsam und pausiert aus denselben Gründen.

Verwendet werden die Zugriffsrechte, die jede Verbindung bereits hat. Du musst nichts Neues genehmigen.

## Notizen aus älteren E-Mails

Sobald der Verlauf und die neuen E-Mails eines Postfachs geladen sind, liest deine Machine einmal die E-Mails, die du selbst darin geschrieben hast, und merkt sich, wie du arbeitest: deine Preise und Konditionen, wie du Dinge erledigt haben möchtest und worum du dich kümmerst. Sie werden unter **Lernen**, **Was ich gelernt habe** angezeigt, jeweils mit dem Datum, an dem du die Notiz geschrieben hast, und deinen eigenen Worten. Du kannst jede Notiz **Bearbeiten** oder **Entfernen**. Eine entfernte Notiz wird nicht wieder hinzugefügt.

- Es zählen nur deine eigenen Worte. Was andere dich gefragt haben, sagt nichts darüber aus, wie du arbeitest.
- Was du einem Kunden mitgeteilt hast, bleibt auf dessen Graph-Seite, außer aus deinen Worten geht hervor, dass es deine Arbeitsweise für alle ist, oder du hast es nur deinen eigenen Kolleginnen und Kollegen mitgeteilt. Mehrere Personen bei einem Kunden gelten weiterhin als ein Kunde. Ein Angebot für einen Kunden bleibt auch dann bei diesem Kunden, wenn du es einer Kollegin oder einem Kollegen mitgeteilt hast.
- Wenn eine neuere E-Mail von dir etwas ändert, gilt die neuere Angabe.
- Jedes Postfach wird einzeln ausgewertet, in jeder Sprache, in der du schreibst.
- Eine Regel, die du zweimal mit anderen Worten, aus zwei Blickwinkeln oder in Teilen geschrieben hast, zum Beispiel ein Ziel und der dazugehörige Sollwert, wird nur einmal gespeichert.
- Eine Notiz, in der nur „er“ oder „sie“ stehen würde, nennt die Person, wenn sie aus deiner Nachricht hervorgeht, oder lässt sie weg.
- Die Einordnung als Arbeit oder Privat richtet sich danach, warum etwas so ist: Ein Abend, den du für deinen Chor freihältst, ist privat, auch wenn du es einem Kunden mitgeteilt hast. Private Notizen werden nicht in der Arbeit verwendet.
- Es wird nie eine Aufgabe, ein Versprechen oder eine Antwort erstellt. Was vorbei ist, bleibt vorbei.

Der Vorgang läuft nach der ersten Prüfung im Hintergrund, hält sich wie andere Hintergrundaufgaben an die Grenzen deines Tarifs und verwendet pro Postfach höchstens 8 kurze Durchläufe. Mit `history_notes: false` in der Einstellungsdatei kannst du ihn ausschalten.

## Wie weit zurück

Etwa ein Jahr. Um den Zeitraum für eine Verbindung zu ändern, öffne ihre Karte unter **Verbindungen**, dann **Details**, und wähle **Verlauf**: **Aus**, **1 Jahr**, **2 Jahre** oder **Alle**. Bei einem längeren Zeitraum wird dort weitergemacht, wo der Vorgang aufgehört hat. Bei einem kürzeren Zeitraum bleiben die bereits geladenen Daten erhalten. Auf deinem eigenen Computer legt `history_days` in der Einstellungsdatei den Zeitraum für alle Verbindungen fest. Mit 0 wird er ausgeschaltet, oder mit `"all"`. Telegram und andere Quellen laden keinen älteren Verlauf.

**Alle** reicht so weit zurück, wie es die Quelle zulässt, und wird im selben langsamen Tempo geladen. Neue Nachrichten und das erste oder zweite Jahr jeder anderen Verbindung haben Vorrang. Ein Postfach mit 100.000 E-Mails dauert etwa eineinhalb Tage und benötigt 0.3 bis 1.5 GB Speicherplatz.

LinkedIn- und X-Nachrichten reichen 90 Tage zurück. Sie werden sehr langsam gelesen: einige wenige kleine Abrufe pro Stunde, nur tagsüber. Wenn die Website den Zugriff einschränkt, wird einen Tag lang nichts abgerufen, damit dein Konto sicher bleibt (`social_history_days`, mit 0 wird der Vorgang ausgeschaltet).
