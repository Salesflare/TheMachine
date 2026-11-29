---
title: Verlauf
area: connections
summary: Standardmäßig ein Jahr ältere E-Mails, Meetings sowie WhatsApp-, Slack- und Teams-Nachrichten oder alles, wenn du das auswählst. Durchsuche und lies sie, um deine Kontakte besser zu kennen. Daraus wird nie eine Aufgabe.
covers: history
code: machine/app/history.py, machine/store/history.py, machine/store/graph_history.py
keywords: older messages, backfill, archive, past emails, all history, how far back
translated: 5629d9da33b3629c
---
## Was gespeichert wird

Deine Machine importiert etwa ein Jahr ältere E-Mails, Meetings sowie WhatsApp-, Slack- und Teams-Nachrichten oder mehr, wenn du das auswählst (siehe „Wie weit zurück“, weiter unten). Über die Suche findest du sie auch nach ihrer Bedeutung. Threads zeigen sie ebenfalls an, und im [Kalender](calendar.md) siehst du vergangene Meetings.

Bei jeder Verbindung unter **Verbindungen** siehst du, wie weit zurück sie reicht, zum Beispiel **Verlauf: zurück bis** November 2025.

## Was zu deinem Graph hinzugefügt wird

Dein [Graph](graph.md) berücksichtigt diese Daten: wie eng du mit anderen verbunden bist, wann du zuletzt mit jemandem gesprochen hast, wer wen kennt und welche Personen und Organisationen es gibt. Sie erscheinen auch in der Timeline einer Person oder Organisation, damit der letzte Kontakt immer sichtbar ist. Bei Antworten deiner Fleet auf die Frage „Wer kennt jemanden?“ werden auch Daten aus geschäftlichen Konten berücksichtigt. Dabei gelten dieselben [Freigaberegeln](sharing-rules.md) wie für neue E-Mails.

Berücksichtigt werden etwa die letzten 13 Monate. Ältere Daten kannst du durchsuchen und lesen.

## Was damit nie passiert

Daraus wird nie eine Aufgabe oder ein Versprechen. Die Daten zählen nie als neu, lösen nie eine Prüfung aus und werden nie zu einem Projekt hinzugefügt. Persönliche Daten bleiben privat, genau wie persönliche E-Mails.

Abgesehen von der Suche nach Bedeutung liest dein KI-Modell diese Daten nur an vier Stellen:

- in den Suchergebnissen, zum Beispiel bei einer Frage von dir oder einer bearbeiteten Aufgabe
- in E-Mails mit Buchungsdetails, für [Reisen und Veranstaltungen](calendar.md#trips-and-events)
- in einem [Meeting-Briefing](calendar.md#ready-for-your-meetings): Notizen früherer Meetings und einige ältere Nachrichten mit den Personen, die du triffst
- einmal pro Postfach in den E-Mails, die du selbst geschrieben hast, um zu lernen, wie du arbeitest (siehe „Notizen aus deinen älteren E-Mails“, weiter unten)

## Wann es läuft

Der Vorgang beginnt nach dem ersten Durchsehen deiner Nachrichten. Bei jeder Verbindung startet er erst, wenn ihre erste Woche abgeschlossen ist. Das gilt auch für Verbindungen, die du später hinzufügst. Er läuft langsam im Hintergrund und pausiert, während eine Prüfung oder Synchronisierung läuft, wenn ein Dienst darum bittet, langsamer vorzugehen, oder wenn deiner Machine der Speicherplatz ausgeht. Neue Nachrichten haben immer Vorrang.

Sobald der Verlauf eines Postfachs importiert ist, liest deine Machine die gespeicherten E-Mails noch einmal, um Buchungs- und Ticketdetails zu finden. So erscheinen auch ältere Buchungen unter [Reisen und Veranstaltungen](calendar.md#trips-and-events). Der Vorgang läuft genauso langsam und pausiert aus denselben Gründen.

Dabei werden die Zugriffsrechte genutzt, die jede Verbindung bereits hat. Du musst nichts Neues freigeben.

## Notizen aus deinen älteren E-Mails

Sobald der Verlauf und die neuen E-Mails eines Postfachs importiert sind, liest deine Machine einmal die E-Mails, die du selbst darin geschrieben hast, und hält fest, wie du arbeitest: deine Preise und Konditionen, wie du Dinge gern erledigst und wofür du zuständig bist. Die Erkenntnisse findest du unter **Lernen** und **Was ich gelernt habe**. Zu jeder gehören das Datum, an dem du sie geschrieben hast, und deine eigenen Worte. Du kannst sie **Bearbeiten** oder **Entfernen**. Entfernte Erkenntnisse kommen nicht wieder.

- Es zählen nur deine eigenen Worte. Was jemand anderes gefragt hat, sagt nichts darüber aus, wie du arbeitest.
- Was du einem einzelnen Kunden mitgeteilt hast, bleibt diesem Kunden zugeordnet und erscheint auf seiner Graph-Seite. Eine Ausnahme gilt, wenn deine Worte zeigen, dass du generell so arbeitest, oder wenn du es nur deinen eigenen Kolleginnen und Kollegen mitgeteilt hast. Mehrere Ansprechpersonen bei einem Kunden zählen weiterhin als ein Kunde. Auch ein Angebot für einen einzelnen Kunden bleibt diesem Kunden zugeordnet, wenn du es einer Kollegin oder einem Kollegen mitgeteilt hast.
- Wenn du etwas in einer neueren E-Mail anders schreibst, gilt die neuere Version.
- Jedes Postfach wird einzeln ausgewertet, unabhängig davon, in welcher Sprache du schreibst.
- Dieselbe Regel, die du zweimal formulierst, mit anderen Worten oder aus zwei Blickwinkeln, oder in Teilen (ein Ziel und der dazugehörige Sollwert), wird nur einmal gespeichert.
- Wenn eine Notiz nur „ihn“ oder „sie“ sagen würde, wird anhand deiner Nachricht ergänzt, um wen es geht, oder die Notiz wird weggelassen.
- Ob etwas zur Arbeit oder zum Privaten gehört, richtet sich danach, warum es so ist. Ein Abend, den du für deinen Chor freihältst, ist privat, auch wenn du es einem Kunden mitgeteilt hast. Private Notizen bleiben aus der Arbeit heraus.
- Daraus wird nie eine Aufgabe, ein Versprechen oder eine Antwort. Was vorbei ist, bleibt vorbei.

Der Vorgang läuft nach dem ersten Durchsehen im Hintergrund, hält sich wie andere Hintergrundaufgaben an die Grenzen deines Tarifs und umfasst höchstens 8 kurze Durchläufe pro Postfach. Mit `history_notes: false` in der Einstellungsdatei kannst du ihn ausschalten.

## Wie weit zurück

Etwa ein Jahr. Um den Zeitraum für eine Verbindung zu ändern, öffne ihre Karte unter **Verbindungen**, dann **Details**, und wähle **Verlauf**: **Aus**, **1 Jahr**, **2 Jahre** oder **Alle**. Bei einem längeren Zeitraum macht der Import dort weiter, wo er aufgehört hat. Bei einem kürzeren Zeitraum bleiben die bereits importierten Daten erhalten. Auf deinem eigenen Computer gilt der Wert von `history_days` in der Einstellungsdatei für alle Verbindungen (0 schaltet den Import aus, oder `"all"`). Telegram und andere Quellen importieren keine älteren Daten.

Mit **Alle** wird so weit zurückgegangen, wie es die Quelle erlaubt, und zwar im selben langsamen Tempo. Neue Nachrichten sowie das erste oder zweite Jahr jeder anderen Verbindung haben Vorrang. Bei einem Postfach mit 100.000 E-Mails dauert es etwa eineinhalb Tage und benötigt 0,3 bis 1,5 GB Speicherplatz.

LinkedIn- und X-Nachrichten reichen 90 Tage zurück und werden sehr langsam gelesen: nur tagsüber, ein paar kurze Lesevorgänge pro Stunde. Wenn die Website Anfragen zurückweist, wird einen Tag lang pausiert, damit dein Konto sicher bleibt (`social_history_days`, 0 schaltet den Import aus).
