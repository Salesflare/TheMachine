---
title: Verlauf
area: connections
summary: Standardmäßig ein Jahr ältere E-Mails, Meetings, Chats und Notion-Seiten oder alles davon, um danach zu suchen, sie zu lesen und deine Kontakte besser kennenzulernen. Nie eine Aufgabe.
covers: history
code: machine/app/history.py, machine/store/history.py, machine/store/graph_history.py
keywords: older messages, backfill, archive, past emails, all history, how far back
translated: 0c5e663896b16554
---
## Was gespeichert wird

Deine Machine lädt etwa ein Jahr ältere E-Mails, Meetings, [Notion](notion.md)-Seiten sowie Nachrichten aus WhatsApp, Slack und Teams oder mehr, wenn du das auswählst (siehe „Wie weit zurück“, weiter unten). Du kannst danach suchen, auch nach Bedeutung. In Threads werden sie ebenfalls angezeigt, und im [Kalender](calendar.md) siehst du vergangene Meetings.

Bei jeder Verbindung unter **Verbindungen** steht, wie weit sie zurückreicht, zum Beispiel **Verlauf: zurück bis** November 2025.

## Was deinem Graph hinzugefügt wird

Dein [Graph](graph.md) zählt diese Informationen mit: wie eng du mit Menschen verbunden bist, wann du zuletzt mit ihnen gesprochen hast, wer wen kennt und wer die Personen und Organisationen sind. Auch die Timeline einer Person oder Organisation zeigt diese Informationen, damit immer zu sehen ist, wann der letzte Kontakt war. Die Antworten deiner Fleet auf die Frage, wer jemanden kennt, beziehen sie aus Arbeitskonten ein, gemäß denselben [Freigaberegeln](sharing-rules.md) wie bei neuen E-Mails.

Berücksichtigt werden etwa die letzten 13 Monate. Ältere Informationen kannst du suchen und lesen.

## Was der Verlauf nie tut

Der Verlauf allein erstellt nie eine Aufgabe oder ein Versprechen, gilt nie als neu, startet nie eine Prüfung und wird keinem Projekt hinzugefügt. Private Informationen bleiben privat, genau wie private E-Mails.

Auch eine Nachricht, die älter als einen Monat ist und erst jetzt auftaucht, zählt zum Verlauf, zum Beispiel eine alte E-Mail, die du archivierst oder in einen anderen Ordner verschiebst. Aufgaben, die vorher aus solchen E-Mails erstellt wurden und die du nicht bearbeitet hast, werden einmalig als „Nicht nötig“ geschlossen. Einen Tag lang kannst du sie rückgängig machen.

Abgesehen von der Suche nach Bedeutung liest dein KI-Modell diese Informationen an folgenden Stellen:

- in Suchergebnissen, zum Beispiel bei einer Frage von dir oder wenn eine Aufgabe bearbeitet wird
- in E-Mails mit Buchungsdetails für [Reisen und Veranstaltungen](calendar.md#trips-and-events)
- in einem [Meeting-Briefing](calendar.md#ready-for-your-meetings): Notizen früherer Meetings und einige ältere Nachrichten mit den Personen, die du triffst
- in Nachrichten, die du selbst geschrieben hast, um zu lernen, wie du arbeitest. Dazu gehören dauerhafte Entscheidungen, die Gründe dafür, von dir genannte Alternativen und Annahmen
- wenn du **Was hat sich geändert?** in [Routinen](routines.md) hinzufügst: ältere E-Mails und Chatnachrichten, die zu neuen Nachrichten auf derselben Seite passen, also Arbeit oder Privates

## Wann der Verlauf geladen wird

Der Vorgang beginnt nach dem ersten Durchsehen deiner Nachrichten. Für jede Verbindung startet er erst, wenn ihre erste Woche vergangen ist. Das gilt auch für Verbindungen, die du später hinzufügst. Der Vorgang läuft langsam im Hintergrund und pausiert, während eine Prüfung oder Synchronisierung läuft, wenn ein Dienst darum bittet, langsamer zu machen, oder wenn deiner Machine der Speicherplatz ausgeht. Neue Nachrichten haben immer Vorrang.

Sobald der Verlauf eines Postfachs geladen ist, liest deine Machine die gespeicherten E-Mails noch einmal, um Buchungs- und Ticketdetails zu finden. So werden auch ältere Buchungen unter [Reisen und Veranstaltungen](calendar.md#trips-and-events) angezeigt. Das dauert genauso lange und wird aus denselben Gründen pausiert.

Dabei werden die Zugriffsrechte genutzt, die für die jeweilige Verbindung bereits gelten. Du musst nichts Neues genehmigen.

## Nach einer längeren Pause

Wenn eine Verbindung länger als eine Woche nicht gelesen werden konnte, zum Beispiel weil ein Computer über die Feiertage ausgeschaltet war, werden zuerst die Nachrichten der letzten Woche geladen. Danach liest deine Machine ab dem Punkt weiter, an dem sie aufgehört hat, bis zu 90 Tage zurück und nach und nach. Nachrichten, die weniger als einen Monat alt sind, können noch zu einer Aufgabe werden. Ältere Nachrichten werden als Verlauf gespeichert.

## Notizen aus deinen eigenen Nachrichten

Sobald der Verlauf und die neuen Nachrichten eines Gmail-Postfachs geladen sind, liest deine Machine einmal die E-Mails, die du selbst geschrieben hast, und merkt sich, wie du arbeitest: deine Preise und Bedingungen, wie du Dinge gern erledigst und was du übernimmst.

Auch Slack-, Teams-, WhatsApp-, Telegram-, Signal-, LinkedIn-, X- und andere Nachrichten zu lesen und ungefähr einmal täglich neu hinzukommende Nachrichten auszuwerten, wird gerade getestet: Mit `history_notes_channels` im [Konfigurationsleitfaden](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md) kannst du die Funktion einschalten.

Die Einträge erscheinen unter **Lernen**, **Was ich gelernt habe**. Zu jedem stehen der Ort und Zeitpunkt, an dem du ihn geschrieben hast, sowie deine eigenen Worte. Du kannst jeden Eintrag **Bearbeiten** oder **Entfernen**. Entfernte Einträge kommen nie wieder, auch wenn du dasselbe noch einmal sagst.

- Es zählen nur deine eigenen Worte. Was jemand anderes gefragt hat, sagt nichts darüber aus, wie du arbeitest. Dasselbe gilt für eine Reaktion, ein Zitat oder eine weitergeleitete Nachricht.
- Gespeichert wird nur, was dauerhaft gilt: „Ich nehme nie vor 10 Uhr Anrufe an“ bleibt erhalten, „Schick es morgen“ nicht.
- Was du einem Kunden gesagt hast, bleibt bei diesem Kunden. Nur was du ausschließlich deinen eigenen Kollegen gesagt hast, gilt für alle.
- Was du über dich selbst, dein Produkt oder dein Zuhause sagst, wird als deine Information gespeichert, unter „Was ich gelernt habe“, nie unter der Person, zu der du es gesagt hast. Auf deren Seite stehen nur Informationen über sie, zum Beispiel ihr Preis oder ihre Bestellung, wenn du sie namentlich erwähnt hast.
- Gelesen werden nur Informationen, die deine Machine bereits hat. Dafür wird bei Slack, WhatsApp oder einem anderen Dienst nichts angefragt.
- Was du einem Kunden gesagt hast, bleibt auf der Graph-Seite dieses Kunden. Für alle gilt es nur, wenn du es ausschließlich deinen eigenen Kollegen gesagt hast, per E-Mail oder Direktnachricht. Gruppenchats und Slack-Kanäle legen nie eine Regel für alle fest. Mehrere Personen bei einem Kunden zählen weiterhin als ein Kunde. Ein Angebot für einen Kunden bleibt auch dann diesem Kunden zugeordnet, wenn du es einem Kollegen erzählt hast. Aus anderen Gruppenchats wird nur gespeichert, was sich auf eine einzelne Person bezieht, zum Beispiel wer eine Aufgabe übernimmt.
- Wenn eine neuere Nachricht von dir etwas ändert, gilt die neuere Nachricht. Die ersetzte Information wird aus „Was ich gelernt habe“ entfernt. Unter **Änderungen** kannst du sie mit **Rückgängig** wiederherstellen. Eine ältere Nachricht, die später eintrifft, ersetzt nie eine neuere Information.
- Jede Verbindung wird einzeln ausgewertet, unabhängig davon, in welcher Sprache du schreibst.
- Eine Regel, die du zweimal anders formuliert, von zwei Seiten oder in Teilen genannt hast, zum Beispiel ein Ziel und dessen Sollwert, wird nur einmal gespeichert.
- Bei einer Notiz, die nur „er“ oder „sie“ sagen würde, wird anhand deiner Nachricht ergänzt, um wen es geht, oder die Notiz wird ausgelassen.
- Ob etwas zur Arbeit oder zum Privaten gehört, richtet sich danach, warum es so ist: Ein Abend, den du für deinen Chor freihältst, ist privat, auch wenn du es einem Kunden gesagt hast. Private Notizen bleiben aus der Arbeit heraus.
- Nie eine Aufgabe, ein Versprechen oder eine Antwort. Was vorbei ist, bleibt vorbei.

Der Vorgang läuft nach dem ersten Durchsehen im Hintergrund. Er wartet, während eine Prüfung läuft oder eine Aufgabe vorbereitet wird, beachtet wie andere Hintergrundaufgaben die Grenzen deines Tarifs und nutzt pro Durchlauf höchstens 8 kurze Verarbeitungsschritte. Mit `history_notes: false` in der Einstellungsdatei kannst du ihn ausschalten.

## Wie weit zurück

Etwa ein Jahr. Um den Zeitraum für eine Verbindung zu ändern, öffne ihre Karte unter **Verbindungen**, dann **Details**, und wähle **Verlauf**: **Aus**, **1 Jahr**, **2 Jahre** oder **Alle**. Bei einem längeren Zeitraum wird ab dem Punkt weitergeladen, an dem der Vorgang aufgehört hat. Bei einem kürzeren Zeitraum bleiben die bereits geladenen Informationen erhalten. Auf deinem eigenen Computer legt `history_days` in der Einstellungsdatei den Zeitraum für alle Verbindungen fest (0 schaltet ihn aus, oder `"all"`). Telegram und andere Quellen laden keinen älteren Verlauf.

**Alle** reicht so weit zurück, wie es die Quelle erlaubt, und wird genauso langsam geladen. Neue Nachrichten und das erste oder zweite Jahr jeder anderen Verbindung haben Vorrang. Bei einem Postfach mit 100,000 E-Mails dauert es etwa anderthalb Tage und benötigt 0.3 bis 1.5 GB Speicherplatz.

LinkedIn- und X-Nachrichten reichen 90 Tage zurück und werden sehr langsam gelesen: ein paar kurze Lesevorgänge pro Stunde, nur tagsüber. Wenn die Website sich dagegen wehrt, werden sie einen Tag lang ausgesetzt, damit dein Konto geschützt bleibt (`social_history_days`, 0 schaltet den Vorgang aus).
