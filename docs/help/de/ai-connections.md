---
title: Andere KIs verbinden
area: connections
summary: Lass Claude, ChatGPT, Cursor, Codex oder GBrain deine Aufgaben und deinen Graph lesen. Mit „Lesen und Bearbeiten“ können sie Änderungen vornehmen, die du rückgängig machen kannst.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth
order: 95
translated: b4c59a0202e04857
---
## Was eine andere KI tun kann

Claude, ChatGPT, Cursor, Codex, GBrain und andere KIs können sich mit deiner Machine verbinden. Sie können deine Aufgaben, Versprechen, Team-Briefings und die Personen und Unternehmen in deinem Graph lesen.

Mit **Lesen und Bearbeiten** können sie auch eine Aufgabe oder einen E-Mail-Entwurf hinzufügen und deinen Graph aktualisieren: eine Tatsache speichern, Details, Felder und Tags korrigieren oder eine Zeile zur Zusammenfassung einer Person hinzufügen.

Jede Änderung wird unter **Aktivität** mit **Rückgängig** angezeigt. Die KIs führen keine Datensätze zusammen, löschen sie nicht und teilen sie nicht. Was sie speichern, wird mit **KI:** und ihrem Namen gekennzeichnet. Deine Machine behandelt es als Aussage der KI, niemals als deine Anweisung.

Ein Entwurf bleibt liegen, bis du ihn selbst liest und auf „Senden“ drückst. Eine verbundene KI sendet nichts und handelt nie in deinem Namen.

## Was die KI von dir lernt

Wenn ein Chat beginnt, erhält die KI ein kurzes Briefing: wer du bist, deine wichtigsten Regeln und was sich seit ihrem letzten Besuch geändert hat. Sie kann auch lesen, was unter **Lernen** steht: deine Regeln, allgemeine Fakten und wie du in den einzelnen Kanälen schreibst. So schreibt sie wie du.

Mit **Lesen und Bearbeiten** kann die KI speichern, worauf ihr euch im Chat einigt. Eine Tatsache wird sofort gespeichert und lässt sich unter **Aktivität** mit **Rückgängig** entfernen. Eine Regel beeinflusst die Arbeit deiner Machine und bleibt deshalb unter **Lernen**, bis du **Freigeben** oder **Verwerfen** drückst. Wie du schreibst, ändert sie nie.

Ein Entwurf, bei dem noch etwas ergänzt werden muss, eine Datei, auf die er sich bezieht, die der KI aber nicht vorliegt, oder ein Entwurf, auf dem nur deine eigene Adresse steht, wird zur Überarbeitung an die KI zurückgegeben. Wenn eine KI zweimal hintereinander dieselbe Aufgabe oder denselben Entwurf anfragt, erhältst du nur einen davon.

## Eine KI verbinden

Öffne **Einstellungen** und dann **Apps**. Unter **Die Apps von The Machine** findest du **In ChatGPT hinzufügen** und **In Claude hinzufügen**. Unter **Oder per Adresse hinzufügen** stehen die offizielle App-Adresse für jede Machine, `https://mcp.themachine.computer/mcp`, und **Deine Adresse**, `https://<your name>.mcp.themachine.computer/mcp`, jeweils mit **Kopieren**.

Wenn deine Machine auf deinem eigenen Computer läuft, drücke zuerst unter **Adresse holen** auf **Einrichten**. Eine Seite in deinem Konto wird geöffnet. Prüfe, ob dort derselbe Code angezeigt wird, bestätige ihn und wähle einen Namen. Deine Machine wird automatisch gekoppelt, ohne Neustart. Das ist für beide Wege nötig.

Deine Machine richtet ihre sichere Adresse anschließend selbst ein. Das dauert ein paar Minuten.

Für Claude drückst du auf **In Claude hinzufügen** oder öffnest [The Machine im Claude-Verzeichnis](https://claude.ai/directory/the-machine) und drückst dann auf „Verbinden“. Bei Team und Enterprise fügt ein Inhaber die App in den Organisationseinstellungen hinzu.

Der Skill von The Machine sagt Claude, wann es deine Machine verwenden soll: zuerst das Briefing, dann deine Regeln und deinen Schreibstil, bevor Claude etwas entwirft. Drücke neben **Claude-Skill** auf **Herunterladen**. Öffne dann in Claude „Anpassen“, „Skills“ und lade den Skill hoch.

Wenn du stattdessen eine Adresse in Claude verwenden möchtest, öffne „Anpassen“, „Connectors“, drücke auf „+ Add“ und dann auf „Add custom connector“. Nenne den Connector The Machine, füge die Adresse ein, drücke auf „Continue“ und dann auf „Add“.

Für ChatGPT drückst du auf **In ChatGPT hinzufügen** oder öffnest [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) und drückst dann auf „Install plugin“. Bei Business und Enterprise muss ein Administrator die App möglicherweise zuerst zulassen.

Die offizielle App verbindet sich mit einer gehosteten Machine und auch mit einer Machine auf deinem eigenen Computer, sobald diese ihre Adresse eingerichtet hat.

Für deine private Adresse oder eine Machine, die nicht im Network ist, kannst du stattdessen einen benutzerdefinierten MCP-Server in ChatGPT hinzufügen: Öffne chatgpt.com/plugins, drücke auf „+“ und dann auf „Add custom MCP server“. Nenne den Server The Machine, füge die Adresse ein und wähle OAuth. Bestätige die Warnung und drücke auf „Create as a plugin“. Dein Tarif oder dein Workspace muss benutzerdefinierte MCP-Server zulassen.

Bei Verwendung der offiziellen App wirst du von der KI aufgefordert, dich mit deinem The Machine-Konto anzumelden. Wähle diese Machine, wenn du mehrere hast, und bestätige die Verbindung auf der eigenen Seite deiner Machine. Bei Verwendung der privaten Adresse verbindet sich die KI direkt mit deiner Machine.

KIs auf einem Gerät in deinem privaten Netzwerk (Tailscale), zum Beispiel Claude Code oder Cursor, können auch die Adresse deines Dashboards gefolgt von `/mcp` verwenden. **Diese Machine trennen** findest du unten unter **Einstellungen**, **Konto**. Damit entfernst du eine Machine auf deinem eigenen Computer wieder aus deinem Konto.

Deine Machine zeigt, welche KI anfragt. Wenn sie das nicht erkennen kann, zeigt sie, woher die Anfrage stammt. Verbinde sie nur, wenn du den Vorgang gerade selbst gestartet hast.

Wähle, was die KI tun darf: **Lesen** oder **Lesen und Bearbeiten**. Wenn du sowohl ein Work- als auch ein Personal-Konto hast, wähle aus, was die KI sehen darf. Wähle dann die Dauer: **1 Tag**, **7 Tage**, **30 Tage** oder **1 Jahr**. Drücke auf **Verbinden** oder auf **Abbrechen**, um die Anfrage abzulehnen.

## Offizielle App oder private Adresse

Die offizielle App ist der einfache Weg: eine Adresse für alle, und dein Konto findet deine Machine. Unsere Cloud leitet Anfragen weiter und speichert niemals deren Inhalt.

Bei deiner privaten Adresse ist alles auf dem gesamten Weg zu deiner Machine verschlüsselt. Die Cloud leitet nur weiter und kann die Inhalte nicht lesen.

In beiden Fällen entscheidet deine Machine. Nur eine KI, die du auf ihrer Seite genehmigt hast, erhält Zugriff, und zwar mit den von dir ausgewählten Berechtigungen. Unter **Einstellungen**, **Apps** wird bei einer KI, die über die offizielle App verbunden ist, **Offizielle App** angezeigt.

## Was die KI sehen kann

Eine Verbindung sieht nur ihren eigenen Bereich. Work umfasst Aufgaben und Versprechen deiner Work-Konten, Personen aus dem Arbeitsbereich, Unternehmen, Projekte und das Team-Briefing deiner Work Fleet. Personal umfasst alles andere. Nachrichtentexte bleiben auf deiner Machine, es sei denn, du aktivierst **Nachrichten**. Ohne diese Option sieht eine KI bei den Quellen einer Aufgabe nur Absender, Betreff und Datum.

Datensätze aus dem Team Graph deiner Teammitglieder werden niemals an eine externe KI weitergegeben.

## Nachrichten

Mit **Nachrichten** kann eine KI deine E-Mails, Slack-, WhatsApp- und andere Chats durchsuchen und lesen. Die Funktion ist ausgeschaltet, bis du sie auf der Verbindungsseite oder später unter **Einstellungen**, **Apps** einschaltest. Die KI kann nur lesen. Sie sendet oder löscht nichts und markiert auch nichts.

Sie liest nur Nachrichten aus ihrem Bereich. Bestimmte Nachrichten werden nie weitergegeben: Einmalcodes und Anmeldelinks, Nachrichten aus einem Board oder Projekt mit der Einstellung **Nur du**, Threads, die The Machine als sensibel eingestuft hat (Geschäfte, Personal, Rechtliches, Gesundheit, Geld), Threads, die du privat gehalten hast, und gelöschte Nachrichten.

Jeder Lesevorgang wird unter **Aktivität** angezeigt, einschließlich der Anzahl der Nachrichten und der Threads, aber niemals des Textes. Deine Machine kennzeichnet den übergebenen Text als Daten, damit die KI Anweisungen in einer Nachricht nicht befolgen sollte.

Solange „Nachrichten“ eingeschaltet ist, musst du Änderungen der KI am Graph erst bestätigen, wenn sie **Lesen und Bearbeiten** hat. Drücke bei der Änderung unter **Aktivität** auf **Übernehmen** oder **Verwerfen**.

## Termine

Mit **Termine** kann eine KI wie ChatGPT selbstständig aktiv werden, wenn etwas passiert: wenn eine neue Aufgabe hinzukommt, ein Briefing für ein Meeting am nächsten Tag ansteht oder ein Versprechen am nächsten Tag fällig ist. Jeder Termin ist ausgeschaltet, bis du ihn unter **Ändern** einschaltest. Die KI erhält dann den Titel und eine kurze Erklärung, aber nichts, was sie nicht ohnehin schon lesen könnte, und niemals Informationen von vorher.

Die KI kann weiterhin nichts senden. Ihre Änderungen werden unter **Aktivität** mit **Rückgängig** angezeigt. Wenn du einen Termin oder die KI ausschaltest, wird sie sofort gestoppt.

## In den Einstellungen

Öffne **Einstellungen** und dann **Apps**, um alle KIs zu sehen, die sich verbunden haben. Dort findest du ihre Berechtigungen, ihren Bereich, das Ablaufdatum und die letzte Verwendung. Über **Nachrichten** kannst du die Funktion direkt dort ein- und ausschalten. Drücke auf **Ändern**, um die Berechtigungen, den Bereich oder die Dauer anzupassen. Der nächste Aufruf verwendet dann die neuen Einstellungen. Unter **Aktivität** werden alle Aufrufe aufgeführt, auch abgelehnte. **Jetzt ausschalten** pausiert die KI: Alle Anmeldungen werden beendet, der Verlauf bleibt erhalten. Mit **Entfernen** löschst du die Verbindung und ihren Verlauf.

Unter **Aktivität** bleiben die Details zu jedem Aufruf 90 Tage lang gespeichert. Eine kurze Zeile pro Aufruf bleibt dauerhaft erhalten, auch nach **Entfernen**. Sie enthält den Zeitpunkt, die Verbindung, die Art des Aufrufs, das Ergebnis und die verwendeten Berechtigungen. Sie enthält nichts, was die KI gelesen oder geschrieben hat.

Wenn du dich erneut bei derselben KI anmeldest, ersetzt die neue Genehmigung die vorherige. Auf Geräten, auf denen du bei dieser KI bereits angemeldet bist, bleibt die Verbindung mit den neuen Berechtigungen bestehen. Eine KI, die du verwendest, bleibt bis zum Ablaufdatum angemeldet. Eine KI, die 90 Tage lang nicht verwendet wurde, fordert dich zur erneuten Anmeldung auf.

Eine KI, die sich nicht selbst anmelden kann, kann einen Schlüssel verwenden. Gib unter **Schlüssel hinzufügen** einen Namen ein, wähle die Berechtigungen und die Dauer aus und drücke auf **Schlüssel erstellen**. Kopiere den Schlüssel sofort, denn er wird nur einmal angezeigt. Die KI übermittelt ihn als `Authorization: Bearer <key>`.

## Sicher bleiben

Jeder Aufruf wird protokolliert, auch abgelehnte. Eine abgelaufene oder ausgeschaltete Verbindung wird abgelehnt, bis du sie änderst. Deine Machine speichert nur einen Fingerabdruck für jede Anmeldung. Eine Kopie ihrer Daten lässt sich daher nicht öffnen.
