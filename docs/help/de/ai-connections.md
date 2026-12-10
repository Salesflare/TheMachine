---
title: Andere KIs verbinden
area: connections
summary: Lass Claude, ChatGPT, Cursor, Codex oder GBrain deine Aufgaben und deinen Graph lesen. Mit „Lesen und Bearbeiten“ können sie außerdem Aufgaben hinzufügen, zurückstellen oder als erledigt markieren und Änderungen vornehmen, die du rückgängig machen kannst.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth
order: 95
translated: 2c7ef6b8baeb9ee2
---
## Was andere KIs tun können

Claude, ChatGPT, Cursor, Codex, GBrain und andere KIs können sich mit deiner Machine verbinden. Sie können deine Aufgaben, Versprechen, Team-Briefings, aktiven Skills sowie die Personen und Unternehmen in deinem Graph lesen.

Bitte die KI, deine [Skills](skills.md) aufzulisten oder einen davon beim Namen zu verwenden. Apps, die MCP-Prompts unterstützen, können sie auch als Slash-Befehle anzeigen. Alle Nachrichten, die die Vorbereitung gelesen hat, auch zugehörige Nachrichten, müssen zum Arbeits- oder Privatbereich der Verbindung passen.

Skills bleiben auf deiner Machine, wenn sie aus Notizen stammen oder ihre Quellen privat sind, fehlen oder nicht erfasst wurden. Eine Antwort ist privat, wenn ihr Thread mit einem Projekt **Nur du** verknüpft ist.

Die KI sieht jede Aufgabe dort, wo sie in deiner Liste **Aufgaben** steht, und mit demselben Status: Eine Aufgabe, die erledigt aussieht, steht bei den erledigten und nicht bei den offenen.

Mit **Lesen und Bearbeiten** kann die KI außerdem Aufgaben oder E-Mail-Entwürfe hinzufügen und deinen Graph aktualisieren: Fakten speichern, Details, Felder und Tags korrigieren oder einer Personen-Zusammenfassung eine Zeile hinzufügen.

Wenn du sie darum bittest, kann sie auch eine offene Aufgabe als erledigt markieren, zum Beispiel: „Markiere die Aufgabe mit dem Vertrag als erledigt.“ Das funktioniert wie **„Als erledigt markieren“** in der App: Eine gemeinsame Aufgabenseite und deine Fleet zeigen die Aufgabe ebenfalls als erledigt an, genau wie wenn du sie selbst als erledigt markierst. In der Aufgabe steht, welche KI sie markiert hat, damit du siehst, dass du es nicht warst. Die KI kann eine Aufgabe nicht als erledigt markieren, während deine Machine daran arbeitet oder ein geplanter Versand dafür festgelegt ist. Außerdem sind höchstens 20 pro Tag möglich.

Dasselbe gilt für **Zurückstellen**, **Nicht nötig**, **Umbenennen** und **Verschieben** zwischen Arbeit und Privat, wenn du die KI darum bittest, zum Beispiel: „Stell die Aufgabe mit der Rechnung bis Montag zurück.“ Jede Aktion funktioniert wie die entsprechende Schaltfläche in der App. Pro Aktion sind höchstens 20 pro Tag möglich. „Nicht nötig“, „Umbenennen“ und „Verschieben“ werden als Änderungen markiert, damit deine KI-App dich zuerst um Bestätigung bitten kann.

Die KI kann auch ein Versprechen als erledigt oder nicht nötig markieren, sein Datum verschieben, eine Routine pausieren oder fortsetzen und die Beschreibung eines Projekts korrigieren. Jede Aktion funktioniert wie die entsprechende Schaltfläche in The Machine. Pro Aktion sind höchstens 20 pro Tag möglich. Für Routinen braucht die Verbindung Zugriff auf Arbeit und Privat. Neue oder geänderte Routinen bleiben in The Machine.

Jede Änderung erscheint unter **Aktivität** mit **Rückgängig**. Wenn du bei einer als erledigt markierten Aufgabe auf **Rückgängig** tippst, wird sie wieder geöffnet, genau wie mit **Rückgängig** in der App. Bei einer zurückgestellten Aufgabe wird die Zurückstellung aufgehoben, bei einer Umbenennung der alte Titel wiederhergestellt und bei einer Verschiebung die Aufgabe zurückverschoben. Bei einem Versprechen wird es wieder geöffnet. „Nicht nötig“ lässt sich wie in der App fünf Minuten lang rückgängig machen.

Wie in der App macht „Rückgängig“ nicht rückgängig, was eine gemeinsame Aufgabenseite oder deine Fleet bereits gesehen hat. Die KI führt niemals Datensätze zusammen, löscht oder teilt sie. Was sie speichert, wird mit **KI:** und ihrem Namen gekennzeichnet. Deine Machine behandelt es als Aussage der KI, niemals als deine Anweisung.

Ein Entwurf wartet, bis du ihn gelesen und selbst auf **Senden** gedrückt hast. Eine verbundene KI sendet niemals Nachrichten und erledigt keine Aufgaben für dich.

## Was die KI von dir lernt

Wenn ein Chat beginnt, erhält die KI ein kurzes Briefing: wer du bist, deine wichtigsten Regeln, bald fällige Versprechen und was sich seit ihrem letzten Besuch geändert hat. Sobald sie weiß, worum du gebeten hast, kann sie ein Briefing nur zu diesem Thema abrufen. Sie kann auch lesen, was unter **Lernen** steht: deine Regeln, allgemeine Fakten und wie du in den einzelnen Kanälen schreibst. So schreibt sie wie du.

Mit **Lesen und Bearbeiten** kann sie speichern, was ihr im Chat festlegt. Ein Fakt wird sofort gespeichert und lässt sich unter **Aktivität** mit **Rückgängig** widerrufen. Eine Regel beeinflusst die Arbeit deiner Machine und bleibt deshalb unter **Lernen**, bis du auf **Freigeben** oder **Verwerfen** drückst. Sie verändert niemals, wie du schreibst.

Die KI kann auch fragen, wie eine Aufgabe entstanden ist: warum sie erstellt wurde, wie sie sich verändert hat und was daraus geworden ist. Wenn **Nachrichten** aktiviert ist, kann sie fragen, warum aus einer Nachricht keine Aufgabe entstanden ist. Was du privat gehalten hast, bleibt außen vor.

Ein Entwurf mit noch offenen Angaben, einer erwähnten, aber nicht vorhandenen Datei oder nur deiner eigenen Adresse wird zuerst zur Korrektur an die KI zurückgegeben. Wenn eine KI dieselbe Aufgabe oder denselben Entwurf zweimal hintereinander anfragt, bekommst du nur einen davon.

## Eine KI verbinden

Öffne **Einstellungen** und **Apps**. Unter **Die Apps von The Machine** findest du **In ChatGPT hinzufügen** und **In Claude hinzufügen**. Unter **Oder per Adresse hinzufügen** stehen die offizielle App-Adresse für alle Machines, `https://mcp.themachine.computer/mcp`, und **Deine Adresse**, `https://<your name>.mcp.themachine.computer/mcp`, jeweils mit **Kopieren**.

Richte auf einer Machine auf deinem eigenen Computer zuerst unter **Adresse holen** alles mit **Einrichten** ein. Eine Seite in deinem Konto wird geöffnet: Prüfe, ob dort derselbe Code angezeigt wird, bestätige und wähle einen Namen. Deine Machine wird automatisch gekoppelt, ohne Neustart. Beides ist erforderlich.

Wenn das Konto Version 2 des Kopplungsprotokolls unterstützt, sendet es deiner Machine die Kopplungsdaten mit einem hybriden Post-Quanten-Schlüsselaustausch (X25519 + ML-KEM-768). Die Kopplung funktioniert auch mit Konten, die Version 1 verwenden.

Deine Machine richtet anschließend automatisch ihre sichere Adresse ein. Das dauert ein paar Minuten.

Für Claude kannst du auf **In Claude hinzufügen** drücken oder [The Machine im Claude-Verzeichnis](https://claude.ai/directory/the-machine) öffnen und dann auf Connect drücken. Bei Team- und Enterprise-Konten fügt ein Inhaber die App in den Organisationseinstellungen hinzu.

Der Skill von The Machine sagt Claude, wann es deine Machine verwenden soll: zuerst das Briefing, dann deine Regeln und deinen Schreibstil, bevor Claude etwas entwirft. Drücke neben **Claude-Skill** auf **Herunterladen**. Öffne dann in Claude „Customize“ und „Skills“ und lade den Skill hoch.

Um stattdessen eine Adresse in Claude zu verwenden, öffne „Customize“ und „Connectors“, drücke auf + Add und dann auf Add custom connector. Nenne die Verbindung The Machine, füge die Adresse ein, drücke auf Continue und dann auf Add.

Für ChatGPT kannst du auf **In ChatGPT hinzufügen** drücken oder [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) öffnen und dann auf Install plugin drücken. Bei Business- und Enterprise-Konten muss ein Administrator die App möglicherweise zuerst zulassen.

Die offizielle App verbindet sich mit einer gehosteten Machine und auch mit einer Machine auf deinem eigenen Computer, sobald diese ihre Adresse hat.

Für deine private Adresse oder eine Machine außerhalb des Network kannst du stattdessen in ChatGPT einen benutzerdefinierten MCP-Server hinzufügen: Öffne chatgpt.com/plugins, drücke auf + und dann auf Add custom MCP server. Nenne ihn The Machine, füge die Adresse ein und wähle OAuth. Bestätige die Warnung und drücke auf Create as a plugin. Dein Tarif oder Arbeitsbereich muss benutzerdefinierte MCP-Server zulassen.

Bei Verwendung der offiziellen App bittet dich die KI, dich mit deinem The Machine-Konto anzumelden. Wenn du mehrere Machines hast, wähle diese Machine aus und bestätige sie dann auf ihrer eigenen Seite. Mit der privaten Adresse gelangt die KI direkt zu deiner Machine.

KIs auf einem Gerät in deinem privaten Netzwerk (Tailscale), zum Beispiel Claude Code oder Cursor, können auch die Adresse deines Dashboards gefolgt von `/mcp` verwenden. Mit **Diese Machine trennen** unten in **Einstellungen** und **Konto** entfernst du eine Machine auf deinem eigenen Computer wieder aus deinem Konto.

Deine Machine zeigt an, welche KI die Anfrage stellt. Kann sie das nicht feststellen, zeigt sie, woher die Anfrage kommt. Verbinde dich nur, wenn du den Vorgang gerade selbst gestartet hast.

Wähle aus, was die KI tun darf: **Lesen** oder **Lesen und Bearbeiten**. Wenn du Arbeits- und Privatkonten hast, wähle aus, worauf sie zugreifen darf. Lege dann die Dauer fest: **1 Tag**, **7 Tage**, **30 Tage** oder **1 Jahr**. Drücke auf **Verbinden** oder auf **Abbrechen**, um die KI ohne Zugriff abzuweisen.

## Offizielle App oder private Adresse

Die offizielle App ist der einfache Weg: eine Adresse für alle, und dein Konto findet deine Machine. Unsere Cloud leitet Anfragen weiter und speichert niemals, was sie enthalten.

Mit deiner privaten Adresse ist alles bis zu deiner Machine durchgehend verschlüsselt. Die Cloud leitet die Daten nur weiter und kann sie nicht lesen.

In beiden Fällen entscheidet deine Machine. Nur eine KI, die du auf ihrer Seite freigegeben hast, erhält Zugriff, und zwar mit den Berechtigungen, die du ausgewählt hast. Unter **Einstellungen** und **Apps** wird bei einer KI, die über die offizielle App verbunden ist, **Offizielle App** angezeigt.

## Was die KI sehen kann

Eine Verbindung sieht nur ihren jeweiligen Bereich. Der Arbeitsbereich umfasst Aufgaben und Versprechen deiner Arbeitskonten, Personen aus dem Arbeitsbereich, Unternehmen, Projekte und das Team-Briefing deiner Work Fleet. Der Privatbereich umfasst alles andere. Nachrichtentexte bleiben auf deiner Machine, solange du **Nachrichten** nicht aktivierst. Ohne diese Einstellung sieht eine KI bei den Quellen einer Aufgabe nur Absender, Betreff und Datum.

Datensätze aus dem Team Graph deiner Teammitglieder werden niemals an eine externe KI weitergegeben.

## Nachrichten

Mit **Nachrichten** kann eine KI deine E-Mails, Slack-, WhatsApp- und andere Chats durchsuchen und lesen. Die Funktion ist deaktiviert, bis du sie beim Verbinden oder später unter **Einstellungen** und **Apps** aktivierst. Sie kann nur lesen: Sie sendet, löscht oder markiert niemals etwas.

Die KI liest nur Nachrichten aus ihrem Bereich. Manche Nachrichten werden niemals weitergegeben: Einmalcodes und Anmeldelinks, Threads, die mit einem Board oder Projekt **Nur du** verknüpft sind, Threads, die The Machine als sensibel eingestuft hat (Geschäfte, Personal, Rechtliches, Gesundheit, Geld), Threads, die du privat gehalten hast, und gelöschte Nachrichten.

Jeder Lesezugriff erscheint unter **Aktivität** mit der Anzahl der Nachrichten und den betroffenen Threads, aber niemals mit dem Nachrichtentext. Deine Machine übergibt den Text als Daten, damit die KI keine darin enthaltenen Anweisungen befolgen sollte.

Solange „Nachrichten“ aktiviert ist, warten Änderungen am Graph einer KI mit **Lesen und Bearbeiten** auf deine Bestätigung. Drücke bei der Änderung unter **Aktivität** auf **Übernehmen** oder **Verwerfen**. Eine Aufgabe als erledigt zu markieren, zurückzustellen, umzubenennen oder als nicht nötig zu markieren, wartet nicht auf eine Bestätigung: Dabei wird nichts in deinem Graph geändert und **Rückgängig** macht die Aktion rückgängig.

## Termine

Mit **Termine** kann eine KI wie ChatGPT selbstständig starten, wenn etwas passiert: eine neue Aufgabe, ein Briefing für ein morgiges Meeting oder ein morgen fälliges Versprechen. Jeder Termin ist deaktiviert, bis du ihn unter **Ändern** aktivierst. Die KI erhält dann den Titel und eine kurze Erklärung, aber nichts, was sie nicht schon lesen könnte, und niemals Informationen von vorher.

Die KI kann weiterhin nichts senden. Ihre Änderungen erscheinen unter **Aktivität** mit **Rückgängig**. Wenn du einen Termin oder die KI deaktivierst, wird die Aktion sofort beendet.

## In den Einstellungen

Öffne **Einstellungen** und **Apps**, um jede verbundene KI einmal mit ihrem Zugriff, Bereich, Ablaufdatum und der letzten Verwendung zu sehen. **Nachrichten** kannst du direkt dort ein- und ausschalten. Drücke auf **Ändern**, um den Zugriff, den Bereich oder die Dauer anzupassen. Der nächste Aufruf verwendet die neuen Einstellungen. Wenn du den Zugriff auf **Aus** stellst, enden auch alle Anmeldungen. Aktivierst du den Zugriff wieder, muss sich die KI erneut anmelden. Ein Schlüssel funktioniert weiter, sobald der Zugriff wieder aktiviert ist.

Unter **Aktivität** werden alle Aufrufe aufgeführt, auch abgewiesene. Mit **Jetzt ausschalten** pausierst du den Zugriff: Alle Anmeldungen enden, der Verlauf bleibt erhalten. Mit **Entfernen** löschst du die Verbindung samt Verlauf.

Unter **Aktivität** bleiben die Details jedes Aufrufs 90 Tage lang erhalten. Eine einfache Zeile pro Aufruf bleibt dauerhaft bestehen, auch nach **Entfernen**: wann der Aufruf stattfand, welche Verbindung verwendet wurde, um welche Art von Aufruf es sich handelte, das Ergebnis und welche Zugriffsrechte bestanden. Darin stehen keine Inhalte, die die KI gelesen oder geschrieben hat.

Wenn du dich erneut bei derselben KI anmeldest, ersetzt die neue Freigabe die vorherige. Wo diese KI bereits angemeldet war, bleibt sie mit den neuen Zugriffsrechten verbunden, es sei denn, die vorherige Verbindung war deaktiviert oder abgelaufen oder hatte weniger Rechte. In diesen Fällen wird die Anmeldung beendet. Eine KI, die du verwendest, bleibt bis zum Ablaufdatum angemeldet. Wurde sie 90 Tage lang nicht verwendet, musst du dich erneut anmelden.

Eine KI, die sich nicht selbst anmelden kann, kann einen Schlüssel verwenden. Gib ihm unter **Schlüssel hinzufügen** einen Namen, wähle die Zugriffsrechte und die Dauer aus und drücke auf **Schlüssel erstellen**. Kopiere den Schlüssel sofort, denn er wird nur einmal angezeigt. Die KI sendet ihn als `Authorization: Bearer <key>`.

## Sicherheit

Jeder Aufruf wird protokolliert, auch abgewiesene. Eine abgelaufene oder deaktivierte Verbindung wird abgewiesen, bis du sie änderst. Deine Machine speichert nur einen Fingerabdruck jeder Anmeldung. Eine Kopie dieser Daten reicht also nicht aus, um Zugriff zu erhalten.
