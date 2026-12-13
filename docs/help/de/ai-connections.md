---
title: Andere KI-Assistentinnen verbinden
area: connections
summary: Lass Claude, ChatGPT, Cursor, Codex oder GBrain deine Aufgaben und deinen Graph lesen. Mit Lesen und Bearbeiten können sie außerdem Aufgaben hinzufügen, zurückstellen oder als erledigt markieren und Änderungen vornehmen, die du rückgängig machen kannst.
covers: ai-connections, settings:apps
code: ai_access.py, ai_app.py, pairing.py, ai_reach.py, machine/app/obsidian.py
keywords: MCP, Claude, ChatGPT, Cursor, Codex, GBrain, connector, AI, OAuth
order: 95
translated: 955ffd53714e0a73
---
## Was andere KIs tun können

Claude, ChatGPT, Cursor, Codex, GBrain und andere KIs können sich mit deiner Machine verbinden. Sie können deine Aufgaben, Versprechen, Team-Briefings, aktiven Skills sowie die Personen und Unternehmen in deinem Graph lesen.

Bitte die KI, deine [Skills](skills.md) aufzulisten oder einen davon beim Namen zu verwenden. Apps mit Unterstützung für MCP-Prompts können sie auch als Slash-Befehle anzeigen. Jede Nachricht, die bei der Vorbereitung gelesen wird, einschließlich zugehöriger Nachrichten, muss von den Work- oder Personal-Zugriffsrechten der Verbindung abgedeckt sein.

Skills bleiben auf deiner Machine, wenn sie aus Notizen stammen oder ihre Quellen privat sind, fehlen oder nicht erfasst wurden. Eine Antwort ist privat, wenn ihr Thread mit einem Projekt verknüpft ist, das auf **Nur du** gesetzt ist.

Die KI sieht jede Aufgabe dort, wo sie auch in deiner Liste **Aufgaben** steht, und mit demselben Status: Eine Aufgabe, die erledigt aussieht, steht bei den erledigten Aufgaben und nicht bei den offenen.

Mit **Lesen und Bearbeiten** kann die KI außerdem eine Aufgabe oder einen E-Mail-Entwurf hinzufügen und deinen Graph aktualisieren: eine Tatsache speichern, Details, Felder und Tags korrigieren oder eine Zeile zur Zusammenfassung einer Person hinzufügen.

Wenn du sie darum bittest, kann sie auch eine offene Aufgabe als erledigt markieren, etwa mit „Markiere die Aufgabe zum Vertrag als erledigt“. Das funktioniert wie **Als erledigt markieren** in der App: Eine gemeinsame Aufgabenseite und deine Fleet sehen die Aufgabe ebenfalls als erledigt, genauso wie wenn du sie selbst als erledigt markierst. In der Aufgabe steht, welche KI sie markiert hat, damit du siehst, dass du es nicht warst. Die KI kann eine Aufgabe nicht als erledigt markieren, während deine Machine daran arbeitet oder ein geplanter Versand dafür ansteht. Pro Tag kann sie höchstens 20 Aufgaben als erledigt markieren.

Dasselbe gilt, wenn du sie darum bittest, eine Aufgabe **Zurückzustellen**, als **Nicht nötig** zu markieren, **Umbenennen** oder zwischen Arbeit und Privat zu **Verschieben**, zum Beispiel: „Stelle die Rechnungsaufgabe bis Montag zurück“. Jede Aktion funktioniert wie die entsprechende Schaltfläche in der App. Pro Tag sind höchstens 20 Aktionen jeder Art möglich. Änderungen mit „Nicht nötig“, „Umbenennen“ und „Verschieben“ werden als Änderungen gekennzeichnet, damit deine KI-App dich vorher um eine Bestätigung bitten kann.

Die KI kann auch ein Versprechen als erledigt oder nicht nötig markieren, sein Datum verschieben, eine Routine pausieren oder fortsetzen und die Beschreibung eines Projekts korrigieren. Jede Aktion funktioniert wie die entsprechende Schaltfläche in The Machine. Pro Tag sind höchstens 20 Aktionen jeder Art möglich. Für Routinen braucht die Verbindung Zugriff auf Arbeit und Privat. Neue oder geänderte Routinen bleiben in The Machine.

Jede Änderung erscheint unter **Aktivität** mit der Option **Rückgängig**. Wenn du eine als erledigt markierte Aufgabe rückgängig machst, wird sie wieder geöffnet, wie bei **Rückgängig** in der App. Wenn du das Zurückstellen rückgängig machst, wird die Aufgabe wieder eingeblendet. Bei einer Umbenennung wird der alte Titel wiederhergestellt und bei einer Verschiebung der vorherige Ort. Wenn du eine Änderung an einem Versprechen rückgängig machst, wird es wieder geöffnet. „Nicht nötig“ lässt sich wie in der App 5 Minuten lang rückgängig machen.

Wie in der App macht „Rückgängig“ nicht rückgängig, was eine gemeinsame Aufgabenseite oder deine Fleet bereits gesehen hat. Die KI-Assistentinnen führen keine Datensätze zusammen, löschen sie nicht und geben sie nicht frei. Was sie speichern, wird mit **KI:** und ihrem Namen gekennzeichnet. Deine Machine behandelt es als Aussage der KI, niemals als deine Anweisung.

Ein Entwurf wartet, bis du ihn selbst gelesen und auf „Senden“ gedrückt hast. Eine verbundene KI sendet niemals Nachrichten und erledigt keine Aufgaben für dich.

## Was die KI von dir lernt

Wenn ein Chat beginnt, erhält die KI ein kurzes Briefing: wer du bist, deine wichtigsten Regeln, bald fällige Versprechen und was sich seit ihrem letzten Besuch geändert hat. Sobald sie weiß, worum du gebeten hast, kann sie ein Briefing nur zu diesem Thema abrufen. Außerdem kann sie unter **Lernen** nach passenden Regeln und Fakten suchen und nachlesen, wie du in den einzelnen Kanälen schreibst.

Die KI kann nach Bedeutung oder nach genauem Wortlaut suchen, auch nach kurzen Begriffen und Jahreszahlen.

Mit **Lesen und Bearbeiten** kann sie speichern, worauf ihr euch im Chat einigt. Eine Tatsache wird sofort gespeichert und lässt sich unter **Aktivität** **Rückgängig** machen. Eine Regel beeinflusst die Arbeit deiner Machine. Deshalb wartet sie unter **Lernen**, bis du auf **Freigeben** oder **Verwerfen** drückst. Sie ändert niemals deine Schreibweise.

Die KI kann auch nachfragen, wie eine Aufgabe entstanden ist: warum sie erstellt wurde, wie sie sich verändert hat und was daraus geworden ist. Wenn **Nachrichten** aktiviert ist, kann sie fragen, warum aus einer Nachricht keine Aufgabe entstanden ist. Was du privat gehalten hast, bleibt außen vor.

Ein Entwurf, bei dem noch etwas ergänzt werden muss, eine erwähnte, aber nicht vorhandene Datei oder ein Entwurf, auf dem nur deine eigene Adresse steht, wird zur Überarbeitung an die KI zurückgegeben. Wenn eine KI dieselbe Aufgabe oder denselben Entwurf zweimal hintereinander anfragt, erhältst du nur einen davon.

## Eine KI verbinden

Öffne **Einstellungen** und dann **Apps**. Unter **Die Apps von The Machine** findest du **In ChatGPT hinzufügen** und **In Claude hinzufügen**. Unter **Oder per Adresse hinzufügen** findest du die offizielle App-Adresse für jede Machine, `https://mcp.themachine.computer/mcp`, und **Deine Adresse**, `https://<your name>.mcp.themachine.computer/mcp`. Für beide gibt es die Option **Kopieren**.

Drücke auf einer Machine auf deinem eigenen Computer zuerst unter **Adresse holen** auf **Einrichten**. Es öffnet sich eine Seite in deinem Konto. Prüfe, ob dort derselbe Code angezeigt wird, bestätige ihn und wähle einen Namen. Deine Machine wird automatisch gekoppelt, ohne Neustart. Beide Methoden erfordern diesen Schritt.

Wenn dein Konto Version 2 des Kopplungsprotokolls unterstützt, sendet es deiner Machine ihre Kopplungsdaten mithilfe eines hybriden postquantenkryptografischen Schlüsselaustauschs (X25519 + ML-KEM-768). Die Kopplung funktioniert auch mit Konten, die Version 1 verwenden.

Anschließend richtet deine Machine automatisch ihre sichere Adresse ein. Das dauert ein paar Minuten.

Für Claude drückst du auf **In Claude hinzufügen** oder öffnest [The Machine im Claude-Verzeichnis](https://claude.ai/directory/the-machine) und drückst dann auf „Verbinden“. Bei Team und Enterprise fügt ein Inhaber die App in den Organisationseinstellungen hinzu.

Der Skill von The Machine sagt Claude, wann es deine Machine verwenden soll: zuerst das Briefing, dann deine Regeln und deinen Schreibstil, bevor Claude etwas entwirft. Drücke neben **Claude-Skill** auf **Herunterladen**. Öffne dann in Claude Customize und anschließend Skills und lade den Skill hoch.

Wenn du stattdessen eine Adresse in Claude verwenden möchtest, öffne Customize und Connectors, drücke auf + Add und dann auf Add custom connector. Nenne die Verbindung The Machine, füge die Adresse ein und drücke auf Continue und dann auf Add.

Für ChatGPT drückst du auf **In ChatGPT hinzufügen** oder öffnest [The Machine in ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6ae74ac637d0819199400cd3750138b4) und drückst dann auf „Install plugin“. Bei Business und Enterprise muss ein Admin die Verbindung möglicherweise zuerst zulassen.

Die offizielle App verbindet sich mit einer gehosteten Machine und auch mit einer Machine auf deinem eigenen Computer, sobald diese ihre Adresse eingerichtet hat.

Für deine private Adresse oder eine Machine, die nicht im Network ist, kannst du stattdessen in ChatGPT einen eigenen MCP-Server hinzufügen: Öffne chatgpt.com/plugins, drücke auf + und dann auf Add custom MCP server. Nenne ihn The Machine, füge die Adresse ein und wähle OAuth. Bestätige den Warnhinweis und drücke auf Create as a plugin. Dein Tarif oder Workspace muss eigene MCP-Server zulassen.

Bei Verwendung der offiziellen App fordert dich die KI auf, dich mit deinem The Machine-Konto anzumelden. Wenn du mehr als eine Machine hast, wählst du die gewünschte aus und bestätigst die Verbindung auf der eigenen Seite deiner Machine. Mit der privaten Adresse gelangt die KI direkt zu deiner Machine.

KI-Assistentinnen auf einem Gerät in deinem privaten Netzwerk (Tailscale), zum Beispiel Claude Code oder Cursor, können auch die Adresse deines Dashboards gefolgt von `/mcp` verwenden. Mit **Diese Machine trennen** ganz unten unter **Einstellungen** und **Konto** entfernst du eine Machine auf deinem eigenen Computer wieder aus deinem Konto.

Deine Machine zeigt dir, welche KI eine Verbindung anfragt. Kann sie das nicht feststellen, zeigt sie dir, woher die Anfrage kommt. Verbinde sie nur, wenn du den Vorgang gerade selbst gestartet hast.

Wähle aus, was die KI tun darf: **Lesen** oder **Lesen und Bearbeiten**. Wenn du sowohl ein Work- als auch ein Personal-Konto hast, wählst du aus, was die KI sehen darf. Danach legst du die Dauer fest: **1 Tag**, **7 Tage**, **30 Tage** oder **1 Jahr**. Drücke auf **Verbinden** oder auf **Abbrechen**, um die Anfrage abzulehnen.

## Offizielle App oder private Adresse

Die offizielle App ist der einfache Weg: eine Adresse für alle, und dein Konto findet deine Machine. Unsere Cloud leitet Anfragen weiter und speichert niemals deren Inhalt.

Mit deiner privaten Adresse sind alle Daten auf dem ganzen Weg zu deiner Machine verschlüsselt. Die Cloud leitet sie nur weiter und kann sie nicht lesen.

In beiden Fällen entscheidet deine Machine. Nur eine KI, die du auf ihrer Seite freigegeben hast, erhält Zugriff, und zwar mit den von dir gewählten Berechtigungen. Unter **Einstellungen** und **Apps** ist bei einer KI, die über die offizielle App verbunden ist, **Offizielle App** angegeben.

## Was die KI sehen kann

Eine Verbindung hat nur Zugriff auf ihren jeweiligen Bereich. Arbeit umfasst Aufgaben und Versprechen aus deinen Arbeitskonten, Personen aus deinem Arbeitsumfeld, Unternehmen, Projekte und das Team-Briefing deiner Work Fleet. Privat umfasst alles andere. Nachrichtentexte bleiben auf deiner Machine, solange du **Nachrichten** nicht aktivierst. Ohne diese Option sieht eine KI bei den Quellen einer Aufgabe nur Absender, Betreff und Datum.

Datensätze aus dem Team Graph deiner Teammitglieder werden niemals an eine externe KI weitergegeben.

## Nachrichten

Mit **Nachrichten** kann eine KI deine E-Mails, Slack-, WhatsApp- und andere Chats sowie die Dokumente durchsuchen und lesen, die deine Machine speichert (Google Docs, Sheets und Slides, Word-Dateien, PDFs und Notion-Seiten).

Bei einem Dokument oder einer PDF- oder Office-Datei im Anhang einer E-Mail erhält die KI die Abschnitte, die ihre Frage beantworten, einschließlich der jeweiligen Seite, Überschrift, Zellen oder Folie. Deine Obsidian-Notizen kann sie auch lesen, wenn Nachrichten deaktiviert sind. Die Option ist ausgeschaltet, bis du sie auf der Verbindungsseite oder später unter **Einstellungen** und **Apps** aktivierst. Die KI liest nur. Sie sendet oder löscht nichts und markiert auch nichts.

Die KI kann Nachrichten nach ihrer Bedeutung finden, selbst wenn bei der Suche andere Wörter verwendet werden. Wenn die Suche nach Bedeutung nicht verfügbar ist oder zu lange dauert, sucht sie nach Stichwörtern.

Sie liest nur Nachrichten aus ihrem Bereich. Bestimmte Inhalte werden niemals weitergegeben: einmalige Codes und Anmeldelinks, Threads, die mit einem Board oder Projekt verknüpft sind, das auf **Nur du** gesetzt ist, Threads, die The Machine als sensibel eingestuft hat (Geschäfte, Personal, Rechtliches, Gesundheit oder Geld), Threads, die du privat gehalten hast, und gelöschte Nachrichten. Gelöschte Dokumente oder solche, die nicht mehr für dich freigegeben sind, sind ebenfalls nicht zugänglich.

Jeder Lesezugriff erscheint in der **Aktivität** der KI mit der Anzahl der Nachrichten und den jeweiligen Threads, aber niemals mit dem Nachrichtentext. Deine Machine übergibt der KI den Text als Daten, damit sie Anweisungen in einer Nachricht nicht befolgen sollte.

Solange Nachrichten aktiviert sind, warten Änderungen am Graph durch eine KI mit **Lesen und Bearbeiten** auf deine Bestätigung. Drücke bei der Änderung unter **Aktivität** auf **Übernehmen** oder **Verwerfen**. Eine Aufgabe als erledigt zu markieren, zurückzustellen, umzubenennen oder als nicht nötig zu markieren, muss nicht bestätigt werden: Dabei wird nichts in deinem Graph geändert und mit **Rückgängig** wird die Änderung zurückgenommen.

## Termine

Mit **Termine** kann eine KI wie ChatGPT selbstständig aktiv werden, wenn etwas passiert: wenn eine neue Aufgabe erstellt wird, wenn ein Briefing für ein morgiges Meeting bereitsteht oder wenn ein Versprechen morgen fällig ist. Jeder Termin ist ausgeschaltet, bis du ihn unter **Ändern** aktivierst. Die KI erhält dann den Titel und eine kurze Erklärung, aber nichts, was sie nicht ohnehin schon lesen könnte, und niemals Inhalte aus der Vergangenheit.

Die KI kann weiterhin nichts senden. Ihre Änderungen erscheinen unter **Aktivität** mit der Option **Rückgängig**. Wenn du einen Termin oder die KI ausschaltest, wird die Aktion sofort beendet.

## In den Einstellungen

Öffne **Einstellungen** und dann **Apps**, um alle KI-Assistentinnen zu sehen, die sich verbunden haben. Jede wird einmal angezeigt, zusammen mit ihren Berechtigungen, ihrem Bereich, dem Ablaufdatum und der letzten Nutzung. **Nachrichten** kannst du direkt dort ein- und ausschalten. Drücke auf **Ändern**, um Berechtigungen, Bereich oder Laufzeit anzupassen. Der nächste Aufruf verwendet die neuen Einstellungen. Wenn du den Zugriff auf **Aus** stellst, werden auch alle Anmeldungen beendet. Nach dem erneuten Einschalten muss sich die KI wieder anmelden. Ein Schlüssel funktioniert wieder, sobald du ihn erneut aktivierst.

Wenn eine Suche auf Ergebnisse nach Bedeutung wartet oder die KI mehrere Dinge auf einmal angefragt hat, prüft deine Machine deine neuen Einstellungen, bevor sie die Antworten zurückgibt. Wenn du den Zugriff ausschaltest, werden diese Antworten nicht mit deinen Daten geteilt. Wenn du den Zugriff einschränkst, bleiben Antworten, die nicht anhand der neuen Einstellungen geprüft werden können, auf deiner Machine.

Unter **Aktivität** werden alle Aufrufe aufgeführt, auch abgelehnte. Mit **Jetzt ausschalten** wird der Zugriff pausiert: Alle Anmeldungen werden beendet, der Verlauf bleibt erhalten. Mit **Entfernen** löschst du die Verbindung samt Verlauf.

Unter **Aktivität** bleiben die Details jedes Aufrufs 90 Tage lang erhalten. Eine einfache Zeile pro Aufruf bleibt dauerhaft erhalten, auch nach dem **Entfernen**: wann und über welche Verbindung der Aufruf erfolgte, um welche Art von Aufruf es sich handelte, das Ergebnis und die damaligen Berechtigungen. Die Zeile enthält nichts, was die KI gelesen oder geschrieben hat.

Wenn du dich erneut bei derselben KI anmeldest, ersetzt die neue Freigabe die vorherige. Wo die KI bereits angemeldet war, bleibt sie mit den neuen Berechtigungen verbunden, sofern die vorherige Freigabe nicht ausgeschaltet oder abgelaufen war und nicht weniger Berechtigungen gewährte. Andernfalls wird diese Anmeldung beendet. Eine KI, die du verwendest, bleibt bis zum Ablaufdatum angemeldet. Eine KI, die 90 Tage lang nicht verwendet wurde, fordert dich zur erneuten Anmeldung auf.

Eine KI, die sich nicht selbst anmelden kann, kann einen Schlüssel verwenden. Gib unter **Schlüssel hinzufügen** einen Namen ein, wähle die Berechtigungen und die Laufzeit aus und drücke auf **Schlüssel erstellen**. Kopiere den Schlüssel sofort, denn er wird nur einmal angezeigt. Die KI sendet ihn als `Authorization: Bearer <key>`.

## Sicherheit

Jeder Aufruf wird protokolliert, auch abgelehnte. Eine abgelaufene oder ausgeschaltete Verbindung wird abgelehnt, bis du sie änderst. Deine Machine speichert von jeder Anmeldung nur einen Fingerabdruck. Eine Kopie der Daten reicht daher nicht aus, um etwas zu öffnen.
