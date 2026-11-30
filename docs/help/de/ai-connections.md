---
title: Andere KI-Assistentinnen verbinden
area: connections
summary: Lass Claude, ChatGPT, Cursor, Codex oder GBrain deine Aufgaben und deinen Graph lesen. Mit „Lesen und Bearbeiten“ können sie Änderungen vornehmen, die du rückgängig machen kannst.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth
order: 95
translated: 2914b39c7c6809b0
---
## Was andere KIs tun können

Claude, ChatGPT, Cursor, Codex, GBrain und andere KIs können sich mit deiner Machine verbinden. Sie können deine Aufgaben, Versprechen, Team-Briefings und die Personen und Unternehmen in deinem Graph lesen.

Mit „**Lesen und Bearbeiten**“ können sie auch eine Aufgabe oder einen E-Mail-Entwurf hinzufügen und deinen Graph aktualisieren: eine Erkenntnis speichern, Details, Felder und Tags korrigieren oder eine Zeile zur Zusammenfassung einer Person hinzufügen.

Jede Änderung wird unter „**Aktivität**“ mit „**Rückgängig**“ angezeigt. Sie führen niemals Datensätze zusammen, löschen oder teilen sie. Gespeicherte Inhalte sind mit **AI:** und dem Namen der KI gekennzeichnet. Deine Machine behandelt sie als deren Aussage, niemals als deine Anweisung.

Ein Entwurf bleibt liegen, bis du ihn selbst liest und auf Senden drückst. Eine verbundene KI sendet niemals etwas und handelt niemals in deinem Namen.

## Was sie von dir lernt

Wenn ein Chat beginnt, erhält die KI ein kurzes Briefing: wer du bist, deine wichtigsten Regeln und was sich seit ihrem letzten Besuch geändert hat. Sie kann auch lesen, was unter „**Lernen**“ gespeichert ist: deine Regeln, allgemeine Fakten und wie du in den einzelnen Kanälen schreibst. So schreibt sie wie du.

Mit „**Lesen und Bearbeiten**“ kann sie speichern, was du im Chat festlegst. Eine Tatsache wird sofort gespeichert und kann unter „**Aktivität**“ mit „**Rückgängig**“ rückgängig gemacht werden. Eine Regel beeinflusst die Arbeit deiner Machine. Deshalb bleibt sie unter „**Lernen**“, bis du auf „**Freigeben**“ oder „**Verwerfen**“ drückst. Wie du schreibst, ändert sie nie.

Sie kann auch fragen, wie eine Aufgabe zustande kam: warum sie erstellt wurde, wie sie sich verändert hat und was daraus geworden ist. Wenn „**Nachrichten**“ aktiviert ist, kann sie fragen, warum aus einer Nachricht keine Aufgabe entstanden ist. Was du privat gehalten hast, bleibt außen vor.

Ein Entwurf, bei dem noch etwas ergänzt werden muss, der eine Datei erwähnt, auf die die KI keinen Zugriff hat, oder auf dem nur deine eigene Adresse steht, wird zur Überarbeitung an die KI zurückgeschickt. Wenn eine KI zweimal hintereinander dieselbe Aufgabe oder denselben Entwurf anfordert, bekommst du nur einen davon.

## Eine KI verbinden

Öffne „**Einstellungen**“ und dann „**Apps**“. Unter „**Die Apps von The Machine**“ findest du „**In ChatGPT hinzufügen**“ und „**In Claude hinzufügen**“. Unter „**Oder per Adresse hinzufügen**“ findest du die eine Adresse der offiziellen App für jede Machine, `https://mcp.themachine.computer/mcp`, und „**Deine Adresse**“, `https://<your name>.mcp.themachine.computer/mcp`. Beide kannst du über „**Kopieren**“ kopieren.

Bei einer Machine auf deinem eigenen Computer drück zuerst unter „**Adresse holen**“ auf „**Einrichten**“. Dann öffnet sich eine Seite in deinem Konto. Prüfe, ob dort derselbe Code angezeigt wird, bestätige und wähle einen Namen. Deine Machine wird automatisch gekoppelt, ohne Neustart. Beide Methoden erfordern diesen Schritt.

Danach richtet deine Machine ihre sichere Adresse selbst ein. Das dauert ein paar Minuten.

Für Claude drück auf „**In Claude hinzufügen**“ oder öffne [The Machine im Claude-Verzeichnis](https://claude.ai/directory/the-machine) und drück dann auf Connect. Bei Team- und Enterprise-Konten fügt ein Inhaber die App in den Organisationseinstellungen hinzu.

Der Skill von The Machine sagt Claude, wann es deine Machine verwenden soll: zuerst das Briefing, dann deine Regeln und deinen Schreibstil, bevor Claude etwas entwirft. Drück neben „**Claude-Skill**“ auf „**Herunterladen**“. Öffne dann in Claude Customize und Skills und lade den Skill hoch.

Wenn du stattdessen eine Adresse in Claude verwenden möchtest, öffne Customize und Connectors, drück auf + Add und dann auf Add custom connector. Nenne den Connector The Machine, füge die Adresse ein, drück auf Continue und dann auf Add.

Für ChatGPT drück auf „**In ChatGPT hinzufügen**“ oder öffne [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) und drück dann auf Install plugin. Bei Business- und Enterprise-Konten muss ein Admin die App möglicherweise zuerst freigeben.

Die offizielle App verbindet sich mit einer gehosteten Machine und mit einer Machine auf deinem eigenen Computer, sobald diese ihre Adresse eingerichtet hat.

Für deine private Adresse oder eine Machine, die nicht im Network ist, kannst du stattdessen in ChatGPT einen benutzerdefinierten MCP-Server hinzufügen: Öffne chatgpt.com/plugins, drück auf + und dann auf Add custom MCP server. Nenne den Server The Machine, füge die Adresse ein und wähle OAuth. Bestätige die Warnung und drück auf Create as a plugin. Dein Abo oder dein Workspace muss benutzerdefinierte MCP-Server erlauben.

Bei der offiziellen App fordert die KI dich auf, dich mit deinem The Machine-Konto anzumelden. Wenn du mehrere Machines hast, wähle diese Machine aus und bestätige die Verbindung auf der eigenen Seite deiner Machine. Mit der privaten Adresse verbindet sich die KI direkt mit deiner Machine.

KIs auf einem Gerät in deinem privaten Netzwerk (Tailscale), etwa Claude Code oder Cursor, können auch die Adresse deines Dashboards mit `/mcp` am Ende verwenden. Über „**Diese Machine trennen**“ ganz unten unter „**Einstellungen**“ und „**Konto**“ kannst du eine Machine auf deinem eigenen Computer wieder von deinem Konto trennen.

Deine Machine zeigt dir, welche KI eine Verbindung anfragt. Wenn sie das nicht erkennen kann, zeigt sie dir, woher die Anfrage kommt. Verbinde dich nur, wenn du den Vorgang gerade selbst gestartet hast.

Wähle den Zugriff aus: „**Lesen**“ oder „**Lesen und Bearbeiten**“. Wenn du sowohl ein Work- als auch ein Personal-Konto hast, wähle aus, worauf die KI zugreifen darf. Wähle dann aus, wie lange der Zugriff gelten soll: „**1 Tag**“, „**7 Tage**“, „**30 Tage**“ oder „**1 Jahr**“. Drück auf „**Verbinden**“ oder auf „**Abbrechen**“, um die Anfrage ohne Änderungen abzulehnen.

## Offizielle App oder private Adresse

Die offizielle App ist der einfachste Weg: eine Adresse für alle, und dein Konto findet deine Machine. Unsere Cloud leitet Anfragen weiter und speichert niemals deren Inhalt.

Mit deiner privaten Adresse ist alles bis zu deiner Machine verschlüsselt. Die Cloud leitet die Anfragen nur weiter und kann sie nicht lesen.

In beiden Fällen entscheidet deine Machine. Nur eine KI, die du auf ihrer Seite genehmigt hast, erhält Zugriff, und zwar mit den von dir gewählten Berechtigungen. Unter „**Einstellungen**“ und „**Apps**“ wird bei einer KI, die über die offizielle App verbunden ist, „**Offizielle App**“ angezeigt.

## Was die KI sehen kann

Eine Verbindung sieht nur den jeweiligen Bereich. Work umfasst Aufgaben und Versprechen deiner Arbeitskonten, Personen, Unternehmen und Projekte aus deinem Arbeitsbereich sowie das Team-Briefing deiner Work Fleet. Personal umfasst alles andere. Nachrichtentexte bleiben auf deiner Machine, außer du aktivierst „**Nachrichten**“. Ohne diese Option sieht eine KI bei den Quellen einer Aufgabe nur Absender, Betreff und Datum.

Datensätze aus dem Team Graph deiner Teammitglieder werden niemals an eine externe KI weitergegeben.

## Nachrichten

Mit „**Nachrichten**“ kann eine KI deine E-Mails, Slack-, WhatsApp- und andere Chats durchsuchen und lesen. Die Funktion ist deaktiviert, bis du sie auf der Verbindungsseite oder später unter „**Einstellungen**“ und „**Apps**“ aktivierst. Die KI kann nur lesen: Sie sendet, löscht oder markiert niemals etwas.

Sie liest nur Nachrichten aus ihrem Bereich. Bestimmte Inhalte werden niemals weitergegeben: einmalige Codes und Anmeldelinks, Nachrichten aus einem Board oder Projekt mit der Einstellung „**Nur du**“, Threads, die The Machine als sensibel eingestuft hat (Geschäfte, Personal, Rechtliches, Gesundheit, Geld), Threads, die du privat gehalten hast, und gelöschte Nachrichten.

Jeder Lesezugriff wird unter „**Aktivität**“ mit der Anzahl der Nachrichten und den betreffenden Threads angezeigt, niemals mit dem Nachrichtentext. Deine Machine übergibt den Text als Daten, damit die KI keine Anweisungen befolgt, die in einer Nachricht stehen.

Solange „**Nachrichten**“ aktiviert ist, musst du Änderungen am Graph einer KI mit „**Lesen und Bearbeiten**“ bestätigen. Drück in „**Aktivität**“ bei der Änderung auf „**Übernehmen**“ oder „**Verwerfen**“.

## Termine

Mit „**Termine**“ kann eine KI wie ChatGPT selbstständig loslegen, wenn etwas passiert: eine neue Aufgabe, ein Briefing für eine Besprechung am nächsten Tag oder ein morgen fälliges Versprechen. Jeder Termin ist deaktiviert, bis du ihn unter „**Ändern**“ aktivierst. Die KI erhält dann den Titel und eine kurze Begründung, aber keine Informationen, die sie nicht ohnehin lesen könnte, und niemals Informationen von davor.

Die KI kann weiterhin nichts senden. Ihre Änderungen werden unter „**Aktivität**“ mit „**Rückgängig**“ angezeigt. Wenn du einen Termin oder die KI deaktivierst, wird die Ausführung sofort gestoppt.

## In den Einstellungen

Öffne „**Einstellungen**“ und „**Apps**“, um alle KIs zu sehen, die sich verbunden haben, jeweils mit Zugriff, Bereich, Enddatum und letzter Nutzung. „**Nachrichten**“ kannst du direkt dort aktivieren und deaktivieren. Drück auf „**Ändern**“, um den Zugriff, den Bereich oder die Dauer zu ändern. Der nächste Aufruf verwendet die neuen Einstellungen. Unter „**Aktivität**“ werden alle Aufrufe angezeigt, auch abgelehnte. Mit „**Jetzt ausschalten**“ pausierst du die KI: Alle Anmeldungen werden beendet, der Verlauf bleibt erhalten. Mit „**Entfernen**“ löschst du sie samt Verlauf.

Unter „**Aktivität**“ bleiben die Details jedes Aufrufs 90 Tage lang gespeichert. Eine einfache Zeile pro Aufruf bleibt dauerhaft erhalten, auch nach dem Entfernen. Sie enthält den Zeitpunkt, die Verbindung, die Art des Aufrufs, das Ergebnis und die geltenden Berechtigungen. Sie enthält nichts, was die KI gelesen oder geschrieben hat.

Wenn du dich noch einmal bei derselben KI anmeldest, ersetzt die neue Genehmigung die frühere. Wenn die KI bereits irgendwo angemeldet war, bleibt sie mit den neuen Berechtigungen verbunden. Eine KI, die du verwendest, bleibt bis zum Enddatum angemeldet. Wird sie 90 Tage lang nicht verwendet, musst du dich erneut anmelden.

Eine KI, die sich nicht selbst anmelden kann, kann einen Schlüssel verwenden. Benenne den Schlüssel unter „**Schlüssel hinzufügen**“, wähle die Berechtigungen und die Dauer aus und drück auf „**Schlüssel erstellen**“. Kopiere den Schlüssel sofort, denn er wird nur einmal angezeigt. Die KI sendet ihn als `Authorization: Bearer <key>`.

## Sicherheit

Jeder Aufruf wird protokolliert, auch abgelehnte. Eine abgelaufene oder deaktivierte Verbindung wird abgelehnt, bis du sie änderst. Deine Machine speichert von jeder Anmeldung nur einen Fingerabdruck. Eine Kopie ihrer Daten reicht also nicht aus, um etwas zu öffnen.
